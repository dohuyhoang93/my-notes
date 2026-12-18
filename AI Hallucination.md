---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180040"
name: "AI Hallucination"
skos:prefLabel: "AI Hallucination"
skos:altLabel:
  - "Hallucination"
  - "Ảo giác AI"
  - "Confabulation"
skos:definition: "Hiện tượng mô hình ngôn ngữ tạo ra nội dung trôi chảy nhưng sai sự thật hoặc không có căn cứ, thường do tối ưu xác suất chuỗi token thay vì kiểm chứng nguồn."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Mô hình ngôn ngữ lớn]]"
skos:narrower: []
skos:related:
  - "[[Rủi ro ảo giác AI]]"
  - "[[RAG]]"
  - "[[Nhận thức luận]]"
  - "[[Human-in-the-loop]]"
dateCreated: "2026-12-17T18:00:40+07:00"
dateModified: "2026-12-18T23:16:00+07:00"
inLanguage: "vi"
keywords:
  - hallucination
  - llm
  - factuality
  - reliability
tags:
  - hallucination
  - llm
  - factuality
  - reliability
source: "https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence)"
creativeWorkStatus: "growing"
---

# AI Hallucination

## Định nghĩa cốt lõi (Definition)

**AI Hallucination (ảo giác AI)** là hiện tượng mô hình ngôn ngữ tạo ra nội dung trôi chảy, đúng ngữ pháp và có vẻ hợp lý nhưng **sai sự thật hoặc không có căn cứ** trong nguồn, thường do mô hình tối ưu xác suất chuỗi token thay vì kiểm chứng sự thật. Đây không phải lỗi ngẫu nhiên đơn lẻ: mô hình luôn phải sinh ra một token "nghe hợp lý nhất", kể cả khi thiếu tri thức, và không có tầng độc lập nào tự động bác bỏ phát biểu sai.

Từ "hallucination" mang tính ẩn dụ; một số tài liệu dùng **confabulation** để nhấn mạnh rằng mô hình "bịa bù" chi tiết để lấp chỗ trống mà không có ý định lừa dối. Cần phân biệt ảo giác với câu trả lời sai do dữ liệu nguồn sai, với lỗi tính toán, và với việc mô hình từ chối trả lời khi thiếu căn cứ.

## Trực giác & ẩn dụ

Ẩn dụ: một **người kể chuyện trôi chảy nhưng không có ghi chú**, hay một thí sinh phải viết bài cho câu hỏi không biết đáp án. Người kể luôn phải nói tiếp câu chuyện; khi thiếu dữ kiện, họ lấp chỗ trống bằng chi tiết nghe hợp lý nhất — tên gọi, ngày tháng, trích dẫn, số hiệu.

Ẩn dụ khớp ở ba điểm: (1) nội dung bịa vẫn nhất quán về văn phong và cấu trúc; (2) người nghe dễ tin vì sự trôi chảy; (3) mô hình không tự biết mình đang bịa, không có tín hiệu "không biết" trừ khi được thiết kế để thừa nhận giới hạn.

Chỗ **chưa khớp**: người kể có thể biết mình đang nói dối, còn mô hình thì không có ý định lừa — ảo giác là hiện tượng nhận thức luận hơn là đạo đức. Khác với trí nhớ con người, mỗi lần sinh lại có thể khác; không thể "nhắc nó nhớ lại" như nhắc một người.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ý nghĩa thực dụng |
|---|---|---|
| **Lý thuyết nền** | LLM sinh token theo phân phối xác suất có điều kiện; tri thức nằm phân tán trong tham số; không có ngữ nghĩa được kiểm chứng | Mô hình tối ưu "nghe hợp lý", không tối ưu "đúng" |
| **Nguyên nhân & dạng** | Bịa nguồn/trích dẫn, sai số liệu, nhầm thực thể, trộn chính sách cũ–mới, suy luận sai dù tiền đề đúng | Phân loại lỗi để chọn biện pháp tương ứng |
| **Giảm thiểu** | [[RAG]] có bằng chứng kèm trích dẫn, ràng buộc [[Ontology (tin học)]]/[[SHACL]], kiểm tra chéo, chấm điểm tự tin, [[Human-in-the-loop]] | Cần tầng truy hồi + kiểm chứng + quy trình, không chỉ "prompt tốt hơn" |
| **Đánh giá & rủi ro** | Đo tỉ lệ ảo giác theo lĩnh vực; [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]; [[Rủi ro ảo giác AI]] | Rủi ro tăng khi đầu ra đi thẳng vào quyết định không người duyệt |
| **Trong vault này** | [[Rủi ro ảo giác AI]], [[RAG]], [[GraphRAG Zero]], [[Nhận thức luận]] | Vault có cả nhánh lý thuyết (nhận thức) lẫn vận hành (rủi ro) |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải tình huống có thật.)*

Một trợ lý tra cứu quy trình bảo trì được hỏi: "Van an toàn cần kiểm định định kỳ bao lâu, theo tài liệu nào?" Mô hình trả lời: "6 tháng, theo tiêu chuẩn ISO XXXX mục 4.2" — nghe rất chắc chắn, nhưng tài liệu thực tế ghi 12 tháng và không hề có tiêu chuẩn ISO XXXX.

1. **Vì sao nghe thật:** tên tiêu chuẩn đúng định dạng, số điều khoản cụ thể, giọng điệu tự tin, không có dấu hiệu lưỡng lự.
2. **Điều tra nếu có [[RAG]]:** kiểm tra đoạn được truy hồi — hoặc không có đoạn nào nói 6 tháng, hoặc đoạn nói 6 tháng thuộc phiên bản hết hiệu lực. Hai nguồn lỗi khác nhau: truy hồi sai và sinh bịa.
3. **Biện pháp tương ứng:** buộc trích dẫn đoạn nguồn hoặc block-ID; nếu không có bằng chứng thì trả lời "không đủ căn cứ"; lọc tài liệu theo phiên bản và ngày hiệu lực; đưa người kiểm tra trước khi phát hành.
4. **Bài học:** sự tự tin của giọng văn không phải thước đo độ tin cậy. Cần kiểm chứng từng khẳng định quan trọng bằng nguồn độc lập.

## So sánh & phân biệt

| Tiêu chí | **AI Hallucination** | **Rủi ro ảo giác AI** | **Sai số kỹ thuật (nhầm phép tính, dữ liệu bẩn)** | **Từ chối trả lời (abstention)** |
|---|---|---|---|---|
| Bản chất | Hiện tượng ở đầu ra: nội dung bịa hoặc sai, không có căn cứ | Khái niệm quản trị rủi ro: tác động khi ảo giác gây thiệt hại | Lỗi kỹ thuật hoặc lỗi đầu vào, có thể đo và sửa | Mô hình thừa nhận không đủ căn cứ |
| Câu hỏi trọng tâm | Vì sao và bằng cách nào mô hình tạo nội dung sai | Hậu quả tài chính, vận hành, uy tín là gì | Nguyên nhân nằm ở dữ liệu hay phép toán | Làm sao biết và nói giới hạn của mình |
| Đo lường | Tỉ lệ khẳng định không được nguồn hỗ trợ | Ma trận xác suất–tác động, biện pháp kiểm soát | Sai số kỹ thuật | Tỉ lệ từ chối đúng và tỉ lệ từ chối lỡ |

**Phân biệt:** ảo giác không phải "nói dối" (không có ý định); không phải mọi câu trả lời sai (có thể đúng theo nguồn nhưng nguồn sai); và khác ảo giác trong tri giác của con người. [[Nhận thức luận]] giúp đặt câu hỏi "mô hình biết điều này bằng cách nào, bằng chứng là gì?"; còn [[RAG]] là biện pháp kỹ thuật, không phải bảo đảm tuyệt đối.

## Ứng dụng trong vault & thực tế

- **Giảm thiểu kỹ thuật:** [[RAG]] neo câu trả lời vào đoạn bằng chứng; [[GraphRAG]] và [[GraphRAG Zero]] giúp bằng chứng có cấu trúc hơn nhưng vẫn phải đo độ bao phủ bằng chứng tách khỏi chất lượng diễn đạt (xem [[GraphRAG Zero]]).
- **Ràng buộc hình thức:** ontology, TBox–ABox, SHACL, Datalog và guardrail; xem [[Triển khai guardrail ontology cho agent - từ slide tới code]].
- **Quy trình:** [[Human-in-the-loop]] và [[Vòng lặp Perceive–Decide–Act]] cho tác nhân có hành động; [[MCP (Model Context Protocol)]] cho việc gọi công cụ; [[Prompt-Engineering]] với yêu cầu trích dẫn và nói rõ khi không chắc.
- **Rủi ro và phản biện:** [[Rủi ro ảo giác AI]], [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]], [[Tư duy phản biện Paul-Elder]] và [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] để chất vấn giả định và bằng chứng.
- **Thực tế:** coi đầu ra LLM là bản nháp cần kiểm chứng, nhất là trích dẫn pháp lý, số liệu, y tế; ghi log nguồn và người duyệt.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — "Mô hình tự tin nên đúng":** độ trôi chảy không bảo đảm sự thật; đó chính là cơ chế sinh ảo giác.
- **Lỗi 2 — "Bật RAG là hết":** truy hồi sai, ngữ cảnh mâu thuẫn hoặc bị bỏ qua vẫn gây ảo giác.
- **Lỗi 3 — Hỏi mô hình "bạn có chắc không?":** tự đánh giá không đáng tin tuyệt đối; cần kiểm chứng bên ngoài.
- **Lỗi 4 — Trừng phạt mọi câu "tôi không biết":** vô tình khuyến khích hệ thống bịa thay vì từ chối.
- **Lỗi 5 — Chỉ kiểm tra câu trả lời cuối, không kiểm tra bằng chứng:** có thể trôi chảy nhưng rỗng căn cứ.
- **Hỏi tự kiểm:** Khẳng định này dựa trên nguồn nào? Có đoạn trích hoặc block-ID cụ thể không? Nếu bỏ đoạn nguồn, câu trả lời còn giữ không? Mô hình có thừa nhận giới hạn không? Ai chịu trách nhiệm khi sai?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Rủi ro ảo giác AI]], [[RAG]], [[Nhận thức luận]], [[Human-in-the-loop]]

## Liên kết trong vault

- [[Mô hình ngôn ngữ lớn]]
- [[RAG]]
- [[GraphRAG Zero]]
- [[Rủi ro ảo giác AI]]
- [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]
- [[Nhận thức luận]]
- [[Human-in-the-loop]]
- [[Prompt-Engineering]]
- [[Triển khai guardrail ontology cho agent - từ slide tới code]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence)>
- **Liên kết trong vault:** [[Rủi ro ảo giác AI]]
- **Liên kết trong vault:** [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]
