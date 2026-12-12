"""Định danh IRI, registry scheme và kiểm tra identifier (SPEC §4, §5)."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .util import DataError, UsageError

DEFAULT_IRI_BASE = "urn:hoangvault"

# kind -> đoạn IRI (SPEC §4)
KIND_IRI = {
    "concept": "concept",
    "collection": "collection",
    "document": "doc",
    "scheme": "scheme",
    "graph": "graph",
}

_ID_14 = re.compile(r"^[0-9]{14}$")
_ID_SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{3,63}$")


def validate_identifier(identifier) -> bool:
    """identifier hợp lệ khi là 14 chữ số hoặc slug thường (4–64 ký tự)."""
    if not isinstance(identifier, str):
        return False
    ident = identifier.strip()
    return bool(_ID_14.match(ident) or _ID_SLUG.match(ident))


def mint_iri(kind: str, identifier: str, base: str = DEFAULT_IRI_BASE) -> str:
    if kind not in KIND_IRI:
        raise UsageError(f"Loại IRI không hợp lệ: {kind}")
    if not validate_identifier(identifier):
        raise DataError(f"identifier không hợp lệ: {identifier!r}")
    return f"{base.rstrip(':')}:{KIND_IRI[kind]}:{identifier.strip()}"


def scheme_iri(scheme_id: str, base: str = DEFAULT_IRI_BASE) -> str:
    return f"{base.rstrip(':')}:{KIND_IRI['scheme']}:{scheme_id}"


@dataclass
class Scheme:
    id: str
    label: str
    pref_label: dict = field(default_factory=dict)   # lang -> str

    def to_dict(self) -> dict:
        return {"id": self.id, "label": self.label, "prefLabel": dict(self.pref_label)}


@dataclass
class SchemeRegistry:
    schemes: list
    _by_label: dict = field(default_factory=dict)
    _by_id: dict = field(default_factory=dict)
    inbox_id: str = "inbox"

    def __post_init__(self):
        self._by_id = {s.id: s for s in self.schemes}
        self._by_label = {s.label.casefold(): s for s in self.schemes}

    @property
    def size(self) -> int:
        return len(self.schemes)

    def by_id(self, scheme_id: str) -> Scheme | None:
        return self._by_id.get(scheme_id)

    def resolve(self, label_or_id) -> Scheme | None:
        """Tra scheme theo id hoặc nhãn (không phân biệt hoa thường)."""
        if not isinstance(label_or_id, str) or not label_or_id.strip():
            return None
        key = label_or_id.strip()
        if key in self._by_id:
            return self._by_id[key]
        return self._by_label.get(key.casefold())

    def inbox(self) -> Scheme | None:
        return self._by_id.get(self.inbox_id)

    def ids(self) -> list[str]:
        return [s.id for s in self.schemes]


def load_scheme_registry(path) -> SchemeRegistry:
    """Nạp schemes.yaml; lỗi cấu trúc → UsageError/DataError."""
    try:
        raw = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        raise UsageError(f"Không đọc được scheme registry {path}: {exc}") from exc
    items = raw.get("schemes") if isinstance(raw, dict) else None
    if not isinstance(items, list) or not items:
        raise DataError(f"Scheme registry {path} thiếu danh sách `schemes`")
    schemes = []
    seen_ids, seen_labels = set(), set()
    for it in items:
        if not isinstance(it, dict) or "id" not in it or "label" not in it:
            raise DataError(f"Mỗi scheme cần `id` và `label`: {it!r}")
        sid, label = str(it["id"]).strip(), str(it["label"]).strip()
        if sid in seen_ids:
            raise DataError(f"Trùng scheme id: {sid}")
        if label.casefold() in seen_labels:
            raise DataError(f"Trùng nhãn scheme: {label}")
        seen_ids.add(sid)
        seen_labels.add(label.casefold())
        pref = it.get("prefLabel") or {}
        if not isinstance(pref, dict):
            raise DataError(f"prefLabel của scheme {sid} phải là ánh xạ ngôn ngữ")
        schemes.append(Scheme(sid, label, {str(k): str(v) for k, v in pref.items()}))
    return SchemeRegistry(schemes)


def duplicate_identifiers(items) -> list:
    """Trả về danh sách identifier trùng trong cùng một loại (SPEC V-29)."""
    seen, dups = {}, set()
    for kind, ident in items:
        key = (kind, ident)
        if key in seen:
            dups.add(ident)
        seen[key] = True
    return sorted(dups)
