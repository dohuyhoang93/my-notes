# SKOS–Schema.org Concept Pipeline cho Obsidian

Công cụ dòng lệnh. Nhập một thuật ngữ, nhận đồ thị khái niệm theo chuẩn SKOS (chuẩn mô tả quan hệ khái niệm của W3C) và kiểm tra vault Obsidian của bạn.

## Đọc trước

- **Chưa kiểm với Wikidata và DBpedia thật.** Môi trường phát triển bị chặn mạng tới hai dịch vụ này.
- Hai adapter (bộ nối với nguồn dữ liệu) chỉ được kiểm bằng dữ liệu giả lập tự viết.
- Lần chạy đầu với mạng thật, hãy kiểm tra kết quả bằng mắt. Báo lỗi cho tôi nếu phản hồi khác dự kiến.
- Nguồn `local` (file SKOS của bạn) được kiểm bằng file thật, không cần mạng.

## Cài đặt

```bash
pip install requests pyyaml rdflib      # cần Python 3.11 trở lên
pip install pytest                      # chỉ để chạy test
```

## Chạy nhanh

```bash
# 1. Tạo graph từ Wikidata
python skos_pipeline.py --term "artificial intelligence"

# 2. Tạo graph và kiểm tra vault (vault không bị sửa)
python skos_pipeline.py --term "trí tuệ nhân tạo" --lang vi --vault ~/MyVault

# 3. Chỉ kiểm tra cấu trúc vault, không cần graph và không cần mạng
python skos_pipeline.py --vault ~/MyVault

# 4. Xem bản vá đề xuất rồi áp dụng bản bạn chọn
python skos_pipeline.py --vault ~/MyVault --apply --approve P-12ab34cd,P-56ef78ab
```

## Nguyên tắc an toàn

- Mặc định chỉ đọc vault. Chỉ `--apply` kèm `--approve` mới sửa note.
- Mỗi bản vá có mã `P-xxxxxxxx`, xem trong `patches/proposed_changes.diff`.
- Note bị sửa sau lúc quét sẽ được bỏ qua, không bị ghi đè.
- Chương trình giữ nguyên chú thích, thứ tự khóa, kiểu xuống dòng và BOM của note. BOM là ký tự đánh dấu mã hóa ở đầu file.
- Nên đặt vault trong Git để xem `git diff` sau khi vá.

## Đầu ra

Mặc định nằm trong `_generated/skos/` (trong vault nếu có `--vault`).

| Tệp | Nội dung |
|---|---|
| `graphs/<slug>__<mã>.jsonld` | Đồ thị SKOS và schema.org |
| `graphs/<slug>__<mã>.ttl` | Cùng nội dung dạng Turtle (khi dùng `--turtle`) |
| `index.json` | Danh sách các lần chạy |
| `reports/validation.md` và `.json` | Báo cáo kiểm tra vault |
| `patches/proposed_changes.diff` và `patches.json` | Bản vá đề xuất |

Thêm `_generated/` và `.skos-cache/` vào `.gitignore`. Dùng `--check-gitignore` để được nhắc.

## Các cờ chính

| Cờ | Ý nghĩa |
|---|---|
| `--term`, `--id` | Thuật ngữ, hoặc mã cụ thể như `wd:Q11660` |
| `--source` | Nguồn, cách nhau bằng dấu phẩy: `wikidata`, `dbpedia`, `local`. Thứ tự là ưu tiên |
| `--local-file` | File SKOS cho nguồn `local` (`.ttl`, `.rdf`, `.jsonld`, `.nt`) |
| `--lang` | Ngôn ngữ ưu tiên, mặc định `en` |
| `--depth`, `--limit` | Độ sâu 1 hoặc 2; số khái niệm tối đa |
| `--vault` | Vault cần kiểm tra |
| `--graph` | Dùng graph JSON-LD có sẵn, không truy xuất lại |
| `--report-only` | Dùng graph đã tạo trước đó |
| `--offline` | Không dùng mạng. Chỉ dùng cache và file local |
| `--refresh` | Bỏ qua cache, tải lại |
| `--fail-on error` | Thoát mã 1 nếu có lỗi. Hữu ích cho CI (chạy tự động) |
| `--config` | File cấu hình YAML, xem `config.example.yaml` |

Cờ dòng lệnh luôn thắng file cấu hình. Xem đủ cờ bằng `--help`.

## Mã thoát

| Mã | Ý nghĩa |
|--:|---|
| 0 | Thành công |
| 1 | Có phát hiện đạt ngưỡng `--fail-on` |
| 2 | Không tìm thấy khái niệm (có gợi ý gần đúng) |
| 3 | Lỗi mạng và không có cache |
| 4 | Nhiều khái niệm khớp. Chạy lại với `--id` |
| 5 | Có bản vá bị bỏ qua khi `--apply` |
| 64 | Tham số hoặc cấu hình sai |
| 65 | Dữ liệu đầu vào sai |
| 70 | Lỗi nội bộ |

## Khai báo trong note khái niệm

```yaml
---
type: concept
prefLabel: "trí tuệ nhân tạo"        # hoặc { en: "...", vi: "..." }
altLabel: ["AI"]
broader:
  - "[[Khoa học máy tính]]"          # BẮT BUỘC có dấu nháy
related:
  - "[[Khoa học nhận thức]]"
concept_id: "wd:Q11660"              # tùy chọn: giúp ghép note với graph chính xác
schema_type: DefinedTerm             # tùy chọn
top_concept: true                    # tùy chọn: khái niệm gốc, không cần broader
---
```

Không đặt dấu nháy, YAML hiểu `[[A]]` là danh sách lồng nhau. Quy tắc V-12 sẽ báo và đề xuất sửa.

## Quy tắc kiểm tra

| Mã | Mức | Nội dung |
|---|---|---|
| V-00 | Error | Không đọc được frontmatter |
| V-01, V-02 | Error | Thiếu hoặc rỗng `prefLabel` |
| V-03 | Warning | `prefLabel` trùng giữa hai note |
| V-04 | Warning | Note giống khái niệm nhưng thiếu `type: concept` |
| V-05 | Error | Liên kết trỏ tới note không tồn tại |
| V-06 | Warning | `broader` trong note không có trong graph (chỉ cho note đã ghép được) |
| V-07 | Error | Vòng lặp `broader` |
| V-08 | Warning | Cùng một đích ở cả `broader` và `narrower` |
| V-09 | Warning | `related` không đối xứng |
| V-10 | Warning | `related` trùng quan hệ cha–con |
| V-11 | Warning | `schema_type` không có trong danh sách cho phép |
| V-12 | Warning | Wikilink sai dạng |
| V-13, V-15 | Info | Graph có `altLabel` hoặc quan hệ mà note chưa có |
| V-14 | Info | Note mồ côi |
| V-16 | Error | Sai kiểu dữ liệu, ví dụ `prefLabel: No` thành giá trị logic |

## Chạy test

```bash
python -m pytest                    # 215 test
python docs/mutation_check.py       # cài lỗi cố ý để kiểm tra test có bắt được không (mất vài phút)
```

## Tài liệu

- `docs/01_danh_gia_thach_thuc.md`: 50 điểm yếu của đặc tả ban đầu.
- `docs/02_sfmeca.md`: phân tích lỗi phần mềm, 43 chế độ lỗi.
- `docs/03_dac_ta_v2.md`: đặc tả đã điều chỉnh. Mục 11 nêu giới hạn đã biết.
- `docs/04_bao_cao_kiem_thu.md`: kết quả kiểm thử và những gì chưa kiểm.
