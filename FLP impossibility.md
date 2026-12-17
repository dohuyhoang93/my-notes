---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180012"
name: "FLP impossibility"
skos:prefLabel: "FLP impossibility"
skos:altLabel:
  - "FLP theorem"
  - "Định lý FLP"
  - "Fischer-Lynch-Paterson"
skos:definition: "Định lý Fischer–Lynch–Paterson (1985): trong hệ bất đồng bộ hoàn toàn, không có thuật toán đồng thuận tất định nào vừa bảo đảm an toàn vừa bảo đảm tiến triển khi có dù chỉ một nút hỏng kiểu crash."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Paxos]]"
  - "[[Raft]]"
  - "[[Lý thuyết CAP]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:12+07:00"
dateModified: "2026-12-17T18:00:12+07:00"
inLanguage: "vi"
keywords:
  - flp
  - impossibility
  - asynchrony
  - consensus
tags:
  - flp
  - impossibility
  - asynchrony
  - consensus
source: "https://en.wikipedia.org/wiki/Consensus_(computer_science)#Impossibility_results"
creativeWorkStatus: "growing"
---

# FLP impossibility

## Định nghĩa cốt lõi (Definition)

Định lý Fischer–Lynch–Paterson (1985): trong hệ bất đồng bộ hoàn toàn, không có thuật toán đồng thuận tất định nào vừa bảo đảm an toàn vừa bảo đảm tiến triển khi có dù chỉ một nút hỏng kiểu crash.

## Điểm cốt lõi

- Bất đồng bộ nghĩa là không có giới hạn trên cho độ trễ thông điệp — không phân biệt được nút chậm với nút chết.
- Hệ quả thực tế: [[Paxos]]/[[Raft]] bảo đảm an toàn luôn luôn, còn tiến triển chỉ khi mạng đủ ổn định (partial synchrony) hoặc dùng timeout/randomization.
- Không phủ nhận đồng thuận thực dụng: nó chỉ ra cái giá phải trả là giả định thời gian hoặc ngẫu nhiên.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Paxos]], [[Raft]], [[Lý thuyết CAP]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Đồng thuận phân tán]]
- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Consensus_(computer_science)#Impossibility_results>
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
