---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209150000"
name: "AI Agent"
skos:prefLabel: "AI Agent"
skos:altLabel:
  - "Autonomous Agent"
skos:definition: "Definition of AI Agent in the context of knowledge management and Artificial Intelligence & LLM."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Trí tuệ nhân tạo]]"
skos:narrower:
  - "[[Human-in-the-loop]]"
  - "[[MCP (Model Context Protocol)]]"
  - "[[Vòng lặp Perceive–Decide–Act]]"
skos:related:
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[Ontology (tin học)]]"
  - "[[Máy trạng thái hữu hạn]]"
  - "[[Triển khai guardrail ontology cho agent - từ slide tới code]]"
dateCreated: "2026-12-09T14:52:33+07:00"
dateModified: "2026-12-18T23:20:00+07:00"
inLanguage: "vi"
keywords:
  - ai-agent
  - autonomous-agent
  - llm-agent
  - knowledge-graph
tags:
  - ai-agent
  - autonomous-agent
  - llm-agent
  - knowledge-graph
source: "https://vi.wikipedia.org/wiki/Triệ̣̂c_Nhân_Tạo"
creativeWorkStatus: "growing"
---

# AI-Agent

## Định nghĩa cốt lõi (Definition)

**AI Agent** (tác nhân AI) là chương trình dùng năng lực trí tuệ nhân tạo để tự nhận biết môi trường, lập kế hoạch, thực hiện hành động và phản hồi theo kết quả quan sát, nhằm đạt mục tiêu thay vì chỉ trả lời một câu hỏi. Khác mô hình ngôn ngữ gọi một lần, tác nhân chạy theo **vòng lặp** [[Vòng lặp Perceive–Decide–Act]]: quan sát → quyết định → hành động → quan sát lại, nên cần trạng thái, bộ nhớ, công cụ và điều kiện dừng. Trong vault, nó là con của [[Trí tuệ nhân tạo]], có nhánh [[Human-in-the-loop]], [[MCP (Model Context Protocol)]] và [[Vòng lặp Perceive–Decide–Act]].

## Trực giác & ẩn dụ

Hãy nghĩ tới một **nhân viên có bảng phân công và quyền hạn**: mô hình ngôn ngữ là phần "suy nghĩ" bằng ngôn ngữ, công cụ là tay chân (tìm kiếm, đọc tệp, gọi API), trạng thái là sổ ghi chép để biết mình đang ở đâu. Không có sổ sẽ quên việc giữa chừng; không có quyền hạn và điểm kiểm duyệt sẽ tự ý làm việc nguy hiểm.

Ẩn dụ khác là **phi công**: cảm biến báo trạng thái, buồng lái ra quyết định, cơ cấu chấp hành tác động thế giới, luôn có cảnh báo và giới hạn an toàn. Chỗ không khớp: tác nhân AI không hiểu thế giới chắc chắn như cảm biến vật lý; đầu vào nhiều nhiễu và ngôn ngữ có thể bị đánh lừa, trong khi tác động của nó thì thật (gửi email, xoá tệp, chuyển tiền). Vì vậy nó cần **hàng rào biểu tượng** và người can thiệp ở điểm rủi ro — tinh thần [[Neurosymbolic-AI]] "agent đề xuất, ontology cho phép".

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Điều kiện để đáng tin |
|---|---|---|
| **Lý thuyết nền** | Tác tử thông minh trong [[Trí tuệ nhân tạo]]: mục tiêu, môi trường, hành động | Lý thuyết không nói cách cài đặt |
| **Vòng lặp quyết định** | [[Vòng lặp Perceive–Decide–Act]], bộ nhớ, điều kiện dừng | Cần [[Máy trạng thái hữu hạn]] chặn thứ tự sai |
| **Năng lực mô hình** | [[Mô hình ngôn ngữ lớn]] diễn giải ngữ cảnh, lập kế hoạch; [[Prompt-Engineering]] định hướng hành vi | Mô hình có thể [[AI Hallucination]], thiếu dữ kiện |
| **Công cụ & ngữ cảnh** | [[MCP (Model Context Protocol)]] nối công cụ; [[RAG]], [[GraphRAG]] cung cấp bằng chứng | Cần kiểm soát quyền, xác thực, tác dụng phụ |
| **Kiểm soát & giám sát** | [[Human-in-the-loop]], hàng rào [[Ontology (tin học)|ontology]], nhật ký [[Event Sourcing]] | Cân bằng an toàn và thông lượng |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải hệ thống thật hay số liệu đo.)*

Một tác nhân hỗ trợ vận hành nhận yêu cầu "xử lý hoàn tiền đơn hàng A":

1. **Perceive:** đọc yêu cầu, tra trạng thái đơn A, thấy `đã giao`.
2. **Decide:** mô hình đề xuất `refund(order_id="A", amount=...)` kèm lý do. Tác nhân không ghi trực tiếp; đề xuất qua ba cổng minh hoạ: cú pháp/tham số hợp lệ; trạng thái cho phép hoàn tiền (máy trạng thái đơn hàng); ngữ nghĩa không vi phạm quy tắc miền (chưa hoàn tiền lần nào khác).
3. **Act:** chỉ sau khi đề xuất hợp lệ, công cụ mới hoàn tiền và trả mã xác nhận. Nếu vi phạm, hệ thống trả lỗi cho mô hình sửa tối đa vài vòng, quá ngưỡng thì chuyển người duyệt.
4. **Quan sát kết quả:** đọc phản hồi, ghi nhật ký `refund_completed` và kết thúc; nếu chưa chắc thì hỏi lại hoặc báo người.

Tình huống xấu: mô hình đề xuất hoàn tiền lần hai cho cùng đơn. Cổng ngữ nghĩa chặn trước khi có tác dụng phụ; tác nhân nhận thông báo và dừng thay vì lặp vô hạn. Bài học: phần khó của tác nhân nằm ở **trạng thái đúng, quyền đúng và cổng kiểm tra đúng chỗ**, không ở câu trả lời khéo léo.

## So sánh & phân biệt

| Tiêu chí | **AI-Agent** | **Mô hình gọi một lần** | **Script tự động hoá** | **[[Human-in-the-loop]]** |
|---|---|---|---|---|
| Số bước | Nhiều bước, có trạng thái | Một lượt hỏi–đáp | Chuỗi bước cố định | Mẫu chèn người, không phải hệ độc lập |
| Ra quyết định | Mô hình chọn hành động kế tiếp | Không hành động | Luật if/else tất định | Con người duyệt/sửa tại điểm rủi ro |
| Linh hoạt | Cao với tình huống mở | Thấp | Thấp ngoài dự kiến | Tùy điểm chèn |
| Rủi ro | Lặp vô hạn, trôi mục tiêu, gọi sai công cụ | Ảo giác trong câu chữ | Cứng nhắc khi dữ liệu đổi | Nút thắt thông lượng nếu duyệt hình thức |
| Khi nào dùng | Tác vụ mở, cần công cụ, nhiều vòng | Hỏi đáp đơn giản | Quy trình ổn định, rủi ro thấp | Hành động khó đảo ngược |

Phân biệt với **trợ lý hội thoại** (chỉ sinh văn bản), **workflow** (bước cố định do lập trình viên viết) và **mô hình ngôn ngữ lớn** (một thành phần năng lực). Bản chất tác nhân nằm ở kiến trúc vòng lặp, trạng thái và công cụ.

## Ứng dụng trong vault & thực tế

- **Trong vault:** nút nối [[Mô hình ngôn ngữ lớn]], [[Prompt-Engineering]], [[RAG]]/[[GraphRAG]] với kiểm soát [[Ontology (tin học)]], [[SHACL]], [[OWL]]. [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] nêu cách cung cấp tri thức có cấu trúc qua [[MCP (Model Context Protocol)]].
- **Guardrail:** [[Triển khai guardrail ontology cho agent - từ slide tới code]] biến "agent đề xuất, ontology cho phép" thành ba tầng kiểm tra; [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] phân tích lập luận nền; [[Event Sourcing]], [[Máy trạng thái hữu hạn]] ghi và kiểm trạng thái.
- **Điều phối nhiều tác nhân:** [[Sử dụng LangGraph để điều phối các tác nhân]] mô tả nhiều reviewer, scribe, executor với phân quyền, checkpoint và cổng người duyệt; [[Gate và Approval]], [[Independent Review]] là mẫu kiểm soát trong [[Spec-Driven-Development]].
- **Rủi ro:** [[Rủi ro ảo giác AI]], vòng lặp vô hạn khi gọi công cụ hỏng, trôi mục tiêu, chi phí token tăng vọt.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Đánh đồng agent với chatbot:** thêm lời hứa "hãy tự làm" mà thiếu công cụ, trạng thái, điều kiện dừng.
- **Cho agent ghi trực tiếp:** không tách "đề xuất" khỏi "thực thi" thì kiểm tra chỉ là trang trí sau hậu quả.
- **Không giới hạn vòng lặp, ngân sách:** gọi công cụ lỗi hàng trăm lần hoặc lặp sửa vô tận.
- **Tin vào trí nhớ ngắn hạn:** không lưu sự kiện/trạng thái bền vững thì không tái hiện, kiểm toán hay khôi phục được.
- **Bỏ qua kiểm chứng ngữ nghĩa:** đúng định dạng vẫn có thể sai nghiệp vụ.

**Câu hỏi tự kiểm:** (1) Tác nhân dừng khi nào và ai chịu trách nhiệm nếu nó không dừng? (2) Hành động nào có tác dụng phụ, cổng nào đứng trước? (3) Khi sai, tôi tái hiện quyết định từ nhật ký nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Trí tuệ nhân tạo]]
* **Khái niệm hẹp hơn (Narrower):** [[Human-in-the-loop]], [[MCP (Model Context Protocol)]], [[Vòng lặp Perceive–Decide–Act]]
* **Khái niệm liên quan ngang hàng (Related):** [[Mô hình ngôn ngữ lớn]], [[Ontology (tin học)]], [[Máy trạng thái hữu hạn]], [[Triển khai guardrail ontology cho agent - từ slide tới code]]

## Liên kết trong vault

- [[Trí tuệ nhân tạo]]
- [[Mô hình ngôn ngữ lớn]]
- [[Vòng lặp Perceive–Decide–Act]]
- [[Human-in-the-loop]]
- [[MCP (Model Context Protocol)]]
- [[Prompt-Engineering]]
- [[Neurosymbolic-AI]]
- [[Ontology (tin học)]]
- [[Triển khai guardrail ontology cho agent - từ slide tới code]]
- [[Sử dụng LangGraph để điều phối các tác nhân]]
- [[MOC - AI và Bản thể học]]
- [[MOC - SDD và Điều phối tác nhân]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Wikipedia:** [Trí tuệ nhân tạo](https://vi.wikipedia.org/wiki/Triệ̣̂c_Nhân_Tạo) – Định nghĩa chung và lịch sử phát triển.
- **Article chính:** Stanford HAI – [What is an AI Agent?](https://hai.stanford.edu/) – Phân tích các đặc điểm cốt lõi.
- **Kết nối trong vault:** [[Mô hình ngôn ngữ lớn]] (đối tượng chính), [[Ontology (tin học)]] (cơ sở lý luận), [[GraphRAG]] (ứng dụng thực tế).
