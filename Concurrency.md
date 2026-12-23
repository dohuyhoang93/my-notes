---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222184000'
name: Concurrency
skos:prefLabel: Concurrency
skos:altLabel:
- Tính đồng thời
- Đồng thời
- Concurrent computing
skos:definition: Khả năng của hệ thống xử lý **nhiều tác vụ (task) trong khoảng thời
  gian chồng chéo** — không nhất thiết cùng lúc (đó là parallelism), mà là xoay phiên
  quản lý trạng thái nhiều luồng điều khiển. Concurrency là về **cấu trúc chương trình**
  (composition of independently executing processes), parallelism là về **thực thi
  phần cứng** (simultaneous execution).
skos:inScheme: Computer Science
skos:broader: []
skos.narrower:
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Thread]]'
- '[[Coroutine]]'
- '[[Async/Await]]'
- '[[Event Loop]]'
skos.related:
- '[[Parallelism]]'
- '[[Message Passing]]'
- '[[Shared Memory]]'
- '[[Scheduler]]'
- '[[Race Condition]]'
- '[[Deadlock]]'
- '[[Backpressure]]'
- '[[Supervision Tree]]'
dateCreated: '2026-12-22T18:40:00+07:00'
dateModified: '2026-12-22T18:40:00+07:00'
inLanguage: vi
keywords:
- concurrency
- parallelism
- thread
- process
- actor
- csp
- goroutine
- async
- scheduler
tags:
- concurrency
- parallelism
- thread
- process
- actor
- csp
- goroutine
- async
- scheduler
creativeWorkStatus: growing
skos:narrower:
- '[[Actor Model]]'
- '[[Akka]]'
- '[[Context (Go)]]'
- '[[Coroutine]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Erlang]]'
- '[[Goroutine]]'
- '[[Message Passing]]'
- '[[Process (Erlang)]]'
- '[[Reactive Streams]]'
- '[[Scheduler (BEAM)]]'
- '[[Select Statement]]'
- '[[Share-nothing Architecture]]'
- '[[Thread]]'
- '[[Backpressure]]'
- '[[ReactiveX]]'
- '[[Async-Await]]'
- '[[Event Loop]]'
- '[[Parallelism]]'
- '[[Scheduler]]'
- '[[Shared Memory]]'
- '[[Work Stealing]]'
- '[[Cancellation]]'
- '[[Future-Promise]]'
- '[[Network Programming]]'
- '[[Structured Concurrency]]'
- '[[Task]]'
- '[[Continuation]]'
- '[[Deadline]]'
- '[[Deadlock]]'
- '[[Generator]]'
- '[[Go Runtime]]'
- '[[Green Thread]]'
- '[[HTTP Server]]'
- '[[Race Condition]]'
- '[[stop_token]]'
---



# Concurrency (Tính đồng thời)

## Định nghĩa cốt lõi (Definition)

**Concurrency** (Tính đồng thời) là khả năng của hệ thống **quản lý nhiều tác vụ (task) trong khoảng thời gian chồng chéo** — không nhất thiết chạy cùng một lúc (đó là **parallelism**), mà là **xen kẽ (interleave)** hoặc **xu ly tuần tự theo thứ tự ưu tiên**.

> **Concurrency is about dealing with lots of things at once. Parallelism is about doing lots of things at once.** — Rob Pike

- **Concurrency** = cấu trúc chương trình: composition of independently executing processes.
- **Parallelism** = thực thi phần cứng: simultaneous execution on multiple cores.

## Trực giác & ẩn dụ

**Đầu bếp một người (Concurrency) vs Nhiều đầu bếp (Parallelism):**
- **Concurrency:** Một đầu bếp nấu nhiều món: đảo cháo, chờ nước sôi, thái rau, quay lại đảo cháo... — **một người, nhiều task xen kẽ**.
- **Parallelism:** Nhiều đầu bếp, mỗi người nấu một món cùng lúc — **nhiều người, nhiều task cùng lúc**.

## Giải trừu tượng: 4 mô hình chính

### 1. Shared Memory + Locks (Traditional Threads)
```
Thread A: lock(mutex); x++; unlock(mutex);
Thread B: lock(mutex); x++; unlock(mutex);
```
- **State:** Shared heap.
- **Sync:** Mutex, semaphore, condition variable, atomic.
- **Vấn đề:** Race condition, deadlock, lock contention, priority inversion.
- **Ví dụ:** C++ `std::thread`, Java `Thread`, Python `threading`, Rust `std::thread` + `Mutex`.

### 2. Message Passing — Actor Model (Erlang, Akka)
```
Actor A ───[msg]──→ Mailbox ──[dequeue]──→ Actor B
```
- **State:** Private per actor (share-nothing).
- **Sync:** Async message passing, mailbox queue.
- **Fault tolerance:** Supervision tree, let it crash.
- **Ví dụ:** Erlang/Elixir, Akka, Orleans, Pulsar Functions.

### 3. CSP — Channel + Process (Go, Hoare CSP)
```
goroutine A ───[ch <- val]── rendezvous ──[<-ch]──→ goroutine B
```
- **State:** Private per goroutine (convention: don't share).
- **Sync:** Channel (rendezvous unbuffered / buffered async).
- **Composition:** `select` cho multiple channel operations.
- **Ví dụ:** Go (goroutine + channel), Clojure core.async, Rust crossbeam.

### 4. Async/Await + Event Loop (JavaScript, Python asyncio, Rust async)
```
async fn main() {
    let a = task1();
    let b = task2();
    join!(a, b).await;  // run concurrently on single thread
}
```
- **State:** Stackless coroutine (state machine).
- **Sync:** Future/Promise, `await` yield control to event loop.
- **Single-threaded concurrency** (no data race by default).
- **Ví dụ:** JavaScript/Node.js, Python `asyncio`, Rust `tokio`/`async-std`, C# `async/await`.

## So sánh 4 mô hình

| Tiêu chí | Shared Memory + Lock | Actor Model | CSP (Go) | Async/Await |
|---|---|---|---|---|
| **State sharing** | Mặc định chia sẻ | Không (share-nothing) | Convention không chia sẻ | Single-threaded (không race) |
| **Đồng bộ** | Lock/Mutex/Atomic | Mailbox (async) | Channel (sync/async) | Future/Promise |
| **Race condition** | Dễ gặp | Không (per actor) | Có thể (nếu share pointer) | Không (single thread) |
| **Deadlock** | Lock cycle | Mailbox cycle (hiếm) | Channel cycle | Task cycle |
| **Parallelism** | Native (multi-thread) | Native (multi-process) | Native (M:N scheduler) | Cần multi-thread runtime |
| **Fault isolation** | Thấp (shared heap) | Cao (process crash) | Trung bình (goroutine panic) | Cao (task crash) |
| **Học tập** | Khó (subtle bugs) | Trung bình | Dễ (explicit channel) | Dễ (linear code) |

## Ví dụ dẫn chứng: Cùng một bài toán — Web Server

```go
// 1. Go (CSP) - goroutine per request
func handleRequest(w http.ResponseWriter, r *http.Request) {
    // Mỗi request = 1 goroutine, channel cho DB connection pool
    result := queryDB(r.URL.Query())
    w.Write(result)
}
// 10k request = 10k goroutine (nhẹ), M:N scheduler
```

```erlang
% 2. Erlang (Actor) - process per request
handle_request(Req) ->
    Result = query_db(Req),
    {ok, Result}.
% 100k request = 100k process (rất nhẹ), BEAM scheduler
```

```python
# 3. Python asyncio (Async/Await) - single thread event loop
async def handle_request(request):
    result = await query_db(request.query)
    return web.Response(body=result)
# 10k request = 10k task trên 1 thread, yield khi await I/O
```

```java
// 4. Java Thread Pool (Shared Memory) - fixed thread pool
ExecutorService pool = Executors.newFixedThreadPool(100);
pool.submit(() -> {
    Result result = queryDB(request);
    response.write(result);
});
// 10k request = queue vào 100 thread, lock cho DB pool
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** khái niệm cha cho `Actor Model`, `CSP`, `Goroutine`, `Thread`, `Coroutine`, `Async/Await`, `Event Loop`; related `Parallelism`, `Message Passing`, `Shared Memory`, `Scheduler`, `Race Condition`, `Deadlock`, `Backpressure`, `Supervision Tree`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **High-throughput servers:** Go (goroutine), Erlang (process), Java (virtual thread Loom), Rust (tokio).
  - **GUI/Event-driven:** JavaScript event loop, Qt signal/slot, React fiber.
  - **Data processing:** Spark (task parallelism), Flink (event-driven), MapReduce.
  - **OS:** Process/thread scheduling, interrupt handling.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm Concurrency = Parallelism.** Concurrency = cấu trúc (deal with many), Parallelism = thực thi (do many). Có thể concurrency không parallel (single-thread event loop), parallel không concurrency (SIMD).
- **Thread nhiều = nhanh hơn.** Thread có overhead (stack, context switch, cache miss). Go goroutine / Erlang process nhẹ hơn 10-100x.
- **Lock = giải pháp cho mọi shared state.** Lock gây deadlock, contention, priority inversion. Ưu tiên message passing, immutable data, lock-free, hoặc single-threaded async.
- **Async/Await = ma thuật cho I/O bound.** CPU-bound task trong async loop sẽ block toàn bộ event loop → cần `run_in_executor` / `spawn_blocking`.
- **Câu hỏi tự kiểm:** (1) Task này I/O-bound hay CPU-bound? (2) Có cần parallelism thực sự không? (3) State có thể chia sẻ không? (4) Mô hình nào phù hợp nhất với ngôn ngữ/runtime?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** —
* **Khái niệm hẹp hơn (Narrower):**
  - [[Actor Model]]
  - [[CSP (Communicating Sequential Processes)]]
  - [[Goroutine]]
  - [[Thread]]
  - [[Coroutine]]
  - [[Async/Await]]
  - [[Event Loop]]
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Parallelism]]
  - [[Message Passing]]
  - [[Shared Memory]]
  - [[Scheduler]]
  - [[Race Condition]]
  - [[Deadlock]]
  - [[Backpressure]]
  - [[Supervision Tree]]

## Liên kết trong vault

- [[Actor Model]]
- [[CSP (Communicating Sequential Processes)]]
- [[Goroutine]]
- [[Thread]]
- [[Coroutine]]
- [[Async/Await]]
- [[Event Loop]]
- [[Parallelism]]
- [[Message Passing]]
- [[Shared Memory]]
- [[Scheduler]]
- [[Race Condition]]
- [[Deadlock]]
- [[Backpressure]]
- [[Supervision Tree]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Rob Pike, *Concurrency is not Parallelism* (2012), Go blog.
- C.A.R. Hoare, *Communicating Sequential Processes* (1985).
- Joe Armstrong, *Programming Erlang* (2013).
- Go Runtime Scheduler Design (Dmitry Vyukov).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
