---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180015"
name: "Chỉ mục (index, B-tree)"
skos:prefLabel: "Chỉ mục (index, B-tree)"
skos:altLabel:
  - "Index"
  - "B-tree"
  - "B+tree"
  - "Chỉ mục"
skos:definition: "Cấu trúc dữ liệu phụ giúp tìm bộ theo khoá mà không quét toàn bảng; B-tree/B+tree là dạng phổ biến vì giữ dữ liệu có thứ tự và hỗ trợ tìm kiếm khoảng, chèn, xoá trong O(log n)."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Query optimizer]]"
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[Column store]]"
dateCreated: "2026-12-17T18:00:15+07:00"
dateModified: "2026-12-17T18:00:15+07:00"
inLanguage: "vi"
keywords:
  - index
  - b-tree
  - database
  - query-performance
tags:
  - index
  - b-tree
  - database
  - query-performance
source: "https://en.wikipedia.org/wiki/Database_index"
creativeWorkStatus: "growing"
---

# Chỉ mục (index, B-tree)

## Định nghĩa cốt lõi (Definition)

Cấu trúc dữ liệu phụ giúp tìm bộ theo khoá mà không quét toàn bảng; B-tree/B+tree là dạng phổ biến vì giữ dữ liệu có thứ tự và hỗ trợ tìm kiếm khoảng, chèn, xoá trong O(log n).

## Điểm cốt lõi

- **B+tree:** chỉ lá chứa dữ liệu (hoặc con trỏ), lá nối nhau nên quét khoảng hiệu quả; nút trong chỉ chứa khoá dẫn đường.
- **Hash index:** tra cứu theo khoá chính xác O(1), không hỗ trợ range query.
- **Covering index** chứa đủ cột cho truy vấn nên không phải đọc bảng; đánh đổi dung lượng và chi phí ghi.
- Chỉ mục là quyết định hai mặt: tăng tốc đọc, làm chậm ghi và tốn chỗ — [[Query optimizer]] dùng thống kê để chọn.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Query optimizer]], [[Cơ sở dữ liệu quan hệ]], [[Column store]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Database_index>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
