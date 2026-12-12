"""Giao diện chung của nguồn dữ liệu và thuật toán duyệt theo chiều rộng."""
from __future__ import annotations

import logging
import re
from dataclasses import dataclass, field
from pathlib import Path

from ..models import Candidate, RawGraph, RawNode
from ..util import natural_key

log = logging.getLogger("skospipe.source")

REL_ORDER = ("broader", "narrower", "related")


@dataclass
class SourceConfig:
    http: object = None
    langs: list = field(default_factory=lambda: ["en", "vi"])
    broader_props: list = field(default_factory=lambda: ["P279"])
    local_file: Path | None = None
    offline: bool = False


def sparql_literal(text: str) -> str:
    """Thoát chuỗi cho SPARQL (chống chèn truy vấn)."""
    s = text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t")
    return s


_IRI_BAD = re.compile(r'[\s<>"{}|\\^`]')


def safe_iri(iri: str) -> str:
    if _IRI_BAD.search(iri):
        raise ValueError(f"IRI không hợp lệ: {iri!r}")
    return iri


def lang_variants(term: str) -> list[str]:
    """Ba biến thể: nguyên văn, chữ thường, viết hoa chữ đầu (C-16)."""
    seen, out = set(), []
    for v in (term, term.lower(), term[:1].upper() + term[1:].lower() if term else term,
              term[:1].upper() + term[1:] if term else term):
        if v and v not in seen:
            seen.add(v)
            out.append(v)
    return out


class BaseSource:
    name = "base"

    def __init__(self, cfg: SourceConfig):
        self.cfg = cfg
        self.stale = False
        self.warnings: list[str] = []

    # --- cần cài đặt ---
    def owns(self, concept_id: str) -> bool:
        raise NotImplementedError

    def resolve(self, term: str, lang: str) -> list[Candidate]:
        raise NotImplementedError

    def suggest(self, term: str, lang: str) -> list[Candidate]:
        return []

    def describe(self, concept_id: str, lang: str) -> Candidate | None:
        raise NotImplementedError

    def expand(self, ids: list[str], lang: str, narrower_limit: int, want_narrower: bool) -> dict[str, RawNode]:
        raise NotImplementedError

    # --- dùng chung ---
    def fetch(self, concept_id: str, lang: str, depth: int, limit: int) -> RawGraph:
        """Duyệt theo chiều rộng. Thứ tự: khoảng cách, loại quan hệ, mã tăng dần (C-18)."""
        graph = RawGraph(source=self.name, root=concept_id)
        want_narrower_last = False
        first = self.expand([concept_id], lang, limit, want_narrower=depth >= 1)
        if concept_id not in first:
            return graph
        selected = [concept_id]
        graph.nodes[concept_id] = first[concept_id]
        prev_level = [concept_id]
        for d in range(1, depth + 1):
            room = limit - len(selected)
            if room <= 0:
                graph.truncated = graph.truncated or any(
                    graph.nodes[n].broader or graph.nodes[n].narrower or graph.nodes[n].related for n in prev_level)
                break
            new_ids: list[str] = []
            seen = set(selected)
            overflow = False
            for rel in REL_ORDER:
                for pid in prev_level:
                    node = graph.nodes.get(pid)
                    if node is None:
                        continue
                    for nid in sorted(getattr(node, rel), key=natural_key):
                        if nid in seen:
                            continue
                        if len(new_ids) >= room:
                            overflow = True
                            continue
                        seen.add(nid)
                        new_ids.append(nid)
            if overflow:
                graph.truncated = True
            if not new_ids:
                break
            more = self.expand(new_ids, lang, limit, want_narrower=d < depth)
            level = [n for n in new_ids if n in more]
            for n in level:
                graph.nodes[n] = more[n]
                selected.append(n)
            prev_level = level
        graph.stale = self.stale
        graph.warnings = list(self.warnings)
        return graph

    def _track(self, result):
        if getattr(result, "stale", False):
            self.stale = True
        return result


def rank_ok(statement: dict) -> bool:
    return statement.get("rank") != "deprecated"
