---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180019"
name: "NoSQL"
skos:prefLabel: "NoSQL"
skos:altLabel:
  - "NoSQL database"
  - "Cơ sở dữ liệu phi quan hệ"
skos:definition: "Nhóm hệ quản trị dữ liệu phi quan hệ (key-value, document, wide-column, graph) được thiết kế cho quy mô ngang, lược đồ linh hoạt và khả dụng cao, thường nới lỏng ACID để đổi lấy hiệu năng."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[Column store]]"
  - "[[Lakehouse]]"
  - "[[Mô hình nhất quán]]"
dateCreated: "2026-12-17T18:00:19+07:00"
dateModified: "2026-12-17T18:00:19+07:00"
inLanguage: "vi"
keywords:
  - nosql
  - key-value
  - document-db
  - wide-column
  - graph-db
tags:
  - nosql
  - key-value
  - document-db
  - wide-column
  - graph-db
source: "https://en.wikipedia.org/wiki/NoSQL"
creativeWorkStatus: "growing"
---

# NoSQL

## Định nghĩa cốt lõi (Definition)

Nhóm hệ quản trị dữ liệu phi quan hệ (key-value, document, wide-column, graph) được thiết kế cho quy mô ngang, lược đồ linh hoạt và khả dụng cao, thường nới lỏng ACID để đổi lấy hiệu năng.

## Điểm cốt lõi

- Bốn họ chính: key-value (Redis), document (MongoDB), wide-column (Cassandra), graph (Neo4j).
- Nhiều hệ dùng BASE (Basically Available, Soft state, Eventual consistency) thay vì ACID — liên hệ [[Mô hình nhất quán]].
- Không thay thế CSDL quan hệ một cách phổ quát: mỗi họ tối ưu cho một dạng truy vấn, đúng tinh thần [[One size fits all]].
- Wide-column store thường dùng LSM-tree thay B-tree để ghi nhanh.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Cơ sở dữ liệu quan hệ]], [[Column store]], [[Lakehouse]], [[Mô hình nhất quán]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/NoSQL>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
