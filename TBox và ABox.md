---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180032"
name: "TBox và ABox"
skos:prefLabel: "TBox và ABox"
skos:altLabel:
  - "TBox"
  - "ABox"
  - "Terminological box"
  - "Assertional box"
skos:definition: "Hai thành phần của một ontology trong logic mô tả: TBox (terminological box) chứa tri thức về khái niệm, lớp và quan hệ; ABox (assertional box) chứa các khẳng định về cá thể cụ thể."
skos:inScheme: "Ontology"
skos:broader:
  - "[[Ontology (tin học)]]"
skos:narrower: []
skos:related:
  - "[[OWL]]"
  - "[[SHACL]]"
  - "[[Đồ thị tri thức]]"
  - "[[Ontology (tin học)]]"
dateCreated: "2026-12-17T18:00:32+07:00"
dateModified: "2026-12-17T18:00:32+07:00"
inLanguage: "vi"
keywords:
  - tbox
  - abox
  - description-logic
  - ontology
tags:
  - tbox
  - abox
  - description-logic
  - ontology
source: "https://en.wikipedia.org/wiki/Description_logic"
creativeWorkStatus: "growing"
---

# TBox và ABox

## Định nghĩa cốt lõi (Definition)

Hai thành phần của một ontology trong logic mô tả: TBox (terminological box) chứa tri thức về khái niệm, lớp và quan hệ; ABox (assertional box) chứa các khẳng định về cá thể cụ thể.

## Điểm cốt lõi

- TBox: `Person ⊑ Agent`, `hasParent ⊑ hasAncestor` — tiên đề phổ quát, thường ít thay đổi.
- ABox: `alice : Person`, `hasParent(alice, bob)` — dữ liệu cụ thể, thay đổi liên tục.
- Reasoner kiểm tra nhất quán TBox và phân loại ABox; SHACL thường kiểm tra ABox theo shape.
- Tách hai tầng giúp version hoá schema mà không phải viết lại dữ liệu.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Ontology (tin học)]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[OWL]], [[SHACL]], [[Đồ thị tri thức]], [[Ontology (tin học)]]

## Liên kết trong vault

- [[Ontology (tin học)]]
- [[Triển khai guardrail ontology cho agent - từ slide tới code]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Description_logic>
- **Liên kết trong vault:** [[Ontology (tin học)]]
- **Liên kết trong vault:** [[Triển khai guardrail ontology cho agent - từ slide tới code]]
