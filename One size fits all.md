---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180021"
name: "One size fits all"
skos:prefLabel: "One size fits all"
skos:altLabel:
  - "One Size Fits All"
  - "Một kiến trúc cho mọi nhu cầu"
skos:definition: "Luận điểm của Stonebraker và DeWitt (2004–2005) rằng không có một kiến trúc cơ sở dữ liệu duy nhất tối ưu cho mọi loại tải; hệ chuyên biệt (column store, stream, graph, vector) sẽ thắng ở từng phân khúc."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[Column store]]"
  - "[[NoSQL]]"
dateCreated: "2026-12-17T18:00:21+07:00"
dateModified: "2026-12-17T18:00:21+07:00"
inLanguage: "vi"
keywords:
  - one-size-fits-all
  - database-architecture
  - polyglot-persistence
tags:
  - one-size-fits-all
  - database-architecture
  - polyglot-persistence
source: "https://en.wikipedia.org/wiki/Database"
creativeWorkStatus: "seed"
---

# One size fits all

## Định nghĩa cốt lõi (Definition)

Luận điểm của Stonebraker và DeWitt (2004–2005) rằng không có một kiến trúc cơ sở dữ liệu duy nhất tối ưu cho mọi loại tải; hệ chuyên biệt (column store, stream, graph, vector) sẽ thắng ở từng phân khúc.

## Điểm cốt lõi

- Phản đề với thời kỳ “một RDBMS làm mọi thứ” của thập niên 1990.
- Lập luận dựa trên đặc tính tải: OLTP cần ghi điểm, OLAP cần quét cột, stream cần độ trễ thấp, graph cần duyệt quan hệ.
- Hệ quả: kiến trúc polyglot persistence — nhiều engine chuyên biệt, đồng bộ qua log/ETL.
- Ngay cả PostgreSQL cũng bổ sung column store, JSONB và vector extension để giữ vị trí mặc định.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Cơ sở dữ liệu quan hệ]], [[Column store]], [[NoSQL]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Database>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
