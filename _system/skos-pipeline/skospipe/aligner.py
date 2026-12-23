"""Aligner: đối chiếu concept với nguồn ngoài (SPEC §12).

Nguyên tắc (sửa 2026-12-23 sau khi chạy thật với Wikidata):
- KHÔNG nuốt lỗi. Mọi kết cục của từng concept đều thành một finding kèm LÝ DO:
  khớp, cần duyệt, mơ hồ, không thấy, lỗi mạng, lỗi khác.
- Khớp theo nhãn đơn thuần KHÔNG phải bằng chứng cùng nghĩa. Ví dụ thực tế: nhãn tiếng Việt chính xác
  "bản thể học" thuộc mục tin học (Q324254) trên Wikidata, còn nghĩa triết học (Q44325) là "bản thể luận".
  Vì vậy chỉ đề xuất `skos:exactMatch` khi mô tả của nguồn ngoài chia sẻ nội dung với note (CONFIRM_MIN_SHARED
  từ nội dung); ngược lại là ALIGN-REVIEW, không kèm bản vá.
- Hai concept của vault cùng khớp một mục ngoài => ALIGN-CONFLICT (Warning) cho cả hai.
- Lỗi mạng liên tiếp => dừng sớm (không dội tiếp vào nguồn đang giới hạn tốc độ) và báo số concept bị bỏ qua.
"""
from __future__ import annotations

import re
from collections import defaultdict

from .resolver import resolve
from .util import AmbiguousError, NetworkError, NotFoundError, UsageError, nfc

EXACT_MIN = 0.9            # ngưỡng tin cậy để coi là khớp
CONFIRM_MIN_SHARED = 2     # số từ nội dung chung tối thiểu giữa mô tả ngoài và nội dung note
MAX_NET_FAILURES = 3       # số lỗi mạng liên tiếp trước khi dừng
SCOPE = "(align)"          # "note" cho finding không thuộc riêng concept nào

_STOP = frozenset("""
that this with from have been were their which about between into other than then them they these those
there where when what such also more most some very will would could should being over under each both
của những được trong cho các một này khác không hoặc như với từ theo khi để cũng đã là và có
""".split())


def _label(c) -> str:
    for v in c.pref_label.values():
        if v and v.strip():
            return v.strip()
    return c.name


def _tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[^\W\d_]{4,}", nfc(text or "").casefold()) if t not in _STOP}


def _own_tokens(c) -> set[str]:
    """Từ nội dung của note: định nghĩa + mọi nhãn (mọi ngôn ngữ)."""
    texts = list(c.definition.values()) + list(c.pref_label.values())
    for vs in c.alt_labels.values():
        texts += list(vs)
    out: set[str] = set()
    for t in texts:
        out |= _tokens(t)
    return out


def _cid(x):
    return x.get("id") if isinstance(x, dict) else getattr(x, "id", None)


def _cdesc(x):
    g = x.get if isinstance(x, dict) else (lambda k: getattr(x, k, None))
    return (g("description") or g("label") or "")[:60]


def _fmt_cands(cands, n=5) -> str:
    out = "; ".join(f"{_cid(x)} ({_cdesc(x)})" for x in cands[:n])
    return out + (f"; … và {len(cands) - n} mục nữa (xem evidence.candidates)" if len(cands) > n else "")


def _finding(rule, note, severity, message, reason, evidence=None, patch=None) -> dict:
    ev = dict(evidence or {})
    ev["reason"] = reason
    f = {"rule": rule, "note": note, "severity": severity, "message": message, "evidence": ev}
    if patch:
        f["patch"] = patch
    return f


def align_concepts(concepts, sources, lang: str = "en", max_alt: int = 5, strict: bool = False,
                   max_net_failures: int = MAX_NET_FAILURES) -> list[dict]:
    """Trả về danh sách finding. Không bao giờ xoá quan hệ nội bộ và không bao giờ im lặng bỏ qua concept."""
    findings: list[dict] = []
    proposal_sev = "Warning" if strict else "Info"
    by_target: dict[str, list[str]] = defaultdict(list)
    counts: dict[str, int] = defaultdict(int)
    ordered = sorted(concepts, key=lambda x: x.name)
    net_streak = 0

    for idx, c in enumerate(ordered):
        label = _label(c)
        try:
            res = resolve(sources, label, lang, chooser=None)
            net_streak = 0
        except NotFoundError as exc:
            net_streak = 0
            counts["none"] += 1
            sugg = getattr(exc, "suggestions", [])
            hint = f" Gợi ý gần đúng: {_fmt_cands(sugg, 10)}." if sugg else ""
            findings.append(_finding("ALIGN-NONE", c.name, "Info",
                                     f"Không có mục ngoài khớp chính xác nhãn {label!r}.{hint}",
                                     "không-tìm-thấy: nguồn không có mục trùng nhãn (bình thường với khái niệm riêng của vault)"))
            continue
        except AmbiguousError as exc:
            net_streak = 0
            counts["ambiguous"] += 1
            cands = getattr(exc, "candidates", [])
            findings.append(_finding("ALIGN-AMBIG", c.name, "Warning",
                                     f"Nhãn {label!r} khớp {len(cands)} mục ngoài"
                                     + (" (CHẠM MỨC TRẦN của nguồn, có thể còn mục khác)" if getattr(exc, "truncated", False) else "")
                                     + f", chưa chọn được: {_fmt_cands(cands)}.",
                                     "mơ-hồ: nhiều nghĩa cùng nhãn; chọn thủ công bằng --id rồi ghi skos:exactMatch",
                                     {"candidates": [{"id": _cid(x), "description": _cdesc(x)} for x in cands]}))
            continue
        except NetworkError as exc:
            net_streak += 1
            counts["network"] += 1
            findings.append(_finding("ALIGN-NET", c.name, "Warning",
                                     f"Không tra được nhãn {label!r}: {exc}",
                                     "lỗi-mạng: nguồn không trả lời (mất mạng, chặn, hoặc giới hạn tốc độ HTTP 429)"))
            if net_streak >= max_net_failures:
                left = len(ordered) - idx - 1
                counts["skipped"] = left
                findings.append(_finding("ALIGN-ABORT", SCOPE, "Warning",
                                         f"Dừng align sau {net_streak} lỗi mạng liên tiếp; bỏ qua {left} concept còn lại.",
                                         "dừng-sớm: tránh gửi tiếp vào nguồn đang lỗi hoặc giới hạn tốc độ; chạy lại sau"))
                break
            continue
        except UsageError as exc:
            # Lỗi cấu hình (vd. thiếu thư viện) lặp lại y hệt cho mọi concept: dừng sớm thay vì báo hàng trăm lần.
            counts["error"] += 1
            findings.append(_finding("ALIGN-ERR", c.name, "Warning",
                                     f"Không thể align nhãn {label!r}: {exc}", "lỗi-cấu-hình/đầu-vào"))
            findings.append(_finding("ALIGN-ABORT", SCOPE, "Warning",
                                     f"Dừng align do lỗi cấu hình; bỏ qua {len(ordered) - idx - 1} concept còn lại.",
                                     "dừng-sớm: lỗi cấu hình áp dụng cho mọi concept"))
            counts["skipped"] = len(ordered) - idx - 1
            break
        except Exception as exc:  # noqa: BLE001 - không được làm mất concept; báo lỗi kèm loại
            net_streak = 0
            counts["error"] += 1
            findings.append(_finding("ALIGN-ERR", c.name, "Warning",
                                     f"Lỗi không lường trước khi align {label!r}: {type(exc).__name__}: {exc}",
                                     "lỗi-không-lường-trước (xem log); concept này chưa được kiểm"))
            continue

        cand = res.candidate
        by_target[cand.id].append(c.name)
        shared = sorted(_own_tokens(c) & _tokens(cand.description))
        confirmed = cand.exact and len(shared) >= CONFIRM_MIN_SHARED
        evidence = {"source": cand.source, "id": cand.id, "label": cand.label, "url": cand.url,
                    "description": cand.description, "shared_terms": shared[:6],
                    "confidence": 0.95 if confirmed else 0.6}
        if confirmed:
            counts["exact"] += 1
            findings.append(_finding(
                "ALIGN-EXACT", c.name, proposal_sev,
                f"Mục ngoài tương đương: {cand.id} ({cand.label}); mô tả ngoài chia sẻ nội dung với note ({', '.join(shared[:4])}).",
                "khớp-có-đối-chứng: nhãn trùng và mô tả ngoài trùng nội dung note", evidence,
                {"op": "list_add", "field": "skos:exactMatch", "value": cand.url or cand.id}))
            known = {v.casefold() for v in c.pref_label.values()} | {
                v.casefold() for vs in c.alt_labels.values() for v in vs}
            if cand.label and cand.label.casefold() not in known and len(c.alt_labels.get(lang, [])) < max_alt:
                findings.append(_finding(
                    "ALIGN-ALT", c.name, proposal_sev,
                    f"Có thể thêm nhãn phụ từ nguồn ngoài: {cand.label!r}",
                    "nhãn-ngoài-khác-nhãn-hiện-có (chỉ đề xuất khi khớp đã có đối chứng)", evidence,
                    {"op": "list_add", "field": "skos:altLabel", "value": cand.label}))
        else:
            counts["review"] += 1
            findings.append(_finding(
                "ALIGN-REVIEW", c.name, proposal_sev,
                f"Nhãn {label!r} khớp {cand.id} ({cand.label}) nhưng CHƯA xác nhận cùng nghĩa. "
                f"Nguồn ngoài mô tả: {cand.description!r}. So với định nghĩa của note rồi mới dùng skos:exactMatch.",
                "khớp-chỉ-theo-nhãn: mô tả ngoài không chia sẻ đủ nội dung với note (có thể khác nghĩa hoặc khác ngôn ngữ); không kèm bản vá",
                evidence))

    for target, names in sorted(by_target.items()):
        if len(names) < 2:
            continue
        for n in names:
            others = ", ".join(repr(x) for x in names if x != n)
            findings.append(_finding(
                "ALIGN-CONFLICT", n, "Warning",
                f"Cùng khớp mục ngoài {target} với {others}: ít nhất một khớp là sai nghĩa hoặc hai note trùng nhau.",
                "xung-đột: hai concept của vault không thể cùng là exactMatch của một mục ngoài trừ khi trùng nhau",
                {"id": target}))
            counts["conflict"] += 1

    summary = ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "không có concept"
    findings.append(_finding("ALIGN-SUMMARY", SCOPE, "Info",
                             f"Align {len(ordered)} concept: {summary}.", "tổng-hợp-kết-cục"))
    return findings
