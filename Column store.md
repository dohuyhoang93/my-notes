---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180016"
name: "Column store"
skos:prefLabel: "Column store"
skos:altLabel:
  - "Columnar store"
  - "Column-oriented database"
  - "CSDL cột"
skos:definition: "Cách lưu dữ liệu theo cột thay vì theo hàng, cho phép nén tốt và chỉ đọc những cột cần thiết — phù hợp truy vấn phân tích (OLAP) quét nhiều bản ghi nhưng ít cột."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[One size fits all]]"
  - "[[Lakehouse]]"
  - "[[Stream processing]]"
dateCreated: "2026-12-17T18:00:16+07:00"
dateModified: "2026-12-17T18:00:16+07:00"
inLanguage: "vi"
keywords:
  - column-store
  - olap
  - columnar
  - data-warehouse
tags:
  - column-store
  - olap
  - columnar
  - data-warehouse
source: "https://en.wikipedia.org/wiki/Column-oriented_DBMS"
creativeWorkStatus: "seed"
---

# Column store

## Định nghĩa cốt lõi (Definition)

Cách lưu dữ liệu theo cột thay vì theo hàng, cho phép nén tốt và chỉ đọc những cột cần thiết — phù hợp truy vấn phân tích (OLAP) quét nhiều bản ghi nhưng ít cột.

## Điểm cốt lõi

- Nén theo cột hiệu quả vì giá trị cùng miền nằm cạnh nhau (dictionary, run-length, delta).
- Truy vấn phân tích thường chỉ chạm 3–5 cột trong bảng 100 cột; column store đọc ít IO hơn hẳn row store.
- Đánh đổi: ghi từng bản ghi và cập nhật điểm yếu hơn; thường dùng batch/LSM hoặc delta store.
- Là ví dụ trung tâm của luận điểm [[One size fits all]]: không kiến trúc nào tối ưu cho mọi tải.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Cơ sở dữ liệu quan hệ]], [[One size fits all]], [[Lakehouse]], [[Stream processing]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Column-oriented_DBMS>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
