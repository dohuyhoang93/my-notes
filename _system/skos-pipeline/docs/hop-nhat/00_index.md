# Hợp nhất Vault ↔ Pipeline — bộ tài liệu

Ba bước theo thứ tự:

1. [`01_req.md`](01_req.md) — yêu cầu (DR/FR/NFR/CON/OPS) và tiêu chí nghiệm thu.
2. [`02_sfmeca.md`](02_sfmeca.md) — 40 chế độ lỗi của kiến trúc hợp nhất, có RPN trước/sau.
3. [`03_spec.md`](03_spec.md) — đặc tả kỹ thuật: adapter, IRI, scheme, collection, exporter, validator, patcher, aligner, CLI, lộ trình.

Tài liệu tham chiếu:

- [`../03_dac_ta_v2.md`](../03_dac_ta_v2.md) — đặc tả pipeline hiện hành.
- [`../02_sfmeca.md`](../02_sfmeca.md) — SFMECA gốc của pipeline (43 chế độ lỗi).
- `AGENTS.md` (gốc vault) — quy chuẩn Schema.org/SKOS của vault.

## Trạng thái

**Đề xuất, chưa triển khai.** Chưa có dòng code nào được sửa; chưa note nào bị vá.

## Đường cơ sở đo ngày 2026-12-13

Áp đúng bảng phân loại ở SPEC §8 lên 79 note gốc:

| Lớp | Số lượng | Ghi chú |
|---|---:|---|
| `concept` | **53** | khớp `AGENTS.md` §3.1 |
| `collection` | 4 | 4 MOC |
| `document` | 20 | `AGENTS.md` §3.2 ghi 18 — sai lệch cần xử lý |
| `skip` | 2 | `00 - Knowledge Dashboard`, `AGENTS.md` |
| không note nào vào nhánh legacy | — | vault đã native hoàn toàn |

Chỉ số khác: 55 file có `skos:broader`/`skos:inScheme` (53 L1 + 2 template), 54 note L1 có `skos:definition`, 0 `exactMatch`, 10/18 thể loại đang dùng, pipeline cũ nhận **0/104** note là khái niệm và gắn sai `type: concept` vào 6 tài liệu L2.

## Con số then chốt

| Chỉ số | Giá trị |
|---|---:|
| Chế độ lỗi trong SFMECA | 40 |
| Dòng bắt buộc xử lý (RPN ≥ 100 hoặc S ≥ 9) | 28 |
| Tổng RPN trước → sau | 6967 → 523 |
| RPN lớn nhất trước → sau | 720 (M-01) → 32 (M-16) |
| Yêu cầu trong REQ (DR/FR/NFR/CON/OPS) | 44 |
| Quy tắc kiểm tra V-xx | 28 (V-00…V-16, V-20…V-30) |
| Tiêu chí nghiệm thu | 13 (AC-01…AC-13) |
