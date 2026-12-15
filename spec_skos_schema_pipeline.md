---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:TechArticle"
identifier: "20261212000022"
name: "Đặc tả kỹ thuật: SKOS–Schema.org Concept Pipeline cho Obsidian"
alternateName:
  - "SKOS-Schema.org Pipeline"
genre: "Computer Science"
about:
  - "SKOS"
  - "Schema.org"
mentions:
  - "[[Đồ thị tri thức]]"
  - "[[Ontology (tin học)]]"
isPartOf:
  - "[[MOC - AI và Bản thể học]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-15T16:00:16+07:00"
inLanguage: "vi"
keywords:
  - skos
  - schema-org
  - pipeline
  - wikidata
  - json-ld
tags:
  - skos
  - schema-org
  - pipeline
  - wikidata
  - json-ld
source: ""
creativeWorkStatus: "growing"
---

# Đặc tả kỹ thuật: SKOS–Schema.org Concept Pipeline cho Obsidian

## 1. Mục tiêu

Xây dựng một script Python nhận một cụm từ đầu vào, truy xuất khái niệm tương ứng từ một nguồn dữ liệu mở, dựng đồ thị quan hệ theo SKOS, gắn nhãn schema.org, xuất JSON-LD, và dùng đồ thị đó để kiểm tra / đề xuất sửa frontmatter và wikilink trong một vault Obsidian.

Script không tự động viết lại toàn bộ vault. Mặc định chỉ đọc, kiểm tra và xuất đề xuất.

## 2. Phạm vi

### Trong phạm vi

- Nhận đầu vào là một cụm từ tiếng Anh hoặc tiếng Việt.
- Truy xuất thực thể từ Wikidata qua SPARQL.
- Lấy nhãn, mô tả, quan hệ cha–con và quan hệ liên quan.
- Ánh xạ sang mô hình SKOS.
- Gắn một type schema.org tổng quát.
- Xuất đồ thị JSON-LD.
- Quét note Obsidian có frontmatter.
- Phát hiện lỗi cấu trúc và đề xuất bản vá.
- Xuất báo cáo Markdown và JSON.

### Ngoài phạm vi

- Không tự động sửa nội dung note nếu chưa có cờ cho phép.
- Không thay thế con người trong việc đánh giá đúng/sai về mặt khái niệm.
- Không xây dựng giao diện đồ họa.
- Không đồng bộ vault qua cloud.
- Không đảm bảo dữ liệu Wikidata luôn đúng hoặc ổn định.

## 3. Kiến trúc

Pipeline gồm sáu module độc lập:

1. `resolver` — tìm URI thực thể từ cụm từ.
2. `fetcher` — tải nhãn và quan hệ từ Wikidata.
3. `graph_builder` — chuẩn hóa thành đồ thị SKOS.
4. `schema_mapper` — gắn type schema.org.
5. `exporter` — xuất JSON-LD và index.
6. `vault_checker` — quét note, kiểm tra, đề xuất bản vá.

Luồng chạy:

```text
input term
  -> resolver
  -> fetcher
  -> graph_builder
  -> schema_mapper
  -> exporter (JSON-LD + index)
  -> vault_checker (đọc vault)
  -> report (Markdown + JSON)
```

## 4. Giao diện dòng lệnh

Tên lệnh dự kiến:

```bash
python skos_pipeline.py [OPTIONS]
```

### Tham số

| Tham số | Bắt buộc | Mặc định | Mô tả |
|---|---:|---|---|
| `--term` | Có | — | Cụm từ cần truy xuất |
| `--lang` | Không | `en` | Ngôn ngữ ưu tiên: `en`, `vi` |
| `--depth` | Không | `1` | Độ sâu mở rộng quan hệ, từ 1 đến 2 |
| `--limit` | Không | `50` | Số concept tối đa trong một graph |
| `--vault` | Không | — | Đường dẫn vault Obsidian cần kiểm tra |
| `--out` | Không | `./output` | Thư mục xuất kết quả |
| `--cache` | Không | `./cache` | Thư mục cache dữ liệu Wikidata |
| `--offline` | Không | `false` | Chỉ dùng cache, không gọi mạng |
| `--dry-run` | Không | `true` | Không ghi đè note |
| `--apply` | Không | `false` | Cho phép ghi thay đổi đã duyệt |
| `--report-only` | Không | `false` | Chỉ xuất báo cáo, không tạo graph mới |

### Ví dụ

Tạo graph cho “artificial intelligence”:

```bash
python skos_pipeline.py --term "artificial intelligence" --lang en --depth 1
```

Kiểm tra vault dựa trên graph đã có:

```bash
python skos_pipeline.py --term "artificial intelligence" --vault ./MyVault --offline
```

Chỉ xuất báo cáo, không ghi gì:

```bash
python skos_pipeline.py --term "artificial intelligence" --vault ./MyVault --dry-run
```

## 5. Định dạng dữ liệu đầu ra

### Cấu trúc thư mục

```text
output/
├── graphs/
│   └── artificial_intelligence.jsonld
├── index.json
├── reports/
│   ├── validation.md
│   └── validation.json
└── patches/
    └── proposed_changes.diff
```

### Mô hình một concept

Mỗi concept là một object trong `@graph`:

```json
{
  "@id": "wd:Q11660",
  "@type": ["skos:Concept", "schema:Thing"],
  "prefLabel": {
    "en": "artificial intelligence",
    "vi": "trí tuệ nhân tạo"
  },
  "altLabel": {
    "en": ["AI"]
  },
  "definition": {
    "en": "intelligence demonstrated by machines"
  },
  "broader": [{"@id": "wd:Q...)
  }],
  "narrower": [{"@id": "wd:Q...)
  }],
  "related": [{"@id": "wd:Q...)
  }],
  "source": "https://www.wikidata.org/wiki/Q11660"
}
```

### Context JSON-LD

```json
{
  "@context": {
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "schema": "https://schema.org/",
    "prefLabel": {"@id": "skos:prefLabel", "@container": "@language"},
    "altLabel": {"@id": "skos:altLabel", "@container": "@language"},
    "definition": {"@id": "skos:definition", "@container": "@language"},
    "broader": {"@id": "skos:broader", "@type": "@id"},
    "narrower": {"@id": "skos:narrower", "@type": "@id"},
    "related": {"@id": "skos:related", "@type": "@id"},
    "source": {"@id": "schema:sameAs", "@type": "@id"}
  }
}
```

## 6. Yêu cầu chức năng

### FR-01: Resolver

- Nhận cụm từ, chuẩn hóa khoảng trắng và chữ hoa.
- Truy vấn Wikidata theo nhãn chính xác trước, sau đó mới đến tìm gần đúng.
- Trả về tối đa 5 ứng viên nếu có nhiều kết quả.
- Nếu có nhiều hơn một ứng viên, yêu cầu người dùng chọn hoặc dùng `--id` để chỉ định.
- Cache kết quả theo khóa `term + lang`.

### FR-02: Fetcher

- Lấy nhãn đa ngôn ngữ: `en`, `vi`.
- Lấy mô tả ngắn.
- Lấy quan hệ `P279` (subclass of) làm `broader`.
- Lấy quan hệ ngược của `P279` làm `narrower`.
- Lấy `P361` (part of) và `P527` (has part) làm ứng viên `related`.
- Giới hạn số kết quả theo `--limit`.
- Không tải quá `--depth` tầng.

### FR-03: Graph builder

- Chuẩn hóa URI Wikidata thành dạng `wd:Q...`.
- Loại bỏ concept trùng lặp.
- Phát hiện vòng lặp `broader`.
- Đảm bảo mỗi concept có ít nhất một `prefLabel`.
- Gắn `skos:Concept` cho mọi node.
- Gắn `schema:Thing` hoặc `schema:Intangible` cho node.

### FR-04: Schema mapper

- Mặc định gắn `schema:Thing`.
- Nếu concept là trừu tượng, gắn thêm `schema:Intangible`.
- Nếu concept là thuật ngữ trong một bộ từ vựng, gắn `schema:DefinedTerm`.
- Không bịa type schema.org không tồn tại.
- Ghi rõ trong báo cáo rằng ánh xạ schema.org chỉ mang tính phân loại.

### FR-05: Exporter

- Xuất một file JSON-LD cho mỗi lần chạy.
- Xuất `index.json` chứa:
  - term đầu vào,
  - URI gốc,
  - số concept,
  - số quan hệ,
  - đường dẫn file graph,
  - thời điểm tạo.
- Không ghi đè file graph cũ nếu `--dry-run`.
- Tên file được chuẩn hóa từ term.

### FR-06: Vault checker

- Quét tất cả file `.md` trong vault, trừ các thư mục cấu hình.
- Đọc YAML frontmatter.
- Chỉ kiểm tra note có `type: concept`.
- Trích xuất wikilink từ các trường `broader`, `narrower`, `related`.
- So sánh với graph JSON-LD.

### FR-07: Validation rules

| Mã | Quy tắc | Mức độ |
|---|---|---|
| V-01 | Thiếu `prefLabel` | Error |
| V-02 | `prefLabel` rỗng | Error |
| V-03 | `prefLabel` trùng giữa hai note | Warning |
| V-04 | `type` không phải `concept` | Warning |
| V-05 | `broader` trỏ đến note không tồn tại | Error |
| V-06 | `broader` trỏ đến concept không có trong graph | Warning |
| V-07 | Có vòng lặp `broader` | Error |
| V-08 | Khai báo cả `broader` và `narrower` mâu thuẫn | Warning |
| V-09 | `related` không đối xứng | Warning |
| V-10 | `related` trùng với quan hệ cha–con | Warning |
| V-11 | `schema_type` không nằm trong danh sách cho phép | Warning |
| V-12 | Wikilink có alias hoặc heading sai định dạng | Warning |
| V-13 | Thiếu `altLabel` khi graph có altLabel | Info |
| V-14 | Note không có backlink và không có `broader` | Info |

### FR-08: Đề xuất bản vá

- Mỗi lỗi phải kèm đề xuất cụ thể.
- Đề xuất được xuất dưới dạng:
  - YAML snippet,
  - unified diff,
  - hoặc mô tả bằng văn bản.
- Không tự động áp dụng nếu `--apply` không được bật.
- Nếu `--apply`, chỉ sửa các trường được chỉ định, không ghi đè toàn bộ file.

### FR-09: Báo cáo

Báo cáo Markdown gồm:

- Tóm tắt số note đã quét.
- Số lỗi theo mức độ.
- Bảng lỗi: note, mã lỗi, mô tả, đề xuất.
- Danh sách concept thiếu trong vault.
- Danh sách concept trong vault nhưng không có trong graph.

Báo cáo JSON dùng cho tác nhân AI hoặc CI.

## 7. Yêu cầu phi chức năng

- Python 3.11 trở lên.
- Chạy được trên Windows, macOS, Linux.
- Không yêu cầu mạng khi dùng `--offline`.
- Thời gian quét 1.000 note dưới 10 giây.
- Không ghi file ngoài `--out` và vault khi có `--apply`.
- Log rõ ràng, không in toàn bộ nội dung note.
- Kết quả deterministic: cùng input và cache cho cùng output.
- Có xử lý lỗi mạng, lỗi parse YAML, lỗi encoding UTF-8.

## 8. Phụ thuộc

| Thư viện | Mục đích |
|---|---|
| `requests` | Gọi Wikidata SPARQL |
| `rdflib` | Xử lý RDF và JSON-LD nếu cần |
| `PyYAML` | Đọc frontmatter |
| `python-frontmatter` | Tùy chọn, đọc/ghi frontmatter |
| `jsonschema` | Kiểm tra cấu trúc JSON-LD |
| `rich` | Hiển thị báo cáo terminal |

Không bắt buộc dùng `rdflib` nếu script chỉ xử lý JSON thuần. Tuy nhiên, `rdflib` hữu ích để kiểm tra tính hợp lệ của JSON-LD.

## 9. Xử lý lỗi

| Tình huống | Hành vi |
|---|---|
| Không tìm thấy khái niệm | Thoát mã 2, gợi ý 5 ứng viên gần nhất |
| Có nhiều ứng viên | Yêu cầu `--id` hoặc hiển thị danh sách chọn |
| Wikidata lỗi mạng | Dùng cache nếu có, nếu không thoát mã 3 |
| Frontmatter lỗi YAML | Ghi vào báo cáo, không làm dừng toàn bộ |
| Note không có frontmatter | Bỏ qua, ghi Info |
| File JSON-LD đầu ra đã tồn tại | Không ghi đè nếu `--dry-run` |
| `--apply` nhưng chưa có bản vá | Không làm gì, thoát mã 0 |

## 10. Tiêu chí nghiệm thu

- Chạy với `--term "artificial intelligence"` tạo được JSON-LD có ít nhất 10 concept.
- JSON-LD parse được bằng `rdflib` mà không lỗi.
- Mỗi concept có `@id`, `prefLabel`, và ít nhất một quan hệ nếu dữ liệu nguồn có.
- Quét vault phát hiện đúng note thiếu `prefLabel`.
- Phát hiện đúng wikilink trỏ đến note không tồn tại.
- Báo cáo Markdown mở được trong Obsidian.
- Chạy `--dry-run` không thay đổi bất kỳ file nào trong vault.
- Chạy lại với cùng cache cho kết quả giống nhau.

## 11. Kế hoạch kiểm thử

### Unit test

- Resolver trả về đúng URI cho “artificial intelligence”.
- Chuẩn hóa tên file đúng với ký tự tiếng Việt.
- Phát hiện vòng lặp `broader`.
- Phát hiện `related` không đối xứng.
- Parse frontmatter có mảng và chuỗi.

### Integration test

- Chạy toàn pipeline với cache mẫu.
- Kiểm tra JSON-LD bằng `rdflib`.
- Chạy vault checker trên vault giả lập có 20 note.

### Test thủ công

- Mở báo cáo trong Obsidian.
- Kiểm tra một note bị sửa bằng `--apply`.
- Xác nhận Git diff chỉ thay đổi trường dự kiến.

## 12. Lộ trình triển khai

| Giai đoạn | Nội dung |
|---|---|
| 1 | Resolver + fetcher + cache |
| 2 | Graph builder + JSON-LD exporter |
| 3 | Vault scanner + validation rules |
| 4 | Đề xuất bản vá + báo cáo |
| 5 | Chế độ `--apply` có kiểm soát |
| 6 | Đóng gói CLI và tài liệu sử dụng |

## 13. Quyết định thiết kế

- **Không tự động sửa mặc định.** Lý do: quan hệ khái niệm cần đánh giá ngữ nghĩa.
- **Dùng Wikidata làm nguồn chính.** Lý do: có URI ổn định, giấy phép CC0, truy vấn SPARQL.
- **Không cố mô tả schema.org như SKOS.** Lý do: schema.org không có quan hệ khái niệm.
- **JSON-LD là định dạng trung gian.** Lý do: AI đọc tốt, con người kiểm tra được, và có thể chuyển sang RDF.
- **Cache là bắt buộc.** Lý do: Wikidata có thể chậm hoặc giới hạn truy vấn.

## 14. Rủi ro và biện pháp

| Rủi ro | Biện pháp |
|---|---|
| Nhầm thực thể | Hiển thị ứng viên, yêu cầu xác nhận |
| Dữ liệu Wikidata thay đổi | Cache và ghi ngày truy xuất |
| AI sửa sai | Mặc định dry-run, yêu cầu duyệt |
| Vault quá lớn | Quét theo thư mục, giới hạn file |
| JSON-LD quá lớn | Giới hạn `--limit` và `--depth` |
| Xung đột đồng bộ | Ignore thư mục cache và output |

## 15. Câu hỏi mở

- Có cần hỗ trợ nguồn dữ liệu thứ hai ngoài Wikidata không?
- Có cần xuất SKOS Turtle bên cạnh JSON-LD không?
- Có cần giao diện Obsidian plugin thay vì CLI không?
- Có cần so sánh với một bộ từ vựng chuyên ngành có sẵn không?


---

# Phụ lục A — Cập nhật phiên bản 1.1

Hai thay đổi được bổ sung theo yêu cầu:

1. Hỗ trợ nguồn dữ liệu thứ hai ngoài Wikidata.
2. Cho phép tùy chỉnh vị trí file JSON-LD đầu ra để dễ đưa vào `.gitignore`.

## A.1. Kiến trúc nguồn dữ liệu pluggable

Pipeline không gắn cứng vào Wikidata. Mỗi nguồn được triển khai như một adapter riêng, cùng tuân theo một interface chung.

### Interface

```python
from typing import Protocol

class ConceptSource(Protocol):
    name: str

    def resolve(self, term: str, lang: str) -> list[dict]:
        """Trả về danh sách ứng viên: id, label, description, source."""

    def fetch(self, concept_id: str, lang: str, depth: int, limit: int) -> dict:
        """Trả về graph thô: labels, definitions, broader, narrower, related."""
```

### Các adapter bắt buộc

| Adapter | Tên CLI | Nguồn | Vai trò |
|---|---|---|---|
| Wikidata | `wikidata` | SPARQL endpoint | Nguồn chính |
| DBpedia | `dbpedia` | SPARQL endpoint | Nguồn thứ hai trực tuyến |
| Local SKOS | `local` | File RDF/XML, Turtle, JSON-LD | Nguồn ưu tiên cho vault cá nhân |

### Adapter DBpedia

- Dùng endpoint `https://dbpedia.org/sparql`.
- Resolve theo `rdfs:label` và `dct:subject`.
- Lấy `rdfs:subClassOf` làm `broader`.
- Lấy quan hệ ngược của `rdfs:subClassOf` làm `narrower`.
- Lấy `dct:subject` làm ứng viên `related`.
- Ghi rõ trong mỗi node: `"source": "dbpedia"`.

### Adapter Local SKOS

- Đọc file `.rdf`, `.ttl`, `.jsonld`, hoặc `.nt`.
- Dùng `rdflib` để parse.
- Hỗ trợ các quan hệ `skos:broader`, `skos:narrower`, `skos:related`.
- Giữ nguyên URI gốc của file.
- Nếu file không có `prefLabel`, dùng tên file làm nhãn tạm và ghi cảnh báo.

### Chọn nguồn

```bash
python skos_pipeline.py --term "artificial intelligence" --source wikidata
python skos_pipeline.py --term "artificial intelligence" --source dbpedia
python skos_pipeline.py --term "artificial intelligence" --source local --local-file ./ontology/my-skos.ttl
```

Hỗ trợ nhiều nguồn theo thứ tự ưu tiên:

```bash
--source local,wikidata,dbpedia
```

Pipeline thử từng nguồn theo thứ tự. Nguồn đầu tiên resolve được sẽ được dùng để lấy graph chính. Các nguồn sau chỉ dùng để bổ sung nhãn hoặc quan hệ còn thiếu.

### Quy tắc hợp nhất

- `prefLabel`: ưu tiên nguồn đứng trước trong danh sách.
- `altLabel`: hợp nhất, loại trùng.
- `definition`: ưu tiên nguồn local, sau đó Wikidata, sau đó DBpedia.
- `broader` / `narrower` / `related`: hợp nhất theo URI, loại trùng.
- Mỗi node giữ trường `source` để truy vết.
- Nếu hai nguồn mâu thuẫn về quan hệ cha, ghi cảnh báo `C-01` vào báo cáo, không tự chọn.

## A.2. Cấu hình nguồn trong file

Có thể dùng file cấu hình thay vì truyền toàn bộ qua CLI:

```yaml
# skos.config.yaml
sources:
  - name: local
    file: ./ontology/my-skos.ttl
    priority: 1
  - name: wikidata
    priority: 2
  - name: dbpedia
    priority: 3

output:
  jsonld_dir: _generated/skos/graphs
  report_dir: _generated/skos/reports
  patch_dir: _generated/skos/patches

limits:
  depth: 1
  max_concepts: 50
```

Chạy:

```bash
python skos_pipeline.py --term "artificial intelligence" --config skos.config.yaml
```

CLI được ưu tiên hơn file cấu hình nếu cả hai cùng cung cấp một giá trị.

## A.3. Tùy chỉnh vị trí JSON-LD đầu ra

Thêm các tham số:

| Tham số | Mặc định | Mô tả |
|---|---|---|
| `--jsonld-dir` | `_generated/skos/graphs` | Thư mục chứa file JSON-LD |
| `--report-dir` | `_generated/skos/reports` | Thư mục báo cáo |
| `--patch-dir` | `_generated/skos/patches` | Thư mục đề xuất bản vá |
| `--index-file` | `_generated/skos/index.json` | File index tổng |

### Quy tắc đường dẫn

- Đường dẫn tuyệt đối được dùng nguyên trạng.
- Đường dẫn tương đối được tính từ thư mục làm việc hiện tại.
- Nếu có `--vault`, đường dẫn tương đối được tính từ gốc vault.
- Thư mục được tạo tự động nếu chưa tồn tại.
- Không ghi file ngoài các thư mục đã cấu hình.

### Ví dụ

Xuất vào thư mục riêng để gitignore:

```bash
python skos_pipeline.py \
  --term "artificial intelligence" \
  --vault ./MyVault \
  --jsonld-dir _generated/skos/graphs \
  --report-dir _generated/skos/reports
```

Xuất ra ngoài vault:

```bash
python skos_pipeline.py \
  --term "artificial intelligence" \
  --jsonld-dir ~/Documents/skos-output/graphs
```

### Mẫu `.gitignore`

```gitignore
# SKOS pipeline generated artifacts
_generated/
.skos-cache/
*.jsonld
```

Chỉ nên ignore thư mục sinh tự động, không ignore ontology nguồn:

```gitignore
_generated/
.skos-cache/
```

Giữ các file sau trong Git:

```text
ontology/my-skos.ttl
skos.config.yaml
scripts/skos_pipeline.py
```

### Kiểm tra trạng thái gitignore

Thêm tùy chọn:

```bash
--check-gitignore
```

Khi bật, script kiểm tra xem `--jsonld-dir` có bị Git theo dõi hay không. Nếu có, in cảnh báo:

```text
CẢNH BÁO: _generated/skos/graphs đang được Git theo dõi.
Thêm "_generated/" vào .gitignore hoặc dùng --jsonld-dir ngoài vault.
```

Script không tự sửa `.gitignore`.

## A.4. Cập nhật mô hình dữ liệu

Mỗi node bổ sung:

```json
{
  "@id": "wd:Q11660",
  "source": ["wikidata", "local"],
  "retrieved_at": "2026-12-12T09:48:00+07:00",
  "source_url": "https://www.wikidata.org/wiki/Q11660"
}
```

Quy tắc:

- `source` là mảng nếu node được hợp nhất từ nhiều nguồn.
- `retrieved_at` chỉ có khi có gọi mạng.
- `source_url` trỏ đến trang gốc của khái niệm.

## A.5. Cập nhật CLI

```text
--source TEXT            Danh sách nguồn, cách nhau bằng dấu phẩy
--local-file PATH        File SKOS local cho adapter local
--config PATH            File cấu hình YAML
--jsonld-dir PATH        Thư mục xuất JSON-LD
--report-dir PATH        Thư mục xuất báo cáo
--patch-dir PATH         Thư mục xuất đề xuất bản vá
--index-file PATH        Đường dẫn file index
--check-gitignore        Cảnh báo nếu thư mục output bị Git theo dõi
```

## A.6. Cập nhật tiêu chí nghiệm thu

Bổ sung:

- Chạy với `--source dbpedia` tạo được JSON-LD hợp lệ.
- Chạy với `--source local --local-file` đọc được file Turtle.
- Chạy với `--source local,wikidata` hợp nhất được nhãn từ hai nguồn.
- `--jsonld-dir` tạo đúng thư mục và ghi file đúng vị trí.
- Đường dẫn tương đối được tính từ gốc vault khi có `--vault`.
- `--check-gitignore` cảnh báo đúng khi thư mục output nằm trong Git.
- Không tạo file ngoài các thư mục đã cấu hình.

## A.7. Cập nhật rủi ro

| Rủi ro | Biện pháp |
|---|---|
| DBpedia chậm hoặc timeout | Cache riêng theo nguồn, fallback sang Wikidata |
| Xung đột URI giữa các nguồn | Giữ URI gốc, hợp nhất theo `skos:exactMatch` nếu có |
| Nhãn local khác nhãn Wikidata | Ưu tiên local, ghi cảnh báo |
| Output vô tình bị commit | `--check-gitignore` và mẫu `.gitignore` |
| File JSON-LD quá lớn | Giới hạn `--limit`, chia theo domain |
