---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261223000273'
name: Work Stealing
skos:prefLabel: Work Stealing
skos:definition: 'Scheduler algorithm: idle worker steal task từ busy worker''s queue.
  Go (per-P run queue + global), Java ForkJoinPool, .NET ThreadPool, Erlang BEAM.
  Load balancing, cache locality, low contention. Cilk, TBB, OpenMP.'
skos:inScheme: Computer Science
skos:broader:
- '[[Scheduler]]'
- '[[Concurrency]]'
skos:narrower: []
skos:related:
- Scheduler (Go)
- Scheduler (BEAM)
- ForkJoinPool
- Cilk
- Load Balancing
- Cache Locality
dateCreated: '2026-12-23T00:00:00+07:00'
dateModified: '2026-12-23T00:00:00+07:00'
inLanguage: vi
keywords: []
tags: []
creativeWorkStatus: seed
---

# Work Stealing

## Định nghĩa cốt lõi (Definition)

Scheduler algorithm: idle worker steal task từ busy worker's queue. Go (per-P run queue + global), Java ForkJoinPool, .NET ThreadPool, Erlang BEAM. Load balancing, cache locality, low contention. Cilk, TBB, OpenMP.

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

* **Khái niệm rộng hơn (Broader):** [[Scheduler]], [[Concurrency]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** Scheduler (Go), Scheduler (BEAM), ForkJoinPool, Cilk, Load Balancing, Cache Locality

## Liên kết trong vault

- [[Scheduler (Go)]]
- [[Scheduler (BEAM)]]
- [[ForkJoinPool]]
- [[Cilk]]
- [[Load Balancing]]
- [[Cache Locality]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

[Cần bổ sung]
