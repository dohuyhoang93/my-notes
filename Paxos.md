---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180004"
name: "Paxos"
skos:prefLabel: "Paxos"
skos:altLabel:
  - "The Part-Time Parliament"
skos:definition: "Họ giao thức đồng thuận của Leslie Lamport (1998) đưa các acceptor về một giá trị thống nhất qua hai pha prepare/accept với đa số (quorum), chịu được lỗi fail-stop và mất thông điệp."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Đồng thuận phân tán]]"
skos:narrower: []
skos:related:
  - "[[Raft]]"
  - "[[Replicated state machine]]"
  - "[[FLP impossibility]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:04+07:00"
dateModified: "2026-12-17T18:00:04+07:00"
inLanguage: "vi"
keywords:
  - paxos
  - consensus
  - quorum
  - distributed-systems
tags:
  - paxos
  - consensus
  - quorum
  - distributed-systems
source: "https://en.wikipedia.org/wiki/Paxos_(computer_science)"
creativeWorkStatus: "growing"
---

# Paxos

## Định nghĩa cốt lõi (Definition)

Họ giao thức đồng thuận của Leslie Lamport (1998) đưa các acceptor về một giá trị thống nhất qua hai pha prepare/accept với đa số (quorum), chịu được lỗi fail-stop và mất thông điệp.

## Điểm cốt lõi

- **Pha 1 (prepare):** proposer xin số hiệu đề xuất n; acceptor hứa không nhận đề xuất nhỏ hơn và trả lại giá trị đã nhận (nếu có).
- **Pha 2 (accept):** nếu đa số hứa, proposer gửi giá trị; đa số chấp nhận thì giá trị được chọn.
- **Multi-Paxos** bầu một leader để bỏ pha 1 cho nhiều lệnh liên tiếp — đây là dạng dùng trong thực tế.
- An toàn không phụ thuộc thời gian; tiến triển cần leader ổn định hoặc giả định đồng bộ — liên hệ [[FLP impossibility]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Đồng thuận phân tán]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Raft]], [[Replicated state machine]], [[FLP impossibility]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Đồng thuận phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Paxos_(computer_science)>
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
