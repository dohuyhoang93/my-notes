# Bước 2 — Phân tích SFMECA

SFMECA là phân tích chế độ lỗi, ảnh hưởng và mức nguy hại của phần mềm.
Mỗi dòng: một cách chương trình có thể sai, nguyên nhân, hậu quả, biện pháp, và test chứng minh biện pháp có tác dụng.

## Thang điểm

- **S** (nghiêm trọng): 10 là mất dữ liệu người dùng không phục hồi. 1 là không đáng kể.
- **O** (khả năng xảy ra): 10 là gần như chắc chắn. 1 là rất hiếm.
- **D** (khả năng phát hiện): 10 là không phát hiện được. 1 là chắc chắn bị phát hiện trước khi gây hại.
- **RPN** (chỉ số ưu tiên rủi ro) = S × O × D. Tối đa 1000.
- Bắt buộc có biện pháp khi RPN ≥ 100 hoặc S ≥ 9.
- Mục tiêu sau biện pháp: RPN < 100. Với S ≥ 9 thì O ≤ 1 và D ≤ 2.

Giá trị S, O, D là **đánh giá của người phân tích**, không đo được. Con số RPN do mã tính.

## Bảng chế độ lỗi

| Mã | Module | Chế độ lỗi | Nguyên nhân | Ảnh hưởng | S | O | D | RPN | Biện pháp | S' | O' | D' | RPN' | Kiểm chứng |
|---|---|---|---|---|--:|--:|--:|--:|---|--:|--:|--:|--:|---|
| F-01 | vault_checker / patcher | Ghi đè hoặc làm hỏng note người dùng | Ghi lại toàn bộ YAML; ghi không nguyên tử; mất điện giữa chừng | Mất nội dung note, mất chú thích YAML | 10 | 4 | 6 | **240** | Mặc định chỉ đọc. Vá theo dòng. Ghi file tạm rồi đổi tên. Nạp lại kiểm chứng khóa khác không đổi. | 10 | 1 | 2 | **20** | UT-PATCH-*, IT-APPLY-* |
| F-02 | patcher | Ghi đè thay đổi người dùng vừa sửa trong Obsidian | Note đổi giữa lúc quét và lúc ghi | Mất thay đổi mới | 9 | 4 | 7 | **252** | So mã băm sha256 trước khi ghi. Khác thì bỏ qua và báo. | 9 | 1 | 2 | **18** | UT-PATCH-HASH |
| F-03 | patcher | Áp dụng nhầm bản vá chưa duyệt | Mã bản vá đổi giữa các lần chạy; cờ duyệt mơ hồ | Sửa sai note | 9 | 3 | 5 | **135** | Mã bản vá là băm (note, thao tác), ổn định. Chỉ áp dụng mã nằm trong --approve. | 9 | 1 | 2 | **18** | UT-PATCH-ID, IT-APPLY-* |
| F-04 | patcher | Bản vá làm đổi định dạng/CRLF/BOM của note | Ghi bằng chế độ văn bản, chuẩn hóa xuống dòng | Diff Git lớn, đồng bộ xung đột | 6 | 6 | 4 | **144** | Đọc/ghi nhị phân, giữ kiểu xuống dòng và BOM, giữ nguyên phần thân. | 6 | 2 | 2 | **24** | UT-PATCH-CRLF |
| F-05 | vault_checker | Frontmatter YAML đọc sai kiểu (vấn đề 'Na Uy') | YAML 1.1 hiểu No/Yes/On là logic | Nhãn sai, báo lỗi sai | 6 | 5 | 6 | **180** | Kiểm tra kiểu trường, mã V-16, gợi ý đặt trong dấu nháy. | 6 | 2 | 2 | **24** | UT-FM-TYPES |
| F-06 | vault_checker | [[Note]] không có dấu nháy bị đọc thành danh sách lồng | Đặc điểm YAML | Quan hệ bị bỏ sót hoặc sai | 7 | 7 | 6 | **294** | Nhận diện dạng lồng, quy về [[Note]], báo V-12, vá thêm dấu nháy. | 7 | 2 | 2 | **28** | UT-FM-NESTED |
| F-07 | vault_checker | Nhiều cảnh báo giả từ so sánh với graph nhỏ | Graph một thuật ngữ so với cả vault | Người dùng bỏ qua báo cáo | 5 | 8 | 4 | **160** | Chỉ so với note đã ghép được vào graph. Hạ mức khi graph bị cắt. | 5 | 3 | 3 | **45** | UT-RULE-V06, IT-VAULT-* |
| F-08 | vault_checker | Ghép note với khái niệm sai | Trùng nhãn, không có concept_id | Đề xuất sửa sai | 7 | 5 | 5 | **175** | Ưu tiên concept_id. Khớp nhãn chỉ khi duy nhất. Mơ hồ thì không ghép. | 7 | 2 | 3 | **42** | UT-MATCH-* |
| F-09 | vault_checker | Phân giải wikilink khác Obsidian | Bí danh, đường dẫn rút gọn, hoa thường | Báo thiếu note giả hoặc bỏ sót | 6 | 5 | 5 | **150** | Bộ phân giải theo tên file, đường dẫn, aliases; kiểm thử riêng. | 6 | 2 | 2 | **24** | UT-LINK-* |
| F-10 | vault_checker | Vòng lặp broader gây treo hoặc tràn ngăn xếp | Đệ quy trên dữ liệu có vòng | Chương trình treo | 8 | 4 | 3 | **96** | Duyệt lặp (không đệ quy), có tập đã thăm; phát hiện bằng thành phần liên thông. | 8 | 1 | 1 | **8** | UT-CYCLE-* |
| F-11 | vault_checker | Vault lớn quét quá chậm | Đọc lặp, regex không giới hạn | Vượt 10 giây cho 1.000 note | 4 | 4 | 2 | **32** | Đọc một lần, biên dịch regex sẵn, bộ nạp YAML C nếu có; có test đo thời gian. | 4 | 2 | 1 | **8** | PT-1000 |
| F-12 | vault_checker | Frontmatter khổng lồ hoặc bí danh YAML lồng gây cạn bộ nhớ | Tệp độc hại hoặc hỏng | Treo, hết RAM | 6 | 2 | 4 | **48** | Giới hạn 64 KiB cho khối frontmatter; chỉ dùng safe_load. | 6 | 1 | 2 | **12** | UT-FM-LIMIT |
| F-13 | vault_checker | Đi theo liên kết tượng trưng ra ngoài vault | Symlink trỏ ra ngoài hoặc vòng lặp | Đọc/ghi ngoài vault | 8 | 2 | 5 | **80** | Không theo symlink; kiểm tra đường dẫn thực nằm trong gốc vault trước khi ghi. | 8 | 1 | 1 | **8** | UT-SYMLINK |
| F-14 | vault_checker | Lỗi mã hóa UTF-8 làm dừng toàn bộ | Tệp .md không phải UTF-8 | Dừng quét | 5 | 3 | 3 | **45** | Bắt lỗi từng file, ghi V-00, quét tiếp. | 5 | 1 | 1 | **5** | UT-ENCODING |
| F-15 | resolver | Chọn nhầm thực thể (nhiều nghĩa) | Tự động chọn kết quả đầu | Graph của khái niệm sai | 8 | 5 | 5 | **200** | Không đoán. Nhiều khớp chính xác thì mã 4 kèm danh sách; cần --id. | 8 | 1 | 2 | **16** | UT-RESOLVE-AMBIG |
| F-16 | resolver | Trang định hướng/thể loại thành ứng viên | Khớp tên theo nhãn | Graph rác | 6 | 6 | 4 | **144** | Lọc các lớp Q4167410, Q4167836, Q13406463, Q11266439. | 6 | 2 | 2 | **24** | UT-RESOLVE-FILTER |
| F-17 | resolver | Không khớp do hoa thường hoặc dấu tiếng Việt | Nhãn Wikidata phân biệt hoa thường; NFC/NFD | Báo không tìm thấy | 4 | 6 | 3 | **72** | Chuẩn hóa NFC; thử ba biến thể; gợi ý gần đúng. | 4 | 2 | 2 | **16** | UT-RESOLVE-CASE |
| F-18 | http | Bị chặn do thiếu User-Agent hoặc gọi quá nhanh | Chính sách Wikimedia | Lỗi 403/429 liên tục | 5 | 7 | 2 | **70** | User-Agent mô tả, giãn cách yêu cầu, tôn trọng Retry-After, thử lại có giới hạn. | 5 | 2 | 2 | **20** | UT-HTTP-RETRY |
| F-19 | http | Treo vô hạn khi mạng chậm | Không đặt thời gian chờ | Chương trình đứng | 5 | 4 | 2 | **40** | Thời gian chờ kết nối/đọc; giới hạn kích thước phản hồi. | 5 | 1 | 1 | **5** | UT-HTTP-LIMIT |
| F-20 | http / cache | Dùng dữ liệu cũ mà không biết | Mạng lỗi, rơi về cache | Quyết định dựa trên dữ liệu cũ | 5 | 5 | 6 | **150** | Cảnh báo, đánh dấu stale trong index và báo cáo. | 5 | 5 | 1 | **25** | UT-CACHE-STALE |
| F-21 | cache | Cache hỏng (ghi dở, JSON lỗi) | Mất điện, hai tiến trình cùng ghi | Lỗi phân tích hoặc dữ liệu sai | 6 | 3 | 5 | **90** | Ghi nguyên tử; đọc lỗi thì coi như không có và ghi đè. | 6 | 1 | 2 | **12** | UT-CACHE-CORRUPT |
| F-22 | cache | Hai lần chạy khác tham số dùng chung cache | Khóa cache thiếu nguồn/độ sâu | Kết quả sai | 7 | 4 | 6 | **168** | Khóa theo URL và tham số đã sắp xếp. | 7 | 1 | 2 | **14** | UT-CACHE-KEY |
| F-23 | fetcher (Wikidata) | Hiểu sai cấu trúc phản hồi hoặc mệnh đề deprecated | Mệnh đề bị loại, thực thể bị gộp/xóa | Quan hệ sai | 6 | 5 | 5 | **150** | Bỏ rank deprecated; theo chuyển hướng; xử lý thực thể 'missing'. | 6 | 2 | 3 | **36** | UT-WD-* |
| F-24 | fetcher (Wikidata) | Truy vấn SPARQL quá thời gian vì tập quá lớn | Quan hệ ngược của lớp rất tổng quát | Không có kết quả | 5 | 5 | 3 | **75** | LIMIT có ORDER BY, giới hạn theo --limit, xử lý lỗi từng truy vấn. | 5 | 3 | 2 | **30** | UT-WD-NARROWER |
| F-25 | fetcher (DBpedia) | broader rỗng vì bài viết không phải lớp | Đặc tả dùng rdfs:subClassOf | Graph thiếu cấu trúc | 5 | 8 | 3 | **120** | Dùng dct:subject cho bài viết, subClassOf cho lớp; ghi rõ trong báo cáo. | 5 | 3 | 2 | **30** | UT-DBP-* |
| F-26 | fetcher (local) | Nhãn tạm trùng cho nhiều khái niệm | Lấy tên file làm nhãn | Khái niệm không phân biệt được | 5 | 6 | 3 | **90** | Dùng phần cuối IRI làm nhãn tạm kèm cảnh báo. | 5 | 2 | 1 | **10** | UT-LOCAL-LABEL |
| F-27 | fetcher (local) | File .jsonld tự tải @context từ mạng khi đang --offline | rdflib theo @context URL | Vi phạm offline, rủi ro nội dung ngoài | 7 | 3 | 7 | **147** | Quét trước; từ chối @context là URL; giới hạn kích thước. | 7 | 1 | 1 | **7** | UT-LOCAL-CONTEXT |
| F-28 | graph_builder | Hợp nhất nhầm hai khái niệm khác nhau | Ghép theo nhãn | Graph sai | 8 | 4 | 6 | **192** | Chỉ ghép theo sameAs/exactMatch/liên kết Wikipedia; không ghép theo nhãn; cảnh báo K-03. | 8 | 1 | 2 | **16** | UT-MERGE-* |
| F-29 | graph_builder | Quan hệ không đối xứng hoặc đích ngoài tập giữ lại | Cắt theo --limit | JSON-LD tham chiếu nút không tồn tại | 6 | 6 | 4 | **144** | Tạo quan hệ ngược; xóa cạnh tới nút bị cắt và đếm. | 6 | 1 | 1 | **6** | UT-GRAPH-LIMIT |
| F-30 | graph_builder | related trùng quan hệ phân cấp (vi phạm SKOS S27) | Dữ liệu nguồn | Graph vi phạm chuẩn | 4 | 5 | 3 | **60** | Loại cạnh related trùng tổ tiên/hậu duệ, ghi vào danh sách đã loại. | 4 | 1 | 1 | **4** | UT-GRAPH-S27 |
| F-31 | graph_builder | Nút không có nhãn | Thực thể thiếu nhãn ngôn ngữ yêu cầu | Vi phạm yêu cầu prefLabel | 4 | 5 | 2 | **40** | Nhãn theo ngôn ngữ đã yêu cầu (lang, en, vi); không có thì dùng mã làm nhãn và cảnh báo. | 4 | 1 | 1 | **4** | UT-GRAPH-LABEL |
| F-32 | schema_mapper | Gắn kiểu schema.org không tồn tại | Gõ sai, tự bịa | Dữ liệu không hợp lệ | 5 | 3 | 3 | **45** | Mọi kiểu phải nằm trong danh sách cho phép; sai thì lỗi nội bộ, không xuất. | 5 | 1 | 1 | **5** | UT-SCHEMA-VOCAB |
| F-33 | schema_mapper | Phân loại trừu tượng sai | Hạt giống QID chưa kiểm chứng | Phân loại sai (chỉ mang tính gợi ý) | 3 | 5 | 6 | **90** | Ghi rõ là phân loại gợi ý, cho cấu hình lại; hạt giống ghi chú cần kiểm chứng. | 3 | 4 | 3 | **36** | UT-SCHEMA-ABSTRACT |
| F-34 | exporter | JSON-LD không nạp được hoặc IRI sai | Thiếu tiền tố trong context | Graph vô dụng | 8 | 6 | 3 | **144** | Context đầy đủ; test nạp bằng rdflib và so IRI mong đợi. | 8 | 1 | 1 | **8** | UT-EXPORT-RDFLIB |
| F-35 | exporter | Tên file trùng hoặc không hợp lệ trên Windows | Slug từ term | Ghi đè graph khác, lỗi hệ điều hành | 6 | 5 | 4 | **120** | slug__mã, thay đ, tránh tên dành riêng, độ dài tối đa, băm dự phòng. | 6 | 1 | 1 | **6** | UT-SLUG-* |
| F-36 | exporter | Kết quả không lặp lại được | Thứ tự tập hợp, thời gian chạy | Khó kiểm thử, diff nhiễu | 4 | 6 | 4 | **96** | Sắp xếp toàn bộ, retrievedAt lấy từ cache, thời gian cố định qua biến môi trường. | 4 | 1 | 1 | **4** | UT-DETERMINISM, IT-DETERMINISM |
| F-37 | exporter | index.json bị hỏng khi hai lần chạy song song | Ghi đồng thời | Mất lịch sử | 4 | 2 | 5 | **40** | Ghi nguyên tử; đọc lỗi thì sao lưu .bad rồi tạo mới. | 4 | 1 | 2 | **8** | UT-INDEX-* |
| F-38 | cli / config | Cờ CLI không ghi đè được cấu hình | Không phân biệt mặc định và giá trị gõ | Hành vi bất ngờ | 4 | 6 | 4 | **96** | Mặc định đặt None; hợp nhất CLI, config, mặc định. | 4 | 1 | 1 | **4** | UT-CONFIG-* |
| F-39 | cli / config | Ghi ra thư mục không mong muốn (../, thư mục hệ thống, .obsidian) | Đường dẫn tương đối độc hại hoặc nhầm | Ghi file ngoài phạm vi | 8 | 3 | 4 | **96** | Chuẩn hóa đường dẫn; từ chối ghi vào .obsidian/.git; kiểm tra danh sách cho phép. | 8 | 1 | 1 | **8** | UT-PATH-GUARD |
| F-40 | cli | Mã thoát lẫn lộn làm CI hiểu sai | argparse mã 2 trùng mã không tìm thấy | CI sai | 5 | 6 | 3 | **90** | Bảng mã thoát riêng; lỗi tham số mã 64. | 5 | 1 | 1 | **5** | UT-EXITCODE |
| F-41 | cli | Output nằm trong Git rồi bị commit nhầm | Quên .gitignore | Rác trong kho | 3 | 6 | 3 | **54** | --check-gitignore: cảnh báo khi đang theo dõi hoặc chưa bị bỏ qua. | 3 | 3 | 1 | **9** | UT-GITIGNORE |
| F-42 | vault_checker / report | Báo cáo tạo liên kết ngược giả trong Obsidian | Báo cáo dùng [[wikilink]] | V-14 sai ở lần sau | 3 | 6 | 5 | **90** | Bọc wikilink trong dấu nháy ngược (không chèn ký tự ẩn); loại thư mục đầu ra khỏi quét. | 3 | 1 | 1 | **3** | UT-REPORT-NOLINK |
| F-43 | http / cache (offline) | Offline mà vẫn gọi mạng | Quên kiểm tra ở một đường đi | Vi phạm cam kết | 6 | 3 | 3 | **54** | Lớp HTTP chặn tuyệt đối khi offline; test chặn socket. | 6 | 1 | 1 | **6** | IT-OFFLINE |

## Tổng hợp

- Số chế độ lỗi: **43**.
- Số dòng bắt buộc xử lý (RPN ≥ 100 hoặc S ≥ 9): **20**.
- RPN lớn nhất trước biện pháp: **294**. Sau: **45**.
- Tổng RPN trước: **4998**. Sau: **661**.
- Số dòng chưa đạt mục tiêu sau biện pháp: **0**.

## 10 rủi ro lớn nhất trước biện pháp

| Hạng | Mã | RPN | S | Mức xử lý |
|--:|---|--:|--:|---|
| 1 | F-06 | 294 | 7 | BẮT BUỘC |
| 2 | F-02 | 252 | 9 | BẮT BUỘC |
| 3 | F-01 | 240 | 10 | BẮT BUỘC |
| 4 | F-15 | 200 | 8 | BẮT BUỘC |
| 5 | F-28 | 192 | 8 | BẮT BUỘC |
| 6 | F-05 | 180 | 6 | BẮT BUỘC |
| 7 | F-08 | 175 | 7 | BẮT BUỘC |
| 8 | F-22 | 168 | 7 | BẮT BUỘC |
| 9 | F-07 | 160 | 5 | BẮT BUỘC |
| 10 | F-09 | 150 | 6 | BẮT BUỘC |

## Rủi ro còn lại (chấp nhận có điều kiện)

- **F-20** (dữ liệu cũ): vẫn có thể xảy ra khi mạng lỗi. Chương trình báo rõ, người dùng quyết định.
- **F-33** (phân loại trừu tượng): hạt giống QID chưa kiểm chứng với Wikidata thật. Chỉ ảnh hưởng nhãn phân loại.
- **F-24, F-25**: phụ thuộc hành vi của dịch vụ ngoài. Chưa kiểm thử được với dịch vụ thật trong phiên này.
- Dữ liệu Wikidata và DBpedia có thể sai. Chương trình không xác minh được đúng/sai về mặt khái niệm.

## Cách dùng bảng này

- Mỗi mã `UT-*`, `IT-*`, `PT-*` trong cột cuối là tên nhóm test. Bước kiểm thử phải có test cho từng mã.
- Bảng chỉ tin được khi test chạy qua. Kết quả ở `docs/04_bao_cao_kiem_thu.md`.
