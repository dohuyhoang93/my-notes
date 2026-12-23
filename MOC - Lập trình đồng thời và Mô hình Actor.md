---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type': schema:CollectionPage
identifier: '20261223151101'
name: MOC - Lập trình đồng thời và Mô hình Actor
description: 'Bản đồ nội dung cho cụm lập trình đồng thời: thread, bộ nhớ chung và truyền
  thông điệp; coroutine, async/await, hủy bỏ và luồng phản ứng; CSP của Go; mô hình Actor
  trong Erlang/OTP và Akka.'
about:
- Concurrency
- Thread
- Race Condition
- Deadlock
- Message Passing
- Coroutine
- Async-Await
- Backpressure
- CSP (Communicating Sequential Processes)
- Goroutine
- Actor Model
- Erlang
- Supervision Tree
- Akka
hasPart:
- '[[Concurrency]]'
- '[[Thread]]'
- '[[Parallelism]]'
- '[[Shared Memory]]'
- '[[Race Condition]]'
- '[[Deadlock]]'
- '[[Message Passing]]'
- '[[Share-nothing Architecture]]'
- '[[Green Thread]]'
- '[[Event Loop]]'
- '[[Task]]'
- '[[Coroutine]]'
- '[[Continuation]]'
- '[[Generator]]'
- '[[Async-Await]]'
- '[[Future-Promise]]'
- '[[Structured Concurrency]]'
- '[[Cancellation]]'
- '[[AbortController]]'
- '[[Deadline]]'
- '[[stop_token]]'
- '[[Context (Go)]]'
- '[[Backpressure]]'
- '[[Reactive Streams]]'
- '[[ReactiveX]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Channel (Go)]]'
- '[[Select Statement]]'
- '[[Go Runtime]]'
- '[[Scheduler (Go)]]'
- '[[Work Stealing]]'
- '[[Actor Model]]'
- '[[Mailbox]]'
- '[[Erlang]]'
- '[[Process (Erlang)]]'
- '[[Process Link]]'
- '[[Monitor]]'
- '[[Supervision Tree]]'
- '[[Let It Crash]]'
- '[[Restart Strategy]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[GenServer]]'
- '[[Hot Code Swap]]'
- '[[Scheduler (BEAM)]]'
- '[[Akka]]'
- '[[Akka Cluster]]'
- '[[Akka HTTP]]'
- '[[Akka Persistence]]'
- '[[Akka Streams]]'
- '[[Graph DSL]]'
- '[[Cluster Sharding]]'
- '[[Distributed Data]]'
- '[[Passivation]]'
- '[[Rebalancing]]'
- '[[Phân tích Alan Kay - OOP, Actor Model, CSP]]'
dateCreated: '2026-12-23T15:11:00+07:00'
dateModified: '2026-12-23T15:11:00+07:00'
inLanguage: vi
keywords: &id001
- concurrency
- actor-model
- moc
- async
- csp
tags: *id001
creativeWorkStatus: growing
---

# MOC - Lập trình đồng thời và Mô hình Actor

> [!abstract] Vì sao có MOC này
> Mọi mô hình trong cụm này đều là câu trả lời cho cùng một vấn đề: *nhiều luồng thực thi cùng chạm vào trạng thái chung thì sai ở đâu và tránh bằng cách nào*. Thread cộng bộ nhớ chung là đường mặc định và dễ sinh race condition, deadlock. Các hướng còn lại đều tìm cách bỏ chia sẻ hoặc kiểm soát chia sẻ: truyền thông điệp (Actor, CSP), coroutine và structured concurrency, hoặc áp lực ngược (backpressure) giữa các tầng xử lý.

## 1. Khái niệm nền (Lớp 1)

### 1a. Nền tảng đồng thời

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Concurrency]] | Khả năng của hệ thống xử lý nhiều tác vụ (task) trong khoảng thời gian chồng chéo — không nhất thiết cùng lúc (đó là… | growing |
| [[Thread]] | Đơn vị thực thi nhỏ nhất được hệ điều hành (kernel) quản lý (1:1 mapping) | growing |
| [[Parallelism]] | Thực thi nhiều tác vụ cùng một lúc trên nhiều CPU core: data parallelism (SIMD, GPU), task parallelism (thread pool… | seed |
| [[Shared Memory]] | Mô hình concurrency nơi multiple thread/process truy cập cùng vùng memory: cần synchronization (mutex, atomic… | seed |
| [[Race Condition]] | Lỗi concurrency: multiple thread truy cập shared data đồng thời, kết quả phụ thuộc vào timing execution | seed |
| [[Deadlock]] | Trạng thái multiple thread chờ nhau vòng tròn: thread A hold lock 1 wait lock 2, thread B hold lock 2 wait lock 1 | seed |
| [[Message Passing]] | Phong cách giao tiếp giữa các đơn vị tính toán (object, actor, process, thread) nơi người gửi đóng gói dữ liệu thành… | growing |
| [[Share-nothing Architecture]] | Kiến trúc hệ thống nơi các nút xử lý (process, actor, thread, server) không chia sẻ bộ nhớ, đĩa, hoặc trạng thái nào | growing |
| [[Green Thread]] | User-space thread do runtime quản lý (không kernel thread): Go goroutine, Erlang process, Java virtual thread… | seed |
| [[Event Loop]] | Architecture pattern xử lý I/O bất đồng bộ single-threaded: event queue, callback/handler, non-blocking I/O… | seed |
| [[Task]] | Đơn vị công việc bất đồng bộ: đại diện cho computation đang chạy hoặc sẽ chạy | seed |

### 1b. Bất đồng bộ, hủy bỏ và luồng phản ứng

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Coroutine]] | Đơn vị thực thi cooperative (hợp tác) — có thể tạm dừng (suspend/yield) và tiếp tục (resume) tại các điểmyield point | growing |
| [[Continuation]] | Representation của computation còn lại: first-class continuation (Scheme call/cc), delimited continuation… | seed |
| [[Generator]] | Coroutine đơn giản: yield values lazily | seed |
| [[Async-Await]] | Syntactic sugar cho asynchronous programming: code async viết như sync, compiler biến thành state machine | seed |
| [[Future-Promise]] | Abstraction cho giá trị sẽ có trong tương lai: Future (read-only handle), Promise (write-once setter) | seed |
| [[Structured Concurrency]] | Phong cách quản lý concurrency: child task lifetime gắn với parent scope, tự động cancel children khi parent… | seed |
| [[Cancellation]] | Cơ chế hủy bỏ operation đang chạy: cancellation token (C#), context.Context (Go), AbortController (JS)… | seed |
| [[AbortController]] | Web API để hủy bỏ async operation: AbortController tạo signal, truyền cho fetch/async operation, gọi abort() để cancel | seed |
| [[Deadline]] | Thời điểm tuyệt đối mà operation phải hoàn thành: context.Context deadline (Go), timeout + start time | seed |
| [[stop_token]] | C++20 std::stop_token / std::stop_source: cơ chế cancellation cho C++ coroutine/thread | seed |
| [[Context (Go)]] | Package chuẩn context trong Go cung cấp cancellation signal, deadline/timeout, và request-scoped values truyền qua… | growing |
| [[Backpressure]] | Cơ chế người tiêu dùng (consumer) báo cho người sản xuất (producer) biết "tôi đang bận, hãy chậm lại" để tránh tràn… | growing |
| [[Reactive Streams]] | Tiêu chuẩn (spec) cho xử lý luồng bất đồng bộ với backpressure không block (2015) | growing |
| [[ReactiveX]] | Thư viện reactive programming (RxJS, RxJava, Rx.NET, RxSwift, RxPY...) triển khai Observer pattern cho asynchronous… | seed |

### 1c. CSP và Go

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[CSP (Communicating Sequential Processes)]] | Mô hình hình thức cho tính toán đồng thời (C.A.R | growing |
| [[Goroutine]] | Đơn vị thực thi nhẹ (lightweight thread) do Go runtime quản lý (M:N scheduling), stack động (bắt đầu ~2KB, co giãn)… | growing |
| [[Channel (Go)]] | Kênh giao tiếp first-class trong Go (Golang) — hiện thực của CSP channel | growing |
| [[Select Statement]] | Cấu trúc điều khiển trong Go (và CSP) cho phép chờ nhiều operation kênh (channel) cùng lúc và thực thi một trong các… | growing |
| [[Go Runtime]] | Runtime của Go: scheduler (M:N work-stealing), garbage collector (tri-color, write barrier), netpoller, timer heap… | seed |
| [[Scheduler (Go)]] | Go runtime scheduler: M:N work-stealing, goroutine ~2KB stack, async preemption (signal-based, Go 1.14+), netpoller… | seed |
| [[Work Stealing]] | Scheduler algorithm: idle worker steal task từ busy worker's queue | seed |

### 1d. Mô hình Actor, Erlang và OTP

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Actor Model]] | Mô hình tính toán đồng thời (Carl Hewitt, 1973) trong đó Actor là đơn vị cơ bản: một thực thể cô lập trạng thái, giao… | growing |
| [[Mailbox]] | Hàng đợi (queue) chứa message đến dành cho một Actor (hoặc process) | growing |
| [[Erlang]] | Ngôn ngữ lập trình và runtime (BEAM) thiết kế cho hệ thống phân tán, chịu lỗi, đồng thời lớn (Ericsson, 1986) | growing |
| [[Process (Erlang)]] | Đơn vị thực thi cơ bản trong Erlang/BEAM — process siêu nhẹ (~300 bytes khởi tạo), có heap riêng, stack riêng… | growing |
| [[Process Link]] | Cơ chế liên kết hai chiều (bidirectional) giữa hai process Erlang: khi một process thoát (exit) với reason khác… | growing |
| [[Monitor]] | Cơ chế theo dõi một chiều (unidirectional) giữa process Erlang: process A monitor(process, Pid_B) → nhận {'DOWN'… | growing |
| [[Supervision Tree]] | Kiến trúc chịu lỗi (fault tolerance) trong Actor Model (Erlang/OTP, Akka) nơi Supervisor quản lý vòng đời của Worker… | growing |
| [[Let It Crash]] | Triết lý thiết kế trong Erlang/OTP và Actor Model: Worker process không bắt exception (try-catch) cho lỗi không mong… | growing |
| [[Restart Strategy]] | Quy tắc của Supervisor (OTP) quyết định hành động khi child process crash | growing |
| [[OTP (Open Telecom Platform)]] | Bộ thư viện, behaviour, và công cụ chuẩn của Erlang/OTP để xây dựng hệ thống phân tán, chịu lỗi, đồng thời lớn, bảo… | growing |
| [[GenServer]] | Behaviour (khuôn mẫu) chuẩn của OTP cho process có trạng thái (stateful) — xử lý request đồng bộ (call), message bất… | growing |
| [[Hot Code Swap]] | Khả năng thay thế code đang chạy bằng version mới mà không restart process/VM — giữ nguyên process state, mailbox… | growing |
| [[Scheduler (BEAM)]] | Bộ điều độ (scheduler) của BEAM VM (Erlang/OTP) quản lý triệu process siêu nhẹ trên số lượng nhỏ OS thread (scheduler… | growing |

### 1e. Akka

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Akka]] | Toolkit và runtime cho Actor Model trên JVM (Scala/Java), ảnh hưởng bởi Erlang/OTP | growing |
| [[Akka Cluster]] | Module của Akka cung cấp distributed clustering: membership (gossip/SWIM), failure detection (Phi Accrual), sharding… | seed |
| [[Akka HTTP]] | High-performance HTTP server/client library của Akka: low-level (Flow[ByteString]) và high-level (Routing DSL) | seed |
| [[Akka Persistence]] | Module Akka hỗ trợ Event Sourcing và CQRS: PersistentActor (command → event → state), Event Journal (append-only)… | seed |
| [[Akka Streams]] | Reactive Streams implementation của Akka: Graph DSL (Source, Flow, Sink), backpressure propagation, materialization… | seed |
| [[Graph DSL]] | Domain-specific language của Akka Streams để định nghĩa stream processing topology: Source, Flow, Sink… | seed |
| [[Cluster Sharding]] | Module của Akka Cluster phân tán entity actors trên cluster: automatic allocation, rebalancing, passivation (idle… | seed |
| [[Distributed Data]] | Module của Akka cung cấp eventually consistent data replication qua CRDT (Conflict-free Replicated Data Types)… | seed |
| [[Passivation]] | Akka Cluster Sharding: tự động stop idle entity để giải phóng memory, lưu snapshot state | seed |
| [[Rebalancing]] | Akka Cluster Sharding: phân phối lại entity khi node join/leave: entity migration, handoff, graceful shutdown | seed |

## 2. Tài liệu (Lớp 2)

| Note | Nội dung cốt lõi | Trạng thái |
|---|---|---|
| [[Phân tích Alan Kay - OOP, Actor Model, CSP]] | Đối chiếu Smalltalk, Actor Model (Erlang/Akka) và Goroutine/CSP (Go) trên chín tiêu chí kỹ thuật | growing |

## 3. Đường đọc gợi ý

1. **Vì sao đồng thời khó:** [[Concurrency]] → [[Thread]] → [[Shared Memory]] → [[Race Condition]] → [[Deadlock]].
2. **Tránh chia sẻ:** [[Message Passing]] → [[Share-nothing Architecture]] → [[Actor Model]] → [[CSP (Communicating Sequential Processes)]].
3. **Bất đồng bộ:** [[Event Loop]] → [[Coroutine]] → [[Async-Await]] → [[Future-Promise]] → [[Structured Concurrency]] → [[Cancellation]].
4. **Áp lực ngược:** [[Backpressure]] → [[Reactive Streams]] → [[ReactiveX]].
5. **Go:** [[Goroutine]] → [[Channel (Go)]] → [[Select Statement]] → [[Scheduler (Go)]] → [[Work Stealing]].
6. **Erlang/OTP:** [[Erlang]] → [[Process (Erlang)]] → [[Supervision Tree]] → [[Let It Crash]] → [[OTP (Open Telecom Platform)]] → [[GenServer]].
7. **Akka:** [[Akka]] → [[Akka Streams]] → [[Akka Cluster]] → [[Cluster Sharding]] → [[Akka Persistence]].
8. **So sánh các mô hình:** [[Phân tích Alan Kay - OOP, Actor Model, CSP]].

## 4. Khoảng trống cần lấp

- [ ] Viết sâu 29 note còn là khung (thân bài còn `[Cần bổ sung]`, phần lớn `seed`) theo chuẩn §3.5 của AGENTS.md; ưu tiên note được nhiều note khác nhắc tới.
- [ ] **Mutex** — được 4 note nhắc tới nhưng chưa có note riêng: [[Deadlock]], [[Race Condition]], [[Shared Memory]], [[Thread]].
- [ ] **Atomic** — được 2 note nhắc tới nhưng chưa có note riêng: [[Race Condition]], [[Shared Memory]].
- [ ] **GC** — được 2 note nhắc tới nhưng chưa có note riêng: [[Go Runtime]], [[Object]].
- [ ] **Netpoller** — được 2 note nhắc tới nhưng chưa có note riêng: [[Go Runtime]], [[Scheduler (Go)]].
- [ ] **Observable** — được 2 note nhắc tới nhưng chưa có note riêng: [[Live Programming]], [[ReactiveX]].
- [ ] **Observer** — được 2 note nhắc tới nhưng chưa có note riêng: [[Design Patterns]], [[ReactiveX]].
- [ ] **Reference** — được 2 note nhắc tới nhưng chưa có note riêng: [[Monitor]], [[Object]].
- [ ] **Release Handling** — được 2 note nhắc tới nhưng chưa có note riêng: [[Hot Code Swap]], [[OTP (Open Telecom Platform)]].

> [!note]- Tham chiếu tiến chỉ nhắc một lần hoặc là tên riêng/công nghệ (80)
> Các tên dưới đây từng là link `[[...]]` trỏ vào chỗ trống; đã chuyển thành văn bản thường để không còn link gãy. Theo AGENTS.md §12.2, tên riêng và ví dụ không tự thành khái niệm Lớp 1; chỉ lập note khi đủ căn cứ.
>
> Agent (Elixir); Amdahl's Law; Application (OTP); Async Preemption; Async Thread Pool; BEAM VM; C# Iterator; C++20; CPS; Cache Coherence; Cache Locality; Channel; Cilk; Coffman Conditions; Condition Variable; Consistent Hashing; Control Flow; Data Race; Database Sharding; Dirty Scheduler; Down Message; ETS/DETS; Elixir; Error Handling; Exit Signal; Fan-in; Fan-out; Fetch API; Flow; Flow (Java 9+); Fork/Join; ForkJoinPool; Future; GCounter; GOMAXPROCS; GPU; GenStage; Go errgroup; Hoare Logic; Iterator; JVM HotSwap; Kotlin coroutineScope; Lazy Evaluation; Lightweight; Load Balancing; Lock Ordering; M:N Scheduling; MapReduce; Memory Management; Mnesia; Node.js; Non-blocking I/O; ORSet; Operator; Preemption; Project Reactor; Promise; Python Generator; RPC; Reactor Pattern; Reduction Count; RxJava; SLA; Scheme; Shift/Reset; Signal; Sink; Source; Spark; Thread Safety; Thread-local Storage; Timeout vs Deadline; Timer Heap; Trap Exit; Virtual Thread; Web API; Yield; Zero-downtime Deployment; code_change/3; libuv.

## Ghi nguồn tham khảo

- Tài liệu trong vault: [[Phân tích Alan Kay - OOP, Actor Model, CSP]] (Lớp 2, có nguồn gốc ở `_source/`).

## Related

* * [[MOC - Thiết kế phần mềm và Lập trình hướng đối tượng]] — hướng đối tượng và dòng tư tưởng Alan Kay, nguồn gốc của mô hình gửi thông điệp.
* * [[MOC - Hệ điều hành và Hiệu năng hệ thống]] — scheduler, bộ đệm vòng và kiểm soát luồng ở tầng hệ điều hành và mạng.
* * [[MOC - Cơ sở dữ liệu và Hệ phân tán]] — đồng thuận phân tán, Event Sourcing và chịu lỗi giữa các nút.
* * [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
