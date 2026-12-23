---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222194000'
name: Channel (Go)
skos:prefLabel: Channel (Go)
skos:altLabel:
- Go channel
- Kênh Go
- CSP channel
skos:definition: Kênh giao tiếp first-class trong **Go (Golang)** — hiện thực của
  **CSP channel**. Có kiểu dữ liệu (`chan T`), hỗ trợ **unbuffered (rendezvous)**
  và **buffered (async)**. Gửi (`ch <- val`) và nhận (`<-ch`) là blocking cho đến
  khi có đối tác (unbuffered) hoặc buffer có chỗ/đủ dữ liệu (buffered). `close(ch)`
  báo hiệu kết thúc. `select` cho multiple channel operations. Là核心 đồng bộ của Go.
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
skos.narrower: []
skos.related:
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Select Statement]]'
- '[[Backpressure]]'
- '[[Bounded Buffer]]'
- '[[Concurrency]]'
- '[[Message Passing]]'
- '[[Actor Model]]'
dateCreated: '2026-12-22T19:40:00+07:00'
dateModified: '2026-12-22T19:40:00+07:00'
inLanguage: vi
keywords:
- go-channel
- csp
- goroutine
- rendezvous
- buffered-channel
- select
- close
- backpressure
tags:
- go-channel
- csp
- goroutine
- rendezvous
- buffered-channel
- select
- close
- backpressure
creativeWorkStatus: growing
---



# Channel (Go)

## Định nghĩa cốt lõi (Definition)

**Channel (Go)** là **kênh giao tiếp first-class** trong ngôn ngữ **Go (Golang)** — hiện thực trực tiếp của **CSP channel** (Hoare). Channel có **kiểu dữ liệu** (`chan T`), là giá trị có thể gán cho biến, truyền cho hàm, trả về từ hàm.

Hai chế độ:
- **Unbuffered:** `make(chan T)` — **rendezvous (đồng bộ)**: gửi block cho đến khi có receiver, receive block cho đến khi có sender.
- **Buffered:** `make(chan T, N)` — **async**: gửi block khi buffer full (N phần tử), receive block khi buffer empty.

## Trực giác & ẩn dụ

**Ống dẫn (pipe):** Unbuffered = ống không chứa nước, nước chảy từ A đến B chỉ khi A đổ và B hứng cùng lúc. Buffered = bình chứa nước dung tích N — A đổ vào bình, B lấy từ bình; đầy thì A chờ, rỗng thì B chờ.

## Giải trừu tượng: 4 tính năng cốt lõi

### 1. Rendezvous (Unbuffered) — Đồng bộ tuyệt đối
```go
ch := make(chan int)  // unbuffered
go func() { ch <- 42 }()  // sender block
val := <-ch  // receiver unblock sender, val = 42
```
- **Zero-copy semantics:** Giá trị được copy từ sender stack → receiver stack (trừ pointer/interface).
- **Backpressure tự nhiên:** Sender không thể chạy nhanh hơn receiver.
- **Handoff:** Context switch trực tiếp giữa 2 goroutine (no buffer allocation).

### 2. Buffered Channel — Async có giới hạn
```go
ch := make(chan int, 100)  // capacity = 100
go func() {
    for i := 0; i < 1000; i++ { ch <- i }  // block khi full
}()
for i := 0; i < 1000; i++ { <-ch }  // block khi empty
```
- **Burst tolerance:** Cho phép producer burst ≤ capacity trước khi block.
- **Backpressure:** Khi full → producer block; khi empty → consumer block.
- **Capacity selection:** Trade-off throughput vs memory vs latency.

### 3. Close & Range — Kết thúc stream
```go
ch := make(chan int)
go func() {
    defer close(ch)  // Bắt buộc close từ sender side
    for i := 0; i < 10; i++ { ch <- i }
}()
for v := range ch {  // Tự dừng khi ch closed && empty
    fmt.Println(v)
}
```
- **Close chỉ từ sender** — close từ receiver → panic.
- **Range trên channel:** Lặp cho đến khi `closed && empty`.
- **Receive từ closed channel:** Trả về zero value + `ok=false` (`v, ok := <-ch`).

### 4. Select — Multiple Channel Operations
```go
select {
case v := <-ch1:
    fmt.Println("from ch1:", v)
case ch2 <- val:
    fmt.Println("sent to ch2")
case <-time.After(5 * time.Second):
    fmt.Println("timeout")
case <-ctx.Done():
    return ctx.Err()  // cancellation
default:
    // non-blocking fallback
}
```
- **Non-deterministic choice:** Chọn ngẫu nhiên trong các case ready.
- **Fair selection:** Go 1.14+ có pseudo-random fair selection.
- **Default case:** Làm cho select non-blocking (polling).

## So sánh: Channel vs Mailbox (Actor) vs Shared Memory

| Tiêu chí | Channel (Go/CSP) | Mailbox (Actor) | Shared Memory + Lock |
|---|---|---|---|
| **Ownership** | First-class, độc lập | Thuộc receiver | Biến toàn cục |
| **Addressing** | Biến channel | PID / ActorRef | Địa chỉ bộ nhớ |
| **Buffer** | Explicit (unbuffered/buffered) | Thường unbounded | N/A |
| **Sync** | Rendezvous (default) | Async (default) | Lock/Atomic |
| **Multiple receivers** | Có (multiple goroutine đọc cùng channel) | Không (1 actor = 1 mailbox) | Có (cần lock) |
| **Close/Terminate** | `close(ch)` explícit | Process exit | Manual |
| **Select/Multiplex** | Native (`select`) | `receive` với pattern | `select`/`poll`/`epoll` |

## Ví dụ dẫn chứng: Pipeline Pattern

```go
// Stage 1: Generator
func gen(nums ...int) <-chan int {
    out := make(chan int)
    go func() {
        defer close(out)
        for _, n := range nums { out <- n }
    }()
    return out
}

// Stage 2: Processor (Fan-out)
func sq(in <-chan int) <-chan int {
    out := make(chan int)
    go func() {
        defer close(out)
        for n := range in { out <- n * n }
    }()
    return out
}

// Stage 3: Merger (Fan-in)
func merge(cs ...<-chan int) <-chan int {
    out := make(chan int)
    var wg sync.WaitGroup
    wg.Add(len(cs))
    for _, c := range cs {
        go func(c <-chan int) {
            defer wg.Done()
            for v := range c { out <- v }
        }(c)
    }
    go func() { wg.Wait(); close(out) }()
    return out
}

func main() {
    in := gen(1, 2, 3, 4, 5)
    // Fan-out: 2 worker
    c1 := sq(in)
    c2 := sq(in)
    // Fan-in: merge
    for v := range merge(c1, c2) { fmt.Println(v) }
}
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `CSP`, `Goroutine`, `Select Statement`, `Backpressure`, `Bounded Buffer`, `Concurrency`, `Message Passing`, `Actor Model`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Go standard library:** `net/http` (request/response), `database/sql` (connection pool), `crypto/tls`.
  - **Kubernetes:** Client-go informer, workqueue, controller-runtime.
  - **etcd/Consul:** Raft message passing, lease keepalive.
  - **Microservices:** gRPC stream, message queue client.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Channel = giải pháp cho mọi concurrency.** Mutex/atomic nhanh hơn cho critical section ngắn, low-contention. Channel có overhead allocation + copy + context switch.
- **Quên `close(channel)`.** Range trên channel chỉ dừng khi `closed && empty`. Quên close → deadlock consumer (leak goroutine).
- **Deadlock cycle:** A đợi B, B đợi A qua unbuffered channel. Go detect tại runtime: `fatal error: all goroutines are asleep - deadlock!`.
- **Pass pointer qua channel = vi phạm share-nothing.** Convention: **pass value, not pointer**. Nếu phải pass pointer → dùng `sync/atomic` hoặc document rõ ownership transfer.
- **Câu hỏi tự kiểm:** (1) Channel này cần buffered không? Capacity bao nhiêu? (2) Có close đúng chỗ (sender side) không? (3) Select có cover timeout/cancel/default không? (4) Có goroutine leak do channel không close không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[CSP (Communicating Sequential Processes)]], [[Goroutine]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[CSP (Communicating Sequential Processes)]]
  - [[Goroutine]]
  - [[Select Statement]]
  - [[Backpressure]]
  - [[Bounded Buffer]]
  - [[Concurrency]]
  - [[Message Passing]]
  - [[Actor Model]]

## Liên kết trong vault

- [[CSP (Communicating Sequential Processes)]]
- [[Goroutine]]
- [[Select Statement]]
- [[Backpressure]]
- [[Bounded Buffer]]
- [[Concurrency]]
- [[Message Passing]]
- [[Actor Model]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Go Language Specification: Channel Types.
- Rob Pike, *Concurrency is not Parallelism* (2012).
- Go Blog: *Go Concurrency Patterns* (Sameer Ajmani).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
