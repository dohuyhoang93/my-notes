---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180042"
name: "Gate và Approval"
skos:prefLabel: "Gate và Approval"
skos:altLabel:
  - "Quality gate"
  - "Cổng chất lượng"
  - "Approval gate"
skos:definition: "Điểm kiểm soát trong quy trình nơi công việc chỉ được chuyển sang giai đoạn tiếp theo khi đáp ứng tiêu chí và được phê duyệt rõ ràng bởi người có thẩm quyền."
skos:inScheme: "Programming & Software Engineering"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Independent Review]]"
  - "[[Implementation Manifest]]"
  - "[[Human-in-the-loop]]"
  - "[[Spec-Driven-Development]]"
dateCreated: "2026-12-17T18:00:42+07:00"
dateModified: "2026-12-17T18:00:42+07:00"
inLanguage: "vi"
keywords:
  - quality-gate
  - approval
  - sign-off
  - sdd
tags:
  - quality-gate
  - approval
  - sign-off
  - sdd
source: "https://en.wikipedia.org/wiki/Quality_gate"
creativeWorkStatus: "growing"
---

# Gate và Approval

## Định nghĩa cốt lõi (Definition)

Điểm kiểm soát trong quy trình nơi công việc chỉ được chuyển sang giai đoạn tiếp theo khi đáp ứng tiêu chí và được phê duyệt rõ ràng bởi người có thẩm quyền.

## Điểm cốt lõi

- Tiêu chí gate phải khách quan và kiểm chứng được (test pass, review xong, bằng chứng đính kèm).
- Gate không chỉ là “họp duyệt”: cần artifact, người chịu trách nhiệm và dấu vết thời gian.
- Quá nhiều gate làm chậm; quá ít gate chuyển rủi ro sang giai đoạn đắt hơn.
- Trong agent loop, gate là điểm [[Human-in-the-loop]] trước hành động không thể hoàn tác.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Programming & Software Engineering`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Independent Review]], [[Implementation Manifest]], [[Human-in-the-loop]], [[Spec-Driven-Development]]

## Liên kết trong vault

- [[Spec-Driven Development Guide v3]]
- [[MOC - SDD và Điều phối tác nhân]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Quality_gate>
- **Liên kết trong vault:** [[Spec-Driven Development Guide v3]]
- **Liên kết trong vault:** [[MOC - SDD và Điều phối tác nhân]]
