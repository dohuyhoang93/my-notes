---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222185000'
name: Fault Tolerance
skos:prefLabel: Fault Tolerance
skos:altLabel:
- Khả năng chịu lỗi
- Chịu lỗi
- Resilience
- Reliability
skos:definition: 'Khả năng của hệ thống tiếp tục hoạt động đúng (hoặc degrade gracefully)
  khi một số thành phần **thất bại (fail)**. Thất bại có thể: crash (fail-stop), omission
  (mất message), timing (chậm/trễ), Byzantine (hành vi tùy ý/không xác định). Kỹ thuật:
  redundancy (dự phòng), replication (sao chép), checkpoint/restart, supervision tree,
  circuit breaker, retry/timeout, failover.'
skos:inScheme: Computer Science
skos:broader: []
skos.narrower:
- '[[Supervision Tree]]'
- '[[Let It Crash]]'
- '[[Circuit Breaker]]'
- '[[Retry Policy]]'
- '[[Timeout]]'
- '[[Failover]]'
- '[[Checkpointing]]'
- '[[Replication]]'
- '[[Byzantine Fault Tolerance]]'
skos.related:
- '[[Actor Model]]'
- '[[Supervision Tree]]'
- '[[Erlang]]'
- '[[Akka]]'
- '[[Distributed Systems]]'
- '[[High Availability]]'
- '[[Resilience Engineering]]'
- '[[Chaos Engineering]]'
- '[[Backpressure]]'
dateCreated: '2026-12-22T18:50:00+07:00'
dateModified: '2026-12-22T18:50:00+07:00'
inLanguage: vi
keywords:
- fault-tolerance
- resilience
- reliability
- supervision-tree
- circuit-breaker
- retry
- timeout
- failover
- checkpointing
- replication
- byzantine
tags:
- fault-tolerance
- resilience
- reliability
- supervision-tree
- circuit-breaker
- retry
- timeout
- failover
- checkpointing
- replication
- byzantine
creativeWorkStatus: growing
skos:narrower:
- '[[Akka]]'
- '[[Erlang]]'
- '[[Let It Crash]]'
- '[[Restart Strategy]]'
- '[[Supervision Tree]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[Circuit Breaker]]'
- '[[Bulkhead]]'
- '[[Retry Policy]]'
- '[[Timeout]]'
- '[[Resource Isolation]]'
---



# Fault Tolerance (Khả năng chịu lỗi)

## Định nghĩa cốt lõi (Definition)

**Fault Tolerance** (Khả năng chịu lỗi) là thiết kế hệ thống **tiếp tục cung cấp dịch vụ** (hoặc degrade có kiểm soát — graceful degradation) khi **một hoặc nhiều thành phần thất bại**.

Phân loại lỗi (Avizienis et al.):
| Loại | Mô tả | Ví dụ |
|---|---|---|
| **Fail-stop** | Component dừng hẳn, phát hiện được | Process crash, disk death |
| **Omission** | Không gửi/nhận message | Network drop, buffer full |
| **Timing** | Sai thời gian (quá sớm/quá trễ) | Clock drift, GC pause, slow query |
| **Byzantine** | Hành vi tùy ý, sai lệch, độc hại | Hardware bit-flip, malicious node, corrupted data |

## Trực giác & ẩn dụ

**Máy bay thương mại:** 2 động cơ (redundancy) — 1 chết, cái kia vẫn bay. Hệ thống điều khiển có 3 bản sao (triple modular redundancy) — bỏ phiếu đa số. Phi công được đào tạo handle emergency (graceful degradation). Không thiết kế "không bao giờ hỏng" — thiết kế "hỏng thì vẫn an toàn".

## Giải trừu tượng: 4 cột mốc

### 1. Redundancy (Dự phòng) — Nguyên liệu cơ bản
```text
Spatial redundancy:   Multiple copies (replication, RAID, multi-AZ)
Temporal redundancy:  Retry, checkpoint/restart, re-execution
Information redundancy: Checksum, CRC, ECC, erasure coding
```
- **N+1, 2N, 3N** — chi phí tuyến tính với mức độ chịu lỗi.

### 2. Detection & Isolation (Phát hiện & Cô lập)
```
Heartbeat:        Ping/pong, gRPC health check, Erlang link/monitor
Timeout:          Request deadline, circuit breaker trip
Failure detector: Φ Accrual (Akka), SWIM (Consul), Gossip
```
- **Perfect detection** không thể (FLP) → dùng **unreliable failure detector** (suspect, not confirm).

### 3. Recovery (Phục hồi)
| Chiến lược | Mô tả | RTO/RPO |
|---|---|---|
| **Restart** | Kill & spawn lại (supervision tree) | RTO thấp, RPO = 0 (nếu stateless) |
| **Failover** | Chuyển sang standby (primary-backup) | RTO ~seconds, RPO = replication lag |
| **Checkpoint/Restart** | Lưu state định kỳ, replay log | RTO ~minutes, RPO = checkpoint interval |
| **Compensating Transaction** | Saga: undo qua action ngược | RTO tùy saga, RPO = 0 |

### 4. Graceful Degradation (Đe dọa có kiểm soát)
```go
// Circuit Breaker pattern
cb := NewCircuitBreaker(5, 30*time.Second) // 5 failures → open 30s
result, err := cb.Execute(func() (interface{}, error) {
    return riskyCall()
})
if err != nil {
    return fallback()  // cached data, default, error page
}
```
- **Fallback:** Trả dữ liệu cũ, mặc định, thông báo "chức năng tạm thời không khả dụng".
- **Bulkhead:** Cô lập resource pool (thread pool, connection pool) cho từng dependency.

## So sánh: Fault Tolerance vs High Availability

| Tiêu chí | Fault Tolerance | High Availability (HA) |
|---|---|---|
| **Mục tiêu** | Đúng kết quả dù có fault | Uptime cao (99.99%+) |
| **Kỹ thuật** | Redundancy, replication, checkpoint | Failover, load balancing, health check |
| **RPO** | 0 (không mất data) | Có thể mất data (async replication) |
| **Chi phí** | Cao (hardware/software redundancy) | Trung bình |
| **Ví dụ** | Erlang/OTP, Tandem NonStop, Airbus flight control | Kubernetes, AWS ALB, Redis Sentinel |

## Ví dụ dẫn chứng: 3 tầng Fault Tolerance

```erlang
% 1. Actor Level (Erlang/OTP) - Supervision Tree
-module(my_sup).
-behaviour(supervisor).
init([]) ->
    {ok, {{one_for_one, 5, 60}, [
        #{id => worker, start => {worker, start_link, []},
          restart => permanent, shutdown => 5000, type => worker}
    ]}}.
% Worker crash → Supervisor restart (Let It Crash)
```

```go
// 2. Service Level (Go) - Circuit Breaker + Retry + Timeout
client := NewHTTPClient(
    WithTimeout(5 * time.Second),
    WithRetry(3, 100*time.Millisecond, 2.0),  // exponential backoff
    WithCircuitBreaker(10, 30*time.Second),   // 10 failures → open 30s
)
// Graceful degradation: fallback to cache
```

```yaml
# 3. Infrastructure Level (Kubernetes) - Pod Disruption Budget + HA
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: my-app-pdb
spec:
  minAvailable: 2  # tối thiểu 2 pod running khi voluntary disruption
---
apiVersion: apps/v1
kind: Deployment
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** khái niệm cha cho `Supervision Tree`, `Let It Crash`, `Circuit Breaker`, `Retry Policy`, `Timeout`, `Failover`, `Checkpointing`, `Replication`, `Byzantine Fault Tolerance`; related `Actor Model`, `Supervision Tree`, `Erlang`, `Akka`, `Distributed Systems`, `High Availability`, `Resilience Engineering`, `Chaos Engineering`, `Backpressure`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Erlang/OTP:** 99.9999999% uptime (telecom switches).
  - **Kubernetes:** Self-healing, rolling update, PDB.
  - **AWS/Azure/GCP:** Multi-AZ, Regional failover, Managed services (RDS, DynamoDB global tables).
  - **Chaos Engineering:** Netflix Chaos Monkey, Gremlin — inject fault để test resilience.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Retry vô hạn = fault tolerance.** Sai — retry storm làm hạ thấp downstream (thundering herd). Luôn có: **max attempts, exponential backoff, jitter, circuit breaker**.
- **Timeout = 0 = nhanh.** Sai — timeout quá thấp gây false positive, retry storm. Timeout phải > P99 latency của dependency.
- **Replication = Fault Tolerance.** Async replication có thể mất data (RPO > 0). Sync replication tăng latency. Cần chọn theo SLA.
- **Single-node cũng cần Fault Tolerance.** Process crash, disk failure, memory corruption — dùng supervision, checkpoint, ECC RAM.
- **Câu hỏi tự kiểm:** (1) Component này fail thì hệ thống bị gì? (2) RTO/RPO mục tiêu là bao nhiêu? (3) Có circuit breaker cho external dependency không? (4) Có test failure scenario (chaos engineering) không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** —
* **Khái niệm hẹp hơn (Narrower):**
  - [[Supervision Tree]]
  - [[Let It Crash]]
  - [[Circuit Breaker]]
  - [[Retry Policy]]
  - [[Timeout]]
  - [[Failover]]
  - [[Checkpointing]]
  - [[Replication]]
  - [[Byzantine Fault Tolerance]]
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[Supervision Tree]]
  - [[Erlang]]
  - [[Akka]]
  - [[Distributed Systems]]
  - [[High Availability]]
  - [[Resilience Engineering]]
  - [[Chaos Engineering]]
  - [[Backpressure]]

## Liên kết trong vault

- [[Actor Model]]
- [[Supervision Tree]]
- [[Erlang]]
- [[Akka]]
- [[Distributed Systems]]
- [[High Availability]]
- [[Resilience Engineering]]
- [[Chaos Engineering]]
- [[Backpressure]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Avizienis, Laprie, Randell, Landwehr, *Basic Concepts and Taxonomy of Dependable and Secure Computing* (2004).
- Joe Armstrong, *Programming Erlang* (2013) — "Let It Crash".
- Michael Nygard, *Release It!* (2018) — Stability Patterns.
- Kubernetes Documentation: PodDisruptionBudget, Liveness/Readiness Probes.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
