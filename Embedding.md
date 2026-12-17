---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180038"
name: "Embedding"
skos:prefLabel: "Embedding"
skos:altLabel:
  - "Vector embedding"
  - "Nhúng vector"
skos:definition: "Biểu diễn một đối tượng (từ, câu, ảnh) thành vector số trong không gian nhiều chiều sao cho các đối tượng tương tự nằm gần nhau; là đầu vào của tìm kiếm ngữ nghĩa và RAG."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Mô hình ngôn ngữ lớn]]"
skos:narrower: []
skos:related:
  - "[[Tìm kiếm vector]]"
  - "[[RAG]]"
  - "[[Transformer]]"
  - "[[Mô hình ngôn ngữ lớn]]"
dateCreated: "2026-12-17T18:00:38+07:00"
dateModified: "2026-12-17T18:00:38+07:00"
inLanguage: "vi"
keywords:
  - embedding
  - vector-representation
  - semantic-search
tags:
  - embedding
  - vector-representation
  - semantic-search
source: "https://en.wikipedia.org/wiki/Word_embedding"
creativeWorkStatus: "growing"
---

# Embedding

## Định nghĩa cốt lõi (Definition)

Biểu diễn một đối tượng (từ, câu, ảnh) thành vector số trong không gian nhiều chiều sao cho các đối tượng tương tự nằm gần nhau; là đầu vào của tìm kiếm ngữ nghĩa và RAG.

## Điểm cốt lõi

- Khoảng cách thường dùng: cosine, tích vô hướng, Euclid; chuẩn hoá vector để so sánh ổn định.
- Embedding học được từ dữ liệu nên phản ánh thiên lệch của dữ liệu huấn luyện.
- Không giải thích trực tiếp được: mỗi chiều không có nghĩa rõ ràng, khó truy vết lỗi.
- Là mắt xích giữa [[Transformer]] và [[Tìm kiếm vector]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Tìm kiếm vector]], [[RAG]], [[Transformer]], [[Mô hình ngôn ngữ lớn]]

## Liên kết trong vault

- [[Mô hình ngôn ngữ lớn]]
- [[GraphRAG]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Word_embedding>
- **Liên kết trong vault:** [[Mô hình ngôn ngữ lớn]]
- **Liên kết trong vault:** [[GraphRAG]]
