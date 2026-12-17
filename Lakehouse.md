---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180020"
name: "Lakehouse"
skos:prefLabel: "Lakehouse"
skos:altLabel:
  - "Data lakehouse"
  - "Hồ dữ liệu hợp nhất"
skos:definition: "Kiến trúc dữ liệu kết hợp hồ dữ liệu (data lake) với khả năng quản trị và giao dịch của kho dữ liệu (data warehouse), dựa trên định dạng bảng mở như Delta Lake, Apache Iceberg hoặc Hudi."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Column store]]"
  - "[[NoSQL]]"
  - "[[Stream processing]]"
  - "[[ACID]]"
dateCreated: "2026-12-17T18:00:20+07:00"
dateModified: "2026-12-17T18:00:20+07:00"
inLanguage: "vi"
keywords:
  - lakehouse
  - data-lake
  - iceberg
  - delta-lake
tags:
  - lakehouse
  - data-lake
  - iceberg
  - delta-lake
source: "https://en.wikipedia.org/wiki/Data_lake"
creativeWorkStatus: "seed"
---

# Lakehouse

## Định nghĩa cốt lõi (Definition)

Kiến trúc dữ liệu kết hợp hồ dữ liệu (data lake) với khả năng quản trị và giao dịch của kho dữ liệu (data warehouse), dựa trên định dạng bảng mở như Delta Lake, Apache Iceberg hoặc Hudi.

## Điểm cốt lõi

- Lưu trên object storage rẻ (S3, ADLS) nhưng có metadata transaction log để hỗ trợ ACID, time travel và schema evolution.
- Cho phép cùng một dữ liệu phục vụ cả batch/BI lẫn machine learning, giảm việc sao chép giữa lake và warehouse.
- Vẫn là [[Column store]] ở tầng định dạng (Parquet) và dựa vào [[ACID]] cho ghi đồng thời.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Column store]], [[NoSQL]], [[Stream processing]], [[ACID]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Data_lake>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
