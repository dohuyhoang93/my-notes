---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180009"
name: "Fail-stop"
skos:prefLabel: "Fail-stop"
skos:altLabel:
  - "Crash failure"
  - "Fail-stop failure"
skos:definition: "Mô hình lỗi trong đó nút hỏng thì dừng hẳn và im lặng, không gửi thông điệp sai; đơn giản hơn lỗi Byzantine và là giả định của Paxos, Raft cùng hầu hết hệ CSDL phân tán."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Byzantine fault tolerance]]"
  - "[[Đồng thuận phân tán]]"
  - "[[FLP impossibility]]"
dateCreated: "2026-12-17T18:00:09+07:00"
dateModified: "2026-12-17T18:00:09+07:00"
inLanguage: "vi"
keywords:
  - fail-stop
  - failure-model
  - crash-failure
tags:
  - fail-stop
  - failure-model
  - crash-failure
source: "https://en.wikipedia.org/wiki/Fail-stop"
creativeWorkStatus: "seed"
---

# Fail-stop

## Định nghĩa cốt lõi (Definition)

Mô hình lỗi trong đó nút hỏng thì dừng hẳn và im lặng, không gửi thông điệp sai; đơn giản hơn lỗi Byzantine và là giả định của Paxos, Raft cùng hầu hết hệ CSDL phân tán.

## Điểm cốt lõi

- Hỏng có thể là crash, mất kết nối hoặc chậm bất thường; hệ phải phát hiện qua timeout/heartbeat.
- Không bao gồm nút gửi dữ liệu sai một cách tuỳ ý — trường hợp đó cần [[Byzantine fault tolerance]].
- Các mô hình khác: crash-recovery (nút khôi phục với trạng thái cũ), omission (mất thông điệp), timing (trễ).

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Byzantine fault tolerance]], [[Đồng thuận phân tán]], [[FLP impossibility]]

## Liên kết trong vault

- [[Đồng thuận phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Fail-stop>
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
