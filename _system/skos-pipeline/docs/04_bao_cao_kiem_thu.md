# Báo cáo kiểm thử

Ngày chạy: 2026-12-12. Môi trường: Linux, Python 3.11, 3.12, 3.13. Không có mạng tới Wikidata, DBpedia, schema.org.

## Tóm tắt

- **215 test, đạt cả 215** trên cả ba phiên bản Python.
- **32 đột biến cố ý, bị phát hiện cả 32.** Đột biến là lỗi tôi cài vào bản sao của mã để xem test có đỏ không.
- Chạy thật bằng tiến trình riêng trên file thật: vault không bị đổi khi không có `--apply`, `git diff` sau khi vá chỉ đổi đúng dòng dự kiến.
- **Chưa kiểm với Wikidata và DBpedia thật.** Đây là giới hạn lớn nhất, xem mục "Chưa kiểm".

## Số test theo nhóm

| Nhóm | File | Số test |
|---|---|--:|
| Tiện ích, cache, HTTP | `test_util_cache_http.py` | 23 |
| Nguồn dữ liệu, resolver | `test_sources.py` | 28 |
| Graph, schema, xuất file | `test_graph_schema_export.py` | 30 |
| Frontmatter và vá theo dòng | `test_frontmatter.py` | 47 |
| Vault checker, bản vá | `test_vault_patch.py` | 34 |
| Cấu hình, báo cáo, CLI | `test_config_report_cli.py` | 33 |
| Tích hợp toàn pipeline | `test_integration.py` | 16 |
| Truy vết SFMECA | `test_traceability.py` | 4 |

## Tiêu chí nghiệm thu (đặc tả mục 10.1)

| Mã | Kết quả | Bằng chứng | Ghi chú |
|---|---|---|---|
| A-01 | Đạt | `test_a01_a02_wikidata_graph` | 13 khái niệm. **Dữ liệu giả lập** |
| A-02 | Đạt | cùng test | `rdflib` nạp được, IRI đúng, không còn `wd:` làm giao thức |
| A-03 | Đạt | `test_a03_local_turtle_and_merge_with_wikidata` | Local thật; phần Wikidata là dữ liệu giả |
| A-04 | Đạt | `test_a04_dbpedia_graph_valid` | **Dữ liệu giả lập** |
| A-05 | Đạt | `test_a05_a06_detection_...` | V-01, V-05, V-07, V-09, V-12 phát hiện đúng note |
| A-06 | Đạt | cùng test và chạy thật | So mã băm sha256 từng file |
| A-07 | Đạt | `test_a07_apply_changes_only_expected_fields` và chạy thật | So từng byte |
| A-08 | Đạt | `test_a08_*` | Cache nguội và cache ấm cho kết quả giống từng byte |
| A-09 | Đạt | `test_a09_offline_blocks_socket_...` | Chặn `socket.connect`, không có kết nối nào |
| A-10 | Đạt | `test_performance_1000_notes` | **0,09 đến 0,12 giây** cho 1.000 note (ngưỡng 10 giây) |
| A-11 | Đạt | `test_gitignore_warning_end_to_end` | Dùng Git thật |

## Tiêu chí thủ công (mục 10.2)

| Mã | Trạng thái |
|---|---|
| M-01 Chạy với Wikidata và DBpedia thật | **Chưa làm được.** Proxy trả 403. Chương trình thoát mã 3 sau 15 giây như thiết kế |
| M-02 Mở báo cáo trong Obsidian | **Chưa làm.** Không có Obsidian trong môi trường này |
| M-03 `git diff` sau `--apply` trên vault thật | **Làm một phần.** Vault thử gồm 3 note do tôi tạo, không phải vault thật của bạn. Diff đúng: 3 dòng thêm, 1 dòng đổi, 2 file |

## Chạy thật bằng tiến trình riêng

Chạy `python skos_pipeline.py` như người dùng, không qua pytest, với file Turtle và vault thật trong thư mục tạm:

1. `--source local --offline --vault`: thoát mã 0, 0 yêu cầu mạng, tạo 7 tệp, vault không đổi byte nào.
2. Quét lại trong vault có Git: `git status` sạch, vì `_generated/` bị `.gitignore` bỏ qua.
3. `--apply --approve` hai trong bốn bản vá: `git diff` chỉ có 2 file thay đổi. Hai bản vá chưa duyệt không bị đụng.
4. Quét lại sau khi vá: V-09 và V-12 biến mất, còn lại V-13 và V-15 (chưa duyệt).
5. Gọi Wikidata thật: bị chặn, thoát mã 3, thông báo lỗi nêu tên máy chủ.

## Thử nghiệm đột biến

Script `docs/mutation_check.py` cài từng lỗi vào bản sao và chạy toàn bộ test. Kết quả: **32/32 bị phát hiện**.

Lần chạy đầu: 29/31. Hai đột biến sống sót đã lộ hai lỗ hổng trong test, đã vá:

- Test miễn trừ `top_concept` của V-14 dùng note có liên kết ngược, nên miễn trừ chưa bao giờ được kiểm tra.
- Chưa có test cho yêu cầu "khóa JSON sắp xếp".

## Những gì kiểm thử đã tìm ra

Lỗi của **mã chương trình** (đã sửa):

- F-24: lỗi một truy vấn `narrower` làm hủy cả lần chạy, trái với cam kết trong SFMECA.
- Hai quy tắc cùng đề xuất một sửa đổi tạo ra hai bản vá trùng nhau với mã khác nhau.
- Báo cáo chèn ký tự ẩn vào `[[...]]`. Người dùng sao chép đề xuất sẽ mang theo ký tự ẩn đó và làm hỏng liên kết.
- Thông báo lỗi mạng chứa cả URL truy vấn dài.
- Một dòng trong `cli.py` xử lý `graph_term` sai thứ tự ưu tiên toán tử. Nhánh `--graph` chưa có test, nay đã có.

Lỗi của **test do tôi viết** (đã sửa):

- So khớp chuỗi con (`"skos:Concept" in "skos:ConceptScheme"`) khiến nút ConceptScheme bị tính là khái niệm.
- Hai test đếm sai số note ghép được, một test kỳ vọng sai độ sâu của DBpedia.
- Hai assertion viết bằng `or` nên gần như luôn đúng. Đã thay bằng kiểm tra chính xác.

Chỗ **đặc tả khác mã** (đã chỉnh đặc tả, xem đặc tả mục 13): `@context` từ xa luôn bị từ chối; chuỗi nhãn dự phòng.

## Chưa kiểm

- **Hành vi với Wikidata và DBpedia thật.** Dữ liệu giả lập do tôi viết theo cách tôi hiểu định dạng phản hồi. Nếu dịch vụ thật trả khác, adapter có thể sai mà test vẫn đạt.
- Các mã Wikidata trong tập hạt giống "trừu tượng" của schema mapper (`Q151885`, `Q7184903`, `Q11862829`, `Q2465832`, `Q17737`) chưa kiểm chứng. Chỉ ảnh hưởng nhãn `schema:Intangible`.
- Windows và macOS. Mã dùng `pathlib`, nhưng chưa chạy.
- Vault lớn thật của bạn, và Obsidian thật (wikilink trong dấu nháy ngược có tạo liên kết ngược hay không).
- Kiểm tra song song: hai tiến trình cùng ghi một `index.json`. Có ghi nguyên tử, nhưng chưa có test đua tranh (race test).
- Bộ từ vựng schema.org đầy đủ. Chỉ kiểm bằng danh sách chọn lọc đi kèm và một file giả nhỏ.

## Cách chạy lại

```bash
python -m pytest                  # 215 test
python docs/mutation_check.py     # 32 đột biến, mất vài phút
```
