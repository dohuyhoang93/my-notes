---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000005"
name: "Điều khiển tầng (cascade control)"
skos:prefLabel: "Điều khiển tầng (cascade control)"
skos:altLabel:
  - "Cascade control"
  - "Điều khiển 계단"
skos:definition: "Kiến trúc hai vòng PID xếp chồng: vòng ngoài điều khiển biến chính (ví dụ nhiệt độ bể nước) đặt giá trị đặt cho vòng trong điều khiển biến phụ nhanh hơn (ví dụ nhiệt độ thanh gia nhiệt), giúp từ chối nhiễu sớm."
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
  - cascade-control
  - pid
  - nested-loop
tags:
  - cascade-control
  - pid
  - nested-loop
source: "https://en.wikipedia.org/wiki/Cascade_control"
creativeWorkStatus: "seed"
---

# Điều khiển tầng (cascade control)

> [!info] Stub khái niệm
> Note này được tạo để neo liên kết từ [[PID_controller]] và [[Điều khiển phản hồi]]; mở rộng khi có nhu cầu.

## Định nghĩa cốt lõi (Definition)

Điều khiển tầng (cascade control) xếp hai vòng PID: vòng ngoài đo biến chính và đặt giá trị đặt (setpoint) cho vòng trong; vòng trong điều khiển biến phụ phản ứng nhanh hơn. Khi có nhiễu ảnh hưởng biến phụ, vòng trong khắc phục trước khi nó lan đến biến chính — cải thiện khả năng từ chối nhiễu.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Điều khiển phản hồi]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[PID_controller]]

## Ghi nguồn

- **Wikipedia:** [Cascade control](https://en.wikipedia.org/wiki/Cascade_control)
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Các bổ sung khác".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
