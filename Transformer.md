---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180037"
name: "Transformer"
skos:prefLabel: "Transformer"
skos:altLabel:
  - "Transformer architecture"
  - "Self-attention network"
skos:definition: "Kiến trúc mạng nơ-ron dựa trên cơ chế self-attention (Vaswani và cộng sự, 2017), xử lý song song toàn bộ chuỗi và học quan hệ giữa các vị trí mà không cần hồi quy tuần tự."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Mô hình ngôn ngữ lớn]]"
skos:narrower: []
skos:related:
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[Embedding]]"
  - "[[Sinh học thần kinh]]"
dateCreated: "2026-12-17T18:00:37+07:00"
dateModified: "2026-12-17T18:00:37+07:00"
inLanguage: "vi"
keywords:
  - transformer
  - self-attention
  - deep-learning
  - llm
tags:
  - transformer
  - self-attention
  - deep-learning
  - llm
source: "https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture)"
creativeWorkStatus: "growing"
---

# Transformer

## Định nghĩa cốt lõi (Definition)

Kiến trúc mạng nơ-ron dựa trên cơ chế self-attention (Vaswani và cộng sự, 2017), xử lý song song toàn bộ chuỗi và học quan hệ giữa các vị trí mà không cần hồi quy tuần tự.

## Điểm cốt lõi

- **Self-attention:** mỗi token tạo query/key/value; trọng số chú ý quyết định token nào quan trọng với token nào.
- **Multi-head attention** học nhiều kiểu quan hệ song song; positional encoding giữ thông tin thứ tự.
- Huấn luyện song song trên GPU nên mở đường cho mô hình tỷ tham số — nền của [[Mô hình ngôn ngữ lớn]].
- Chi phí chú ý tăng bậc hai theo độ dài chuỗi; nhiều biến thể (sparse, linear) cố giảm chi phí.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Mô hình ngôn ngữ lớn]], [[Embedding]], [[Sinh học thần kinh]]

## Liên kết trong vault

- [[Mô hình ngôn ngữ lớn]]
- [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture)>
- **Liên kết trong vault:** [[Mô hình ngôn ngữ lớn]]
- **Liên kết trong vault:** [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
