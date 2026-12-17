---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180034"
name: "Human-in-the-loop"
skos:prefLabel: "Human-in-the-loop"
skos:altLabel:
  - "HITL"
  - "Human in the loop"
  - "Con người trong vòng lặp"
skos:definition: "Mẫu thiết kế đưa con người vào vòng quyết định của hệ tự động tại các điểm quan trọng — phê duyệt, sửa lỗi hoặc can thiệp dừng — thay vì để hệ hành động hoàn toàn tự trị."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[AI-Agent]]"
skos:narrower: []
skos:related:
  - "[[Gate và Approval]]"
  - "[[Rủi ro ảo giác AI]]"
  - "[[Epistemic trust]]"
  - "[[AI-Agent]]"
dateCreated: "2026-12-17T18:00:34+07:00"
dateModified: "2026-12-17T18:00:34+07:00"
inLanguage: "vi"
keywords:
  - human-in-the-loop
  - hitl
  - oversight
  - approval
tags:
  - human-in-the-loop
  - hitl
  - oversight
  - approval
source: "https://en.wikipedia.org/wiki/Human-in-the-loop"
creativeWorkStatus: "growing"
---

# Human-in-the-loop

## Định nghĩa cốt lõi (Definition)

Mẫu thiết kế đưa con người vào vòng quyết định của hệ tự động tại các điểm quan trọng — phê duyệt, sửa lỗi hoặc can thiệp dừng — thay vì để hệ hành động hoàn toàn tự trị.

## Điểm cốt lõi

- Điểm chèn thường là trước hành động có tác dụng phụ không thể hoàn tác (chuyển tiền, xoá dữ liệu, gửi email).
- Cần thiết kế tốt để không thành “hộp duyệt” hình thức: hiển thị bằng chứng, lý do và lựa chọn thay thế.
- Đánh đổi giữa an toàn và thông lượng; tự động hoá dần khi độ tin cậy tăng.
- Là một lớp của guardrail agent, liên hệ [[Gate và Approval]] và [[Rủi ro ảo giác AI]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[AI-Agent]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Gate và Approval]], [[Rủi ro ảo giác AI]], [[Epistemic trust]], [[AI-Agent]]

## Liên kết trong vault

- [[Triển khai guardrail ontology cho agent - từ slide tới code]]
- [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Human-in-the-loop>
- **Liên kết trong vault:** [[Triển khai guardrail ontology cho agent - từ slide tới code]]
- **Liên kết trong vault:** [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]
