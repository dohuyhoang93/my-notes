---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180003"
name: "Mô hình nhất quán"
skos:prefLabel: "Mô hình nhất quán"
skos:altLabel:
  - "Consistency model"
  - "Consistency models"
  - "Mô hình nhất quán dữ liệu"
skos:definition: "Tập quy tắc xác định giá trị mà một thao tác đọc được khi có nhiều bản sao và thao tác đồng thời — từ linearizability (mạnh nhất) qua sequential, causal, tới eventual consistency (yếu nhất)."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Lý thuyết CAP]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Giao dịch phân tán]]"
  - "[[ACID]]"
dateCreated: "2026-12-17T18:00:03+07:00"
dateModified: "2026-12-17T18:00:03+07:00"
inLanguage: "vi"
keywords:
  - consistency-model
  - linearizability
  - eventual-consistency
  - causal
tags:
  - consistency-model
  - linearizability
  - eventual-consistency
  - causal
source: "https://en.wikipedia.org/wiki/Consistency_model"
creativeWorkStatus: "growing"
---

# Mô hình nhất quán

## Định nghĩa cốt lõi (Definition)

Tập quy tắc xác định giá trị mà một thao tác đọc được khi có nhiều bản sao và thao tác đồng thời — từ linearizability (mạnh nhất) qua sequential, causal, tới eventual consistency (yếu nhất).

## Điểm cốt lõi

- **Linearizability:** mọi thao tác trông như diễn ra tức thời tại một điểm giữa lúc gọi và lúc trả về; yêu cầu đồng thuận, chi phí cao.
- **Causal consistency:** chỉ giữ thứ tự nhân quả ([[Happens-before]]); các sự kiện độc lập có thể được thấy theo thứ tự khác nhau.
- **Eventual consistency:** nếu ngừng ghi, các bản sao sẽ hội tụ; rẻ nhưng có thể đọc dữ liệu cũ — Stonebraker phản biện vì dễ bán quá số tồn.
- [[Lý thuyết CAP]] và PACELC mô tả đánh đổi giữa nhất quán, sẵn sàng và độ trễ.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Lý thuyết CAP]], [[Đồng thuận phân tán]], [[Giao dịch phân tán]], [[ACID]]

## Liên kết trong vault

- [[Đồng thuận phân tán]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Consistency_model>
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
