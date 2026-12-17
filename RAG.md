---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180036"
name: "RAG"
skos:prefLabel: "RAG"
skos:altLabel:
  - "Retrieval-Augmented Generation"
  - "Truy hồi tăng cường sinh"
skos:definition: "Retrieval-Augmented Generation — kỹ thuật nối mô hình ngôn ngữ với kho tri thức ngoài: truy hồi đoạn văn liên quan rồi đưa vào ngữ cảnh để mô hình trả lời dựa trên bằng chứng."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Mô hình ngôn ngữ lớn]]"
skos:narrower: []
skos:related:
  - "[[GraphRAG]]"
  - "[[Embedding]]"
  - "[[Tìm kiếm vector]]"
  - "[[Mô hình ngôn ngữ lớn]]"
dateCreated: "2026-12-17T18:00:36+07:00"
dateModified: "2026-12-17T18:00:36+07:00"
inLanguage: "vi"
keywords:
  - rag
  - retrieval-augmented-generation
  - retrieval
  - llm
tags:
  - rag
  - retrieval-augmented-generation
  - retrieval
  - llm
source: "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"
creativeWorkStatus: "growing"
---

# RAG

## Định nghĩa cốt lõi (Definition)

Retrieval-Augmented Generation — kỹ thuật nối mô hình ngôn ngữ với kho tri thức ngoài: truy hồi đoạn văn liên quan rồi đưa vào ngữ cảnh để mô hình trả lời dựa trên bằng chứng.

## Điểm cốt lõi

- Quy trình: chunk tài liệu → [[Embedding]] → lưu [[Tìm kiếm vector]] → truy vấn top-k → ghép vào prompt.
- Giảm ảo giác nhưng không xoá: nếu truy hồi sai hoặc ngữ cảnh mâu thuẫn, mô hình vẫn có thể trả lời sai.
- Hạn chế của RAG phẳng: không nắm quan hệ giữa các đoạn — [[GraphRAG]] bổ sung đồ thị tri thức.
- Cần đo chất lượng truy hồi (recall@k, precision) tách khỏi chất lượng sinh.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[GraphRAG]], [[Embedding]], [[Tìm kiếm vector]], [[Mô hình ngôn ngữ lớn]]

## Liên kết trong vault

- [[GraphRAG]]
- [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Retrieval-augmented_generation>
- **Liên kết trong vault:** [[GraphRAG]]
- **Liên kết trong vault:** [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
