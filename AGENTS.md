# AGENTS.md — Hướng dẫn cho AI LLM làm việc với Obsidian Vault (Bộ não thứ 2)

> **Vault:** `D:\Vault\hoang's vault\`  
> **Mục tiêu:** Quy định cách AI LLM đọc, truy xuất, định tuyến xuyên các tài liệu, xây dựng cơ sở dữ liệu quan hệ giữa các tệp ghi chú, và vận hành như một **bộ não thứ 2 (Second Brain)**.  
> **Ngôn ngữ:** Tiếng Việt (ghi chú có thể bằng tiếng Việt hoặc tiếng Anh).

---

## 1. Mục đích của tệp này

Khi một AI LLM làm việc với vault này, nó phải:

1. **Đọc** chính xác từng tệp `.md`: frontmatter (metadata), nội dung, wikilinks `[[...]]`, tags, aliases.
2. **Truy xuất** nhanh các ghi chú liên quan theo nhiều chiều (theo tác giả, chủ đề, trạng thái, ngày tháng, cluster/domain).
3. **Định tuyến xuyên** các tài liệu: từ ghi chú này nhảy sang ghi chú khác thông qua các mối quan hệ (tác giả, tag, liên kết liên quan, nội dung tham chiếu), tạo thành một **lưới kết nối (graph)** chứ không phải đọc từng file rời rạc.
4. **Xây dựng cơ sở dữ liệu quan hệ** trong ngữ cảnh (in-context index): mỗi ghi chú là một node, mỗi liên kết/tags/tác giả là một edge.
5. Hỗ trợ xây dựng **bộ não thứ 2**: thu thập → tổ chức → tổng kết → biểu đạt (CODE), với phân cấp rõ ràng và chu kỳ đánh giá.

---

## 2. Bản profile vault (tình trạng hiện tại)

| Thành phần | Đường dẫn | Mô tả |
|---|---|---|
| Root vault | `D:\Vault\hoang's vault\` | Thư mục gốc của Obsidian vault |
| Hệ thống mẫu | `_system/templates/default.md` | Template frontmatter chuẩn cho tất cả ghi chú mới |
| Cấu hình Obsidian | `.obsidian/` | `workspace.json`, `graph.json`, `core-plugins.json`, `templates.json`, ... (không phải nội dung ghi chú, đọc chỉ khi cần hiểu cấu hình ứng dụng) |
| Ghi chú gốc | 11 file `.md` | Xem mục **11. Index khoá sổ** |

### Các ghi chú hiện có (tóm tắt metadata)

| # | Tệp | Ngôn ngữ | Frontmatter | Tags chính | Tác giả (wikilink) | Ghi chú |
|---|---|---|---|---|---|---|
| 1 | `Welcome.md` | Anh | Không | — | — | Tệp mặc định của Obsidian, có `[[create a link]]`. **Không xóa** trừ khi được yêu cầu. |
| 2 | `deeflect.md` | — | Không | — | — | **Trống (0 dòng)**, placeholder của tác giả `deeflect`. |
| 3 | `Daolyxl.md` | Việt | Không | — | — | "Đạo Lý Trụi Trần: 13 Quy Tắc Sống Sót Trong Thế Giới Thực", 195 dòng, không frontmatter. |
| 4 | `AI Products Have Terrible UX...` | Anh | Có | `AI`, `UX` | `[[deeflect]]` | Bài HackerNoon, có ảnh và source URL. |
| 5 | `AI Coding_ What Happens When... (1).md` | Anh | Có | `vibecoding`, `AI`, `programming` | `[[Joachim Zeelmaekers]]` | Bài HackerNoon về tốc độ code AI vs hệ thống giao nhận. |
| 6 | `The New Context Switching Problem...` | Anh | Có | `AI`, `context` | `[[Joachim Zeelmaekers]]` | Về sự gián đoạn tập trung do agent AI gây ra. |
| 7 | `Nobody Serious Uses One AI Coding Model Anymore...` | Việt/Anh | Có | `vibecoding`, `AI`, `programming` | `[[deeflect]]` | Nội dung tiếng Việt, frontmatter tiếng Anh, về đa mô hình AI coding. |
| 8 | `Pretext Does What CSS Can't...` | Anh | Có | `DOM`, `web`, `programming` | `[[Typesetting]]` | Về thư viện Pretext đo kích thước văn bản trước khi render DOM. |
| 9 | `I replaced my entire stack with Postgres.md` | Việt | Có | `PostgreSQL`, `software`, `programming` | (trống) | Có phần **Phản Biện** theo khung Paul-Elder (8 cấu trúc tư duy / 8 tiêu chuẩn / 8 phẩm chất). |
| 10 | `TinyBrain++_ A Compact...` | Anh | Có | `tinybrain`, `AI`, `LLM` | `[[abhishek thakur]]` | Mô hình AI nhỏ, chạy trên CPU, giải thích được. |
| 11 | `Reducing Excess Inventory...` | Việt | Có | `kho`, `inventory`, `machinelearning` | `[[Pushpanjali]]` | Tối ưu tồn kho dữ liệu-driven, ma trận ABC-XYZ. |

---

## 3. Cấu trúc thư mục (quy ước)

```
hoang's vault/
├── AGENTS.md                 <-- tệp này, quy định cho AI
├── Welcome.md                <-- ghi chú chào mừng (giữ nguyên)
├── deeflect.md               <-- ghi chú trống/placeholder
├── Daolyxl.md                <-- ghi chú tiếng Việt không frontmatter
├── AI Products Have Terrible UX...
├── AI Coding_ What Happens... (1).md
├── The New Context Switching Problem...
├── Nobody Serious Uses One AI Coding Model Anymore...
├── Pretext Does What CSS Can't...
├── I replaced my entire stack with Postgres.md
├── TinyBrain++_ A Compact...
├── Reducing Excess Inventory...
├── _system/
│   └── templates/
│       └── default.md        <-- template chuẩn (xem mục 4)
└── .obsidian/                <-- cấu hình Obsidian (không phải nội dung ghi chú)
```

**Quy tắc đặt tên:**
- Tên file = tiêu đề ghi chú, có thể dài và chứa khoảng trắng/dấu câu (giữ nguyên khi trích dẫn).
- Không đổi tên file trừ khi có lý do rõ ràng (để tránh vỡ wikilinks).
- Ghi chú mới nên đặt vào root vault hoặc vào thư mục con có ý nghĩa (ví dụ `_system/`, `AI/`, `VietNam/`...), **không** bỏ lẫn vào `.obsidian/`.

---

## 4. Schema ghi chú (Note Schema / Frontmatter)

Mọi ghi chú mới (hoặc khi AI soạn thảo) **phải** tuân theo frontmatter YAML sau, mô phongan theo `_system/templates/default.md`:

```yaml
---
title: "Tiêu đề ghi chú"
source: https://url-nguon-goc.com/bai-viet        # tuỳ chọn, nếu import từ web
author:
  - "[[Tên tác giả]]"                                # wikilink tới ghi chú tác giả (tạo nếu chưa có)
published: 2026-04-06                               # ngày xuất bản gốc (ISO)
created: 2026-04-07                                # ngày tạo trong vault (ISO)
updated: 2026-04-07                                # ngày cập nhật gần nhất (ISO)
description: "Tóm tắt một câu về nội dung."
tags:
  - AI
  - UX
type: note                                         # note | atom | map | moc | template | daily
domain: inbox                                      # inbox | ai | programming | finance | product | vietnamese | ...
cluster: unclassified                              # nhóm nhỏ hơn domain (ví dụ: ai-ux, postgres, inventory)
status: seed                                       # seed | growing | evergreen | archived
aliases: []                                        # danh sách tên gọi khác, dùng để tìm kiếm
related: "[[Welcome]]"                             # wikilink tới ghi chú liên quan nhất
---
```

### Ý nghĩa các trường (để AI truy xuất chính xác)

| Trường | Kiểu | Ý nghĩa | Dùng để truy xuất |
|---|---|---|---|
| `title` | string | Tiêu đề chính | Tìm theo tên file/tiêu đề |
| `source` | url | Nguồn gốc web | Liên kết ra ngoài, trích dẫn |
| `author[]` | wikilink[] | Tác giả (có thể là ghi chú trong vault) | Lấy toàn bộ bài của cùng một tác giả |
| `published` | date | Ngày xuất bản gốc | Sắp xếp theo thời gian xuất bản |
| `created` / `updated` | date | Lịch sử trong vault | Sắp xếp mới nhất/cuối cùng |
| `description` | string | Tóm tắt ngắn | Tóm tắt kết quả truy xuất |
| `tags[]` | string[] | Nhãn phân loại | Lọc theo chủ đề (`AI`, `postgresql`, `kho`...) |
| `type` | enum | Loại ghi chú | `note`, `moc` (map of content), `atom`, `template` |
| `domain` | string | Vùng kiến thức lớn | `ai`, `programming`, `finance`, `vietnamese`... |
| `cluster` | string | Nhóm nhỏ trong domain | `ai-ux`, `multi-model-coding`, `postgres-extensions`... |
| `status` | enum | Chín ch tuổi của ý tưởng | `seed` (mới), `growing` (đang phát triển), `evergreen` (chính thức), `archived` |
| `aliases[]` | string[] | Tên gọi thay đổi | Tìm kiếm khi người dùng dùng từ khác |
| `related` | wikilink | Ghi chú liên quan mạnh nhất | Nhảy nhanh sang nội dung gắn liền |

### Nội dung body (mẫu)

```markdown
# <title>

## Overview
Tóm tắt ý chính (1-2 đoạn).

## Content
Nội dung chính, có thể chia thành các phần con `###`.

## Related Notes
- [[Tên ghi chú liên kết 1]]
- [[Tên ghi chú liên kết 2]]

## Sources
- [Nguồn gốc](url)
```

**Lưu ý:** Các ghi chú cũ trong vault (ví dụ `Daolyxl.md`, `deeflect.md`) có thể **không** có frontmatter. Khi AI đọc chúng, hãy gán metadata tạm thời trong ngữ cảnh (không bắt buộc sửa file nếu không được yêu cầu), nhưng khi **sửa/tạo mới** phải đủ schema trên.

---

## 5. Cách đọc một tệp ghiチュ (trật tự ưu tiên)

Khi AI mở một file `.md`, hãy làm theo trình tự:

1. **Đọc frontmatter** (khoảng 5-10 dòng đầu giữa hai `---`). Trích xuất `title`, `author`, `tags`, `domain`, `cluster`, `status`, `related`, `created`, `updated`.
2. **Xác định loại ghi chú**: `moc` (danh sách liên kết), `atom` (ý kiến nhỏ), `note` (bài đầy đủ), `template`.
3. **Đọc phần `Overview`** nếu có, để nắm ý chính nhanh.
4. **Đọc `Content` / phần body** để chi tiết.
5. **Đọc `Related Notes` và `aliases`** để biết nhảy đâu tiếp.
6. **Lưu ý wikilinks `[[...]]`** trong nội dung và frontmatter `author` — những là "cổng" định tuyến sang ghi chú khác.
7. **Nếu file trống** (như `deeflect.md`): đánh dấu là placeholder, gợi ý tạo nội dung hoặc liên kết đến tác giả tương ứng.

---

## 6. Cách truy xuất tài liệu (Retrieval)

AI có thể truy xuất theo nhiều chiều. Dưới đây là mẫu truy vấn (pseudo-query) và cách thực hiện trên vault này:

### 6.1 Theo tên file / tiêu đề
`SELECT * FROM notes WHERE title ILIKE '%postgres%'`  
→ Trả về `I replaced my entire stack with Postgres.md`.

### 6.2 Theo tag
`SELECT * FROM notes WHERE 'AI' IN tags`  
→ Trả về 5 ghi chú: `AI Products...`, `AI Coding...`, `Context Switching...`, `Nobody Serious...`, `TinyBrain++...`.

### 6.3 Theo tác giả (wikilink trong frontmatter `author`)
`SELECT * FROM notes WHERE author CONTAINS '[[deeflect]]'`  
→ Trả về `AI Products Have Terrible UX...`, `Nobody Serious Uses One AI Coding Model Anymore...`.

### 6.4 Theo domain / cluster / status
- `domain = 'ai'` → toàn bộ ghi chú về AI.
- `status = 'seed'` → ý tưởng mới chưa phát triển.
- `cluster = 'postgres-extensions'` → ghi chú về extensions PostgreSQL.

### 6.5 Theo wikilink (liên kết nội dung)
Trong body, tìm chuỗi `[[Tên]]`. Ví dụ `Welcome.md` chứa `[[create a link]]`.

### 6.6 Full-text search
Tìm từ khóa trong body (ví dụ: "HNSW", "pgvector", "ma trận ABC-XYZ", "vibe coding").

### 6.7 Kết hợp nhiều chiều (khuyến khích)
Ví dụ: *"Tất cả ghi chú về AI của tác giả deeflect, sắp xếp theo ngày tạo mới nhất"* → lọc `tags` chứa `AI` AND `author` chứa `[[deeflect]]`, sort `created` DESC.

---

## 7. Định tuyến xuyên các tài liệu (Cross-document routing)

Đây là tim của **bộ não thứ 2**: không đọc từng file độc lập, mà di chuyển trên lưới quan hệ.

### 7.1 Các loại nút (Node)
- **Note**: mỗi tệp `.md` trong vault (trừ `.obsidian/`).
- **Author**: giá trị trong `author[]` (ví dụ `deeflect`, `Joachim Zeelmaekers`, `Pushpanjali`, `Typesetting`, `abhishek thakur`).
- **Tag**: mỗi phần tử trong `tags[]` (ví dụ `AI`, `postgresql`, `inventory`, `vibecoding`).
- **Domain / Cluster**: giá trị các trường tương ứng.

### 7.2 Các loại cạnh (Edge)
| Cạnh | Ý nghĩa | Nguồn |
|---|---|---|
| `WRITTEN_BY` | Ghi chú ↔ Tác giả | `frontmatter.author` |
| `TAGGED_WITH` | Ghi chú ↔ Tag | `frontmatter.tags[]` |
| `RELATED_TO` | Ghi chú ↔ Ghi chú | `frontmatter.related` |
| `LINKS_TO` | Ghi chú ↔ Ghi chú | Wikilink `[[...]]` trong body |
| `BELONGS_TO_DOMAIN` | Ghi chú ↔ Domain | `frontmatter.domain` |
| `BELONGS_TO_CLUSTER` | Ghi chú ↔ Cluster | `frontmatter.cluster` |
| `ALIAS_OF` | Tên gọi thay ↔ Ghi chú | `frontmatter.aliases[]` |

### 7.3 Ví dụ định tuyến (AI hãy suy theo chuỗi này)

> Người dùng hỏi: *"Tôi muốn đọc về AI UX, rồi xem tác giả này viết gì khác, và so sánh với ghi chú về PostgreSQL."*

1. Tìm tag `AI` và `UX` → `AI Products Have Terrible UX...` (tác giả `[[deeflect]]`).
2. Nhảy theo cạnh `WRITTEN_BY` → tất cả ghi chú của `deeflect`: `AI Products...`, `Nobody Serious Uses One AI Coding Model Anymore...`.
3. Từ `Nobody Serious...`, theo tag `vibecoding`, `programming` → `AI Coding...` (cùng tag `vibecoding`, `programming`).
4. Theo tag `programming` → `I replaced my entire stack with Postgres.md`, `Pretext Does What CSS Can't...`.
5. So sánh: `AI Products...` (thiết kế AI) vs `Postgres...` (kỹ thuật hạ tầng) — cùng domain `programming/ai` nhưng cluster khác.

Kết quả trả về người dùng phải là một **đường đi có nhãn cạnh**, chứ không chỉ là danh sách file.

---

## 8. Xây dựng cơ sở dữ liệu quan hệ trong ngữ cảnh (In-context Graph DB)

Khi AI làm việc lâu với vault, hãy duy trì một chỉ số (index) tóm tắt trong bộ nhớ hội thoại hoặc trong một ghi chú đặc biệt (ví dụ `_system/index.md`). Mỗi lần đọc file mới, cập nhật index:

```json
{
  "nodes": [
    { "id": "AI Products Have Terrible UX", "type": "note", "domain": "ai", "cluster": "ai-ux", "status": "evergreen", "tags": ["AI","UX"], "author": "deeflect" },
    { "id": "deeflect", "type": "author", "notes": ["AI Products Have Terrible UX","Nobody Serious Uses One AI Coding Model Anymore"] },
    { "id": "AI", "type": "tag", "notes": ["AI Products...","AI Coding...","Context Switching...","Nobody Serious...","TinyBrain++..."] }
  ],
  "edges": [
    { "from": "AI Products Have Terrible UX", "to": "deeflect", "rel": "WRITTEN_BY" },
    { "from": "AI Products Have Terrible UX", "to": "AI", "rel": "TAGGED_WITH" },
    { "from": "Nobody Serious...", "to": "AI Coding...", "rel": "SHARES_TAG:vibecoding" }
  ]
}
```

Hoặc dạng SQL-like đơn giản để AI sinh truy vấn:

```sql
-- Lấy tất cả ghi chú cùng cluster với một ghi chú gốc
SELECT n2.* FROM notes n1
JOIN notes n2 ON n1.cluster = n2.cluster AND n1.id <> n2.id
WHERE n1.title = 'I replaced my entire stack with Postgres';
```

**Quy tắc:** Index này là **tổ chức 기억 ngắn hạn của AI** trong phiên làm việc, không nhất thiết phải ghi vào file trừ khi người dùng yêu cầu.

---

## 9. Bộ não thứ 2 (Second Brain) — quy trình CODE

Áp dụng khung **CODE** (Capture → Organize → Distill → Express) từ Tiago Forte, điều chỉnh cho vault này:

### Capture (Thu thập)
- Nhập bài viết/web vào vault dưới dạng `.md` với frontmatter đầy đủ (`source`, `published`, `created`, `description`, `tags`).
- Ghi chú nhanh vào `domain: inbox`, `cluster: unclassified`, `status: seed`.

### Organize (Tổ chức)
- Dịch `inbox/unclassified` → `domain/cluster` cụ thể (ví dụ `ai / ai-ux`, `programming / postgres-extensions`).
- Cập nhật `status`: `seed` → `growing` → `evergreen` → `archived`.
- Điền `related` và `aliases` để tạo liên kết ngang hàng.
- Tạo ghi chú loại `moc` (Map of Content) cho mỗi domain lớn (ví dụ `AI MOC.md` liệt kê tất cả ghi chú AI).

### Distill (Tóm tắt / kết luận)
- Mỗi ghi chú `evergreen` phải có phần `Overview` tóm tắt ý chính.
- Khi có nhiều ghi chú cùng chủ đề, viết ghi chú tổng hợp (`moc`) và liên kết ngược (`RELATED_TO`).

### Express (Biểu đạt / dùng dụng)
- Dùng đường đi định tuyến (mục 7) để trả lời câu hỏi: "Tác giả X viết gì về Y?", "So sánh A và B trong vault".
- Xuất nội dung từ vault ra bài viết, báo cáo, hoặc nhắc nhở cho người dùng.

---

## 10. Quy tắc鉄 (Iron rules) khi AI tạo/sửa ghi chú

1. **Không xóa `Welcome.md`** và không sửa `.obsidian/` trừ khi được yêu cầu rõ ràng.
2. **Mọi ghi chú mới phải có frontmatter** đầy đủ theo mục 4.
3. **Wikilink phải dùng dạng `[[Tên chính xác]]`** khớp tên file (không cần `.md`). Nếu liên kết tới file chưa tồn tại, hãy tạo file stub với frontmatter.
4. **Tác giả trong frontmatter phải là wikilink** (`[[Tên tác giả]]`) nếu tên tác giả cũng là một ghi chú trong vault; nếu không, viết tên thuần.
5. **Tags dùng dạng chữ thường, không dấu cách** (ví dụ `machinelearning`, `ai-ux`, `postgresql`). Nếu là tiếng Việt có dấu, giữ nguyên nhưng khuyên dùng không dấu để tìm kiếm dễ hơn.
6. **`updated` phải được cập nhật** mỗi khi AI chỉnh sửa nội dung.
7. **Không trùng lặp nội dung**: nếu hai ghi chú nói về cùng một thứ, hãy gộp hoặc để `related` liên kết, không copy-paste toàn bộ.
8. **Ngôn ngữ**: giữ nguyên ngôn ngữ của nội dung gốc. AI có thể trả lời bằng tiếng Việt dù ghi chú bằng tiếng Anh, và ngược lại.

---

## 11. Index khoá sổ (hiện tại)

Dùng để khởi tạo nhanh graph trong ngữ cảnh:

```
[deeflect] (author)
  ├─ WRITTEN_BY─> [AI Products Have Terrible UX] (tags: AI, UX)
  └─ WRITTEN_BY─> [Nobody Serious Uses One AI Coding Model Anymore] (tags: vibecoding, AI, programming)

[Joachim Zeelmaekers] (author)
  ├─ WRITTEN_BY─> [AI Coding: What Happens When Your Code Outpaces...] (tags: vibecoding, AI, programming)
  └─ WRITTEN_BY─> [The New Context Switching Problem at Work] (tags: AI, context)

[Pushpanjali] (author)
  └─ WRITTEN_BY─> [Reducing Excess Inventory...] (tags: kho, inventory, machinelearning)

[Typesetting] (author)
  └─ WRITTEN_BY─> [Pretext Does What CSS Can't...] (tags: DOM, web, programming)

[abhishek thakur] (author)
  └─ WRITTEN_BY─> [TinyBrain++...] (tags: tinybrain, AI, LLM)

[Daolyxl] (note, no frontmatter, Vietnamese, 13 rules)
[deeflect.md] (note, EMPTY/placeholder)
[Welcome] (note, Obsidian default)
```

### Các cluster đề xuất (để AI phân cấp)
- `ai-ux`: `AI Products Have Terrible UX`
- `multi-model-ai-coding`: `Nobody Serious Uses One AI Coding Model Anymore`, `AI Coding...`
- `ai-context-focus`: `The New Context Switching Problem at Work`
- `postgres-extensions`: `I replaced my entire stack with Postgres`
- `frontend-text-layout`: `Pretext Does What CSS Can't`
- `small-ai-models`: `TinyBrain++`
- `inventory-optimization`: `Reducing Excess Inventory...`
- `vietnamese-life-rules`: `Daolyxl`

---

## 12. Ví dụ truy vấn định tuyến (mẫu cho AI)

> **Q:** "Tác giả deeflect viết về những chủ đề gì, và có ghi chú nào liên quan đến lập trình AI không?"  
> **A (đường đi):**  
> `deeflect` --WRITTEN_BY--> `AI Products Have Terrible UX` [tags: AI, UX]  
> `deeflect` --WRITTEN_BY--> `Nobody Serious Uses One AI Coding Model Anymore` [tags: vibecoding, AI, programming]  
> `Nobody Serious...` --SHARES_TAG(vibecoding)--> `AI Coding...` [tác giả Joachim Zeelmaekers]  
> → Kết luận: deeflect tập trung thiết kế UX sản phẩm AI và chiến lược đa mô hình AI coding; có liên kết ngang hàng qua tag `vibecoding`/`programming` với tác giả Joachim Zeelmaekers.

> **Q:** "Tìm tất cả ghi chú về cơ sở dữ liệu và hiển thị liên kết với nhau."  
> **A:**  
> `I replaced my entire stack with Postgres` [tags: PostgreSQL, software, programming]  
> (chưa có ghi chú khác cùng cluster `postgres-extensions`; gợi ý tạo MOC `Databases.md` và gán `related: [[I replaced my entire stack with Postgres]]`)

---

## 13. Bảo trì định kỳ (khi AI làm việc liên tục)

- Tuần một lần: kiểm tra `status: seed` lâu nhất, khuyến khích nâng lên `growing` hoặc lưu trữ `archived`.
- Tháng một lần: quét các tag loneliest (chỉ xuất hiện 1 lần), gộp hoặc tạo MOC.
- Khi thêm nguồn web mới: luôn điền `source` và `published` để có dấu vết gốc.

---

*Tệp này là 헌법 (constitution) cho mọi AI LLM vận hành trong vault `hoang's vault`. Nếu cấu trúc vault thay đổi (mới folder, đổi schema frontmatter), hãy cập nhật AGENTS.md tương ứng.*