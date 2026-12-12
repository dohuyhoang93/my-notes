"""Đăng ký các nguồn dữ liệu."""
from __future__ import annotations

from ..util import UsageError
from .base import BaseSource, SourceConfig
from .dbpedia import DBpediaSource
from .local_skos import LocalSkosSource
from .wikidata import WikidataSource

REGISTRY = {"wikidata": WikidataSource, "dbpedia": DBpediaSource, "local": LocalSkosSource}


def make_sources(names: list[str], cfg: SourceConfig) -> list[BaseSource]:
    out = []
    for n in names:
        cls = REGISTRY.get(n)
        if cls is None:
            raise UsageError(f"Nguồn không hỗ trợ: {n}. Có: {', '.join(sorted(REGISTRY))}")
        out.append(cls(cfg))
    if not out:
        raise UsageError("Cần ít nhất một nguồn")
    return out


__all__ = ["make_sources", "SourceConfig", "BaseSource", "REGISTRY"]
