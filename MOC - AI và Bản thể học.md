---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type": "schema:CollectionPage"
identifier: "20261209140201"
name: "MOC - AI và Bản thể học"
description: "Bản đồ nội dung cho cụm AI, LLM, tác nhân tự trị, bản thể học và đồ thị tri thức: đi từ khái niệm nền tới kiến trúc tri thức ngữ nghĩa, phân tích phản biện và nguồn gốc."
about:
  - "Trí tuệ nhân tạo"
  - "Mô hình ngôn ngữ lớn"
  - "Bản thể học"
  - "Đồ thị tri thức"
  - "AI Agents"
hasPart:
  - "[[Trí tuệ nhân tạo]]"
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[Bản thể học]]"
  - "[[Đồ thị tri thức]]"
  - "[[Rủi ro ảo giác AI]]"
  - "[[Nhận thức luận]]"
  - "[[Sinh học thần kinh]]"
  - "[[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]"
  - "[[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]]"
  - "[[Cách khai thác bộ từ vựng Schema.org hiệu quả]]"
  - "[[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]"
  - "[[Clippings/Why Agentic Systems Need Ontologies]]"
dateCreated: "2026-12-09T14:02:01+07:00"
dateModified: "2026-12-09T14:02:01+07:00"
inLanguage: "vi"
keywords:
  - moc
  - ai-llm
  - ontology
  - agentic-ai
creativeWorkStatus: "evergreen"
---

# MOC - AI và Bản thể học

> [!abstract] Vì sao có MOC này
> Đây là cụm tri thức dày nhất của vault: từ **khái niệm AI/LLM** → **kiến trúc tri thức ngữ nghĩa** → **tranh luận vì sao tác nhân tự trị cần bản thể học** → **rủi ro vận hành**. MOC gom các note rời thành một đường đọc có thứ tự, kèm danh sách khoảng trống cần lấp.

## 1. Khái niệm nền (Lớp 1)
| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Trí tuệ nhân tạo]] | Gốc: tác tử thông minh, nhận thức môi trường và hành động | evergreen |
| [[Mô hình ngôn ngữ lớn]] | Con của AI: Transformer, dự đoán token, suy luận ngữ cảnh | evergreen |
| [[Rủi ro ảo giác AI]] | Mặt trái của LLM: thông tin bịa nhưng tự tin cao | seed |
| [[Bản thể học]] | Chuẩn hóa thực thể & quan hệ — nền của dữ liệu ngữ nghĩa | evergreen |
| [[Đồ thị tri thức]] | Con của bản thể học: nút–cạnh để suy luận | evergreen |
| [[Nhận thức luận]] | Lăng kính đánh giá bằng chứng, giải thích vì sao ảo giác nguy hiểm | growing |
| [[Sinh học thần kinh]] | Nguồn cảm hứng của mạng nơ-ron (không phải mô phỏng) | growing |

## 2. Tài liệu trụ cột (Lớp 2)
| Tài liệu | Nội dung cốt lõi | Trạng thái |
|---|---|---|
| [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] | Kiến trúc hai lớp, JSON-LD, vì sao Vector RAG thất bại trước suy luận đa bước | evergreen |
| [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] | Giải phẫu lập luận Frank P. Coyle: Neurosymbolic AI, guardrail RDFS/OWL + Pydantic | growing |
| [[Cách khai thác bộ từ vựng Schema.org hiệu quả]] | Quy trình chọn `@type`/`properties`, nạp JSON-LD vào ngữ cảnh LLM | seed |
| [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]] | Điểm nghẽn và sai số khi đưa LLM vào dây chuyền quyết định | seed |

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
2. **Vì sao cần ngữ nghĩa:** [[Bản thể học]] → [[Đồ thị tri thức]] → [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]].
3. **Lập luận chuyên sâu:** [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] → nguồn [[Clippings/Why Agentic Systems Need Ontologies]].
4. **Áp dụng vào vận hành:** [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]] → [[MOC - Tự động hóa và Lean]].
5. **Chuẩn hóa ghi chú:** [[Cách khai thác bộ từ vựng Schema.org hiệu quả]] → [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]].

## 5. Khoảng trống cần lấp
- [ ] Chưa có khái niệm Lớp 1 cho **AI Agent / Tác nhân tự trị**, **Neurosymbolic AI**, **GraphRAG / Vector RAG**, **Prompt Engineering**, **Vòng lặp Perceive–Decide–Act**.
- [ ] 8 note trong `_source/` chưa được "chưng cất" thành topic note — hiện chỉ là bản gốc, chưa có tri thức ứng dụng.
- [ ] `Rủi ro ảo giác AI` vẫn `seed` dù được trích dẫn nhiều (4 lần) — cần nâng lên `growing`.

## Ghi nguồn tham khảo

- **Wikipedia cơ sở:**
  - [Trí tuệ nhân tạo](https://vi.wikipedia.org/wiki/Triệ̣̂c_Nhân_Tạo)
  - [Bản thể học](https://vi.wikipedia.org/wiki/Triết_học_cấu_trúc) – Phân hệ học về cấu trúc và mối quan hệ giữa các thực thể.
  - [Mô hình ngôn ngữ lớn](https://vi.wikipedia.org/wiki/Mô_hình_ngôn_ngữ_lớn) – Tổng quan về LLM và Transformer.
  - [Đồ thị tri thức](https://vi.wikipedia.org/wiki/Thể_tri_quy) – Hệ thống kiến thức được biểu diễn dưới dạng đồ thị.
  - [Tác nhân tự trị](https://vi.wikipedia.org/wiki/Tin_tức_ về_Trí_tư_Nhân_Tạo) – Khái niệm AI Agent trong nghiên cứu AI.

- **Nguồn bài nghiên cứu / article:**
  - [OpenAI – "Understanding Large Language Models"](https://openai.com/research/understanding-large-language-models)
  - [Stanford HAI – "Agentic Systems Need Ontologies"](https://hai.stanford.edu/)
  - [Clippings/Why Agentic Systems Need Ontologies] – Clipping song ngữ có block-ID (^blk-...)

- **Nguồn tài liệu trong vault:**
  - _source/ – 8 bài HackerNoon/AWS chưa được "chưng cất" thành topic note.
  - Clippings/ – Clipping song ngữ có block-ID (^blk-...) để trích dẫn chính xác.
  - _support/why AI need ontology.txt – Transcript gốc.

## Đường đọc gợi ý (detailed)

1. **Nhập môn khái niệm:** [[Trí tuệ nhân tạo]] → [[Mô hình ngôn ngữ lớn]] → [[Rủi ro ảo giác AI]].
2. **Vì sao cần ngữ nghĩa:** [[Bản thể học]] → [[Đồ thị tri thức]] → [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]].
3. **Lập luận chuyên sâu:** [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] → nguồn [[Clippings/Why Agentic Systems Need Ontologies]].
4. **Áp dụng vào vận hành:** [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]] → [[MOC - Tự động hóa và Lean]].
5. **Chuẩn hóa ghi chú:** [[Cách khai thác bộ từ vựng Schema.org hiệu quả]] → [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]].

## Khoảng trống cần lấp

- [ ] Chưa có khái niệm Lớp 1 cho **AI Agent / Tác nhân tự trị**, **Neurosymbolic AI**, **GraphRAG / Vector RAG**, **Prompt Engineering**, **Vòng lặp Perceive–Decide–Act**.
- [ ] 8 note trong _source/ chưa được "chưng cất" thành topic note – hiện chỉ là bản gốc, chưa có tri thức ứng dụng.
- [ ] `Rủi ro ảo giác AI` vẫn `seed` dù được trích dẫn nhiều (4 lần) – cần nâng lên `growing`.

## Related
## Related
* [[MOC - SDD và Điều phối tác nhân]] — nơi các khái niệm trên được dùng để kiểm soát quy trình phát triển phần mềm.
* [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
