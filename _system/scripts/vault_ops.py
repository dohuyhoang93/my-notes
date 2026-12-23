#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vault_ops.py — công cụ vận hành vault "hoang's vault".

Nguyên tắc: registry (_system/registry/vault.yaml) là nguồn sự thật duy nhất;
mọi số liệu, danh mục sinh từ registry + quét vault thật; audit trả mã thoát
khác 0 khi có lỗi để dùng làm cổng kiểm tra (commit gate).

Lệnh:
  python -X utf8 _system/scripts/vault_ops.py sync
  python -X utf8 _system/scripts/vault_ops.py metrics
  python -X utf8 _system/scripts/vault_ops.py audit [--strict]
  python -X utf8 _system/scripts/vault_ops.py rename "Tên cũ" "Tên mới"
"""
from __future__ import annotations

import argparse
import collections
import datetime
import json
import pathlib
import re
import subprocess
import sys

try:
    import yaml
except Exception:  # pragma: no cover
    yaml = None

VAULT = pathlib.Path(__file__).resolve().parents[2]
REGISTRY_PATH = VAULT / "_system" / "registry" / "vault.yaml"
POLICY_PATH = VAULT / "_system" / "policy" / "policy.yaml"
GENERATED = VAULT / "_system" / "generated"
TEMPLATE_PATH = VAULT / "_system" / "templates" / "Schema-SKOS-Templater.md"
PIPELINE_SCHEMES = VAULT / "_system" / "skos-pipeline" / "schemes.yaml"
AGENTS_PATH = VAULT / "AGENTS.md"
CHANGELOG_PATH = VAULT / "_system" / "changelog.md"

META_FILES = {"AGENTS", "handoff"}
DEPTH_WARN_WORDS = 450

# --------------------------------------------------------------------------- #
# Parsing helpers
# --------------------------------------------------------------------------- #

def read_text(p: pathlib.Path) -> str:
    return p.read_bytes().decode("utf-8-sig", errors="replace").replace("\r\n", "\n")


def parse_fm(text: str):
    """Parse frontmatter YAML-like của vault (chịu được legacy, templater)."""
    if not text.startswith("---"):
        return None, text
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return None, text
    raw = m.group(1)
    body = text[m.end():]
    
    # Try PyYAML first (handles nested maps, lists properly)
    try:
        data = yaml.safe_load(raw)
        if data is not None:
            return data, body
    except yaml.YAMLError:
        pass
    
    # Fallback to custom parser for legacy/templater content
    data = {}
    cur = None
    lines = raw.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        # List item
        if re.match(r"^\s*-\s+", line) and cur:
            v = line.strip()[2:].strip().strip('"').strip("'")
            if isinstance(data.get(cur), list):
                data[cur].append(v)
            else:
                data[cur] = [v]
            i += 1
            continue
        # Nested map (indented) - skip for now, but don't set parent to None
        if line.startswith(" "):
            i += 1
            continue
        mm = re.match(r"^[\"']?([A-Za-z0-9_:@\-\.]+)[\"']?:\s*(.*)$", line)
        if mm:
            k, v = mm.group(1), mm.group(2).strip()
            cur = k
            if v == "":
                # Check if next non-empty line is indented (nested map)
                data[k] = None
            elif v == "[]":
                data[k] = []
            elif v.startswith("[") and v.endswith("]"):
                inner = v[1:-1].strip()
                data[k] = [x.strip().strip('"').strip("'") for x in inner.split(",")] if inner else []
            else:
                data[k] = v.strip('"').strip("'")
        i += 1
    
    # Post-process: convert None values that have indented children to empty dict
    # (This is a best-effort fix for nested maps)
    return data, body


def as_list(v):
    if v is None:
        return []
    if isinstance(v, list):
        return v
    return [v]


def strip_link(x) -> str:
    x = re.sub(r"\[\[|\]\]", "", str(x))
    x = x.split("|")[0].split("#")[0].strip()
    x = x.replace("\\", "/")
    if "/" in x:
        x = x.rsplit("/", 1)[1]
    for ext in (".md", ".txt", ".png"):
        if x.lower().endswith(ext):
            x = x[: -len(ext)]
    return x


def words(body: str) -> int:
    return len(re.findall(r"\S+", body))


def load_yaml(p: pathlib.Path):
    if yaml is None:
        raise SystemExit("Thiếu PyYAML. Cài: pip install pyyaml")
    return yaml.safe_load(read_text(p))


def registry():
    return load_yaml(REGISTRY_PATH)


def valid_labels(reg=None) -> set:
    reg = reg or registry()
    return {s["label"] for s in reg["schemes"]}


def scheme_map(reg=None):
    reg = reg or registry()
    return {s["label"]: s for s in reg["schemes"]}


# --------------------------------------------------------------------------- #
# Scan vault
# --------------------------------------------------------------------------- #

def scan():
    reg = registry()
    root_md = sorted(p for p in VAULT.glob("*.md") if p.is_file())
    notes = []
    for p in root_md:
        text = read_text(p)
        fm, body = parse_fm(text)
        rec = {"path": p, "stem": p.stem, "fm": fm, "body": body, "text": text}
        if fm is None:
            rec["layer"] = "meta" if p.stem in META_FILES else "unclassified"
        else:
            tys = " ".join(as_list(fm.get("@type")))
            if "CollectionPage" in tys:
                rec["layer"] = "dashboard" if p.stem.startswith("00 - ") else "moc"
            elif "DefinedTerm" in tys or "Concept" in tys:
                rec["layer"] = "concept"
            elif any(k in tys for k in ("Article", "HowTo", "Report")):
                rec["layer"] = "document"
            else:
                rec["layer"] = "unclassified"
            rec["scheme"] = fm.get("skos:inScheme") if rec["layer"] == "concept" else fm.get("genre")
        rec["words"] = words(body)
        notes.append(rec)
    return notes, reg


# Thư mục công cụ/môi trường KHÔNG phải nội dung vault, không được làm "đích link hợp lệ"
# (_system/skos-pipeline chứa ~1.600 file .py/.pyc của môi trường Python).
NON_CONTENT_DIRS = {"skos-pipeline", "__pycache__", ".venv", "venv", "node_modules", "site-packages"}


def all_vault_files():
    """Tập đích link hợp lệ theo ngữ nghĩa Obsidian.

    stems: tên (không đuôi) của các note .md — link không đuôi chỉ trỏ tới note .md.
    rels : đường dẫn tương đối của mọi tệp, cộng thêm tên tệp (có đuôi) của tệp không phải .md;
           tệp đính kèm chỉ hợp lệ khi link ghi rõ đuôi, ví dụ [[ảnh.png]].
    """
    stems = set()
    rels = set()
    for p in VAULT.rglob("*"):
        if not p.is_file():
            continue
        parts = set(p.parts)
        if ".git" in parts or ".obsidian" in parts or parts & NON_CONTENT_DIRS:
            continue
        rels.add(p.relative_to(VAULT).as_posix())
        if p.suffix.lower() == ".md":
            stems.add(p.stem)
        else:
            rels.add(p.name)
    return stems, rels


WIKILINK_RE = re.compile(r"\[\[([^\]\|#]+)(?:[#\|][^\]]*)?\]\]")

# Khóa frontmatter KHÔNG quét link ở A-09 (broader/narrower do A-08 kiểm; @context không có link)
FM_LINK_SKIP_KEYS = {"@context", "skos:broader", "skos:narrower"}
# Khóa chứa danh sách link: giá trị lồng nhau ở đây gần như chắc chắn là lỗi thiếu nháy
FM_LINK_LIST_KEYS = ("skos:broader", "skos:narrower", "skos:related", "mentions", "isPartOf", "hasPart")
# required_fields đã có luật riêng (A-02/A-03/A-05) nên A-11 không báo trùng
A11_SKIP_FIELDS = {"identifier", "dateCreated", "dateModified", "creativeWorkStatus"}


def _flatten(v):
    """Duỗi giá trị frontmatter (chuỗi / list / list lồng / dict) thành dãy giá trị đơn."""
    if v is None:
        return
    if isinstance(v, dict):
        for x in v.values():
            yield from _flatten(x)
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from _flatten(x)
    else:
        yield v


def extract_links(body: str):
    b = re.sub(r"```.*?```", "", body, flags=re.S)
    b = re.sub(r"`[^`\n]*`", "", b)
    return [m.group(1).strip() for m in WIKILINK_RE.finditer(b) if m.group(1).strip()]


def link_target_exists(target: str, stems: set, rels: set) -> bool:
    t = target.replace("\\", "/")
    if t in rels or (t + ".md") in rels:        # đường dẫn đầy đủ (kể cả tệp đính kèm có đuôi)
        return True
    base = t.rsplit("/", 1)[-1]
    if base.lower().endswith(".md"):
        return base[:-3] in stems
    if base in rels:                            # tệp đính kèm: phải ghi rõ đuôi (.png, .txt, ...)
        return True
    return base in stems                        # link không đuôi chỉ trỏ tới note .md


# --------------------------------------------------------------------------- #
# Audit
# --------------------------------------------------------------------------- #

def audit(strict=False):
    notes, reg = scan()
    labels = valid_labels(reg)
    stems, rels = all_vault_files()
    errors, warnings = [], []

    def err(rule, f, msg):
        errors.append({"rule": rule, "file": f, "message": msg})

    def warn(rule, f, msg):
        warnings.append({"rule": rule, "file": f, "message": msg})

    # 1. classification & layer fields
    for rec in notes:
        f = rec["path"].name
        layer = rec["layer"]
        if layer == "unclassified":
            err("A-01", f, "Không phân loại được @type (không phải concept/document/moc/dashboard/meta)")
            continue
        if layer == "meta":
            continue
        fm = rec["fm"]
        if not fm.get("identifier"):
            err("A-02", f, "Thiếu identifier (ID ổn định)")
        if not re.match(r"^\d{14}$", str(fm.get("identifier", ""))):
            warn("A-02", f, f"identifier không đúng dạng 14 chữ số: {fm.get('identifier')}")
        for k in ("dateCreated", "dateModified"):
            if not fm.get(k):
                err("A-03", f, f"Thiếu {k}")
        kw, tg = as_list(fm.get("keywords")), as_list(fm.get("tags"))
        if kw != tg:
            err("A-04", f, f"keywords != tags ({kw} vs {tg})")
        st = fm.get("creativeWorkStatus")
        if st not in reg["statuses"]:
            err("A-05", f, f"creativeWorkStatus không hợp lệ: {st}")

    # 2. duplicate identifiers
    ids = collections.defaultdict(list)
    for rec in notes:
        if rec["layer"] in ("meta", "unclassified") or not rec["fm"]:
            continue
        ident = rec["fm"].get("identifier")
        if ident:
            ids[str(ident)].append(rec["path"].name)
    for ident, files in ids.items():
        if len(files) > 1:
            err("A-06", ", ".join(files), f"Trùng identifier {ident}")

    # 3. schemes
    concepts = [n for n in notes if n["layer"] == "concept"]
    docs = [n for n in notes if n["layer"] == "document"]
    mocs = [n for n in notes if n["layer"] == "moc"]
    for rec in concepts:
        s = rec["fm"].get("skos:inScheme")
        if s not in labels:
            err("A-07", rec["path"].name, f"skos:inScheme không có trong registry: {s}")
    for rec in docs:
        s = rec["fm"].get("genre")
        if s not in labels:
            err("A-07", rec["path"].name, f"genre không có trong registry: {s}")

    # 4. SKOS broader/narrower symmetry
    by_name = {n["stem"]: n for n in concepts}
    for rec in concepts:
        f = rec["path"].name
        for key, inverse in (("skos:broader", "skos:narrower"), ("skos:narrower", "skos:broader")):
            for t in as_list(rec["fm"].get(key)):
                name = strip_link(t)
                if name not in by_name:
                    err("A-08", f, f"{key} trỏ tới khái niệm không tồn tại: {name}")
                    continue
                back = [strip_link(x) for x in as_list(by_name[name]["fm"].get(inverse))]
                if rec["stem"] not in back:
                    err("A-08", f, f"{key} -> {name} nhưng {name} không có {inverse} ngược lại")

    # 5. wikilinks trong thân bài
    broken_links = []
    for rec in notes:
        if rec["layer"] in ("meta", "unclassified"):
            continue
        for tgt in extract_links(rec["body"]):
            if not link_target_exists(tgt, stems, rels):
                broken_links.append({"file": rec["path"].name, "target": tgt})
    for b in broken_links:
        err("A-09", b["file"], f"wikilink gãy: [[{b['target']}]]")

    # 5b. wikilink trong FRONTMATTER (mentions/isPartOf/hasPart/skos:related/...).
    #     skos:broader/narrower do A-08 kiểm; @context không chứa link.
    fm_broken = []
    for rec in notes:
        if rec["layer"] in ("meta", "unclassified") or not rec["fm"]:
            continue
        for key, val in rec["fm"].items():
            if key in FM_LINK_SKIP_KEYS:
                continue
            for item in _flatten(val):
                for m in WIKILINK_RE.finditer(str(item)):
                    t = m.group(1).strip()
                    if t and not link_target_exists(t, stems, rels):
                        fm_broken.append({"file": rec["path"].name, "key": key, "target": t})
    for b in fm_broken:
        err("A-09", b["file"], f"wikilink gãy trong frontmatter ({b['key']}): [[{b['target']}]]")

    # 5c. khóa frontmatter bắt buộc theo registry (A-11) và giá trị lồng nhau ở khóa liên kết (A-12).
    #     Note archived chỉ đọc (AGENTS.md §4.4) nên được miễn.
    for rec in notes:
        layer = rec["layer"]
        fm = rec["fm"]
        if layer not in reg["layers"] or not fm or fm.get("creativeWorkStatus") == "archived":
            continue
        f = rec["path"].name
        for k in reg["layers"][layer].get("required_fields", []):
            if k in A11_SKIP_FIELDS or k in fm:
                continue
            typo = k.replace(":", ".")
            hint = f"; có khóa sai chính tả `{typo}` — đổi thành `{k}`" if typo in fm else ""
            err("A-11", f, f"thiếu khóa frontmatter bắt buộc `{k}`{hint}")
        for k in fm:
            if re.match(r"^skos\.", str(k)):
                err("A-11", f, f"khóa `{k}` sai chính tả — dùng `{str(k).replace('.', ':', 1)}`")
        for k in FM_LINK_LIST_KEYS:
            if any(isinstance(x, (list, dict)) for x in as_list(fm.get(k))):
                err("A-12", f, f"`{k}` chứa danh sách lồng nhau (thường do thiếu nháy quanh '[[...]]')")

    # 6. MOC membership
    members = set()
    for rec in mocs:
        for x in as_list(rec["fm"].get("hasPart")):
            members.add(strip_link(x))
    for rec in concepts + docs:
        if rec["fm"].get("creativeWorkStatus") == "archived":
            continue
        if rec["stem"] not in members:
            err("A-10", rec["path"].name, "Note không nằm trong hasPart của MOC nào")

    # 7. archived / evergreen policy (P-03)
    for rec in notes:
        st = rec["fm"].get("creativeWorkStatus") if rec["fm"] else None
        if st == "archived":
            head = "\n".join(rec["body"].splitlines()[:25])
            if "[!warning]" not in head and "bị thay thế" not in head:
                warn("P-03", rec["path"].name, "archived nhưng thiếu callout cảnh báo thay thế trong 25 dòng đầu")
        if st == "evergreen":
            ev = as_list(rec["fm"].get("evidence")) + as_list(rec["fm"].get("source"))
            rev = rec["fm"].get("reviewedBy") or rec["fm"].get("approvedBy")
            if not ev and not rev:
                warn("P-03", rec["path"].name, "evergreen nhưng thiếu source/evidence/reviewedBy")

    # 8. depth/quality warning (ngưỡng từ phản hồi người dùng)
    shallow = []
    for rec in concepts:
        if rec["fm"].get("creativeWorkStatus") == "archived":
            continue
        if rec["words"] < DEPTH_WARN_WORDS:
            shallow.append((rec["words"], rec["path"].name))
            warn("Q-01", rec["path"].name, f"Thân bài ngắn ({rec['words']} từ < {DEPTH_WARN_WORDS}); cần ví dụ/ẩn dụ/so sánh/tầng trừu tượng")
    shallow.sort()

    # 9. policy: protected paths có thay đổi nội dung thật không?
    protected_changed = protected_changes(reg)
    for item in protected_changed:
        warn("P-01", item["file"], f"Protected path ({item['area']}) có thay đổi nội dung so với HEAD")

    report = {
        "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "vault": str(VAULT),
        "counts": {
            "root_md": len(notes),
            "concepts": len(concepts),
            "documents": len(docs),
            "mocs": len(mocs),
            "dashboard": sum(1 for n in notes if n["layer"] == "dashboard"),
            "meta": sum(1 for n in notes if n["layer"] == "meta"),
            "unclassified": sum(1 for n in notes if n["layer"] == "unclassified"),
        },
        "errors": errors,
        "warnings": warnings,
        "summary": {
            "errors": len(errors),
            "warnings": len(warnings),
            "broken_links": len(broken_links),
            "frontmatter_broken_links": len(fm_broken),
            "shallow_concepts": len(shallow),
        },
    }
    GENERATED.mkdir(parents=True, exist_ok=True)
    (GENERATED / "audit-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"audit: {len(errors)} errors, {len(warnings)} warnings "
          f"(broken_links={len(broken_links)}, frontmatter_broken_links={len(fm_broken)}, "
          f"shallow_concepts={len(shallow)})")
    for e in errors[:40]:
        print(f"  ERROR [{e['rule']}] {e['file']}: {e['message']}")
    if len(errors) > 40:
        print(f"  ... +{len(errors) - 40} errors nữa (xem audit-report.json)")
    wr = collections.Counter(w["rule"] for w in warnings)
    for rule, cnt in sorted(wr.items()):
        print(f"  WARN  [{rule}] x{cnt}")
    if strict and warnings:
        return 1
    return 1 if errors else 0


def protected_changes(reg):
    """Dùng git (nếu có) để phát hiện sửa nội dung protected paths."""
    protected = list(reg.get("protected_paths", {}).get("read_only", [])) + [".obsidian"]
    out = set()
    for args in (["git", "diff", "--name-only"], ["git", "diff", "--cached", "--name-only"]):
        try:
            r = subprocess.run(args, cwd=VAULT, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=30)
            if r.returncode != 0:
                continue
            for line in r.stdout.splitlines():
                line = line.strip().strip('"')
                if not line:
                    continue
                for area in protected:
                    if line.startswith(area + "/") or line == area:
                        out.add((area, line))
        except Exception:
            pass
    return [{"area": a, "file": f} for a, f in sorted(out)]


# --------------------------------------------------------------------------- #
# Metrics
# --------------------------------------------------------------------------- #

def metrics():
    notes, reg = scan()
    stems, rels = all_vault_files()
    concepts = [n for n in notes if n["layer"] == "concept"]
    docs = [n for n in notes if n["layer"] == "document"]
    mocs = [n for n in notes if n["layer"] == "moc"]
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")

    all_md = [p for p in VAULT.rglob("*.md")
              if ".git" not in p.parts and ".obsidian" not in p.parts]
    def count_dir(d):
        base = VAULT / d
        if not base.exists():
            return {"md": 0, "all": 0}
        return {
            "md": sum(1 for p in base.rglob("*.md")),
            "all": sum(1 for p in base.rglob("*") if p.is_file()),
        }

    by_scheme = collections.defaultdict(list)
    for c in concepts:
        by_scheme[c["fm"].get("skos:inScheme")].append(c)
    scheme_rows = []
    for s in reg["schemes"]:
        label = s["label"]
        arr = by_scheme.get(label, [])
        ws = [c["words"] for c in arr]
        scheme_rows.append({
            "label": label, "tag": s["tag"], "count": len(arr),
            "avg_words": round(sum(ws) / len(ws)) if ws else 0,
            "min_words": min(ws) if ws else 0,
            "max_words": max(ws) if ws else 0,
        })

    statuses = collections.Counter((n["fm"] or {}).get("creativeWorkStatus", "(none)")
                                   for n in notes if n["layer"] in ("concept", "document", "moc"))
    moc_sizes = [{"name": m["stem"], "hasPart": len(as_list(m["fm"].get("hasPart")))} for m in mocs]
    shortest = sorted(({"name": c["stem"], "words": c["words"],
                        "scheme": c["fm"].get("skos:inScheme"),
                        "status": c["fm"].get("creativeWorkStatus")} for c in concepts),
                      key=lambda x: (x["words"], x["name"]))[:20]

    broken = []
    for n in notes:
        if n["layer"] in ("meta", "unclassified"):
            continue
        for t in extract_links(n["body"]):
            if not link_target_exists(t, stems, rels):
                broken.append({"file": n["path"].name, "target": t})
    missing_moc = [n["path"].name for n in concepts + docs
                   if (n["fm"] or {}).get("creativeWorkStatus") != "archived" and not any(
                       n["stem"] == strip_link(x) for m in mocs for x in as_list(m["fm"].get("hasPart")))]

    data = {
        "generated_at": now,
        "root_notes": len(notes),
        "layers": {
            "concept": len(concepts), "document": len(docs), "moc": len(mocs),
            "dashboard": sum(1 for n in notes if n["layer"] == "dashboard"),
            "meta": sum(1 for n in notes if n["layer"] == "meta"),
            "unclassified": sum(1 for n in notes if n["layer"] == "unclassified"),
        },
        "all_md": len(all_md),
        "dirs": {d: count_dir(d) for d in ("_source", "_support", "Clippings", "_system")},
        "statuses": dict(statuses),
        "schemes": scheme_rows,
        "shortest": shortest,
        "mocs": moc_sizes,
        "broken_links": broken,
        "not_in_moc": missing_moc,
    }
    GENERATED.mkdir(parents=True, exist_ok=True)
    (GENERATED / "metrics.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    L = []
    L.append("# Vault metrics (tự động sinh — KHÔNG sửa tay)")
    L.append("")
    L.append(f"- Sinh lúc: `{now}`")
    L.append(f"- Script: `_system/scripts/vault_ops.py metrics` (nguồn: registry + quét vault)")
    L.append("- AGENTS.md chỉ được trỏ tới file này, không chép số liệu viết tay.")
    L.append("")
    L.append("## Tổng quan")
    L.append("")
    L.append(f"- File `.md` toàn vault (trừ `.git`/`.obsidian`): **{len(all_md)}**")
    L.append(f"- Note ở root (nội dung sống + meta): **{len(notes)}**")
    L.append(f"  - Khái niệm Lớp 1: **{len(concepts)}**")
    L.append(f"  - Tài liệu Lớp 2: **{len(docs)}**")
    L.append(f"  - MOC: **{len(mocs)}**")
    L.append(f"  - Dashboard: **{sum(1 for n in notes if n['layer'] == 'dashboard')}**")
    L.append(f"  - Meta (`AGENTS.md`, `handoff.md`): **{sum(1 for n in notes if n['layer'] == 'meta')}**")
    L.append("")
    L.append("## Thư mục nguồn / phụ trợ / hệ thống")
    L.append("")
    L.append("| Thư mục | File `.md` | Tổng file |")
    L.append("|---|---:|---:|")
    for d, c in data["dirs"].items():
        L.append(f"| `{d}/` | {c['md']} | {c['all']} |")
    L.append("")
    L.append("## Trạng thái (`creativeWorkStatus`)")
    L.append("")
    for k, v in sorted(statuses.items()):
        L.append(f"- `{k}`: {v}")
    L.append("")
    L.append("## Phân bố khái niệm theo 18 lĩnh vực (từ registry)")
    L.append("")
    L.append("| # | Lĩnh vực (label) | tag | Số khái niệm | Từ TB | Min | Max |")
    L.append("|---:|---|---|---:|---:|---:|---:|")
    for i, row in enumerate(scheme_rows, 1):
        L.append(f"| {i} | {row['label']} | `{row['tag']}` | {row['count']} | {row['avg_words']} | {row['min_words']} | {row['max_words']} |")
    L.append("")
    L.append("## MOC và số thành viên (`hasPart`)")
    L.append("")
    L.append("| MOC | hasPart |")
    L.append("|---|---:|")
    for m in sorted(moc_sizes, key=lambda x: x["name"]):
        L.append(f"| {m['name']} | {m['hasPart']} |")
    L.append("")
    L.append("## Sức khoẻ liên kết & MOC")
    L.append("")
    L.append(f"- Wikilink gãy thực: **{len(broken)}**")
    L.append(f"- Note nội dung không thuộc MOC nào (trừ archived): **{len(missing_moc)}**")
    if missing_moc:
        for n in missing_moc:
            L.append(f"  - {n}")
    L.append("")
    L.append("## 20 khái niệm ngắn nhất (ưu tiên viết sâu)")
    L.append("")
    L.append("| Khái niệm | Từ | Lĩnh vực | Trạng thái |")
    L.append("|---|---:|---|---|")
    for r in shortest:
        L.append(f"| {r['name']} | {r['words']} | {r['scheme']} | {r['status']} |")
    L.append("")
    (GENERATED / "metrics.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"metrics: root={len(notes)} concepts={len(concepts)} docs={len(docs)} mocs={len(mocs)} all_md={len(all_md)}")
    print("wrote", GENERATED / "metrics.md")


# --------------------------------------------------------------------------- #
# Sync generated views + managed blocks
# --------------------------------------------------------------------------- #

def replace_managed(text: str, start: str, end: str, inner: str) -> str:
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    block = start + "\n" + inner.rstrip("\n") + "\n" + end
    if pat.search(text):
        return pat.sub(lambda _m: block, text, count=1)
    return text


def sync():
    notes, reg = scan()
    concepts = [n for n in notes if n["layer"] == "concept"]
    docs = [n for n in notes if n["layer"] == "document"]
    mocs = [n for n in notes if n["layer"] == "moc"]
    GENERATED.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    changed = []

    # 1. taxonomy generated view
    by_name = {c["stem"]: c for c in concepts}
    children = collections.defaultdict(list)
    roots_by_scheme = collections.defaultdict(list)
    for c in concepts:
        parents = [strip_link(x) for x in as_list(c["fm"].get("skos:broader"))]
        parents = [p for p in parents if p in by_name]
        if not parents:
            roots_by_scheme[c["fm"].get("skos:inScheme")].append(c["stem"])
        for p in parents:
            children[p].append(c["stem"])
    for k in children:
        children[k].sort()

    def render_tree(name, depth, lines):
        lines.append("  " * depth + f"- {name} `[{by_name[name]['fm'].get('creativeWorkStatus')}]`")
        for ch in children.get(name, []):
            render_tree(ch, depth + 1, lines)

    tl = ["# Cây phân cấp SKOS (tự động sinh — KHÔNG sửa tay)", "",
          f"- Sinh lúc: `{now}`", "- Nguồn: frontmatter `skos:broader`/`skos:narrower` + `skos:inScheme`.", ""]
    used_scheme_labels = set()
    for s in reg["schemes"]:
        label = s["label"]
        roots = sorted(roots_by_scheme.get(label, []))
        if not roots and label == "Inbox":
            continue
        used_scheme_labels.add(label)
        tl.append(f"## {label} ({s['tag']}) — {len(roots)} top concept" if False else f"## {label} ({s['tag']})")
        tl.append("")
        for r in roots:
            render_tree(r, 0, tl)
        tl.append("")
    missing = [s["label"] for s in reg["schemes"] if s["label"] not in used_scheme_labels and not s.get("exception")]
    tl.append("## Lĩnh vực chưa có khái niệm Lớp 1")
    tl.append("")
    tl.append(", ".join(missing) if missing else "(không có)")
    tl.append("")
    (GENERATED / "taxonomy.md").write_text("\n".join(tl), encoding="utf-8")
    changed.append("_system/generated/taxonomy.md")

    # 2. inventory generated view
    il = ["# Danh mục note (tự động sinh — KHÔNG sửa tay)", "", f"- Sinh lúc: `{now}`", ""]
    il += ["## Tài liệu Lớp 2", "", "| Ghi chú | @type | genre | Trạng thái | Từ |", "|---|---|---|---|---:|"]
    for d in sorted(docs, key=lambda x: x["stem"]):
        typ = d["fm"].get("@type")
        if isinstance(typ, list):
            typ = ", ".join(str(t) for t in typ)
        il.append(f"| {d['stem']} | {typ} | {d['fm'].get('genre')} | {d['fm'].get('creativeWorkStatus')} | {d['words']} |")
    il += ["", "## MOC", "", "| MOC | hasPart | creativeWorkStatus |", "|---|---:|---|"]
    for m in sorted(mocs, key=lambda x: x["stem"]):
        il.append(f"| {m['stem']} | {len(as_list(m['fm'].get('hasPart')))} | {m['fm'].get('creativeWorkStatus')} |")
    il += ["", "## Khái niệm Lớp 1", "", "| Khái niệm | inScheme | broader | creativeWorkStatus | Từ |", "|---|---|---|---|---:|"]
    for c in sorted(concepts, key=lambda x: x["stem"]):
        br = ", ".join(strip_link(x) for x in as_list(c["fm"].get("skos:broader"))) or "—"
        il.append(f"| {c['stem']} | {c['fm'].get('skos:inScheme')} | {br} | {c['fm'].get('creativeWorkStatus')} | {c['words']} |")
    il.append("")
    (GENERATED / "inventory.md").write_text("\n".join(il), encoding="utf-8")
    changed.append("_system/generated/inventory.md")

    # 3. managed block in AGENTS.md: metrics snapshot + schemes table
    statuses = collections.Counter((n["fm"] or {}).get("creativeWorkStatus", "(none)")
                                   for n in notes if n["layer"] in ("concept", "document", "moc"))
    all_md = [p for p in VAULT.rglob("*.md") if ".git" not in p.parts and ".obsidian" not in p.parts]
    snap = [
        f"**Số liệu sinh tự động lúc `{now}`** (đừng sửa tay; chạy `python -X utf8 _system/scripts/vault_ops.py sync`):",
        "",
        f"- File `.md` toàn vault: **{len(all_md)}**; note ở root: **{len(notes)}**",
        f"- Khái niệm Lớp 1: **{len(concepts)}** · Tài liệu Lớp 2: **{len(docs)}** · MOC: **{len(mocs)}**"
        f" · Dashboard: **{sum(1 for n in notes if n['layer'] == 'dashboard')}**",
        "- Trạng thái khái niệm: " + ", ".join(f"`{k}`={v}" for k, v in sorted(statuses.items())),
        "- Chi tiết: `_system/generated/metrics.md`, cây SKOS: `_system/generated/taxonomy.md`, danh mục: `_system/generated/inventory.md`",
    ]
    agents = read_text(AGENTS_PATH)
    agents2 = replace_managed(agents, "<!-- BEGIN GENERATED:metrics -->", "<!-- END GENERATED:metrics -->",
                              "\n".join(snap))
    if agents2 != agents:
        AGENTS_PATH.write_text(agents2, encoding="utf-8")
        changed.append("AGENTS.md (metrics block)")

    schemes_md = [
        "| # | Lĩnh vực (`genre` / `skos:inScheme`) | Mã (`tag`) | ID registry |",
        "|---:|---|---|---|",
    ]
    for s in reg["schemes"]:
        schemes_md.append(f"| {s['index']} | {s['label']} | `{s['tag']}` | `{s['id']}` |")
    schemes_md.append("")
    schemes_md.append("Nguồn duy nhất: `_system/registry/vault.yaml`. Không sửa tay danh sách này; chạy `sync`.")
    agents3 = replace_managed(agents2, "<!-- BEGIN GENERATED:schemes -->", "<!-- END GENERATED:schemes -->",
                              "\n".join(schemes_md))
    if agents3 != agents2:
        AGENTS_PATH.write_text(agents3, encoding="utf-8")
        changed.append("AGENTS.md (schemes block)")

    # 4. template domains block
    if TEMPLATE_PATH.exists():
        tpl = read_text(TEMPLATE_PATH)
        dom_lines = [
            "// Sinh từ _system/registry/vault.yaml — KHÔNG sửa tay; chạy vault_ops.py sync",
            "const domains = [",
        ]
        for s in reg["schemes"]:
            if s.get("exception"):
                continue
            dom_lines.append(
                f'  {{ label: "{s["index"]}. {s["vi"]}", genre: "{s["label"]}", docType: "{s["docType"]}", tag: "{s["tag"]}" }},'
            )
        dom_lines.append("];")
        new_tpl = replace_managed(tpl, "// BEGIN GENERATED:schemes", "// END GENERATED:schemes",
                                  "\n".join(dom_lines))
        if new_tpl != tpl:
            TEMPLATE_PATH.write_text(new_tpl, encoding="utf-8")
            changed.append("_system/templates/Schema-SKOS-Templater.md")

    # 5. skos-pipeline/schemes.yaml derived from registry
    if PIPELINE_SCHEMES.exists():
        lines = ["version: 1", "schemes: # SINH TỰ ĐỘNG từ _system/registry/vault.yaml — không sửa tay"]
        for s in reg["schemes"]:
            lines.append(
                f'  - {{id: {s["id"]}, label: "{s["label"]}", prefLabel: {{en: "{s["label"]}", vi: "{s["vi"]}"}}}}'
            )
        new_pl = "\n".join(lines) + "\n"
        old_pl = read_text(PIPELINE_SCHEMES).replace("\r\n", "\n")
        if new_pl != old_pl:
            PIPELINE_SCHEMES.write_text(new_pl, encoding="utf-8")
            changed.append("_system/skos-pipeline/schemes.yaml")

    # 6. report
    print("sync:")
    for c in changed:
        print("  updated", c)
    if not changed:
        print("  (không có thay đổi)")
    return 0


def check_sync():
    """Kiểm tra bản sao danh mục scheme khớp registry (không ghi file)."""
    reg = registry()
    problems = []
    # template block
    tpl = read_text(TEMPLATE_PATH)
    for s in reg["schemes"]:
        if s.get("exception"):
            continue
        if f'genre: "{s["label"]}"' not in tpl:
            problems.append(f"template thiếu scheme {s['label']}")
    # pipeline schemes
    if PIPELINE_SCHEMES.exists():
        pl = read_text(PIPELINE_SCHEMES)
        for s in reg["schemes"]:
            if f'id: {s["id"]}, label: "{s["label"]}"' not in pl:
                problems.append(f"skos-pipeline/schemes.yaml thiếu {s['id']}")
    if problems:
        print("check-sync: FAIL")
        for p in problems:
            print("  -", p)
        return 1
    print("check-sync: OK (template + skos-pipeline/schemes.yaml khớp registry)")
    return 0


# --------------------------------------------------------------------------- #
# Safe rename by stable ID (updates all wikilinks)
# --------------------------------------------------------------------------- #

def rename(old: str, new: str):
    old_p = VAULT / (old + ".md")
    new_p = VAULT / (new + ".md")
    if not old_p.exists():
        print(f"rename: không tìm thấy {old_p.name}")
        return 1
    if new_p.exists():
        print(f"rename: đích đã tồn tại {new_p.name}")
        return 1
    fm, _ = parse_fm(read_text(old_p))
    old_p.rename(new_p)
    updated = []
    link_re = re.compile(r"(\[\[)" + re.escape(old) + r"(\s*(?:\||#)[^\]]*)?\]\]")
    plain_re = re.compile(r"(\[\[)" + re.escape(old) + r"(\]\])")
    for p in VAULT.glob("*.md"):
        if p == new_p:
            continue
        t = read_text(p)
        t2 = link_re.sub(lambda m: m.group(1) + new + (m.group(2) or "") + "]]", t)
        t2 = plain_re.sub(lambda m: m.group(1) + new + m.group(2), t2)
        if t2 != t:
            p.write_text(t2, encoding="utf-8")
            updated.append(p.name)
    log = GENERATED / "rename-log.json"
    GENERATED.mkdir(parents=True, exist_ok=True)
    entries = json.loads(log.read_text(encoding="utf-8")) if log.exists() else []
    entries.append({
        "at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "from": old, "to": new,
        "identifier": (fm or {}).get("identifier"),
        "links_updated_in": updated,
    })
    log.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"rename: {old} -> {new}; cập nhật {len(updated)} file:")
    for u in updated:
        print("  ", u)
    print("Nhớ chạy: python -X utf8 _system/scripts/vault_ops.py sync && audit")
    return 0


SPELLCHECK_SKIPPED = False


def _find_codespell():
    """Tìm codespell: PATH trước, rồi đường dẫn Windows cũ của owner."""
    import shutil
    from pathlib import Path as _P
    found = shutil.which("codespell")
    if found:
        return found
    legacy = _P(r"C:\Users\dohoang\AppData\Roaming\Python\Python314\Scripts\codespell.exe")
    return str(legacy) if legacy.exists() else None


def spellcheck():
    """Kiểm tra chính tả bằng codespell trên các file .md ở root (bỏ qua AGENTS.md - file chứa changelog lịch sử)."""
    global SPELLCHECK_SKIPPED
    IGNORE = VAULT / ".codespell_ignore.txt"
    codespell = _find_codespell()
    if not codespell:
        SPELLCHECK_SKIPPED = True
        print("spellcheck: BỎ QUA — không tìm thấy codespell (PATH hoặc đường dẫn Windows cũ); chính tả CHƯA được kiểm")
        return 0
    files = [p for p in sorted(VAULT.glob("*.md")) if p.name != "AGENTS.md"]
    # Không dùng -S: codespell coi tham số sau -S là mẫu bỏ qua nên file đầu danh sách bị bỏ sót im lặng.
    cmd = [codespell, "-I", str(IGNORE), "-q", "3"] + [str(p) for p in files]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode == 0:
        print("spellcheck: OK (không tìm thấy lỗi chính tả)")
        return 0
    print("spellcheck: LỖI chính tả:")
    print(r.stdout[:3000])
    return 1


PIPELINE_DIR = VAULT / "_system" / "skos-pipeline"
# Vùng chỉ đọc / không phải nội dung sống: pipeline không quét (V-00 của _support/Signature.md là lỗi đã biết, vùng protected).
PIPELINE_EXCLUDE = ("_source", "_support", "Clippings", "_system")
# Quy tắc V-xx đã được A-xx của audit thực thi (nguồn sự thật duy nhất = audit) -> bỏ để không báo trùng.
PIPELINE_DEDUP = {"V-22": "A-02", "V-23": "A-07", "V-29": "A-06"}
PIPELINE_SKIPPED = False


def pipeline_check():
    """Chạy kiểm tra cấu trúc của skos-pipeline OFFLINE trong cùng tiến trình + kiểm export JSON-LD.

    Không bao giờ gọi mạng (align Wikidata/DBpedia là thao tác chủ động, cần người duyệt). Lỗi (Error) làm gate fail;
    Warning/Info chỉ in. Thiếu rdflib -> báo rõ BỎ QUA phần export, không im lặng.
    """
    global PIPELINE_SKIPPED
    sys.path.insert(0, str(PIPELINE_DIR))
    try:
        from skospipe.vault_checker import CheckConfig, check_vault, scan_vault
        from skospipe.iri import load_scheme_registry
    except Exception as exc:  # noqa: BLE001
        PIPELINE_SKIPPED = True
        print(f"  BỎ QUA pipeline: không nạp được skospipe ({type(exc).__name__}: {exc}); cấu trúc SKOS CHƯA được kiểm")
        return 0
    cfg = CheckConfig(registry=load_scheme_registry(PIPELINE_DIR / "schemes.yaml"), exclude=PIPELINE_EXCLUDE)
    res = check_vault(scan_vault(VAULT, cfg), cfg)
    kept = [f for f in res.findings if f.rule not in PIPELINE_DEDUP]
    sev = collections.Counter(f.severity for f in kept)
    print(f"pipeline (offline): {sev.get('Error', 0)} errors, {sev.get('Warning', 0)} warnings, {sev.get('Info', 0)} info "
          f"[bỏ trùng với audit: {', '.join(f'{k}->{v}' for k, v in PIPELINE_DEDUP.items())}]")
    for f in kept:
        if f.severity in ("Error", "Warning"):
            print(f"  {f.severity.upper():7} [{f.rule}] {f.note}: {f.message}")
    rc = 1 if sev.get("Error") else 0
    export = {"ran": False}
    try:
        import rdflib  # noqa: F401
        from skospipe import cli as pcli
        from skospipe.config import Settings
        from skospipe.vault_exporter import build_export, verify_export
        st = Settings(vault=str(VAULT))
        doc, stats = build_export(pcli._scan_classified(VAULT, False), pcli._resolve_registry(VAULT, st),
                                  st.iri_base, st.documents, st.top_concepts_max)
        verify_export(doc, stats["concepts"], stats["schemes"], stats["collections"])
        why = collections.Counter(u.get("reason", "?")[:48] for u in stats["unresolved"])
        print(f"export JSON-LD: OK ({stats['concepts']} concept, {stats['schemes']} scheme; nạp lại bằng rdflib khớp). "
              f"Cạnh bị bỏ: {len(stats['unresolved'])} " + "; ".join(f"{n}x {r}" for r, n in why.most_common()))
        export = {"ran": True, "concepts": stats["concepts"], "schemes": stats["schemes"],
                  "unresolved": len(stats["unresolved"])}
    except ImportError:
        PIPELINE_SKIPPED = True
        print("  BỎ QUA export JSON-LD: thiếu rdflib (pip install rdflib); đồ thị RDF CHƯA được kiểm")
    except Exception as exc:  # noqa: BLE001 - export hỏng là lỗi thật của vault, không được nuốt
        print(f"  ERROR export JSON-LD: {type(exc).__name__}: {exc}")
        rc = 1
    rep = GENERATED / "audit-report.json"
    if rep.exists():
        data = json.loads(rep.read_text(encoding="utf-8"))
        data["pipeline"] = {"errors": sev.get("Error", 0), "warnings": sev.get("Warning", 0), "info": sev.get("Info", 0),
                            "findings": [{"rule": f.rule, "severity": f.severity, "note": f.note, "message": f.message}
                                         for f in kept if f.severity != "Info"], "export": export}
        rep.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return rc


ONLINE_SOURCES = ["wikidata"]   # DBpedia: máy chủ reset TLS (kiểm bằng curl, không phải lỗi mã) nên không bật mặc định
ONLINE_MIN_INTERVAL = 1.0       # giây giữa hai yêu cầu; Wikidata trả 429 khi gửi dồn
ONLINE_CACHE = PIPELINE_DIR / ".skos-cache"   # đã gitignore; chạy lại gần như không tốn mạng


def online_check(limit=None, http=None):
    """Bước MẠNG (chỉ chạy khi `gate --online`): đối chiếu khái niệm với Wikidata, chỉ đề xuất, không bao giờ ghi note.

    Kết quả là cảnh báo/đề xuất để người duyệt; lỗi mạng KHÔNG làm gate fail (mạng không phải lỗi của vault) nhưng
    được đếm và in rõ. Trả về (mã thoát luôn 0, tóm tắt).
    """
    sys.path.insert(0, str(PIPELINE_DIR))
    try:
        import requests  # noqa: F401
        from skospipe import cli as pcli
        from skospipe.aligner import align_concepts
        from skospipe.cache import Cache
        from skospipe.http import HttpClient
        from skospipe.sources import SourceConfig, make_sources
    except Exception as exc:  # noqa: BLE001
        print(f"  BỎ QUA align: không nạp được ({type(exc).__name__}: {exc}); đối chiếu ngoài CHƯA chạy")
        return 0, None
    concepts = [c.model for c in pcli._scan_classified(VAULT, False)
                if c.role == "concept" and (c.model.status or "") != "archived"]
    concepts.sort(key=lambda m: m.name)
    if limit:
        concepts = concepts[:limit]
    print(f"  THÔNG BÁO: gửi {len(concepts)} tên khái niệm tới {', '.join(ONLINE_SOURCES)} (không gửi nội dung note, "
          f"định danh hay thông tin cá nhân). Bộ nhớ đệm: {ONLINE_CACHE.name}/")
    http = http or HttpClient(cache=Cache(ONLINE_CACHE, ttl_days=30), min_interval=ONLINE_MIN_INTERVAL)
    sources = make_sources(ONLINE_SOURCES, SourceConfig(http=http, langs=("vi", "en")))
    findings = align_concepts(concepts, sources, "vi")
    # Lượt 2: nhãn không có ở tiếng Việt thì thử tiếng Anh (nhiều thuật ngữ kỹ thuật chỉ có nhãn Anh).
    none_names = {f["note"] for f in findings if f["rule"] == "ALIGN-NONE"}
    if none_names and not any(f["rule"] == "ALIGN-ABORT" for f in findings):
        second = align_concepts([m for m in concepts if m.name in none_names], sources, "en")
        findings = [f for f in findings if not (f["rule"] == "ALIGN-NONE" and f["note"] in none_names)] + second
    findings = [f for f in findings if f["rule"] != "ALIGN-SUMMARY"]
    cnt = collections.Counter(f["rule"] for f in findings)
    st = getattr(http, "stats", None)
    print("align: " + ", ".join(f"{k}={v}" for k, v in sorted(cnt.items()) if k != "ALIGN-SUMMARY")
          + (f" | mạng={st.network_calls}, cache={st.cache_hits}, bị 429={st.rate_limited}" if st else ""))
    for f in findings:
        if f["rule"] in ("ALIGN-EXACT", "ALIGN-CONFLICT", "ALIGN-ABORT", "ALIGN-FAIL"):
            print(f"  {f['severity'].upper():7} [{f['rule']}] {f['note']}: {f['message']}")
    summary = {"counts": dict(cnt), "sent": len(concepts),
               "network_calls": getattr(st, "network_calls", None), "rate_limited": getattr(st, "rate_limited", None),
               "findings": [{"rule": f["rule"], "severity": f["severity"], "note": f["note"], "message": f["message"],
                             "reason": f["evidence"].get("reason"), "id": f["evidence"].get("id"),
                             "candidates": f["evidence"].get("candidates")}
                            for f in findings if f["rule"] not in ("ALIGN-NONE", "ALIGN-SUMMARY")]}
    rep = GENERATED / "audit-report.json"
    if rep.exists():
        data = json.loads(rep.read_text(encoding="utf-8"))
        data["align"] = summary
        rep.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0, summary


def gate(online=False):
    """Cổng DUY NHẤT trước commit: đồng bộ + protected + spellcheck + audit (A-xx) + pipeline SKOS offline (V-xx) + export JSON-LD."""
    ok = True
    print("== gate: check-sync ==")
    if check_sync() != 0:
        ok = False
    print("== gate: protected paths ==")
    prot = protected_changes(registry())
    if prot:
        ok = False
        for item in prot:
            print(f"  FAIL [{item['area']}] {item['file']} (protected path có thay đổi nội dung)")
    else:
        print("  OK (không có thay đổi nội dung ở _source/_support/Clippings/.obsidian)")
    print("== gate: spellcheck ==")
    if spellcheck() != 0:
        ok = False
    print("== gate: audit ==")
    if audit(strict=False) != 0:
        ok = False
    print("== gate: pipeline SKOS (offline) ==")
    if pipeline_check() != 0:
        ok = False
    if online:
        print("== gate: align qua mạng (--online; chỉ đề xuất, không làm fail gate) ==")
        online_check()
    if ok:
        skipped = ""
        if SPELLCHECK_SKIPPED:
            skipped += " [LƯU Ý: spellcheck BỊ BỎ QUA, chính tả chưa được kiểm]"
        if PIPELINE_SKIPPED:
            skipped += " [LƯU Ý: một phần pipeline BỊ BỎ QUA, xem dòng BỎ QUA phía trên]"
        print("GATE: PASS — đủ điều kiện commit (theo _system/policy/policy.yaml P-02/P-03)" + skipped)
        return 0
    print("GATE: FAIL — xem lỗi phía trên")
    return 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="Vận hành vault")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("sync")
    sub.add_parser("metrics")
    for name in ("gate", "commit-gate"):
        pg = sub.add_parser(name, help="cổng trước commit" + ("" if name == "gate" else " (bí danh của gate)"))
        pg.add_argument("--online", action="store_true", help="thêm bước đối chiếu Wikidata qua mạng (gửi tên khái niệm; chỉ đề xuất)")
    p_audit = sub.add_parser("audit")
    p_audit.add_argument("--strict", action="store_true", help="coi warnings là lỗi (mã thoát 1)")
    sub.add_parser("check-sync")
    sub.add_parser("spellcheck")
    p_ren = sub.add_parser("rename")
    p_ren.add_argument("old")
    p_ren.add_argument("new")
    args = ap.parse_args(argv)
    if args.cmd in ("gate", "commit-gate"):
        return gate(online=args.online)
    if args.cmd == "sync":
        return sync()
    if args.cmd == "metrics":
        metrics()
        return 0
    if args.cmd == "audit":
        return audit(strict=args.strict)
    if args.cmd == "check-sync":
        return check_sync()
    if args.cmd == "spellcheck":
        return spellcheck()
    if args.cmd == "rename":
        return rename(args.old, args.new)
    return 2


if __name__ == "__main__":
    sys.exit(main())
