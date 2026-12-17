---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180013"
name: "Lý thuyết CAP"
skos:prefLabel: "Lý thuyết CAP"
skos:altLabel:
  - "CAP theorem"
  - "Định lý CAP"
  - "Brewer's theorem"
skos:definition: "Định lý Brewer (2000), được Gilbert và Lynch chứng minh (2002): một hệ phân tán không thể đồng thời bảo đảm Consistency, Availability và Partition tolerance; khi có chia cắt mạng phải chọn giữa nhất quán và sẵn sàng."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Mô hình nhất quán]]"
  - "[[FLP impossibility]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:13+07:00"
dateModified: "2026-12-17T18:00:13+07:00"
inLanguage: "vi"
keywords:
  - cap-theorem
  - consistency
  - availability
  - partition-tolerance
tags:
  - cap-theorem
  - consistency
  - availability
  - partition-tolerance
source: "https://en.wikipedia.org/wiki/CAP_theorem"
creativeWorkStatus: "growing"
---

# Lý thuyết CAP

## Định nghĩa cốt lõi (Definition)

Định lý Brewer (2000), được Gilbert và Lynch chứng minh (2002): một hệ phân tán không thể đồng thời bảo đảm Consistency, Availability và Partition tolerance; khi có chia cắt mạng phải chọn giữa nhất quán và sẵn sàng.

## Điểm cốt lõi

- Trong thực tế P gần như bắt buộc, nên lựa chọn thật là CP (từ chối phục vụ để giữ nhất quán) hay AP (phục vụ có thể trả dữ liệu cũ).
- CAP nói về hành vi khi có partition, không nói về độ trễ khi mạng bình thường; PACELC bổ sung đánh đổi latency–consistency.
- Không nên đọc CAP như “chọn 2 trong 3” một cách máy móc — hệ thống có thể đổi chế độ theo tình huống.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Mô hình nhất quán]], [[FLP impossibility]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Đồng thuận phân tán]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/CAP_theorem>
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
