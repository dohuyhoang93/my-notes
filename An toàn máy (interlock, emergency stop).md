---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180054"
name: "An toàn máy (interlock, emergency stop)"
skos:prefLabel: "An toàn máy (interlock, emergency stop)"
skos:altLabel:
  - "Machine safety"
  - "Interlock"
  - "Emergency stop"
  - "An toàn máy"
skos:definition: "Tập chức năng bảo vệ con người và thiết bị khỏi chuyển động/năng lượng nguy hiểm: nút dừng khẩn cấp, khoá liên động (interlock), hàng rào và relay an toàn — được thiết kế theo mức độ rủi ro (PL/SIL)."
skos:inScheme: "Industrial Automation & Lean"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[PLC]]"
  - "[[DCS]]"
  - "[[Cảm biến – cơ cấu chấp hành]]"
dateCreated: "2026-12-17T18:00:54+07:00"
dateModified: "2026-12-17T18:00:54+07:00"
inLanguage: "vi"
keywords:
  - machine-safety
  - interlock
  - emergency-stop
  - sil
  - pl
tags:
  - machine-safety
  - interlock
  - emergency-stop
  - sil
  - pl
source: "https://en.wikipedia.org/wiki/Machine_safety"
creativeWorkStatus: "growing"
---

# An toàn máy (interlock, emergency stop)

## Định nghĩa cốt lõi (Definition)

Tập chức năng bảo vệ con người và thiết bị khỏi chuyển động/năng lượng nguy hiểm: nút dừng khẩn cấp, khoá liên động (interlock), hàng rào và relay an toàn — được thiết kế theo mức độ rủi ro (PL/SIL).

## Điểm cốt lõi

- **Interlock:** điều kiện logic buộc máy dừng hoặc không cho khởi động khi cửa mở, áp suất quá cao hoặc vùng nguy hiểm có người.
- **Emergency stop:** dừng khẩn cấp, thường dùng tiếp điểm thường đóng và mạch an toàn độc lập với PLC điều khiển thường.
- Tiêu chuẩn: ISO 13849 (PL), IEC 62061 (SIL); mức bảo vệ phải tương xứng rủi ro.
- Không được thay bằng phần mềm thường: chức năng an toàn cần phần cứng/PLC an toàn được chứng nhận.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Industrial Automation & Lean`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[PLC]], [[DCS]], [[Cảm biến – cơ cấu chấp hành]]

## Liên kết trong vault

- [[PLC]]
- [[PFMECA]]
- [[Trình tự lắp ráp - sản xuất tự động]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Machine_safety>
- **Liên kết trong vault:** [[PLC]]
- **Liên kết trong vault:** [[PFMECA]]
- **Liên kết trong vault:** [[Trình tự lắp ráp - sản xuất tự động]]
