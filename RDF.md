---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209160001"
name: "RDF"
skos:prefLabel: "RDF"
skos:altLabel:
  - "Resource Description Framework"
  - "Khung mô tả tài nguyên"
skos:definition: "Mô hình dữ liệu đồ thị có hướng của W3C, biểu diễn tri thức thành các bộ ba (subject – predicate – object) dùng IRI làm định danh; là nền tảng của Semantic Web và đồ thị tri thức."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Đồ thị tri thức]]"
skos:narrower:
  - "[[RDFS]]"
  - "[[OWL]]"
  - "[[SHACL]]"
skos:related:
  - "[[OWL]]"
  - "[[SHACL]]"
  - "[[Ontology (tin học)]]"
dateCreated: "2026-12-09T16:00:00+07:00"
dateModified: "2026-12-15T16:00:04+07:00"
inLanguage: "vi"
keywords:
  - rdf
  - triple
  - semantic-web
  - knowledge-graph
tags:
  - rdf
  - triple
  - semantic-web
  - knowledge-graph
source: "https://www.w3.org/TR/rdf11-concepts/"
creativeWorkStatus: "growing"
---

# RDF

## Định nghĩa cốt lõi (Definition)

RDF (Resource Description Framework) mô tả dữ liệu bằng **bộ ba** (*triple*):

```
subject  →  predicate  →  object
:Order/A91  :refunded    :Refund/R7
```

Mỗi thành phần được định danh bằng IRI (hoặc blank node, hoặc literal). Toàn bộ dữ liệu vì thế tạo thành một **đồ thị có hướng**, không phải bảng. Đây là định dạng nền mà RDFS, OWL và SHACL đều dùng để diễn đạt.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Đồ thị tri thức]]
* **Khái niệm hẹp hơn (Narrower):** [[RDFS]]
* **Khái niệm liên quan ngang hàng (Related):** [[OWL]], [[SHACL]], [[Ontology (tin học)]]

## Nội dung chính

### Ba thành phần của một triple

| Thành phần | Vai trò | Ví dụ |
|---|---|---|
| Subject | Thực thể được nói tới | `:Order/A91` |
| Predicate | Quan hệ / thuộc tính | `:refunded` |
| Object | Giá trị hoặc thực thể đích | `:Refund/R7` |

### Hai tầng dữ liệu

- **TBox (terminological):** khai báo lớp, thuộc tính, quan hệ — phần "lược đồ".
- **ABox (assertional):** các sự kiện cụ thể — phần "dữ liệu".

RDF tự nó **không có ràng buộc**: bất kỳ triple nào cũng hợp lệ về cú pháp. Ràng buộc chỉ xuất hiện khi thêm [[RDFS]] (phân loại), [[OWL]] (tiên đề) hoặc [[SHACL]] (shape kiểm tra).

### Vì sao quan trọng với agent

Agent thường sinh ra **hành động** dưới dạng có cấu trúc; muốn kiểm tra ngữ nghĩa, trước hết phải chuyển hành động đó thành triple/ABox. RDF là "ngôn ngữ chung" để lớp validation đọc được mà không phụ thuộc vào định dạng riêng của từng tool.

> [!warning] RDF không phải cơ sở dữ liệu quan hệ
> Không có kiểu cột cố định, không có khóa ngoại mặc định. Mọi kiểm tra phải do tầng RDFS/OWL/SHACL đảm nhiệm.

## Ghi nguồn

- **W3C – RDF 1.1 Concepts:** <https://www.w3.org/TR/rdf11-concepts/> — đặc tả chính thức.
- **Wikipedia:** [Resource Description Framework](https://en.wikipedia.org/wiki/Resource_Description_Framework) — tổng quan và lịch sử.
- **Kết nối trong vault:** [[Đồ thị tri thức]] (ứng dụng), [[RDFS]] → [[OWL]] → [[SHACL]] (các tầng mở rộng).

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
