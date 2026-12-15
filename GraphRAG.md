---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209150002"
name: "GraphRAG"
skos:prefLabel: "GraphRAG"
skos:altLabel:
  - "Graph Retrieval-Augmented Generation"
skos:definition: "Biến thể của Retrieval-Augmented Generation dùng đồ thị tri thức thay cho (hoặc bổ sung cho) chỉ mục vector: truy xuất theo thực thể và quan hệ, rồi suy luận nhiều bước trên đồ thị — khắc phục điểm yếu của Vector RAG khi câu hỏi cần nối nhiều mẩu bằng chứng rời rạc."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Đồ thị tri thức]]"
skos:related:
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[Ontology (tin học)]]"
  - "[[Prompt-Engineering|Prompt Engineering]]"
dateCreated: "2026-12-09T14:52:35+07:00"
dateModified: "2026-12-15T16:00:09+07:00"
inLanguage: "vi"
keywords:
  - graph-rag
  - vector-rag
  - knowledge-graph
  - retrieval-augmented
tags:
  - graph-rag
  - vector-rag
  - knowledge-graph
  - retrieval-augmented
source: "https://vi.wikipedia.org/wiki/Graph_RAG"
creativeWorkStatus: "growing"
---

# GraphRAG

## Ghi nguồn

- **Wikipedia:** [Graph RAG](https://vi.wikipedia.org/wiki/Graph_RAG) – Concept overview and difference to Vector RAG.
- **Article chính:** "Graph RAG vs Vector RAG" – Medium datastax (2024) – So sánh hai phương pháp Retrieval-Augmented Generation.
- **Kết nối trong vault:** [[Mô hình ngôn ngữ lớn]] (triển khai), [[Ontology (tin học)]] (cấu trúc dữ liệu), [[Prompt-Engineering|Prompt Engineering]] (cách đặt câu hỏi).

## Tổng quan

GraphRAG là phương pháp Retrieval-Augmented Generation sử dụng kiến thức đồ thị (knowledge graph) để cải thiện khả năng truy xuất và reasoning của hệ thống LLM, giải quyết các hạn chế của Vector RAG về Logic và reasoning đa bước.

<!-- Tự động trích từ Wikipedia và Medium -->

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Đồ thị tri thức]]
* **Khái niệm hẹp hơn (Narrower):** (chưa tách)
* **Khái niệm liên quan ngang hàng (Related):** [[Mô hình ngôn ngữ lớn]], [[Ontology (tin học)]], [[Prompt-Engineering|Prompt Engineering]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
