---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180043"
name: "Implementation Manifest"
skos:prefLabel: "Implementation Manifest"
skos:altLabel:
  - "Manifest triển khai"
  - "Bản kê hiện thực"
skos:definition: "Bản kê có thể kiểm chứng các thay đổi/artefact được tạo ra khi hiện thực một spec — tệp nào đổi, kiểm thử nào chạy, bằng chứng nào kèm theo — dùng để đối chiếu spec với kết quả."
skos:inScheme: "Programming & Software Engineering"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Independent Review]]"
  - "[[Gate và Approval]]"
  - "[[Spec-Driven-Development]]"
dateCreated: "2026-12-17T18:00:43+07:00"
dateModified: "2026-12-17T18:00:43+07:00"
inLanguage: "vi"
keywords:
  - implementation-manifest
  - traceability
  - sdd
  - evidence
tags:
  - implementation-manifest
  - traceability
  - sdd
  - evidence
source: "https://en.wikipedia.org/wiki/Artifact_(software_development)"
creativeWorkStatus: "growing"
---

# Implementation Manifest

## Định nghĩa cốt lõi (Definition)

Bản kê có thể kiểm chứng các thay đổi/artefact được tạo ra khi hiện thực một spec — tệp nào đổi, kiểm thử nào chạy, bằng chứng nào kèm theo — dùng để đối chiếu spec với kết quả.

## Điểm cốt lõi

- Mỗi mục nên có định danh, đường dẫn, hành động và bằng chứng (log test, ảnh, hash).
- Cho phép review độc lập kiểm tra *đã làm đúng spec chưa* thay vì tin lời báo cáo.
- Là đầu vào của gate cuối và của truy vết khi sự cố.
- Liên hệ [[Independent Review]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Programming & Software Engineering`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Independent Review]], [[Gate và Approval]], [[Spec-Driven-Development]]

## Liên kết trong vault

- [[Spec-Driven Development Guide v3]]
- [[MOC - SDD và Điều phối tác nhân]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Artifact_(software_development)>
- **Liên kết trong vault:** [[Spec-Driven Development Guide v3]]
- **Liên kết trong vault:** [[MOC - SDD và Điều phối tác nhân]]
