---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180052"
name: "Abstract interpretation"
skos:prefLabel: "Abstract interpretation"
skos:altLabel:
  - "Diễn giải trừu tượng"
skos:definition: "Khung lý thuyết của Cousot và Cousot (1977) để xấp xỉ ngữ nghĩa chương trình một cách an toàn: ánh xạ ngữ nghĩa cụ thể sang miền trừu tượng (dàn) và tính điểm bất động."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Phân tích tĩnh (static analysis)]]"
skos:narrower: []
skos:related:
  - "[[Phân tích tĩnh (static analysis)]]"
  - "[[Lý thuyết dàn (lattice)]]"
  - "[[CFG (Control Flow Graph)]]"
dateCreated: "2026-12-17T18:00:52+07:00"
dateModified: "2026-12-17T18:00:52+07:00"
inLanguage: "vi"
keywords:
  - abstract-interpretation
  - soundness
  - domain-theory
  - static-analysis
tags:
  - abstract-interpretation
  - soundness
  - domain-theory
  - static-analysis
source: "https://en.wikipedia.org/wiki/Abstract_interpretation"
creativeWorkStatus: "growing"
---

# Abstract interpretation

## Định nghĩa cốt lõi (Definition)

Khung lý thuyết của Cousot và Cousot (1977) để xấp xỉ ngữ nghĩa chương trình một cách an toàn: ánh xạ ngữ nghĩa cụ thể sang miền trừu tượng (dàn) và tính điểm bất động.

## Điểm cốt lõi

- Hai phép: trừu tượng hoá (concrete → abstract) và cụ thể hoá (abstract → concrete), phải tạo thành cặp Galois connection.
- Độ chính xác phụ thuộc miền trừu tượng: interval, octagon, polyhedra; càng mạnh càng đắt.
- Bảo đảm sound: kết quả trừu tượng bao phủ mọi hành vi cụ thể, nên không bỏ sót lỗi (nhưng có thể báo nhầm).
- Là nền của nhiều static analyzer công nghiệp (Astrée, Polyspace).

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Phân tích tĩnh (static analysis)]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Phân tích tĩnh (static analysis)]], [[Lý thuyết dàn (lattice)]], [[CFG (Control Flow Graph)]]

## Liên kết trong vault

- [[CFG (Control Flow Graph)]]
- [[Polonius của Rust Borrow checker]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Abstract_interpretation>
- **Liên kết trong vault:** [[CFG (Control Flow Graph)]]
- **Liên kết trong vault:** [[Polonius của Rust Borrow checker]]
