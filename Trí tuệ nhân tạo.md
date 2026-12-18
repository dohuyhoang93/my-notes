---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261208133801"
name: "Trí tuệ nhân tạo"
skos:prefLabel: "Trí tuệ nhân tạo"
skos:altLabel:
  - "AI"
  - "Artificial Intelligence"
skos:definition: "Lĩnh vực khoa học máy tính tập trung vào việc xây dựng các hệ thống có khả năng thực hiện những tác vụ đòi hỏi trí thông minh của con người."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader: []
skos:narrower:
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[AI-Agent]]"
  - "[[Neurosymbolic-AI]]"
skos:related:
  - "[[Sinh học thần kinh]]"
dateCreated: "2026-12-08T13:38:01+07:00"
dateModified: "2026-12-18T23:10:00+07:00"
inLanguage: "vi"
keywords:
  - ai-llm
tags:
  - ai-llm
creativeWorkStatus: "evergreen"
---

# Trí tuệ nhân tạo

## Định nghĩa cốt lõi (Definition)

**Trí tuệ nhân tạo** (AI, artificial intelligence) là lĩnh vực khoa học máy tính tập trung vào việc xây dựng các hệ thống có khả năng thực hiện những tác vụ đòi hỏi trí thông minh của con người. Định nghĩa làm việc phổ biến trong giáo trình nhập môn nhìn AI qua **tác tử thông minh**: một hệ thống *nhận thức* môi trường qua dữ liệu quan sát, *hành động* để tác động lên môi trường và *tối ưu* cơ hội đạt mục tiêu do người thiết kế đặt ra.

Thuật ngữ "artificial intelligence" xuất hiện trong giới nghiên cứu vào giữa thập niên 1950 (hội thảo Dartmouth năm 1956 thường được nhắc như mốc khai sinh của lĩnh vực). Trải qua các giai đoạn, trọng tâm kỹ thuật dịch chuyển qua lại giữa **biểu diễn tri thức bằng ký hiệu** (logic, luật, hệ chuyên gia) và **học từ dữ liệu** (mạng nơ-ron, học thống kê, học sâu). Hai nhánh này không loại trừ nhau: [[Neurosymbolic-AI]] chính là hướng lai ghép đang được nhắc tới nhiều trong vault. Cần phân biệt *AI hẹp* — hệ làm tốt một nhiệm vụ trong phạm vi hẹp — với *AI tổng quát* (AGI), vốn là mục tiêu nghiên cứu và tranh luận, chưa phải một thành tựu đã có.

## Trực giác & ẩn dụ

Hãy xem AI như một **bộ điều khiển trong vòng phản hồi**, giống cách [[Điều khiển phản hồi]] mô tả hệ máy: *cảm biến* (dữ liệu, hình ảnh, văn bản) đo trạng thái môi trường; *bộ điều khiển* (mô hình học máy hoặc tập luật) quyết định; *cơ cấu chấp hành* (API, câu trả lời, cánh tay robot) hành động; môi trường thay đổi và vòng lặp tiếp tục.

Ẩn dụ khớp ở điểm cốt lõi: AI không phải "một câu trả lời đúng duy nhất" mà là một cơ chế tạo hành vi dựa trên quan sát và phản hồi. Nó lệch ở ba chỗ: (1) con người đặt *hàm mục tiêu* và dữ liệu, AI tối ưu chúng chứ không tự quyết định "điều đáng làm"; (2) biến quan sát không phải mọi thứ đang xảy ra, chỉ là phần được đo; (3) hệ thống thực còn dính thiên lệch dữ liệu, ảo giác và giới hạn tính toán — những thứ mà ẩn dụ bộ điều khiển không tự động khắc phục.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Thành phần | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Logic toán học, xác suất–thống kê, lý thuyết tính toán, tối ưu hóa; nền triết học về tri thức và nhận thức | "Mô hình suy luận trên tiền đề nào? Giả định gì?" |
| **Cấu trúc/cơ chế** | Biểu diễn tri thức (ký hiệu) *hoặc* học tham số từ dữ liệu; hàm mất mát; suy luận/sinh | "Tri thức nằm trong luật hay trong trọng số?" |
| **Hệ thống thực** | Hệ chuyên gia, thị giác máy tính, mô hình ngôn ngữ lớn, hệ gợi ý, tác tử tự động | "Đầu vào nào, đầu ra nào, độ trễ và chi phí bao nhiêu?" |
| **Ứng dụng có kiểm soát** | RAG/GraphRAG, ontology guardrail, human-in-the-loop, đánh giá rủi ro | "Sai thì ai phát hiện, ai chịu trách nhiệm?" |
| **Trong vault này** | [[Trí tuệ nhân tạo]] là top concept của lĩnh vực `Artificial Intelligence & LLM`; con: [[Mô hình ngôn ngữ lớn]], [[AI-Agent]], [[Neurosymbolic-AI]] | Xem thêm [[MOC - AI và Bản thể học]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh họa tự chế, không dùng số liệu thật.)* Một nhà máy muốn phát hiện vết xước trên vỏ linh kiện ở băng tải.

1. **Cách ký hiệu cổ điển:** kỹ sư viết luật "nếu diện tích vết xước > ngưỡng và độ tương phản > ngưỡng thì loại". Luật dễ giải thích, nhưng đổi ánh sáng hay vật liệu là phải sửa luật.
2. **Cách học từ dữ liệu:** camera chụp ảnh, mô hình học sâu được huấn luyện trên ảnh đã gán nhãn "đạt/lỗi" để phân loại; gọi đây là tầng *nhận thức*.
3. **Tầng hành động:** kết quả phân loại được chuyển cho PLC đẩy sản phẩm lỗi sang làn loại bỏ — AI là một khối trong hệ tự động hóa, không độc lập với [[PLC]].
4. **Vòng phản hồi:** người vận hành kiểm tra mẫu, gán lại nhãn các ca sai và đưa vào tập huấn luyện kỳ sau; nếu không có bước này, mô hình "trôi" theo thay đổi sản xuất.
5. **Câu hỏi hệ thống:** nếu ảnh thiếu sáng, AI sai — cần cảm biến tốt hơn, ngưỡng từ chối dự đoán thấp và người duyệt. Đây là lý do [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]] tách "năng lực mô hình" khỏi "độ tin cậy của quy trình".

## So sánh & phân biệt

| Tiêu chí | **Trí tuệ nhân tạo** | Tự động hóa truyền thống | Học máy (Machine Learning) | [[Neurosymbolic-AI]] |
|---|---|---|---|---|
| Nguồn hành vi | Học + suy luận + luật | Luật lập trình sẵn | Học từ dữ liệu | Kết hợp học với biểu tượng |
| Độ bao phủ | Cả tác vụ mở lẫn hẹp | Tác vụ lặp, ổn định | Tác vụ có dữ liệu mẫu | Tác vụ cần vừa mềm vừa kiểm chứng |
| Giải thích | Tùy mô hình | Rõ ràng | Thường khó | Có phần kiểm chứng được |

Cần phân biệt thêm: **AI** là lĩnh vực/khung mục tiêu; **học máy** là phương pháp; **học sâu** là họ mạng nơ-ron nhiều lớp; **[[Mô hình ngôn ngữ lớn]]** là một lớp ứng dụng hiện nay. Đồng nhất AI với một mô hình ngôn ngữ là thu hẹp lĩnh vực về đúng một họ kỹ thuật đang nổi bật.

## Ứng dụng trong vault & thực tế

- **Gốc phân cấp:** mọi khái niệm AI trong vault treo dưới nút này hoặc nút lân cận; xem [[MOC - AI và Bản thể học]] cho đường đọc từ khái niệm nền tới kiến trúc tri thức.
- **Nhánh kỹ thuật ngôn ngữ:** [[Mô hình ngôn ngữ lớn]] → [[Transformer]], [[Embedding]], [[Prompt-Engineering]], [[RAG]], [[GraphRAG]], [[Tìm kiếm vector]].
- **Nhánh hành động:** [[AI-Agent]] với [[Vòng lặp Perceive–Decide–Act]], [[Human-in-the-loop]] và [[MCP (Model Context Protocol)]].
- **Nhánh lai & kiểm chứng:** [[Neurosymbolic-AI]] nối với [[Ontology (tin học)]], [[Đồ thị tri thức]], [[RDF]], [[RDFS]], [[OWL]], [[SHACL]]; [[Triển khai guardrail ontology cho agent - từ slide tới code]] là ví dụ triển khai.
- **Rủi ro:** [[AI Hallucination]], [[Rủi ro ảo giác AI]], [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]].
- **Cảm hứng sinh học:** [[Sinh học thần kinh]] — mạng nơ-ron nhân tạo lấy cảm hứng từ nơ-ron sinh học, nhưng không phải bản mô phỏng trung thực của não.
- **Trong tự động hóa & Lean:** [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]] dùng AI để phát hiện lỗi trên dây chuyền.
- **Nền triết học:** [[Bản thể học]], [[Nhận thức luận]], [[Giới hạn nhận thức]]; [[Định lý bất toàn - Godel]] thường được dẫn như phép tương tự về giới hạn của hệ hình thức, cần đọc cẩn trọng và không suy rộng thành "giới hạn của AI".

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Đồng nhất AI với chatbot.** Chatbot là một ứng dụng; AI còn gồm thị giác, điều khiển, gợi ý, suy luận hình thức.
- **Cho rằng AI "khách quan".** Mô hình phản ánh dữ liệu huấn luyện; thiên lệch dữ liệu thành thiên lệch hành vi.
- **Nghĩ trôi chảy là đúng.** [[AI Hallucination]] cho thấy đầu ra hợp lý về hình thức vẫn có thể sai sự thật.
- **Bỏ qua vòng đời:** dữ liệu lệch, mô hình lỗi thời, chi phí suy luận, thiếu người phê duyệt.
- **Tự kiểm:** (1) Hệ đang quan sát gì và *không* quan sát gì? (2) Hàm mục tiêu do ai đặt, có phản tác dụng khi bị tối ưu cực đoan không? (3) Quyết định có truy vết được về bằng chứng/định nghĩa? (4) Điểm nào buộc con người phê duyệt?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Artificial Intelligence & LLM`)
* **Khái niệm hẹp hơn (Narrower):** [[Mô hình ngôn ngữ lớn]], [[AI-Agent]], [[Neurosymbolic-AI]]
* **Khái niệm liên quan ngang hàng (Related):** [[Sinh học thần kinh]]

## Liên kết trong vault

- [[Mô hình ngôn ngữ lớn]]
- [[AI-Agent]]
- [[Neurosymbolic-AI]]
- [[Sinh học thần kinh]]
- [[MOC - AI và Bản thể học]]
- [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
- [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]
- [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Frontmatter:** không khai báo `source` hay `evidence`; không có nguồn ngoài nào được lưu trong note này.
- **Tham chiếu nội bộ:** [[MOC - AI và Bản thể học]] (nơi tập hợp các liên kết Wikipedia về Trí tuệ nhân tạo, Mô hình ngôn ngữ lớn, Tác nhân tự trị) và [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]].
- **Liên kết trong vault:** [[Mô hình ngôn ngữ lớn]], [[AI-Agent]], [[Neurosymbolic-AI]], [[Sinh học thần kinh]]
