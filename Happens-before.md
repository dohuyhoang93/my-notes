---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180010"
name: "Happens-before"
skos:prefLabel: "Happens-before"
skos:altLabel:
  - "Quan hệ happens-before"
  - "Nhân quả Lamport"
skos:definition: "Quan hệ thứ tự bộ phận do Lamport (1978) định nghĩa: sự kiện a xảy ra trước b nếu cùng tiến trình theo thứ tự, hoặc a là gửi và b là nhận cùng một thông điệp, hoặc qua bắc cầu; hai sự kiện không so sánh được là đồng thời."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Đồng hồ logic]]"
  - "[[Bakery algorithm]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:10+07:00"
dateModified: "2026-12-17T18:00:10+07:00"
inLanguage: "vi"
keywords:
  - happens-before
  - causality
  - logical-time
tags:
  - happens-before
  - causality
  - logical-time
source: "https://en.wikipedia.org/wiki/Happened-before"
creativeWorkStatus: "growing"
---

# Happens-before

## Định nghĩa cốt lõi (Definition)

Quan hệ thứ tự bộ phận do Lamport (1978) định nghĩa: sự kiện a xảy ra trước b nếu cùng tiến trình theo thứ tự, hoặc a là gửi và b là nhận cùng một thông điệp, hoặc qua bắc cầu; hai sự kiện không so sánh được là đồng thời.

## Điểm cốt lõi

- Cho phép nói “trước/sau” mà không cần đồng hồ vật lý đồng bộ — nền của [[Đồng hồ logic]] và vector clock.
- Quan hệ là bộ phận: nhiều cặp sự kiện không có thứ tự nhân quả, nên không thể dùng một số thời gian duy nhất để sắp toàn bộ.
- Là công cụ để chứng minh tính đúng của [[Bakery algorithm]] và các giao thức [[Đồng thuận phân tán]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Đồng hồ logic]], [[Bakery algorithm]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Đồng thuận phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Happened-before>
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
