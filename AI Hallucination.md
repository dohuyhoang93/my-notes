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
dateModified: "2026-12-17T18:00:40+07:00"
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

Hiện tượng mô hình ngôn ngữ tạo ra nội dung trôi chảy nhưng sai sự thật hoặc không có căn cứ, thường do tối ưu xác suất chuỗi token thay vì kiểm chứng nguồn.

## Điểm cốt lõi

- Không phải lỗi ngẫu nhiên đơn lẻ: mô hình luôn tạo đầu ra hợp lý về hình thức, kể cả khi thiếu tri thức.
- Các dạng: bịa nguồn/trích dẫn, sai số liệu, nhầm thực thể, suy luận đúng tiền đề nhưng kết luận sai.
- Giảm thiểu: [[RAG]] có bằng chứng, ràng buộc ontology, kiểm tra chéo, [[Human-in-the-loop]].
- Bản tiếng Việt trong vault: [[Rủi ro ảo giác AI]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Rủi ro ảo giác AI]], [[RAG]], [[Nhận thức luận]], [[Human-in-the-loop]]

## Liên kết trong vault

- [[Rủi ro ảo giác AI]]
- [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence)>
- **Liên kết trong vault:** [[Rủi ro ảo giác AI]]
- **Liên kết trong vault:** [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]
