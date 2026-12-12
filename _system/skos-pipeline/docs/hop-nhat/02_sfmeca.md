# Bước 2 — Phân tích SFMECA cho kiến trúc hợp nhất

SFMECA là phân tích chế độ lỗi, ảnh hưởng và mức nguy hại của phần mềm.
Mỗi dòng: một cách hệ thống hợp nhất có thể sai, nguyên nhân, hậu quả, biện pháp, và nhóm test chứng minh biện pháp có tác dụng.

Tài liệu này **bổ sung** `../02_sfmeca.md` (43 chế độ lỗi của pipeline gốc). Các mã `M-xx` ở đây tập trung vào phần mới: adapter đọc vault, mint IRI, scheme registry, collection, lifecycle, exporter từ vault, và các rủi ro do ghép hai hệ thống.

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
| M-01 | adapter | Không nhận diện note khái niệm (đọc `type`, bỏ qua `@type`) | Schema vault dùng `@type`/`skos:*`; checker cũ đọc `type`/`prefLabel` | 0 khái niệm; toàn bộ kiểm tra ngữ nghĩa im lặng | 9 | 10 | 8 | **720** | Đọc song song native + legacy; nhận diện theo `@type` chứa `skos:Concept` hoặc `schema:DefinedTerm`; cảnh báo nếu vault có note `skos:Concept` mà kết quả bằng 0 | 9 | 1 | 2 | **18** | UT-ADAPTER-DETECT, IT-VAULT-NATIVE |
| M-02 | context | IRI sai do `@context` khai báo `skos: http://w3.org` và `schema: https://schema.org` thiếu `/` | Lỗi có sẵn trong template toàn vault | Export ra IRI không tồn tại; JSON-LD vô nghĩa | 9 | 9 | 8 | **648** | Kiểm context trước export; prefix không kết thúc bằng `#` hoặc `/` thì abort; roundtrip rdflib so IRI | 9 | 1 | 1 | **9** | UT-CONTEXT-VALID, IT-EXPORT-IRI |
| M-03 | iri | Trùng IRI do copy note giữ nguyên `identifier` | Sao chép file, nhân bản note | Hai khái niệm ghi đè nhau trong graph | 10 | 3 | 6 | **180** | Kiểm duy nhất toàn vault; trùng thì abort export và báo cặp file | 10 | 1 | 1 | **10** | UT-IRI-UNIQUE |
| M-04 | iri | Thiếu `identifier`, exporter fallback tên file | Note tạo tay không qua template | IRI đổi khi đổi tên; liên kết ngoài gãy | 8 | 5 | 5 | **200** | Bắt buộc `identifier`; không fallback; V-22 Error | 8 | 1 | 1 | **8** | UT-IRI-MISSING |
| M-05 | link | Wikilink không phân giải được | Note đích chưa tạo, sai tên, sai hoa thường | Cạnh SKOS trỏ hư; export sai | 7 | 6 | 4 | **168** | Một bộ phân giải dùng chung (tên/đường dẫn/alias); không phân giải thì V-05 Error và bỏ cạnh | 7 | 2 | 1 | **14** | UT-LINK-* |
| M-06 | link | Exporter phân giải khác Obsidian (alias, path rút gọn) | Hai bộ phân giải khác nhau | Báo thiếu giả, bỏ sót cạnh | 6 | 5 | 5 | **150** | Một module phân giải duy nhất cho validator và exporter; test parity | 6 | 2 | 2 | **24** | UT-LINK-PARITY |
| M-07 | scheme | `skos:inScheme` là nhãn thể loại, không phải resource | Thiết kế cũ dùng genre string | SKOS sai range; không truy vấn theo scheme được | 6 | 10 | 6 | **360** | Registry scheme (nhãn → IRI cố định); validator V-23; export map nhãn đã đăng ký | 6 | 2 | 2 | **24** | UT-SCHEME-MAP |
| M-08 | scheme | Scheme IRI đổi khi sửa nhãn thể loại | IRI sinh từ slug nhãn | Mất ổn định liên kết | 6 | 5 | 5 | **150** | Registry lưu identifier riêng; nhãn chỉ là prefLabel | 6 | 1 | 1 | **6** | UT-SCHEME-STABLE |
| M-09 | scheme | Không xác định được top concept | Mọi khái niệm đều có broader trỏ ngoài vault | `hasTopConcept` rỗng, graph không có gốc | 4 | 6 | 5 | **120** | Tính gốc theo broader rỗng + in-degree; cho phép `top_concept: true`; cảnh báo nếu 0 hoặc >20 | 4 | 2 | 2 | **16** | UT-TOP-CONCEPT |
| M-10 | collection | Mất thứ tự đọc của MOC | `hasPart` là tập hợp, không có thứ tự | `memberList` sai | 4 | 8 | 4 | **128** | Đọc mục "Đường đọc gợi ý" theo thứ tự; không có thì `member` + Info | 4 | 2 | 2 | **16** | UT-COLLECTION-ORDER |
| M-11 | collection | MOC trộn khái niệm và tài liệu | `hasPart` chứa cả L1 và L2 | Collection lẫn loại | 4 | 6 | 3 | **72** | Cho phép `skos:member` hỗn hợp (hợp lệ), báo Info; `memberList` chỉ khái niệm | 4 | 3 | 2 | **24** | UT-COLLECTION-MIX |
| M-12 | lifecycle | Note archived bị export như đang hoạt động | Không map `creativeWorkStatus` | Người đọc dùng tri thức cũ | 7 | 5 | 5 | **175** | Map `schema:creativeWorkStatus` + `prov:invalidatedAtTime`; mặc định loại archived khỏi graph chính, đưa vào graph lưu trữ | 7 | 1 | 2 | **14** | UT-STATUS-MAP |
| M-13 | lifecycle | Archived không có bản thay thế | Thiếu `related`/`dct:isReplacedBy` | Chuỗi supersedes đứt | 5 | 6 | 5 | **150** | V-25 Warning; không tự sửa | 5 | 2 | 2 | **20** | UT-SUPERSEDE |
| M-14 | scope | Export lẫn nội dung `_source/`, `Clippings/`, `_support/` | Quét toàn vault | Rò rỉ tài liệu riêng tư khi publish | 9 | 4 | 7 | **252** | Allowlist thư mục export (root + MOC); `--include-sources` phải bật rõ; `_support` luôn cấm | 9 | 1 | 2 | **18** | UT-EXPORT-SCOPE |
| M-15 | report | Báo cáo tạo wikilink ngược giả | In `[[Note]]` trong báo cáo | Làm bẩn đồ thị vault | 3 | 6 | 5 | **90** | Escape wikilink trong báo cáo (C-41) | 3 | 1 | 2 | **6** | UT-REPORT-NOLINK |
| M-16 | align | `exactMatch` sai do trùng tên khác nghĩa | Khớp nhãn với Wikidata | Liên kết sang thực thể sai | 8 | 6 | 6 | **288** | Chỉ đề xuất khi nhãn duy nhất + kiểu tương thích; hiển thị bằng chứng; không tự áp dụng | 8 | 2 | 2 | **32** | UT-ALIGN-CONFIDENCE |
| M-17 | align | `altLabel` bị lấp đầy synonym ngoài | Đề xuất hàng loạt | Nhãn rối, mất giọng người viết | 3 | 7 | 4 | **84** | Chỉ Info; giới hạn 5/khái niệm; khử trùng casefold; duyệt từng cái | 3 | 3 | 2 | **18** | UT-ALIGN-ALT |
| M-18 | align | `broader` ngoài ghi đè phân cấp nội bộ | Áp dụng strict alignment | Mất quan điểm phân loại của vault | 8 | 4 | 4 | **128** | Không bao giờ tự xoá; chỉ Info; `--align-strict` opt-in | 8 | 1 | 1 | **8** | UT-ALIGN-NOOVERRIDE |
| M-19 | patch | Ghi vào vùng chỉ đọc | Quét toàn vault, thiếu deny list | Sửa `_source/`, `_support/` trái quy định | 9 | 6 | 5 | **270** | Deny list cứng + test; mặc định exclude | 9 | 1 | 1 | **9** | UT-PATCH-DENY |
| M-20 | patch | Gắn `type: concept` vào tài liệu L2 | Nhận diện chỉ dựa trên `related` legacy | Sai ngữ nghĩa 6 note (đã tái hiện) | 7 | 8 | 6 | **336** | Yêu cầu `@type`/`skos:prefLabel`; `related` đơn lẻ không đủ; test hồi quy với vault thật | 7 | 2 | 2 | **28** | UT-CONCEPT-DETECT |
| M-21 | patch | Bản vá đổi trường không liên quan | Parse/ghi lại YAML | Mất dữ liệu ngầm | 9 | 3 | 4 | **108** | Giữ kiểm tra touched-field; test với frontmatter phức tạp | 9 | 1 | 1 | **9** | UT-PATCH-TOUCHED |
| M-22 | patch | Mất CRLF/BOM/chú thích | Ghi văn bản chuẩn hoá | Diff nhiễu, hỏng định dạng | 5 | 5 | 4 | **100** | Ghi nhị phân, vá theo dòng, giữ BOM/EOL | 5 | 2 | 2 | **20** | UT-PATCH-CRLF |
| M-23 | patch | Ghi đè sửa đổi đồng thời | Note đổi giữa quét và ghi | Mất thay đổi người dùng | 9 | 4 | 6 | **216** | So sha256 trước khi ghi; lệch thì bỏ qua | 9 | 1 | 2 | **18** | UT-PATCH-HASH |
| M-24 | export | Export cũ bị commit | Quên chạy lại sau khi sửa vault | Tài liệu công bố lệch nguồn | 5 | 6 | 4 | **120** | `--check-export` so hash; CI chặn | 5 | 2 | 1 | **10** | IT-EXPORT-DRIFT |
| M-25 | export | Kết quả không lặp lại | Thứ tự set, thời gian chạy | Diff nhiễu, khó kiểm | 4 | 6 | 4 | **96** | Sắp xếp mọi danh sách; thời gian cố định qua env | 4 | 1 | 1 | **4** | UT-DETERMINISM |
| M-26 | iri | IRI sinh từ tên file | Thiếu identifier, dùng slug | Đổi tên là gãy liên kết ngoài | 7 | 5 | 5 | **175** | Chỉ dùng `identifier`; test rename | 7 | 1 | 1 | **7** | UT-IRI-RENAME |
| M-27 | iri | `identifier` trùng sau copy/paste | Người dùng nhân bản note | Ghi đè concept | 8 | 4 | 6 | **192** | Phát hiện trùng, abort; đề xuất id mới | 8 | 1 | 1 | **8** | UT-IRI-DUP |
| M-28 | label | Trùng `prefLabel` giữa hai note | Đặt tên gần nhau | Nhập nhằng khi truy vấn | 4 | 7 | 3 | **84** | V-03 Warning | 4 | 2 | 1 | **8** | UT-LABEL-DUP |
| M-29 | label | Gắn sai ngôn ngữ cho altLabel | Trộn Việt–Anh, không tag | Tìm kiếm/lọc sai | 4 | 6 | 6 | **144** | Suy đoán theo script + báo Info; mặc định `inLanguage` | 4 | 2 | 2 | **16** | UT-LABEL-LANG |
| M-30 | data | Thiếu definition ở note evergreen | Không kiểm | Chất lượng ngữ nghĩa giảm | 5 | 5 | 3 | **75** | V-24 Warning theo status | 5 | 1 | 1 | **5** | UT-DEFINITION |
| M-31 | data | Trường frontmatter không được map bị bỏ im lặng | Exporter chỉ đọc trường biết | Mất thông tin khi export | 5 | 6 | 7 | **210** | Báo "unmapped fields"; test với frontmatter mới | 5 | 2 | 2 | **20** | UT-UNMAPPED |
| M-32 | perf | Export quá chậm với 5.000 note | Đọc/parse lặp | CI timeout | 3 | 4 | 3 | **36** | Một lượt đọc, cache parse trong RAM | 3 | 2 | 1 | **6** | PT-5000 |
| M-33 | security | Symlink ra ngoài vault | Link độc hại/vô tình | Đọc/ghi ngoài phạm vi | 8 | 2 | 5 | **80** | realpath check, không theo symlink | 8 | 1 | 1 | **8** | UT-SYMLINK |
| M-34 | security | YAML bomb/frontmatter khổng lồ | File hỏng/độc hại | Treo, hết RAM | 6 | 2 | 4 | **48** | 64 KiB + safe_load | 6 | 1 | 1 | **6** | UT-FM-LIMIT |
| M-35 | windows | Tên file export không hợp lệ | Slug/ký tự cấm | Lỗi ghi trên Windows | 4 | 3 | 3 | **36** | Slug an toàn, tránh tên dành riêng | 4 | 1 | 1 | **4** | UT-SLUG |
| M-36 | cli | Dùng `--approve all` phá vault | Thói quen/tiện tay | Sửa hàng loạt sai | 9 | 6 | 4 | **216** | Bỏ `all`; thay bằng `--approve-all --yes` + in tổng kết | 9 | 1 | 1 | **9** | UT-APPROVE-ALL |
| M-37 | cli | Output nằm trong Git bị commit | Quên gitignore | Rác kho | 3 | 6 | 3 | **54** | `--check-gitignore` | 3 | 2 | 1 | **6** | UT-GITIGNORE |
| M-38 | context | Migration `@context` làm hỏng note | Vá hàng loạt không duyệt | Mất note | 9 | 3 | 4 | **108** | Từng note, diff, approve; backup qua git | 9 | 1 | 1 | **9** | UT-CONTEXT-MIGRATE |
| M-39 | align | Hai nguồn cùng khái niệm tạo hai concept | Không dedupe exactMatch | Trùng lặp graph | 6 | 4 | 5 | **120** | Dedupe bằng exactMatch/sameAs; báo K-03 | 6 | 1 | 2 | **12** | UT-ALIGN-DEDUPE |
| M-40 | doc | Tài liệu/AGENTS không cập nhật theo hành vi mới | Quên sửa quy chuẩn | Người dùng làm sai quy trình | 4 | 5 | 4 | **80** | Checklist phát hành; test tài liệu (link, ví dụ chạy được) | 4 | 2 | 2 | **16** | PT-DOCS |

## Tổng hợp

- Số chế độ lỗi: **40**.
- Số dòng bắt buộc xử lý (RPN ≥ 100 hoặc S ≥ 9): **28**.
- RPN lớn nhất trước biện pháp: **720**. Sau: **32**.
- Tổng RPN trước: **6967**. Sau: **523**.
- Số dòng chưa đạt mục tiêu sau biện pháp: **0**.

## 10 rủi ro lớn nhất trước biện pháp

| Hạng | Mã | RPN | S | Mức xử lý |
|--:|---|--:|--:|---|
| 1 | M-01 | 720 | 9 | BẮT BUỘC |
| 2 | M-02 | 648 | 9 | BẮT BUỘC |
| 3 | M-07 | 360 | 6 | BẮT BUỘC |
| 4 | M-20 | 336 | 7 | BẮT BUỘC |
| 5 | M-16 | 288 | 8 | BẮT BUỘC |
| 6 | M-19 | 270 | 9 | BẮT BUỘC |
| 7 | M-14 | 252 | 9 | BẮT BUỘC |
| 8 | M-23 | 216 | 9 | BẮT BUỘC |
| 9 | M-36 | 216 | 9 | BẮT BUỘC |
| 10 | M-31 | 210 | 5 | BẮT BUỘC |

## Rủi ro đặc thù của việc hợp nhất

Bảy chế độ lỗi dưới đây **không tồn tại** khi chạy riêng từng hệ thống; chúng chỉ xuất hiện khi ghép vault với pipeline:

| Mã | Vì sao chỉ có khi hợp nhất |
|---|---|
| M-01 | Pipeline cũ "mù" với schema vault; hợp nhất đòi hỏi adapter đọc đúng `@type` |
| M-02 | Vault đã có `@context` sai từ trước; chỉ khi export mới thành lỗi chặn |
| M-07 | `inScheme` từng chỉ để đọc; khi xuất RDF mới vi phạm range của SKOS |
| M-14 | Pipeline quét toàn vault; export mới là lúc nội dung riêng tư rời khỏi máy |
| M-20 | Chỉ khi vá note mới có nguy cơ gắn sai `type: concept` vào tài liệu L2 |
| M-31 | Exporter chỉ đọc trường nó biết; phần còn lại có thể mất im lặng |
| M-38 | Migration `@context` là thao tác mới, chạm toàn bộ note |

## Rủi ro còn lại (chấp nhận có điều kiện)

- **M-16** (`exactMatch` sai): vẫn có thể xảy ra với khái niệm trùng tên khác ngành. Chỉ đề xuất, người duyệt.
- **M-17** (`altLabel` ngoài): chất lượng nhãn phụ thuộc người duyệt; chấp nhận Info.
- **M-18** (`broader` ngoài): không bao giờ tự sửa; nếu người dùng bật `--align-strict` thì tự chịu trách nhiệm.
- **M-24** (export cũ): chỉ chặn được nếu CI chạy `--check-export`.
- **M-32** (hiệu năng 5.000 note): chưa có vault ở quy mô đó để đo thật.
- **M-40** (tài liệu lệch): phụ thuộc kỷ luật phát hành.

## Cách dùng bảng này

- Mỗi mã `UT-*`, `IT-*`, `PT-*` ở cột cuối là một nhóm test; bước kiểm thử phải có test tương ứng.
- Bảng chỉ tin được khi test chạy qua; kết quả ghi ở `../04_bao_cao_kiem_thu.md` (cập nhật sau khi triển khai).
- Khi thêm chế độ lỗi mới, phải tính lại tổng RPN và cập nhật mục "Tổng hợp".
