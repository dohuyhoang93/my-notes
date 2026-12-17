---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180002"
name: "Giao dịch phân tán"
skos:prefLabel: "Giao dịch phân tán"
skos:altLabel:
  - "Distributed Transaction"
  - "Two-phase commit"
  - "2PC"
skos:definition: "Giao dịch trải trên nhiều nút hoặc nhiều kho dữ liệu, phải bảo đảm tính nguyên tử toàn cục: hoặc mọi phần cam kết, hoặc mọi phần huỷ — thường hiện thực bằng two-phase commit (2PC) hoặc bằng đồng thuận."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[ACID]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Mô hình nhất quán]]"
dateCreated: "2026-12-17T18:00:02+07:00"
dateModified: "2026-12-17T18:00:02+07:00"
inLanguage: "vi"
keywords:
  - distributed-transaction
  - two-phase-commit
  - atomic-commit
tags:
  - distributed-transaction
  - two-phase-commit
  - atomic-commit
source: "https://en.wikipedia.org/wiki/Distributed_transaction"
creativeWorkStatus: "growing"
---

# Giao dịch phân tán

## Định nghĩa cốt lõi (Definition)

Giao dịch trải trên nhiều nút hoặc nhiều kho dữ liệu, phải bảo đảm tính nguyên tử toàn cục: hoặc mọi phần cam kết, hoặc mọi phần huỷ — thường hiện thực bằng two-phase commit (2PC) hoặc bằng đồng thuận.

## Điểm cốt lõi

- **2PC:** coordinator hỏi prepare, các participant khoá và trả lời yes/no; nếu tất cả yes thì commit, ngược lại abort. Nhược điểm: blocking khi coordinator chết sau prepare.
- **3PC hoặc commit bằng đồng thuận:** thêm pha hoặc dùng [[Paxos]]/[[Raft]] để tránh blocking, đổi lại độ trễ và độ phức tạp.
- Khác giao dịch cục bộ ở chỗ không có “trọng tài” duy nhất: cần [[Đồng thuận phân tán]] hoặc một coordinator có log bền vững.
- [[Mô hình nhất quán]] quyết định giao dịch phân tán được phép lộ trạng thái trung gian hay không.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[ACID]], [[Đồng thuận phân tán]], [[Mô hình nhất quán]]

## Liên kết trong vault

- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[Đồng thuận phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Distributed_transaction>
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
