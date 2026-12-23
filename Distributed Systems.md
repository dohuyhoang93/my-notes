---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222184500'
name: Distributed Systems
skos:prefLabel: Distributed Systems
skos:altLabel:
- Hệ phân tán
- Distributed computing
- Hệ thống phân tán
skos:definition: 'Hệ thống gồm nhiều nút (node) máy tính độc lập, giao tiếp qua mạng,
  hợp tác để đạt mục tiêu chung. Đặc trưng: không có đồng hồ chung, không có bộ nhớ
  chung, thất bại từng phần (partial failure), độ trễ mạng, phân vùng mạng (network
  partition). Thách thức: nhất quán (consensus), khả dụng (availability), phân vùng
  (partition tolerance) — định lý CAP.'
skos:inScheme: Computer Science
skos:broader: []
skos.narrower:
- '[[Consensus]]'
- '[[Replication]]'
- '[[Sharding]]'
- '[[Microservices]]'
- '[[CAP Theorem]]'
- '[[Paxos]]'
- '[[Raft]]'
- '[[Gossip Protocol]]'
- '[[Vector Clock]]'
- '[[CRDT]]'
skos.related:
- '[[Actor Model]]'
- '[[Share-nothing Architecture]]'
- '[[Message Passing]]'
- '[[Concurrency]]'
- '[[Fault Tolerance]]'
- '[[Network Partition]]'
- '[[Clock Synchronization]]'
- '[[Idempotency]]'
dateCreated: '2026-12-22T18:45:00+07:00'
dateModified: '2026-12-22T18:45:00+07:00'
inLanguage: vi
keywords:
- distributed-systems
- consensus
- replication
- sharding
- cap-theorem
- paxos
- raft
- microservices
- network-partition
- partial-failure
tags:
- distributed-systems
- consensus
- replication
- sharding
- cap-theorem
- paxos
- raft
- microservices
- network-partition
- partial-failure
creativeWorkStatus: growing
skos:narrower:
- '[[Share-nothing Architecture]]'
- '[[Akka Cluster]]'
- '[[Kafka]]'
- '[[Cluster Sharding]]'
- '[[CRDT]]'
- '[[gRPC]]'
- '[[Rebalancing]]'
---



# Distributed Systems (Hệ phân tán)

## Định nghĩa cốt lõi (Definition)

**Distributed Systems (Hệ phân tán)** là tập hợp các **nút (node) máy tính độc lập** — mỗi nút có CPU, bộ nhớ, lưu trữ riêng — **giao tiếp qua mạng** để hợp tác hoàn thành một nhiệm vụ chung.

Ba đặc trưng cốt lõi (Leslie Lamport):
1. **Không có đồng hồ chung** — mỗi nút có giờ riêng, độ lệch clock drift.
2. **Không có bộ nhớ chung** — giao tiếp chỉ qua message passing.
3. **Thất bại từng phần (Partial failure)** — một nút chết, hệ thống còn lại vẫn chạy.

## Trực giác & ẩn dụ

**Công ty nhiều chi nhánh:** Mỗi chi nhánh (node) làm việc độc lập, trao đổi email/giấy tờ (message passing qua mạng). Không ai biết chính xác giờ của chi nhánh khác (không đồng hồ chung). Một chi nhánh đóng cửa (failure) không làm sập toàn công ty.

## Giải trừu tượng: 5 thách thức cốt lõi

### 1. Clock Synchronization — Đồng hồ không đồng bộ
```
NTP: offset ~ milliseconds
PTP (IEEE 1588): offset ~ microseconds
Logical Clock (Lamport): chỉ ordering, không thời gian thực
Vector Clock: causality tracking per node
```
- **Physical clock** không thể hoàn hảo đồng bộ → dùng **logical clock** cho ordering.

### 2. Consensus — Đạt đồng thuận
```
Problem: N nodes, up to f faulty (crash/Byzantine), agree on one value.
Paxos (1998): Multi-Paxos cho log replication.
Raft (2014): Leader-based, easier to understand.
```
- **Safety:** Không bao giờ agree trên 2 giá trị khác nhau.
- **Liveness:** Cuối cùng sẽ agree (nếu network stable).

### 3. Replication — Sao chép dữ liệu
```
Primary-Backup: Write → Primary → replicate → Backup
Multi-Primary: Write anywhere → conflict resolution (CRDT, LWW, OP)
Quorum: W + R > N (Dynamo-style)
```
- **Trade-off:** Consistency ↔ Latency ↔ Availability.

### 4. Network Partition (Split-brain)
```
Network cut → Partition A và Partition B không nói chuyện được
Cả hai vẫn accept write → Divergence
Heal → Conflict resolution
```
- **CAP Theorem:** Chỉ chọn được 2/3: Consistency, Availability, Partition Tolerance.

### 5. Partial Failure & Fault Tolerance
```
Node crash: Detect (heartbeat), Failover, Re-replication
Network lag: Timeout, Retry, Circuit breaker
Byzantine: Arbitrary behavior (malicious/hardware fault) → BFT consensus
```

## So sánh: Single-node vs Distributed

| Tiêu chí | Single-node | Distributed |
|---|---|---|
| **Clock** | Một đồng hồ | Nhiều đồng hồ, drift |
| **Memory** | Shared heap | Private, message passing |
| **Failure** | All-or-nothing | Partial failure |
| **Consistency** | ACID dễ dàng | CAP trade-off |
| **Latency** | Nanosecond (RAM) | Millisecond (network) |
| **Throughput** | Giới hạn 1 machine | Scale-out horizontal |
| **Debugging** | Dễ (local) | Khó (distributed tracing) |

## Ví dụ dẫn chứng: Key-Value Store — 3 kiến trúc

```python
# 1. Single-node (Redis standalone)
redis.set("key", "value")  # Atomic, ACID, fast
# Giới hạn: RAM 1 machine, SPOF
```

```go
// 2. Primary-Backup (Redis Sentinel / PostgreSQL streaming replication)
primary.write(key, value)  // sync/async replicate to replicas
// Failover: Sentinel promote replica
// Trade-off: async = data loss risk; sync = latency
```

```java
// 3. Dynamo-style (Cassandra, DynamoDB, Riak)
cluster.write(key, value, ConsistencyLevel.QUORUM)
// W + R > N: write 2/3, read 2/3 → strong consistency
// Write 1, Read 1 → eventual consistency, high availability
// Partition tolerance: hinted handoff, read repair, anti-entropy
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** khái niệm cha cho `Consensus`, `Replication`, `Sharding`, `Microservices`, `CAP Theorem`, `Paxos`, `Raft`, `Gossip Protocol`, `Vector Clock`, `CRDT`; related `Actor Model`, `Share-nothing Architecture`, `Message Passing`, `Concurrency`, `Fault Tolerance`, `Network Partition`, `Clock Synchronization`, `Idempotency`.
- **Thực tế:** 
  - **Databases:** Cassandra, DynamoDB, CockroachDB, TiDB, Spanner, MongoDB sharded.
  - **Coordination:** ZooKeeper, etcd, Consul (Raft).
  - **Streaming:** Kafka (partition + replication), Pulsar.
  - **Compute:** Kubernetes, Spark, Flink, MapReduce.
  - **Microservices:** Service mesh (Istio, Linkerd), Circuit breaker (Hystrix, Resilience4j).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm "Distributed = Microservices".** Monolith cũng có thể distributed (sharded DB, read replicas). Microservices = architectural style, distributed = deployment topology.
- **Quên Partial Failure.** Code giả định "network reliable, node không chết" → cascade failure. Luôn thiết kế timeout, retry, circuit breaker, bulkhead.
- **Quên Clock Drift.** Dùng `System.currentTimeMillis()` cho ordering → sai. Dùng logical clock, vector clock, hoặc hybrid (Spanner TrueTime).
- **CAP = chọn 2/3 cứng nhắc.** Thực tế: **latency** là yếu tố thứ 4 (PACELC). Partition hiếm → optimize cho latency/consistency khi normal.
- **Câu hỏi tự kiểm:** (1) Hệ thống có tolerate network partition không? (2) Consistency level nào thực sự cần? (3) Có handle partial failure đúng không? (4) Clock sync dùng gì?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** —
* **Khái niệm hẹp hơn (Narrower):**
  - [[Consensus]]
  - [[Replication]]
  - [[Sharding]]
  - [[Microservices]]
  - [[CAP Theorem]]
  - [[Paxos]]
  - [[Raft]]
  - [[Gossip Protocol]]
  - [[Vector Clock]]
  - [[CRDT]]
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[Share-nothing Architecture]]
  - [[Message Passing]]
  - [[Concurrency]]
  - [[Fault Tolerance]]
  - [[Network Partition]]
  - [[Clock Synchronization]]
  - [[Idempotency]]

## Liên kết trong vault

- [[Actor Model]]
- [[Share-nothing Architecture]]
- [[Message Passing]]
- [[Concurrency]]
- [[Fault Tolerance]]
- [[Network Partition]]
- [[Clock Synchronization]]
- [[Idempotency]]
- [[Consensus]]
- [[Replication]]
- [[Sharding]]
- [[Microservices]]
- [[CAP Theorem]]
- [[Paxos]]
- [[Raft]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Leslie Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System* (1978).
- Nancy Lynch, *Distributed Algorithms* (1996).
- Martin Kleppmann, *Designing Data-Intensive Applications* (2017).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
