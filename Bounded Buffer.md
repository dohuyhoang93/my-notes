---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261223000023'
name: Bounded Buffer
skos:prefLabel: Bounded Buffer
skos:definition: Cấu trúc dữ liệu (circular buffer / ring buffer) với dung lượng cố
  định, hỗ trợ blocking producer khi full và blocking consumer khi empty. Core pattern
  cho backpressure, CSP channels, Go channels, Disruptor pattern. Đảm bảo memory bounded.
skos:inScheme: Computer Science
skos:broader:
- '[[Computer Science]]'
- '[[Backpressure]]'
- '[[CSP (Communicating Sequential Processes)]]'
skos:narrower:
- '[[Ring Buffer]]'
skos:related:
- Backpressure
- Channel (Go)
- CSP (Communicating Sequential Processes)
- Ring Buffer
- Disruptor
dateCreated: '2026-12-23T00:00:00+07:00'
dateModified: '2026-12-23T00:00:00+07:00'
inLanguage: vi
keywords: []
tags: []
creativeWorkStatus: seed
---

# Bounded Buffer

## Định nghĩa cốt lõi (Definition)

Cấu trúc dữ liệu (circular buffer / ring buffer) với dung lượng cố định, hỗ trợ blocking producer khi full và blocking consumer khi empty. Core pattern cho backpressure, CSP channels, Go channels, Disruptor pattern. Đảm bảo memory bounded.

## Trực giác & ẩn dụ

[Cần bổ sung]

## Giải trừu tượng

[Cần bổ sung]

## Ví dụ dẫn chứng

[Cần bổ sung]

## So sánh & phân biệt

[Cần bổ sung]

## Ứng dụng trong vault & thực tế

[Cần bổ sung]

## Sai lầm thường gặp & câu hỏi tự kiểm

[Cần bổ sung]

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Computer Science]], [[Backpressure]], [[CSP (Communicating Sequential Processes)]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** Backpressure, Channel (Go), CSP (Communicating Sequential Processes), Ring Buffer, Disruptor

## Liên kết trong vault

- [[Backpressure]]
- [[Channel (Go)]]
- [[CSP (Communicating Sequential Processes)]]
- [[Ring Buffer]]
- [[Disruptor]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

[Cần bổ sung]
