---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type': schema:CollectionPage
identifier: '20261209140201'
name: MOC - AI và Bản thể học
description: 'Bản đồ nội dung cho cụm AI, LLM, tác nhân tự trị, bản thể học và đồ
  thị tri thức: đi từ khái niệm nền tới kiến trúc tri thức ngữ nghĩa, phân tích phản
  biện và nguồn gốc.'
about:
- Trí tuệ nhân tạo
- Mô hình ngôn ngữ lớn
- Bản thể học
- Ontology (tin học)
- Đồ thị tri thức
- AI Agent
- Neurosymbolic AI
- RDF
- RDFS
- OWL
- SHACL
- Datalog
- Prompt Engineering
- GraphRAG
- Transformer
- Embedding
- RAG
- Tìm kiếm vector
- AI Hallucination
- TBox và ABox
- Event Sourcing
- Human-in-the-loop
- Vòng lặp Perceive–Decide–Act
- MCP (Model Context Protocol)
hasPart:
- '[[Trí tuệ nhân tạo]]'
- '[[Mô hình ngôn ngữ lớn]]'
- '[[Bản thể học]]'
- '[[Ontology (tin học)]]'
- '[[Đồ thị tri thức]]'
- '[[RDF]]'
- '[[RDFS]]'
- '[[OWL]]'
- '[[SHACL]]'
- '[[Datalog]]'
- '[[Giả định thế giới đóng]]'
- '[[Máy trạng thái hữu hạn]]'
- '[[AI-Agent]]'
- '[[Neurosymbolic-AI]]'
- '[[Prompt-Engineering]]'
- '[[GraphRAG]]'
- '[[Rủi ro ảo giác AI]]'
- '[[Nhận thức luận]]'
- '[[Sinh học thần kinh]]'
- '[[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]'
- '[[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]]'
- '[[Triển khai guardrail ontology cho agent - từ slide tới code]]'
- '[[Cách khai thác bộ từ vựng Schema.org hiệu quả]]'
- '[[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]'
- '[[AGI là vấn đề triết học - Phân tích David Deutsch]]'
- '[[AGI là vấn đề triết học - Phân tích Deutsch theo steelman]]'
- '[[Phản biện lập luận AGI của David Deutsch]]'
- '[[spec_skos_schema_pipeline]]'
- '[[Transformer]]'
- '[[Embedding]]'
- '[[RAG]]'
- '[[Tìm kiếm vector]]'
- '[[AI Hallucination]]'
- '[[TBox và ABox]]'
- '[[Event Sourcing]]'
- '[[Human-in-the-loop]]'
- '[[Vòng lặp Perceive–Decide–Act]]'
- '[[MCP (Model Context Protocol)]]'
- '[[GraphRAG Zero]]'
- '[[Artificial Intelligence & LLM]]'
dateCreated: '2026-12-09T14:02:01+07:00'
dateModified: '2026-12-23T15:11:00+07:00'
inLanguage: vi
keywords:
- moc
- ai-llm
- ontology
- agentic-ai
tags:
- moc
- ai-llm
- ontology
- agentic-ai
creativeWorkStatus: evergreen
---



# MOC - AI và Bản thể học

> [!abstract] Vì sao có MOC này
> Đây là cụm tri thức dày nhất của vault: từ **khái niệm AI/LLM** → **kiến trúc tri thức ngữ nghĩa** → **tranh luận vì sao tác nhân tự trị cần bản thể học** → **rủi ro vận hành**. MOC gom các note rời thành một đường đọc có thứ tự, kèm danh sách khoảng trống cần lấp.

> [!note] Bản thể học (triết học) và Ontology (tin học) — hai note, không trùng lặp
> Từ 2026-12-15, [[Bản thể học]] chỉ giữ nghĩa **triết học** (cái gì tồn tại, cam kết bản thể luận), còn [[Ontology (tin học)]] giữ nghĩa **kỹ thuật** (artifact lớp/thuộc tính/ràng buộc để máy suy luận). Trước đó cả hai nằm chung một note, khiến [[Đồ thị tri thức]] — vốn thuộc Computer Science — treo dưới một note triết học và lĩnh vực `Ontology` không có note nào. Hai note liên kết ngang, không lồng nhau: ontology tin học *chịu ảnh hưởng* của bản thể học, không phải một loại của nó.

## 1. Khái niệm nền (Lớp 1)
| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Trí tuệ nhân tạo]] | Gốc: tác tử thông minh, nhận thức môi trường và hành động | evergreen |
| [[Mô hình ngôn ngữ lớn]] | Con của AI: Transformer, dự đoán token, suy luận ngữ cảnh | evergreen |
| [[Transformer]] | Kiến trúc self-attention xử lý song song chuỗi — nền của LLM hiện đại | growing |
| [[Embedding]] | Biểu diễn vector của từ/câu/ảnh; đầu vào của tìm kiếm ngữ nghĩa | growing |
| [[RAG]] | Truy hồi bằng chứng rồi đưa vào ngữ cảnh để giảm ảo giác | growing |
| [[Tìm kiếm vector]] | Truy hồi gần nhất bằng ANN (HNSW, IVF) trên không gian vector | growing |
| [[Rủi ro ảo giác AI]] | Mặt trái của LLM: thông tin bịa nhưng tự tin cao | seed |
| [[AI Hallucination]] | Tên tiếng Anh của hiện tượng ảo giác; nguyên nhân và cách giảm thiểu | growing |
| [[Bản thể học]] | Gốc triết học: cái gì tồn tại → buộc phải chọn phạm trù trước khi mô hình hoá | evergreen |
| [[Ontology (tin học)]] | Đặc tả hình thức máy đọc được (lớp, thuộc tính, ràng buộc) — artifact để agent kiểm tra | growing |
| [[TBox và ABox]] | Tách tri thức khái niệm (TBox) khỏi khẳng định cá thể (ABox) | growing |
| [[Đồ thị tri thức]] | Con của ontology tin học: nút–cạnh để suy luận | evergreen |
| [[Nhận thức luận]] | Lăng kính đánh giá bằng chứng, giải thích vì sao ảo giác nguy hiểm | growing |
| [[Sinh học thần kinh]] | Nguồn cảm hứng của mạng nơ-ron (không phải mô phỏng) | growing |
| [[AI-Agent]] | Tác nhân tự trị: vòng lặp Perceive–Decide–Act | growing |
| [[Vòng lặp Perceive–Decide–Act]] | Chu trình perceive → decide → act, cần điều kiện dừng và bộ nhớ | growing |
| [[Human-in-the-loop]] | Điểm phê duyệt/can thiệp của con người trong vòng quyết định | growing |
| [[MCP (Model Context Protocol)]] | Chuẩn kết nối agent với công cụ, dữ liệu và tài nguyên | growing |
| [[Neurosymbolic-AI]] | Hợp nhất động cơ xác suất với hàng rào biểu tượng | growing |
| [[Prompt-Engineering]] | Thiết kế chỉ dẫn, quản lý ngữ cảnh và token cho LLM | growing |
| [[GraphRAG]] | Truy xuất theo đồ thị + suy luận nhiều bước, thay cho chỉ mục vector thuần | growing |
| [[Artificial Intelligence & LLM]] | Note hub của lĩnh vực: điểm vào chung; Lĩnh vực trí tuệ nhân tạo và Large Language Model: machine learning, deep… | seed |

### 1b. Chuẩn & công cụ kiểm chứng ngữ nghĩa (Lớp 1)

| Khái niệm | Vai trò | Trạng thái |
|---|---|---|
| [[RDF]] | Mô hình dữ liệu bộ ba — nền của mọi tầng dưới | growing |
| [[RDFS]] | Từ vựng + suy diễn kiểu (domain/range) | growing |
| [[OWL]] | Tiên đề hình thức, kiểm tra nhất quán | growing |
| [[SHACL]] | Kiểm tra dữ liệu theo shape (closed-world) | growing |
| [[Datalog]] | Suy diễn sự kiện mới bằng luật Horn, luôn dừng, giải thích được | growing |
| [[Giả định thế giới đóng]] | Nền lý thuyết: "không khai báo = sai" | growing |
| [[Máy trạng thái hữu hạn]] | Kiểm tra thứ tự hành động theo trạng thái | growing |
| [[Event Sourcing]] | Lưu chuỗi sự kiện bất biến, dựng lại trạng thái bằng replay | growing |

## 2. Tài liệu trụ cột (Lớp 2)
| Tài liệu | Nội dung cốt lõi | Trạng thái |
|---|---|---|
| [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] | Kiến trúc hai lớp, JSON-LD, vì sao Vector RAG thất bại trước suy luận đa bước | evergreen |
| [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] | Giải phẫu lập luận Frank P. Coyle: Neurosymbolic AI, guardrail RDFS/OWL + Pydantic | growing |
| [[Triển khai guardrail ontology cho agent - từ slide tới code]] | Ba tầng kiểm tra, SHACL/OWL, FSM + event log, vòng repair/reject | growing |
| [[Cách khai thác bộ từ vựng Schema.org hiệu quả]] | Quy trình chọn `@type`/`properties`, nạp JSON-LD vào ngữ cảnh LLM | seed |
| [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]] | Điểm nghẽn và sai số khi đưa LLM vào dây chuyền quyết định | seed |
| [[spec_skos_schema_pipeline]] | Đặc tả pipeline SKOS–Schema.org: Wikidata → frontmatter → JSON-LD → kiểm tra | growing |
| [[GraphRAG Zero]] | Phân tích bài Microsoft Research về GraphRAG Zero, BenchmarkQED và vòng lặp cải tiến đánh giá | seed |
| [[Phản biện lập luận AGI của David Deutsch]] | Tái dựng 11 mệnh đề của bài luận Deutsch (2012), phân loại, đánh giá theo mức hỗ trợ, đối chiếu bằng chứng sau 2012 và nêu phép thử phân biệt | growing |

## 3. Nguồn gốc (không sửa, chỉ trích dẫn)
* [[Clippings/Why Agentic Systems Need Ontologies]] — clipping song ngữ có block-ID (`^blk-...`) để trích dẫn chính xác.
* `_support/why AI need ontology.txt` — transcript gốc.
* `_source/AI Products Have Terrible UX_ Here_s Why _ HackerNoon.md` — phê bình UX sản phẩm AI.
* `_source/AI Coding_ What Happens When Your Code Outpaces the Systems Around It and What to Do About It(1).md` — tốc độ code AI vs hệ thống giao nhận.
* `_source/Nobody Serious Uses One AI Coding Model Anymore _ HackerNoon.md` — chiến lược đa mô hình.
* `_source/The New Context Switching Problem at Work _ HackerNoon.md` — chi phí chuyển ngữ cảnh do agent gây ra.
* `_source/TinyBrain++_ A Compact, Interpretable Alternative to Black-Box AI.md` — hướng mô hình nhỏ, giải thích được.
* `_source/Pretext Does What CSS Can_t — Measuring Text Before the DOM Even Exists.md` — đo văn bản trước khi render.

## 4. Đường đọc gợi ý
1. **Nhập môn khái niệm:** [[Trí tuệ nhân tạo]] → [[Mô hình ngôn ngữ lớn]] → [[Rủi ro ảo giác AI]].
2. **Vì sao cần ngữ nghĩa:** [[Bản thể học]] (gốc triết học) → [[Ontology (tin học)]] (artifact) → [[Đồ thị tri thức]] → [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]].
3. **Chuẩn nền:** [[RDF]] → [[RDFS]] → [[OWL]].
4. **Kiểm chứng dữ liệu:** [[SHACL]] → [[Giả định thế giới đóng]] → [[Datalog]] (kiểm tra vs suy diễn).
5. **Lập luận chuyên sâu:** [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] → nguồn [[Clippings/Why Agentic Systems Need Ontologies]].
6. **Triển khai thực tế:** [[Triển khai guardrail ontology cho agent - từ slide tới code]] → [[Máy trạng thái hữu hạn]] → [[AI-Agent]].
7. **Áp dụng vào vận hành:** [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]] → [[MOC - Tự động hóa và Lean]].
8. **Chuẩn hóa ghi chú:** [[Cách khai thác bộ từ vựng Schema.org hiệu quả]] → [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]].
9. **Tranh luận về AGI:** [[Sự sáng tạo]] → [[AGI là vấn đề triết học - Phân tích David Deutsch]] → [[Phản biện lập luận AGI của David Deutsch]].

## 5. Khoảng trống cần lấp
- [x] Đã có khái niệm Lớp 1 cho **TBox/ABox** ([[TBox và ABox]]), **Event Sourcing** ([[Event Sourcing]]), **Human-in-the-loop** ([[Human-in-the-loop]]) và **Vòng lặp Perceive–Decide–Act** ([[Vòng lặp Perceive–Decide–Act]]) — 2026-12-17.
- [x] Đã bổ sung Lớp 1 cho chuỗi RAG: [[Transformer]], [[Embedding]], [[RAG]], [[Tìm kiếm vector]], [[AI Hallucination]], [[MCP (Model Context Protocol)]] — 2026-12-17.
- [ ] 8 note trong `_source/` chưa được "chưng cất" thành topic note — hiện chỉ là bản gốc, chưa có tri thức ứng dụng.
- [ ] `Rủi ro ảo giác AI` vẫn `seed` dù được trích dẫn nhiều — cần nâng lên `growing`.
- [ ] Chưa có note benchmark so sánh **OWL reasoner vs SHACL validator** (độ trễ, độ phủ, tool support) để chọn cho production.

> [!note]- Tham chiếu tiến chỉ nhắc một lần hoặc là tên riêng/công nghệ (4)
> Các tên dưới đây từng là link `[[...]]` trỏ vào chỗ trống; đã chuyển thành văn bản thường để không còn link gãy. Theo AGENTS.md §12.2, tên riêng và ví dụ không tự thành khái niệm Lớp 1; chỉ lập note khi đủ căn cứ.
>
> Agent; Alignment; Deep Learning; Machine Learning.

## Ghi nguồn tham khảo

- **Đặc tả W3C:**
  - [RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/)
  - [RDF Schema 1.1](https://www.w3.org/TR/rdf-schema/)
  - [OWL 2 Overview](https://www.w3.org/TR/owl2-overview/)
  - [SHACL](https://www.w3.org/TR/shacl/)

- **Wikipedia cơ sở:**
  - [Trí tuệ nhân tạo](https://vi.wikipedia.org/wiki/Trí_tuệ_nhân_tạo)
  - [Bản thể học](https://vi.wikipedia.org/wiki/Bản_thể_học)
  - [Mô hình ngôn ngữ lớn](https://vi.wikipedia.org/wiki/Mô_hình_ngôn_ngữ_lớn)
  - [Đồ thị tri thức](https://vi.wikipedia.org/wiki/Đồ_thị_tri_thức)
  - [Tác nhân tự trị](https://en.wikipedia.org/wiki/Intelligent_agent)
  - [Closed-world assumption](https://en.wikipedia.org/wiki/Closed-world_assumption)

- **Nguồn bài nghiên cứu / article:**
  - [OpenAI – "Understanding Large Language Models"](https://openai.com/research/understanding-large-language-models)
  - [Stanford HAI – Agentic Systems](https://hai.stanford.edu/)
  - [[Clippings/Why Agentic Systems Need Ontologies]] – Clipping song ngữ có block-ID (`^blk-...`).

- **Nguồn tài liệu trong vault:**
  - `_source/` – 8 bài HackerNoon/AWS chưa được "chưng cất" thành topic note.
  - `Clippings/` – Clipping song ngữ có block-ID để trích dẫn chính xác.
  - `_support/why AI need ontology.txt` – Transcript gốc.

## Related
* [[MOC - SDD và Điều phối tác nhân]] — nơi các khái niệm trên được dùng để kiểm soát quy trình phát triển phần mềm.
* [[MOC - Nền tảng hình thức và Phân tích chương trình]] — nền toán học của Datalog, CFG và SHACL: tập hợp, logic, hệ hình thức, điểm bất động.
* [[MOC - Triết học và Nhận thức luận]] — đường đọc triết học của Bản thể học và Nhận thức luận (cùng nút, khác đường).
* [[MOC - Tư duy hệ thống và Công cụ tư duy]] — cùng câu hỏi về cấu trúc sinh hành vi, áp cho tổ chức thay vì tri thức.
* [[MOC - Tự động hóa và Lean]] — cùng tư duy "cổng kiểm tra" áp cho dây chuyền sản xuất.
* [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
