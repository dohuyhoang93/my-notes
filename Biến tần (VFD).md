---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180057"
name: "Biến tần (VFD)"
skos:prefLabel: "Biến tần (VFD)"
skos:altLabel:
  - "VFD"
  - "Variable Frequency Drive"
  - "Variable Speed Drive"
  - "Inverter"
skos:definition: "Variable Frequency Drive — thiết bị điều khiển tốc độ động cơ xoay chiều bằng cách thay đổi tần số và điện áp cấp cho động cơ, thay vì bật/tắt hoặc dùng van tiết lưu."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Cảm biến – cơ cấu chấp hành]]"
skos:narrower: []
skos:related:
  - "[[Điều khiển phản hồi]]"
  - "[[Cảm biến – cơ cấu chấp hành]]"
  - "[[PLC]]"
dateCreated: "2026-12-17T18:00:57+07:00"
dateModified: "2026-12-17T18:00:57+07:00"
inLanguage: "vi"
keywords:
  - vfd
  - variable-frequency-drive
  - motor-control
  - energy
tags:
  - vfd
  - variable-frequency-drive
  - motor-control
  - energy
source: "https://en.wikipedia.org/wiki/Variable-frequency_drive"
creativeWorkStatus: "seed"
---

# Biến tần (VFD)

## Định nghĩa cốt lõi (Definition)

Variable Frequency Drive — thiết bị điều khiển tốc độ động cơ xoay chiều bằng cách thay đổi tần số và điện áp cấp cho động cơ, thay vì bật/tắt hoặc dùng van tiết lưu.

## Điểm cốt lõi

- Nguyên lý: chỉnh lưu AC → DC → nghịch lưu PWM tạo AC tần số thay đổi; quan hệ V/f giữ từ thông gần như không đổi.
- Tiết kiệm năng lượng lớn với tải bơm/quạt vì công suất tỷ lệ gần với lập phương tốc độ.
- Là cơ cấu chấp hành phổ biến cho vòng điều khiển tốc độ/lưu lượng — liên hệ [[Điều khiển phản hồi]].
- Cần quan tâm sóng hài, nhiễu điện từ và thời gian tăng/giảm tốc.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cảm biến – cơ cấu chấp hành]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Điều khiển phản hồi]], [[Cảm biến – cơ cấu chấp hành]], [[PLC]]

## Liên kết trong vault

- [[PLC]]
- [[Điều khiển phản hồi]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Variable-frequency_drive>
- **Liên kết trong vault:** [[PLC]]
- **Liên kết trong vault:** [[Điều khiển phản hồi]]
