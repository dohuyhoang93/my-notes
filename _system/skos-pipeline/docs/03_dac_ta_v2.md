# Đặc tả kỹ thuật v2.0 — SKOS–Schema.org Concept Pipeline cho Obsidian

Thay thế hoàn toàn `spec_skos_schema_pipeline.md` v1.1 (kể cả Phụ lục A).
Mã `C-xx` trỏ tới phát hiện trong `01_danh_gia_thach_thuc.md`. Mã `F-xx` trỏ tới `02_sfmeca.md`.

## 1. Mục tiêu và phạm vi

### 1.1 Mục tiêu

- Nhận một cụm từ (Anh hoặc Việt) hoặc một mã khái niệm.
- Truy xuất khái niệm từ một hoặc nhiều nguồn: Wikidata, DBpedia, file SKOS local.
- Dựng đồ thị theo SKOS (chuẩn mô tả quan hệ khái niệm của W3C).
- Gắn kiểu schema.org để phân loại.
- Xuất JSON-LD (định dạng dữ liệu liên kết dựa trên JSON).
- Kiểm tra frontmatter và wikilink của vault Obsidian, rồi đề xuất bản vá.

### 1.2 Nguyên tắc bất biến

- **Vault chỉ đọc theo mặc định.** Chỉ `--apply` kèm `--approve` mới sửa note. (C-01, C-02, F-01)
- **Không đoán.** Mơ hồ thì dừng và hỏi, không tự chọn. (F-15, F-28)
- **Lặp lại được.** Cùng dữ liệu vào và cùng cache thì cùng kết quả ra. (C-10, F-36)
- **Offline thật sự.** `--offline` không mở kết nối mạng nào. (F-43)

### 1.3 Ngoài phạm vi

- Không đánh giá đúng/sai về mặt khái niệm. Con người quyết định.
- Không có giao diện đồ họa, không đồng bộ đám mây, không plugin Obsidian.
- Không đảm bảo dữ liệu nguồn đúng hay ổn định.
- Ánh xạ schema.org chỉ mang tính phân loại. Schema.org không có quan hệ khái niệm.

## 2. Quy ước chung

### 2.1 Đường dẫn

- Đường dẫn tuyệt đối dùng nguyên trạng.
- Đường dẫn tương đối của thư mục đầu ra và `--local-file`: tính từ **gốc vault** nếu có `--vault`, ngược lại từ thư mục hiện hành. (C-43)
- Đường dẫn của `--cache`: luôn tính từ thư mục hiện hành, không nằm trong vault.
- Cấm ghi vào `.obsidian/`, `.git/`, `.trash/`. (F-39)
- Danh sách cho phép ghi: cache, các thư mục đầu ra, và (khi `--apply`) các note đã duyệt. (C-42)

### 2.2 Thứ tự ưu tiên cấu hình

1. Tham số dòng lệnh.
2. File `--config`.
3. Giá trị mặc định.

### 2.3 Mã thoát (C-04)

| Mã | Ý nghĩa |
|--:|---|
| 0 | Thành công |
| 1 | Vault có phát hiện đạt ngưỡng `--fail-on` |
| 2 | Không tìm thấy khái niệm |
| 3 | Lỗi mạng và không có cache |
| 4 | Nhiều ứng viên, cần `--id` |
| 5 | `--apply`: có bản vá bị bỏ qua hoặc thất bại |
| 64 | Tham số hoặc cấu hình sai |
| 65 | Dữ liệu đầu vào sai (file local hỏng, vault không tồn tại) |
| 70 | Lỗi nội bộ |

### 2.4 Tính lặp lại

- Mọi danh sách được sắp xếp. JSON ghi với khóa sắp xếp, UTF-8, xuống dòng `\n`, có xuống dòng cuối.
- Văn bản được chuẩn hóa Unicode NFC.
- `retrievedAt` lấy từ thời điểm ghi cache, không phải giờ chạy.
- `generated_at` (index, báo cáo) lấy giờ chạy. Biến môi trường `SKOSPIPE_FIXED_TIME` cố định giá trị này.

## 3. Giao diện dòng lệnh

Lệnh: `python skos_pipeline.py [OPTIONS]`.

### 3.1 Truy xuất

| Tham số | Mặc định | Mô tả |
|---|---|---|
| `--term TEXT` | — | Cụm từ cần truy xuất |
| `--id ID` | — | Chỉ định thẳng khái niệm: `wd:Q11660`, `dbr:Tên`, hoặc IRI local |
| `--graph PATH` | — | Dùng graph JSON-LD có sẵn, không truy xuất |
| `--lang CODE` | `en` | Ngôn ngữ ưu tiên (`en`, `vi`, hoặc mã khác) |
| `--depth N` | `1` | Độ sâu 1 hoặc 2 |
| `--limit N` | `50` | Số khái niệm tối đa, tính cả gốc |
| `--source LIST` | `wikidata` | Nguồn, cách nhau bằng dấu phẩy, thứ tự là ưu tiên |
| `--local-file PATH` | — | File SKOS cho nguồn `local` |
| `--broader-props LIST` | `P279` | Thuộc tính Wikidata làm `broader`. Thêm `P31` nếu muốn (C-46) |
| `--config PATH` | — | File cấu hình YAML |
| `--non-interactive` | tự nhận | Không hỏi. Mơ hồ thì mã thoát 4 (C-44) |

Bắt buộc có `--term`, `--id` hoặc `--graph`. Nếu chỉ có `--vault`, chương trình chạy các quy tắc không cần graph. (C-11)

### 3.2 Vault và bản vá

| Tham số | Mặc định | Mô tả |
|---|---|---|
| `--vault PATH` | — | Vault Obsidian cần kiểm tra |
| `--apply` | tắt | Cho phép ghi bản vá đã duyệt |
| `--approve IDS` | — | Mã bản vá, cách nhau bằng dấu phẩy, hoặc `all` |
| `--report-only` | tắt | Dùng graph đã có trong thư mục graph theo `--term`/`--id`, không truy xuất |
| `--fail-on LEVEL` | `never` | `error`, `warning` hoặc `never`: khi nào mã thoát là 1 |
| `--schema-vocab PATH` | — | Bộ từ vựng schema.org đầy đủ (JSON-LD hoặc Turtle) |
| `--dry-run` | — | Tương thích cũ, không làm gì. Báo lỗi nếu dùng cùng `--apply` (C-02) |

### 3.3 Đầu ra và bộ nhớ đệm

| Tham số | Mặc định | Mô tả |
|---|---|---|
| `--out PATH` | `_generated/skos` | Thư mục gốc đầu ra (C-03) |
| `--jsonld-dir PATH` | `<out>/graphs` | File JSON-LD |
| `--report-dir PATH` | `<out>/reports` | Báo cáo |
| `--patch-dir PATH` | `<out>/patches` | Đề xuất bản vá |
| `--index-file PATH` | `<out>/index.json` | Chỉ mục các lần chạy |
| `--turtle` | tắt | Xuất thêm Turtle |
| `--cache PATH` | `.skos-cache` | Bộ nhớ đệm |
| `--cache-ttl-days N` | `30` | Hạn dùng của cache khi có mạng |
| `--refresh` | tắt | Bỏ qua cache, tải lại |
| `--offline` | tắt | Chỉ dùng cache và file local |
| `--check-gitignore` | tắt | Cảnh báo nếu đầu ra bị Git theo dõi hoặc chưa bị bỏ qua |
| `--log-level` | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR` |

### 3.4 File cấu hình

```yaml
sources:
  - name: local
    file: ./ontology/my-skos.ttl
  - name: wikidata
  - name: dbpedia
output:
  out: _generated/skos
limits:
  depth: 1
  limit: 50
lang: vi
broader_props: [P279]
allowed_schema_types: []   # rỗng = dùng danh sách mặc định
exclude: [Templates, Archive]   # thư mục bỏ qua khi quét vault
```

Thứ tự trong `sources` là ưu tiên. Trường `priority`, nếu có, chỉ dùng để sắp xếp danh sách. (C-09)

## 4. Mô hình dữ liệu

### 4.1 Tiền tố và định danh

| Tiền tố | Không gian tên |
|---|---|
| `wd` | `http://www.wikidata.org/entity/` |
| `dbr` | `http://dbpedia.org/resource/` |
| `skos` | `http://www.w3.org/2004/02/skos/core#` |
| `schema` | `https://schema.org/` |
| `dct` | `http://purl.org/dc/terms/` |
| `prov` | `http://www.w3.org/ns/prov#` |

Khái niệm từ nguồn `local` giữ nguyên IRI gốc. (C-13)

### 4.2 Context JSON-LD

```json
{
  "@context": {
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "schema": "https://schema.org/",
    "wd": "http://www.wikidata.org/entity/",
    "dbr": "http://dbpedia.org/resource/",
    "dct": "http://purl.org/dc/terms/",
    "prov": "http://www.w3.org/ns/prov#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "prefLabel": {"@id": "skos:prefLabel", "@container": "@language"},
    "altLabel": {"@id": "skos:altLabel", "@container": "@language"},
    "definition": {"@id": "skos:definition", "@container": "@language"},
    "broader": {"@id": "skos:broader", "@type": "@id"},
    "narrower": {"@id": "skos:narrower", "@type": "@id"},
    "related": {"@id": "skos:related", "@type": "@id"},
    "exactMatch": {"@id": "skos:exactMatch", "@type": "@id"},
    "inScheme": {"@id": "skos:inScheme", "@type": "@id"},
    "hasTopConcept": {"@id": "skos:hasTopConcept", "@type": "@id"},
    "sameAs": {"@id": "schema:sameAs", "@type": "@id"},
    "sourceName": {"@id": "dct:source"},
    "retrievedAt": {"@id": "prov:generatedAtTime", "@type": "xsd:dateTime"}
  }
}
```

### 4.3 Một khái niệm (ví dụ hợp lệ) (C-12)

```json
{
  "@id": "wd:Q11660",
  "@type": ["skos:Concept", "schema:Thing", "schema:Intangible"],
  "prefLabel": {"en": "artificial intelligence", "vi": "trí tuệ nhân tạo"},
  "altLabel": {"en": ["AI"]},
  "definition": {"en": "intelligence demonstrated by machines"},
  "broader": [{"@id": "wd:Q2465832"}],
  "narrower": [{"@id": "wd:Q2539"}],
  "related": [],
  "inScheme": "urn:skospipe:scheme:artificial_intelligence__Q11660",
  "sameAs": ["https://www.wikidata.org/wiki/Q11660"],
  "sourceName": ["wikidata"],
  "retrievedAt": "2026-12-12T02:48:00Z"
}
```

(Các mã Q trong ví dụ chỉ để minh họa cú pháp, chưa kiểm chứng với Wikidata thật.)

Quy tắc:

- Mỗi graph có một nút `skos:ConceptScheme` và `hasTopConcept` trỏ tới nút gốc.
- Mảng rỗng được bỏ khỏi đầu ra.
- Nhãn không có ngôn ngữ dùng khóa `@none`.
- `retrievedAt` chỉ có khi nút có gọi mạng.

### 4.4 Chỉ mục `index.json`

```json
{
  "version": 1,
  "generated_at": "…",
  "runs": [
    {
      "term": "artificial intelligence",
      "root": "wd:Q11660",
      "graph_file": "graphs/artificial_intelligence__Q11660.jsonld",
      "concepts": 12,
      "relations": 14,
      "sources": ["wikidata"],
      "stale": false,
      "truncated": false,
      "cycles": 0,
      "retrieved_at": "…"
    }
  ]
}
```

`runs` được cập nhật theo `graph_file`, sắp xếp theo `graph_file`. (C-40)

## 5. Yêu cầu chức năng

### FR-01 Resolver (tìm khái niệm)

- Chuẩn hóa: NFC, rút gọn khoảng trắng.
- Thử ba biến thể: nguyên văn, chữ thường, viết hoa chữ đầu. (C-16)
- Khớp **chính xác** trước. Không có khớp chính xác thì trả về tối đa 5 gợi ý gần đúng và thoát mã 2. (C-15)
- Đúng một khớp chính xác (sau khi lọc) thì dùng luôn.
- Từ hai khớp chính xác trở lên: hỏi người dùng nếu có bàn phím. Không thì thoát mã 4 và in danh sách JSON. (C-44)
- Lọc trang định hướng, thể loại, danh sách, bản mẫu. (C-17)
- `--id` bỏ qua bước tìm. Nguồn được nhận từ tiền tố của mã.
- Nhiều nguồn: thử lần lượt. Nguồn đầu tiên có khớp chính xác là nguồn chính.

### FR-02 Fetcher (tải quan hệ)

- Lấy nhãn `en`, `vi`, và `--lang`. Lấy mô tả ngắn, nhãn phụ.
- `broader`: các thuộc tính trong `--broader-props`. Bỏ mệnh đề `deprecated`. (C-19)
- `narrower`: quan hệ ngược của `broader`, có `ORDER BY` và `LIMIT`. (C-18)
- `related`: `P361` (một phần của) và `P527` (gồm các phần).
- Luôn lấy `P31` để ánh xạ schema.org.
- Duyệt theo chiều rộng đến `--depth`. Thứ tự: khoảng cách, loại quan hệ (broader, narrower, related), mã tăng dần. Cắt khi đủ `--limit`.
- Mọi yêu cầu mạng đi qua lớp HTTP có `User-Agent`, thời gian chờ, giới hạn dung lượng phản hồi (25 MB), thử lại có giới hạn, và cache. (C-20, C-21)
- Truy vấn `narrower` của một nút lỗi mạng: bỏ `narrower` của nút đó, ghi cảnh báo vào báo cáo, chạy tiếp. Lỗi ở bước tìm khái niệm hoặc tải nhãn vẫn dừng chương trình (mã 3).

**Wikidata.** Dùng API `wbgetentities` (tối đa 50 mã mỗi lần) cho nhãn và quan hệ xuôi. Dùng SPARQL cho quan hệ ngược và khớp chính xác. Dùng `wbsearchentities` cho gợi ý gần đúng.

**DBpedia.** Bài viết: `broader` là `dct:subject` (thể loại), gắn `kind: "category"`. Lớp: `broader` là `rdfs:subClassOf`. Thể loại: `broader` là `skos:broader`. Ghi chú trong báo cáo: thể loại Wikipedia không phải quan hệ "là một". (C-14)

**Local.** Đọc `.ttl`, `.rdf`, `.jsonld`, `.nt` bằng `rdflib`. Quan hệ `skos:broader`, `narrower`, `related`, `exactMatch`, `inScheme`. Nhãn tạm = phần cuối của IRI, kèm cảnh báo. (C-24) Quan hệ ngược được suy ra. Từ chối `@context` là URL **trong mọi chế độ**, vì `rdflib` sẽ tự tải về và vượt qua lớp HTTP của chương trình (User-Agent, cache, offline). Người dùng nhúng context vào file. Giới hạn 50 MB. (C-23)

### FR-03 Graph builder

- Chuẩn hóa định danh theo mục 4.1.
- Hợp nhất nguồn: định danh chính là của nguồn có ưu tiên cao nhất chứa nút. Định danh khác vào `exactMatch`. (C-45)
- Ghép nút giữa nguồn chỉ bằng `owl:sameAs`, `skos:exactMatch`, hoặc cùng bài Wikipedia. Không ghép theo nhãn. Nguồn bổ sung không ghép được thì bỏ qua và ghi K-03.
- Mọi trường theo thứ tự nguồn khai báo. (C-08)
  - `prefLabel`, `definition`: nguồn đầu tiên có giá trị cho ngôn ngữ đó.
  - `altLabel`, quan hệ, `types`: hợp nhất, bỏ trùng.
- Tạo quan hệ ngược: `narrower` từ `broader`, `related` đối xứng.
- Bỏ cạnh tới nút ngoài tập giữ lại. Đếm số cạnh bỏ.
- Bỏ cạnh `related` trùng tổ tiên hoặc hậu duệ (điều kiện S27 của SKOS). (C-33)
- Bỏ vòng tự trỏ.
- Phát hiện vòng `broader` bằng duyệt lặp. **Giữ cạnh**, ghi K-02, không tự phá vòng.
- Mỗi nút có `prefLabel`. Nhãn lấy theo các ngôn ngữ đã yêu cầu (`--lang`, `en`, `vi`). Nút không có nhãn nào thì dùng mã làm nhãn và ghi cảnh báo. Không lấy ngôn ngữ bất kỳ, vì phải tải toàn bộ nhãn của Wikidata.
- Xung đột: K-01 (nhãn khác nhau giữa nguồn), K-02 (vòng lặp), K-03 (nguồn bổ sung không ghép được).

### FR-04 Schema mapper

- Mọi nút: `schema:Thing`.
- Thêm `schema:Intangible` nếu một trong các mã loại (`P31`, `P279` trực tiếp) hoặc một tổ tiên trong graph thuộc tập hạt giống trừu tượng. Tập hạt giống nằm trong mã và cấu hình được. (C-07)
- Thêm `schema:DefinedTerm` (kèm `Intangible`) nếu nút local khai báo `skos:inScheme`.
- Mọi kiểu phải nằm trong danh sách cho phép. Sai thì lỗi nội bộ (mã 70), không xuất. (C-37)
- Báo cáo ghi rõ: ánh xạ chỉ mang tính phân loại.

### FR-05 Exporter

- Một file JSON-LD mỗi lần chạy. Tên: `<slug>__<mã>.jsonld`. (C-39)
- `slug`: bỏ dấu, `đ`→`d`, chữ thường, ký tự khác thành `_`, tối đa 60 ký tự, tránh tên dành riêng của Windows, dự phòng băm 8 ký tự nếu rỗng.
- Cập nhật `index.json` theo mục 4.4.
- `--turtle` xuất thêm `.ttl` cùng tên.
- Sau khi ghi, tự nạp lại bằng `rdflib` để kiểm tra. Lỗi thì mã 70.
- Ghi nguyên tử: file tạm rồi đổi tên.

### FR-06 Vault checker

- Quét mọi `.md`. Bỏ qua thư mục bắt đầu bằng dấu chấm, thư mục đầu ra, và `exclude`. Không theo symlink. (F-13)
- Đọc bằng UTF-8 (chấp nhận BOM). Khối frontmatter tối đa 64 KiB. Chỉ dùng `safe_load`. (F-12)
- Lỗi đọc hoặc YAML: ghi V-00, quét tiếp. (F-14)
- Note không có frontmatter: không phải lỗi. Chỉ đếm trong tóm tắt.
- Note được kiểm tra: `type: concept`, hoặc "giống khái niệm" cho riêng V-04.

### FR-07 Bản vá

- Mỗi phát hiện kèm đề xuất bằng văn bản. Phát hiện sửa được bằng máy kèm bản vá.
- Mã bản vá: `P-` cộng 8 ký tự đầu của sha1 (đường dẫn note, danh sách thao tác). Ổn định giữa các lần chạy. (C-30)
- Hai quy tắc cùng đề xuất một sửa đổi (ví dụ V-09 và V-15) dùng chung một bản vá. Cột quy tắc ghi `V-09+V-15`.
- Đầu ra: `proposed_changes.diff` (unified diff), `patches.json`.
- `--apply --approve P-…`: chỉ áp dụng mã được liệt kê.
- Trước khi ghi: so sha256 với lúc quét. Khác thì bỏ qua. (C-31)
- Vá theo dòng. Sau khi vá, nạp lại: các khóa khác phải không đổi, khóa đích phải đúng. Sai thì hủy bản vá đó. (C-25)
- Giữ kiểu xuống dòng, BOM, và phần thân nguyên vẹn. Ghi nguyên tử.
- Phần tử mới luôn đặt trong dấu nháy kép.
- `--apply` mà không có bản vá được duyệt: thoát mã 0.

### FR-08 Báo cáo

- Markdown: tóm tắt, số phát hiện theo mức, bảng phát hiện, khái niệm thiếu trong vault, nút vault không có trong graph, xung đột nguồn, cảnh báo dữ liệu cũ, ghi chú giới hạn.
- Tên note đặt trong dấu nháy ngược. Wikilink trong nội dung báo cáo được bọc nguyên văn trong dấu nháy ngược, không chèn ký tự ẩn, để sao chép được và không tạo liên kết ngược. (C-41)
- JSON: có `schema_version`, dùng cho CI và tác nhân AI.
- Bảng phát hiện gom theo mã quy tắc nếu hơn 200 dòng.

## 6. Hợp đồng frontmatter của note khái niệm

| Trường | Kiểu | Ghi chú |
|---|---|---|
| `type` | chuỗi hoặc danh sách | Chứa `concept` để được kiểm tra |
| `prefLabel` | chuỗi hoặc ánh xạ ngôn ngữ→chuỗi | Bắt buộc |
| `altLabel` | danh sách chuỗi | Tùy chọn |
| `broader`, `narrower`, `related` | danh sách `"[[Note]]"` | Tùy chọn |
| `concept_id` | chuỗi | Tùy chọn. Ví dụ `wd:Q11660`. Dùng để ghép với graph (C-28) |
| `schema_type` | chuỗi hoặc danh sách | Ví dụ `DefinedTerm` |
| `top_concept` | logic | `true` miễn trừ V-14 |
| `aliases` | danh sách | Trường gốc của Obsidian, dùng để phân giải liên kết |

Giá trị wikilink phải đặt trong dấu nháy: `"[[Note]]"`. (C-26)

### Phân giải wikilink (C-29)

- Bỏ phần sau `|`, `#`, `^`. Bỏ đuôi `.md`.
- Có `/`: khớp đường dẫn tương đối của note, không phân biệt hoa thường.
- Không có `/`: khớp tên file, rồi `aliases`, không phân biệt hoa thường.
- Nhiều note cùng tên: chọn đường dẫn nhỏ nhất theo thứ tự chữ.

### Ghép note với graph (C-28)

1. `concept_id` khớp định danh hoặc `exactMatch` của nút.
2. Nếu không: nhãn (`prefLabel`, `altLabel`) hoặc tên file, không phân biệt hoa thường, và **chỉ khi khớp đúng một nút**.
3. Còn lại: không ghép.

## 7. Quy tắc kiểm tra

| Mã | Quy tắc | Mức | Sửa bằng máy |
|---|---|---|---|
| V-00 | Không đọc được frontmatter (YAML, mã hóa, quá lớn) | Error | Không |
| V-01 | Thiếu `prefLabel` | Error | Có |
| V-02 | `prefLabel` rỗng | Error | Có |
| V-03 | `prefLabel` trùng giữa hai note (cùng ngôn ngữ, so NFC không phân biệt hoa thường) | Warning | Không |
| V-04 | Note giống khái niệm nhưng `type` thiếu hoặc không chứa `concept` | Warning | Có nếu `type` vắng |
| V-05 | `broader`, `narrower` hoặc `related` trỏ tới note không tồn tại | Error | Có nếu có gợi ý đủ gần |
| V-06 | Note đã ghép graph: `broader` khai báo không có trong graph. Hạ xuống Info nếu graph bị cắt | Warning | Không |
| V-07 | Vòng lặp `broader` | Error | Không |
| V-08 | Cùng một đích ở cả `broader` và `narrower` | Warning | Không |
| V-09 | `related` không đối xứng (đích là note khái niệm) | Warning | Có |
| V-10 | `related` trùng tổ tiên hoặc hậu duệ (trực tiếp hay gián tiếp) | Warning | Có |
| V-11 | `schema_type` không có trong danh sách cho phép | Warning | Không |
| V-12 | Wikilink không đúng dạng `[[Tên]]` | Warning | Có nếu đích tìm được |
| V-13 | Graph có `altLabel` mà note thiếu | Info | Có |
| V-14 | Không có liên kết ngược và không có `broader` (trừ `top_concept`, nút gốc) | Info | Không |
| V-15 | Graph có quan hệ mà note thiếu, và đích có note trong vault | Info | Có |
| V-16 | Sai kiểu dữ liệu của trường (ví dụ `prefLabel: No` thành logic) | Error | Không |

Định nghĩa V-12: giá trị đúng khớp `^\[\[[^\[\]|#^/\\]+\]\]$` sau khi cắt khoảng trắng hai đầu. Dạng lồng không nháy cũng là V-12.

## 8. Yêu cầu phi chức năng

- Python 3.11 trở lên. Windows, macOS, Linux.
- Thư viện bắt buộc: `requests`, `PyYAML`, `rdflib`. Chỉ để kiểm thử: `pytest`. (C-48)
- Quét 1.000 note dưới 10 giây (đo bằng `PT-1000`). (C-49)
- Nhật ký không in nội dung note.
- Đọc và ghi bằng UTF-8. Hỗ trợ CRLF và BOM. (C-50)

## 9. Xử lý lỗi

| Tình huống | Hành vi |
|---|---|
| Không tìm thấy khái niệm | Mã 2, in tối đa 5 gợi ý |
| Nhiều ứng viên | Hỏi hoặc mã 4 |
| Lỗi mạng, có cache | Dùng cache, cảnh báo, đánh dấu `stale` (C-22) |
| Lỗi mạng, không cache | Mã 3 |
| `--offline`, không cache | Mã 3 |
| File local hỏng | Mã 65 |
| Frontmatter lỗi | V-00, quét tiếp |
| `--apply` xung đột hash | Bỏ qua note đó, mã cuối 5 |
| Cờ mâu thuẫn (`--dry-run` + `--apply`) | Mã 64 |

## 10. Tiêu chí nghiệm thu

### 10.1 Tự động (dữ liệu mẫu cố định) (C-47)

- A-01: graph cho "artificial intelligence" có ít nhất 10 khái niệm. Mỗi khái niệm có `@id`, `prefLabel`, và quan hệ nếu nguồn có.
- A-02: JSON-LD nạp được bằng `rdflib`, các IRI đúng (không có `wd:` như một giao thức).
- A-03: nguồn `local` đọc được Turtle. `local,wikidata` hợp nhất nhãn.
- A-04: nguồn `dbpedia` cho JSON-LD hợp lệ (từ dữ liệu mẫu).
- A-05: quét vault mẫu phát hiện đúng V-01, V-05, V-07, V-09, V-12.
- A-06: không có `--apply` thì không file nào trong vault đổi (so mã băm).
- A-07: `--apply --approve` chỉ đổi đúng trường dự kiến, các dòng khác nguyên vẹn.
- A-08: chạy lại với cùng cache cho đầu ra giống hệt từng byte (trừ `generated_at`).
- A-09: `--offline` không mở socket.
- A-10: quét 1.000 note dưới 10 giây.
- A-11: `--check-gitignore` cảnh báo đúng.

### 10.2 Thủ công

- M-01: chạy với Wikidata và DBpedia thật, ghi lại số khái niệm và lỗi.
- M-02: mở báo cáo trong Obsidian.
- M-03: kiểm tra `git diff` sau `--apply` trên một vault thật có Git.

## 11. Giới hạn đã biết

- **Chưa kiểm với Wikidata và DBpedia thật.** Phiên phát triển bị chặn mạng tới hai dịch vụ này. Hai adapter chỉ được kiểm bằng dữ liệu giả lập tự viết theo định dạng phản hồi mà tôi hiểu. Nếu dịch vụ thật khác, adapter có thể sai.
- Dữ liệu mẫu dùng mã Q giả (`Q9000001` trở đi). Chỉ `Q11660` là mã thật, còn quan hệ của nó là giả.
- Đã chạy trên Linux với Python 3.11, 3.12, 3.13. Windows và macOS chưa chạy.
- Chưa mở báo cáo trong Obsidian thật (tiêu chí M-02). Việc wikilink trong dấu nháy ngược không tạo liên kết ngược là theo hiểu biết của tôi về Obsidian, chưa kiểm chứng.

- Tập hạt giống "trừu tượng" của schema mapper dựa vào mã Wikidata chưa kiểm chứng.
- Danh sách kiểu schema.org đi kèm là bản chọn lọc. Dùng `--schema-vocab` để kiểm bằng bản đầy đủ.
- Wikidata, DBpedia có thể sai hoặc thay đổi. Cache ghi lại ngày lấy.
- Thể loại DBpedia không phải quan hệ "là một".

## 12. Lộ trình

| Giai đoạn | Nội dung |
|---|---|
| 1 | HTTP, cache, adapter, resolver, fetcher |
| 2 | Graph builder, schema mapper, exporter |
| 3 | Vault scanner, bộ quy tắc |
| 4 | Bản vá, báo cáo |
| 5 | `--apply` có kiểm soát |
| 6 | CLI, tài liệu, đóng gói |

## 13. Điều chỉnh khi triển khai

Những chỗ mã khác bản đặc tả viết lần đầu. Tất cả đã được sửa trong tài liệu này cho khớp mã, hoặc sửa mã cho khớp cam kết.

| Chỗ | Quyết định | Lý do |
|---|---|---|
| `@context` từ xa trong file local | Luôn từ chối (đặc tả đầu chỉ từ chối khi offline) | An toàn hơn, và `rdflib` tự tải sẽ bỏ qua lớp HTTP |
| Nhãn dự phòng | Chỉ các ngôn ngữ đã yêu cầu, rồi mã | Lấy mọi ngôn ngữ làm phản hồi Wikidata rất nặng |
| Lỗi truy vấn `narrower` | Sửa **mã**: bỏ narrower của nút, cảnh báo, chạy tiếp | SFMECA F-24 đã cam kết "xử lý lỗi từng truy vấn" mà mã chưa làm |
| Mã bản vá | Bỏ tên quy tắc khỏi phần băm | Hai quy tắc cùng sửa một chỗ ra hai mã trùng việc |
| Wikilink trong báo cáo | Bọc trong dấu nháy ngược, không chèn ký tự ẩn | Ký tự ẩn làm hỏng liên kết khi người dùng sao chép |
