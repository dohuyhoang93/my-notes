---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222202000'
name: Select Statement
skos:prefLabel: Select Statement
skos:altLabel:
- Go select
- Select (Go)
- CSP select
- Multiple channel operations
skos:definition: 'Cấu trúc điều khiển trong **Go** (và **CSP**) cho phép **chờ nhiều
  operation kênh (channel) cùng lúc** và thực thi **một trong các case sẵn sàng (ready)**.
  Cú pháp: `select { case ... case ... default: ... }`. Tính chất: **non-deterministic
  choice** (chọn ngẫu nhiên trong các case ready), **blocking** cho đến khi có case
  ready (trừ `default`), hỗ trợ **timeout**, **cancellation** (`ctx.Done()`). Là core
  của **concurrency composition** trong Go.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Concurrency]]'
skos.narrower: []
skos.related:
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Channel (Go)]]'
- '[[Concurrency]]'
- '[[Backpressure]]'
- '[[Context (Go)]]'
- '[[Timeout]]'
- '[[Race Condition]]'
dateCreated: '2026-12-22T20:20:00+07:00'
dateModified: '2026-12-22T20:20:00+07:00'
inLanguage: vi
keywords:
- select-statement
- go-select
- csp
- goroutine
- channel
- non-deterministic
- timeout
- cancellation
- default-case
tags:
- select-statement
- go-select
- csp
- goroutine
- channel
- non-deterministic
- timeout
- cancellation
- default-case
creativeWorkStatus: growing
---



# Select Statement (Go)

## Định nghĩa cốt lõi (Definition)

**Select Statement** (Câu lệnh `select`) là cấu trúc điều khiển trong **Go** (hiện thực của **CSP external choice `[]`**) cho phép một goroutine **chờ nhiều operation kênh (channel) cùng lúc** và thực thi **một trong các case sẵn sàng (ready)**.

```go
select {
case v := <-ch1:        // Receive từ ch1
    fmt.Println("Received:", v)
case ch2 <- val:        // Send vào ch2
    fmt.Println("Sent:", val)
case <-time.After(5*time.Second):  // Timeout
    fmt.Println("Timeout")
case <-ctx.Done():      // Cancellation
    return ctx.Err()
default:                // Non-blocking fallback
    fmt.Println("No channel ready")
}
```

## Trực giác & ẩn dụ

**Bàn điền thoại (switchboard operator):** Nhiều dây điện话 đến cùng lúc. Telephonist chờ, dây nào rung trước (case ready) → kết nối dây đó. Nếu không dây nào rung (default) → làm việc khác. Không bị kẹt ở một dây.

## Giải trừu tượng: 4 hành vi cốt lõi

### 1. Blocking Choice (Mặc định)
```go
select {
case v := <-ch1:  // Block cho đến khi ch1 có dữ liệu
    ...
case v := <-ch2:  // Block cho đến khi ch2 có dữ liệu
    ...
}
// Chỉ một case chạy. Nếu cả hai ready → chọn ngẫu nhiên (fair).
```
- **Blocking:** Goroutine park tại select cho đến khi ít nhất một case ready.
- **Fair selection:** Go 1.14+ pseudo-random fair choice giữa các case ready (tránh starvation).

### 2. Non-blocking Poll (`default`)
```go
select {
case v := <-ch:
    process(v)
default:
    // Không block, chạy ngay nếu không case nào ready
    doSomethingElse()
}
```
- **Polling:** Kiểm tra channel không block.
- **Use case:** Non-blocking retry, busy-wait avoidance, try-send/try-receive.

### 3. Timeout (`time.After`)
```go
select {
case v := <-ch:
    process(v)
case <-time.After(5 * time.Second):
    log.Error("Timeout waiting for channel")
    return ErrTimeout
}
```
- `time.After(d)` trả về channel closed sau `d` duration.
- **Leak warning:** `time.After` tạo timer mới mỗi lần → nếu select không chọn case này, timer leak cho đến khi fire. Dùng `time.NewTimer` + `timer.Stop()` cho loop.

### 4. Cancellation (`context.Context`)
```go
ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
defer cancel()

select {
case v := <-ch:
    process(v)
case <-ctx.Done():
    return ctx.Err()  // context.DeadlineExceeded hoặc context.Canceled
}
```
- **Structured concurrency:** Cancellation lan qua context tree.
- **Integration:** `http.Request.Context()`, `database/sql` context, `grpc` context.

## So sánh: Select vs Poll/Epoll vs Async/Await vs Actor Receive

| Tiêu chí | Go `select` | `epoll`/`poll` (C) | `async/await` (Rust/JS) | Erlang `receive` |
|---|---|---|---|---|
| **Model** | CSP external choice | Readiness notification | Future/Promise composition | Pattern matching mailbox |
| **Blocking** | Goroutine park | Thread block (epoll_wait) | Task yield | Process block |
| **Multiple channels** | Native (multiple case) | Manual (multiple fd) | `select!` macro / `Future::select` | Single mailbox, multiple pattern |
| **Timeout** | `time.After` case | `timeout` param | `tokio::time::timeout` | `after` clause |
| **Cancellation** | `ctx.Done()` case | Manual flag | `CancellationToken` / `AbortController` | `after` clause / monitor |
| **Fairness** | Pseudo-random (Go 1.14+) | Kernel scheduler | Executor dependent | FIFO per sender |

## Ví dụ dẫn chứng: Fan-in / Fan-out / Pipeline

```go
// Fan-in: Merge multiple channels into one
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

// Worker với timeout + cancellation
func worker(ctx context.Context, jobs <-chan Job, results chan<- Result) {
    for {
        select {
        case job, ok := <-jobs:
            if !ok { return }  // Channel closed
            select {
            case results <- process(job):
            case <-ctx.Done():
                return  // Cancellation propagated
            }
        case <-ctx.Done():
            return
        }
    }
}
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **`time.After` trong loop = leak.** Mỗi lần loop tạo timer mới → nếu case khác được chọn, timer cũ leak cho đến khi fire. Dùng `timer := time.NewTimer(d)` + `timer.Reset(d)` hoặc `timer.Stop()`.
- **`default` case = busy loop.** `default` làm select non-blocking → nếu lặp liên tục mà không sleep → CPU 100%. Thêm `time.Sleep` hoặc dùng blocking select.
- **Channel nil trong select.** `case <-nil:` → **block forever** (nil channel không bao giờ ready). Dùng để disable case động: `var ch chan int = nil; if enabled { ch = realCh }`.
- **Send to closed channel = panic.** `ch <- val` khi `ch` đã closed → panic. Luôn đảm bảo sender close, receiver không close.
- **Câu hỏi tự kiểm:** (1) Có `default` case gây busy loop không? (2) `time.After` có leak trong loop không? (3) Channel nil có được dùng đúng không? (4) Có handle `ctx.Done()` cho cancellation không? (4) Có close channel đúng chỗ (sender side) không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[CSP (Communicating Sequential Processes)]], [[Goroutine]], [[Concurrency]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[CSP (Communicating Sequential Processes)]]
  - [[Goroutine]]
  - [[Channel (Go)]]
  - [[Concurrency]]
  - [[Backpressure]]
  - [[Context (Go)]]
  - [[Timeout]]
  - [[Race Condition]]

## Liên kết trong vault

- [[CSP (Communicating Sequential Processes)]]
- [[Goroutine]]
- [[Channel (Go)]]
- [[Concurrency]]
- [[Backpressure]]
- [[Context (Go)]]
- [[Timeout]]
- [[Race Condition]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Go Language Specification: Select Statements.
- Rob Pike, *Concurrency is not Parallelism* (2012).
- Go Blog: *Go Concurrency Patterns* (Sameer Ajmani).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
