# Bước 1 — Đánh giá và thách thức đặc tả v1.1

Đối tượng: `spec_skos_schema_pipeline.md` (phiên bản 1.1, gồm Phụ lục A).
Cách đọc: mỗi phát hiện có mã `C-xx`, mức độ, vấn đề, và hướng giải quyết.
Mức độ: **Nghiêm trọng** (làm chương trình sai hoặc không chạy được), **Cao** (gây lỗi dữ liệu hoặc hiểu nhầm), **Trung bình**, **Thấp**.

## Môi trường đã kiểm tra

- Phiên làm việc này **không truy cập được** Wikidata, DBpedia và schema.org (proxy từ chối, mã 403).
- Hệ quả: các adapter mạng được kiểm thử bằng dữ liệu giả lập đúng định dạng phản hồi, không phải dữ liệu thật.
- Phần này được ghi lại để tránh hiểu nhầm về mức độ đã xác minh.

## A. Mâu thuẫn nội tại trong đặc tả

| Mã | Mức | Vấn đề | Hướng giải quyết trong v2.0 |
|---|---|---|---|
| C-01 | Nghiêm trọng | `--dry-run` mặc định bật, nhưng FR-05 cấm ghi file graph khi dry-run. Chạy ví dụ đầu tiên sẽ không tạo ra file nào, trái với tiêu chí nghiệm thu. | Bỏ `--dry-run`. Chỉ bảo vệ vault: không sửa note nếu thiếu `--apply`. File đầu ra luôn được ghi vào thư mục đầu ra. |
| C-02 | Cao | `--dry-run` (mặc định true) và `--apply` (mặc định false) là hai cờ cùng nghĩa, có thể mâu thuẫn khi dùng chung. | Chỉ giữ `--apply`. Giữ `--dry-run` như cờ tương thích, báo lỗi nếu dùng cùng `--apply`. |
| C-03 | Cao | Mục 5 định nghĩa thư mục `./output`, `./cache`. Phụ lục A đổi sang `_generated/skos/...` và `.skos-cache/`. Hai bộ mặc định cùng tồn tại. | Một bộ duy nhất: gốc `_generated/skos`, cache `.skos-cache`. `--out` là thư mục gốc, các cờ `--*-dir` ghi đè từng phần. |
| C-04 | Cao | Mã thoát 2 vừa là "không tìm thấy khái niệm" (mục 9), vừa là mã lỗi cú pháp mặc định của `argparse` (thư viện đọc tham số dòng lệnh của Python). | Bảng mã thoát mới. Lỗi tham số dùng mã 64. Mã 2 chỉ dành cho "không tìm thấy". |
| C-05 | Cao | `source` có ba nghĩa khác nhau: IRI của trang gốc (mục 5, ánh xạ `schema:sameAs`), tên nguồn như `"dbpedia"` (A.1), và mảng tên nguồn (A.4). | Tách thành `sameAs` (IRI), `sourceName` (tên nguồn, mảng), `retrievedAt` (thời điểm lấy). |
| C-06 | Cao | FR-06 chỉ kiểm tra note có `type: concept`. Nhưng V-04 cảnh báo note có `type` khác `concept`. Quy tắc V-04 không bao giờ kích hoạt. | V-04 chỉ áp dụng cho note "giống khái niệm": có `prefLabel`, `broader`, `narrower`, `related`, `concept_id` hoặc `schema_type` nhưng thiếu `type: concept`. |
| C-07 | Trung bình | FR-03 nói gắn `schema:Thing` hoặc `schema:Intangible`. FR-04 nói mặc định `Thing`, thêm `Intangible` nếu "trừu tượng". Hai chỗ lệch nhau. | Một quy tắc duy nhất trong FR-04 mới, có định nghĩa kiểm chứng được (xem C-12). |
| C-08 | Trung bình | A.1 quy định `definition` ưu tiên cố định: local, Wikidata, DBpedia. Các trường khác theo thứ tự người dùng khai báo. | Mọi trường đều theo thứ tự nguồn người dùng khai báo. Bỏ ngoại lệ riêng cho `definition`. |
| C-09 | Trung bình | A.2 dùng `priority` (số) trong file cấu hình. A.1 dùng thứ tự trong `--source`. Hai cơ chế ưu tiên khác nhau. | Thứ tự trong danh sách là ưu tiên. Trường `priority` nếu có chỉ dùng để sắp xếp danh sách. |
| C-10 | Trung bình | "Kết quả deterministic" (lặp lại được), nhưng `retrieved_at` và "thời điểm tạo" trong `index.json` là thời gian chạy. | `retrievedAt` lấy từ thời điểm ghi cache. `generated_at` nằm riêng, bị loại khỏi phép so sánh. Có biến môi trường `SKOSPIPE_FIXED_TIME` để cố định. |
| C-11 | Thấp | `--term` bắt buộc, nhưng `--report-only` và kiểm tra vault không cần truy xuất khái niệm mới. | `--term` hoặc `--graph` là một trong hai. Chỉ có `--vault`: chạy các quy tắc cấu trúc, bỏ qua quy tắc cần graph. |

## B. Lỗi kỹ thuật trong đặc tả

| Mã | Mức | Vấn đề | Hướng giải quyết |
|---|---|---|---|
| C-12 | Nghiêm trọng | Ví dụ JSON ở mục 5 sai cú pháp: `"broader": [{"@id": "wd:Q...)}]` thiếu dấu đóng. | Viết lại ví dụ hợp lệ, kiểm tra tự động bằng `rdflib`. |
| C-13 | Nghiêm trọng | Context JSON-LD dùng `wd:Q11660` nhưng **không khai báo tiền tố `wd`**. Trình phân tích hiểu `wd:Q11660` là một IRI tuyệt đối với "giao thức" `wd`. Đồ thị RDF sinh ra sai danh tính. | Khai báo đủ `wd`, `dbr`, `dct`, `prov`, `xsd` trong context. Test kiểm tra IRI sau khi nạp bằng `rdflib`. |
| C-14 | Nghiêm trọng | `broader` có thể chứa `rdfs:subClassOf` của DBpedia, nhưng bài viết DBpedia (ví dụ `dbr:Artificial_intelligence`) là thực thể, không phải lớp. Hầu hết kết quả `broader` sẽ rỗng. | Với bài viết: dùng `dct:subject` (thể loại Wikipedia) làm `broader`, gắn nhãn `kind`. Với lớp: dùng `rdfs:subClassOf`. Ghi rõ giới hạn. |
| C-15 | Nghiêm trọng | Tìm "gần đúng" bằng SPARQL trên toàn Wikidata (`CONTAINS`, `REGEX`) gần như chắc chắn quá thời gian chờ. | Khớp chính xác bằng SPARQL với `VALUES` (có chỉ mục). Tìm gần đúng bằng API `wbsearchentities` của Wikidata. |
| C-16 | Cao | Wikidata phân biệt hoa thường trong nhãn. Chuẩn hóa thành chữ thường sẽ không khớp nhãn viết hoa chữ đầu. | Thử nhiều biến thể (nguyên văn, chữ thường, viết hoa chữ đầu). Khóa cache dùng dạng gập hoa thường. |
| C-17 | Cao | Kết quả khớp tên có thể là trang định hướng, thể loại hoặc danh sách (ví dụ "Mercury"). | Loại các lớp `Q4167410`, `Q4167836`, `Q13406463`, `Q11266439` khỏi ứng viên. |
| C-18 | Cao | Giới hạn `--limit` mà không có `ORDER BY` thì kết quả không ổn định, vi phạm yêu cầu lặp lại được. | Mọi truy vấn có sắp xếp rõ ràng. Cắt bớt theo thứ tự cố định: khoảng cách, loại quan hệ, mã. |
| C-19 | Cao | Không nói rõ cách xử lý mệnh đề bị đánh dấu "deprecated" (bị loại bỏ) của Wikidata. | Bỏ qua mệnh đề có `rank = deprecated`. |
| C-20 | Cao | Wikimedia yêu cầu `User-Agent` mô tả rõ. Thiếu sẽ bị từ chối (403/429). Đặc tả không nhắc. | Mọi yêu cầu có `User-Agent`, giới hạn tốc độ, tôn trọng `Retry-After`. |
| C-21 | Cao | Cache theo `term + lang` bỏ sót nguồn, độ sâu, giới hạn. Hai lần chạy khác nguồn dùng chung khóa sẽ trả nhầm. | Cache theo từng yêu cầu HTTP (URL + tham số đã sắp xếp). Có hạn dùng (TTL) và cờ `--refresh`. |
| C-22 | Cao | Khi mạng lỗi, "dùng cache nếu có" âm thầm trả dữ liệu cũ. | Vẫn dùng, nhưng ghi cảnh báo và đánh dấu `stale` trong index và báo cáo. |
| C-23 | Cao | Bộ phân tích RDF của `rdflib` có thể tự tải `@context` từ xa trong file `.jsonld` của nguồn local. Điều này phá cam kết `--offline` và là rủi ro tải nội dung ngoài ý muốn. | Quét trước file, từ chối `@context` là URL khi ở chế độ offline. Giới hạn kích thước file. |
| C-24 | Cao | Nhãn tạm của nguồn local lấy từ **tên file**. Một file chứa hàng trăm khái niệm sẽ gán cùng một nhãn cho tất cả. | Dùng phần cuối của IRI (sau `#` hoặc `/`) làm nhãn tạm, kèm cảnh báo. |
| C-25 | Cao | Thư viện `python-frontmatter` ghi lại YAML bằng cách dựng lại toàn bộ khối. Mất chú thích, đổi dấu nháy, đổi thứ tự khóa. Vi phạm tiêu chí "Git diff chỉ đổi trường dự kiến". | Không dùng thư viện đó để ghi. Vá theo dòng, rồi nạp lại để kiểm chứng các khóa khác không đổi. |
| C-26 | Cao | Trong YAML, `broader: [[Note]]` **không phải** chuỗi. Nó là danh sách lồng nhau. Bộ đọc mặc định không báo lỗi nhưng cho ra dữ liệu sai. | Bộ đọc nhận diện dạng lồng, quy về `[[Note]]`, và báo V-12 kèm bản vá thêm dấu nháy. |
| C-27 | Cao | Quy tắc YAML 1.1: giá trị `No`, `Yes`, `On` thành kiểu logic (vấn đề "Na Uy"). Nhãn tiếng Anh như "No" thành `False`. | Kiểm tra kiểu: `prefLabel` không phải chuỗi là lỗi V-16 kèm gợi ý đặt trong dấu nháy. |
| C-28 | Cao | Không nói cách ghép note với khái niệm trong graph. Không có trường nào định danh. Mọi quy tắc so sánh graph đều không xác định. | Thêm trường `concept_id` (tùy chọn). Dự phòng: khớp nhãn không phân biệt hoa thường, chỉ khi duy nhất. |
| C-29 | Cao | Không nói cách phân giải wikilink thành note. Obsidian dùng tên file, bí danh `aliases`, đường dẫn rút gọn. | Quy tắc phân giải riêng, ghi trong đặc tả, kiểm thử riêng. |
| C-30 | Cao | "Đã duyệt" trong `--apply` không có cơ chế duyệt nào. Không rõ ai duyệt, duyệt bằng cách nào. | Mỗi bản vá có mã ổn định `P-xxxxxxxx`. Chỉ áp dụng bản vá được liệt kê trong `--approve`. |
| C-31 | Cao | Không bảo vệ khi người dùng đang sửa note trong Obsidian lúc chạy `--apply`. Có thể ghi đè thay đổi mới. | Lưu mã băm (sha256) lúc quét. Nếu file đổi trước khi ghi thì bỏ qua. Ghi nguyên tử (file tạm rồi đổi tên). |
| C-32 | Cao | Quy tắc V-06 so graph của **một** thuật ngữ với cả vault. Phần lớn khái niệm trong vault không nằm trong graph nhỏ đó, gây hàng loạt cảnh báo giả. | Chỉ so sánh với note đã ghép được vào graph. Giảm xuống Info nếu graph bị cắt bớt. |
| C-33 | Cao | Quy tắc V-10 chỉ nên kiểm tra quan hệ cha–con trực tiếp. Chuẩn SKOS (điều kiện toàn vẹn S27) cấm `related` trùng với `broaderTransitive` (cha gián tiếp). | Kiểm tra cả tổ tiên và hậu duệ gián tiếp trong vault. |
| C-34 | Trung bình | V-08 "mâu thuẫn" không được định nghĩa. Ngoài ra SKOS cho phép nhiều cha (phân cấp đa cha), nên hai cha khác nhau không phải mâu thuẫn. | V-08: cùng một đích nằm ở cả `broader` và `narrower`. Phân biệt rõ với đa cha hợp lệ. |
| C-35 | Trung bình | C-01 cũ (nguồn mâu thuẫn về cha) cũng nhầm đa cha là mâu thuẫn. | Mã xung đột mới: nhãn khác nhau (K-01), vòng lặp do hợp nhất (K-02), nguồn bổ sung không ghép được (K-03). |
| C-36 | Trung bình | V-12 "sai định dạng" không định nghĩa thế nào là đúng. | Định nghĩa bằng biểu thức chính quy: đúng là `[[Tên]]`, không có `|`, `#`, `^`, đường dẫn, khoảng trắng thừa. |
| C-37 | Trung bình | V-11 cần "danh sách cho phép" nhưng không cung cấp. FR-04 cấm "bịa type" nhưng không có nguồn tham chiếu để kiểm tra. | Kèm danh sách kiểu schema.org thường dùng. Cho phép nạp bộ từ vựng đầy đủ bằng `--schema-vocab`. |
| C-38 | Trung bình | V-14 cần liên kết ngược từ **toàn vault** (kể cả phần thân note), nhưng FR-06 chỉ nói đọc frontmatter. Khái niệm gốc hợp lệ có thể không có cha. | Quét phần thân note (bỏ qua khối mã). Thêm trường `top_concept: true` để miễn trừ. |
| C-39 | Trung bình | Tên file chuẩn hóa từ term gây trùng tên (hai khái niệm cùng tên, hai nguồn khác nhau). `đ` không tách được bằng chuẩn NFD. Windows có tên dành riêng như `CON`. | Tên: `<slug>__<mã>.jsonld`. Bảng thay `đ`→`d`. Tránh tên dành riêng. Dự phòng băm khi slug rỗng. |
| C-40 | Trung bình | `index.json` ghi đè mỗi lần chạy, mất lịch sử. Tên "file index tổng" gợi ý nó gom nhiều lần chạy. | `index.json` chứa danh sách các lần chạy, cập nhật theo đường dẫn graph, sắp xếp cố định. |
| C-41 | Trung bình | Ghi vào vault (mặc định theo A.3) làm báo cáo `.md` xuất hiện trong vault và có thể bị quét lại ở lần sau. | Loại các thư mục đầu ra khỏi quét. Báo cáo dùng dấu nháy ngược thay vì wikilink để không tạo liên kết ngược. |
| C-42 | Trung bình | "Không ghi ngoài `--out` và vault" mâu thuẫn với việc ghi cache và với `--jsonld-dir` ngoài vault (ví dụ trong A.3). | Danh sách cho phép ghi: cache, các thư mục đầu ra, và (khi `--apply`) đúng các note được duyệt. |
| C-43 | Trung bình | Đường dẫn tương đối tính từ gốc vault khi có `--vault`, nhưng từ thư mục hiện hành khi không có. Cũng nói "CLI hơn config" nhưng không nói cách phân biệt giá trị mặc định với giá trị người dùng gõ. | Ghi rõ hai gốc. Mặc định của `argparse` đặt `None`, hợp nhất theo thứ tự: CLI, config, mặc định. |
| C-44 | Trung bình | Nhiều ứng viên bắt "người dùng chọn" nhưng CI và test không tương tác được. `--id` có trong FR-01 nhưng không có trong bảng tham số. | Thêm `--id`, `--non-interactive`. Mã thoát 4 kèm danh sách ứng viên dạng JSON. |
| C-45 | Trung bình | Hợp nhất nhiều nguồn cần biết hai URI cùng chỉ một khái niệm. Đặc tả chỉ nói "theo `skos:exactMatch` nếu có". Không có cách khớp nguồn bổ sung. | Ghép bằng `owl:sameAs`, `skos:exactMatch`, và liên kết Wikipedia. Không ghép được thì bỏ qua và cảnh báo K-03, không đoán. |
| C-46 | Trung bình | Chỉ dùng P279 (lớp con) khiến thực thể cụ thể (người, nơi chốn) không có `broader`. Chúng dùng P31 (thể hiện của). | Tùy chọn `--broader-props`, mặc định `P279`. P31 luôn được lấy để ánh xạ schema.org. |
| C-47 | Trung bình | Tiêu chí "ít nhất 10 concept" phụ thuộc dữ liệu Wikidata trực tuyến đang thay đổi, không kiểm thử lặp lại được. | Tiêu chí tách đôi: dữ liệu mẫu cố định (kiểm thử tự động) và dữ liệu thật (kiểm thử thủ công, ghi nhận kết quả). |
| C-48 | Thấp | Phụ thuộc thừa: `python-frontmatter` (gây C-25), `jsonschema` (không phù hợp kiểm JSON-LD), `rich` (không bắt buộc). | Bắt buộc chỉ `requests`, `PyYAML`, `rdflib`. Các thư viện khác tùy chọn. |
| C-49 | Thấp | "1.000 note dưới 10 giây" không nêu máy chuẩn. | Giữ ngưỡng, đo bằng test hiệu năng và ghi kết quả đo được. |
| C-50 | Thấp | Ngày giờ không có múi giờ, đường dẫn Windows, xuống dòng CRLF, BOM, khóa YAML có dấu nháy chưa được nhắc. | Mục "tương thích" trong v2.0 và test riêng cho CRLF, BOM. |

## C. Câu hỏi mở trong đặc tả — đã chốt

| Câu hỏi | Quyết định |
|---|---|
| Cần nguồn thứ hai không? | Có (Phụ lục A). Giữ nguyên, sửa cách hợp nhất. |
| Xuất Turtle không? | Có, tùy chọn `--turtle`. Chi phí thấp vì đã có `rdflib`. |
| Cần plugin Obsidian không? | Ngoài phạm vi. Giữ CLI. |
| So sánh với bộ từ vựng chuyên ngành? | Đã được nguồn `local` đáp ứng. Không làm thêm. |

## D. Những gì đặc tả làm tốt (giữ nguyên)

- Mặc định chỉ đọc, bản vá cần duyệt.
- Tách sáu module độc lập.
- Dùng JSON-LD làm định dạng trung gian.
- Tách rõ SKOS (quan hệ khái niệm) khỏi schema.org (phân loại).
- Có kế hoạch kiểm thử và bảng rủi ro.
