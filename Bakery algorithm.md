---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180006"
name: "Bakery algorithm"
skos:prefLabel: "Bakery algorithm"
skos:altLabel:
  - "Thuật toán tiệm bánh"
  - "Lamport's bakery algorithm"
skos:definition: "Thuật toán loại trừ tương hỗ của Lamport (1974): mỗi tiến trình lấy một số thứ tự như khách lấy số ở quầy, tiến trình có số nhỏ hơn (hoặc bằng nhưng ID nhỏ hơn) được vào vùng găng."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Happens-before]]"
  - "[[Đồng hồ logic]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:06+07:00"
dateModified: "2026-12-17T18:00:06+07:00"
inLanguage: "vi"
keywords:
  - bakery-algorithm
  - mutual-exclusion
  - lamport
tags:
  - bakery-algorithm
  - mutual-exclusion
  - lamport
source: "https://en.wikipedia.org/wiki/Lamport%27s_bakery_algorithm"
creativeWorkStatus: "seed"
---

# Bakery algorithm

## Định nghĩa cốt lõi (Definition)

Thuật toán loại trừ tương hỗ của Lamport (1974): mỗi tiến trình lấy một số thứ tự như khách lấy số ở quầy, tiến trình có số nhỏ hơn (hoặc bằng nhưng ID nhỏ hơn) được vào vùng găng.

## Điểm cốt lõi

- Không cần ghi/đọc nguyên tử: chỉ cần thanh ghi đọc–ghi thường và giả định mỗi tiến trình tiến triển.
- Số thứ tự tăng đơn điệu; hoà số thì so ID để phá thế cân bằng.
- Là ví dụ kinh điển về thuật toán phân tán không cần đồng hồ vật lý — tiền đề cho [[Happens-before]] và [[Đồng hồ logic]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Happens-before]], [[Đồng hồ logic]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Lamport%27s_bakery_algorithm>
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
