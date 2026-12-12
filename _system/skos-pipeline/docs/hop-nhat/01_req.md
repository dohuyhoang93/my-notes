# Bước 1 — Yêu cầu (REQ) cho kiến trúc hợp nhất Vault ↔ Pipeline

**Trạng thái:** đề xuất, chờ duyệt
**Phạm vi:** hợp nhất cách tiếp cận của vault (`@type`/`skos:*`, quản trị tri thức) với pipeline (`adapter`, `exporter`, `validator`, `patcher`).
**Nguồn tham chiếu:** `AGENTS.md` (quy chuẩn vault), `_system/skos-pipeline/docs/03_dac_ta_v2.md` (đặc tả pipeline), `_system/skos-pipeline/docs/02_sfmeca.md` (SFMECA gốc).

---

## 1. Bối cảnh và mục tiêu

Vault hiện có 79 note `.md` ở gốc (104 file `.md` toàn vault, tính cả `_source/`, `Clippings/`, `_support/`, `_system/templates/`). Đo thực tế ngày 2026-12-13:

| Chỉ số | Giá trị |
|---|---:|
| Note ở gốc được quy tắc SPEC §8 phân loại `concept` | **53** |
| Note được phân loại `collection` (4 MOC) | 4 |
| Note được phân loại `document` | 20 |
| Note bị bỏ qua (`00 - Knowledge Dashboard`, `AGENTS.md`) | 2 |
| File có khai báo `skos:broader`/`skos:inScheme` | 55 (53 note L1 + 2 template) |
| Note L1 có `skos:definition` không rỗng | 54 |
| File có `exactMatch`/`closeMatch`/`notation` | 0 |
| Nhãn `skos:inScheme` khác nhau đang dùng | 10 / 18 thể loại |
| Note được pipeline cũ nhận là khái niệm | **0/104** |
| Bản vá sai do nhận diện theo `related` legacy | **6** (gồm 6 tài liệu L2) |

Hai sai lệch giữa tài liệu và dữ liệu đo được: `AGENTS.md` ghi 18 tài liệu Lớp 2 nhưng đo được **20** (`Cách ghi chú bằng Obsidian`, `spec_skos_schema_pipeline` không có trong bảng §3.2); `AGENTS.md` ghi "17 lĩnh vực" nhưng liệt kê 18. Cả hai thuộc nợ tài liệu, xử lý ở OPS-05.

Mục tiêu của hợp nhất:

1. Giữ vault là **nguồn sự thật** và giữ nguyên trải nghiệm viết trong Obsidian.
2. Làm cho tri thức của vault **kiểm chứng được** bằng bộ quy tắc, và **xuất được** thành SKOS/JSON-LD hợp lệ.
3. Bổ sung **đối chiếu nguồn ngoài** (Wikidata/DBpedia/local) mà không ghi đè phân cấp nội bộ.
4. Không phá vỡ các bất biến hiện có: không sửa vùng chỉ đọc, không đổi tên file, không vá hàng loạt khi chưa duyệt.

**Ngoài phạm vi:** thay thế Obsidian; tự động áp dụng bản vá; đánh giá đúng/sai về mặt khái niệm; đồng bộ đám mây; plugin Obsidian.

---

## 2. Quy ước

- **Ưu tiên:** Must (bắt buộc cho bản hợp nhất đầu tiên), Should (nên có), Could (có thì tốt).
- **Tiêu chí nghiệm thu** phải kiểm được tự động hoặc bằng thao tác thủ công ghi rõ.
- Mã `M-xx` trỏ tới `02_sfmeca.md`; mã `V-xx` trỏ tới bảng quy tắc trong `03_spec.md`.
- Định danh IRI dùng tiền tố `urn:hoangvault:` (xem SPEC mục 4).

---

## 3. Yêu cầu dữ liệu (DR)

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu | Liên quan |
|---|---|---|---|---|
| DR-01 | Note được nhận là khái niệm khi `@type` chứa `skos:Concept`, hoặc chứa `schema:DefinedTerm` **và** có `skos:prefLabel`. `related` legacy một mình **không** đủ điều kiện. | Must | Vault hiện tại cho đúng 53 khái niệm; 6 tài liệu L2 không bị nhận nhầm | M-01, M-20 |
| DR-02 | Đọc được cả schema native (`@type`, `skos:*`) và legacy (`type: concept`, `prefLabel`, `broader`) trong giai đoạn chuyển đổi; native thắng legacy khi xung đột. | Must | Bộ test đọc hai mẫu note cho cùng một kết quả chuẩn hoá | M-01 |
| DR-03 | Mỗi khái niệm có IRI ổn định dạng `urn:hoangvault:concept:<identifier>`. Không dùng tên file, tiêu đề hay slug làm IRI. | Must | Đổi tên file không đổi IRI; test rename | M-04, M-26 |
| DR-04 | `identifier` là duy nhất toàn vault. Thiếu hoặc trùng là lỗi chặn export. | Must | Export abort và báo cặp file khi trùng; V-22/V-29 | M-03, M-27 |
| DR-05 | `skos:prefLabel` xuất thành literal có `@language` lấy từ `inLanguage` (mặc định `vi`). `skos:altLabel[]` xuất thành literal; nếu thiếu tag thì suy đoán theo bộ ký tự và ghi Info. | Must | JSON-LD có `prefLabel: {"vi": ...}`; test nhãn thuần ASCII → `en` | M-29 |
| DR-06 | `skos:definition` bắt buộc với note `growing`/`evergreen`; note `seed` được phép rỗng nhưng sinh Info. | Should | 0 Warning V-24 trên note growing/evergreen hiện có | M-30 |
| DR-07 | `skos:broader`/`narrower`/`related` là wikilink; phải phân giải được qua tên file, đường dẫn hoặc alias. Không phân giải được → V-05 Error và **không xuất cạnh**. | Must | 0 cạnh trỏ hư trong export; test alias và path | M-05, M-06 |
| DR-08 | `skos:inScheme` phải ánh xạ tới `skos:ConceptScheme` đã đăng ký trong registry. Nhãn lạ → gán scheme `inbox` + Warning, không chặn note. | Must | 18 thể loại + `Inbox` đều có IRI scheme; test nhãn lạ | M-07, M-08 |
| DR-09 | `hasTopConcept` suy ra từ note không có `broader` và không bị archived; cho phép ghi đè bằng `top_concept: true`. | Should | Graph có ≥1 top concept; cảnh báo khi 0 hoặc >20 | M-09 |
| DR-10 | MOC xuất thành `skos:OrderedCollection`: thứ tự mục "Đường đọc gợi ý" → `memberList`; nếu không có thì `skos:member` + Info. | Could | `memberList` khớp thứ tự đọc trong MOC mẫu | M-10, M-11 |
| DR-11 | `creativeWorkStatus` xuất thành `schema:creativeWorkStatus` (literal); note `archived` thêm `prov:invalidatedAtTime` lấy từ `dateModified`, vào graph lưu trữ, không vào graph chính. Archived thiếu bản thay thế → V-25 Warning. | Should | Archived không xuất hiện trong graph chính; test supersedes | M-12, M-13 |
| DR-12 | Tài liệu Lớp 2 xuất thành `schema:Article` với `schema:about`/`schema:mentions` trỏ tới IRI khái niệm, nằm trong named graph riêng; chỉ bật bằng cờ. | Could | Graph tài liệu tách biệt; không lẫn vào graph khái niệm | M-14 |
| DR-13 | Mọi trường frontmatter không có ánh xạ phải được liệt kê trong báo cáo "unmapped fields"; không bỏ im lặng. | Should | Thêm trường lạ vào note mẫu → xuất hiện trong báo cáo | M-31 |
| DR-14 | Export mặc định chỉ gồm note ở gốc vault và MOC. `_source/`, `Clippings/`, `_support/` bị loại; `_support/` **luôn** bị cấm kể cả khi bật cờ. | Must | Test export không chứa nội dung `_support`; cờ `--include-sources` chỉ mở `_source`/`Clippings` | M-14 |

---

## 4. Yêu cầu chức năng (FR)

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu | Liên quan |
|---|---|---|---|---|
| FR-01 | Lệnh `--export-vault` sinh JSON-LD (và Turtle khi `--turtle`) từ vault, ghi nguyên tử, không sửa note. | Must | File JSON-LD nạp được bằng rdflib; số concept = 53 | M-02 |
| FR-02 | Bộ kiểm tra chạy được V-01…V-16 (điều chỉnh) và V-20…V-30 (mới), có mức Error/Warning/Info. | Must | Báo cáo có bảng phát hiện; mã thoát theo `--fail-on` | M-02, M-07 |
| FR-03 | Bản vá theo dòng frontmatter, có mã `P-xxxxxxxx`, chỉ áp dụng khi `--apply` + `--approve`, kiểm sha256 và không đổi trường ngoài phạm vi. | Must | Test: sửa note giữa chừng → bản vá bị bỏ qua; diff chỉ chạm trường đích | M-21, M-22, M-23 |
| FR-04 | Lệnh `--migrate-context` sinh bản vá sửa `@context` cho từng note (không tự áp dụng), kèm diff. | Should | 0 note còn `skos: http://w3.org`; mọi prefix kết thúc bằng `/` hoặc `#` | M-02, M-38 |
| FR-05 | Chế độ `--align` nhập graph ngoài và **đề xuất** `exactMatch`, `altLabel`, `broader` ở mức Info; không tự xoá, không tự áp dụng; hiển thị bằng chứng khớp. | Should | Bản vá align luôn có `evidence`; test không có patch xoá | M-16, M-17, M-18 |
| FR-06 | `--check-export` so hash của export đã commit với export tái sinh; lệch → mã thoát khác 0. | Could | Sửa một note → CI fail cho tới khi export lại | M-24 |
| FR-07 | Báo cáo có số liệu phủ: số khái niệm, % có definition, số mồ côi, số scheme, số IRI trùng, số trường chưa map. | Should | `validation.json` có khối `coverage` | M-31 |
| FR-08 | Luôn có chế độ xem trước: không `--apply` thì chỉ ghi báo cáo/diff. `--dry-run` không còn là cờ rỗng. | Must | Chạy không `--apply` → 0 note bị sửa (kiểm hash toàn vault) | M-21 |
| FR-09 | Cấu hình qua file YAML: `iri_base`, `scheme_registry`, `export.roots`, `exclude`, `include_sources`, `documents`. | Should | Cờ CLI thắng file cấu hình; test precedence | M-07 |
| FR-10 | `--fail-on` nhận `error`, `warning` hoặc `never`, dùng được trong CI; mã thoát tách biệt với lỗi tham số. | Must | Bảng mã thoát khớp SPEC mục 15 | M-24 |

---

## 5. Yêu cầu phi chức năng (NFR)

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu | Liên quan |
|---|---|---|---|---|
| NFR-01 | Lặp lại được: cùng vault + cùng cấu hình → export giống từng byte; mọi danh sách được sắp xếp; thời gian lấy từ `SKOSPIPE_FIXED_TIME` khi đặt. | Must | Hai lần chạy cho hash giống nhau | M-25 |
| NFR-02 | Hiệu năng: quét + kiểm 1.000 note < 10 giây; export 5.000 note < 60 giây trên máy tham chiếu. | Should | Test PT-1000, PT-5000 | M-32 |
| NFR-03 | Ghi nguyên tử; giữ nguyên BOM, CRLF/LF, chú thích và thứ tự khoá frontmatter. | Must | Test CRLF/BOM/comment | M-22 |
| NFR-04 | `--offline` không mở kết nối mạng nào, kể cả khi file JSON-LD có `@context` từ xa. | Must | Test chặn socket | M-02 |
| NFR-05 | Không theo symlink; mọi đường dẫn ghi phải nằm trong vault; cấm `.obsidian/`, `.git/`, `.trash/`. | Must | Test symlink và path guard | M-33 |
| NFR-06 | Tương thích Python 3.11+; `pyyaml` bắt buộc, `rdflib` tùy chọn (chỉ cần khi export/kiểm JSON-LD). | Must | Chạy test với và không có rdflib | M-34 |
| NFR-07 | Idempotent: áp dụng cùng bản vá hai lần không đổi kết quả; chạy lại export không sinh khác biệt. | Must | Test apply-twice | M-21 |
| NFR-08 | Quan sát được: `validation.json` có schema_version, coverage, findings, patches, unmapped; `validation.md` đọc được cho người. | Should | Kiểm JSON schema bằng test | M-31 |

---

## 6. Ràng buộc (CON)

| Mã | Ràng buộc | Liên quan |
|---|---|---|
| CON-01 | Không sửa `_source/`, `Clippings/`, `_support/`, `.obsidian/`, `.git/`, `.trash/`. Deny list cứng, không phụ thuộc cấu hình. | M-19, M-14 |
| CON-02 | Không tự đổi tên file. Mọi đề xuất đổi tên chỉ là gợi ý trong báo cáo. | M-26 |
| CON-03 | Không vá hàng loạt: bỏ `--approve all`; muốn áp dụng toàn bộ phải dùng `--approve-all --yes` và in tổng kết trước khi ghi. | M-36 |
| CON-04 | Không tự commit/push git. | M-37 |
| CON-05 | Output mặc định ngoài vault hoặc nằm trong thư mục đã `gitignore`; `--check-gitignore` cảnh báo. | M-37 |
| CON-06 | Chuyển đổi tăng dần: dual-read trong suốt giai đoạn chuyển; không big-bang. | M-01 |
| CON-07 | Vault là nguồn sự thật; export chỉ là dẫn xuất, không bao giờ ghi ngược vào note. | M-31 |

---

## 7. Vận hành (OPS)

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu |
|---|---|---|---|
| OPS-01 | CI chạy `--vault --fail-on error` trên mọi thay đổi vault. | Must | Pipeline CI xanh trên vault hiện tại sau migration |
| OPS-02 | Job phát hành chạy `--export-vault --turtle` và `--check-export`. | Should | Artifact export ghim theo commit |
| OPS-03 | Bảng theo dõi migration: số note theo từng mã V-, tiến độ 0 → 53 khái niệm. | Should | Báo cáo sinh từ `validation.json` |
| OPS-04 | Rollback bằng git: mọi thay đổi note đều qua commit; export tái sinh được. | Must | Thử revert một bản vá → vault về trạng thái trước |
| OPS-05 | Cập nhật `AGENTS.md` và template khi hành vi mới được chấp nhận (tags, `@context`, scheme registry). | Must | AGENTS.md có mục tương ứng; test tài liệu |

---

## 8. Truy vết yêu cầu → SFMECA

| Nhóm yêu cầu | Chế độ lỗi chính |
|---|---|
| DR-01, DR-02 | M-01, M-20 |
| DR-03, DR-04 | M-03, M-04, M-26, M-27 |
| DR-05, DR-06 | M-29, M-30 |
| DR-07 | M-05, M-06 |
| DR-08, DR-09 | M-07, M-08, M-09 |
| DR-10, DR-11, DR-12 | M-10, M-11, M-12, M-13, M-14 |
| DR-13, DR-14 | M-31, M-14 |
| FR-03, FR-08 | M-19, M-20, M-21, M-22, M-23, M-36 |
| FR-05 | M-16, M-17, M-18, M-39 |
| FR-06 | M-24, M-25 |
| NFR-01…NFR-08 | M-25, M-32, M-33, M-34 |
| OPS-05 | M-40 |

---

## 9. Câu hỏi mở cần chốt trước khi triển khai

1. Có chấp nhận IRI dạng `urn:hoangvault:` (không phải HTTP) hay muốn một tên miền thật?
2. Có xuất tài liệu Lớp 2 (graph `documents`) ngay trong bản đầu, hay để giai đoạn sau?
3. `skos:notation` lấy từ `identifier` hay từ một mã ngắn do người dùng đặt?
4. Có cần `skos:hiddenLabel` cho biến thể tiếng Anh/viết tắt không?
5. Ai duyệt bản vá align: người dùng từng lần, hay chấp nhận ngưỡng tin cậy tự động ở mức Info?
