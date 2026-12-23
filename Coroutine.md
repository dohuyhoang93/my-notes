---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222204000'
name: Coroutine
skos:prefLabel: Coroutine
skos:altLabel:
- Hiệp trình
- Stackless coroutine
- Stackful coroutine
- Continuation
skos:definition: 'Đơn vị thực thi **cooperative (hợp tác)** — có thể **tạm dừng (suspend/yield)**
  và **tiếp tục (resume)** tại các điểmyield point. Khác **thread (preemptive)**:
  coroutine **chủ động nhường quyền** CPU, không bị kernel preempt. Hai loại: **Stackful**
  (có stack riêng, có thể yield từ nested function — Lua, Go goroutine, Kotlin, C++20
  coroutine frame) và **Stackless** (state machine, yield chỉ tại coroutine frame
  — Rust async, C# iterator, Python generator).'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Concurrency]]'
skos.narrower:
- '[[Goroutine]]'
- '[[Async/Await]]'
- '[[Generator]]'
skos.related:
- '[[Concurrency]]'
- '[[Thread]]'
- '[[Goroutine]]'
- '[[Async/Await]]'
- '[[Generator]]'
- '[[Continuation]]'
- '[[Green Thread]]'
- '[[Scheduler]]'
- '[[Event Loop]]'
- '[[CSP (Communicating Sequential Processes)]]'
dateCreated: '2026-12-22T20:40:00+07:00'
dateModified: '2026-12-22T20:40:00+07:00'
inLanguage: vi
keywords:
- coroutine
- stackful
- stackless
- yield
- suspend
- resume
- continuation
- async-await
- generator
- cpp20
tags:
- coroutine
- stackful
- stackless
- yield
- suspend
- resume
- continuation
- async-await
- generator
- cpp20
creativeWorkStatus: growing
skos:narrower:
- '[[Async-Await]]'
- '[[Event Loop]]'
- '[[Future-Promise]]'
- '[[Continuation]]'
- '[[Generator]]'
---



# Coroutine (Hiệp trình)

## Định nghĩa cốt lõi (Definition)

**Coroutine (Hiệp trình)** là đơn vị thực thi **cooperative (hợp tác)** — có khả năng **tạm dừng (suspend/yield)** thực thi tại điểm `yield`/`await` và **tiếp tục (resume)** sau đó, **tự nguyện nhường quyền** CPU, **không bị kernel preempt** như thread.

Hai dòng chính:
| Loại | Stack | Yield từ đâu | Ví dụ |
|---|---|---|---|
| **Stackful** | Có stack riêng (có thể grow/shrink) | Bất kỳ nested function nào | Lua coroutine, Go goroutine, Kotlin coroutine, C++20 (stackful via fiber), Erlang process |
| **Stackless** | Không stack riêng (state machine) | Chỉ tại coroutine frame (await point) | Rust `async fn`, C# `yield return` / `async`, Python `generator` / `async def`, C++20 coroutine (stackless) |

## Trực giác & ẩn dụ

**Nấu ăn nhiều món cùng lúc (cooperative):**
- **Thread (preemptive):** Đầu bếp bị ngắt quãng bởi timer — phải rời bàn cắt rau giữa chừng để đun nước.
- **Coroutine (cooperative):** Đầu bếp tự quyết định: "Cắt xong rau → yield → qua đun nước → yield → quay lại cắt rau". Không bị ngắt bất chợt — chỉ nhường chỗ tại điểm `yield`/`await`.

## Giải trừu tượng: 4 khía cạnh

### 1. Stackful Coroutine (Có stack riêng)
```lua
-- Lua coroutine
co = coroutine.create(function()
    for i = 1, 10 do
        print("step", i)
        coroutine.yield()  -- Yield từ nested call
    end
end)

coroutine.resume(co)  -- step 1
coroutine.resume(co)  -- step 2
```
- **Stack riêng:** Mỗi coroutine có stack riêng, có thể yield từ **bất kỳ độ sâu nào** trong call stack.
- **Implementation:** Fiber (Windows), ucontext (POSIX), Go goroutine (segmented/contiguous stack), Lua coroutine, Kotlin coroutine.

### 2. Stackless Coroutine (State Machine)
```rust
// Rust async fn → state machine
async fn fetch_data() -> Result<Data, Error> {
    let resp = reqwest::get(url).await?;  // Yield point (await)
    let data = resp.json().await?;        // Yield point
    Ok(data)
}

// Compiler biến thành:
enum FetchDataState {
    Start,
    WaitingResp { future: ... },
    WaitingJson { future: ... },
    Done(Result<Data, Error>),
}
```
- **Không stack riêng:** State machine được compiler sinh ra, lưu local variable trong struct trên heap.
- **Yield chỉ tại `await`:** Không thể yield từ nested sync function.
- **Zero-cost abstraction:** Không overhead stack, phù hợp embedded/high-performance.

### 3. Async/Await — Cú pháp cho Coroutine
```python
# Python async/await (stackless)
async def fetch():
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            return await resp.json()

# C++20 coroutine (stackless)
cppcoro::task<Data> fetch() {
    auto resp = co_await http_get(url);  // co_await = yield point
    auto data = co_await parse_json(resp);
    co_return data;
}
```
- **Syntactic sugar:** `await`/`co_await` = yield point, compiler biến thành state machine.
- **Structured concurrency:** `asyncio.gather`, `tokio::join!`, `std::when_all` (C++23).

### 4. Generator / Iterator (Coroutine đơn giản)
```python
# Python generator (stackless coroutine)
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

gen = fibonacci()
next(gen)  # 0
next(gen)  # 1
next(gen)  # 1
```
```csharp
// C# iterator (stackless)
IEnumerable<int> Fibonacci() {
    int a = 0, b = 1;
    while (true) {
        yield return a;
        (a, b) = (b, a + b);
    }
}
```
- **Lazy evaluation:** Chỉ tính khi `next()`/`MoveNext()`.
- **Infinite sequence:** Không cần lưu toàn bộ.

## So sánh: Coroutine vs Thread vs Goroutine vs Actor

| Tiêu chí | Coroutine (Stackless) | Coroutine (Stackful) | Thread (OS) | Goroutine | Actor (Erlang) |
|---|---|---|---|---|---|
| **Stack** | State machine (heap) | Private stack | Fixed 1-8MB | Dynamic ~2KB+ | Dynamic ~300B |
| **Preemption** | Không (cooperative) | Có thể (nếu runtime hỗ trợ) | Kernel (preemptive) | Runtime (preemptive reduction) | Runtime (reduction) |
| **Yield point** | Chỉ tại `await`/`yield` | Bất kỳ nested call | Không (time-slice) | Runtime (function call, GC) | Runtime (reduction) |
| **Memory** | Rất thấp (state struct) | Thấp (~KB) | Cao (1-8MB stack) | Thấp (~KB) | Thấp (~KB) |
| **Parallelism** | Single-threaded executor | Single-threaded executor | True (multi-core) | True (M:N scheduler) | True (M:N scheduler) |
| **Use case** | Async I/O, generator, state machine | Lua, Go, Kotlin, Fiber | CPU-bound, legacy sync | High-concurrency server | Fault-tolerant distributed |

## Ví dụ dẫn chứng: C++20 Coroutine (Stackless)

```cpp
#include <coroutine>
#include <iostream>

struct Task {
    struct promise_type {
        Task get_return_object() { return Task{std::coroutine_handle<promise_type>::from_promise(*this)}; }
        std::suspend_never initial_suspend() { return {}; }
        std::suspend_always final_suspend() noexcept { return {}; }
        void return_void() {}
        void unhandled_exception() { std::terminate(); }
    };
    std::coroutine_handle<promise_type> handle;
    Task(std::coroutine_handle<promise_type> h) : handle(h) {}
    ~Task() { if (handle) handle.destroy(); }
    void resume() { if (handle && !handle.done()) handle.resume(); }
};

Task counter(int n) {
    for (int i = 0; i < n; ++i) {
        std::cout << i << ' ';
        co_await std::suspend_always{};  // Yield point
    }
    std::cout << "done\n";
}

int main() {
    Task t = counter(5);
    while (!t.handle.done()) t.resume();  // Drive coroutine
    // Output: 0 1 2 3 4 done
}
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Concurrency`, `Thread`, `Goroutine`, `Async/Await`, `Generator`, `Continuation`, `Green Thread`, `Scheduler`, `Event Loop`, `CSP`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Async I/O:** Node.js (libuv + V8), Python asyncio, Rust tokio/async-std, C++ ASIO/coroutine, Kotlin coroutine, C# async/await.
  - **Game Engine:** Unity Coroutine (C# iterator), Unreal Async Task, Godot Coroutine.
  - **Data Pipeline:** Apache Beam, Flink (async I/O), Spark (async shuffle).
  - **Embedded:** Protothreads, FreeRTOS task (cooperative), Rust embassy.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Coroutine = Thread nhẹ.** Sai — Coroutine **cooperative** (chủ động yield), Thread **preemptive** (kernel ngắt). Coroutine chạy trên **một thread** (executor), không tự parallel.
- **Stackless = kém hơn Stackless.** Không — Stackless (Rust async, C++20) **zero-cost**, phù hợp embedded, high-frequency. Stackful (Go, Lua) linh hoạt hơn (yield từ nested call).
- **Async function = chạy song song.** `async fn` chỉ trả về Future — **chỉ chạy khi `await` hoặc spawn**. `async fn` không tự spawn thread/task.
- **Blocking trong async = OK.** Blocking call (sync I/O, sleep, heavy compute) trong async function **block toàn bộ executor thread** → starvation. Dùng `spawn_blocking` / `block_in_place` / `run_in_executor`.
- **Câu hỏi tự kiểm:** (1) Coroutine này stackful hay stackless? (2) Có blocking call trong coroutine không? (3) Executor có đủ thread cho workload không? (4) Có structured concurrency (cancellation propagation) không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]]
* **Khái niệm hẹp hơn (Narrower):**
  - [[Goroutine]]
  - [[Async/Await]]
  - [[Generator]]
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Concurrency]]
  - [[Thread]]
  - [[Goroutine]]
  - [[Async/Await]]
  - [[Generator]]
  - [[Continuation]]
  - [[Green Thread]]
  - [[Scheduler]]
  - [[Event Loop]]
  - [[CSP (Communicating Sequential Processes)]]

## Liên kết trong vault

- [[Concurrency]]
- [[Thread]]
- [[Goroutine]]
- [[Async/Await]]
- [[Generator]]
- [[Continuation]]
- [[Green Thread]]
- [[Scheduler]]
- [[Event Loop]]
- [[CSP (Communicating Sequential Processes)]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Knuth, *The Art of Computer Programming*, Vol 1 — Coroutine history.
- Lua 5.4 Reference Manual: Coroutines.
- Rust Async Book: https://rust-lang.github.io/async-book/
- C++20 Coroutines: cppreference.com
- Go Runtime: `src/runtime/proc.go`.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
