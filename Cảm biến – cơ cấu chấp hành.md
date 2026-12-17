---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180058"
name: "Cảm biến – cơ cấu chấp hành"
skos:prefLabel: "Cảm biến – cơ cấu chấp hành"
skos:altLabel:
  - "Sensor and actuator"
  - "Cảm biến"
  - "Cơ cấu chấp hành"
skos:definition: "Cặp phần tử hiện trường của vòng điều khiển: cảm biến đo biến quá trình (nhiệt độ, áp suất, lưu lượng, vị trí) và cơ cấu chấp hành (van, động cơ, biến tần, xi-lanh) tác động lên quá trình."
skos:inScheme: "Industrial Automation & Lean"
skos:broader: []
skos:narrower:
  - "[[Biến tần (VFD)]]"
skos:related:
  - "[[Điều khiển phản hồi]]"
  - "[[PLC]]"
  - "[[Biến tần (VFD)]]"
dateCreated: "2026-12-17T18:00:58+07:00"
dateModified: "2026-12-17T18:00:58+07:00"
inLanguage: "vi"
keywords:
  - sensor
  - actuator
  - instrumentation
  - field-device
tags:
  - sensor
  - actuator
  - instrumentation
  - field-device
source: "https://en.wikipedia.org/wiki/Actuator"
creativeWorkStatus: "seed"
---

# Cảm biến – cơ cấu chấp hành

## Định nghĩa cốt lõi (Definition)

Cặp phần tử hiện trường của vòng điều khiển: cảm biến đo biến quá trình (nhiệt độ, áp suất, lưu lượng, vị trí) và cơ cấu chấp hành (van, động cơ, biến tần, xi-lanh) tác động lên quá trình.

## Điểm cốt lõi

- Chất lượng đo quyết định chất lượng điều khiển: nhiễu, độ phân giải, thời gian đáp ứng, hiệu chuẩn.
- Cơ cấu chấp hành có giới hạn vật lý (bão hoà, deadband, hysteresis) — nguyên nhân của [[Integral windup]].
- Tín hiệu chuẩn công nghiệp: 4–20 mA, 0–10 V, xung; ngày nay thêm bus số và OPC UA.
- Chọn cảm biến/actuator là bài toán cân bằng độ chính xác, độ bền và chi phí.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Industrial Automation & Lean`)
* **Khái niệm hẹp hơn (Narrower):** [[Biến tần (VFD)]]
* **Khái niệm liên quan ngang hàng (Related):** [[Điều khiển phản hồi]], [[PLC]], [[Biến tần (VFD)]]

## Liên kết trong vault

- [[Điều khiển phản hồi]]
- [[PLC]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Actuator>
- **Liên kết trong vault:** [[Điều khiển phản hồi]]
- **Liên kết trong vault:** [[PLC]]
