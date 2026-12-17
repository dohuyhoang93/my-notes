---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180011"
name: "Đồng hồ logic"
skos:prefLabel: "Đồng hồ logic"
skos:altLabel:
  - "Logical clock"
  - "Lamport clock"
  - "Vector clock"
  - "Đồng hồ Lamport"
skos:definition: "Cơ chế gán nhãn thời gian cho sự kiện trong hệ phân tán sao cho nếu a happens-before b thì nhãn(a) < nhãn(b), dùng đồng hồ Lamport (một số) hoặc vector clock (một vector)."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Happens-before]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Bakery algorithm]]"
dateCreated: "2026-12-17T18:00:11+07:00"
dateModified: "2026-12-17T18:00:11+07:00"
inLanguage: "vi"
keywords:
  - logical-clock
  - vector-clock
  - lamport-clock
tags:
  - logical-clock
  - vector-clock
  - lamport-clock
source: "https://en.wikipedia.org/wiki/Lamport%27s_distributed_algorithm"
creativeWorkStatus: "growing"
---

# Đồng hồ logic

## Định nghĩa cốt lõi (Definition)

Cơ chế gán nhãn thời gian cho sự kiện trong hệ phân tán sao cho nếu a happens-before b thì nhãn(a) < nhãn(b), dùng đồng hồ Lamport (một số) hoặc vector clock (một vector).

## Điểm cốt lõi

- **Đồng hồ Lamport:** mỗi tiến trình tăng bộ đếm khi có sự kiện; nhận thông điệp thì lấy max + 1. Chỉ bảo đảm một chiều.
- **Vector clock:** mỗi nút giữ vector đếm; so sánh vector phát hiện được cả quan hệ nhân quả lẫn đồng thời.
- Không đo thời gian vật lý; dùng để sắp xếp sự kiện, phát hiện xung đột và thiết kế CRDT.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Happens-before]], [[Đồng thuận phân tán]], [[Bakery algorithm]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Lamport%27s_distributed_algorithm>
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
