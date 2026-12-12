"""FR-08: báo cáo Markdown và JSON."""
from __future__ import annotations

import re
from collections import Counter

from . import __version__
from .util import now_iso

SCHEMA_VERSION = "1.0"
MAX_ROWS = 200


def build_report(*, term, graph_file, vault_name, scan, check, graph_info, conflicts, warnings,
                 apply_result=None, diff_errors=None) -> dict:
    counts = Counter(f.severity for f in check.findings)
    report = {
        "schema_version": SCHEMA_VERSION,
        "tool": "skospipe",
        "version": __version__,
        "generated_at": now_iso(),
        "term": term,
        "graph_file": graph_file,
        "graph": graph_info,
        "vault": {
            "name": vault_name,
            "notes_scanned": len(scan.notes),
            "concept_notes": check.concept_notes,
            "without_frontmatter": scan.no_frontmatter,
            "unreadable": scan.errors,
            "graph_checked": check.graph_checked,
            "matched_to_graph": len(check.matched),
        },
        "counts": {"Error": counts.get("Error", 0), "Warning": counts.get("Warning", 0), "Info": counts.get("Info", 0)},
        "findings": [f.to_dict() for f in check.findings],
        "patches": [check.patches[k].to_dict() for k in sorted(check.patches)],
        "missing_in_vault": check.missing_in_vault,
        "not_in_graph": check.not_in_graph,
        "source_conflicts": conflicts,
        "warnings": warnings,
        "notes": ["Ánh xạ schema.org chỉ mang tính phân loại, không phải quan hệ khái niệm."],
    }
    if apply_result is not None:
        report["apply"] = {"applied": sorted(apply_result.applied),
                           "skipped": [{"id": i, "reason": r} for i, r in sorted(apply_result.skipped)]}
    if diff_errors:
        report["patch_preview_errors"] = [{"id": i, "reason": r} for i, r in diff_errors]
    return report


_CODE_SPAN = re.compile(r"(`[^`\n]*`)")
_WIKILINK = re.compile(r"(!?\[\[[^\[\]]*\]\])")


def _cell(text: str) -> str:
    """Thoát ký tự bảng; bọc wikilink nằm ngoài code span trong dấu nháy ngược để không tạo liên kết ngược (C-41).
    Không chèn ký tự ẩn nào, nên người dùng sao chép được nguyên văn."""
    s = str(text).replace("|", "\\|").replace("\n", " ")
    parts = _CODE_SPAN.split(s)
    for i in range(0, len(parts), 2):          # các phần chẵn nằm ngoài code span
        parts[i] = _WIKILINK.sub(r"`\1`", parts[i])
    return "".join(parts)


def render_markdown(r: dict) -> str:
    L = []
    w = L.append
    w("# Báo cáo kiểm tra vault")
    w("")
    w(f"- Thời điểm: {r['generated_at']}")
    if r.get("term"):
        w(f"- Thuật ngữ: {_cell(r['term'])}")
    if r.get("graph_file"):
        w(f"- Graph: `{r['graph_file']}`")
    g = r.get("graph") or {}
    if g:
        w(f"- Graph có {g.get('concepts', 0)} khái niệm, {g.get('relations', 0)} quan hệ, nguồn: {', '.join(g.get('sources', []))}")
        if g.get("stale"):
            w("- **Cảnh báo:** một phần dữ liệu lấy từ cache cũ vì mạng lỗi.")
        if g.get("truncated"):
            w("- **Lưu ý:** graph đã bị cắt theo `--limit`; một số so sánh được hạ mức.")
    v = r["vault"]
    w("")
    w("## Tóm tắt")
    w("")
    w(f"- Note đã quét: {v['notes_scanned']}")
    w(f"- Note khái niệm: {v['concept_notes']}")
    w(f"- Note không có frontmatter: {v['without_frontmatter']}")
    w(f"- Note không đọc được: {v['unreadable']}")
    if v["graph_checked"]:
        w(f"- Note ghép được với graph: {v['matched_to_graph']}")
    else:
        w("- Không có graph: chỉ chạy các quy tắc cấu trúc (bỏ V-06, V-13, V-15).")
    w("")
    w("| Mức | Số lượng |")
    w("|---|--:|")
    for k in ("Error", "Warning", "Info"):
        w(f"| {k} | {r['counts'][k]} |")
    w("")
    w("## Phát hiện")
    w("")
    fs = r["findings"]
    if not fs:
        w("Không có phát hiện.")
    else:
        if len(fs) > MAX_ROWS:
            w(f"Có {len(fs)} phát hiện. Bảng dưới đây chỉ hiện {MAX_ROWS} dòng đầu. Xem đầy đủ trong file JSON.")
            w("")
            byrule = Counter(f["rule"] for f in fs)
            w("| Quy tắc | Số lượng |")
            w("|---|--:|")
            for k in sorted(byrule):
                w(f"| {k} | {byrule[k]} |")
            w("")
        w("| Note | Mã | Mức | Mô tả | Đề xuất | Bản vá |")
        w("|---|---|---|---|---|---|")
        for f in fs[:MAX_ROWS]:
            w(f"| `{_cell(f['note'])}` | {f['rule']} | {f['severity']} | {_cell(f['message'])} | {_cell(f['suggestion'])} | {', '.join(f['patch_ids'])} |")
    w("")
    w("## Bản vá đề xuất")
    w("")
    if r["patches"]:
        w("Chỉ áp dụng bằng `--apply --approve <mã>`. Xem `proposed_changes.diff` để biết nội dung.")
        w("")
        w("| Mã | Note | Quy tắc | Mô tả |")
        w("|---|---|---|---|")
        for p in r["patches"][:MAX_ROWS]:
            w(f"| {p['id']} | `{_cell(p['note'])}` | {p['rule']} | {_cell(p['description'])} |")
    else:
        w("Không có bản vá sửa được bằng máy.")
    if "apply" in r:
        w("")
        w("## Kết quả áp dụng")
        w("")
        w(f"- Đã áp dụng: {', '.join(r['apply']['applied']) or 'không có'}")
        for s in r["apply"]["skipped"]:
            w(f"- Bỏ qua {s['id']}: {_cell(s['reason'])}")
    if r["source_conflicts"]:
        w("")
        w("## Xung đột và cảnh báo nguồn")
        w("")
        for c in r["source_conflicts"]:
            w(f"- {c['code']}: {_cell(c['message'])}")
    if r["warnings"]:
        w("")
        w("## Cảnh báo")
        w("")
        for x in r["warnings"]:
            w(f"- {_cell(x)}")
    if r["missing_in_vault"]:
        w("")
        w("## Khái niệm có trong graph nhưng chưa có note")
        w("")
        for m in r["missing_in_vault"][:MAX_ROWS]:
            w(f"- `{m['id']}`: {_cell(m['label'])}")
    if r["not_in_graph"]:
        w("")
        w("## Note khái niệm không ghép được với graph")
        w("")
        for m in r["not_in_graph"][:MAX_ROWS]:
            w(f"- `{_cell(m)}`")
    w("")
    w("## Ghi chú")
    w("")
    for n in r["notes"]:
        w(f"- {n}")
    return "\n".join(L) + "\n"
