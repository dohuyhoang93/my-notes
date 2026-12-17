---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180059"
name: "Dead time"
skos:prefLabel: "Dead time"
skos:altLabel:
  - "Transport delay"
  - "Thời gian trễ chết"
  - "Thời gian trễ vận chuyển"
skos:definition: "Thời gian trễ thuần giữa lúc tác động điều khiển thay đổi và lúc cảm biến thấy thay đổi, biểu diễn bằng khâu e^{-sT} trong hàm truyền; còn gọi là transport delay."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Smith predictor]]"
  - "[[Độ trễ]]"
  - "[[Hàm truyền]]"
  - "[[Lý thuyết điều khiển cổ điển]]"
dateCreated: "2026-12-17T18:00:59+07:00"
dateModified: "2026-12-17T18:00:59+07:00"
inLanguage: "vi"
keywords:
  - dead-time
  - transport-delay
  - process-control
  - time-delay
tags:
  - dead-time
  - transport-delay
  - process-control
  - time-delay
source: "https://en.wikipedia.org/wiki/Dead_time"
creativeWorkStatus: "growing"
---

# Dead time

## Định nghĩa cốt lõi (Definition)

Thời gian trễ thuần giữa lúc tác động điều khiển thay đổi và lúc cảm biến thấy thay đổi, biểu diễn bằng khâu e^{-sT} trong hàm truyền; còn gọi là transport delay.

## Điểm cốt lõi

- Khác hằng số thời gian: dead time không làm mềm đáp ứng mà dịch toàn bộ đáp ứng sang phải.
- Dead time lớn làm bộ điều khiển phản hồi dễ dao động: phải giảm gain hoặc dùng dự báo.
- [[Smith predictor]] bù bằng mô hình nội nếu biết dead time; sai mô hình thì mất tác dụng.
- Trong hệ thống, dead time là một dạng [[Độ trễ]] nhưng có thể đo và mô hình hoá chính xác hơn.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Smith predictor]], [[Độ trễ]], [[Hàm truyền]], [[Lý thuyết điều khiển cổ điển]]

## Liên kết trong vault

- [[Smith predictor]]
- [[Hàm truyền]]
- [[PID_controller]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Dead_time>
- **Liên kết trong vault:** [[Smith predictor]]
- **Liên kết trong vault:** [[Hàm truyền]]
- **Liên kết trong vault:** [[PID_controller]]
