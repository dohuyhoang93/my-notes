# AGENTS.md — Hướng dẫn cho AI LLM làm việc với Obsidian Vault (Bộ não thứ hai)

> **Vault:** `D:\Vault\hoang's vault\`
> **Cập nhật lần cuối:** 2026-12-09 (bản 2.1 — đổi tên note Tư duy hệ thống, chuyển `Định lý bất toàn - Godel` sang Lớp 1)
> **Ngôn ngữ:** Tiếng Việt. Ghi chú có thể song ngữ Việt–Anh; giữ nguyên ngôn ngữ gốc của nội dung.
> **Trạng thái file này:** tài liệu meta, không có frontmatter, không nằm trong đồ thị tri thức.

---

## 1. Mục đích

Khi AI làm việc với vault này, nó phải:

1. **Đọc** đúng: frontmatter (Schema.org + SKOS), thân bài, wikilink, block-ID trích dẫn.
2. **Truy xuất** theo nhiều chiều: khái niệm, lĩnh vực (`genre`), loại thực thể (`@type`), trạng thái, nguồn, ngày.
3. **Định tuyến** xuyên ghi chú: từ khái niệm → tài liệu nhắc tới nó → nguồn gốc → khoảng trống. Trả về **đường đi có nhãn cạnh**, không phải danh sách file rời rạc.
4. **Duy trì** đồ thị: mọi note mới phải neo vào ít nhất một khái niệm Lớp 1 hoặc một MOC.
5. **Không phá** dữ liệu cũ: không xoá nội dung, không đổi tên file tuỳ tiện, không sửa `.obsidian/`.

---

## 2. Hồ sơ vault (hiện trạng)

| Thành phần | Đường dẫn | Vai trò | Quy tắc |
|---|---|---|---|
| Ghi chú Lớp 1 + Lớp 2 + MOC | root `*.md` | Nội dung đang sống, được sửa | Nơi AI **được phép** ghi |
| Bản gốc nguồn | `_source/` | Nguyên văn bài báo/clipping/PDF, gần như bất biến | **Chỉ đọc**; không sửa, không định dạng lại |
| Web clipping | `Clippings/` | Clipping song ngữ có block-ID `^blk-...` để trích dẫn | **Chỉ đọc** |
| Tài liệu phụ trợ | `_support/` | Transcript, HTML, chữ ký email | **Chỉ đọc** |
| Hệ thống mẫu | `_system/templates/` | Template + script Templater | Sửa khi **thay đổi quy chuẩn**, không sửa khi tạo note |
| Cấu hình ứng dụng | `.obsidian/` | Plugin: templater, dataview, editing-toolbar, regex-replace | **Không sửa** trừ khi được yêu cầu rõ ràng |
| Lịch sử phiên bản | `.git/` | Repo git, remote `origin`/`github` | Không commit/push nếu người dùng không yêu cầu |

**Quy mô hiện tại:** 56 file `.md`, chia thành: 15 note khái niệm, 7 tài liệu Lớp 2, 3 MOC, 1 dashboard, 11 note legacy (chờ chuyển đổi), 12 bản gốc trong `_source/`, 1 clipping, 5 template, 1 note trong `_support/`.

---

## 3. Kiến trúc hai lớp + lớp điều hướng

### 3.1. Lớp 1 — Khái niệm (`schema:DefinedTerm` + `skos:Concept`)

Nút neo của đồ thị. Mỗi khái niệm là một file ở root, frontmatter theo `_system/templates/schema-skos-concept.md`.

**15 khái niệm hiện có và quan hệ cha–con:**

```
PHILOSOPHY
└── Triết học
    ├── Bản thể học
    │   └── Đồ thị tri thức        [inScheme: Computer Science]
    └── Nhận thức luận

MATHEMATICS
├── Logic toán học
│   ├── Hệ tiên đề hình thức
│   │   └── Số học Peano
│   └── Định lý bất toàn - Godel   (name: Định lý bất toàn Gödel)
└── Hệ thống hình thức

ARTIFICIAL INTELLIGENCE & LLM
└── Trí tuệ nhân tạo
    └── Mô hình ngôn ngữ lớn
Rủi ro ảo giác AI                  [inScheme: Risk Management]
    ⇢ Mô hình ngôn ngữ lớn

NEUROBIOLOGY
└── Sinh học thần kinh
    ⇢ Trí tuệ nhân tạo, Mô hình ngôn ngữ lớn

DATA ANALYTICS & THINKING TOOLS
└── Tư duy hệ thống
    └── Động lực học hệ thống
        ⇢ 12 điểm đòn bẩy của Donella Meadows
```
`⇢` = `skos:related`.

### 3.2. Lớp 2 — Tài liệu và tri thức ứng dụng (`schema:*Article`, `schema:HowTo`)

| Ghi chú | `@type` | `genre` | Trạng thái |
|---|---|---|---|
| Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS | ScholarlyArticle | Artificial Intelligence & LLM | evergreen |
| Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder | AnalysisNewsArticle | Artificial Intelligence & LLM | growing |
| Cách khai thác bộ từ vựng Schema.org hiệu quả | HowTo | Data Analytics & Thinking Tools | seed |
| Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa | AnalysisNewsArticle | Risk Management | seed |
| Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa | HowTo | Industrial Automation & Lean | seed |
| Tư duy hệ thống và Động lực học hệ thống | TechArticle | Data Analytics & Thinking Tools | growing |
| 12 điểm đòn bẩy của Donella Meadows | TechArticle | Data Analytics & Thinking Tools | growing |

### 3.3. Lớp điều hướng — MOC (`schema:CollectionPage`)

| MOC | Phủ cụm | `hasPart` |
|---|---|---|
| `MOC - AI và Bản thể học.md` | AI, LLM, agent, ontology, knowledge graph, GraphRAG | 12 note |
| `MOC - SDD và Điều phối tác nhân.md` | Spec-Driven Development (4 phiên bản) + LangGraph | 5 note |
| `MOC - Tự động hóa và Lean.md` | Lean, PFMECA/APN, trình tự lắp ráp | 5 note |
| `00 - Knowledge Dashboard.md` | Toàn vault (dataview + dataviewjs) | — |

**Quy ước MOC:** dùng `@type: schema:CollectionPage`, liệt kê thành viên trong `hasPart` bằng wikilink, có mục *"Khoảng trống cần lấp"* dạng checkbox. Dashboard **loại trừ** CollectionPage khỏi thống kê để tránh nhiễu số liệu.

### 3.4. Note legacy (chưa chuyển đổi)

Frontmatter cũ dạng `type` / `domain` / `cluster` / `status` / `tags`, **không** có `@type`/`skos:*`. Gồm: `Cách ghi chú bằng Obsidian`, `PFMECA - RPN - APN`, `Trình tự lắp ráp - sản xuất tự động`, 2 note Brandon Sanderson, 4 file SDD, `Sử dụng LangGraph để điều phối các tác nhân`, `_support/Signature`.

> **Quy tắc:** đọc được bình thường; **không** chuyển đổi hàng loạt khi chưa được yêu cầu. Khi chuyển thì chuyển trọn vẹn (bỏ hẳn key legacy, không để frontmatter lai).

---

## 4. Schema frontmatter

### 4.1. Lớp 1 — Khái niệm

```yaml
---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "YYYYMMDDHHmmss"
name: "Tên khái niệm"
skos:prefLabel: "Tên khái niệm"
skos:altLabel:
  - "Tên tiếng Anh"
skos:definition: "Định nghĩa 1–2 câu, chính xác, không lan man."
skos:inScheme: "Philosophy"      # một trong 17 lĩnh vực (mục 5)
skos:broader: []                 # khái niệm cha
skos:narrower: []                # khái niệm con
skos:related: []                 # liên kết ngang
dateCreated: "2026-12-09T14:00:00+07:00"
dateModified: "2026-12-09T14:00:00+07:00"
inLanguage: "vi"
keywords:
  - ontology
creativeWorkStatus: "growing"    # seed | growing | evergreen | archived
---
```

### 4.2. Lớp 2 — Tài liệu

```yaml
---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type": "schema:TechArticle"    # TechArticle | ScholarlyArticle | HowTo | AnalysisNewsArticle | Report | Article
identifier: "YYYYMMDDHHmmss"
name: "Tiêu đề"
alternateName: []
genre: "Artificial Intelligence & LLM"
about: ["Khái niệm chính"]       # chuỗi, khớp `name` của note Lớp 1
isPartOf: []
mentions: ["[[Khái niệm]]"]      # wikilink tới note Lớp 1
dateCreated: "2026-12-09T14:00:00+07:00"
dateModified: "2026-12-09T14:00:00+07:00"
inLanguage: "vi"
keywords: []
source: "https://..."            # nếu có nguồn gốc (tuỳ chọn)
creativeWorkStatus: "growing"
---
```

### 4.3. Trường bổ sung (đã dùng trong vault, cần biết)

| Trường | Dùng ở | Ý nghĩa |
|---|---|---|
| `canonical: true` | SDD v3, Brandon Sanderson (bản dài) | Đánh dấu bản duy nhất còn hiệu lực trong một cụm trùng lặp |
| `version` | các file SDD | Số phiên bản tài liệu quy trình |
| `related` | note legacy | Tương đương `skos:related` / `mentions` nhưng là wikilink đơn |
| `description` | MOC, dashboard | Tóm tắt 1–2 câu cho `CollectionPage` |
| `hasPart` | MOC | Danh sách thành viên của MOC |

### 4.4. Vòng đời trạng thái

| `creativeWorkStatus` | Nghĩa | Hành vi của AI |
|---|---|---|
| `seed` | Ý tưởng thô, chưa kiểm chứng | Được phép mở rộng, gắn câu hỏi mở |
| `growing` | Đang phát triển, đã có cấu trúc | Bổ sung, sửa, liên kết thêm |
| `evergreen` | Tri thức ổn định, đã kiểm chứng | Chỉ sửa khi có bằng chứng mới; cẩn trọng |
| `archived` | Bị thay thế nhưng còn giá trị truy vết | **Chỉ đọc.** Không thêm nội dung, không "cải thiện" |

**Quy ước superseded:** note bị thay thế phải (a) đổi `status: archived`, (b) có callout `> [!warning]` ngay dưới frontmatter nói rõ *bị thay thế bởi note nào*, (c) trỏ `related` tới bản thay thế. Bản thay thế đánh dấu `canonical: true`.

Đã áp dụng cho: `Spec-Driven Development` (v1), `Guide v2`, `RFC` → thay bằng `Guide v3`; `Brandon Sanderson - Luật Phép thuật...` → thay bằng bản đầy đủ.

---

## 5. 17 lĩnh vực chuẩn (`genre` / `skos:inScheme`)

1. Computer Science — `cs`
2. Programming & Software Engineering — `programming`
3. Artificial Intelligence & LLM — `ai-llm`
4. Data Analytics & Thinking Tools — `data-tools`
5. Industrial Automation & Lean — `automation`
6. Philosophy — `philosophy`
7. Ontology — `ontology`
8. Mathematics — `math`
9. Linguistics — `linguistics`
10. Cognitive Science & Thinking — `thinking`
11. Neurobiology — `neurobiology`
12. Operations & Organization — `operations`
13. Corporate Governance — `governance`
14. Risk Management — `risk`
15. Economics — `economics`
16. Marketing — `marketing`
17. Finance & Investing — `investing`

Ngoại lệ hợp lệ: `Inbox` (chưa phân loại). Danh sách này được định nghĩa cứng trong `_system/templates/Schema-SKOS-Templater.md` — nếu đổi, phải đổi ở cả 3 nơi: template, mục này, và `00 - Knowledge Dashboard.md` (tiêu đề mục 4).

---

## 6. Cách đọc một ghi chú (thứ tự ưu tiên)

1. **Frontmatter** → xác định lớp (`@type`), lĩnh vực (`genre`/`skos:inScheme`), trạng thái, ngày.
2. **Nếu là khái niệm:** đọc `skos:definition` (định nghĩa chuẩn) → `broader/narrower/related` (vị trí trong cây) → dataview "tài liệu nhắc đến".
3. **Nếu là tài liệu:** đọc `## Overview` → `## Content` → `## Related Notes & Concepts` → callout JSON-LD (nếu cần trích dẫn máy đọc).
4. **Nếu là MOC:** đọc bảng thành viên → "Đường đọc gợi ý" → "Khoảng trống cần lấp".
5. **Nếu là legacy:** đọc `Overview` rồi `Content`; nhớ rằng `related`/`tags` là dữ liệu cũ, độ tin cậy thấp hơn.
6. **Nếu trống/placeholder:** đánh dấu, đề xuất lấp, không tự xoá.

---

## 7. Truy xuất (retrieval)

Ưu tiên dùng **Dataview** trong vault (đã cài plugin) và `grep`/`glob` khi làm việc bằng agent.

```dataview
-- Mọi tài liệu thuộc một lĩnh vực
TABLE file.link, creativeWorkStatus FROM ""
WHERE genre = "Artificial Intelligence & LLM" SORT dateModified DESC
```

```dataview
-- Mọi tài liệu neo vào một khái niệm
LIST FROM ""
WHERE contains(mentions, [[Mô hình ngôn ngữ lớn]]) OR contains(about, "Mô hình ngôn ngữ lớn")
```

```dataview
-- Hàng đợi dọn dẹp
TABLE file.link, creativeWorkStatus, dateModified FROM ""
WHERE creativeWorkStatus = "seed" OR genre = null
SORT dateModified ASC
```

Các chiều truy xuất chuẩn: theo `name`/tên file, theo `genre`, theo `@type`, theo `skos:inScheme`, theo `creativeWorkStatus`, theo `keywords`, theo `about`/`mentions`, theo `source`, theo `dateModified`, và full-text (grep).

---

## 8. Định tuyến xuyên tài liệu

### 8.1. Cạnh (edge) của đồ thị

| Cạnh | Từ → Đến | Nguồn dữ liệu |
|---|---|---|
| `BROADER` / `NARROWER` | Khái niệm → Khái niệm | `skos:broader` / `skos:narrower` |
| `RELATED` | Khái niệm ↔ Khái niệm | `skos:related` |
| `ABOUT` | Tài liệu → Khái niệm | `about[]` (so khớp `name`) |
| `MENTIONS` | Tài liệu ↔ Note | `mentions[]` (wikilink) |
| `HAS_PART` | MOC → Note | `hasPart[]` |
| `CITES` | Tài liệu → Nguồn | wikilink tới `_source/`, `Clippings/`, block-ID `^blk-` |
| `SUPERSEDES` | Bản mới → Bản cũ | `canonical: true` + callout + `related` |
| `SHARES_GENRE` | Tài liệu ↔ Tài liệu | `genre` giống nhau |
| `WRITTEN_BY` | Ghi chú → Tác giả | `author` (legacy) hoặc `source` (URL) |

### 8.2. Ba đường định tuyến mẫu

**Q: "Vì sao tác nhân AI cần bản thể học, và ai nói điều đó?"**
```
Bản thể học --NARROWER--> Đồ thị tri thức
   ← ABOUT -- Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS
   ← MENTIONS -- Phân tích ... Paul-Elder --CITES--> Clippings/Why Agentic Systems Need Ontologies
   --CITES--> _support/why AI need ontology.txt
   ↳ gap: chưa có khái niệm "Neurosymbolic AI"
```

**Q: "Spec-Driven Development nên đọc bản nào?"**
```
MOC - SDD và Điều phối tác nhân --HAS_PART--> {v1, v2, RFC, v3} + LangGraph
   SUPERSEDES: v3 (canonical) ← v2 ← v1; v3 ← RFC
   ⇒ Luôn đọc v3 trước; 3 bản archived chỉ để truy vết.
```

**Q: "Tư duy hệ thống khác động lực học hệ thống ở đâu?"**
```
Tư duy hệ thống --NARROWER--> Động lực học hệ thống
   ← ABOUT -- Tư duy hệ thống và Động lực học hệ thống (TechArticle, có bảng so sánh + ví dụ nhà máy)
   --RELATED--> 12 điểm đòn bẩy của Donella Meadows (khung can thiệp)
```

---

## 9. Đồ thị trong ngữ cảnh (in-context graph)

Với mỗi phiên làm việc dài, duy trì index tối thiểu:

```json
{
  "nodes": [
    { "id": "Mô hình ngôn ngữ lớn", "layer": 1, "scheme": "Artificial Intelligence & LLM", "status": "evergreen" },
    { "id": "Phân tích Why Agentic Systems Need Ontologies", "layer": 2, "genre": "Artificial Intelligence & LLM", "status": "growing" }
  ],
  "edges": [
    { "from": "Phân tích Why Agentic Systems Need Ontologies", "to": "Bản thể học", "rel": "ABOUT" }
  ]
}
```

Index này chỉ để AI định tuyến, **không ghi ra file** trừ khi được yêu cầu.

---

## 10. Quy trình CODE (bộ não thứ hai)

| Bước | Việc phải làm | Dấu hiệu hoàn thành |
|---|---|---|
| **Capture** | Lưu nguồn vào `_source/` hoặc `Clippings/`, tạo note Lớp 2 `genre: Inbox`, `status: seed` | Nguồn gốc truy được, có `source` |
| **Organize** | Gán `genre`, neo `about`/`mentions` vào note Lớp 1, thêm vào MOC | Không còn `genre: Inbox`, có ≥1 cạnh vào đồ thị |
| **Distill** | Viết `## Overview` 3–5 câu, tách khái niệm mới thành note Lớp 1 | Có định nghĩa cô đọng, không copy nguyên nguồn |
| **Express** | Trả lời bằng đường đi có nhãn cạnh; đề xuất cập nhật MOC | Câu trả lời truy được về note gốc |

---

## 11. Quy tắc sắt (iron rules)

1. **Không xoá nội dung của người dùng.** Muốn bỏ → đổi `archived` + callout giải thích.
2. **Không sửa `.obsidian/`**, không xoá `_source/`, `Clippings/`, `_support/`.
3. **Mọi note mới phải có frontmatter** theo mục 4 (Templater: `Schema-SKOS-Templater.md`).
4. **Wikilink phải khớp tên file chính xác** (không có `.md`). Link tới file chưa tồn tại → tạo stub Lớp 1 *hoặc* ghi vào "Khoảng trống cần lấp" của MOC, không để mồ côi.
5. **`dateModified` phải cập nhật** mỗi lần sửa; `dateCreated` giữ nguyên.
6. **`keywords` chữ thường, không dấu cách.** `genre` và `skos:inScheme` phải lấy từ danh sách 17 lĩnh vực.
7. **Không trùng lặp**: nếu hai note nói cùng một thứ → hợp nhất hoặc `archived` + `related`, tuyệt đối không copy-paste nội dung.
8. **Không đổi tên file** trừ khi tên sai/không còn phản ánh nội dung, và phải cập nhật toàn bộ link trỏ tới.
9. **Không tự commit/push git**, không tự chạy lệnh phá huỷ (`rm`, `git reset --hard`).
10. **Giữ nguyên ngôn ngữ gốc** của nội dung; AI có thể trả lời tiếng Việt dù note tiếng Anh.

---

## 12. Nợ kỹ thuật đã biết (phải xử lý dần, không được phớt lờ)

### 12.1. Wikilink gãy (kiểm tra bằng script audit)

Các đích còn thiếu, xếp theo giá trị:

| Nhóm | Đích thiếu | Cách xử lý đề xuất |
|---|---|---|
| Mạng Gödel | `Số Gödel`, `Bổ đề đường chéo`, `Số học Robinson`, `Nhất quán omega`, `Định lý Rosser`, `Điều kiện Hilbert–Bernays–Löb`, `Bài toán Entscheidungsproblem`, `Định lý bất định Turing`, `Định lý Tarski…`, `Lý thuyết chứng minh` | Đã hạ các liên kết này xuống **chữ thường / inline code** trong `Định lý bất toàn - Godel.md` (chỉ giữ link tới các khái niệm đã có note). Chỉ tạo note Lớp 1 khi thực sự cần dùng lại |
| Brandon Sanderson | `Giới hạn nhận thức`, `Tính nhất quán và tính đầy đủ`, `Tiên đề và quy tắc suy luận`, `Worldbuilding`, `Complex Systems` | **Đã xử lý:** 2 mục trỏ về note có thật (`Hệ tiên đề hình thức`, `Định lý bất toàn - Godel`), 3 mục còn lại hạ xuống chữ đậm và ghi vào mục 12.2 |
| Tác giả | `deeflect`, `Joachim Zeelmaekers`, `Pushpanjali`, `Typesetting`, `abhishek thakur`, `hoang` | Tạo note tác giả (Lớp 1 `schema:Person`) nếu muốn truy vết theo tác giả |
| Tài nguyên | `Obsidian_Note_PhD.txt`, `why AI need ontology.txt`, `image.png`, `Amazon Web Services` | Trỏ đúng đường dẫn `_support/…`, hoặc bỏ link |

### 12.2. Khoảng trống khái niệm ưu tiên
`AI Agent`, `Neurosymbolic AI`, `GraphRAG`, `Spec-Driven Development`, `Independent Review`, `Lean`, `PFMECA`, `RPN/AP`, `AI Hallucination` (bản tiếng Anh), `Tư duy phản biện Paul-Elder`, `Giới hạn nhận thức`, `Nhất quán và đầy đủ`, `Worldbuilding`, `Complex Systems`.

### 12.3. Việc chuyển đổi còn treo
- 11 note legacy chưa có frontmatter Schema.org (xem 3.4). Ưu tiên tiếp theo: `Sử dụng LangGraph để điều phối các tác nhân` (47 KB, được SDD v3 trích dẫn) và `PFMECA - RPN - APN`.
- `_source/` có 8 bài HackerNoon/AWS chưa được "chưng cất" thành topic note.

### 12.4. Sai lệch chuẩn đã biết (chấp nhận, không sửa hàng loạt)
- `skos` trong `@context` đang là `http://w3.org` (đúng chuẩn phải là `http://www.w3.org/2004/02/skos/core#`). Giữ nguyên để tương thích dữ liệu cũ; nếu chuẩn hoá thì làm một lần, toàn vault.
- Nhiều note legacy trộn tiếng Việt/Anh trong cùng frontmatter — không sao, miễn `inLanguage` đúng với thân bài chính.

---

## 13. Bảo trì định kỳ

| Chu kỳ | Việc |
|---|---|
| Mỗi phiên | Cập nhật `dateModified`; thêm note mới vào MOC tương ứng |
| Hàng tuần | Rà `seed` quá 30 ngày → nâng `growing` hoặc `archived`; chạy audit wikilink |
| Hàng tháng | Gộp tag/khái niệm trùng; kiểm tra MOC `hasPart` còn đúng; dọn "Khoảng trống cần lấp" |
| Khi thêm nguồn mới | Luôn điền `source` + lưu bản gốc vào `_source/`/`Clippings/` trước khi viết note Lớp 2 |

**Lệnh audit nhanh** (nếu có Node): quét toàn vault, liệt kê wikilink không có đích, note mồ côi, file lớn nhất. Script mẫu nằm ngoài vault (thư mục temp) — nếu cần, yêu cầu AI tạo lại.

---

## 14. Lịch sử thay đổi của file này

| Ngày | Thay đổi |
|---|---|
| 2026-12-07 | Bản 1.0 — mô tả 11 ghi chú gốc theo template `default.md` |
| 2026-12-09 | **Bản 2.0** — viết lại theo hiện trạng: 56 file, kiến trúc 2 lớp + MOC, 17 genre, quy ước `archived`/`canonical`, nợ kỹ thuật, bảo trì. Loại bỏ phần mô tả sai (11 note, `domain`/`cluster` là chuẩn chính). |
| 2026-12-09 | **Bản 2.1** — đổi tên `So sánh tư duy hệ thống.md` → `Tư duy hệ thống và Động lực học hệ thống.md` (7 wikilink đã cập nhật ở 3 file); chuyển `Định lý bất toàn - Godel` sang Lớp 1 (15 khái niệm, 11 note legacy còn lại). |

---

*Đây là hiến pháp vận hành của vault `hoang's vault`. Nếu cấu trúc vault thay đổi (thêm lớp note, đổi schema, thêm thư mục), cập nhật file này **cùng lúc** với thay đổi — đừng để lệch như bản 1.0.*
