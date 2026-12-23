---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222183000'
name: Share-nothing Architecture
skos:prefLabel: Share-nothing Architecture
skos:altLabel:
- Shared-nothing
- Kiến trúc không chia sẻ
- Share nothing
- Nothing shared
skos:definition: Kiến trúc hệ thống nơi các nút xử lý (process, actor, thread, server)
  **không chia sẻ bộ nhớ, đĩa, hoặc trạng thái** nào. Mỗi nút sở hữu hoàn toàn tài
  nguyên của mình (private memory, private disk), giao tiếp **chỉ qua message passing
  qua mạng/kênh**. Loại bỏ race condition, lock contention, cache coherence overhead
  tại cấp độ kiến trúc. Là nguyên tắc cốt lõi của Actor Model (Erlang/Akka), CSP (Go),
  Microservices, Distributed Database (Sharding), MapReduce/Spark.
skos:inScheme: Computer Science
skos:broader:
- '[[Concurrency]]'
- '[[Distributed Systems]]'
- '[[Actor Model]]'
skos:narrower: []
skos.related:
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Message Passing]]'
- '[[Erlang]]'
- '[[Akka]]'
- '[[Microservices]]'
- '[[Database Sharding]]'
- '[[MapReduce]]'
- '[[Spark]]'
- '[[Concurrency]]'
- '[[Distributed Systems]]'
- '[[Encapsulation]]'
- '[[Backpressure]]'
- '[[Supervision Tree]]'
dateCreated: '2026-12-22T18:30:00+07:00'
dateModified: '2026-12-22T18:30:00+07:00'
inLanguage: vi
keywords:
- share-nothing
- shared-nothing
- architecture
- distributed-systems
- actor-model
- erlang
- akka
- microservices
- sharding
- mapreduce
- spark
- encapsulation
tags:
- share-nothing
- shared-nothing
- architecture
- distributed-systems
- actor-model
- erlang
- akka
- microservices
- sharding
- mapreduce
- spark
- encapsulation
creativeWorkStatus: growing
---



# Share-nothing Architecture (Kiến trúc không chia sẻ)

## Định nghĩa cốt lõi (Definition)

**Share-nothing Architecture (SN)** là nguyên tắc thiết kế hệ thống nơi **mỗi đơn vị xử lý (node, process, actor, thread) sở hữu độc quyền** tài nguyên của mình:
- **Private memory:** Không shared heap, không global variable.
- **Private disk:** Không shared filesystem (trừ read-only config).
- **Private state:** Trạng thái chỉ đổi bởi chủ nhân.

Giao tiếp **chỉ** qua **message passing** (network, channel, mailbox). Không lock, không mutex, không cache coherence protocol, không race condition ở mức kiến trúc.

**Triết lý:** *"Share by communicating, don't communicate by sharing"* (Go proverb / Hoare CSP).

## Trực giác & ẩn dụ

**Văn phòng riêng vs Không gian mở (Open office):**
- **Shared memory** = Mọi người ngồi một bàn, cùng viết trên một tờ giấy → xóa nhầm, ghi đè, cần quy tắc phức tạp (mutex).
- **Share-nothing** = Mỗi người có bàn riêng, tờ giấy riêng. Muốn trao đổi → gửi memo (message). Không ai đụng vào tài liệu của người khác.

## Giải trừu tượng: 4 tầng

### Tầng 1 — Process/Actor Level: Erlang, Akka, Go
```erlang
% Erlang: Mỗi process có heap riêng, GC riêng, không shared memory
Pid = spawn(fun() -> loop(State) end).
Pid ! {msg, Data}.  % Copy message (term) vào mailbox của Pid
% Data được COPY (deep copy) — không con trỏ shared
```
- **Erlang/BEAM:** Process heap riêng, message = **copy term** (trừ large binary — refcounted shared readonly).
- **Akka/JVM:** Actor state trong object, mailbox = queue. JVM heap shared nhưng **actor discipline** đảm bảo không truy cập state actor khác.
- **Go:** Goroutine stack riêng, channel = copy value (hoặc pointer — nhưng convention: **don't share memory by communicating**).

### Tầng 2 — Node/Server Level: Microservices, Sharding
```yaml
# Microservice: Mỗi service own DB, own cache, own state
Service A: DB_A, Redis_A, State_A
Service B: DB_B, Redis_B, State_B
# Giao tiếp: HTTP/gRPC/Message Queue (async)
```
- **Database per service** (Microservices pattern) — không shared DB.
- **Sharding:** Mỗi shard own subset data — không cross-shard transaction (hoặc saga).
- **Stateless compute + Stateful storage tách biệt** — compute node share-nothing, state đẩy xuống storage layer (DB, Redis, Kafka).

### Tầng 3 — Cluster Level: MapReduce, Spark, Flink
```python
# Spark: Partition = unit of parallelism, no shared state between partitions
rdd = sc.parallelize(data, numPartitions=100)
result = rdd.map(func).reduceByKey(lambda a, b: a + b)
# Task chạy trên executor, đọc partition từ disk/network, write output partition
# Executor không shared memory với executor khác
```
- **Data partitioning** = phân chia dữ liệu → mỗi task xử lý partition riêng.
- **Shuffle** = giao tiếp giữa stage (network transfer) — message passing tại scale lớn.
- **Fault tolerance:** Lineage graph (recompute partition) — không cần shared checkpoint.

### Tầng 4 — Hardware Level: NUMA, Disaggregated Memory
- **NUMA (Non-Uniform Memory Access):** Mỗi socket CPU có local memory → access local nhanh, remote chậm. Share-nothing = pin thread/process vào NUMA node, allocate local memory.
- **Disaggregated Memory / CXL:** Memory pool chia sẻ qua fabric — nhưng **logical share-nothing**: mỗi tenant/VM own memory region, không raw pointer sharing.

## So sánh: Share-nothing vs Shared Memory vs Shared Disk

| Đặc điểm | Share-Nothing | Shared Memory (SMP) | Shared Disk (Cluster) |
|---|---|---|---|
| **Memory** | Private per node | Shared heap (RAM) | Private, but disk shared |
| **Disk** | Private per node | Private | Shared SAN/NAS |
| **Giao tiếp** | Message passing (network/channel) | Load/Store + Lock/Atomic | Disk I/O + Lock manager |
| **Race condition** | Không (tại kiến trúc) | Có (cần lock/atomic) | Có (cần distributed lock) |
| **Scale-out** | Tuyệt vời (add node) | Giới hạn (cache coherence, bus) | Trung bình (lock contention) |
| **Fault isolation** | Cao (node crash không lan) | Thấp (corrupt memory lan) | Trung bình (disk corrupt lan) |
| **Ví dụ** | Erlang, Akka, Go, Microservices, Spark, Sharding | Multithreaded C++/Java/Rust, In-memory DB | Oracle RAC, Shared-disk cluster |

## Ví dụ dẫn chứng: Word Count — 3 kiến trúc

```python
# 1. Shared Memory (Thread + Lock) - Single machine
from threading import Lock
counts = {}
lock = Lock()
def worker(text):
    local = {}
    for w in text.split(): local[w] = local.get(w, 0) + 1
    with lock:
        for k, v in local.items(): counts[k] = counts.get(k, 0) + v
# Vấn đề: Lock contention, không scale multi-machine
```

```go
// 2. CSP / Share-Nothing (Go + Channel) - Single machine, multi-core
func mapper(in <-chan string, out chan<- map[string]int) {
    for text := range in {
        m := make(map[string]int)
        for _, w := range strings.Fields(text) { m[w]++ }
        out <- m
    }
}
func reducer(in <-chan map[string]int, out chan<- map[string]int) {
    total := make(map[string]int)
    for m := range in {
        for k, v := range m { total[k] += v }
    }
    out <- total
}
// Không lock, channel = message passing, scale thêm goroutine
```

```erlang
% 3. Actor / Share-Nothing (Erlang) - Multi-machine cluster
mapper(Text) ->
    lists:foldl(fun(W, Acc) -> dict:update_counter(W, 1, Acc) end, dict:new(), string:tokens(Text, " ")).

reducer(Dicts) ->
    lists:foldl(fun(D, Acc) -> dict:merge(fun(_, V1, V2) -> V1+V2 end, D, Acc) end, dict:new(), Dicts).

% Spawn mapper trên nhiều node, gửi message, reducer gom kết quả
% Fault tolerance: mapper crash → supervisor restart → recompute partition
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** nguyên tắc cốt lõi của `Actor Model`, `CSP`, `Goroutine`, `Message Passing`, `Erlang`, `Akka`, `Microservices`, `Database Sharding`, `MapReduce`, `Spark`, `Encapsulation`, `Backpressure`, `Supervision Tree`, `Phân tích Alan Kay...`.
- **Thực tế:**
  - **Web Scale:** Google (MapReduce, Bigtable, Spanner sharding), Facebook (TAO, sharding), Amazon (DynamoDB partitioning).
  - **Streaming:** Kafka (partition = share-nothing log), Flink (keyed state = partitioned), Spark (RDD partition).
  - **Database:** Sharding (Vitess, Citus), NewSQL (CockroachDB, TiDB — range/leaseholder), NoSQL (Cassandra, Riak, ScyllaDB — token ring).
  - **Compute:** Serverless (AWS Lambda, Cloudflare Workers — per-invocation isolation), Container orchestration (Kubernetes pod = share-nothing unit).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Chia sẻ read-only thì OK."** Đúng về mặt an toàn (immutable), nhưng **cache coherence** vẫn tốn chi phí (MESI protocol, false sharing). Share-nothing: read-only data cũng **copy** hoặc **reference-counted immutable** (Erlang large binary, Go `sync.Map` read-only).
- **Shared Database = không phải Share-nothing.** Microservices dùng shared DB → coupling qua schema, transaction, lock. Share-nothing thật: **Database per service**.
- **Pointer passing trong Go channel = vi phạm Share-nothing.** Convention: **pass value, not pointer**. Nếu phải pass pointer → dùng `sync/atomic` hoặc mutex, nhưng đó là exception, không phải pattern.
- **Cross-shard transaction = vi phạm Share-nothing.** Dùng **Saga pattern** (choreography/orchestration) thay vì 2PC.
- **Câu hỏi tự kiểm:** (1) Component này có truy cập state của component khác không? (2) Có lock/mutex chia sẻ giữa các unit không? (3) Database có được chia theo service/shard không? (4) Có cross-shard transaction không? (5) Fault domain có bị chia sẻ không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Distributed Systems]], [[Actor Model]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[CSP (Communicating Sequential Processes)]]
  - [[Goroutine]]
  - [[Message Passing]]
  - [[Erlang]]
  - [[Akka]]
  - [[Microservices]]
  - [[Database Sharding]]
  - [[MapReduce]]
  - [[Spark]]
  - [[Concurrency]]
  - [[Distributed Systems]]
  - [[Encapsulation]]
  - [[Backpressure]]
  - [[Supervision Tree]]

## Liên kết trong vault

- [[Actor Model]]
- [[CSP (Communicating Sequential Processes)]]
- [[Goroutine]]
- [[Message Passing]]
- [[Erlang]]
- [[Akka]]
- [[Microservices]]
- [[Database Sharding]]
- [[MapReduce]]
- [[Spark]]
- [[Concurrency]]
- [[Distributed Systems]]
- [[Encapsulation]]
- [[Backpressure]]
- [[Supervision Tree]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Michael Stonebraker, *The Case for Shared Nothing* (1986).
- Joe Armstrong, *Programming Erlang* (2013) — "Share nothing".
- Go Proverbs: "Don't communicate by sharing memory, share memory by communicating" (Rob Pike).
- Akka Documentation: Actor Model, Share-Nothing.
- Microservices Patterns: Database per Service (Chris Richardson).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
