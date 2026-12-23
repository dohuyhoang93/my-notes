---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261223000169'
name: NUMA
skos:prefLabel: NUMA
skos:definition: 'Non-Uniform Memory Access: kiến trúc multi-socket mà mỗi CPU có
  local memory, truy cập remote memory chậm hơn. OS scheduler cần NUMA-aware: memory
  allocation local, thread affinitization. numactl, numastat, memory policy.'
skos:inScheme: Computer Science
skos:broader:
- '[[Operating System]]'
skos:narrower: []
skos:related:
- Scheduler
- Memory Allocation
- CPU Affinity
- Local Memory
- Remote Memory
- numactl
dateCreated: '2026-12-23T00:00:00+07:00'
dateModified: '2026-12-23T00:00:00+07:00'
inLanguage: vi
keywords: []
tags: []
creativeWorkStatus: seed
---

# NUMA

## Định nghĩa cốt lõi (Definition)

Non-Uniform Memory Access: kiến trúc multi-socket mà mỗi CPU có local memory, truy cập remote memory chậm hơn. OS scheduler cần NUMA-aware: memory allocation local, thread affinitization. numactl, numastat, memory policy.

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

* **Khái niệm rộng hơn (Broader):** [[Operating System]], [[Computer Architecture]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** Scheduler, Memory Allocation, CPU Affinity, Local Memory, Remote Memory, numactl

## Liên kết trong vault

- [[Scheduler]]
- [[Memory Allocation]]
- [[CPU Affinity]]
- [[Local Memory]]
- [[Remote Memory]]
- [[numactl]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

[Cần bổ sung]
