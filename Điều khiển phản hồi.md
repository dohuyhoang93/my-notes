---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261211000003"
name: "Điều khiển phản hồi"
skos:prefLabel: "Điều khiển phản hồi"
skos:altLabel:
  - "Feedback control"
  - "Điều khiển vòng kín"
skos:definition: "Sơ đồ điều khiển vòng kín dùng giá trị đo của đầu ra để tính sai số so với giá trị đặt và tạo tín hiệu điều chỉnh, nhằm giảm ảnh hưởng của nhiễu và sai lệch mô hình."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower:
  - "[[Integral windup]]"
  - "[[Feed forward]]"
  - "[[Gain scheduling]]"
  - "[[Điều khiển tầng (cascade control)]]"
  - "[[Phương pháp Ziegler–Nichols]]"
  - "[[Anti-windup]]"
skos:related:
  - "[[PLC]]"
  - "[[DCS]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-17T19:00:00+07:00"
inLanguage: "vi"
keywords:
  - feedback
  - closed-loop
  - control
tags:
  - feedback
  - closed-loop
  - control
source: "https://en.wikipedia.org/wiki/Control_theory"
creativeWorkStatus: "seed"
---

# Điều khiển phản hồi

> [!info] Stub khái niệm
> Note này được tạo để neo liên kết từ [[PID_controller]]; mở rộng khi có nhu cầu.

## Định nghĩa cốt lõi (Definition)

Điều khiển phản hồi so sánh **giá trị đo** (PV) với **giá trị đặt** (SP), tính sai số, rồi dùng bộ điều khiển tạo tín hiệu điều chỉnh (MV). Vòng kín tự bù được nhiễu và sai lệch tham số, đổi lại có nguy cơ mất ổn định nếu gain quá cao hoặc có trễ lớn.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** [[Integral windup]], [[Feed forward]], [[Gain scheduling]], [[Điều khiển tầng (cascade control)]], [[Phương pháp Ziegler–Nichols]], [[Anti-windup]]
* **Khái niệm liên quan (Related):** [[PLC]], [[DCS]]

## Ghi nguồn

- **Wikipedia:** [Control theory](https://en.wikipedia.org/wiki/Control_theory)
- **Ứng dụng trong vault:** [[PID_controller]] — PID là bộ điều khiển phản hồi phổ biến nhất.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
