---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180055"
name: "SCADA và HMI"
skos:prefLabel: "SCADA và HMI"
skos:altLabel:
  - "SCADA"
  - "HMI"
  - "Human-Machine Interface"
  - "Supervisory Control and Data Acquisition"
skos:definition: "SCADA (Supervisory Control and Data Acquisition) là hệ giám sát và thu thập dữ liệu từ xa trên nhiều trạm; HMI (Human–Machine Interface) là giao diện người–máy để vận hành, xem trạng thái và báo động."
skos:inScheme: "Industrial Automation & Lean"
skos:broader: []
skos:narrower:
  - "[[OPC UA]]"
skos:related:
  - "[[DCS]]"
  - "[[PLC]]"
  - "[[OPC UA]]"
dateCreated: "2026-12-17T18:00:55+07:00"
dateModified: "2026-12-17T18:00:55+07:00"
inLanguage: "vi"
keywords:
  - scada
  - hmi
  - industrial-control
  - alarm
tags:
  - scada
  - hmi
  - industrial-control
  - alarm
source: "https://en.wikipedia.org/wiki/SCADA"
creativeWorkStatus: "growing"
---

# SCADA và HMI

## Định nghĩa cốt lõi (Definition)

SCADA (Supervisory Control and Data Acquisition) là hệ giám sát và thu thập dữ liệu từ xa trên nhiều trạm; HMI (Human–Machine Interface) là giao diện người–máy để vận hành, xem trạng thái và báo động.

## Điểm cốt lõi

- Kiến trúc SCADA: RTU/PLC tại hiện trường → mạng truyền thông → server giám sát → HMI cho người vận hành.
- HMI hiển thị sơ đồ, xu hướng và alarm; thiết kế kém gây quá tải nhận thức khi có sự cố.
- SCADA khác DCS: SCADA trải rộng địa lý, DCS tập trung điều khiển liên tục trong một nhà máy.
- Bảo mật là điểm yếu lịch sử vì giao thức cũ và kết nối mạng.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Industrial Automation & Lean`)
* **Khái niệm hẹp hơn (Narrower):** [[OPC UA]]
* **Khái niệm liên quan ngang hàng (Related):** [[DCS]], [[PLC]], [[OPC UA]]

## Liên kết trong vault

- [[PLC]]
- [[DCS]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/SCADA>
- **Liên kết trong vault:** [[PLC]]
- **Liên kết trong vault:** [[DCS]]
- **Liên kết trong vault:** [[MOC - Điều khiển học và Tự động hoá]]
