# AGENTS.md — Hướng dẫn cho AI LLM làm việc với Obsidian Vault (Bộ não thứ hai)

> **Vault:** `D:\Vault\hoang's vault\`
> **Cập nhật lần cuối:** 2026-12-23 (bản 3.20 — hợp nhất audit+pipeline vào gate; trước đó bản 3.19 — rà soát và vá pipeline audit, sửa toàn bộ lỗi nó báo, thêm 3 MOC; còn 137 khái niệm dưới 450 từ, trong đó 101 là khung sinh hàng loạt chưa viết sâu)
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
| Tài liệu phụ trợ | `_support/` | Transcript, HTML, chữ ký email, ảnh/sơ đồ minh hoạ | **Chỉ đọc** |
| Hệ thống mẫu | `_system/templates/` | Template + script Templater (khối lĩnh vực sinh từ registry) | Sửa khi **thay đổi quy chuẩn**, không sửa khi tạo note |
| Registry chuẩn | `_system/registry/vault.yaml` | Nguồn sự thật duy nhất: danh sách lĩnh vực + Inbox, lớp, trạng thái, đường dẫn bảo vệ | Sửa khi đổi chuẩn; `vault_ops.py check-sync` kiểm đồng bộ |
| Script vận hành | `_system/scripts/vault_ops.py` | `sync`, `check-sync`, `metrics`, `audit`, `gate`, `rename` | Chạy để sinh số liệu/kiểm luật; không sửa tay output |
| Chính sách | `_system/policy/policy.yaml` | Actor/role/approval/evidence + luật cứng P-01..P-04 | Audit/gate thực thi; không tự báo "đã kiểm" bằng lời |
| Output sinh tự động | `_system/generated/` | `metrics.md`, `taxonomy.md`, `inventory.md`, `audit-report.json`, `rename-log.json` | **Chỉ đọc** với AI; sinh lại bằng `vault_ops.py` |
| Cấu hình ứng dụng | `.obsidian/` | Plugin: templater, dataview, editing-toolbar, regex-replace | **Không sửa** trừ khi được yêu cầu rõ ràng |
| Lịch sử phiên bản | `.git/` | Repo git, remote `origin`/`github` | Không commit/push nếu người dùng không yêu cầu |

**Quy mô hiện tại (SINH TỰ ĐỘNG — không viết tay số liệu):**

<!-- BEGIN GENERATED:metrics -->
**Số liệu sinh tự động lúc `2026-12-23T16:50:00+07:00`** (đừng sửa tay; chạy `python -X utf8 _system/scripts/vault_ops.py sync`):

- File `.md` toàn vault: **383**; note ở root: **342**
- Khái niệm Lớp 1: **294** · Tài liệu Lớp 2: **33** · MOC: **12** · Dashboard: **1**
- Trạng thái khái niệm: `archived`=4, `evergreen`=10, `growing`=194, `seed`=131
- Chi tiết: `_system/generated/metrics.md`, cây SKOS: `_system/generated/taxonomy.md`, danh mục: `_system/generated/inventory.md`
<!-- END GENERATED:metrics -->

Chi tiết sinh tự động:
- `_system/generated/metrics.md` — số liệu đầy đủ (file, lớp, trạng thái, phân bố lĩnh vực, MOC, note ngắn nhất).
- `_system/generated/taxonomy.md` — cây SKOS đầy đủ sinh từ `skos:broader`/`skos:narrower`.
- `_system/generated/inventory.md` — danh mục mọi note Lớp 1/Lớp 2/MOC.
- `_system/generated/audit-report.json` — kết quả audit của `vault_ops.py audit`.
- Nguồn sự thật duy nhất cho lĩnh vực/lớp/trạng thái: `_system/registry/vault.yaml`; cho actor/approval/evidence: `_system/policy/policy.yaml`.

---

## 3. Kiến trúc hai lớp + lớp điều hướng

### 3.1. Lớp 1 — Khái niệm (`schema:DefinedTerm` + `skos:Concept`)

Nút neo của đồ thị. Mỗi khái niệm là một file ở root, frontmatter theo `_system/templates/Schema-SKOS-Templater.md`.

Cây phân cấp đầy đủ và phân bố theo lĩnh vực được **sinh tự động** từ frontmatter thật (không chép tay ở đây):
- `_system/generated/taxonomy.md` — cây `broader → narrower` theo từng lĩnh vực.
- `_system/generated/metrics.md` — bảng phân bố, số từ, 20 note ngắn nhất.
- Mẫu viết sâu để tham chiếu: [[Lý thuyết tập hợp]], [[Lý thuyết phạm trù]].

### 3.2. Lớp 2 — Tài liệu và tri thức ứng dụng (`schema:*Article`, `schema:HowTo`)

Bảng đầy đủ mọi tài liệu Lớp 2 (`@type`, `genre`, trạng thái, số từ) được **sinh tự động** tại `_system/generated/inventory.md`; tổng số và số từ nằm trong `_system/generated/metrics.md`. Không chép tay bảng ở đây để tránh lệch nguồn sự thật.

### 3.3. Lớp điều hướng — MOC (`schema:CollectionPage`)

| MOC | Phủ cụm | Số thành viên |
|---|---|---|
| `MOC - AI và Bản thể học.md` | AI, LLM (Transformer, Embedding, RAG, vector search, hallucination), agent + HITL/MCP, ontology (triết học + tin học), TBox/ABox, Event Sourcing, knowledge graph, GraphRAG/GraphRAG Zero, chuẩn RDF/RDFS/OWL/SHACL | xem `metrics.md` |
| `MOC - SDD và Điều phối tác nhân.md` | Spec-Driven Development (4 phiên bản), Independent Review, Gate/Approval, Implementation Manifest, Human-in-the-loop, LangGraph, guardrail ontology | xem `metrics.md` |
| `MOC - Tự động hóa và Lean.md` | Lean, Lãng phí (Muda), OEE, Năng lực dây chuyền, PFMECA/APN, trình tự lắp ráp | xem `metrics.md` |
| `MOC - Nghệ thuật và Văn hóa.md` | Lịch sử nghệ thuật thế giới, 9 thời kỳ, âm nhạc/hội họa/kiến trúc, thiết kế công nghiệp, worldbuilding | xem `metrics.md` |
| `MOC - Nền tảng hình thức và Phân tích chương trình.md` | Tập hợp, phạm trù, đồ thị, dàn, logic/hệ hình thức, bất toàn, kiểu; CFG, Datalog, Polonius, FSM, closed-world; TLA+/chứng minh phân cấp; phân tích tĩnh, abstract interpretation | xem `metrics.md` |
| `MOC - Điều khiển học và Tự động hoá.md` | Vòng phản hồi, hàm truyền/Laplace/Nyquist, PID, chỉnh định, dead time, state-space, anti-windup, PLC/DCS/SCADA/OPC UA/VFD/cảm biến/an toàn máy | xem `metrics.md` |
| `MOC - Tư duy hệ thống và Công cụ tư duy.md` | Tư duy hệ thống, động lực học hệ thống (vòng phản hồi, tồn lượng–dòng, độ trễ, archetype), mô hình tảng băng, mô thức tư duy, complex systems, 12 điểm đòn bẩy, Dancing With Systems, PKM/Zettelkasten/Bộ não thứ hai | xem `metrics.md` |
| `MOC - Triết học và Nhận thức luận.md` | Triết học, bản thể học, nhận thức luận, luân lý học, epistemic trust, tư duy phản biện Paul-Elder, giới hạn nhận thức, nhất quán và đầy đủ, ứng dụng Gödel | xem `metrics.md` |
| `MOC - Cơ sở dữ liệu và Hệ phân tán.md` | Cơ sở dữ liệu quan hệ, ACID/optimizer/index, column store/stream/NoSQL/lakehouse/vector search, sao chép máy trạng thái, đồng thuận phân tán (Bakery, Byzantine, Paxos, Raft, FLP, CAP), TLA+; chịu lỗi thực hành (circuit breaker, bulkhead, retry, timeout), CRDT, Kafka, CQRS; 2 phỏng vấn Turing Award (Stonebraker, Lamport) | xem `metrics.md` |
| `MOC - Thiết kế phần mềm và Lập trình hướng đối tượng.md` | Coupling/cohesion, che giấu thông tin, SOLID, mô hình đối tượng (class-based/prototype-based), dispatch tĩnh/động và VTable, thiết kế hướng miền, Design by Contract, dòng Alan Kay – Smalltalk – lập trình trực tiếp | xem `metrics.md` |
| `MOC - Lập trình đồng thời và Mô hình Actor.md` | Thread/bộ nhớ chung, race condition/deadlock, coroutine/async-await/structured concurrency, backpressure/Reactive Streams, CSP và Go, Actor Model, Erlang/OTP, Akka | xem `metrics.md` |
| `MOC - Hệ điều hành và Hiệu năng hệ thống.md` | Linux kernel, scheduler/CFS, cgroup/container, NUMA, kiến trúc máy tính, Data-Oriented Design, ring buffer/Disruptor, mạng và kiểm soát luồng | xem `metrics.md` |
| `00 - Knowledge Dashboard.md` | Toàn vault (dataview + dataviewjs) | — |

**Quy ước MOC:** dùng `@type: schema:CollectionPage`, liệt kê thành viên trong `hasPart` bằng wikilink, có mục *"Khoảng trống cần lấp"* dạng checkbox. Dashboard **loại trừ** CollectionPage khỏi thống kê để tránh nhiễu số liệu.

### 3.4. Note legacy (đã chuyển đổi)

Tính đến 2026-12-09, **không còn note legacy thuần** ở root: 11 note cũ đã được chuyển sang frontmatter Schema.org/SKOS. Tuy nhiên một số note vẫn còn dấu vết chuyển đổi chưa trọn vẹn (dùng `status` thay vì `creativeWorkStatus`, còn `tags`/`aliases`, `description` dạng chuỗi tự do). Khi sửa các note đó, chuẩn hóa luôn theo mục 4 thay vì để lai.

> **Quy tắc:** đọc được bình thường; **không** chuyển đổi hàng loạt khi chưa được yêu cầu. Khi chuyển thì chuyển trọn vẹn (bỏ hẳn key legacy, không để frontmatter lai).

### 3.5. Chuẩn viết sâu khái niệm & giải trừu tượng

Khi viết sâu một khái niệm Lớp 1, dùng bố cục: `Định nghĩa cốt lõi` → `Trực giác & ẩn dụ` → `Các tầng trừu tượng` → `Ví dụ dẫn chứng` → `So sánh & phân biệt` → `Ứng dụng trong vault & thực tế` → `Sai lầm thường gặp & câu hỏi tự kiểm`, rồi giữ các mục SKOS/Liên kết/dataview/Ghi nguồn. Mục tiêu ~1.000–1.600 từ; chất lượng hơn độ dài; không bịa số liệu hay trích dẫn.

**Yêu cầu giải trừu tượng (từ 2026-12-19):** với khái niệm trừu tượng cao — đặc biệt lập trình, toán học, khoa học máy tính, khoa học/kỹ thuật — phải có mục riêng **`## Giải trừu tượng: ...`** lặn xuống tầng cơ bản nhất cấu thành khái niệm, kèm công thức và ví dụ số tối thiểu:
- **Mô hình/kiến trúc AI:** đến tensor, phép nhân ma trận, softmax, hàm mất mát (mẫu: `Transformer` — Q/K/V, `QKᵀ/√d_k`, multi-head, chi phí `O(n²)` từ hình dạng ma trận).
- **Cấu trúc dữ liệu/thuật toán/CSDL:** đến phép so sánh, bất biến cấu trúc, công thức chi phí, trang đĩa/page, cache line, con trỏ/địa chỉ (mẫu: `Chỉ mục (index, B-tree)`, `Query optimizer`).
- **Bộ nhớ/đồng thời (Arc, Mutex, …):** phải xuống heap/stack, con trỏ và vùng nhớ, hàng đợi/futex, cache coherence và atomic ở tầng CPU/OS; không dừng ở "đếm tham chiếu"/"khoá".
- **Toán học (phạm trù, monoid, monad, …):** phải nêu đối tượng/morphism hoặc phép toán + luật (đơn vị, kết hợp) bằng ký hiệu, rồi kiểm luật trên ví dụ tối thiểu trước khi nói ứng dụng.

**Cách trình bày các tầng (sửa 2026-12-19 sau phản hồi owner):** mục `Các tầng trừu tượng` **không được chỉ là bảng từ khoá**. Mỗi tầng phải là một tiểu mục riêng (`### Tầng k — <tên tầng>`), và mỗi tầng phải trả lời được: (1) tầng này tồn tại để giải quyết vấn đề gì ở tầng trên, (2) cơ chế/công thức cụ thể là gì, (3) nó đổi được gì và trả giá gì, (4) một ví dụ hoặc phép tính nhỏ minh hoạ. Không dùng thuật ngữ mới mà không định nghĩa ngay tại tầng đó; không nhảy từ khái niệm mức cao thẳng tới ứng dụng nếu chưa qua cơ chế.

**Bóc tách theo Paul–Elder:** với khái niệm phức tạp/nhiều thành phần, thêm mục **`## Bóc tách theo 8 thành tố Paul–Elder`** gồm đủ: Mục đích (concept ra đời để giải quyết vấn đề gì), Câu hỏi trọng tâm (câu hỏi mà nó trả lời), Thông tin & bằng chứng (cơ chế/số liệu nào là thật, phần nào chỉ là giả định), Khái niệm nền tảng (các khái niệm cấu thành, định nghĩa lại bằng lời đơn giản), Giả định ngầm (điều gì phải đúng thì concept mới đứng), Suy luận (chuỗi đi từ cơ chế tới hệ quả/không gian đánh đổi), Góc nhìn (góc nhìn kỹ thuật vs góc nhìn khác, giới hạn của cách nhìn đó), Hàm ý & hệ quả (khi nào nên/không nên dùng, sai lầm nếu áp dụng sai). Mẫu tham chiếu: `Transformer`.

---

## 4. Schema frontmatter

### 4.1. Lớp 1 — Khái niệm

```yaml
---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "YYYYMMDDHHmmss"
name: "Tên khái niệm"
skos:prefLabel: "Tên khái niệm"
skos:altLabel:
  - "Tên tiếng Anh"
skos:definition: "Định nghĩa 1–2 câu, chính xác, không lan man."
skos:inScheme: "Philosophy"      # một trong các lĩnh vực chuẩn (mục 5)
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
  skos: "http://www.w3.org/2004/02/skos/core#"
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
| `reviewedBy`, `approvedBy`, `reviewDate` | note theo `_system/policy/policy.yaml` | Bằng chứng rà soát/phê duyệt (đặc biệt cho `evergreen`) |
| `evidence` | note / registry / policy | Danh sách nguồn/bằng chứng cho các khẳng định chính |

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

## 5. Các lĩnh vực chuẩn (`genre` / `skos:inScheme`)

<!-- BEGIN GENERATED:schemes -->
| # | Lĩnh vực (`genre` / `skos:inScheme`) | Mã (`tag`) | ID registry |
|---:|---|---|---|
| 0 | Software Design | `software-design` | `software-design` |
| 0 | Performance Engineering | `performance-engineering` | `performance-engineering` |
| 0 | Personal Computing | `personal-computing` | `personal-computing` |
| 0 | Human-Computer Interaction | `hci` | `human-computer-interaction` |
| 0 | Operating System | `os` | `operating-system` |
| 0 | Design by Contract | `dbc` | `design-by-contract` |
| 0 | Concurrency | `concurrency` | `concurrency` |
| 1 | Computer Science | `cs` | `computer-science` |
| 2 | Programming & Software Engineering | `programming` | `programming` |
| 3 | Artificial Intelligence & LLM | `ai-llm` | `ai-llm` |
| 4 | Data Analytics & Thinking Tools | `data-tools` | `data-tools` |
| 5 | Industrial Automation & Lean | `automation` | `automation` |
| 6 | Philosophy | `philosophy` | `philosophy` |
| 7 | Ontology | `ontology` | `ontology` |
| 8 | Mathematics | `math` | `mathematics` |
| 9 | Linguistics | `linguistics` | `linguistics` |
| 10 | Cognitive Science & Thinking | `thinking` | `thinking` |
| 11 | Neurobiology | `neurobiology` | `neurobiology` |
| 12 | Operations & Organization | `operations` | `operations` |
| 13 | Corporate Governance | `governance` | `governance` |
| 14 | Risk Management | `risk` | `risk` |
| 15 | Economics | `economics` | `economics` |
| 16 | Marketing | `marketing` | `marketing` |
| 17 | Finance & Investing | `investing` | `investing` |
| 18 | Art & Aesthetics | `arts` | `arts` |
| 0 | Inbox | `unclassified` | `inbox` |

Nguồn duy nhất: `_system/registry/vault.yaml`. Không sửa tay danh sách này; chạy `sync`.
<!-- END GENERATED:schemes -->

Ngoại lệ hợp lệ: `Inbox` (chưa phân loại). Danh sách chuẩn định nghĩa **duy nhất** tại `_system/registry/vault.yaml`; `_system/scripts/vault_ops.py sync` sinh lại bảng này, template Templater và `_system/skos-pipeline/schemes.yaml`. Kiểm đồng bộ bằng `vault_ops.py check-sync` — không sửa tay danh sách ở nơi khác.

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
Bản thể học --RELATED--> Ontology (tin học) --NARROWER--> {TBox và ABox, Đồ thị tri thức --NARROWER--> RDF → {RDFS, OWL, SHACL}}
   ← ABOUT -- Phân tích ... Why Agentic Systems Need Ontologies (Paul-Elder)
   ← ABOUT -- Triển khai guardrail ontology cho agent - từ slide tới code
   ← MENTIONS -- Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS
   --CITES--> Clippings/Why Agentic Systems Need Ontologies
   --CITES--> _support/why AI need ontology.txt
```
**Q: "Cơ sở dữ liệu quan hệ đứng ở đâu trong cây?"**
```
Cơ sở dữ liệu quan hệ --NARROWER--> {ACID, Giao dịch phân tán, Mô hình nhất quán, Query optimizer, Chỉ mục (index, B-tree), One size fits all}
   ← ABOUT -- Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres
   --RELATED--> Column store, Stream processing, NoSQL, Lakehouse
Giao dịch phân tán --RELATED--> Đồng thuận phân tán --NARROWER--> {Paxos, Raft}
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
6. **`keywords` chữ thường, không dấu cách.** `genre` và `skos:inScheme` phải lấy từ danh sách lĩnh vực chuẩn (mục 5, sinh từ registry).
7. **Không trùng lặp**: nếu hai note nói cùng một thứ → hợp nhất hoặc `archived` + `related`, tuyệt đối không copy-paste nội dung.
8. **Không đổi tên file** trừ khi tên sai/không còn phản ánh nội dung, và phải cập nhật toàn bộ link trỏ tới.
9. **Không tự commit/push git**, không tự chạy lệnh phá huỷ (`rm`, `git reset --hard`).
10. **Giữ nguyên ngôn ngữ gốc** của nội dung; AI có thể trả lời tiếng Việt dù note tiếng Anh.
11. **Luật do script thực thi:** trước khi báo hoàn tất phải chạy `vault_ops.py sync` và `vault_ops.py audit`/`gate`; dẫn mã thoát và số liệu sinh (`_system/generated/`). Không tự báo "0 lỗi/đã kiểm" bằng lời; không sửa tay số liệu hay file trong `_system/generated/`.

---

## 12. Nợ kỹ thuật đã biết (phải xử lý dần, không được phớt lờ)

### 12.1. Wikilink gãy (kiểm tra bằng script audit)

**Trạng thái 2026-12-18: 0 wikilink gãy** trên vùng nội dung sống (root + `Clippings/`), sau khi audit bỏ qua code block/inline code, tính cả file không phải `.md` (`.txt`, `.png`, `.jpg`) và link kèm đường dẫn (`Clippings/...`, `_support/...`) làm đích hợp lệ. Script audit mẫu nằm ngoài vault (thư mục temp), có thể yêu cầu AI tạo lại. Lần audit 2026-12-15 đã sửa `GraphRAG → [[Prompt Engineering]]` (file 0 byte đã bị xóa, đích đúng là `[[Prompt-Engineering]]`). Ngày 2026-12-18, khi chuẩn hóa `GraphRAG Zero`, đã sửa 19 link dạng `[[nhãn]](url)` thành `[nhãn](url)` và trỏ 3 ảnh sơ đồ về `_support/...`; sau đó audit trở lại 0 lỗi.

Các nhóm từng gãy đã xử lý:

| Nhóm | Cách xử lý |
|---|---|
| Link do note mới tạo (`Prompt Engineering`, `Neurosymbolic AI`, `RPN/AP`, `Quy trình tối ưu hóa dây chuyền`) | Trỏ đúng tên file (`Prompt-Engineering`, `Neurosymbolic-AI`, `RPN-AP`) hoặc dùng alias `[[Tên đầy đủ\|nhãn ngắn]]` |
| Link ví dụ cú pháp (`Tên note`, `file`, `image.png`, `...`, `<% cleanInput %>`) | Nằm trong code block/inline code — không phải link sống, audit bỏ qua |
| Link tới nguồn (`_support/*.txt`, `_source/*`) | Là file thật, không phải link gãy |

Còn lại **không phải link gãy** nhưng cần biết:
- `_support/Signature.md` có frontmatter YAML lỗi (`description: ["...` chứa nháy kép không escape). Vùng `_support/` chỉ đọc — **không sửa**; nếu cần mở note này thì báo người dùng.
- Template `Schema-SKOS-Templater.md` chứa cú pháp Templater `<% ... %>` trong frontmatter — YAML thô không parse được, nhưng Templater render trước khi Obsidian đọc frontmatter, nên không phải lỗi runtime.
- Note tác giả (`schema:Person`) vẫn có thể tạo nếu muốn truy vết theo tác giả; hiện không còn link gãy nào trỏ tới họ.

### 12.2. Khoảng trống khái niệm ưu tiên
**Đã lấp:** `AI Agent`, `Neurosymbolic AI`, `GraphRAG`, `Prompt Engineering`, `Spec-Driven Development`, `Lean`, `PFMECA`, `RPN/AP`, `RDF`, `RDFS`, `OWL`, `SHACL`, `Giả định thế giới đóng`, `Máy trạng thái hữu hạn`, `Ontology (tin học)`, `Cơ sở dữ liệu quan hệ`, `Đồng thuận phân tán`, `Mô hình tảng băng (Iceberg Model)` (3 khái niệm cuối thêm 2026-12-17), và toàn bộ danh sách ưu tiên cũ trong đợt 2026-12-17 (66 khái niệm mới).

**Đợt bổ sung 2026-12-17 (66 khái niệm, 54 `growing` + 12 `seed`)** — chia theo cụm:
- **CSDL & hệ phân tán (23):** `ACID`, `Giao dịch phân tán`, `Mô hình nhất quán`, `Paxos`, `Raft`, `Bakery algorithm`, `Byzantine fault tolerance`, `Replicated state machine`, `Fail-stop`, `Happens-before`, `Đồng hồ logic`, `FLP impossibility`, `Lý thuyết CAP`, `Query optimizer`, `Chỉ mục (index, B-tree)`, `Column store`, `Stream processing`, `Tìm kiếm vector`, `NoSQL`, `Lakehouse`, `One size fits all`, `TLA+ (kiểm chứng mô hình)`, `Chứng minh phân cấp`.
- **Tư duy hệ thống & Lean (8):** `Vòng phản hồi`, `Tồn lượng và dòng`, `Độ trễ`, `Archetype hệ thống`, `Mô thức tư duy`, `Lãng phí (Muda)`, `Năng lực dây chuyền`, `OEE`.
- **AI & LLM (9):** `TBox và ABox`, `Event Sourcing`, `Human-in-the-loop`, `Vòng lặp Perceive–Decide–Act`, `RAG`, `Transformer`, `Embedding`, `MCP (Model Context Protocol)`, `AI Hallucination`.
- **SDD (3):** `Independent Review`, `Gate và Approval`, `Implementation Manifest`.
- **Triết học & nhận thức (5):** `Luân lý học`, `Tư duy phản biện Paul-Elder`, `Giới hạn nhận thức`, `Nhất quán và đầy đủ`, `Epistemic trust`.
- **Nền tảng hình thức (5):** `Lý thuyết đồ thị`, `Lý thuyết dàn (lattice)`, `Phân tích tĩnh (static analysis)`, `Abstract interpretation`, `Lý thuyết kiểu (type theory)`.
- **Điều khiển học & thiết bị (8):** `An toàn máy (interlock, emergency stop)`, `SCADA và HMI`, `OPC UA`, `Biến tần (VFD)`, `Cảm biến – cơ cấu chấp hành`, `Dead time`, `Anti-windup`, `Bộ điều khiển trạng thái (state-space)`.
- **PKM (3):** `PKM`, `Zettelkasten`, `Bộ não thứ hai`.
- **Khác (2):** `Worldbuilding`, `Complex Systems`.

**Còn thiếu / chưa nên tạo Lớp 1:**
- Tên riêng và ví dụ không tạo khái niệm Lớp 1: `Ingres`, `PostgreSQL`, `SQL`, `Spanner`, `MapReduce/Hadoop`, `DBOS`, `Beaver`, tên người (`E. F. Codd`, `Dijkstra`, `Lamport`, `Stonebraker`).
- 8 bài HackerNoon/AWS trong `_source/` chưa chưng cất; `_support/Machine learning QA.txt` (UTF-16LE) chưa chưng cất.
- Chưa có note Lớp 2 thực hành cho SDD (incident/bài học) và điều khiển (một vòng chỉnh định thật); chưa có benchmark OWL reasoner vs SHACL validator.

**Nợ chất lượng còn lại (audit 2026-12-20):** còn **41 khái niệm dưới 450 từ** (cảnh báo `Q-01`), chủ yếu ở các cụm thiết bị/Lean, nghệ thuật và PKM. Đợt 2026-12-18 đã viết sâu **39 + 22 = 61 note**: 39 note Toán học nền/hệ phân tán/điều khiển học/CS hình thức và 22 note AI–LLM/SDD/tư duy hệ thống, đều theo chuẩn 1.200–2.100 từ với đầy đủ ẩn dụ, ví dụ, so sánh, tầng trừu tượng. Các note còn lại ưu tiên theo thứ tự độ ngắn trong `_system/generated/metrics.md` (mục "20 khái niệm ngắn nhất").

### 12.3. Việc chuyển đổi còn treo
- 11 note legacy đã chuyển frontmatter Schema.org/SKOS. Nợ còn lại là **chuẩn hóa trọn vẹn**: thay `status` bằng `creativeWorkStatus`, bỏ `tags`/`aliases` legacy, thêm `about`/`mentions` cho các note Lớp 2 còn thiếu.
- `_source/` có 8 bài HackerNoon/AWS chưa được "chưng cất" thành topic note.
- `Prompt Engineering.md` (0 byte, trùng tên với `Prompt-Engineering.md`) **đã không còn tồn tại** tại thời điểm audit 2026-12-15; link `[[Prompt Engineering]]` đã được trỏ về `[[Prompt-Engineering]]`.
- `_support/Signature.md` có YAML lỗi — vùng chỉ đọc, không tự sửa.

### 12.4. Sai lệch chuẩn đã biết (chấp nhận, không sửa hàng loạt)
- `skos` trong `@context`: **đã chuẩn hoá 2026-12-13** toàn vault (77 note) về `http://www.w3.org/2004/02/skos/core#` bằng `--migrate-context --apply`. Note mới phải dùng IRI chuẩn này; `--migrate-context` idempotent nếu cần chạy lại.
- Nhiều note legacy trộn tiếng Việt/Anh trong cùng frontmatter — không sao, miễn `inLanguage` đúng với thân bài chính.

### 12.5. Nguyên liệu mới và tình trạng chưng cất (cập nhật 2026-12-18)

Đợt bổ sung sau commit `7c8d0b1` đã được chưng cất trong bản 3.3:

- `Clippings/Dancing With Systems.md` — bài luận Donella Meadows (2002), bản dịch tiếng Việt; **đã có 18 block-ID** `^blk-dance-*` (gồm `^blk-dance-14` cho danh sách 14 nguyên tắc, `^blk-dance-illusion`, `^blk-dance-thesis`, …). Đã chưng cất thành note Lớp 2 [[Nhào lộn với hệ thống - Dancing With Systems]] và nằm trong `MOC - Tư duy hệ thống và Công cụ tư duy`.
- `Clippings/Leverage Points Places to Intervene in a System.md` — bản gốc tiếng Việt của bài luận 1999 (CRLF); **đã có 17 block-ID** `^blk-leverage-*` (`^blk-leverage-12` … `^blk-leverage-1`, danh sách 9/12 mục, ví dụ bồn tắm/tồn lượng–dòng, cảnh báo cuối). Cạnh `CITES` đã nối vào [[12 điểm đòn bẩy của Donella Meadows]].
- `_support/Turing Award Winner_ Disagreeing with Google, Postgres, Future Problems _ Mike Stonebraker-en.srt` (3567 dòng thoại) → đã chưng cất thành [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] + khái niệm Lớp 1 [[Cơ sở dữ liệu quan hệ]].
- `_support/Turing Award Winner_ Thinking Clearly, Paxos vs Raft, Working With Dijkstra _ Leslie Lamport-en.txt` (4484 dòng) → đã chưng cất thành [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] + khái niệm Lớp 1 [[Đồng thuận phân tán]].
- `_support/ASC-Iceberg-Model.png` — ảnh mô hình tảng băng; đã được dùng trong khái niệm Lớp 1 [[Mô hình tảng băng (Iceberg Model)]] (nhúng ảnh trong thân bài).
- `_support/Machine learning QA.txt` — hỏi–đáp về học sâu; file **UTF-16LE có BOM**, không phải UTF-8 (đọc bằng `utf-16`, nếu đọc UTF-8 sẽ ra ký tự rác). **Chưa chưng cất** — còn là nguyên liệu mở.

Đợt bổ sung 2026-12-18:

- `GraphRAG Zero.md` — tài liệu Lớp 2 do owner tạo (phân tích bài Microsoft Research theo khung Paul–Elder + mô hình System Dynamics); đã chuẩn hóa frontmatter, trỏ về `[[MOC - AI và Bản thể học]]`, sửa 19 link và 3 ảnh nhúng.
- `_support/Causal Loop Diagram hệ sinh thái AI LLM.png`, `_support/GrarpRAGZero-in-System-Dynamics.jpg`, `_support/Stock–Flow Diagram hệ sinh thái AI LLM.png` — ảnh sơ đồ kèm `GraphRAG Zero.md`; đã commit riêng (owner duyệt protected path P-01) cùng ngày.
- `Pasted image 20261218112600.png` (root) — ảnh chưa được note nào tham chiếu; **còn untracked**, chờ owner quyết định giữ/xoá.

Ghi chú chung: **cả 4 clipping hiện có đều đã có block-ID `^blk-`** (`Why Agentic Systems Need Ontologies` 18 ID; `Dancing With Systems` 18 ID; `Leverage Points` 17 ID; `giá trị nội suy là gì` 9 ID). Vùng `Clippings/` vẫn là **chỉ đọc**; nếu cần thêm block-ID mới phải được người dùng đồng ý.

---

## 13. Bảo trì định kỳ

| Chu kỳ | Việc |
|---|---|
| Mỗi phiên | Cập nhật `dateModified`; thêm note mới vào MOC tương ứng |
| Hàng tuần | Rà `seed` quá 30 ngày → nâng `growing` hoặc `archived`; chạy audit wikilink |
| Hàng tháng | Gộp tag/khái niệm trùng; kiểm tra MOC `hasPart` còn đúng; dọn "Khoảng trống cần lấp" |
| Khi thêm nguồn mới | Luôn điền `source` + lưu bản gốc vào `_source/`/`Clippings/` trước khi viết note Lớp 2 |

**Lệnh kiểm tra chuẩn** (chạy bằng script, không tự báo bằng lời):
- `python -X utf8 _system/scripts/vault_ops.py sync` — sinh lại khối managed trong `AGENTS.md`, template, `schemes.yaml` pipeline và các file `_system/generated/`.
- `python -X utf8 _system/scripts/vault_ops.py audit` — audit luật (mã thoát khác 0 nếu có lỗi), ghi `_system/generated/audit-report.json`.
- `python -X utf8 _system/scripts/vault_ops.py gate` (bí danh `commit-gate`) — **cổng duy nhất** trước commit: `check-sync` + protected paths + `spellcheck` + `audit` (A-xx) + kiểm cấu trúc SKOS của `_system/skos-pipeline` chạy **offline** (V-xx, bỏ V-22/V-23/V-29 vì đã có A-02/A-07/A-06) + nạp lại export JSON-LD bằng rdflib; một báo cáo `audit-report.json` (có mục `pipeline`), một mã thoát. Thêm `--online` (một tham số duy nhất) để chạy thêm bước đối chiếu Wikidata qua mạng: gửi **tên** khái niệm (không gửi nội dung), giãn 1 s/yêu cầu, tự giãn thêm khi gặp HTTP 429, dừng sớm sau 3 lỗi mạng liên tiếp, có bộ nhớ đệm `.skos-cache/`; kết quả chỉ là đề xuất/cảnh báo ghi vào mục `align` của `audit-report.json`, **không bao giờ làm fail gate và không ghi note**. DBpedia không bật mặc định (máy chủ reset TLS).
- `python -X utf8 _system/scripts/vault_ops.py metrics` — cập nhật `metrics.md` / `metrics.json`.
- `python -X utf8 _system/scripts/vault_ops.py rename "Tên cũ" "Tên mới"` — đổi tên an toàn kèm ID ổn định + log + cập nhật wikilink.

---

## 14. Lịch sử thay đổi của file này

| Ngày | Thay đổi |
|---|---|
| 2026-12-07 | Bản 1.0 — mô tả 11 ghi chú gốc theo template `default.md` |
| 2026-12-09 | **Bản 2.0** — viết lại theo hiện trạng: 56 file, kiến trúc 2 lớp + MOC, 17 genre, quy ước `archived`/`canonical`, nợ kỹ thuật, bảo trì. Loại bỏ phần mô tả sai (11 note, `domain`/`cluster` là chuẩn chính). |
| 2026-12-09 | **Bản 2.1** — đổi tên `So sánh tư duy hệ thống.md` → `Tư duy hệ thống và Động lực học hệ thống.md` (7 wikilink đã cập nhật ở 3 file); chuyển `Định lý bất toàn - Godel` sang Lớp 1 (15 khái niệm, 11 note legacy còn lại). |
| 2026-12-09 | **Bản 2.2** — thêm 6 khái niệm Lớp 1 (`RDF`, `RDFS`, `OWL`, `SHACL`, `Giả định thế giới đóng`, `Máy trạng thái hữu hạn`); thêm tài liệu Lớp 2 `Triển khai guardrail ontology cho agent - từ slide tới code`; cập nhật MOC AI và MOC SDD; sửa frontmatter hàng loạt của 4 note SDD/Brandon (canonical/alias/status sai) và identifier lỗi ở 3 note legacy; audit còn **0 wikilink gãy**. |
| 2026-12-12 | **Bản 2.3** — thêm note `PID_controller` + 8 khái niệm điều khiển Lớp 1 stub (`Lý thuyết điều khiển cổ điển`, `Điều khiển phản hồi`, `Hàm truyền`, `Biến đổi Laplace`, `Tiêu chuẩn ổn định Nyquist`, `Smith predictor`, `Integral windup`, `Feed forward`, `Gain scheduling`, `Điều khiển tầng (cascade control)`, `Phương pháp Ziegler–Nichols`, `PLC`, `DCS`); chuẩn hóa UTF-8 ký tự trong `PID_controller.md`; cập nhật quy mô vault: 89 file, 43 L1, 18 L2; **0 wikilink gãy**. |
| 2026-12-12 | **Bản 2.4** — thêm lĩnh vực `18. Art & Aesthetics — arts` vào 3 nơi cứng (AGENTS.md, template, Dashboard); đổi tên `Dong_chay_lich_su_nghe_thuat_the_gioi.md` → `Dòng chảy lịch sử nghệ thuật thế giới.md`; viết lại frontmatter theo chuẩn Schema.org + SKOS của vault (`@type` mảng, `skos:broader/narrower/related` wikilink, `skos:inScheme`, `identifier`, `creativeWorkStatus`, `dateModified` ISO 8601); neo vào `Triết học` qua `skos:broader` và `[[Bản thể học]]` qua `skos:related`; **0 wikilink gãy**. |
| 2026-12-12 | **Bản 2.5** — tạo 9 note L1 cho các thời kỳ nghệ thuật (`Nghệ thuật tiền sử và Cổ đại`, `Nghệ thuật Trung đại`, `Phục hưng`, `Baroque`, `Rococo và Tân cổ điển`, `Lãng mạn và Hiện thực`, `Ấn tượng và Hậu ấn tượng`, `Hiện đại`, `Đương đại`); tạo `MOC - Nghệ thuật và Văn hóa` (4 MOC tổng cộng); chuyển HTML (``, `<a>`, `<div>`, `<figure>`) sang Markdown trong note chính; thêm `## Related Notes & Concepts` + dataview; neo 10 note vào MOC qua `isPartOf`; quy mô vault: 98 file, 52 L1, 18 L2, 4 MOC; **0 wikilink gãy**. |
| 2026-12-12 | **Bản 2.6** — tạo note `Thiết kế công nghiệp` (giao điểm Nghệ thuật & Kỹ thuật); thêm vào `MOC - Nghệ thuật và Văn hóa` (`hasPart` 11 note) và liên kết ngang với `MOC - Tự động hóa và Lean` qua `Related`; cập nhật cây phân cấp `ART & AESTHETICS`; quy mô vault: 100 file, 53 L1, 18 L2, 4 MOC; **0 wikilink gãy**. |
| 2026-12-13 | **Bản 2.7** — sửa nợ tài liệu: §2 "18 → 20 tài liệu Lớp 2", "17 → 18 lĩnh vực" (kèm template + Dashboard). Triển khai subsystem vault-native theo `03_spec.md`: `schemes.yaml` (18 + Inbox), module `iri`, `vault_model`, `adapter`, `vault_exporter`, `aligner`; op `set_mapping_value` (migrate `@context`); deny list cứng khi `--apply`; 28 quy tắc V-xx; cờ CLI `--export-vault/--check-export/--migrate-context/--align/--approve-all/--yes`; mã thoát §15. Pipeline: **227 test pass**. |
| 2026-12-13 | **Bản 2.8** — dọn hệ thống template: **chỉ giữ `Schema-SKOS-Templater.md`**, xoá 4 template lỗi thời (`schema-skos-concept.md`, `schema-skos-note.md`, `SchemaOrg-Templater.md`, `default.md`). Sửa `@context.skos` → `http://www.w3.org/2004/02/skos/core#` (khớp migration); bỏ khối JSON-LD nhúng trùng-lặp trong template để frontmatter là nguồn duy nhất. |
| 2026-12-15 | **Bản 2.9** — thêm 5 khái niệm Lớp 1 liên kết thành một chuỗi lập luận: `Lý thuyết tập hợp`, `Lý thuyết phạm trù` (Mathematics); `Datalog` (broader: Hệ thống hình thức), `CFG (Control Flow Graph)`, `Polonius của Rust Borrow checker` (broader: Datalog) — ba note sau `inScheme: Computer Science`. Tạo MOC thứ 5 `MOC - Nền tảng hình thức và Phân tích chương trình` (12 note) gom cụm toán học nền + phân tích chương trình trước đây không có MOC; thêm `Datalog` vào `MOC - AI và Bản thể học` (bảng 1b, `hasPart`, `about`, đường đọc) và liên kết ngang hai MOC. Quy mô: 112 file `.md`, 58 L1, 20 L2, 5 MOC; **0 wikilink gãy** trong 6 file mới. |
| 2026-12-15 | **Bản 3.0** — audit toàn vault + lấp khoảng trống MOC: (1) tạo 3 MOC cho các cụm trước đây không có MOC — `MOC - Điều khiển học và Tự động hoá` (14 note), `MOC - Tư duy hệ thống và Công cụ tư duy` (5 note), `MOC - Triết học và Nhận thức luận` (4 note); (2) nối `MOC - AI và Bản thể học` với `Prompt-Engineering`, `GraphRAG`, `spec_skos_schema_pipeline`, bỏ link nguồn `Clippings/` khỏi `hasPart`; (3) thêm `Spec-Driven-Development` (khái niệm) vào MOC SDD để hết mồ côi; (4) điền `isPartOf` cho 13 tài liệu Lớp 2 trước đây để trống, `about`/`mentions`/`keywords` cho 3 tài liệu legacy; (5) sửa link gãy `GraphRAG → Prompt-Engineering`, viết lại `skos:definition` placeholder và đổi `skos:inScheme` của GraphRAG sang AI & LLM; (6) `archived` bản Brandon Sanderson rút gọn (canonical là bản dài). Kết quả: **77/78 note nội dung thuộc ít nhất một MOC** — ngoại lệ duy nhất là note đã `archived`; 0 wikilink gãy; `vault_checker` không còn V-14/V-27. Quy mô: 115 file `.md`, 58 L1, 20 L2, 8 MOC. Tồn đọng ghi ở §12.2 (27 note `seed`, 7 lĩnh vực chưa dùng, `Ontology` chưa có note). |
| 2026-12-17 | **Bản 3.2** — audit sau đợt thêm file mới (commit gần nhất `7c8d0b1`): không có note Lớp 1/Lớp 2/MOC mới ở root; thêm 2 clipping Meadows (`Clippings/Dancing With Systems.md`, `Clippings/Leverage Points Places to Intervene in a System.md`) và 4 file `_support/` (2 transcript Turing Award, `ASC-Iceberg-Model.png`, `Machine learning QA.txt` UTF-16). Kết quả kiểm tra: 59 L1, 20 L2, 8 MOC + dashboard; 0 wikilink gãy vùng sống; 0 note mồ côi MOC (trừ bản Brandon `archived`); 0 note thiếu `dateCreated`/`dateModified`; 0 scheme/genre sai; `broader/narrower` đối xứng 0 lỗi mới (8 cặp bất đối xứng cũ tồn tại); 118 file `.md`. Đã nối `12 điểm đòn bẩy của Donella Meadows` với clipping gốc (CITES) và ghi nguyên liệu mới chưa chưng cất ở §12.5 + gaps của `MOC - Tư duy hệ thống và Công cụ tư duy`. |
| 2026-12-15 | **Bản 3.1** — tách hai nghĩa của "ontology": tạo note Lớp 1 `Ontology (tin học)` (`inScheme: Ontology`, top concept — `broader: []`, `narrower: [[Đồ thị tri thức]]`, `related: Bản thể học, RDF, RDFS, OWL, SHACL`); `Bản thể học` giữ `Philosophy` (nghĩa triết học), bỏ `narrower: Đồ thị tri thức`, chuyển sang `related` với note kỹ thuật. Cập nhật `Đồ thị tri thức` (broader → `Ontology (tin học)`), `RDF`/`RDFS`/`SHACL`/`GraphRAG`/`AI-Agent`/`Neurosymbolic-AI` (related + sửa `broader` sai của Neurosymbolic-AI về `Trí tuệ nhân tạo`), `about` của 2 tài liệu L2 (Phân tích Paul-Elder, Triển khai guardrail), `MOC - AI và Bản thể học` (25 note, callout phân biệt hai note), `MOC - Triết học và Nhận thức luận` (đóng gap lĩnh vực `Ontology`), template (nhãn lĩnh vực 7), `schemes.yaml` (prefLabel vi), AGENTS §3.1/§5/§8.2. Hết cảnh báo `V-30 ontology: 0 top concept`. Quy mô: 116 file `.md`, 59 L1, 20 L2, 8 MOC; 7 lĩnh vực chưa có khái niệm Lớp 1 (Linguistics, Cognitive Science & Thinking — có 1 tài liệu, Operations & Organization, Corporate Governance, Economics, Marketing, Finance & Investing). |
| 2026-12-17 | **Bản 3.3** — chưng cất toàn bộ nguyên liệu mới: (1) tạo 3 khái niệm Lớp 1 — `Cơ sở dữ liệu quan hệ` (top concept CS), `Đồng thuận phân tán` (broader: `Máy trạng thái hữu hạn`), `Mô hình tảng băng (Iceberg Model)` (broader: `Tư duy hệ thống`, nhúng `_support/ASC-Iceberg-Model.png`); (2) tạo 3 tài liệu Lớp 2 — `Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres`, `Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra`, `Nhào lộn với hệ thống - Dancing With Systems` (trích dẫn block-ID clipping); (3) tạo MOC thứ 9 `MOC - Cơ sở dữ liệu và Hệ phân tán`; cập nhật `MOC - Tư duy hệ thống và Công cụ tư duy` (7 note) + các MOC liên quan; (4) thêm block-ID vào 3 clipping thiếu: Dancing 18 ID, Leverage Points 17 ID (giữ CRLF), `giá trị nội suy là gì` 9 ID → cả 4 clipping đều có block-ID; (5) dọn nợ: đồng bộ `tags` = `keywords` cho 6 note lệch; đổi `identifier` dashboard trùng note Brandon archived; bổ sung `skos:narrower` cho 8 cặp broader/narrower bất đối xứng cũ + cặp mới `Máy trạng thái hữu hạn` → `Đồng thuận phân tán` (sửa `Triết học`, `Trí tuệ nhân tạo`, `Đồ thị tri thức`, `Tư duy hệ thống`, `Lean`, `PFMECA`, `RPN/AP`, `Mô hình ngôn ngữ lớn`, `Máy trạng thái hữu hạn`) → 0 cặp bất đối xứng. Kiểm tra: 62 L1, 23 L2, 9 MOC + dashboard; 130 file `.md`; 0 wikilink gãy thực; 0 note mồ côi MOC (trừ bản Brandon `archived`); 0 trùng identifier; 0 scheme/genre sai; 0 `keywords != tags`; 0 asymmetric broader/narrower; `vault_checker` giữ nguyên 20 findings (không xấu đi). |
| 2026-12-17 | **Bản 3.4** — bổ sung **66 khái niệm Lớp 1** còn thiếu (54 `growing`, 12 `seed`) theo 9 cụm: CSDL/truy vấn (ACID, Query optimizer, Chỉ mục, Giao dịch phân tán, Mô hình nhất quán, One size fits all, Column store, Stream processing, NoSQL, Lakehouse, Tìm kiếm vector); phân tán & hình thức (Paxos, Raft, Bakery algorithm, Byzantine fault tolerance, Replicated state machine, Fail-stop, Happens-before, Đồng hồ logic, FLP impossibility, Lý thuyết CAP, TLA+, Chứng minh phân cấp); tư duy hệ thống & Lean (Vòng phản hồi, Tồn lượng và dòng, Độ trễ, Archetype hệ thống, Mô thức tư duy, Lãng phí (Muda), Năng lực dây chuyền, OEE); AI (Transformer, Embedding, RAG, AI Hallucination, TBox và ABox, Event Sourcing, Human-in-the-loop, Vòng lặp Perceive–Decide–Act, MCP); SDD (Independent Review, Gate và Approval, Implementation Manifest); triết học/nhận thức (Luân lý học, Tư duy phản biện Paul-Elder, Giới hạn nhận thức, Nhất quán và đầy đủ, Epistemic trust); hình thức (Lý thuyết đồ thị, Lý thuyết dàn (lattice), Phân tích tĩnh (static analysis), Abstract interpretation, Lý thuyết kiểu (type theory)); điều khiển/thiết bị (An toàn máy, SCADA và HMI, OPC UA, Biến tần (VFD), Cảm biến – cơ cấu chấp hành, Dead time, Anti-windup, Bộ điều khiển trạng thái (state-space)); PKM (PKM, Zettelkasten, Bộ não thứ hai); Worldbuilding, Complex Systems. Đổi `CFG (Control Flow Graph)` broader → `Lý thuyết đồ thị`; thêm `skos:narrower` + dòng "Khái niệm hẹp hơn" cho 15 note cha; cập nhật 9 MOC (hasPart, bảng, about, tick toàn bộ gap tương ứng, thêm Worldbuilding vào MOC Nghệ thuật); cập nhật AGENTS §2, §3.1 (cây 128 khái niệm + phân bố lĩnh vực), §3.3, §8.2, §12.2. Kiểm tra: **128 L1, 23 L2, 9 MOC + dashboard; 196 file `.md`; 0 trùng identifier; 0 scheme/genre sai; 0 `keywords != tags`; 0 asymmetric broader/narrower; 0 note mồ côi MOC (trừ Brandon archived); 0 wikilink gãy thực (2 cảnh báo là ví dụ `[[...]]` trong inline code của `Cách ghi chú bằng Obsidian`)**. |
| 2026-12-18 | **Bản 3.5** — kiến trúc vận hành một nguồn sự thật: thêm `_system/registry/vault.yaml` (18 lĩnh vực + Inbox, lớp, trạng thái, đường dẫn bảo vệ; ID ổn định), `_system/policy/policy.yaml` (actor/role/approval/evidence + luật P-01..P-04), `_system/scripts/vault_ops.py` (`sync`, `check-sync`, `metrics`, `audit`, `gate`, `rename`); `_system/generated/` là output chỉ đọc. AGENTS.md bỏ bảng/cây số liệu viết tay: §2 dùng managed block sinh metrics, §5 sinh bảng lĩnh vực, template `Schema-SKOS-Templater.md` sinh khối schemes, `schemes.yaml` sinh lại từ registry. Viết sâu **39 note** (1.200–2.100 từ/note, đủ bố cục Định nghĩa → Ẩn dụ → Tầng trừu tượng → Ví dụ → So sánh → Ứng dụng → Sai lầm thường gặp): 9 note Toán học/CS nền (Logic toán học, Hệ tiên đề hình thức, Hệ thống hình thức, Số học Peano, Nhất quán và đầy đủ, Chứng minh phân cấp, Lý thuyết đồ thị, Lý thuyết dàn, Lý thuyết kiểu) + 12 note hệ phân tán (Paxos, Raft, FLP, CAP, Happens-before, Đồng hồ logic, Bakery, BFT, Replicated state machine, Fail-stop, TLA+, Giao dịch phân tán) + 14 note điều khiển học (Biến đổi Laplace, Hàm truyền, Nyquist, Điều khiển phản hồi, Ziegler–Nichols, Smith predictor, Dead time, Integral windup, Anti-windup, Feed forward, Gain scheduling, Điều khiển tầng, Bộ điều khiển trạng thái, Lý thuyết điều khiển cổ điển) + 4 note CS hình thức (Máy trạng thái hữu hạn, Abstract interpretation, Phân tích tĩnh, Giả định thế giới đóng). Nâng `Chứng minh phân cấp` và `Điều khiển tầng` seed → growing. Chuẩn hóa `GraphRAG Zero` (L2 mới): sửa 19 `[[...]](url)` → `[...](url)`, ảnh `_support/...`, đồng bộ `keywords`/`tags`, thêm `mentions`, `isPartOf`, đưa vào `MOC - AI và Bản thể học`. Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; còn 76 cảnh báo Q-01 (khái niệm <450 từ) và 9 P-03 (evergreen thiếu evidence). Quy mô sinh tự động: **200 file `.md`, 164 note root, 128 L1, 24 L2, 9 MOC, 1 dashboard**. Sau đó commit riêng 3 ảnh sơ đồ `_support/` cho `GraphRAG Zero` (owner duyệt P-01) và rà soát lại AGENTS.md (bổ sung nợ 76 `Q-01`, cập nhật §12.1/§12.5, MOC AI có `GraphRAG Zero`). |
| 2026-12-18 | **Bản 3.6** — viết sâu tiếp **22 khái niệm** (1.300–2.100 từ/note, đủ bố cục): nhóm AI nền tảng (`Trí tuệ nhân tạo`, `Mô hình ngôn ngữ lớn`, `Transformer`, `Embedding`), nhóm truy hồi/tri thức (`RAG`, `GraphRAG`, `Tìm kiếm vector`, `Đồ thị tri thức`, `AI Hallucination`), nhóm agent/giao thức (`Prompt-Engineering`, `AI-Agent`, `MCP (Model Context Protocol)`, `Neurosymbolic-AI`), nhóm SDD/tư duy (`Spec-Driven-Development`, `Tư duy phản biện Paul-Elder`, `Tư duy hệ thống`, `Động lực học hệ thống`), nhóm system dynamics (`Vòng phản hồi`, `Tồn lượng và dòng`, `Độ trễ`, `Archetype hệ thống`, `Mô thức tư duy`). Kiểm tra bằng script: 22/22 note chỉ đổi `dateModified` trong frontmatter, `audit` **0 errors**, 0 wikilink gãy; cảnh báo `Q-01` giảm **76 → 54** (còn 9 `P-03`). Quy mô không đổi: 200 file `.md`, 164 note root, 128 L1, 24 L2, 9 MOC, 1 dashboard. |
| 2026-12-19 | **Bản 3.7** — thêm chuẩn **giải trừu tượng** tại §3.5: khái niệm trừu tượng cao (lập trình/toán/khoa học) phải lặn xuống phép toán/cấu trúc cơ bản nhất kèm công thức và ví dụ số tối thiểu. Áp dụng ngay: (1) `Transformer` bổ sung mục "Giải trừu tượng: từ attention xuống phép nhân ma trận" — `Q = X·W_Q`, `S = QKᵀ/√d_k`, softmax, causal mask, multi-head, FFN, LayerNorm, PE, ví dụ số 2 chiều, chi phí `O(n²·d)` và KV cache; (2) viết sâu `Chỉ mục (index, B-tree)` — bất biến cây, fan-out 500 → 4 tầng cho 10⁹ khoá, page 8 KB/buffer pool/cache line/địa chỉ trang, tách nút và ví dụ chèn/tìm; (3) viết sâu `Query optimizer` — đại số quan hệ, selectivity `1/NDV`, chi phí nested loop/hash/merge join, quy hoạch động Selinger, ví dụ 10⁶ bộ và sai số ước lượng. Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` **54 → 52**; `P-03` giữ 9. |
| 2026-12-19 | **Bản 3.8** — viết sâu 3 khái niệm CSDL theo chuẩn giải trừu tượng §3.5: `ACID` (mô hình `S: Khoá→Giá trị`, WAL với LSN/redo/undo, steal/no-force, đồ thị ưu tiên không chu trình ⇔ conflict-serializable, 2PL, MVCC snapshot, ví dụ chuyển khoản crash trước/sau commit); `Mô hình nhất quán` (lịch thao tác, thứ tự thời gian thực vs chương trình, đặc tả thanh ghi, linearizability → sequential → causal → eventual, happens-before, cạm bẫy `R+W>N`, 3 lịch ví dụ phân biệt từng mô hình); `Event Sourcing` (`S_{t+1} = δ(S_t, e_t)`, `fold(δ, S_0, log)`, tính xác định/đầy đủ của δ, snapshot + replay đuôi, idempotency/dedup, thứ tự theo partition, ví dụ tài khoản 0→100→70→120 và sự kiện bù). Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` **52 → 49**; `P-03` giữ 9. |
| 2026-12-19 | **Bản 3.9** — viết sâu 3 khái niệm dữ liệu theo chuẩn giải trừu tượng: `Column store` (layout cột, công thức I/O `N·S` vs `N·s_k` → 1 TB vs 48 GB cho 10⁹ hàng, dictionary/RLE/delta, zone map min/max, vectorised execution trên cache line/SIMD, delta store cho ghi); `Stream processing` (`S_{t+1}=δ(S_t,e_t)` theo khoá, gán cửa sổ tumbling/sliding/session, watermark `W = max_ts − Δ`, tổng hợp dần `(sum,count)` thay vì giữ avg, exactly-once = checkpoint + sink idempotent/2PC, ví dụ cảm biến có late event); `NoSQL` (bốn họ dưới dạng cấu trúc: hash map bền, cây JSON, sparse row + LSM-tree với WAL/memtable/SSTable/bloom filter/compaction, danh sách kề index-free adjacency; ví dụ 10 triệu đơn hàng và duyệt 3 bước). Nâng `Column store`, `Stream processing` seed → growing. Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` **49 → 46**; `P-03` giữ 9. |
| 2026-12-19 | **Bản 3.10** — viết sâu 3 khái niệm theo chuẩn giải trừu tượng: `Lakehouse` (bảng = tập file Parquet + transaction log, snapshot là fold của log giống Event Sourcing, optimistic concurrency, file/block pruning bằng min-max, chi phí file nhỏ `bytes + c·số file`, time travel vs xoá vật lý); `One size fits all` (hàm chi phí `Cost_A(W) = Σ f_i·c_A(op_i)`, ví dụ số hai chiều tải đảo kết luận row/column, chi phí tách hệ = đồng bộ + vận hành, chuyên biệt thắng nhờ chênh bậc phép toán); `TBox và ABox` (interpretation `I = (Δ^I, ·^I)`, `C^I ⊆ Δ`, `r^I ⊆ Δ×Δ`, constructor `⊓/⊔/¬/∃/∀` theo tập hợp, tableau mở rộng, OWA vs CWA, ví dụ suy ra GrandParent và inconsistent). Nâng `Lakehouse`, `One size fits all` seed → growing. Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` **46 → 43**; `P-03` giữ 9. |
| 2026-12-19 | **Bản 3.11** — sau phản hồi của owner rằng phần deep dive còn sơ sài/bảng từ khoá: nâng chuẩn §3.5. (1) Mục `Các tầng trừu tượng` không được chỉ là bảng; mỗi tầng là tiểu mục `### Tầng k — ...` và phải trả lời: giải quyết vấn đề gì ở tầng trên, cơ chế/công thức, đổi được gì–trả giá gì, ví dụ/phép tính nhỏ; không dùng thuật ngữ chưa định nghĩa. (2) Với khái niệm phức tạp thêm `## Bóc tách theo 8 thành tố Paul–Elder` (Purpose, Question, Information, Concepts, Assumptions, Inferences, Point of view, Implications). Áp dụng ngay cho `Transformer`: viết lại 5 tầng thành 5 tiểu mục giải thích (nén ngữ cảnh vs RNN, Q/K/V như tra cứu mềm, 3 tính chất đại số của attention, chi phí từ hình dạng ma trận/prefill–decode, từ kiến trúc tới hệ thống tri thức) + mục 8 thành tố Paul–Elder. Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` giữ 43; `P-03` giữ 9. |
| 2026-12-20 | **Bản 3.12** — viết sâu 2 khái niệm điều khiển công nghiệp theo chuẩn Paul–Elder: `PLC` (vòng quét scan cycle: đọc đầu vào → thực thi chương trình → ghi đầu ra → housekeeping; IEC 61131-5 ngôn ngữ LD/ST/FBD/SFC/IL; cách ly quang, watchdog, scan time và chi phí từ hình dạng ma trận; ví dụ dây chuyền lắp ráp và so sánh PLC vs PC vs DCS) và `DCS` (kiến trúc 4 tầng: trường/điều khiển/điều phối/thông tin; tag database duy nhất; dự phòng nhiều cấp; sựu đồ nhiệt độ thùng đậu; so sánh DCS vs PLC vs SCADA). Nâng `PLC`, `DCS` seed → growing. Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` giảm **43 → 41**; `P-03` giữ 9. |
| 2026-12-20 | **Bản 3.13** — viết sâu `SCADA và HMI` theo chuẩn Paul–Elder: kiến trúc 4 tầng (hiện trường/tuyên truyền/trung tâm/giao diện), RTU/PLC, HMI, ưu tiên alarm, bảo mật; ví dụ hệ thống cấp nước thành phố với sự cố van kín; so sánh SCADA vs DCS vs PLC vs HMI. Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` giảm **41 → 40**; `P-03` giữ 9. |
| 2026-12-20 | **Bản 3.14** — viết sâu `Biến tần (VFD)` theo chuẩn Paul–Elder: cấu trúc rectifier → DC link → inverter, quan hệ V/f, affinity laws (công suất ∝ lập phương tốc độ), sóng hài/dv/dt và cable shielded, ví dụ bơm 15 kW (1500 → 750 vòng/phút, 15 kW → 1,9 kW), so sánh VFD vs van tiết lưu vs bật/tắt vs soft starter. Nâng `VFD` seed → growing. Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` giảm **40 → 39**; `P-03` giữ 9. |
| 2026-12-20 | **Bản 3.15** — viết sâu 3 khái niệm triết học theo chuẩn Paul–Elder: `Nhận thức luận` (ba điều kiện tri thức: niềm tin + chân lý + biệnciam; ba nguồn gốc: kinh nghiệm/lý tính/chứng thực trực tiếp; giới hạn tri thức; ví dụ thuốc giảm 90% triệu chứng; bóc tách 8 thành tố Paul–Elder), `Triết học` (bốn trụ cột: bản thể học, nhận thức luận, logic, luân lý học; phương pháp phân tích khái niệm và thử nghiệm suy nghĩ; vai trò tầng gốc trong vault; ví dụ AI Agent chẩn đoán y tế; bóc tách 8 thành tố Paul–Elder), `Luân lý học` (ba tầng: mô tả/chuẩn tắc/ứng dụng; ba truyền thống: hệ quả luận/nghĩa vụ luận/đức hạnh luận; ứng dụng vào AI Agent và guardrail ontology; ví dụ phân phối nguồn cấp cứu khủng hoảng; bóc tách 8 thành tố Paul–Elder). Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `Q-01` giảm **39 → 36**; `P-03` giữ 9. |
| 2026-12-20 | **Bản 3.16** — tích hợp kiểm tra chính tả codespell vào quy trình CI/CD: tạo `.codespell_ignore.txt` (danh sách từ tiếng Việt và tên riêng không phải lỗi), thêm lệnh `vault_ops.py spellcheck` và thêm bước `spellcheck` vào `gate`. Sửa 32 lỗi chính tả trong 13 file (Archiv→Archive, Implemetation→Implementation, Intergrated→Integrated, Pugin→Plugin, TRu→True, Whit→With, alle→all, falso→false, artic→arctic, Mattern→Pattern, Pease→Peace, momentos→moments). Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy; `spellcheck` **OK**; `gate` **PASS**; `Q-01` giữ 36; `P-03` giữ 9. |
| 2026-12-22 | **Bản 3.17** — mở rộng mạng lưới khái niệm theo chuỗi trừu tượng và mô phỏng: (1) tạo **6 khái niệm Lớp 1** — `Emergence` (3 đặc điểm định danh, boids, kẹt xe phantom, weak/strong, đột sinh giả), `Thang trùu tính Hayakawa` (**kích hoạt lĩnh vực Linguistics** trước đây 0 khái niệm), `Problem Domain và Solution Domain`, `Refactoring`, `Separation of Concerns`, `Cellular Automata` (Game of Life, double buffering, CA vs ABM vs SD); (2) đối xứng hoá `Complex Systems` (narrower: ABM, GA, CA, Emergence) và `Programming` (narrower: PD/SD, Refactoring, SoC) để hết lỗi `A-08`; (3) tạo **tài liệu Lớp 2** `Đồ thị khai báo và đồ thị đột sinh` — giải thích vì sao `gate` PASS + 0 errors vẫn không thấy liên hệ ngữ nghĩa: phân biệt đồ thị khai báo (hữu hạn, kiểm được) với đồ thị đột sinh (vô hạn, phải diễn giải), chứng minh loại trừ mọi bộ dò từ vựng, chẩn đoán bằng System Dynamics (thiếu vòng tăng cường R1, archetype Shifting the Burden / Fixes that Fail, độ trễ, Ashby requisite variety, thang đòn bẩy) và Paul–Elder (8 thành tố, 9 chuẩn, 3/8 phẩm chất); (4) nối `Abstract interpretation` ↔ `Abstraction` ↔ `Problem Solving` ↔ `Thang trùu tính Hayakawa` ↔ nghệ thuật trừu tượng (`Hiện đại`) — cầu liên ngành Kandinsky ↔ Cousot; (5) cập nhật 2 MOC (`Emergence` vào MOC Tư duy hệ thống; 5 note còn lại vào MOC Nền tảng hình thức) + tick gap "so sánh tư duy hệ thống vs Paul-Elder". Kiểm tra bằng script: `audit` **0 errors**, 0 wikilink gãy, `spellcheck` **OK**, `gate` **PASS**; `Q-01` giữ 36, `P-03` giữ 9. Quy mô sinh tự động: **224 file `.md`, 186 note root, 144 L1, 30 L2, 9 MOC, 1 dashboard**. |
| 2026-12-22 | **Bản 3.18** — trưng cất cầu Kandinsky–Cousot thành **khái niệm Lớp 1** `Cầu Kandinsky-Cousot` (narrower của `Abstraction`, inScheme `Cognitive Science & Thinking`): mẫu cấu trúc chung giữa nghệ thuật trừu tượng biểu cảm (Kandinsky) và diễn giải trừu tượng (Cousot) — chiếu từ không gian giàu xuống không gian thô, bảo toàn tính chất cần giữ, chấp nhận chi phí mất thông tin. Deep dive 5 tầng trừu tượng + 5 ví dụ số/cảm giác + so sánh bảng + Paul–Elder (8 thành tố/9 chuẩn/8 phẩm chất). Nối vào 2 MOC (`Nghệ thuật và Văn hóa`, `Nền tảng hình thức`) và 7 note liên quan (`Hiện đại`, `Abstract interpretation`, `Abstraction`, `Thang trùu tính Hayakawa`, `Problem Solving`, `Đồ thị khai báo...`, `Giới hạn nhận thức`). Gate PASS: audit 0 errors, spellcheck OK. Quy mô: 225 file, 187 root, 145 L1. |
| 2026-12-23 | **Bản 3.19** — rà soát chính pipeline audit rồi sửa mọi lỗi nó báo. (1) **Phát hiện:** commit `656d76c` (message chỉ nói về bài Deutsch) thực chất thêm 154 file (≈150 khái niệm Lớp 1 dạng khung, nhiều mục còn `[Cần bổ sung]`), định dạng lại YAML của 171 note cũ (đã so sánh dữ liệu: nội dung tương đương), thêm 7 lĩnh vực vào registry (Software Design, Performance Engineering, Personal Computing, Human-Computer Interaction, Operating System, Design by Contract, Concurrency) và sửa `parse_fm`; repo không có hook/CI nên gate không chặn được commit, trạng thái đó chứa 708 lỗi audit (1.015 lỗi theo script đã vá). (2) **Vá `vault_ops.py`, chỉ siết chặt, 0 lỗi cũ biến mất:** tập đích link chỉ gồm note `.md` cộng tệp đính kèm có đuôi tường minh (trước đây gồm ~1.570 file môi trường Python của `_system/skos-pipeline`); A-09 quét thêm link trong frontmatter; luật mới A-11 (khóa frontmatter bắt buộc theo registry, bắt `skos.related`/`skos.narrower` sai dấu; note `archived` được miễn) và A-12 (danh sách lồng nhau ở khóa liên kết); `spellcheck` tìm codespell qua PATH, bỏ cờ `-S` làm rơi file đầu danh sách, và `gate` ghi rõ khi spellcheck bị bỏ qua. (3) **Sửa nội dung (158 note):** 51 link đổi hướng sang note tương đương (giữ chữ hiển thị), 508 tham chiếu tiến chuyển thành văn bản thường, 330 đích gãy duy nhất được ghi vào mục "Khoảng trống cần lấp" của 6 MOC; 46 note đổi khóa `skos.*` → `skos:*`; 11 quan hệ narrower không đối xứng hạ xuống related. Không tạo note rỗng (§12.2). (4) **MOC:** tạo 3 MOC mới — `Thiết kế phần mềm và Lập trình hướng đối tượng`, `Lập trình đồng thời và Mô hình Actor`, `Hệ điều hành và Hiệu năng hệ thống` — thêm 14 note vào `Cơ sở dữ liệu và Hệ phân tán` (mục 1e chịu lỗi) và 3 note hub lĩnh vực vào MOC AI/Tư duy/Nền tảng; 150 note không còn nằm ngoài MOC. Cảnh báo `Q-01` còn 137 (101 là khung mới) và `P-03` còn 9, không đổi. Kiểm tra bằng script: xem kết quả `sync`/`audit`/`gate` của phiên này. |
| 2026-12-23 | **Bản 3.20** — hợp nhất audit và skos-pipeline thành một quy trình (`gate`); `aligner` không còn nuốt lỗi: mọi kết cục thành finding kèm lý do (`ALIGN-NONE/AMBIG/NET/ABORT/ERR/CONFLICT/REVIEW/SUMMARY`), khớp chỉ theo nhãn là `ALIGN-REVIEW` không kèm bản vá (ca thật: "bản thể học" khớp nghĩa tin học trên Wikidata). Sửa V-04 (không gán `type: concept` cho note có `@type`), V-30 (scheme trống = Info), exporter (tên note chính xác thắng altLabel: 579 → 500 cạnh bỏ, đều có lý do), 2 test lệch số 19 scheme. Pipeline: 249 test pass. Bổ sung `gate --online` (align Wikidata, giãn nhịp thích ứng 429, dừng sớm, chỉ đề xuất). |

---

*Đây là hiến pháp vận hành của vault `hoang's vault`. Nếu cấu trúc vault thay đổi (thêm lớp note, đổi schema, thêm thư mục), cập nhật file này **cùng lúc** với thay đổi — đừng để lệch như bản 1.0.*
