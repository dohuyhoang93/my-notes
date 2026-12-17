---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209140004"
name: "Hệ thống hình thức"
skos:prefLabel: "Hệ thống hình thức"
skos:altLabel:
  - "Formal System"
  - "Hệ hình thức"
skos:definition: "Cấu trúc gồm một ngôn ngữ hình thức (bảng ký hiệu và quy tắc tạo công thức), một tập tiên đề và các quy tắc suy luận, cho phép sinh định lý một cách cơ học mà không cần viện đến ý nghĩa."
skos:inScheme: "Mathematics"
skos:broader: []
skos:narrower:
  - "[[Máy trạng thái hữu hạn]]"
  - "[[Datalog]]"
  - "[[TLA+ (kiểm chứng mô hình)]]"
skos:related:
  - "[[Hệ tiên đề hình thức]]"
  - "[[Logic toán học]]"
  - "[[Định lý bất toàn - Godel]]"
dateCreated: "2026-12-09T14:00:04+07:00"
dateModified: "2026-12-17T19:00:00+07:00"
inLanguage: "vi"
keywords:
  - math
  - logic
  - formal-system
tags:
  - math
  - logic
  - formal-system
creativeWorkStatus: "growing"
---

# Hệ thống hình thức

## Định nghĩa cốt lõi (Definition)
Ba thành phần bắt buộc: **ngôn ngữ** (ký hiệu + luật tạo công thức), **tiên đề**, **quy tắc suy luận**. Điều làm nên tính "hình thức" là việc kiểm chứng một chứng minh chỉ cần so khớp ký hiệu — không cần hiểu nội dung. Đây chính là cơ chế khiến máy tính có thể thi hành logic, và cũng là lý do các giới hạn kiểu Gödel trở thành giới hạn *của máy móc*, không chỉ của con người.

Trong vault này, khái niệm này là cầu nối giữa toán học và phần mềm: một ontology/RDFS–OWL cũng là một hệ hình thức, nên nó cũng có vùng "không chứng minh được".

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)
* **Khái niệm rộng hơn (Broader):** (gốc của hệ thống Mathematics)
* **Khái niệm hẹp hơn (Narrower):** [[Máy trạng thái hữu hạn]], [[Datalog]], [[TLA+ (kiểm chứng mô hình)]]
* **Khái niệm liên quan ngang hàng (Related):** [[Hệ tiên đề hình thức]], [[Logic toán học]], [[Định lý bất toàn - Godel]]

## Các tài liệu nhắc đến khái niệm này
```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
