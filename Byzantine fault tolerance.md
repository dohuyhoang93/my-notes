---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180007"
name: "Byzantine fault tolerance"
skos:prefLabel: "Byzantine fault tolerance"
skos:altLabel:
  - "BFT"
  - "Byzantine generals"
  - "Byzantine fault-tolerant"
skos:definition: "Khả năng của hệ phân tán tiếp tục hoạt động đúng khi một số nút hỏng tuỳ ý (gửi thông điệp sai, giả mạo, im lặng có chủ đích), xuất phát từ bài toán Byzantine generals của Lamport, Shostak và Pease (1982)."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Fail-stop]]"
  - "[[Paxos]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:07+07:00"
dateModified: "2026-12-17T18:00:07+07:00"
inLanguage: "vi"
keywords:
  - byzantine
  - fault-tolerance
  - bft
  - byzantine-generals
tags:
  - byzantine
  - fault-tolerance
  - bft
  - byzantine-generals
source: "https://en.wikipedia.org/wiki/Byzantine_fault"
creativeWorkStatus: "growing"
---

# Byzantine fault tolerance

## Định nghĩa cốt lõi (Definition)

Khả năng của hệ phân tán tiếp tục hoạt động đúng khi một số nút hỏng tuỳ ý (gửi thông điệp sai, giả mạo, im lặng có chủ đích), xuất phát từ bài toán Byzantine generals của Lamport, Shostak và Pease (1982).

## Điểm cốt lõi

- Với thông điệp miệng (không chữ ký), cần N ≥ 3f+1 nút để chịu f nút phản bội; với chữ ký không thể giả, N ≥ 2f+1.
- Trực giác: mỗi nút trung thực phải có đủ phiếu để áp đảo cả nút hỏng lẫn thông tin sai.
- BFT dùng trong blockchain, hàng không và hệ thống tài chính; đắt hơn nhiều so với [[Fail-stop]].
- Trong phỏng vấn Lamport, con số được diễn giải là 4 nút cho 1 lỗi (không chữ ký) và 3 nút (có chữ ký).

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Fail-stop]], [[Paxos]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Đồng thuận phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Byzantine_fault>
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
