---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261223000232'
name: Shared Memory
skos:prefLabel: Shared Memory
skos:definition: 'Mô hình concurrency nơi multiple thread/process truy cập cùng vùng
  memory: cần synchronization (mutex, atomic, lock-free). UMA/NUMA architecture, cache
  coherence (MESI), false sharing. Khác với message passing (share-nothing).'
skos:inScheme: Computer Science
skos:broader:
- '[[Concurrency]]'
- '[[Operating System]]'
skos:narrower:
- '[[Deadlock]]'
- '[[Race Condition]]'
skos:related:
- Concurrency
- Mutex
- Atomic
- Lock-free
- NUMA
- Cache Coherence
- Message Passing
dateCreated: '2026-12-23T00:00:00+07:00'
dateModified: '2026-12-23T00:00:00+07:00'
inLanguage: vi
keywords: []
tags: []
creativeWorkStatus: seed
---

# Shared Memory

## Định nghĩa cốt lõi (Definition)

Mô hình concurrency nơi multiple thread/process truy cập cùng vùng memory: cần synchronization (mutex, atomic, lock-free). UMA/NUMA architecture, cache coherence (MESI), false sharing. Khác với message passing (share-nothing).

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

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Operating System]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** Concurrency, Mutex, Atomic, Lock-free, NUMA, Cache Coherence, Message Passing

## Liên kết trong vault

- [[Concurrency]]
- [[Mutex]]
- [[Atomic]]
- [[Lock-free]]
- [[NUMA]]
- [[Cache Coherence]]
- [[Message Passing]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

[Cần bổ sung]
