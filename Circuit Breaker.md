---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261223000036'
name: Circuit Breaker
skos:prefLabel: Circuit Breaker
skos:definition: 'Pattern ngăn cascade failure: khi failure rate vượt ngưỡng → ''open''
  (chặn request, trả fallback ngay), sau timeout → ''half-open'' (cho vài request
  test), nếu thành công → ''closed''. Triển khai: Hystrix, Resilience4j, Akka CircuitBreaker,
  gRPC, Istio.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Fault Tolerance]]'
- '[[Software Design]]'
skos:narrower:
- '[[Hystrix]]'
- '[[Resilience4j]]'
skos:related:
- Fault Tolerance
- Retry Policy
- Timeout
- Bulkhead
- Akka HTTP
- Hystrix
- Resilience4j
dateCreated: '2026-12-23T00:00:00+07:00'
dateModified: '2026-12-23T00:00:00+07:00'
inLanguage: vi
keywords: []
tags: []
creativeWorkStatus: seed
---

# Circuit Breaker

## Định nghĩa cốt lõi (Definition)

Pattern ngăn cascade failure: khi failure rate vượt ngưỡng → 'open' (chặn request, trả fallback ngay), sau timeout → 'half-open' (cho vài request test), nếu thành công → 'closed'. Triển khai: Hystrix, Resilience4j, Akka CircuitBreaker, gRPC, Istio.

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

* **Khái niệm rộng hơn (Broader):** [[Fault Tolerance]], [[Software Design]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** Fault Tolerance, Retry Policy, Timeout, Bulkhead, Akka HTTP, Hystrix, Resilience4j

## Liên kết trong vault

- [[Fault Tolerance]]
- [[Retry Policy]]
- [[Timeout]]
- [[Bulkhead]]
- [[Akka HTTP]]
- [[Hystrix]]
- [[Resilience4j]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

[Cần bổ sung]
