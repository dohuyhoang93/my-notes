---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type': schema:CollectionPage
identifier: '20261217173501'
name: MOC - Cơ sở dữ liệu và Hệ phân tán
description: 'Bản đồ nội dung cho cụm cơ sở dữ liệu quan hệ và hệ phân tán: từ mô
  hình quan hệ của Codd, ACID và query optimizer tới kiến trúc dữ liệu chuyên biệt,
  sao chép máy trạng thái, đồng thuận phân tán (Bakery, Byzantine, Paxos, Raft) và
  chứng minh hình thức.'
about:
- Cơ sở dữ liệu quan hệ
- ACID
- Giao dịch phân tán
- Mô hình nhất quán
- Query optimizer
- Chỉ mục (index, B-tree)
- Column store
- Stream processing
- NoSQL
- Lakehouse
- Tìm kiếm vector
- One size fits all
- Máy trạng thái hữu hạn
- Replicated state machine
- Đồng thuận phân tán
- Paxos
- Raft
- Bakery algorithm
- Byzantine fault tolerance
- Fail-stop
- Happens-before
- Đồng hồ logic
- FLP impossibility
- Lý thuyết CAP
- Event Sourcing
- TLA+ (kiểm chứng mô hình)
- Chứng minh phân cấp
- Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres
- Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra
hasPart:
- '[[Cơ sở dữ liệu quan hệ]]'
- '[[ACID]]'
- '[[Giao dịch phân tán]]'
- '[[Mô hình nhất quán]]'
- '[[Query optimizer]]'
- '[[Chỉ mục (index, B-tree)]]'
- '[[One size fits all]]'
- '[[Column store]]'
- '[[Stream processing]]'
- '[[NoSQL]]'
- '[[Lakehouse]]'
- '[[Tìm kiếm vector]]'
- '[[Máy trạng thái hữu hạn]]'
- '[[Replicated state machine]]'
- '[[Event Sourcing]]'
- '[[Đồng thuận phân tán]]'
- '[[Paxos]]'
- '[[Raft]]'
- '[[Bakery algorithm]]'
- '[[Byzantine fault tolerance]]'
- '[[Fail-stop]]'
- '[[Happens-before]]'
- '[[Đồng hồ logic]]'
- '[[FLP impossibility]]'
- '[[Lý thuyết CAP]]'
- '[[TLA+ (kiểm chứng mô hình)]]'
- '[[Chứng minh phân cấp]]'
- '[[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]'
- '[[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]'
- '[[Distributed Systems]]'
- '[[Fault Tolerance]]'
- '[[Circuit Breaker]]'
- '[[Bulkhead]]'
- '[[Hystrix]]'
- '[[Resilience4j]]'
- '[[Retry Policy]]'
- '[[Timeout]]'
- '[[Resource Isolation]]'
- '[[CRDT]]'
- '[[Kafka]]'
- '[[CQRS]]'
- '[[Projection]]'
- '[[Snapshot]]'
dateCreated: '2026-12-17T17:35:01+07:00'
dateModified: '2026-12-23T15:11:00+07:00'
inLanguage: vi
keywords:
- moc
- cs
- database
- distributed-systems
- consensus
tags:
- moc
- cs
- database
- distributed-systems
- consensus
creativeWorkStatus: growing
---



# MOC - Cơ sở dữ liệu và Hệ phân tán

> [!abstract] Vì sao có MOC này
> Hai cụm tri thức có chung một gốc: **dữ liệu được tổ chức và giao dịch đúng cách** (cơ sở dữ liệu quan hệ, ACID, query optimizer) và **các nút thống nhất được với nhau dù có hỏng hóc** (sao chép máy trạng thái, đồng thuận phân tán, chứng minh hình thức). Hai cuộc phỏng vấn Turing Award (Stonebraker, Lamport) cung cấp nguồn sơ cấp để nối chúng lại.

## 1. Khái niệm nền (Lớp 1)

### 1a. Mô hình quan hệ, giao dịch và truy vấn

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Cơ sở dữ liệu quan hệ]] | Mô hình quan hệ của Codd: bảng, SQL, ràng buộc toàn vẹn; nền của Ingres/PostgreSQL | growing |
| [[ACID]] | Atomicity, Consistency, Isolation, Durability — bốn tính chất của giao dịch | growing |
| [[Giao dịch phân tán]] | Nguyên tử trên nhiều nút: two-phase commit hoặc đồng thuận | growing |
| [[Mô hình nhất quán]] | Linearizable → causal → eventual; quy tắc đọc thấy gì khi có bản sao | growing |
| [[Query optimizer]] | Chọn kế hoạch thực thi dựa trên thống kê và chi phí | growing |
| [[Chỉ mục (index, B-tree)]] | B+tree, hash, covering index — tăng tốc đọc, đánh đổi chi phí ghi | growing |
| [[One size fits all]] | Luận điểm Stonebraker–DeWitt: không kiến trúc nào tối ưu cho mọi tải | seed |

### 1b. Kiến trúc dữ liệu chuyên biệt

| Khái niệm | Vai trò | Trạng thái |
|---|---|---|
| [[Column store]] | Lưu theo cột, nén tốt, tối ưu OLAP | seed |
| [[Stream processing]] | Xử lý luồng sự kiện theo cửa sổ, event time vs processing time | seed |
| [[NoSQL]] | Key-value, document, wide-column, graph; thường chọn BASE thay ACID | growing |
| [[Lakehouse]] | Hồ dữ liệu + giao dịch kiểu warehouse (Iceberg/Delta/Hudi) | seed |
| [[Tìm kiếm vector]] | ANN trên embedding — cầu nối sang cụm AI/RAG | growing |

### 1c. Đồng thuận và hệ phân tán

| Khái niệm | Vai trò | Trạng thái |
|---|---|---|
| [[Máy trạng thái hữu hạn]] | Mô hình trạng thái và hàm chuyển; nền của sao chép trạng thái | growing |
| [[Replicated state machine]] | Sao chép máy trạng thái tất định + log có thứ tự toàn cục | growing |
| [[Event Sourcing]] | Lưu chuỗi sự kiện bất biến, dựng lại trạng thái bằng replay | growing |
| [[Đồng thuận phân tán]] | Thống nhất giá trị/chuỗi lệnh giữa các nút dù có lỗi | growing |
| [[Paxos]] | Hai pha prepare/accept với quorum; Multi-Paxos bầu leader | growing |
| [[Raft]] | Bầu leader, sao chép log, term; dễ hiểu hơn Paxos | growing |
| [[Bakery algorithm]] | Loại trừ tương hỗ bằng số thứ tự, không cần đồng hồ vật lý | seed |
| [[Byzantine fault tolerance]] | Chịu lỗi tùy ý: N ≥ 3f+1 (không chữ ký), 2f+1 (có chữ ký) | growing |
| [[Fail-stop]] | Mô hình lỗi dừng hẳn — giả định của Paxos/Raft | seed |
| [[Happens-before]] | Thứ tự bộ phận nhân quả của Lamport (1978) | growing |
| [[Đồng hồ logic]] | Đồng hồ Lamport và vector clock | growing |
| [[FLP impossibility]] | Không đồng thuận tất định trong hệ bất đồng bộ với 1 lỗi crash | growing |
| [[Lý thuyết CAP]] | Khi có partition: chọn nhất quán hay sẵn sàng | growing |

### 1d. Kiểm chứng hình thức

| Khái niệm | Vai trò | Trạng thái |
|---|---|---|
| [[TLA+ (kiểm chứng mô hình)]] | Đặc tả hành vi hệ phân tán và kiểm tra bằng TLC | growing |
| [[Chứng minh phân cấp]] | Chứng minh nhiều tầng của Lamport — kiểm tra cục bộ từng bước | seed |

### 1e. Hệ phân tán trong thực hành: chịu lỗi và khả năng phục hồi

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Distributed Systems]] | Hệ thống gồm nhiều nút (node) máy tính độc lập, giao tiếp qua mạng, hợp tác để đạt mục tiêu chung | growing |
| [[Fault Tolerance]] | Khả năng của hệ thống tiếp tục hoạt động đúng (hoặc degrade gracefully) khi một số thành phần thất bại (fail) | growing |
| [[Circuit Breaker]] | Pattern ngăn cascade failure: khi failure rate vượt ngưỡng → 'open' (chặn request, trả fallback ngay), sau timeout →… | seed |
| [[Bulkhead]] | Pattern cô lập resource pools (thread pool, connection pool, semaphore) để failure của một service không lan sang… | seed |
| [[Hystrix]] | Netflix Hystrix — latency and fault tolerance library: circuit breaker, thread pool isolation, request caching… | seed |
| [[Resilience4j]] | Fault tolerance library cho Java (inspired by Hystrix): CircuitBreaker, Retry, RateLimiter, TimeLimiter, Bulkhead… | seed |
| [[Retry Policy]] | Chiến lược xử lý transient failure: exponential backoff, jitter, max attempts, retryable exceptions, circuit breaker… | seed |
| [[Timeout]] | Giới hạn thời gian chờ cho operation: connection timeout, read timeout, request deadline | seed |
| [[Resource Isolation]] | Kỹ thuật cô lập tài nguyên (CPU, memory, I/O, connection) giữa các component: container (cgroups), thread pool… | seed |
| [[CRDT]] | Conflict-free Replicated Data Types — cấu trúc dữ liệu cho phép replicate và merge tự động mà không cần coordination… | seed |
| [[Kafka]] | Distributed event streaming platform (Apache Kafka): high-throughput, fault-tolerant, durable log (commit log) | seed |
| [[CQRS]] | Command Query Responsibility Segregation — tách biệt model ghi (Command) và model đọc (Query): Command thay đổi… | seed |
| [[Projection]] | Quy trình xây dựng read model từ event stream: event handler cập nhật projection store (SQL, NoSQL, search index) | seed |
| [[Snapshot]] | Kỹ thuật lưu trạng thái định kỳ của aggregate/entity để giảm thời gian replay event log khi khởi động: lưu state +… | seed |

## 2. Tài liệu nguồn sơ cấp (Lớp 2)

| Note | Nội dung cốt lõi | Trạng thái |
|---|---|---|
| [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] | Lịch sử Codd → Ingres → PostgreSQL; query optimizer; "one size fits all" không còn đúng; phản biện MapReduce và eventual consistency; DBOS; benchmark text-to-SQL Beaver (0%) | growing |
| [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] | Bakery algorithm; happens-before và đồng hồ logic; Byzantine generals (4n không chữ ký, 3n có chữ ký); Paxos; so sánh Raft; LaTeX; triết lý viết ra mới hiểu | growing |

## 3. Đường đọc gợi ý

1. **Hiểu dữ liệu quan hệ trước:** [[Cơ sở dữ liệu quan hệ]] → [[ACID]] → [[Query optimizer]] → [[Chỉ mục (index, B-tree)]] → [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]].
2. **Vì sao phải chuyên biệt hoá:** [[One size fits all]] → [[Column store]], [[Stream processing]], [[NoSQL]], [[Lakehouse]], [[Tìm kiếm vector]].
3. **Giao dịch vượt một nút:** [[Giao dịch phân tán]] → [[Mô hình nhất quán]] → [[Lý thuyết CAP]].
4. **Hiểu nền trạng thái:** [[Máy trạng thái hữu hạn]] → [[Replicated state machine]] → [[Event Sourcing]].
5. **Bước sang phân tán:** [[Đồng thuận phân tán]] → [[Happens-before]] → [[Đồng hồ logic]] → [[Bakery algorithm]] → [[Byzantine fault tolerance]] → [[Fail-stop]] → [[Paxos]] → [[Raft]] → [[FLP impossibility]] → [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]].
6. **Đào sâu hình thức:** [[TLA+ (kiểm chứng mô hình)]] → [[Chứng minh phân cấp]] → [[MOC - Nền tảng hình thức và Phân tích chương trình]].
7. **Chịu lỗi trong thực hành:** [[Distributed Systems]] → [[Fault Tolerance]] → [[Circuit Breaker]] → [[Bulkhead]] → [[Retry Policy]] → [[Timeout]] → [[Resource Isolation]]; sang [[CQRS]] → [[Projection]] → [[Snapshot]] cho phía dữ liệu.

## 4. Khoảng trống cần lấp

- [x] Đã có khái niệm Lớp 1 cho **Giao dịch phân tán** và **Mô hình nhất quán** (2026-12-17).
- [x] Đã có **FLP impossibility** và **Lý thuyết CAP** (2026-12-17).
- [x] Đã có **ACID**, **Query optimizer**, **Chỉ mục (index, B-tree)** (2026-12-17).
- [x] Đã có **Column store**, **Stream processing**, **NoSQL**, **Lakehouse**, **One size fits all** và **Tìm kiếm vector** (2026-12-17).
- [x] Đã có **TLA+ (kiểm chứng mô hình)** và **Chứng minh phân cấp** (2026-12-17).
- [ ] Chưa có bản dịch/tóm tắt các bài báo kinh điển (Codd 1970; Lamport 1978; *The Part-Time Parliament* 1998; *The Byzantine Generals Problem* 1982).
- [ ] Chưa có khái niệm Lớp 1 cho **Spanner** và **DBOS** — hiện chỉ là ví dụ trong phỏng vấn.
- [ ] **Microservices** — được 3 note nhắc tới nhưng chưa có note riêng: [[Distributed Systems]], [[Share-nothing Architecture]], [[gRPC]].
- [ ] **Replication** — được 3 note nhắc tới nhưng chưa có note riêng: [[Distributed Data]], [[Distributed Systems]], [[Fault Tolerance]].
- [ ] **Command** — được 2 note nhắc tới nhưng chưa có note riêng: [[CQRS]], [[Design Patterns]].
- [ ] **Read Model** — được 2 note nhắc tới nhưng chưa có note riêng: [[CQRS]], [[Projection]].
- [ ] **Thread Pool** — được 2 note nhắc tới nhưng chưa có note riêng: [[Parallelism]], [[Resource Isolation]].

> [!note]- Tham chiếu tiến chỉ nhắc một lần hoặc là tên riêng/công nghệ (31)
> Các tên dưới đây từng là link `[[...]]` trỏ vào chỗ trống; đã chuyển thành văn bản thường để không còn link gãy. Theo AGENTS.md §12.2, tên riêng và ví dụ không tự thành khái niệm Lớp 1; chỉ lập note khi đủ căn cứ.
>
> Akka Projection; Chaos Engineering; Checkpoint; Checkpointing; Clock Synchronization; Connection Pool; Deprecated; Event Handler; Exponential Backoff; Failover; Gossip Protocol; Greg Young; High Availability; Idempotency; Jitter; Materialized View; Metrics; Micrometer; Netflix; Network Partition; Polly; Query; RGA; Rate Limiter; Replay; Resilience Engineering; Sharding; Spring Boot; Thread Pool Isolation; Write Model; YATA.

## Ghi nguồn tham khảo

- **Transcript trong vault (chỉ đọc):**
  - `_support/Turing Award Winner_ Disagreeing with Google, Postgres, Future Problems _ Mike Stonebraker-en.srt`
  - `_support/Turing Award Winner_ Thinking Clearly, Paxos vs Raft, Working With Dijkstra _ Leslie Lamport-en.txt`
- **Bài báo nền:**
  - E. F. Codd — *A Relational Model of Data for Large Shared Data Banks* (1970)
  - L. Lamport — *Time, Clocks, and the Ordering of Events in a Distributed System* (1978)
  - Lamport, Shostak, Peace — *The Byzantine Generals Problem* (1982)
  - L. Lamport — *The Part-Time Parliament* (1998)
  - Stonebraker & DeWitt — *One Size Fits All* (2004/2005)
- **Wikipedia:** [Relational database](https://en.wikipedia.org/wiki/Relational_database), [Distributed consensus](https://en.wikipedia.org/wiki/Consensus_(computer_science)), [Paxos](https://en.wikipedia.org/wiki/Paxos_(computer_science)), [Raft](https://en.wikipedia.org/wiki/Raft_(algorithm)), [State machine replication](https://en.wikipedia.org/wiki/State_machine_replication).

## Related

* [[MOC - Nền tảng hình thức và Phân tích chương trình]] — nền logic, hệ hình thức và [[Máy trạng thái hữu hạn]]; nơi chứng minh phân cấp của Lamport gắn vào.
* [[MOC - AI và Bản thể học]] — AI Agent, guardrail ontology và LLM; nơi DBOS/agentic AI read-write trở thành bài toán giao dịch.
* [[MOC - Tự động hóa và Lean]] — dây chuyền sản xuất và dữ liệu vận hành.
* [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
* [[MOC - Thiết kế phần mềm và Lập trình hướng đối tượng]] — thiết kế hướng miền, CQRS và hợp đồng thiết kế.
* [[MOC - Lập trình đồng thời và Mô hình Actor]] — Actor, Akka Cluster và chịu lỗi giữa các tiến trình.
* [[MOC - Hệ điều hành và Hiệu năng hệ thống]] — kiểm soát luồng và cô lập tài nguyên ở tầng hệ điều hành.
