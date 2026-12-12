---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261211000006"
name: "Tiêu chuẩn ổn định Nyquist"
skos:prefLabel: "Tiêu chuẩn ổn định Nyquist"
skos:altLabel:
  - "Nyquist stability criterion"
skos:definition: "Tiêu chuẩn xác định ổn định vòng kín từ đường cong Nyquist của hàm truyền vòng hở và số cực không ổn định, dựa trên nguyên lý argument."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-13T01:27:33+07:00"
inLanguage: "vi"
keywords:
  - nyquist
  - stability
  - frequency-response
tags:
  - nyquist
  - stability
  - frequency-response
source: "https://en.wikipedia.org/wiki/Nyquist_stability_criterion"
creativeWorkStatus: "seed"
---

# Tiêu chuẩn ổn định Nyquist

> [!info] Stub khái niệm
> Note này được tạo để neo liên kết từ [[PID_controller]]; mở rộng khi có nhu cầu.

## Định nghĩa cốt lõi (Definition)

Hệ vòng kín ổn định khi đường cong Nyquist của $C(s)G(s)$ bao điểm $-1$ đúng số lần cần thiết theo số cực không ổn định của vòng hở. Điều kiện thực dụng: giữ $|C(j\omega)G(j\omega)| < 1$ tại tần số mà pha trễ gần $180^\circ$.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Hàm truyền]], [[Điều khiển phản hồi]]

## Ghi nguồn

- **Wikipedia:** [Nyquist stability criterion](https://en.wikipedia.org/wiki/Nyquist_stability_criterion)
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Ổn định vòng kín".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
