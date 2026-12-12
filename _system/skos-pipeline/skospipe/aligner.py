"""Aligner: đối chiếu concept với nguồn ngoài, chỉ đề xuất mức Info (SPEC §12)."""
from __future__ import annotations

from .resolver import resolve
from .util import AmbiguousError, NetworkError, NotFoundError, UsageError

EXACT_MIN = 0.9


def _label(c) -> str:
    for v in c.pref_label.values():
        if v and v.strip():
            return v.strip()
    return c.name


def align_concepts(concepts, sources, lang: str = "en", max_alt: int = 5,
                   strict: bool = False) -> list[dict]:
    """Trả về danh sách đề xuất. Không bao giờ xoá quan hệ nội bộ; chỉ Info (hoặc Warning khi strict)."""
    findings: list[dict] = []
    severity = "Warning" if strict else "Info"
    for c in sorted(concepts, key=lambda x: x.name):
        label = _label(c)
        try:
            res = resolve(sources, label, lang, chooser=None)
        except (NotFoundError, AmbiguousError, NetworkError, UsageError):
            continue
        cand = res.candidate
        confidence = 0.95 if cand.exact else 0.8
        evidence = {"source": cand.source, "id": cand.id, "label": cand.label,
                    "confidence": confidence, "url": cand.url}
        if confidence >= EXACT_MIN:
            findings.append({
                "rule": "ALIGN-EXACT", "note": c.name, "severity": severity,
                "message": f"Nguồn ngoài có khái niệm tương đương: {cand.id} ({cand.label})",
                "evidence": evidence,
                "patch": {"op": "list_add", "field": "skos:exactMatch", "value": cand.url or cand.id},
            })
        # altLabel: nhãn nguồn khác prefLabel hiện có
        known = {v.casefold() for v in c.pref_label.values()} | {
            v.casefold() for vs in c.alt_labels.values() for v in vs}
        if cand.label and cand.label.casefold() not in known and len(c.alt_labels.get(lang, [])) < max_alt:
            findings.append({
                "rule": "ALIGN-ALT", "note": c.name, "severity": severity,
                "message": f"Có thể thêm nhãn phụ từ nguồn ngoài: {cand.label!r}",
                "evidence": evidence,
                "patch": {"op": "list_add", "field": "skos:altLabel", "value": cand.label},
            })
    return findings
