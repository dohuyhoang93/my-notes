---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209150003"
name: "Prompt Engineering"
skos:prefLabel: "Prompt Engineering"
skos:altLabel:
  - "LLM Prompt Design"
skos:definition: "Definition of Prompt Engineering in the context of knowledge management and Artificial Intelligence & LLM."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Mô hình ngôn ngữ lớn]]"
skos:related:
  - "[[Neurosymbolic-AI]]"
  - "[[Hệ tiên đề hình thức]]"
  - "[[Spec-Driven Development]]"
dateCreated: "2026-12-09T14:52:36+07:00"
dateModified: "2026-12-18T23:14:00+07:00"
inLanguage: "vi"
keywords:
  - prompt-engineering
  - llm-prompt
  - prompt-design
  - token-management
tags:
  - prompt-engineering
  - llm-prompt
  - prompt-design
  - token-management
source: "https://vi.wikipedia.org/wiki/Prompt_Engineering"
creativeWorkStatus: "growing"
---

# Prompt-Engineering

## Định nghĩa cốt lõi (Definition)

**Prompt Engineering** là thực hành thiết kế, thử nghiệm và tối ưu **prompt** — chỉ dẫn đưa vào mô hình ngôn ngữ lớn — gồm vai trò, nhiệm vụ, ngữ cảnh, ví dụ mẫu, ràng buộc và định dạng đầu ra, nhằm thu được kết quả đúng ý, ổn định và kiểm chứng được với chi phí token hợp lý. Nó nằm trên [[Mô hình ngôn ngữ lớn]]: mô hình chỉ "thấy" những gì có trong ngữ cảnh, nên đầu ra phụ thuộc vào chất lượng thông tin, cấu trúc chỉ dẫn và tiêu chí nghiệm thu. Vì vậy nó gắn với quản lý ngữ cảnh, [[RAG]] và kiểm soát [[AI Hallucination]], không chỉ là mẹo dùng từ.

## Trực giác & ẩn dụ

Hãy hình dung bạn giao việc cho một chuyên gia rất giỏi nhưng mới vào công ty: không biết bối cảnh, không hỏi lại, chỉ đọc đúng tờ giấy bạn đưa. Tờ giấy càng rõ vai trò, dữ liệu tin cậy, ví dụ và tiêu chí đạt thì kết quả càng dùng được; tờ giấy mơ hồ cho câu trả lời trôi chảy nhưng lệch hướng.

Ẩn dụ thứ hai xem prompt như **bản đặc tả** cho một hàm: đầu vào, đầu ra, ràng buộc, ca biên. Giống [[Spec-Driven Development]], prompt tốt nói rõ "xong là trông thế nào". Chỗ **không khớp**: mô hình ngôn ngữ không tất định — cùng prompt có thể cho kết quả khác nhau theo phiên bản mô hình và tham số sinh. Vì thế phải đo trên bộ ca kiểm thử, và nhớ prompt chỉ là một tầng trong hệ thống gồm truy hồi, công cụ và cổng kiểm tra.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Vấn đề tầng dưới để lại |
|---|---|---|
| **Lý thuyết nền** | Dự đoán chuỗi token theo ngữ cảnh; [[Transformer]], [[Embedding]] quyết định cách mô hình "hiểu" | Mô hình không biết dữ kiện ngoài ngữ cảnh; thiếu dữ kiện vẫn sinh lời hợp lý |
| **Cấu trúc prompt** | Vai trò → nhiệm vụ → ngữ cảnh → ràng buộc → ví dụ → định dạng đầu ra | Thiếu khuôn khổ dễ bị bỏ qua hoặc hiểu lệch |
| **Kỹ thuật** | Zero-shot, few-shot, chia nhỏ nhiệm vụ, lập luận từng bước, tự kiểm | Phải chọn theo nhiệm vụ, không áp dụng máy móc |
| **Pipeline hệ thống** | Ghép với [[RAG]]/[[GraphRAG]], đầu ra có cấu trúc, gọi công cụ qua [[MCP (Model Context Protocol)]] | Đầu ra mơ hồ khó parse; ảo giác không bị chặn |
| **Vận hành** | Phiên bản prompt, bộ ca hồi quy, ngân sách token, chi phí | Prompt "tốt một lần" xuống cấp khi đổi mô hình hoặc dữ liệu |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải số liệu đo thực tế.)*

Một nhóm cần trợ lý tóm tắt biên bản họp. Prompt đầu quá ngắn: "Tóm tắt cuộc họp này." Kết quả là đoạn văn dài, trộn ý kiến với quyết định, không có người phụ trách hay hạn chót. Cải tiến bốn bước:

1. **Vai trò – mục tiêu:** "Bạn là thư ký cuộc họp; giúp người vắng mặt nắm quyết định trong 60 giây."
2. **Định dạng cố định:** ba mục `Quyết định`, `Việc cần làm (ai – làm gì – khi nào)`, `Câu hỏi còn mở`; mỗi ý một dòng; không có trong biên bản thì ghi `Không nêu`.
3. **Ví dụ mẫu (few-shot):** một biên bản ngắn kèm đầu ra chuẩn để mô hình bắt chước cấu trúc.
4. **Tự kiểm:** soát mỗi việc cần làm có đủ ba thành phần, thiếu thì chuyển sang `Câu hỏi còn mở`.

Nhóm đánh giá bằng bộ 10-15 biên bản minh hoạ với các tiêu chí: đủ quyết định, không thêm ý ngoài gốc, đúng định dạng, đủ ngắn. Mỗi lần sửa prompt đều chạy lại toàn bộ để tránh "sửa chỗ này hỏng chỗ khác". Khi biên bản dài, tách hai bước: trích ý theo đoạn rồi hợp nhất. Ví dụ cho thấy Prompt Engineering giống thiết kế giao diện và đặc tả đầu ra hơn là viết câu mỹ miều.

## So sánh & phân biệt

| Tiêu chí | **Prompt Engineering** | **[[RAG]]** | **Fine-tuning** | **Điều phối tác nhân** |
|---|---|---|---|---|
| Thay đổi gì | Chỉ dẫn và ngữ cảnh đưa vào | Kho dữ liệu truy hồi và bước ghép | Trọng số mô hình | Luồng gọi mô hình, công cụ, kiểm tra |
| Giải quyết | Ý định, định dạng, cách lập luận | Thiếu dữ kiện, cần bằng chứng | Phong cách/hành vi ở quy mô lớn | Nhiều bước, tác dụng phụ, trạng thái |
| Chi phí ban đầu | Thấp | Trung bình | Cao | Cao |
| Khi nào dùng | Mọi lúc, tầng đầu tiên | Câu hỏi cần trích dẫn | Khi prompt/RAG không đủ | Tác vụ dài cần gọi công cụ |
| Giới hạn | Không tạo tri thức; vẫn có thể ảo giác | Truy hồi sai thì trả lời sai | Khó cập nhật, khó truy vết | Phức tạp, cần kiểm soát quyền |

**Context engineering** rộng hơn Prompt Engineering: ngoài câu chữ chỉ dẫn còn chọn lọc, xếp thứ tự, nén toàn bộ ngữ cảnh (tài liệu truy hồi, lịch sử hội thoại, kết quả công cụ). Với [[Neurosymbolic-AI]], prompt lo diễn giải ngôn ngữ tự nhiên, còn ràng buộc biểu tượng lo phần kiểm chứng mà câu chữ không bảo đảm.

## Ứng dụng trong vault & thực tế

- **Dùng [[Mô hình ngôn ngữ lớn]]:** prompt là giao diện hỏi, tóm tắt, phân loại, phản biện; giải thích vì sao cùng mô hình cho kết quả rất khác nhau.
- **Tri thức có bằng chứng:** trong [[RAG]], [[GraphRAG]], prompt quy định nguồn được dùng, cách trích dẫn và cách trả lời khi thiếu bằng chứng, nếu không mô hình sẽ bịa ([[AI Hallucination]]).
- **Tác nhân và công cụ:** [[AI-Agent]] nhận chỉ dẫn hệ thống, tiêu chí dừng và định dạng gọi công cụ; [[Vòng lặp Perceive–Decide–Act]] cần prompt gọn cho từng vòng, có giới hạn số lần thử.
- **Nối công cụ, dữ liệu:** [[MCP (Model Context Protocol)]] chuẩn hoá cách đưa công cụ, tài nguyên và mẫu prompt tới agent.
- **Quy trình kỷ luật:** trong [[Spec-Driven Development]], prompt cho tác nhân lập trình nên dẫn từ đặc tả, tiêu chí nghiệm thu và bằng chứng kiểm thử. [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] cho thấy có thể nạp ngữ cảnh từ frontmatter có cấu trúc; [[Triển khai guardrail ontology cho agent - từ slide tới code]] nhắc rằng chỉ dẫn trong prompt là "hy vọng", ràng buộc kiểm tra được mới là "cưỡng chế".

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Coi prompt là câu thần chú:** chỉ thêm "hãy suy nghĩ kỹ" mà bỏ nguồn dữ liệu, ví dụ, tiêu chí kiểm chứng.
- **Nhồi quá nhiều vào một prompt:** ngữ cảnh nhiễu, chi phí tăng, mô hình bỏ sót chỉ dẫn; hãy chia bước, nén hoặc chuyển truy xuất cho [[RAG]].
- **Không đặt định dạng đầu ra:** văn xuôi khó parse, khó so sánh, không kiểm tra tự động.
- **Sửa theo một ca cá biệt:** không có bộ ca hồi quy dẫn đến hỏng các ca cũ.
- **Giao chân lý cho prompt:** dặn "không được bịa" không đủ hết ảo giác; cần truy hồi, đối chiếu nguồn và người duyệt khi rủi ro cao.

**Câu hỏi tự kiểm:** (1) Người không biết bối cảnh đọc prompt này có làm ra đúng định dạng tôi muốn không? (2) Tôi đo chất lượng bằng bộ ca nào? (3) Thông tin nào mô hình không thể biết chắc, và tôi đã cung cấp nguồn hay chặn phỏng đoán chưa?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Neurosymbolic-AI]], [[Hệ tiên đề hình thức]], [[Spec-Driven Development]]

## Liên kết trong vault

- [[Mô hình ngôn ngữ lớn]]
- [[RAG]]
- [[GraphRAG]]
- [[MCP (Model Context Protocol)]]
- [[AI-Agent]]
- [[AI Hallucination]]
- [[Neurosymbolic-AI]]
- [[Spec-Driven Development]]
- [[MOC - AI và Bản thể học]]
- [[MOC - SDD và Điều phối tác nhân]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Wikipedia:** [Prompt Engineering](https://vi.wikipedia.org/wiki/Prompt_Engineering) – Phương pháp thiết kế và tối ưu hóa prompt cho LLM.
- **Article chính:** OpenAI – [Best practices for prompt engineering](https://openai.com/best-practices-for-prompt-engineering) – Các hướng dẫn chính thức từ OpenAI.
- **Kết nối trong vault:** [[Mô hình ngôn ngữ lớn]] (đối tượng làm việc), [[Neurosymbolic-AI|Neurosymbolic AI]] (kết hợp logic), [[Spec-Driven Development]] (áp dụng vào quy trình phát triển).
