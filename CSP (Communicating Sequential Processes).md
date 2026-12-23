---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222172000'
name: CSP (Communicating Sequential Processes)
skos:prefLabel: CSP (Communicating Sequential Processes)
skos:altLabel:
- Communicating Sequential Processes
- CSP
- Hoare CSP
skos:definition: 'Mô hình hình thức cho tính toán đồng thời (C.A.R. Hoare, 1978) dựa
  trên **process** (tiến trình tuần tự) giao tiếp qua **channel** (kênh) **đồng bộ**
  (rendezvous) hoặc **bất đồng bộ** (buffered). Khác Actor Model: CSP nhấn mạnh **cấu
  trúc kênh** (channel topology) và **composition** của process, không phải địa chỉ
  process. Go (goroutine + channel) là triển khai phổ biến nhất.'
skos:inScheme: Computer Science
skos:broader:
- '[[Concurrency]]'
- '[[Message Passing]]'
skos:narrower:
- '[[Channel (Go)]]'
- '[[Goroutine]]'
- '[[Select Statement]]'
- '[[Backpressure]]'
- '[[Bounded Buffer]]'
skos:related:
- '[[Goroutine]]'
- '[[Channel (Go)]]'
- '[[Select Statement]]'
- '[[Actor Model]]'
- '[[Message Passing]]'
- '[[Concurrency]]'
- '[[Hoare Logic]]'
- '[[Deadlock]]'
- '[[Race Condition]]'
- '[[Smalltalk]]'
- '[[Alan Kay]]'
dateCreated: '2026-12-22T17:20:00+07:00'
dateModified: '2026-12-22T17:20:00+07:00'
inLanguage: vi
keywords:
- csp
- hoare
- communicating-sequential-processes
- channel
- rendezvous
- select
- deadlock
- go
- goroutine
tags:
- csp
- hoare
- communicating-sequential-processes
- channel
- rendezvous
- select
- deadlock
- go
- goroutine
creativeWorkStatus: growing
---



# CSP (Communicating Sequential Processes)

## Định nghĩa cốt lõi (Definition)

**Communicating Sequential Processes (CSP)** là mô hình hình thức cho tính toán đồng thời do **C.A.R. Hoare** giới thiệu (1978). Ý tưởng trung tâm:

- **Process** = một luồng điều khiển tuần tự (sequential thread of control).
- **Channel** = kênh giao tiếp **first-class**, có tên, có kiểu dữ liệu.
- **Giao tiếp** = **rendezvous (đồng bộ)**: gửi và nhận **cùng lúc** (blocking cho đến khi cả hai sẵn sàng). Có thể mở rộng thành **buffered channel** (async).
- **Composition:** Process lớn = composition của process nhỏ qua `||` (parallel), `[]` (choice), `;` (sequence).
- **Không có địa chỉ process** — process không biết ai đang ở đầu kia channel; chỉ biết channel.

**Triết lý:** *"Processes communicate by passing messages through channels, not by sharing memory."*

## Trực giác & ẩn dụ

**Dây điện thoại:** Process = người nói. Channel = dây điện thoại. Nói (send) và nghe (receive) phải **cùng lúc** — nếu một bên chưa sẵn sàng, bên kia chờ (block). Không có "hộp thư" (mailbox) — message không tồn tại độc lập với việc trao đổi.

**Khác Actor:** Actor có mailbox (hộp thư), địa chỉ (PID), message tồn tại độc lập. CSP: channel là điểm gặp gỡ (rendezvous), không địa chỉ process.

## Giải trừu tượng: 4 tầng

### Tầng 1 — Process & Channel
```go
// Go: process = goroutine, channel = chan T
ch := make(chan int)  // unbuffered = rendezvous
go func() { ch <- 42 }()  // send (block cho đến khi có receiver)
val := <-ch  // receive (block cho đến khi có sender)
```
- **Unbuffered channel** = rendezvous (đồng bộ tuyệt đối).
- **Buffered channel** `make(chan int, 10)` = async (giống mailbox nhỏ).

### Tầng 2 — Select: Non-deterministic Choice
```go
select {
case msg := <-ch1:
    // xử lý msg từ ch1
case ch2 <- val:
    // gửi val vào ch2 khi ready
case <-time.After(timeout):
    // timeout
default:
    // non-blocking fallback
}
```
- `select` = **external choice** (`[]` trong CSP) — chờ nhiều channel cùng lúc, chọn một case ready.
- Cho phép: multiplexing, timeout, default (non-blocking), cancellation (`context.Done()`).

### Tầng 3 — Composition & Topology
```go
// Pipeline: generator → processor → consumer
func generator() <-chan int { ch := make(chan int); go func() { for i := 0; i < 10; i++ { ch <- i }; close(ch) }(); return ch }
func processor(in <-chan int) <-chan int { out := make(chan int); go func() { for v := range in { out <- v * 2 }; close(out) }(); return out }
```
- **Pipeline, Fan-in, Fan-out, Worker pool** — đều là composition của channel + goroutine.
- **Channel direction** (`<-chan`, `chan<-`) = static checking topology.

### Tầng 4 — Verification & Deadlock
- **CSP gốc (Hoare):** có logic chứng minh (CSP logic) cho **deadlock freedom**, **liveness**, **refinement** (process spec → implementation).
- **Go:** không có verification tự động; deadlock common bug (ví dụ: cycle channel wait, missing close, select default quên).
- **Tools:** `go test -race`, `go vet`, `pprof`, model checking (SPIN, FDR cho CSP formal).

## Ví dụ dẫn chứng: Worker Pool (Go/CSP)

```go
func worker(id int, jobs <-chan int, results chan<- int) {
    for j := range jobs {
        results <- process(j)  // send result
    }
}

func main() {
    jobs := make(chan int, 100)
    results := make(chan int, 100)
    
    // Fan-out: 3 worker
    for w := 1; w <= 3; w++ {
        go worker(w, jobs, results)
    }
    
    // Feed jobs
    for j := 1; j <= 9; j++ { jobs <- j }
    close(jobs)
    
    // Fan-in: collect results
    for a := 1; a <= 9; a++ { fmt.Println(<-results) }
}
```

## So sánh & phân biệt

| Tiêu chí | CSP (Hoare/Go) | Actor Model (Erlang/Akka) | Smalltalk (Kay) | Thread + Lock |
|---|---|---|---|---|
| **Đơn vị** | Process / Goroutine | Actor | Object | Thread |
| **Giao tiếp** | Channel (rendezvous/buffered) | Mailbox (async) | Message send (sync) | Shared memory |
| **Địa chỉ** | Không (channel first-class) | PID / ActorRef | Object reference | Con trỏ/biến chung |
| **Đồng bộ** | Mặc định sync (rendezvous) | Mặc định async | Sync (send-and-wait) | Manual |
| **Chia sẻ state** | Không khuyến khích (có thể qua pointer) | Không (share-nothing) | Có thể | Có (mặc định) |
| **Phân tán** | Không native (cần netchan) | Native (location transparency) | Phụ thuộc triển khai | Rất khó |
| **Chịu lỗi** | panic/recover + context | Supervision tree (let it crash) | Exception | Manual |
| **Verification** | CSP logic (FDR, SPIN) | Không hình thức | Không | Không |

## Ứng dụng trong vault & thực tế

- **Trong vault:** related `Goroutine`, `Channel (Go)`, `Select Statement`, `Actor Model`, `Message Passing`, `Concurrency`, `Deadlock`, `Race Condition`, `Phân tích Alan Kay...`.
- **Thực tế:** Go (goroutine + channel), Rust (crossbeam, tokio::sync::mpsc — CSP style), Clojure (core.async), Occam-π, XC (XMOS), VeriFast, SPIN model checker.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm Channel = Mailbox.** Unbuffered channel = rendezvous (đồng bộ), không lưu message. Buffered channel ≈ mailbox nhỏ. Actor mailbox = unbounded (thường), async.
- **Quên `close(channel)`.** Range trên channel chỉ dừng khi channel **closed**. Quên close → deadlock consumer.
- **Deadlock cycle:** A chờ B, B chờ A qua channel unbuffered. Go detect một số tại runtime (`fatal error: all goroutines are asleep - deadlock!`), nhưng không catch hết.
- **Dùng channel cho mọi thứ.** Go khuyến khích *"Do not communicate by sharing memory; share memory by communicating"* — nhưng mutex/atomic vẫn hợp lý cho state đơn giản, high-contention.
- **Câu hỏi tự kiểm:** (1) Channel này có cần buffered không? (2) Có close đúng chỗ không? (3) Select có cover hết case (kể cả timeout/cancel) không? (4) Topology channel có tạo cycle deadlock không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Message Passing]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Goroutine]]
  - [[Channel (Go)]]
  - [[Select Statement]]
  - [[Actor Model]]
  - [[Message Passing]]
  - [[Concurrency]]
  - [[Hoare Logic]]
  - [[Deadlock]]
  - [[Race Condition]]
  - [[Smalltalk]]
  - [[Alan Kay]]

## Liên kết trong vault

- [[Goroutine]]
- [[Channel (Go)]]
- [[Select Statement]]
- [[Actor Model]]
- [[Message Passing]]
- [[Concurrency]]
- [[Deadlock]]
- [[Race Condition]]
- [[Smalltalk]]
- [[Alan Kay]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- C.A.R. Hoare, *Communicating Sequential Processes* (1985), Prentice Hall.
- Rob Pike, *Concurrency is not Parallelism* (2012), Go blog.
- Go Language Specification: https://go.dev/ref/spec
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
