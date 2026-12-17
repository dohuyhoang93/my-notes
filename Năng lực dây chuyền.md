---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180030"
name: "Năng lực dây chuyền"
skos:prefLabel: "Năng lực dây chuyền"
skos:altLabel:
  - "Production capacity"
  - "Năng lực sản xuất"
  - "Bottleneck"
skos:definition: "Sản lượng tối đa mà một dây chuyền có thể đạt trong một đơn vị thời gian, bị giới hạn bởi công đoạn nút cổ chai (bottleneck); nhịp cần thiết để đáp ứng nhu cầu gọi là takt time."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lean]]"
skos:narrower: []
skos:related:
  - "[[OEE]]"
  - "[[Lãng phí (Muda)]]"
  - "[[Lean]]"
dateCreated: "2026-12-17T18:00:30+07:00"
dateModified: "2026-12-17T18:00:30+07:00"
inLanguage: "vi"
keywords:
  - capacity
  - bottleneck
  - takt-time
  - throughput
tags:
  - capacity
  - bottleneck
  - takt-time
  - throughput
source: "https://en.wikipedia.org/wiki/Production_capacity"
creativeWorkStatus: "seed"
---

# Năng lực dây chuyền

## Định nghĩa cốt lõi (Definition)

Sản lượng tối đa mà một dây chuyền có thể đạt trong một đơn vị thời gian, bị giới hạn bởi công đoạn nút cổ chai (bottleneck); nhịp cần thiết để đáp ứng nhu cầu gọi là takt time.

## Điểm cốt lõi

- Năng lực hệ thống bằng năng lực nút cổ chai, không phải tổng năng lực các công đoạn.
- **Takt time** = thời gian sẵn có / nhu cầu; dùng để cân bằng nhịp giữa các công đoạn.
- Nới nút cổ chai chỉ có ích nếu nó thực sự là giới hạn; tối ưu công đoạn không phải nút cổ chai không tăng sản lượng.
- Liên hệ [[Lãng phí (Muda)]]: chờ đợi và tồn kho giữa các công đoạn thường do mất cân bằng năng lực.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lean]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[OEE]], [[Lãng phí (Muda)]], [[Lean]]

## Liên kết trong vault

- [[Lean]]
- [[Trình tự lắp ráp - sản xuất tự động]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Production_capacity>
- **Liên kết trong vault:** [[Lean]]
- **Liên kết trong vault:** [[Trình tự lắp ráp - sản xuất tự động]]
