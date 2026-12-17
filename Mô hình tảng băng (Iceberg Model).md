---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217172003"
name: "Mô hình tảng băng (Iceberg Model)"
skos:prefLabel: "Mô hình tảng băng (Iceberg Model)"
skos:altLabel:
  - "Iceberg Model"
  - "Iceberg Model of Systems Thinking"
  - "Mô hình tảng băng"
skos:definition: "Khung tư duy hệ thống mô tả một hiện tượng theo bốn tầng từ nổi đến chìm: sự kiện (event) → khuôn mẫu hành vi (pattern) → cấu trúc hệ thống (structure) → mô thức tư duy (mental model). Phần sự kiện chỉ là chóp nổi; thay đổi bền vững phải chạm tới cấu trúc và mô thức bên dưới."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader:
  - "[[Tư duy hệ thống]]"
skos:narrower: []
skos:related:
  - "[[Động lực học hệ thống]]"
  - "[[12 điểm đòn bẩy của Donella Meadows]]"
  - "[[Nhào lộn với hệ thống - Dancing With Systems]]"
dateCreated: "2026-12-17T17:20:03+07:00"
dateModified: "2026-12-17T17:20:03+07:00"
inLanguage: "vi"
keywords:
  - data-tools
  - systems-thinking
  - iceberg-model
  - mental-models
tags:
  - data-tools
  - systems-thinking
  - iceberg-model
  - mental-models
creativeWorkStatus: "growing"
---

# Mô hình tảng băng (Iceberg Model)

## Định nghĩa cốt lõi (Definition)

**Mô hình tảng băng** (Iceberg Model) là một khung trực quan của [[Tư duy hệ thống]]: phần nổi của tảng băng là những **sự kiện** nhìn thấy được, còn phần chìm — chiếm phần lớn khối lượng — là các **khuôn mẫu hành vi**, **cấu trúc** và **mô thức tư duy** sinh ra các sự kiện đó.

![[_support/ASC-Iceberg-Model.png]]

*Mô hình tảng băng — ảnh nguồn trong vault: `_support/ASC-Iceberg-Model.png`.*

## Bốn tầng từ nổi đến chìm

| Tầng | Câu hỏi tương ứng | Ví dụ (nhà máy có tỷ lệ lỗi cao) |
|---|---|---|
| **1. Sự kiện (Event)** | *Chuyện gì vừa xảy ra?* | Lô hàng tuần này có 8% sản phẩm lỗi |
| **2. Khuôn mẫu hành vi (Pattern)** | *Xu hướng lặp lại theo thời gian là gì?* | Tỷ lệ lỗi tăng dần vào cuối mỗi ca đêm |
| **3. Cấu trúc (Structure)** | *Cấu trúc, quy tắc, luồng thông tin nào tạo ra khuôn mẫu đó?* | Chỉ tiêu sản lượng theo giờ; dữ liệu lỗi đến bộ phận thiết kế trễ 3 ngày |
| **4. Mô thức tư duy (Mental model)** | *Niềm tin, giả định nào đúc ra cấu trúc đó?* | "Kiểm tra cuối dây chuyền là đủ để bảo đảm chất lượng" |

Càng xuống sâu, đòn bẩy càng lớn nhưng thay đổi càng khó: can thiệp vào **sự kiện** chỉ chữa cháy; can thiệp vào **mô thức tư duy** mới thay đổi được cách hệ thống tự vận hành. Đây là cùng một trục với thang [[12 điểm đòn bẩy của Donella Meadows]]: tham số (cấp 12) là tầng nổi, còn mô thức tư duy (cấp 2) và khả năng vượt thoát mô thức (cấp 1) nằm ở đáy tảng băng.

## Liên hệ với các khái niệm khác

- **[[Tư duy hệ thống]]** — mô hình tảng băng là công cụ chẩn đoán đầu tiên: đừng dừng ở sự kiện, hãy hỏi cấu trúc.
- **[[Động lực học hệ thống]]** — tồn lượng (stock), dòng (flow), vòng phản hồi và độ trễ là ngôn ngữ mô hình hóa **tầng cấu trúc** của tảng băng.
- **[[12 điểm đòn bẩy của Donella Meadows]]** — bảng xếp hạng các điểm can thiệp theo độ sâu; mô hình tảng băng cho biết *đang nhìn ở tầng nào*.
- **[[Nhào lộn với hệ thống - Dancing With Systems]]** — nguyên tắc "chia sẻ mô hình tư duy của bạn" và "mở rộng tầm nhìn tư duy" chính là làm việc với tầng thứ tư của tảng băng.
- **[[MOC - Tư duy hệ thống và Công cụ tư duy]]** — cụm nội dung chứa khái niệm này.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Tư duy hệ thống]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Động lực học hệ thống]], [[12 điểm đòn bẩy của Donella Meadows]], [[Nhào lộn với hệ thống - Dancing With Systems]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Hình minh họa:** `_support/ASC-Iceberg-Model.png` — sơ đồ mô hình tảng băng (sự kiện → khuôn mẫu → cấu trúc → mô thức tư duy).
- **Nguồn trong vault:** [[Tư duy hệ thống và Động lực học hệ thống]], [[12 điểm đòn bẩy của Donella Meadows]].
- **Wikipedia:** [Iceberg model (systems thinking)](https://en.wikipedia.org/wiki/Systems_thinking#Iceberg_model).
