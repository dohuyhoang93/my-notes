---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261223000037'
name: Cancellation
skos:prefLabel: Cancellation
skos:definition: 'Cơ chế hủy bỏ operation đang chạy: cancellation token (C#), context.Context
  (Go), AbortController (JS), std::stop_token (C++20), Kotlin Job. Cooperative: operation
  phải check và exit gracefully. Propagation theo call chain/tree.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Concurrency]]'
- '[[Async-Await]]'
skos:narrower:
- '[[AbortController]]'
- '[[Deadline]]'
- '[[stop_token]]'
skos:related:
- Async-Await
- Task
- Structured Concurrency
- Context (Go)
- AbortController
- stop_token
dateCreated: '2026-12-23T00:00:00+07:00'
dateModified: '2026-12-23T00:00:00+07:00'
inLanguage: vi
keywords: []
tags: []
creativeWorkStatus: seed
---

# Cancellation

## Định nghĩa cốt lõi (Definition)

Cơ chế hủy bỏ operation đang chạy: cancellation token (C#), context.Context (Go), AbortController (JS), std::stop_token (C++20), Kotlin Job. Cooperative: operation phải check và exit gracefully. Propagation theo call chain/tree.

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

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Async-Await]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** Async-Await, Task, Structured Concurrency, Context (Go), AbortController, stop_token

## Liên kết trong vault

- [[Async-Await]]
- [[Task]]
- [[Structured Concurrency]]
- [[Context (Go)]]
- [[AbortController]]
- [[stop_token]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

[Cần bổ sung]
