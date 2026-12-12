---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000006"
name: "Phương pháp Ziegler–Nichols"
skos:prefLabel: "Phương pháp Ziegler–Nichols"
skos:altLabel:
  - "Ziegler–Nichols method"
  - "Chỉnh định Ziegler–Nichols"
skos:definition: "Quy tắc chỉnh định PID cổ điển: phương pháp vòng kín (đẩy hệ đến dao động đẳng biên để đo gain tới hạn Ku và chu kỳ Tu) và phương pháp vòng hở (xấp xỉ đối tượng bằng FOPDT từ curva phản ứng bước)."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Điều khiển phản hồi]]"
skos:narrower: []
skos:related:
  - "[[PID_controller]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-13T01:27:33+07:00"
inLanguage: "vi"
keywords:
  - ziegler-nichols
  - pid-tuning
  - loop-tuning
tags:
  - ziegler-nichols
  - pid-tuning
  - loop-tuning
source: "https://en.wikipedia.org/wiki/Ziegler%E2%80%93Nichols_method"
creativeWorkStatus: "seed"
---

# Phương pháp Ziegler–Nichols

> [!info] Stub khái niệm
> Note này được tạo để neo liên kết từ [[PID_controller]] và [[Điều khiển phản hồi]]; mở rộng khi có nhu cầu.

## Định nghĩa cốt lõi (Definition)

Phương pháp Ziegler–Nichols đưa ra hai quy tắc chỉnh định PID:
- **Vòng kín:** đẩy hệ đến dao động đẳng biên, ghi nhận gain tới hạn Ku và chu kỳ dao động Tu, rồi tra bảng để chọn Kp, Ti, Td.
- **Vòng hở:** kích một bước, xấp xỉ đối tượng bằng mô hình bậc nhất có trễ (FOPDT), rồi chọn tham số theo bảng.

Quy tắc cổ điển tạo đáp ứng suy giảm kiểu "quarter-wave decay", thiên về chống nhiễu tải nhưng có vọt lố đáng kể.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Điều khiển phản hồi]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[PID_controller]]

## Ghi nguồn

- **Wikipedia:** [Ziegler–Nichols method](https://en.wikipedia.org/wiki/Ziegler%E2%80%93Nichols_method)
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Chỉnh định tham số".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
