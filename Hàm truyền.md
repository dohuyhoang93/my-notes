---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261211000004"
name: "Hàm truyền"
skos:prefLabel: "Hàm truyền"
skos:altLabel:
  - "Transfer function"
skos:definition: "Tỉ số giữa biến đổi Laplace của tín hiệu ra và tín hiệu vào của hệ tuyến tính bất biến theo thời gian, với điều kiện đầu bằng 0."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Biến đổi Laplace]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-13T01:27:33+07:00"
inLanguage: "vi"
keywords:
  - transfer-function
  - laplace
  - lti
tags:
  - transfer-function
  - laplace
  - lti
source: "https://en.wikipedia.org/wiki/Transfer_function"
creativeWorkStatus: "seed"
---

# Hàm truyền

> [!info] Stub khái niệm
> Note này được tạo để neo liên kết từ [[PID_controller]]; mở rộng khi có nhu cầu.

## Định nghĩa cốt lõi (Definition)

Với hệ LTI, hàm truyền $G(s) = Y(s)/U(s)$ mô tả quan hệ vào–ra trong miền Laplace. Nghiệm của mẫu số (cực) quyết định tính ổn định; nghiệm của tử số (zero) quyết định hình dạng đáp ứng.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Biến đổi Laplace]], [[Điều khiển phản hồi]]

## Ghi nguồn

- **Wikipedia:** [Transfer function](https://en.wikipedia.org/wiki/Transfer_function)
- **Ứng dụng trong vault:** [[PID_controller]] — hàm truyền $C(s) = K_p + K_i/s + K_d s$.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
