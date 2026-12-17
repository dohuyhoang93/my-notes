---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180001"
name: "ACID"
skos:prefLabel: "ACID"
skos:altLabel:
  - "Atomicity, Consistency, Isolation, Durability"
  - "Tính chất ACID"
skos:definition: "Bốn tính chất bảo đảm một giao dịch cơ sở dữ liệu được xử lý đáng tin: Atomicity (tất cả hoặc không), Consistency (ràng buộc luôn đúng), Isolation (giao dịch đồng thời không thấy trạng thái trung gian) và Durability (đã cam kết thì không mất khi sự cố)."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Giao dịch phân tán]]"
  - "[[Mô hình nhất quán]]"
  - "[[Cơ sở dữ liệu quan hệ]]"
dateCreated: "2026-12-17T18:00:01+07:00"
dateModified: "2026-12-17T18:00:01+07:00"
inLanguage: "vi"
keywords:
  - acid
  - transaction
  - atomicity
  - isolation
  - durability
tags:
  - acid
  - transaction
  - atomicity
  - isolation
  - durability
source: "https://en.wikipedia.org/wiki/ACID"
creativeWorkStatus: "growing"
---

# ACID

## Định nghĩa cốt lõi (Definition)

Bốn tính chất bảo đảm một giao dịch cơ sở dữ liệu được xử lý đáng tin: Atomicity (tất cả hoặc không), Consistency (ràng buộc luôn đúng), Isolation (giao dịch đồng thời không thấy trạng thái trung gian) và Durability (đã cam kết thì không mất khi sự cố).

## Điểm cốt lõi

- **Atomicity** — giao dịch là một đơn vị không chia cắt; lỗi giữa chừng thì rollback toàn bộ.
- **Isolation** — mức cô lập (read committed, repeatable read, serializable) đánh đổi giữa nhất quán và đồng thời; mức cao nhất tương đương thực thi tuần tự.
- **Durability** — write-ahead log và fsync bảo đảm cam kết sống sót sau crash.
- Trong hệ phân tán, ACID cục bộ không đủ: cần [[Giao dịch phân tán]] (two-phase commit) để giữ nguyên tử trên nhiều nút.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Giao dịch phân tán]], [[Mô hình nhất quán]], [[Cơ sở dữ liệu quan hệ]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/ACID>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
