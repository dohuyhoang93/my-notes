"""FR-01: tìm khái niệm từ cụm từ. Không đoán khi mơ hồ (F-15)."""
from __future__ import annotations

import logging
from dataclasses import dataclass

from .models import Candidate
from .sources.base import BaseSource
from .util import AmbiguousError, NetworkError, NotFoundError, UsageError, norm_space

log = logging.getLogger("skospipe.resolver")


@dataclass
class Resolution:
    source: BaseSource
    candidate: Candidate


def resolve(sources: list[BaseSource], term: str | None, lang: str, concept_id: str | None = None,
            chooser=None) -> Resolution:
    """chooser(candidates) -> Candidate | None. None nghĩa là không hỏi được (không có bàn phím)."""
    if concept_id:
        for src in sources:
            if src.owns(concept_id):
                cand = src.describe(concept_id, lang)
                if cand is None:
                    raise NotFoundError(f"Không thấy mã {concept_id} trong nguồn {src.name}")
                return Resolution(src, cand)
        raise UsageError(f"Mã {concept_id} không thuộc nguồn nào trong --source "
                         f"({', '.join(s.name for s in sources)})")
    if not term or not norm_space(term):
        raise UsageError("Cần --term hoặc --id")
    term = norm_space(term)
    net_err: Exception | None = None
    for src in sources:
        try:
            cands = src.resolve(term, lang)
        except NetworkError as exc:
            net_err = exc
            log.warning("Nguồn %s không truy cập được: %s", src.name, exc)
            continue
        if len(cands) == 1:
            return Resolution(src, cands[0])
        if len(cands) > 1:
            if chooser is not None:
                picked = chooser(cands[:5])
                if picked is not None:
                    return Resolution(src, picked)
            raise AmbiguousError(f"Có {len(cands)} khái niệm khớp '{term}' trong {src.name}; dùng --id",
                                 [c.to_dict() for c in cands[:5]])
    if net_err is not None:
        raise net_err
    suggestions: list[Candidate] = []
    for src in sources:
        try:
            suggestions += src.suggest(term, lang)
        except NetworkError:
            continue
        if len(suggestions) >= 5:
            break
    raise NotFoundError(f"Không tìm thấy khái niệm khớp chính xác: {term}", [c.to_dict() for c in suggestions[:5]])
