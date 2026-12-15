---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209160002"
name: "RDFS"
skos:prefLabel: "RDFS"
skos:altLabel:
  - "RDF Schema"
  - "Lược đồ RDF"
skos:definition: "Ngôn ngữ lược đồ mở rộng RDF, cung cấp lớp, thuộc tính, quan hệ kế thừa và ràng buộc miền/giá trị (rdfs:domain, rdfs:range) để suy diễn kiểu thực thể."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[RDF]]"
skos:narrower: []
skos:related:
  - "[[OWL]]"
  - "[[SHACL]]"
  - "[[Ontology (tin học)]]"
dateCreated: "2026-12-09T16:01:00+07:00"
dateModified: "2026-12-15T16:00:05+07:00"
inLanguage: "vi"
keywords:
  - rdfs
  - schema
  - inference
  - domain-range
tags:
  - rdfs
  - schema
  - inference
  - domain-range
source: "https://www.w3.org/TR/rdf-schema/"
creativeWorkStatus: "growing"
---

# RDFS

## Định nghĩa cốt lõi (Definition)

RDFS (RDF Schema) là lớp từ vựng **tối thiểu** để mô tả cấu trúc của một đồ thị RDF: lớp (`rdfs:Class`), thuộc tính (`rdf:Property`), kế thừa (`rdfs:subClassOf`), và miền/giá trị (`rdfs:domain`, `rdfs:range`).

RDFS **suy diễn** (infer) chứ không **cưỡng chế** (enforce): nếu `:teaches rdfs:domain :Teacher` và có triple `:Bob :teaches :Scooter`, reasoner suy ra `:Bob a :Teacher` — nhưng không báo lỗi nếu ai đó gán `:teaches` cho một `:Product`.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[RDF]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[OWL]], [[SHACL]], [[Ontology (tin học)]]

## Nội dung chính

### RDFS làm được gì

| Cơ chế | Ý nghĩa | Ví dụ |
|---|---|---|
| `rdfs:subClassOf` | Kế thừa lớp | `Teacher ⊑ Person` |
| `rdfs:domain` | Chủ thể phải thuộc lớp nào | `teaches → Teacher` |
| `rdfs:range` | Đối tượng phải thuộc lớp nào | `teaches → Student` |
| `rdfs:subPropertyOf` | Kế thừa thuộc tính | `hasMother ⊑ hasParent` |

Suy diễn là **một chiều**: thêm sự kiện → sinh thêm kết luận. Không có cơ chế phát hiện mâu thuẫn.

### RDFS không làm được gì

- Không có **cardinality** ("một order chỉ refund một lần").
- Không có **disjointness** ("Customer và SupportRep không thể là cùng một cá thể").
- Không có **functional / inverse / transitive** như OWL.
- Không có **validation closed-world** như SHACL: thiếu dữ liệu không bị coi là sai.

### Vị trí trong kiến trúc guardrail

RDFS là tầng **typing**: kiểm tra "refund có trỏ đúng vào Order không", "order status có thuộc lớp Status không". Ràng buộc nghiệp vụ nặng hơn phải đẩy lên [[OWL]] hoặc [[SHACL]]. Vì vậy trong thực tế người ta thường dùng RDFS để khai báo từ vựng, còn SHACL để **chặn** dữ liệu sai.

> [!note] RDFS là open-world
> Nếu một triple chưa được khai báo, RDFS coi là *chưa biết*, không phải *sai*. Muốn coi "không khai báo = sai" phải dùng [[Giả định thế giới đóng]] kèm [[SHACL]].

## Ghi nguồn

- **W3C – RDF Schema 1.1:** <https://www.w3.org/TR/rdf-schema/> — đặc tả chính thức.
- **Wikipedia:** [RDF Schema](https://en.wikipedia.org/wiki/RDF_Schema) — tổng quan.
- **Kết nối trong vault:** [[RDF]] (nền), [[OWL]] (ràng buộc mạnh hơn), [[SHACL]] (validation).

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
