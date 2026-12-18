---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261208133802"
name: "Mô hình ngôn ngữ lớn"
skos:prefLabel: "Mô hình ngôn ngữ lớn"
skos:altLabel:
  - "LLM"
  - "Large Language Model"
skos:definition: "Mô hình học sâu được huấn luyện trên tập dữ liệu văn bản khổng lồ dựa trên kiến trúc Transformer để hiểu và sinh ngôn ngữ tự nhiên."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Trí tuệ nhân tạo]]"
skos:narrower:
  - "[[Prompt-Engineering]]"
  - "[[AI Hallucination]]"
  - "[[Embedding]]"
  - "[[RAG]]"
  - "[[Transformer]]"
skos:related:
  - "[[Rủi ro ảo giác AI]]"
dateCreated: "2026-12-08T13:38:02+07:00"
dateModified: "2026-12-18T23:15:00+07:00"
inLanguage: "vi"
keywords:
  - ai-llm
tags:
  - ai-llm
creativeWorkStatus: "evergreen"
---

# Mô hình ngôn ngữ lớn

## Định nghĩa cốt lõi (Definition)

**Mô hình ngôn ngữ lớn** (LLM, large language model) là mô hình ngôn ngữ dựa trên mạng nơ-ron nhân tạo với hàng tỷ tham số, được huấn luyện trên kho văn bản khổng lồ theo mục tiêu dự đoán token tiếp theo (hoặc lấp chỗ trống), nhờ đó có khả năng hiểu và sinh ngôn ngữ tự nhiên và suy luận trên ngữ cảnh phức tạp. Không có ranh giới số học cứng giữa "mô hình ngôn ngữ" và "mô hình ngôn ngữ *lớn*": chữ "lớn" nói về quy mô tham số, dữ liệu và tính toán — đủ để xuất hiện những hành vi không có ở mô hình nhỏ như học trong ngữ cảnh (in-context learning), làm theo chỉ dẫn, viết mã và lập luận nhiều bước.

Kiến trúc phổ biến là [[Transformer]] (thường ở dạng decoder-only cho mô hình sinh); đầu vào được cắt thành token — đơn vị nhỏ hơn từ, có thể là mảnh từ hoặc dấu câu — rồi ánh xạ qua bảng [[Embedding]]. Huấn luyện chủ yếu là *tự giám sát*: nhãn chính là token kế tiếp trong văn bản. Sau đó mô hình thường được tinh chỉnh theo chỉ dẫn và phản hồi của con người để hành xử như trợ lý hội thoại; phần lớn "năng lực" mà người dùng thấy nằm ở cách đóng gói ngữ cảnh và chỉ dẫn, không chỉ ở trọng số.

## Trực giác & ẩn dụ

Hãy nghĩ tới một **người đọc khổng lồ** đã xem qua rất nhiều văn bản và giờ chơi trò *đoán từ tiếp theo*: đưa phần đầu câu, người đó viết tiếp từ có vẻ hợp nhất. Vì đã "đọc" nhiều cấu trúc — câu chuyện, lập luận, đoạn mã, hội thoại — người đó viết tiếp trôi chảy và nhiều khi hợp lý.

Ẩn dụ khớp ở cơ chế: sinh ngôn ngữ là dự đoán phân phối token dựa trên ngữ cảnh. Nhưng nó lệch ở ba điểm quan trọng: (1) mô hình không tra cứu một cơ sở dữ liệu sự thật, mà nén thống kê vào hàng tỷ trọng số; (2) nó không có ý thức về điều mình nói sai — độ trôi chảy và độ chính xác đến từ hai cơ chế khác nhau, nên sinh ra [[AI Hallucination]]; (3) người viết thật cập nhật sự kiện hôm nay, còn mô hình chỉ biết dữ liệu tới thời điểm huấn luyện, trừ khi được cấp bằng chứng mới qua [[RAG]].

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Thành phần | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Xác suất có điều kiện của token theo ngữ cảnh; học thống kê và tối ưu gradient; nền nhận thức luận về bằng chứng | "Mô hình học tương quan gì trong dữ liệu?" |
| **Cấu trúc/cơ chế** | Tokenizer → [[Embedding]] → các khối [[Transformer]] → phân phối token kế tiếp; tinh chỉnh theo chỉ dẫn/phản hồi | "Ngữ cảnh nào được nhìn thấy, token nào bị che?" |
| **Hệ thống thực** | Mô hình nền + cửa sổ ngữ cảnh + máy chủ suy luận; ứng dụng: trợ lý, tóm tắt, dịch, sinh mã | "Chi phí, độ trễ, độ dài ngữ cảnh và dữ liệu tới hạn?" |
| **Ứng dụng có kiểm soát** | [[RAG]], [[GraphRAG]], công cụ/[[MCP (Model Context Protocol)]], human-in-the-loop, guardrail ontology | "Bằng chứng đến từ đâu, ai phê duyệt câu trả lời?" |
| **Trong vault này** | Broader: [[Trí tuệ nhân tạo]]; narrower: [[Transformer]], [[Embedding]], [[Prompt-Engineering]], [[AI Hallucination]], [[RAG]] | Xem [[MOC - AI và Bản thể học]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh họa tự chế, không trích số liệu thật.)* Một trợ lý nội bộ trả lời câu hỏi về quy trình bảo trì máy.

- **Không có ngữ cảnh ngoài:** người hỏi "bao lâu phải thay dầu?"; mô hình trả lời nghe hợp lý nhưng có thể nhầm con số/thời hạn của một hãng máy khác — đó là dự đoán văn bản, không phải tra hồ sơ của nhà máy.
- **Có [[RAG]]:** hệ thống cắt tài liệu bảo trì thành đoạn, nhúng bằng [[Embedding]], lưu vào [[Tìm kiếm vector]]; khi có câu hỏi, nó lấy top-k đoạn và ghép vào prompt. Mô hình trả lời *dựa trên đoạn được cấp*, nhưng nếu truy hồi trượt hoặc hai tài liệu mâu thuẫn, nó vẫn có thể tổng hợp sai.
- **Có [[Prompt-Engineering]]:** chỉ dẫn rõ ràng "chỉ dùng tài liệu kèm theo, nếu không thấy thì nói không rõ" giúp giảm bịa nhưng không xóa bỏ hoàn toàn.
- **Có kiểm soát:** trả lời phải kèm mã tài liệu/phiên bản, hoặc chuyển cho kỹ sư duyệt ([[Human-in-the-loop]]). Bài học: LLM là *bộ sinh*; chất lượng câu trả lời phụ thuộc cả chất lượng bằng chứng được cấp.

## So sánh & phân biệt

| Tiêu chí | **Mô hình ngôn ngữ lớn** | Hệ chuyên gia | [[RAG]] | [[AI-Agent]] |
|---|---|---|---|---|
| Bản chất | Hàm dự đoán token học từ dữ liệu | Tập luật do chuyên gia viết | Kiến trúc thêm bằng chứng vào ngữ cảnh | Vòng lặp quyết định–hành động dùng LLM |
| Tri thức | Nằm trong trọng số, cố định sau huấn luyện | Nằm trong luật, sửa được | Tài liệu ngoài, cập nhật được | Bộ nhớ + công cụ + môi trường |
| Giải thích | Rất khó | Rõ | Truy được nguồn đoạn trích | Truy được hành động/ghi chú |
| Điểm yếu | Ảo giác, thiên lệch, chi phí | Giòn, không linh hoạt | Phụ thuộc truy hồi | Sinh sai dây chuyền nếu thiếu kiểm soát |

LLM không phải là RAG hay agent: LLM là nhân sinh ngôn ngữ; RAG là cách *cấp bằng chứng*; agent là cách *đóng vòng hành động*. Cũng đừng lẫn LLM với mô hình thống kê n-gram cũ: khác biệt định tính nằm ở cách biểu diễn ngữ cảnh bằng attention và quy mô học, không phải ở chỗ "có xác suất" (cả hai đều là xác suất).

## Ứng dụng trong vault & thực tế

- **Chuỗi kỹ thuật:** [[Transformer]] → [[Embedding]] → LLM → [[RAG]] → [[Tìm kiếm vector]] → [[GraphRAG]]; bài phân tích [[GraphRAG Zero]] cho thấy cuộc tranh luận đang chuyển từ "tìm đoạn văn gần nhất" sang "cung cấp đủ bằng chứng cho suy luận".
- **Điều khiển đầu vào:** [[Prompt-Engineering]]; giao thức công cụ: [[MCP (Model Context Protocol)]].
- **Tác nhân:** [[AI-Agent]] vận hành LLM trong [[Vòng lặp Perceive–Decide–Act]]; thêm [[Human-in-the-loop]] làm điểm duyệt.
- **Ngữ nghĩa & kiểm chứng:** [[Ontology (tin học)]], [[Đồ thị tri thức]], [[TBox và ABox]], [[RDF]]/[[RDFS]]/[[OWL]]/[[SHACL]]; xem [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] và [[Triển khai guardrail ontology cho agent - từ slide tới code]].
- **Rủi ro & đánh giá:** [[AI Hallucination]], [[Rủi ro ảo giác AI]], [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]].
- **Nhìn theo hệ thống:** [[Tồn lượng và dòng]], [[Vòng phản hồi]], [[Độ trễ]] và [[MOC - Tư duy hệ thống và Công cụ tư duy]] giúp đọc hệ sinh thái LLM như các vòng phản hồi thay vì một mô hình đơn lẻ.
- **Trong chính vault này:** LLM và agent đọc frontmatter, wikilink, block-ID theo hướng dẫn vận hành; cấu trúc chuẩn hóa (SKOS/Schema.org) là thứ giúp chúng định tuyến thay vì đoán.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Nói trôi chảy nghĩa là biết sự thật."** LLM tối ưu xác suất chuỗi token, không tra cứu sự thật.
- **"Nhiều tham số hơn là chắc chắn đúng hơn."** Quy mô cải thiện năng lực ngôn ngữ nhưng không thay thế bằng chứng, kiểm chứng hay tiêu chí đánh giá.
- **"Cửa sổ ngữ cảnh lớn thay thế RAG."** Ngữ cảnh dài vẫn cần chọn lọc bằng chứng; nhồi nhiều đoạn làm tăng chi phí, nhiễu và nguy cơ bỏ sót thông tin quan trọng.
- **"LLM là agent."** Thiếu công cụ, bộ nhớ, vòng lặp và điều kiện dừng thì mới chỉ là bộ sinh văn bản.
- **"Prompt là câu thần chú."** Prompt tốt cần dữ liệu đúng, cấu trúc rõ, tiêu chí nghiệm thu và phép đo.
- **Tự kiểm:** (1) Câu trả lời dựa trên bằng chứng nào, truy được không? (2) Nếu mô hình bịa, cơ chế nào phát hiện? (3) Chi phí/độ trễ có nằm trong ngưỡng vận hành? (4) Dữ liệu huấn luyện hoặc tài liệu nguồn có thể gây thiên lệch gì?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Trí tuệ nhân tạo]]
* **Khái niệm hẹp hơn (Narrower):** [[Prompt-Engineering]], [[AI Hallucination]], [[Embedding]], [[RAG]], [[Transformer]]
* **Khái niệm liên quan ngang hàng (Related):** [[Rủi ro ảo giác AI]]

## Liên kết trong vault

- [[Trí tuệ nhân tạo]]
- [[Transformer]]
- [[Embedding]]
- [[RAG]]
- [[GraphRAG]]
- [[GraphRAG Zero]]
- [[Tìm kiếm vector]]
- [[Prompt-Engineering]]
- [[AI Hallucination]]
- [[Rủi ro ảo giác AI]]
- [[AI-Agent]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Frontmatter:** không khai báo `source` hay `evidence`; không có nguồn ngoài nào được lưu trong note này.
- **Tham chiếu nội bộ:** [[MOC - AI và Bản thể học]] — nơi tập hợp các liên kết nguồn của cụm (Wikipedia *Mô hình ngôn ngữ lớn*; OpenAI, *Understanding Large Language Models*).
- **Liên kết trong vault:** [[Transformer]], [[Embedding]], [[RAG]], [[Prompt-Engineering]], [[AI Hallucination]], [[Rủi ro ảo giác AI]]
