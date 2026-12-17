---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180061"
name: "Bộ điều khiển trạng thái (state-space)"
skos:prefLabel: "Bộ điều khiển trạng thái (state-space)"
skos:altLabel:
  - "State-space control"
  - "State feedback"
  - "LQR"
  - "Điều khiển không gian trạng thái"
skos:definition: "Cách thiết kế bộ điều khiển dựa trên mô hình không gian trạng thái x' = Ax + Bu, y = Cx + Du, cho phép điều khiển hệ nhiều đầu vào/nhiều đầu ra và tối ưu theo tiêu chuẩn."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
  - "[[Lý thuyết điều khiển cổ điển]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-17T18:01:01+07:00"
dateModified: "2026-12-17T18:01:01+07:00"
inLanguage: "vi"
keywords:
  - state-space
  - state-feedback
  - lqr
  - observer
tags:
  - state-space
  - state-feedback
  - lqr
  - observer
source: "https://en.wikipedia.org/wiki/State-space_representation"
creativeWorkStatus: "growing"
---

# Bộ điều khiển trạng thái (state-space)

## Định nghĩa cốt lõi (Definition)

Cách thiết kế bộ điều khiển dựa trên mô hình không gian trạng thái x' = Ax + Bu, y = Cx + Du, cho phép điều khiển hệ nhiều đầu vào/nhiều đầu ra và tối ưu theo tiêu chuẩn.

## Điểm cốt lõi

- Trạng thái là biến nội tại đủ mô tả hệ; khác hàm truyền ở chỗ biểu diễn được hệ MIMO và điều kiện đầu.
- Phản hồi trạng thái u = −Kx đặt cực (pole placement); nếu không đo được hết trạng thái thì dùng observer/Kalman filter.
- LQR tối ưu đánh đổi sai lệch trạng thái và năng lượng điều khiển.
- Liên hệ [[Hàm truyền]]: cùng một hệ có thể biểu diễn hai cách; chuyển đổi qua ma trận.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Hàm truyền]], [[Lý thuyết điều khiển cổ điển]], [[Điều khiển phản hồi]]

## Liên kết trong vault

- [[Hàm truyền]]
- [[Lý thuyết điều khiển cổ điển]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/State-space_representation>
- **Liên kết trong vault:** [[Hàm truyền]]
- **Liên kết trong vault:** [[Lý thuyết điều khiển cổ điển]]
