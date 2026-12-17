---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180041"
name: "Independent Review"
skos:prefLabel: "Independent Review"
skos:altLabel:
  - "Review độc lập"
  - "Đánh giá độc lập"
skos:definition: "Cổng đánh giá trong đó người/agent không tham gia tạo ra sản phẩm kiểm tra nó theo tiêu chí đã định, nhằm phát hiện lỗi mà tác giả không thấy vì thiên lệch xác nhận."
skos:inScheme: "Programming & Software Engineering"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Gate và Approval]]"
  - "[[Implementation Manifest]]"
  - "[[Spec-Driven-Development]]"
dateCreated: "2026-12-17T18:00:41+07:00"
dateModified: "2026-12-17T18:00:41+07:00"
inLanguage: "vi"
keywords:
  - independent-review
  - code-review
  - verification
  - sdd
tags:
  - independent-review
  - code-review
  - verification
  - sdd
source: "https://en.wikipedia.org/wiki/Code_review"
creativeWorkStatus: "growing"
---

# Independent Review

## Định nghĩa cốt lõi (Definition)

Cổng đánh giá trong đó người/agent không tham gia tạo ra sản phẩm kiểm tra nó theo tiêu chí đã định, nhằm phát hiện lỗi mà tác giả không thấy vì thiên lệch xác nhận.

## Điểm cốt lõi

- Cần tách vai trò: tác giả không tự duyệt sản phẩm của mình; reviewer có checklist và bằng chứng.
- Trong SDD, review độc lập kiểm tra spec, thiết kế và implementation manifest trước khi qua gate.
- Không thay thế kiểm thử tự động: review bắt lỗi thiết kế/giả định, test bắt lỗi hành vi.
- Liên hệ [[Gate và Approval]] và [[Human-in-the-loop]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Programming & Software Engineering`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Gate và Approval]], [[Implementation Manifest]], [[Spec-Driven-Development]]

## Liên kết trong vault

- [[Spec-Driven Development Guide v3]]
- [[MOC - SDD và Điều phối tác nhân]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Code_review>
- **Liên kết trong vault:** [[Spec-Driven Development Guide v3]]
- **Liên kết trong vault:** [[MOC - SDD và Điều phối tác nhân]]
