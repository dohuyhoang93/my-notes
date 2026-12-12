"""Cấu trúc dữ liệu dùng chung."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Candidate:
    id: str
    label: str
    description: str
    source: str
    url: str = ""
    exact: bool = True

    def to_dict(self):
        return {"id": self.id, "label": self.label, "description": self.description,
                "source": self.source, "url": self.url, "exact": self.exact}


@dataclass
class RawNode:
    id: str
    source: str
    labels: dict = field(default_factory=dict)        # lang -> str
    alt: dict = field(default_factory=dict)           # lang -> [str]
    definitions: dict = field(default_factory=dict)   # lang -> str
    broader: list = field(default_factory=list)
    narrower: list = field(default_factory=list)
    related: list = field(default_factory=list)
    same_as: list = field(default_factory=list)       # định danh tương đương (CURIE/IRI)
    types: list = field(default_factory=list)         # mã loại nguồn (P31/P279, ...)
    url: str = ""
    retrieved_at: str | None = None
    kind: str = ""
    in_scheme: list = field(default_factory=list)
    temp_label: bool = False
    deprecated: bool = False


@dataclass
class RawGraph:
    source: str
    root: str
    nodes: dict = field(default_factory=dict)
    truncated: bool = False
    stale: bool = False
    warnings: list = field(default_factory=list)
