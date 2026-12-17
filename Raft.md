---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180005"
name: "Raft"
skos:prefLabel: "Raft"
skos:altLabel:
  - "Raft consensus algorithm"
skos:definition: "Thuật toán đồng thuận của Diego Ongaro và John Ousterhout (2014), chia bài toán thành bầu leader, sao chép log và bảo đảm an toàn, được thiết kế để dễ hiểu hơn Paxos."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Đồng thuận phân tán]]"
skos:narrower: []
skos:related:
  - "[[Paxos]]"
  - "[[Replicated state machine]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:05+07:00"
dateModified: "2026-12-17T18:00:05+07:00"
inLanguage: "vi"
keywords:
  - raft
  - consensus
  - leader-election
  - log-replication
tags:
  - raft
  - consensus
  - leader-election
  - log-replication
source: "https://en.wikipedia.org/wiki/Raft_(algorithm)"
creativeWorkStatus: "growing"
---

# Raft

## Định nghĩa cốt lõi (Definition)

Thuật toán đồng thuận của Diego Ongaro và John Ousterhout (2014), chia bài toán thành bầu leader, sao chép log và bảo đảm an toàn, được thiết kế để dễ hiểu hơn Paxos.

## Điểm cốt lõi

- **Bầu leader:** follower hết election timeout thì thành candidate, xin phiếu; ai được đa số thành leader cho một nhiệm kỳ (term).
- **Sao chép log:** leader nhận lệnh, gửi AppendEntries; khi đa số ghi nhận, entry được commit và áp dụng lên máy trạng thái.
- **An toàn:** chỉ nút có log cập nhật nhất mới thắng cử; cam kết không ghi đè entry đã commit.
- Raft là nền của etcd, Consul, CockroachDB, TiKV; so sánh với [[Paxos]] trong [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Đồng thuận phân tán]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Paxos]], [[Replicated state machine]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Đồng thuận phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Raft_(algorithm)>
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
