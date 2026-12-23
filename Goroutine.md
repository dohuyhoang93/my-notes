---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222173000'
name: Goroutine
skos:prefLabel: Goroutine
skos:altLabel:
- Go routine
- Green thread
- User-space thread
skos:definition: 'Đơn vị thực thi nhẹ (lightweight thread) do **Go runtime** quản
  lý (M:N scheduling), stack động (bắt đầu ~2KB, co giãn), chi phí spawn ~microsecond.
  Khác thread OS (1:1, stack cố định ~1-8MB): goroutine được multiple x nhiều so với
  thread OS, context switch nhanh, không cần kernel. Là hiện thực thực tế của **CSP
  process** trong Go.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Concurrency]]'
- '[[CSP (Communicating Sequential Processes)]]'
skos:narrower:
- '[[Channel (Go)]]'
- '[[Context (Go)]]'
- '[[Select Statement]]'
- '[[Scheduler (Go)]]'
- '[[Go Runtime]]'
skos.related:
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Channel (Go)]]'
- '[[Select Statement]]'
- '[[Go Runtime]]'
- '[[Scheduler (Go)]]'
- '[[Actor Model]]'
- '[[Message Passing]]'
- '[[Thread]]'
- '[[Coroutine]]'
- '[[Context (Go)]]'
dateCreated: '2026-12-22T17:30:00+07:00'
dateModified: '2026-12-22T17:30:00+07:00'
inLanguage: vi
keywords:
- goroutine
- go
- green-thread
- m-n-scheduling
- stack
- context-switch
- csp
- concurrency
tags:
- goroutine
- go
- green-thread
- m-n-scheduling
- stack
- context-switch
- csp
- concurrency
creativeWorkStatus: growing
---



# Goroutine

## Định nghĩa cốt lõi (Definition)

**Goroutine** là đơn vị thực thi song song nhẹ trong **Go (Golang)**, do **Go runtime** quản lý theo mô hình **M:N scheduling** (M goroutine lên N thread OS). Đặc trưng:

- **Stack động:** Bắt đầu ~2KB, co giãn theo nhu cầu (split/stack copying).
- **Chi phí spawn:** ~microsecond, bộ nhớ~O(1) KB — có thể chạy **hàng triệu** goroutine cùng lúc.
- **Context switch:** Chỉ user-space (runtime), không trap kernel — nhanh ~100-200ns.
- **Preemption:** Go 1.14+ async preemption (signal-based) tránh starvation.
- **Hiện thực CSP:** Goroutine = **Process** trong CSP; Channel = **Channel** trong CSP.

## Trực giác & ẩn dụ

**Văn phòng chia sẻ bàn (hot-desking):** Thread OS = bàn cố định (đắt, hạn chế). Goroutine = nhân viên đến làm việc, chỉ chiếm bàn khi đang active, xong việc rời bàn cho người khác. Runtime = quản lý văn phòng phân bổ bàn động.

## Giải trừu tượng: 4 tầng

### Tầng 1 — Cấu trúc bộ nhớ: Stack phân đoạn (Segmented Stack) → Contiguous Stack (Go 1.3+)
```
Go ≤1.2: Segmented stack (linked list small blocks) → overhead function call
Go 1.3+: Contiguous stack (copy when grow) → nhanh hơn, cache-friendly
```
- Stack copy: runtime cấp vùng lớn hơn, copy data, fix con trỏ (pointer adjustment).
- Escape analysis quyết định biến alloc stack hay heap.

### Tầng 2 — Scheduler: M:N Work-Stealing
```
P (Processor) = logical CPU (GOMAXPROCS)
M (Machine) = OS thread
G (Goroutine) = unit of work

Scheduler: M x P, mỗi P có run queue (local) + global queue
Work-stealing: P idle → steal G từ P khác hoặc global queue
```
- **Handoff:** System call → M block → P detach → runtime gán M mới cho P.
- **Spinning M:** Tìm việc làm cho P idle (steal từ global/network poller).

### Tầng 3 — Đồng bộ: Channel + Select + Sync Primitives
```go
// Channel = CSP rendezvous/buffered
ch := make(chan int)
go func() { ch <- 1 }()
<-ch

// Select = CSP external choice
select {
case v := <-ch1: ...
case ch2 <- v: ...
case <-time.After(1*time.Second): ...
}

// Sync primitives (khi channel không phù hợp)
sync.Mutex, sync.RWMutex, sync.WaitGroup, sync.Once
sync/atomic (CAS, Load, Store)
```
- **Channel** cho giao tiếp CSP style.
- **Mutex/Atomic** cho shared memory (low-level, high-contention).

### Tầng 4 — Quản trị vòng đời: Context & Cancellation
```go
ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
defer cancel()
go func() {
    select {
    case <-ctx.Done(): return  // cancellation signal
    case result := <-doWork(): ...
    }
}()
```
- **Context** = cancellation signal + deadline + request-scoped values.
- **Propagation:** Cha cancel → con tự động cancel (tree-structured cancellation).

## Ví dụ dẫn chứng: Fan-out/Fan-in Pipeline

```go
func producer() <-chan int {
    out := make(chan int)
    go func() {
        defer close(out)
        for i := 0; i < 100; i++ { out <- i }
    }()
    return out
}

func worker(in <-chan int) <-chan int {
    out := make(chan int)
    go func() {
        defer close(out)
        for v := range in { out <- v * v }
    }()
    return out
}

func main() {
    in := producer()
    // Fan-out: 4 worker
    workers := make([]<-chan int, 4)
    for i := 0; i < 4; i++ { workers[i] = worker(in) }
    // Fan-in: merge
    merged := merge(workers...)
    for v := range merged { fmt.Println(v) }
}
```

## So sánh & phân biệt

| Tiêu chí | Goroutine (Go) | Thread OS (pthread) | Erlang Process | Green Thread (JVM Loom) |
|---|---|---|---|---|
| **Mapping** | M:N (runtime) | 1:1 (kernel) | M:N (BEAM) | M:N (JVM) |
| **Stack** | Động ~2KB+ | Cố định ~1-8MB | Động ~300B+ | Động |
| **Spawn cost** | ~μs, ~KB | ~ms, ~MB | ~μs, ~KB | ~μs |
| **Context switch** | User-space ~100ns | Kernel ~μs | User-space | User-space |
| **Preemption** | Async (signal) | Kernel time-slice | Reduction counting | Async (yield points) |
| **Shared memory** | Có (pointer, mutex) | Có | Không (share-nothing) | Có |
| **Cancellation** | Context.Context | pthread_cancel (khó) | Exit signal | Structured concurrency |

## Ứng dụng trong vault & thực tế

- **Trong vault:** related `CSP`, `Channel (Go)`, `Select Statement`, `Go Runtime`, `Scheduler`, `Actor Model`, `Thread`, `Coroutine`, `Context (Go)`, `Phân tích Alan Kay...`.
- **Thực tế:** Web server (net/http), Microservices, CLI tools, Data pipeline, Kubernetes (client-go), etcd, Prometheus, CockroachDB, TiKV.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Spawn quá nhiều goroutine không giới hạn.** Mỗi G ~2KB stack + overhead → 1M G ≈ 2GB+ RAM. Luôn dùng **semaphore/pool** (`chan struct{}`) giới hạn concurrency.
- **Quên `context` cho cancellation.** Goroutine không thể bị kill từ ngoài — phải tự check `ctx.Done()`. Không check → leak.
- **Dùng channel cho mọi thứ.** Mutex/atomic nhanh hơn cho critical section ngắn, low-contention. Channel có overhead allocation + copy.
- **Goroutine leak:** Quên `done` channel, quên close channel, select không có default/timeout, context không cancel.
- **Câu hỏi tự kiểm:** (1) Concurrency limit có set không? (2) Mọi goroutine có check context không? (3) Channel có close đúng không? (4) Có race condition trên shared memory không (`go test -race`)?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[CSP (Communicating Sequential Processes)]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[CSP (Communicating Sequential Processes)]]
  - [[Channel (Go)]]
  - [[Select Statement]]
  - [[Go Runtime]]
  - [[Scheduler (Go)]]
  - [[Actor Model]]
  - [[Message Passing]]
  - [[Thread]]
  - [[Coroutine]]
  - [[Context (Go)]]

## Liên kết trong vault

- [[CSP (Communicating Sequential Processes)]]
- [[Channel (Go)]]
- [[Select Statement]]
- [[Actor Model]]
- [[Message Passing]]
- [[Concurrency]]
- [[Thread]]
- [[Context (Go)]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Go Runtime Source: `src/runtime/proc.go`, `src/runtime/stack.go`.
- Dmitry Vyukov, *Scalable Go Scheduler Design* (2012).
- Go Blog: *Concurrency is not Parallelism* (Rob Pike), *Go Scheduler* (Kavya Joshi).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
