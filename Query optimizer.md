---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180014"
name: "Query optimizer"
skos:prefLabel: "Query optimizer"
skos:altLabel:
  - "Query planner"
  - "Bộ tối ưu truy vấn"
skos:definition: "Thành phần của hệ quản trị cơ sở dữ liệu chọn kế hoạch thực thi cho một truy vấn khai báo: thứ tự join, cách truy cập bảng, dùng chỉ mục nào, thuật toán join nào — dựa trên thống kê và mô hình chi phí."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Chỉ mục (index, B-tree)]]"
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[One size fits all]]"
dateCreated: "2026-12-17T18:00:14+07:00"
dateModified: "2026-12-17T18:00:14+07:00"
inLanguage: "vi"
keywords:
  - query-optimizer
  - cost-based
  - query-plan
  - database
tags:
  - query-optimizer
  - cost-based
  - query-plan
  - database
source: "https://en.wikipedia.org/wiki/Query_optimization"
creativeWorkStatus: "growing"
---

# Query optimizer

## Định nghĩa cốt lõi (Definition)

Thành phần của hệ quản trị cơ sở dữ liệu chọn kế hoạch thực thi cho một truy vấn khai báo: thứ tự join, cách truy cập bảng, dùng chỉ mục nào, thuật toán join nào — dựa trên thống kê và mô hình chi phí.

## Điểm cốt lõi

- **Tối ưu dựa chi phí (CBO):** ước lượng số bộ qua selectivity rồi chọn kế hoạch rẻ nhất; thống kê sai dẫn tới kế hoạch tồi.
- **Không gian kế hoạch:** với n bảng có n! thứ tự join; dùng quy hoạch động, tham lam hoặc heuristic để cắt tỉa.
- Chỉ mục, materialized view, partition pruning và pushdown đều là quyết định của optimizer.
- Stonebraker nhấn mạnh optimizer là lý do mô hình quan hệ thắng: người dùng khai báo *cái gì*, máy quyết định *như thế nào*.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Chỉ mục (index, B-tree)]], [[Cơ sở dữ liệu quan hệ]], [[One size fits all]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Query_optimization>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
