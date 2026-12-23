---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261223000108'
name: Fragile Base Class
skos:prefLabel: Fragile Base Class
skos:definition: 'Vấn đề khi subclass phụ thuộc vào implementation detail của base
  class: thay đổi base class phá vỡ subclass. Nguyên nhân: inheritance white-box reuse.
  Giải pháp: composition over inheritance, interface-based design.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Software Design]]'
- '[[Inheritance]]'
skos:narrower: []
skos:related:
- Inheritance
- Composition over Inheritance
- Interface
- Liskov Substitution
- Encapsulation
dateCreated: '2026-12-23T00:00:00+07:00'
dateModified: '2026-12-23T00:00:00+07:00'
inLanguage: vi
keywords: []
tags: []
creativeWorkStatus: seed
---

# Fragile Base Class

## Định nghĩa cốt lõi (Definition)

Vấn đề khi subclass phụ thuộc vào implementation detail của base class: thay đổi base class phá vỡ subclass. Nguyên nhân: inheritance white-box reuse. Giải pháp: composition over inheritance, interface-based design.

## Trực giác & ẩn dụ

[Cần bổ sung]

## Giải trừu tượng

[Cần bổ sung]

## Ví dụ dẫn chứng

[Cần bổ sung]

## So sánh & phân biệt

[Cần bổ sung]

## Ứng dụng trong vault & thực tế

[Cần bổ sung]

## Sai lầm thường gặp & câu hỏi tự kiểm

[Cần bổ sung]

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Software Design]], [[Inheritance]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** Inheritance, Composition over Inheritance, Interface, Liskov Substitution, Encapsulation

## Liên kết trong vault

- [[Inheritance]]
- [[Composition over Inheritance]]
- [[Interface]]
- [[Liskov Substitution]]
- [[Encapsulation]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

[Cần bổ sung]
