"""FR-02: tải đồ thị thô từ nguồn chính và nguồn bổ sung."""
from __future__ import annotations

import logging

from .models import RawGraph
from .resolver import Resolution
from .sources.base import BaseSource
from .util import NetworkError

log = logging.getLogger("skospipe.fetcher")


def fetch_all(sources: list[BaseSource], res: Resolution, lang: str, depth: int, limit: int):
    """Trả về (danh sách RawGraph theo thứ tự ưu tiên nguồn, danh sách xung đột K-03)."""
    primary_graph = res.source.fetch(res.candidate.id, lang, depth, limit)
    conflicts: list[dict] = []
    if res.candidate.id not in primary_graph.nodes:
        return [primary_graph], conflicts
    root_node = primary_graph.nodes[res.candidate.id]
    by_source = {res.source.name: primary_graph}
    for src in sources:
        if src is res.source:
            continue
        target = None
        for other in root_node.same_as:
            try:
                if src.owns(other):
                    target = other
                    break
            except Exception:  # nguồn không kiểm tra được thì bỏ qua
                continue
        if target is None:
            conflicts.append({"code": "K-03", "source": src.name, "id": res.candidate.id,
                              "message": f"Nguồn bổ sung {src.name} không ghép được với {res.candidate.id}; bỏ qua"})
            continue
        try:
            by_source[src.name] = src.fetch(target, lang, depth, limit)
        except NetworkError as exc:
            conflicts.append({"code": "K-03", "source": src.name, "id": target,
                              "message": f"Nguồn bổ sung {src.name} lỗi mạng: {exc}"})
    ordered = [by_source[s.name] for s in sources if s.name in by_source]
    return ordered, conflicts
