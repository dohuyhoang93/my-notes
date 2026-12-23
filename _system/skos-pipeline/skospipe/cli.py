"""Giao diện dòng lệnh và điều phối toàn bộ pipeline."""
from __future__ import annotations

import argparse
import glob
import json
import logging
import os
import sys
from pathlib import Path

from . import __version__
from .cache import Cache
from .config import Settings, load_config_file, merge, resolve_path, validate
from .exporter import export, load_graph_jsonld
from .fetcher import fetch_all
from .graph_builder import build_graph
from .http import HttpClient
from .patcher import apply_patches, build_diff
from .report import build_report, render_markdown
from .resolver import resolve
from .schema_mapper import DEFAULT_ALLOWED, load_vocab, map_types
from .sources import SourceConfig, make_sources
from .util import (AmbiguousError, DataError, NetworkError, NotFoundError, SkosError, UsageError, atomic_write_text,
                   check_output_path, dumps_json, graph_filename, safe_id_part, slugify)
from .vault_checker import SEV_ORDER, CheckConfig, Finding, check_vault, scan_vault

log = logging.getLogger("skospipe")


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise UsageError(message)


def build_parser() -> argparse.ArgumentParser:
    p = _Parser(prog="skos_pipeline.py", description="SKOS–Schema.org Concept Pipeline cho Obsidian")
    a = p.add_argument
    a("--term"); a("--id"); a("--graph")
    a("--lang"); a("--depth", type=int); a("--limit", type=int)
    a("--source"); a("--local-file", dest="local_file"); a("--broader-props", dest="broader_props")
    a("--config")
    a("--vault"); a("--apply", action="store_true", default=None); a("--approve")
    a("--report-only", dest="report_only", action="store_true", default=None)
    a("--fail-on", dest="fail_on", choices=["error", "warning", "never"])
    a("--schema-vocab", dest="schema_vocab")
    a("--dry-run", dest="dry_run", action="store_true", default=None, help="Tương thích cũ, không làm gì")
    a("--out"); a("--jsonld-dir", dest="jsonld_dir"); a("--report-dir", dest="report_dir")
    a("--patch-dir", dest="patch_dir"); a("--index-file", dest="index_file")
    a("--turtle", action="store_true", default=None)
    a("--cache"); a("--cache-ttl-days", dest="cache_ttl_days", type=float)
    a("--refresh", action="store_true", default=None)
    a("--offline", action="store_true", default=None)
    a("--non-interactive", dest="non_interactive", action="store_true", default=None)
    a("--check-gitignore", dest="check_gitignore", action="store_true", default=None)
    a("--log-level", dest="log_level", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    # Cờ vault-native (SPEC §13)
    a("--export-vault", dest="export_vault", action="store_true", default=None)
    a("--iri-base", dest="iri_base")
    a("--scheme-registry", dest="scheme_registry")
    a("--include-sources", dest="include_sources", action="store_true", default=None)
    a("--documents", action="store_true", default=None)
    a("--check-export", dest="check_export")
    a("--migrate-context", dest="migrate_context", action="store_true", default=None)
    a("--align", action="store_true", default=None)
    a("--align-strict", dest="align_strict", action="store_true", default=None)
    a("--approve-all", dest="approve_all", action="store_true", default=None)
    a("--yes", action="store_true", default=None)
    a("--top-concepts-max", dest="top_concepts_max", type=int)
    a("--version", action="version", version=f"skospipe {__version__}")
    return p


def _chooser(non_interactive: bool):
    if non_interactive or not sys.stdin or not sys.stdin.isatty():
        return None

    def choose(cands):
        print("Có nhiều khái niệm khớp. Chọn số:", file=sys.stderr)
        for i, c in enumerate(cands, 1):
            print(f"  {i}. {c.id} — {c.label}: {c.description}", file=sys.stderr)
        try:
            k = int(input("> ").strip())
            return cands[k - 1] if 1 <= k <= len(cands) else None
        except (ValueError, EOFError):
            return None

    return choose


def _find_existing_graph(jsonld_dir: Path, s: Settings) -> Path:
    if s.id:
        pat = f"*__{safe_id_part(s.id)}.jsonld"
    else:
        pat = f"{slugify(s.term)}__*.jsonld"
    hits = sorted(glob.glob(str(jsonld_dir / pat)))
    if len(hits) != 1:
        raise DataError(f"--report-only: tìm thấy {len(hits)} graph khớp ({pat}) trong {jsonld_dir}; dùng --graph")
    return Path(hits[0])


def _index_info(index_file: Path, graph_path: Path) -> dict:
    try:
        data = json.loads(Path(index_file).read_text(encoding="utf-8"))
        rel = os.path.relpath(graph_path, Path(index_file).parent).replace(os.sep, "/")
        for r in data.get("runs", []):
            if r.get("graph_file") == rel:
                return r
    except (OSError, ValueError):
        pass
    return {}


CORRECT_SKOS = "http://www.w3.org/2004/02/skos/core#"
CORRECT_SCHEMA = "https://schema.org/"


def _iter_vault_notes(vault: Path, include_sources: bool):
    yield from sorted(Path(vault).glob("*.md"))
    if include_sources:
        for d in ("_source", "Clippings"):
            sub = Path(vault) / d
            if sub.is_dir():
                yield from sorted(sub.glob("*.md"))


def _scan_classified(vault: Path, include_sources: bool):
    from .adapter import classify
    from .frontmatter import FrontmatterError, parse_head, split_text

    out = []
    for p in _iter_vault_notes(vault, include_sources):
        try:
            text = p.read_text(encoding="utf-8")
        except OSError:
            continue
        sp = split_text(text)
        fm = None
        if sp.has_fm:
            try:
                fm = parse_head(sp.head_lines)
            except FrontmatterError:
                fm = None
        out.append(classify(fm, p.stem, sp.body))
    return out


def _resolve_registry(vault: Path, s: Settings):
    from .iri import load_scheme_registry

    if s.scheme_registry:
        p = resolve_path(s.scheme_registry, Path(vault))
    else:
        p = Path(vault) / "_system" / "skos-pipeline" / "schemes.yaml"
    return load_scheme_registry(p)


def _run_export_vault(vault: Path, s: Settings, jsonld_dir: Path) -> int:
    from .vault_exporter import build_export, verify_export

    reg = _resolve_registry(vault, s)
    classified = _scan_classified(vault, s.include_sources)
    doc, stats = build_export(classified, reg, s.iri_base, s.documents, s.top_concepts_max)
    verify_export(doc, stats["concepts"], stats["schemes"], stats["collections"])
    out_path = Path(jsonld_dir) / "vault.jsonld"
    atomic_write_text(out_path, dumps_json(doc))
    print(f"Export vault: {stats['concepts']} concept, {stats['schemes']} scheme, "
          f"{stats['collections']} collection, {stats['documents']} document -> {out_path}")
    if stats["top_warnings"]:
        log.info("%d scheme có 0 hoặc >%d top concept", len(stats["top_warnings"]), s.top_concepts_max)
    if stats["unresolved"]:
        log.info("Bỏ %d cạnh không phân giải (trỏ tới tài liệu/không tồn tại)", len(stats["unresolved"]))
    return 0


def _run_check_export(vault: Path, s: Settings, target: Path) -> int:
    from .vault_exporter import build_export

    reg = _resolve_registry(vault, s)
    classified = _scan_classified(vault, s.include_sources)
    doc, _stats = build_export(classified, reg, s.iri_base, s.documents, s.top_concepts_max)
    new_text = dumps_json(doc)
    if not Path(target).is_file():
        print(f"CHƯA CÓ EXPORT: {target}")
        return 1
    if Path(target).read_text(encoding="utf-8") == new_text:
        print("OK: export khớp với vault hiện tại")
        return 0
    print("DRIFT: vault đã thay đổi so với export (tái sinh bằng --export-vault)")
    return 1


def _run_migrate_context(vault: Path, s: Settings, report_dir: Path, patch_dir: Path) -> int:
    from .vault_checker import CheckConfig, Patch, _patch_id, scan_vault

    scan = scan_vault(vault, CheckConfig())
    patches = []
    for rel in sorted(scan.notes):
        n = scan.notes[rel]
        fm = n.fm
        if not fm:
            continue
        ctx = fm.get("@context")
        if not isinstance(ctx, dict):
            continue
        ops = []
        if str(ctx.get("skos", "")).strip() != CORRECT_SKOS:
            ops.append({"op": "set_mapping_value", "field": "@context", "key": "skos", "value": CORRECT_SKOS})
        schema_val = str(ctx.get("schema", "")).strip().rstrip("#/")
        if "schema" in ctx and schema_val != CORRECT_SCHEMA.rstrip("#/"):
            ops.append({"op": "set_mapping_value", "field": "@context", "key": "schema", "value": CORRECT_SCHEMA})
        if ops:
            patches.append(Patch(_patch_id(rel, ops), rel, "MIGRATE-CONTEXT", n.sha,
                                 "Chuẩn hoá @context", ops))
    from .patcher import apply_patches, build_diff

    diff, _errors = build_diff(vault, patches)
    atomic_write_text(Path(patch_dir) / "migrate_context.diff", diff)
    msg = f"Migrate @context: {len(patches)} note cần vá"
    if s.apply:
        approved = "all" if (s.approve_all or s.approve == "all") else set(s.approve or [])
        applied = apply_patches(vault, patches, approved)
        for pid, reason in applied.skipped:
            log.warning("Bỏ qua %s: %s", pid, reason)
        msg += f", đã áp {len(applied.applied)}"
    print(msg)
    return 0


def _add_align_findings(check, scan, s: Settings, langs, cache_dir) -> None:
    """Chạy aligner (SPEC §12) và chèn đề xuất Info/Warning vào kết quả kiểm tra."""
    from .adapter import classify
    from .aligner import align_concepts

    concepts, rel_of = [], {}
    for rel, n in scan.notes.items():
        if not n.fm:
            continue
        c = classify(n.fm, n.name)
        if c.role == "concept":
            c.model.rel = rel
            concepts.append(c.model)
            rel_of.setdefault(c.model.name, rel)
    if not concepts:
        return
    try:
        cache = Cache(cache_dir, ttl_days=s.cache_ttl_days, refresh=bool(s.refresh))
        http = HttpClient(cache=cache, offline=bool(s.offline))
        scfg = SourceConfig(http=http, langs=tuple(langs), broader_props=s.broader_props,
                            local_file=None, offline=bool(s.offline))
        sources = make_sources(s.source, scfg)
    except Exception as exc:  # noqa: BLE001 - không chặn kiểm tra, NHƯNG phải hiện thành finding (không nuốt lỗi)
        log.warning("Align: không dựng được nguồn (%s)", exc)
        check.findings.append(Finding("ALIGN-FAIL", "Warning", "(align)",
                                      f"Không dựng được nguồn ngoài: {type(exc).__name__}: {exc}",
                                      "reason: align chưa chạy; kiểm --source/cấu hình rồi chạy lại"))
        return
    try:
        align = align_concepts(concepts, sources, s.lang, strict=bool(s.align_strict))
    except Exception as exc:  # noqa: BLE001
        log.warning("Align lỗi: %s", exc)
        check.findings.append(Finding("ALIGN-FAIL", "Warning", "(align)",
                                      f"Align dừng giữa chừng: {type(exc).__name__}: {exc}",
                                      "reason: kết quả align không đầy đủ"))
        return
    for f in align:
        ev = f.get("evidence") or {}
        sugg = "reason: %s | source=%s id=%s confidence=%s url=%s" % (
            ev.get("reason"), ev.get("source"), ev.get("id"), ev.get("confidence"), ev.get("url"))
        check.findings.append(Finding(f["rule"], f["severity"], rel_of.get(f["note"], f["note"]),
                                      f["message"], sugg))
    check.findings.sort(key=lambda x: (SEV_ORDER[x.severity], x.note, x.rule, x.message))
    log.info("Align: %d đề xuất", len(align))


def run(argv: list[str], http_factory=None) -> int:
    ns = build_parser().parse_args(argv)
    cli = {k: v for k, v in vars(ns).items() if v is not None and k != "config"}
    cwd = Path.cwd()
    cfg = {}
    if ns.config:
        cfg = load_config_file(resolve_path(ns.config, cwd))
    s = merge(cli, cfg)
    s.config = ns.config
    validate(s)
    logging.basicConfig(level=getattr(logging, s.log_level), format="%(levelname)s %(message)s", stream=sys.stderr, force=True)

    vault = Path(resolve_path(s.vault, cwd)).resolve() if s.vault else None
    if vault is not None and not vault.is_dir():
        raise DataError(f"Vault không tồn tại: {vault}")
    base = vault if vault else cwd
    out_root = resolve_path(s.out, base)
    jsonld_dir = resolve_path(s.jsonld_dir, base) if s.jsonld_dir else out_root / "graphs"
    report_dir = resolve_path(s.report_dir, base) if s.report_dir else out_root / "reports"
    patch_dir = resolve_path(s.patch_dir, base) if s.patch_dir else out_root / "patches"
    index_file = resolve_path(s.index_file, base) if s.index_file else out_root / "index.json"
    cache_dir = resolve_path(s.cache, cwd)
    for d in (jsonld_dir, report_dir, patch_dir, index_file.parent):
        check_output_path(d)
    if s.apply and s.approve == [] and not s.approve_all:
        log.warning("--apply không có --approve: không bản vá nào được áp dụng")
    if s.approve and not s.apply:
        log.warning("--approve chỉ có tác dụng khi dùng cùng --apply")

    # ---------- lệnh vault-native (SPEC §13) ----------
    if s.migrate_context:
        return _run_migrate_context(vault, s, report_dir, patch_dir)
    if s.check_export:
        return _run_check_export(vault, s, Path(resolve_path(s.check_export, cwd)))
    if s.export_vault:
        return _run_export_vault(vault, s, jsonld_dir)

    langs = []
    for x in [s.lang, "en", "vi"]:
        if x not in langs:
            langs.append(x)

    # ---------- graph ----------
    http = None
    stats_note = []
    graph_path: Path | None = None
    sources_used: list[str] = list(s.source)
    conflicts: list = []
    warnings: list = []
    graph_term = s.term
    truncated = False
    graph_info: dict = {}

    if s.graph or s.report_only:
        graph_path = resolve_path(s.graph, cwd) if s.graph else _find_existing_graph(jsonld_dir, s)
        if not Path(graph_path).is_file():
            raise DataError(f"Không thấy graph: {graph_path}")
    elif s.term or s.id:
        cache = Cache(cache_dir, ttl_days=s.cache_ttl_days, refresh=bool(s.refresh))
        http = http_factory(cache, s) if http_factory else HttpClient(cache=cache, offline=bool(s.offline))
        local_file = None
        if s.local_file:
            lf = resolve_path(s.local_file, base)
            if not lf.exists():
                alt = resolve_path(s.local_file, cwd)
                lf = alt if alt.exists() else lf
            local_file = lf
        scfg = SourceConfig(http=http, langs=langs, broader_props=s.broader_props, local_file=local_file,
                            offline=bool(s.offline))
        sources = make_sources(s.source, scfg)
        res = resolve(sources, s.term, s.lang, s.id, chooser=_chooser(bool(s.non_interactive)))
        log.info("Khái niệm: %s (%s) từ %s", res.candidate.label, res.candidate.id, res.source.name)
        raws, conflicts = fetch_all(sources, res, s.lang, s.depth, s.limit)
        graph_term = s.term or res.candidate.label
        graph = build_graph(raws, graph_term, s.lang, res.candidate.id, s.limit, langs, conflicts)
        conflicts = graph.conflicts
        allowed = load_vocab(resolve_path(s.schema_vocab, cwd)) if s.schema_vocab else (
            frozenset(s.allowed_schema_types) if s.allowed_schema_types else DEFAULT_ALLOWED)
        types = map_types(graph, allowed)
        ex = export(graph, types, jsonld_dir, index_file, [r.source for r in raws], turtle=bool(s.turtle))
        graph_path = ex.graph_path
        truncated = graph.truncated
        warnings += graph.warnings + list(http.stats.warnings)
        graph_info = {"concepts": ex.concepts, "relations": ex.relations, "sources": sorted(r.source for r in raws),
                      "stale": graph.stale, "truncated": graph.truncated, "cycles": len(graph.cycles),
                      "root": graph.root, "dropped_edges": graph.dropped_edges}
        print(f"Graph: {ex.concepts} khái niệm, {ex.relations} quan hệ -> {ex.graph_path}")
        print(f"Mạng: {http.stats.network_calls} yêu cầu, cache: {http.stats.cache_hits} lần dùng")
        for c in graph.conflicts:
            log.warning("%s %s", c["code"], c["message"])
        if graph.stale:
            log.warning("Một phần dữ liệu lấy từ cache cũ do lỗi mạng")

    graph_data = None
    if graph_path is not None:
        graph_data = load_graph_jsonld(graph_path)
        info = _index_info(index_file, graph_path)      # rỗng nếu graph này chưa có trong index
        if not graph_info:
            truncated = bool(info.get("truncated"))
            graph_info = {"concepts": len(graph_data["nodes"]), "relations": info.get("relations", 0),
                          "sources": info.get("sources", []), "stale": bool(info.get("stale")),
                          "truncated": truncated, "cycles": info.get("cycles", 0), "root": graph_data["root"]}
        graph_term = graph_term or info.get("term")

    # ---------- vault ----------
    exit_code = 0
    if vault is not None:
        allowed = DEFAULT_ALLOWED
        if s.schema_vocab:
            allowed = load_vocab(resolve_path(s.schema_vocab, cwd))
        elif s.allowed_schema_types:
            allowed = frozenset(s.allowed_schema_types)
        try:
            _registry = _resolve_registry(vault, s)
        except SkosError:
            _registry = None
        ccfg = CheckConfig(allowed_schema=allowed, langs=tuple(langs), exclude=tuple(s.exclude),
                           exclude_paths=(str(out_root), str(jsonld_dir), str(report_dir), str(patch_dir),
                                          str(index_file.parent)),
                           registry=_registry, top_max=s.top_concepts_max)
        scan = scan_vault(vault, ccfg)
        check = check_vault(scan, ccfg, graph_data, graph_truncated=truncated)
        if s.align:
            _add_align_findings(check, scan, s, langs, cache_dir)
        patches = [check.patches[k] for k in sorted(check.patches)]
        diff, diff_errors = build_diff(vault, patches)
        apply_result = None
        if s.apply:
            apply_result = apply_patches(vault, patches, s.approve if s.approve == "all" else set(s.approve))
            for pid, reason in apply_result.skipped:
                log.warning("Bỏ qua bản vá %s: %s", pid, reason)
            if apply_result.skipped:
                exit_code = 5
        report = build_report(term=graph_term, graph_file=(os.path.relpath(graph_path, vault).replace(os.sep, "/")
                                                          if graph_path and Path(graph_path).resolve().is_relative_to(vault)
                                                          else (str(graph_path) if graph_path else None)),
                              vault_name=vault.name, scan=scan, check=check, graph_info=graph_info,
                              conflicts=conflicts, warnings=warnings, apply_result=apply_result,
                              diff_errors=diff_errors)
        atomic_write_text(report_dir / "validation.json", dumps_json(report))
        atomic_write_text(report_dir / "validation.md", render_markdown(report))
        atomic_write_text(patch_dir / "proposed_changes.diff", diff)
        atomic_write_text(patch_dir / "patches.json", dumps_json({"schema_version": "1.0", "patches": report["patches"]}))
        c = report["counts"]
        print(f"Vault: {len(scan.notes)} note, {check.concept_notes} khái niệm. "
              f"Error {c['Error']}, Warning {c['Warning']}, Info {c['Info']}. Bản vá đề xuất: {len(patches)}")
        print(f"Báo cáo: {report_dir / 'validation.md'}")
        if s.apply and apply_result is not None:
            print(f"Đã áp dụng {len(apply_result.applied)} bản vá")
        if exit_code == 0 and ((s.fail_on == "error" and c["Error"]) or
                               (s.fail_on == "warning" and (c["Error"] or c["Warning"]))):
            exit_code = 1

    if s.check_gitignore:
        from .gitcheck import check_paths

        for m in check_paths([jsonld_dir, report_dir, patch_dir, index_file.parent, cache_dir]):
            print(m, file=sys.stderr)
    return exit_code


def main(argv: list[str] | None = None, http_factory=None) -> int:
    try:
        return run(list(sys.argv[1:] if argv is None else argv), http_factory)
    except AmbiguousError as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        print(json.dumps({"candidates": exc.candidates}, ensure_ascii=False, indent=2))
        return exc.exit_code
    except NotFoundError as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        if exc.suggestions:
            print("Gợi ý gần đúng:", file=sys.stderr)
            for c in exc.suggestions:
                print(f"  {c['id']} — {c['label']}: {c['description']}", file=sys.stderr)
            print(json.dumps({"suggestions": exc.suggestions}, ensure_ascii=False, indent=2))
        return exc.exit_code
    except SkosError as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return exc.exit_code
    except KeyboardInterrupt:
        return 130
    except Exception as exc:  # lỗi không lường trước
        logging.getLogger("skospipe").exception("Lỗi nội bộ")
        print(f"LỖI NỘI BỘ: {exc.__class__.__name__}: {exc}", file=sys.stderr)
        return 70
