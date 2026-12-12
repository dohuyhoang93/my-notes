"""Cấu hình: hợp nhất CLI > file cấu hình > mặc định (C-43)."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .util import UsageError, DataError

DEFAULTS = {
    "lang": "en", "depth": 1, "limit": 50, "source": ["wikidata"], "broader_props": ["P279"],
    "out": "_generated/skos", "cache": ".skos-cache", "cache_ttl_days": 30, "fail_on": "never",
    "log_level": "INFO", "exclude": [], "allowed_schema_types": [],
    "iri_base": "urn:hoangvault", "scheme_registry": None, "check_export": None, "top_concepts_max": 20,
}
BOOL_KEYS = ("refresh", "offline", "non_interactive", "turtle", "apply", "report_only", "check_gitignore",
             "dry_run", "export_vault", "include_sources", "documents", "migrate_context", "align",
             "align_strict", "approve_all", "yes")


@dataclass
class Settings:
    term: str | None = None
    id: str | None = None
    graph: str | None = None
    lang: str = "en"
    depth: int = 1
    limit: int = 50
    source: list = field(default_factory=lambda: ["wikidata"])
    local_file: str | None = None
    broader_props: list = field(default_factory=lambda: ["P279"])
    vault: str | None = None
    out: str = "_generated/skos"
    jsonld_dir: str | None = None
    report_dir: str | None = None
    patch_dir: str | None = None
    index_file: str | None = None
    cache: str = ".skos-cache"
    cache_ttl_days: float = 30
    refresh: bool = False
    offline: bool = False
    non_interactive: bool = False
    turtle: bool = False
    schema_vocab: str | None = None
    apply: bool = False
    approve: list | str = field(default_factory=list)
    report_only: bool = False
    fail_on: str = "never"
    check_gitignore: bool = False
    log_level: str = "INFO"
    dry_run: bool = False
    exclude: list = field(default_factory=list)
    allowed_schema_types: list = field(default_factory=list)
    config: str | None = None
    export_vault: bool = False
    iri_base: str = "urn:hoangvault"
    scheme_registry: str | None = None
    include_sources: bool = False
    documents: bool = False
    check_export: str | None = None
    migrate_context: bool = False
    align: bool = False
    align_strict: bool = False
    approve_all: bool = False
    yes: bool = False
    top_concepts_max: int = 20


def load_config_file(path: Path) -> dict:
    try:
        raw = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        raise UsageError(f"Không đọc được file cấu hình {path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise UsageError("File cấu hình phải là ánh xạ khóa-giá trị")
    flat: dict = {}
    srcs = raw.get("sources")
    if srcs is not None:
        if not isinstance(srcs, list):
            raise UsageError("`sources` phải là danh sách")
        def prio(s):
            return s.get("priority", 0) if isinstance(s, dict) else 0
        ordered = sorted(enumerate(srcs), key=lambda t: (prio(t[1]), t[0]))
        names = []
        for _, s in ordered:
            if not isinstance(s, dict) or "name" not in s:
                raise UsageError("Mỗi mục trong `sources` cần có `name`")
            names.append(str(s["name"]))
            if s.get("file") and s["name"] == "local":
                flat["local_file"] = str(s["file"])
        flat["source"] = names
    out = raw.get("output") or {}
    for k_cfg, k in (("out", "out"), ("jsonld_dir", "jsonld_dir"), ("report_dir", "report_dir"),
                     ("patch_dir", "patch_dir"), ("index_file", "index_file")):
        if k_cfg in out:
            flat[k] = out[k_cfg]
    lim = raw.get("limits") or {}
    if "depth" in lim:
        flat["depth"] = lim["depth"]
    for k_cfg in ("limit", "max_concepts"):
        if k_cfg in lim:
            flat["limit"] = lim[k_cfg]
    for k in ("lang", "broader_props", "allowed_schema_types", "exclude", "cache", "cache_ttl_days"):
        if k in raw:
            flat[k] = raw[k]
    return flat


def merge(cli: dict, cfg: dict) -> Settings:
    vals = dict(DEFAULTS)
    vals.update(cfg)
    vals.update({k: v for k, v in cli.items() if v is not None})
    s = Settings()
    for k, v in vals.items():
        if hasattr(s, k):
            setattr(s, k, v)
    for b in BOOL_KEYS:
        if getattr(s, b) is None:
            setattr(s, b, False)
    return s


def validate(s: Settings) -> None:
    if s.apply and s.dry_run:
        raise UsageError("--dry-run và --apply không dùng chung được")
    if s.depth not in (1, 2):
        raise UsageError("--depth phải là 1 hoặc 2")
    if not isinstance(s.limit, int) or s.limit < 1:
        raise UsageError("--limit phải là số nguyên dương")
    if s.fail_on not in ("error", "warning", "never"):
        raise UsageError("--fail-on phải là error, warning hoặc never")
    if isinstance(s.source, str):
        s.source = [x.strip() for x in s.source.split(",") if x.strip()]
    if isinstance(s.broader_props, str):
        s.broader_props = [x.strip() for x in s.broader_props.split(",") if x.strip()]
    if isinstance(s.approve, str):
        s.approve = "all" if s.approve.strip().lower() == "all" else [x.strip() for x in s.approve.split(",") if x.strip()]
    if not (s.term or s.id or s.graph or s.vault):
        raise UsageError("Cần --term, --id, --graph hoặc --vault")
    if s.report_only and not (s.graph or s.term or s.id):
        raise UsageError("--report-only cần --graph, --term hoặc --id")
    if "local" in s.source and not s.local_file:
        raise UsageError("Nguồn `local` cần --local-file (hoặc `file:` trong cấu hình)")
    if s.approve and not s.apply:
        pass  # chỉ có tác dụng khi --apply; cli sẽ cảnh báo
    if s.approve_all and not s.yes:
        raise UsageError("--approve-all bắt buộc đi kèm --yes")
    if s.approve_all and not s.apply:
        raise UsageError("--approve-all chỉ dùng cùng --apply")
    if (s.export_vault or s.migrate_context or s.check_export) and not s.vault:
        raise UsageError("--export-vault / --migrate-context / --check-export cần --vault")
    for p in s.broader_props:
        import re
        if not re.fullmatch(r"P[1-9]\d*", p):
            raise UsageError(f"Thuộc tính Wikidata không hợp lệ: {p}")


def resolve_path(p: str | None, base: Path) -> Path | None:
    if p is None:
        return None
    q = Path(os.path.expanduser(str(p)))
    return q if q.is_absolute() else Path(base) / q
