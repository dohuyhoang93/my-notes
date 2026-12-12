# Bước 3 — Đặc tả kỹ thuật (SPEC) cho kiến trúc hợp nhất

**Phiên bản:** 0.1 (đề xuất)
**Thay thế:** không. Đây là đặc tả bổ sung, dùng chung với `../03_dac_ta_v2.md`.
**Mã tham chiếu:** `DR-xx`, `FR-xx`, `NFR-xx`, `CON-xx`, `OPS-xx` → `01_req.md`; `M-xx` → `02_sfmeca.md`; `V-xx` → mục 10 của tài liệu này.

---

## 1. Mục tiêu, phạm vi, nguyên tắc

### 1.1 Mục tiêu

1. Đọc vault theo schema native (`@type`, `skos:*`) và schema legacy (`type: concept`, `prefLabel`) trong cùng một mô hình chuẩn hoá.
2. Kiểm tra vault bằng bộ quy tắc V-xx, xuất báo cáo và bản vá theo dòng.
3. Xuất tri thức vault thành JSON-LD/Turtle **hợp lệ**, có IRI ổn định, scheme, collection và provenance.
4. Đối chiếu với graph ngoài ở mức đề xuất, không ghi đè phân cấp nội bộ.

### 1.2 Nguyên tắc bất biến

- **Vault là nguồn sự thật.** Export là dẫn xuất một chiều; không ghi ngược từ export vào note. (CON-07)
- **Mặc định chỉ đọc.** Chỉ `--apply` + `--approve` mới sửa note. (CON-03)
- **Không đoán.** Link không phân giải, IRI trùng, `@context` sai → dừng hoặc báo lỗi, không tự sửa. (M-03, M-05, M-21)
- **Không đụng vùng chỉ đọc.** `_source/`, `Clippings/`, `_support/`, `.obsidian/`, `.git/`, `.trash/` bị chặn cứng. (CON-01)
- **Lặp lại được.** Cùng vault + cùng cấu hình → export giống từng byte. (NFR-01)

### 1.3 Ngoài phạm vi

- Không đánh giá đúng/sai khái niệm.
- Không tự động ánh xạ toàn bộ 53 khái niệm sang Wikidata; chỉ đề xuất.
- Không hỗ trợ SKOS-XL (nhãn như resource).
- Không thay đổi giao diện Obsidian hay plugin.

---

## 2. Kiến trúc và luồng dữ liệu

```
Vault (*.md)
   │
   ├─ scan_vault() ──► NoteIndex (name/path/alias, sha256)
   │
   ├─ adapter.classify() ──► Concept | Collection | Document | Skip
   │        │
   │        ├─ concept  ──► ConceptModel (id, labels, definition, relations, scheme, status)
   │        ├─ collection ─► CollectionModel (ordered members)
   │        └─ document ──► DocumentModel (about/mentions)
   │
   ├─ validator (V-xx) ──► findings + patches ──► reports/, patches/
   │
   ├─ exporter ──► JSON-LD / Turtle (concepts, schemes, collections, documents, archive)
   │
   └─ aligner (tùy chọn) ──► Info patches (exactMatch, altLabel, broader)
```

Module mới:

| Module | Trách nhiệm | Tái sử dụng |
|---|---|---|
| `skospipe/vault_model.py` | Dataclass `ConceptModel`, `CollectionModel`, `DocumentModel` | mới |
| `skospipe/adapter.py` | Phân loại note, chuẩn hoá native/legacy, ánh xạ trường | mới |
| `skospipe/iri.py` | Mint IRI, kiểm duy nhất, registry scheme | mới |
| `skospipe/vault_exporter.py` | Dựng graph từ `ConceptModel`, xuất JSON-LD/Turtle | dùng `exporter.py` (context, roundtrip) |
| `skospipe/aligner.py` | Ghép graph ngoài, sinh đề xuất Info | dùng `resolver.py`, `schema_mapper.py` |
| `skospipe/frontmatter.py` | Thêm op `set_mapping_value` cho migration `@context` | mở rộng |
| `skospipe/vault_checker.py` | Thêm V-20…V-30, dùng `adapter.classify` | mở rộng |

---

## 3. Mô hình dữ liệu vault-native

### 3.1 Ánh xạ trường

| Trường vault | Điều kiện | JSON-LD | Quy tắc |
|---|---|---|---|
| `@type` | mọi note | `@type` | Giữ `schema:*`; thêm `skos:Concept` cho concept; chuẩn hoá về mảng, sắp xếp |
| `identifier` | concept / collection / document | `@id` | `urn:hoangvault:<kind>:<identifier>`, `kind` ∈ {`concept`, `collection`, `doc`} |
| `name` | mọi note | `schema:name` | Giữ nguyên |
| `skos:prefLabel` | concept | `skos:prefLabel` | `{"@value": ..., "@language": <inLanguage>}`; đúng 1 nhãn/ngôn ngữ |
| `skos:altLabel[]` | concept | `skos:altLabel` | Mỗi mục một literal; tag ngôn ngữ theo 3.2 |
| `skos:definition` | concept | `skos:definition` | Literal có `@language` |
| `skos:inScheme` | concept | `skos:inScheme` | `{"@id": schemeIRI}` qua registry |
| `skos:broader[]` | concept | `skos:broader` | `{"@id": conceptIRI}`; phân giải wikilink |
| `skos:narrower[]` | concept | `skos:narrower` | Như trên; export tự bổ sung cạnh nghịch đảo nếu thiếu |
| `skos:related[]` | concept | `skos:related` | Như trên; kiểm đối xứng và S27 |
| `creativeWorkStatus` | concept | `schema:creativeWorkStatus` (+ `prov:invalidatedAtTime` nếu archived) | Literal; archived lấy thời điểm từ `dateModified` |
| `canonical` | concept | không xuất | Cờ nội bộ; dùng để chọn bản hiện hành |
| `dateCreated` | mọi note | `dct:created` | `xsd:dateTime` |
| `dateModified` | mọi note | `dct:modified` | `xsd:dateTime` |
| `inLanguage` | mọi note | `schema:inLanguage` | Literal |
| `keywords[]` | mọi note | `schema:keywords` | Nhiều literal |
| `source` | document | `dct:source` | URI nếu bắt đầu bằng `http`; ngược lại literal |
| `about[]` | document | `schema:about` | `{"@id": conceptIRI}` |
| `mentions[]` | document | `schema:mentions` | `{"@id": conceptIRI}` |
| `hasPart[]` | collection | `skos:memberList` hoặc `skos:member` | Xem mục 6 |
| `description` | collection | `schema:description` | Literal |
| `version` | mọi note | `schema:version` | Literal |
| trường khác | mọi note | — | Ghi vào `unmapped_fields` (V-26) |

### 3.2 Quy tắc gắn ngôn ngữ cho `altLabel`

1. Nếu mục có tiền tố `en:`/`vi:` → cắt tiền tố, dùng tag tương ứng.
2. Nếu mục chỉ chứa ASCII in được (không dấu Việt) → `en`.
3. Ngược lại → `vi`.
4. Nếu không chắc → dùng `inLanguage` và sinh V-28 Info.

### 3.3 `@context` chuẩn của export

```json
{
  "skos": "http://www.w3.org/2004/02/skos/core#",
  "schema": "https://schema.org/",
  "dct": "http://purl.org/dc/terms/",
  "prov": "http://www.w3.org/ns/prov#",
  "xsd": "http://www.w3.org/2001/XMLSchema#",
  "prefLabel": {"@id": "skos:prefLabel", "@container": "@language"},
  "altLabel": {"@id": "skos:altLabel", "@container": "@language"},
  "definition": {"@id": "skos:definition", "@container": "@language"},
  "broader": {"@id": "skos:broader", "@type": "@id"},
  "narrower": {"@id": "skos:narrower", "@type": "@id"},
  "related": {"@id": "skos:related", "@type": "@id"},
  "inScheme": {"@id": "skos:inScheme", "@type": "@id"},
  "exactMatch": {"@id": "skos:exactMatch", "@type": "@id"},
  "member": {"@id": "skos:member", "@type": "@id"},
  "memberList": {"@id": "skos:memberList", "@type": "@id", "@container": "@list"},
  "hasTopConcept": {"@id": "skos:hasTopConcept", "@type": "@id"},
  "topConceptOf": {"@id": "skos:topConceptOf", "@type": "@id"}
}
```

`@context` trong **note** (không phải export) cũng phải dùng đúng hai IRI trên; đây là nội dung của bản vá migration (FR-04).

---

## 4. Định danh IRI

| Loại | Mẫu | Ví dụ |
|---|---|---|
| Concept | `urn:hoangvault:concept:<identifier>` | `urn:hoangvault:concept:20261208134402` |
| Scheme | `urn:hoangvault:scheme:<scheme-id>` | `urn:hoangvault:scheme:philosophy` |
| Collection | `urn:hoangvault:collection:<identifier>` | `urn:hoangvault:collection:20261209140201` |
| Document | `urn:hoangvault:doc:<identifier>` | `urn:hoangvault:doc:20261210150000` |
| Named graph | `urn:hoangvault:graph:<name>` | `urn:hoangvault:graph:concepts` |

Quy tắc:

- `identifier` phải khớp `^[0-9]{14}$` hoặc `^[a-z0-9][a-z0-9-]{3,63}$`.
- Trùng `identifier` trong cùng loại → **chặn export** (V-29).
- Thiếu `identifier` → **chặn export** (V-22); không fallback tên file.
- `scheme-id` do registry quyết định, không sinh từ nhãn thể loại tại thời điểm export.

---

## 5. Scheme registry

Tệp mặc định: `_system/skos-pipeline/schemes.yaml`.

```yaml
version: 1
schemes:
  - {id: computer-science, label: "Computer Science", prefLabel: {en: "Computer Science", vi: "Khoa học máy tính"}}
  - {id: programming,      label: "Programming & Software Engineering", prefLabel: {en: "Programming & Software Engineering", vi: "Lập trình & Kỹ nghệ phần mềm"}}
  - {id: ai-llm,           label: "Artificial Intelligence & LLM", prefLabel: {en: "Artificial Intelligence & LLM", vi: "Trí tuệ nhân tạo & LLM"}}
  - {id: data-tools,       label: "Data Analytics & Thinking Tools", prefLabel: {en: "Data Analytics & Thinking Tools", vi: "Phân tích dữ liệu & Công cụ tư duy"}}
  - {id: automation,       label: "Industrial Automation & Lean", prefLabel: {en: "Industrial Automation & Lean", vi: "Tự động hóa công nghiệp & Lean"}}
  - {id: philosophy,       label: "Philosophy", prefLabel: {en: "Philosophy", vi: "Triết học"}}
  - {id: ontology,         label: "Ontology", prefLabel: {en: "Ontology", vi: "Bản thể học"}}
  - {id: mathematics,      label: "Mathematics", prefLabel: {en: "Mathematics", vi: "Toán học"}}
  - {id: linguistics,      label: "Linguistics", prefLabel: {en: "Linguistics", vi: "Ngôn ngữ học"}}
  - {id: thinking,         label: "Cognitive Science & Thinking", prefLabel: {en: "Cognitive Science & Thinking", vi: "Khoa học nhận thức & Tư duy"}}
  - {id: neurobiology,     label: "Neurobiology", prefLabel: {en: "Neurobiology", vi: "Sinh học thần kinh"}}
  - {id: operations,       label: "Operations & Organization", prefLabel: {en: "Operations & Organization", vi: "Vận hành & Tổ chức"}}
  - {id: governance,       label: "Corporate Governance", prefLabel: {en: "Corporate Governance", vi: "Quản trị doanh nghiệp"}}
  - {id: risk,             label: "Risk Management", prefLabel: {en: "Risk Management", vi: "Quản lý rủi ro"}}
  - {id: economics,        label: "Economics", prefLabel: {en: "Economics", vi: "Kinh tế học"}}
  - {id: marketing,        label: "Marketing", prefLabel: {en: "Marketing", vi: "Marketing"}}
  - {id: investing,        label: "Finance & Investing", prefLabel: {en: "Finance & Investing", vi: "Tài chính & Đầu tư"}}
  - {id: arts,             label: "Art & Aesthetics", prefLabel: {en: "Art & Aesthetics", vi: "Nghệ thuật & Thẩm mỹ"}}
  - {id: inbox,            label: "Inbox", prefLabel: {en: "Inbox", vi: "Chưa phân loại"}}
```

Export sinh 19 node `skos:ConceptScheme`, mỗi node có `prefLabel`, `hasTopConcept` (nếu có). Nhãn `skos:inScheme` không có trong registry → gán `inbox` và V-23 Warning.

> Ghi chú: `AGENTS.md` mục 5 ghi "17 lĩnh vực" nhưng liệt kê tới **18** (Art & Aesthetics). Registry dùng 18 + Inbox; cần sửa lại con số trong AGENTS khi cập nhật tài liệu (OPS-05).

---

## 6. Collection và MOC

- Note có `@type` chứa `schema:CollectionPage` hoặc có `hasPart` → collection.
- `identifier` bắt buộc; thiếu → V-22, bỏ qua collection.
- Thứ tự:
  1. Nếu có mục `## Đường đọc gợi ý` (hoặc tiêu đề tương đương chứa "Đường đọc"), lấy wikilink theo thứ tự xuất hiện → `skos:memberList` (RDF list).
  2. Ngược lại, dùng `hasPart` đã sắp xếp theo tên → `skos:member`, sinh Info "collection không có thứ tự đọc".
- Thành viên không phân giải được → V-27 Info; bỏ khỏi danh sách, không chặn export.
- Collection được phép trộn concept và document (`skos:member` hợp lệ); `memberList` chỉ chứa concept.

---

## 7. Lifecycle và tài liệu

### 7.1 Trạng thái

| `creativeWorkStatus` | `schema:creativeWorkStatus` | Thuộc tính thêm | Graph |
|---|---|---|---|
| `seed` | `"seed"` | — | concepts |
| `growing` | `"growing"` | — | concepts |
| `evergreen` | `"evergreen"` | — | concepts |
| `archived` | `"archived"` | `prov:invalidatedAtTime` từ `dateModified` | archive |

### 7.2 Supersedes

- Nếu note `archived` có callout `> [!warning]` chứa wikilink trong 30 dòng đầu → xuất `dct:isReplacedBy`.
- Nếu không tìm thấy → V-25 Warning; không tự suy đoán từ `related`.
- Bản thay thế (canonical) xuất `prov:wasRevisionOf` nếu có liên kết ngược rõ ràng; nếu không, bỏ qua.

### 7.3 Tài liệu Lớp 2

- Nhận diện: `@type` chứa `schema:*Article`, `schema:HowTo`, `schema:Report`, hoặc có `about`/`mentions`.
- Xuất trong named graph `urn:hoangvault:graph:documents`, chỉ khi `--documents`.
- `about`/`mentions` trỏ tới IRI concept; link không phân giải → V-05 Error, bỏ liên kết.
- Không bao giờ export `_source/`, `Clippings/`, `_support/` (kể cả khi bật `--documents`).

---

## 8. Adapter: phân loại note

Thứ tự quyết định (dừng ở kết quả đầu tiên):

```
1. Không có frontmatter            → Skip
2. @type chứa skos:Concept         → Concept
3. @type chứa schema:DefinedTerm
   và có skos:prefLabel            → Concept
4. @type chứa schema:CollectionPage
   hoặc có hasPart                 → Collection
5. @type chứa schema:*Article/HowTo/Report
   hoặc có about/mentions          → Document
6. type == "concept"               → Concept (legacy)
7. prefLabel có và không có @type  → Concept (legacy)
8. còn lại                          → Skip
```

Bất biến:

- `related` legacy **không** phải điều kiện nhận diện (chống M-20).
- **Kiểm chứng trên dữ liệu thật (2026-12-13):** áp đúng 8 bước trên cho 79 note gốc → 53 Concept, 4 Collection, 20 Document, 2 Skip (`00 - Knowledge Dashboard` không có frontmatter-controlled `@type`; `AGENTS.md` là tài liệu meta). Không note nào rơi vào nhánh legacy 6/7, tức vault đã ở trạng thái native hoàn toàn.
- `00 - Knowledge Dashboard` bị Skip **có chủ đích**: là trang dataview sống, không phải tri thức bất biến, không có `identifier`. Nếu muốn xuất, phải thêm `identifier` và `@type` trước.
- Báo cáo phải in bảng `role` cho **toàn bộ** note gốc, kể cả Skip và lý do, để audit được sự im lặng (M-01).
- `schema:DefinedTerm` đơn lẻ, thiếu `skos:prefLabel` → không phải concept; sinh V-20 Warning.
- Kết quả phân loại được ghi vào báo cáo (`role` cho từng note) để kiểm toán.

---

## 9. Exporter

### 9.1 Dựng graph

1. Duyệt `ConceptModel` đã phân loại, theo thứ tự `identifier`.
2. Sinh node concept: `@id`, `@type` (`skos:Concept` + schema types), labels, definition, relations, scheme, status, dates.
3. Sinh node scheme cho **cả 19** scheme trong registry (18 thể loại + `inbox`), kể cả scheme chưa có concept nào: node chỉ có `@id`, `@type skos:ConceptScheme`, `skos:prefLabel` (`en`/`vi`), `dct:identifier`. Làm vậy để tập scheme là hằng số theo registry, không đổi khi thêm/bớt thể loại; scheme rỗng sinh Info "scheme không có thành viên".
4. Sinh node collection từ MOC.
5. Tính `hasTopConcept`: concept không có `broader`, không archived; nếu 0 hoặc >20 → V-30.
6. Thêm cạnh nghịch đảo còn thiếu (`narrower` ↔ `broader`), **không** ghi vào note.
7. Áp dụng S27: bỏ `related` trùng `broaderTransitive`/`narrowerTransitive` trong bản export, ghi danh sách đã bỏ.
8. Kiểm `@context` và mọi IRI; nếu sai → abort (exit 6).
9. Ghi JSON-LD nguyên tử; nếu `--turtle`, nạp bằng rdflib và serialize.
10. Cập nhật `index.json` với hash của vault (tổng sha256 các note tham gia) và hash export.

### 9.2 Named graph

| Graph | Nội dung | Mặc định |
|---|---|---|
| `concepts` | concept + scheme + collection | bật |
| `documents` | tài liệu L2 | tắt (`--documents`) |
| `archive` | concept archived | bật (tách khỏi concepts) |

### 9.3 Kiểm chứng

- `rdflib` nạp lại JSON-LD; tập subject `skos:Concept` phải khớp tập IRI mong đợi.
- Mọi object của `skos:broader/narrower/related/inScheme` phải là IRI, không phải literal.
- Không có tiền tố chưa mở rộng.
- Roundtrip Turtle (nếu bật) phải giữ nguyên số triple.

---

## 10. Bộ quy tắc kiểm tra

| Mã | Mức | Áp dụng | Điều kiện | Chặn export | Vá được |
|---|---|---|---|---|---|
| V-00 | Error | mọi note | Không đọc/parse được frontmatter | Có | Không |
| V-01 | Error | concept | Thiếu `skos:prefLabel` | Có | Có (lấy `name`) |
| V-02 | Error | concept | `skos:prefLabel` rỗng | Có | Có |
| V-03 | Warning | concept | Trùng `prefLabel` cùng ngôn ngữ | Không | Không |
| V-04 | Info | note | Có `prefLabel`/`broader` nhưng thiếu `@type`/`type` (legacy); đã nhận là concept, chỉ khuyến nghị chuẩn hoá | Không | Không (mặc định) |
| V-05 | Error | concept/document | Wikilink quan hệ không phân giải | Cạnh đó | Có (nếu gần đúng ≥0.85) |
| V-06 | Info | concept | `broader` không có trong graph ngoài | Không | Không |
| V-07 | Error | concept | Vòng lặp `broader` | Có | Không |
| V-08 | Warning | concept | Cùng đích trong `broader` và `narrower` | Không | Không |
| V-09 | Warning | concept | `related` không đối xứng | Không | Có (thêm chiều ngược) |
| V-10 | Warning | concept | `related` trùng quan hệ phân cấp | Không | Có (bỏ) |
| V-11 | Warning | concept | `schema_type` lạ (legacy) | Không | Không |
| V-12 | Warning | concept | Wikilink sai dạng/lồng | Không | Có |
| V-13 | Info | concept | Graph ngoài có `altLabel` mà note chưa có | Không | Có (Info) |
| V-14 | Info | concept | Mồ côi (không inbound, không broader) | Không | Không |
| V-15 | Info | concept | Graph ngoài có quan hệ mà note chưa khai báo | Không | Có (Info) |
| V-16 | Error | concept | Sai kiểu dữ liệu (No/Yes/số thành chuỗi) | Có | Không |
| V-20 | Warning | note | Có `skos:*` nhưng `@type` thiếu `skos:Concept` | Không | Có (thêm type) |
| V-21 | Warning | mọi note | `@context` thiếu hoặc khai báo prefix sai (note-level) | Không | Có (migration) |
| V-22 | Error | concept/collection/document | Thiếu hoặc trùng `identifier` | Có | Không |
| V-23 | Warning | concept | `skos:inScheme` không có trong registry | Không | Có (map `inbox`) |
| V-24 | Warning | concept | Thiếu `skos:definition` với `growing`/`evergreen` | Không | Không |
| V-25 | Warning | concept | `archived` không có bản thay thế | Không | Không |
| V-26 | Info | mọi note | Trường frontmatter chưa được map | Không | Không |
| V-27 | Info | collection | Thành viên MOC không phân giải/mixed type | Không | Không |
| V-28 | Info | concept | Ngôn ngữ nhãn phải suy đoán | Không | Không |
| V-29 | Error | concept | Trùng IRI | Có | Không |
| V-30 | Warning | graph | 0 hoặc >20 top concept | Không | Không |

Thứ tự chạy: V-00 → V-21/V-22/V-29 → V-01/V-02/V-20 → V-05/V-07/V-12 → V-03/V-08/V-09/V-10 → V-24/V-25 → V-23/V-30 → V-06/V-13/V-15/V-14 → V-26/V-27/V-28.

---

## 11. Patcher

Giữ nguyên cơ chế hiện có (`frontmatter.py`, `patcher.py`) và bổ sung:

1. **Deny list cứng** cho `_source`, `Clippings`, `_support`, `.obsidian`, `.git`, `.trash`; không phụ thuộc config (CON-01).
2. **`set_mapping_value`**: thao tác mới cho `@context`:
   ```json
   {"op": "set_mapping_value", "field": "@context", "key": "skos",
    "value": "http://www.w3.org/2004/02/skos/core#"}
   ```
   Chỉ dùng cho `--migrate-context`; sau khi vá phải parse YAML và kiểm JSON-LD.
3. **Bỏ `--approve all`**; thay bằng `--approve-all --yes` (CON-03, M-36). `--approve-all` không có `--yes` → từ chối.
4. **In tổng kết trước khi ghi**: số note, số bản vá, danh sách mã; ghi sau khi xác nhận.
5. **Idempotent**: áp dụng lại cùng bộ ops không đổi nội dung.

---

## 12. Aligner

- Nguồn: `--align --source wikidata,dbpedia` (dùng `resolver.py`/`sources/` sẵn có).
- Ghép: `concept_id`/`exactMatch` trước; nhãn chỉ khi duy nhất và kiểu tương thích.
- Đề xuất:
  - `skos:exactMatch` (Info) khi tin cậy ≥ 0.9 và kiểu khớp.
  - `skos:altLabel` (Info), tối đa 5 mục/khái niệm.
  - `skos:broader` khác biệt (Info), không bao giờ xoá.
- Mọi bản vá align có trường `evidence` (nguồn, nhãn, QID, điểm tin cậy).
- Không tự áp dụng; `--align-strict` chỉ đổi mức Info → Warning, không đổi quyền ghi.

---

## 13. Giao diện dòng lệnh

### 13.1 Cờ mới

| Cờ | Mặc định | Mô tả |
|---|---|---|
| `--export-vault` | tắt | Xuất graph từ vault |
| `--iri-base URN` | `urn:hoangvault` | Tiền tố IRI |
| `--scheme-registry PATH` | `_system/skos-pipeline/schemes.yaml` | Registry scheme |
| `--include-sources` | tắt | Cho phép export `_source/` và `Clippings/`; `_support/` luôn cấm |
| `--documents` | tắt | Xuất graph tài liệu L2 |
| `--check-export PATH` | — | So hash export đã có với bản tái sinh |
| `--migrate-context` | tắt | Sinh bản vá sửa `@context` |
| `--align` | tắt | Bật đối chiếu nguồn ngoài |
| `--approve-all` | tắt | Duyệt toàn bộ; bắt buộc kèm `--yes` |
| `--yes` | tắt | Xác nhận không hỏi lại |

### 13.2 Cờ cũ giữ nguyên

`--term`, `--id`, `--graph`, `--lang`, `--depth`, `--limit`, `--source`, `--local-file`, `--broader-props`, `--config`, `--vault`, `--apply`, `--approve`, `--report-only`, `--fail-on`, `--schema-vocab`, `--out`, `--jsonld-dir`, `--report-dir`, `--patch-dir`, `--index-file`, `--turtle`, `--cache`, `--cache-ttl-days`, `--refresh`, `--offline`, `--non-interactive`, `--check-gitignore`, `--log-level`.

`--dry-run` giữ để tương thích nhưng **không còn là cờ rỗng**: đồng nghĩa "không `--apply`", có in diff.

---

## 14. Cấu hình

```yaml
iri_base: urn:hoangvault
scheme_registry: _system/skos-pipeline/schemes.yaml

export:
  out: ../skos-export          # ngoài vault, hoặc _generated/skos (đã gitignore)
  roots: ["."]                 # chỉ note ở gốc vault
  include_sources: false
  documents: false

exclude: [_source, Clippings, _support, _system, .obsidian, .trash]
limits:
  top_concepts_max: 20
  alt_labels_max: 5
```

Thứ tự ưu tiên: CLI > file cấu hình > mặc định.

---

## 15. Mã thoát

| Mã | Ý nghĩa |
|--:|---|
| 0 | Thành công |
| 1 | Có phát hiện đạt `--fail-on` |
| 2 | Không tìm thấy khái niệm ngoài |
| 3 | Lỗi mạng, không có cache |
| 4 | Nhiều ứng viên ngoài, cần `--id` |
| 5 | `--apply`: có bản vá bị bỏ qua/thất bại |
| 6 | Export không hợp lệ (context/IRI/trùng id) |
| 64 | Tham số/cấu hình sai |
| 65 | Dữ liệu vào sai (vault không tồn tại, file hỏng) |
| 70 | Lỗi nội bộ |

---

## 16. Tiêu chí nghiệm thu

| Mã | Tiêu chí | Cách kiểm |
|---|---|---|
| AC-01 | Adapter nhận đúng **53** concept trên vault hiện tại và **0** trong 6 tài liệu L2 từng bị nhận nhầm | Test hồi quy trên vault thật |
| AC-02 | Sau migration, `@context` của mọi note dùng `http://www.w3.org/2004/02/skos/core#` và `https://schema.org/` | Quét toàn vault |
| AC-03 | Export nạp được bằng rdflib; mọi object của `skos:broader` là IRI | IT-EXPORT-IRI |
| AC-04 | Export có **19** scheme (18 + Inbox) và **4** collection | Đếm node |
| AC-05 | Export không chứa bất kỳ đường dẫn nào từ `_source/`, `Clippings/`, `_support/` | UT-EXPORT-SCOPE |
| AC-06 | Không có bản vá nào cho 6 tài liệu L2 | UT-CONCEPT-DETECT |
| AC-07 | `--apply` từ chối mọi bản vá vào vùng chỉ đọc | UT-PATCH-DENY |
| AC-08 | Hai lần export liên tiếp cho file giống từng byte | UT-DETERMINISM |
| AC-09 | `--check-export` fail khi vault đổi, pass khi export mới | IT-EXPORT-DRIFT |
| AC-10 | 28 chế độ lỗi bắt buộc trong SFMECA đều có test tương ứng | Đối chiếu tên test |
| AC-11 | `--approve-all` không có `--yes` bị từ chối | UT-APPROVE-ALL |
| AC-12 | Sau migration, vault vẫn **0 wikilink gãy** | Audit hiện có |
| AC-13 | 1.000 note quét + kiểm < 10 giây | PT-1000 |

---

## 17. Kế hoạch kiểm thử

| Nhóm | Nội dung | Liên quan |
|---|---|---|
| UT-ADAPTER-* | Phân loại native/legacy/collection/document/skip | M-01, M-20 |
| UT-CONTEXT-* | Kiểm prefix, migration từng note | M-02, M-38 |
| UT-IRI-* | Mint, trùng, thiếu, rename | M-03, M-04, M-26, M-27 |
| UT-LINK-* | Tên/đường dẫn/alias, parity với Obsidian | M-05, M-06 |
| UT-SCHEME-* | Registry, nhãn lạ, ổn định IRI | M-07, M-08 |
| UT-TOP-* | 0/1/nhiều top concept | M-09 |
| UT-COLLECTION-* | Thứ tự đọc, mixed type | M-10, M-11 |
| UT-STATUS-* | Bốn trạng thái, archive graph, supersedes | M-12, M-13 |
| UT-EXPORT-SCOPE | Allowlist thư mục, `_support` luôn cấm | M-14 |
| UT-PATCH-* | Touched-field, CRLF/BOM, hash, deny | M-19, M-21, M-22, M-23 |
| UT-ALIGN-* | Tin cậy, không xoá, altLabel cap, dedupe | M-16, M-17, M-18, M-39 |
| UT-UNMAPPED / UT-LABEL-* | Trường lạ, ngôn ngữ nhãn | M-29, M-31 |
| IT-VAULT-NATIVE | Chạy toàn vault, đếm 53 concept | AC-01 |
| IT-EXPORT-IRI / DRIFT | rdflib roundtrip, hash drift | AC-03, AC-09 |
| PT-1000 / PT-5000 | Hiệu năng | NFR-02 |
| PT-DOCS | Link và ví dụ trong tài liệu còn đúng | M-40 |

---

## 18. Lộ trình triển khai và rollback

| Giai đoạn | Việc | Cổng kiểm | Rollback |
|---|---|---|---|
| 0 | Adapter + phân loại + test, chưa ghi | AC-01, AC-06 | Không có thay đổi vault |
| 1 | Validator read-only + CI `--fail-on error` | AC-10, AC-13 | Tắt job CI |
| 2 | `--migrate-context` + audit identifier + registry scheme, vá từng note | AC-02, AC-04, AC-12 | `git revert` từng commit |
| 3 | `--export-vault` + `--check-export` | AC-03, AC-05, AC-08, AC-09 | Xoá export, tái sinh |
| 4 | Collection, documents, lifecycle, aligner | AC-04, AC-05 | Tắt cờ `--documents`/`--align` |

Nguyên tắc: mỗi giai đoạn là một commit riêng; không gộp migration với thay đổi nội dung.

---

## 19. Giới hạn đã biết

- Chưa chạy qSKOS/SKOS test suite; "hợp lệ" hiện là mức cú pháp + IRI + một phần điều kiện nhất quán.
- **Note không phải RDF độc lập:** `skos:broader/narrower/related` trong note vẫn là wikilink (chuỗi). Chỉ **export** mới là SKOS hợp lệ; note là cú pháp tác giả "có hình dạng SKOS". Vì vậy V-21 chỉ là Warning, không chặn export.
- Không hỗ trợ SKOS-XL.
- `skos:notation` chưa dùng; có thể lấy `identifier` ở bản sau.
- `dct:isReplacedBy` suy ra từ callout, có thể bỏ sót nếu note viết khác chuẩn.
- `schema:DefinedTerm` + `skos:Concept` cùng tồn tại là hợp lệ, nhưng một số công cụ chỉ hiểu một trong hai.
- `AGENTS.md` đang ghi "17 lĩnh vực" trong khi liệt kê 18; registry dùng 18 + Inbox.
- `AGENTS.md` §3.2 liệt kê 18 tài liệu Lớp 2, nhưng đo thực tế có **20** note rơi vào nhánh Document (`Cách ghi chú bằng Obsidian`, `spec_skos_schema_pipeline`). Bảng §3.2 cần bổ sung hoặc hai note kia cần chuẩn hoá `@type`; quyết định thuộc OPS-05.
- 10/18 thể loại đang được dùng; export vẫn sinh đủ 19 scheme, nên 8 scheme sẽ rỗng và sinh Info.
- Chưa có vault 5.000 note để kiểm hiệu năng thật.

---

## 20. Truy vết REQ → SPEC → SFMECA

| REQ | SPEC | SFMECA |
|---|---|---|
| DR-01, DR-02 | 3.1, 8 | M-01, M-20 |
| DR-03, DR-04 | 4 | M-03, M-04, M-26, M-27 |
| DR-05, DR-06 | 3.1, 3.2, 10 | M-29, M-30 |
| DR-07 | 3.1, 9.1 | M-05, M-06 |
| DR-08, DR-09 | 5, 9.1 | M-07, M-08, M-09 |
| DR-10 | 6 | M-10, M-11 |
| DR-11, DR-12 | 7 | M-12, M-13, M-14 |
| DR-13, DR-14 | 3.1, 7.3, 13 | M-31, M-14 |
| FR-01, FR-02 | 9, 10 | M-02 |
| FR-03, FR-08 | 11 | M-19, M-21, M-22, M-23, M-36 |
| FR-04 | 11, 13 | M-02, M-38 |
| FR-05 | 12 | M-16, M-17, M-18, M-39 |
| FR-06 | 9.1, 13 | M-24, M-25 |
| FR-07 | 9, 10 | M-31 |
| NFR-01…NFR-08 | 9, 11, 15 | M-25, M-32, M-33, M-34 |
| CON-01…CON-07 | 1.2, 11 | M-14, M-19, M-36 |
| OPS-01…OPS-05 | 16, 17, 18 | M-40 |
