---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180033"
name: "Event Sourcing"
skos:prefLabel: "Event Sourcing"
skos:altLabel:
  - "Event sourcing"
  - "Lưu trữ hướng sự kiện"
skos:definition: "Mẫu kiến trúc lưu mọi thay đổi trạng thái dưới dạng chuỗi sự kiện bất biến (append-only); trạng thái hiện tại được dựng lại bằng cách phát lại sự kiện, không ghi đè bản ghi."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Máy trạng thái hữu hạn]]"
skos:narrower: []
skos:related:
  - "[[Máy trạng thái hữu hạn]]"
  - "[[Replicated state machine]]"
  - "[[AI-Agent]]"
dateCreated: "2026-12-17T18:00:33+07:00"
dateModified: "2026-12-17T18:00:33+07:00"
inLanguage: "vi"
keywords:
  - event-sourcing
  - event-log
  - append-only
  - audit
tags:
  - event-sourcing
  - event-log
  - append-only
  - audit
source: "https://en.wikipedia.org/wiki/Event_sourcing"
creativeWorkStatus: "growing"
---

# Event Sourcing

## Định nghĩa cốt lõi (Definition)

Mẫu kiến trúc lưu mọi thay đổi trạng thái dưới dạng chuỗi sự kiện bất biến (append-only); trạng thái hiện tại được dựng lại bằng cách phát lại sự kiện, không ghi đè bản ghi.

## Điểm cốt lõi

- Event log là nguồn sự thật; bảng trạng thái chỉ là hình chiếu (projection) có thể xây lại.
- Cho phép audit đầy đủ, time travel và tái hiện lỗi; đổi lại cần versioning schema sự kiện và xử lý log phình to.
- Kết hợp [[Máy trạng thái hữu hạn]] để kiểm tra thứ tự hợp lệ, và snapshot để tăng tốc replay.
- Là nền của [[Replicated state machine]] và nhiều hệ tài chính/agent cần truy vết.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Máy trạng thái hữu hạn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Máy trạng thái hữu hạn]], [[Replicated state machine]], [[AI-Agent]]

## Liên kết trong vault

- [[Máy trạng thái hữu hạn]]
- [[Triển khai guardrail ontology cho agent - từ slide tới code]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Event_sourcing>
- **Liên kết trong vault:** [[Máy trạng thái hữu hạn]]
- **Liên kết trong vault:** [[Triển khai guardrail ontology cho agent - từ slide tới code]]
