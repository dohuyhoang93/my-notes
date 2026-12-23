---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222203000'
name: Thread
skos:prefLabel: Thread
skos:altLabel:
- Thread of execution
- Luồng thực thi
- OS thread
- Kernel thread
skos:definition: 'Đơn vị thực thi nhỏ nhất được **hệ điều hành (kernel)** quản lý
  (1:1 mapping). Mỗi thread có **stack riêng** (thường 1-8MB cố định), **register
  set**, **program counter**, **thread-local storage (TLS)**. Chia sẻ **heap, file
  descriptor, address space** với thread khác trong cùng process. Context switch qua
  kernel (~1-5μs). Synchronization: mutex, condition variable, semaphore, atomic.
  Mô hình: **Shared Memory + Locks**.'
skos:inScheme: Computer Science
skos:broader:
- '[[Concurrency]]'
- '[[Operating System]]'
skos.narrower: []
skos.related:
- '[[Concurrency]]'
- '[[Goroutine]]'
- '[[Coroutine]]'
- '[[Green Thread]]'
- '[[Scheduler]]'
- '[[Mutex]]'
- '[[Condition Variable]]'
- '[[Thread-local Storage]]'
- '[[Race Condition]]'
- '[[Deadlock]]'
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
dateCreated: '2026-12-22T20:30:00+07:00'
dateModified: '2026-12-22T20:30:00+07:00'
inLanguage: vi
keywords:
- thread
- os-thread
- kernel-thread
- pthread
- stack
- context-switch
- mutex
- race-condition
- deadlock
- tls
tags:
- thread
- os-thread
- kernel-thread
- pthread
- stack
- context-switch
- mutex
- race-condition
- deadlock
- tls
creativeWorkStatus: growing
skos:narrower:
- '[[Green Thread]]'
---



# Thread (Luồng thực thi)

## Định nghĩa cốt lõi (Definition)

**Thread (Luồng thực thi / OS Thread / Kernel Thread)** là đơn vị thực thi nhỏ nhất được **hệ điều hành kernel** quản lý theo mô hình **1:1** (mỗi user thread = một kernel thread).

Đặc trưng:
- **Stack riêng:** Cố định (thường 1-8MB trên Linux, 1MB trên Windows), guard page.
- **Register set:** RIP, RSP, RAX... (x86-64), floating point/SIMD registers.
- **Program Counter (RIP):** Địa chỉ lệnh tiếp theo.
- **Thread-Local Storage (TLS):** Biến cục bộ per-thread (`__thread` / `thread_local`).
- **Chia sẻ (Shared):** Heap, global variable, file descriptor, address space, signal handler, current directory.

## Trực giác & ẩn dụ

**Nhóm người làm việc trong một văn phòng (process):**
- Mỗi người = một **thread**.
- Bàn làm việc chung = **heap** (shared memory).
- Tủ đựng đồ riêng = **stack** (private).
- Sổ tay cá nhân = **TLS**.
- Cố định chỗ ngồi (stack size) — không co giãn.
- Muốn trao đổi → ghi lên bảng chung (shared memory) + khóa (mutex) để không ai ghi đè.

## Giải trừu tượng: 4 khía cạnh

### 1. Tạo & Quản lý (POSIX / Windows / C++11 / Java / Go / Rust)
```c
// POSIX pthread
pthread_t tid;
pthread_create(&tid, NULL, worker, arg);
pthread_join(tid, &retval);

// C++11 std::thread
std::thread t(worker, arg);
t.join();  // or t.detach()

// Java
Thread t = new Thread(() -> worker());
t.start(); t.join();

// Rust
std::thread::spawn(|| worker()).join().unwrap();

// Go (không tạo OS thread trực tiếp — dùng goroutine)
// runtime.LockOSThread() để bind goroutine vào OS thread
```

### 2. Synchronization (Đồng bộ hóa)
| Cơ chế | Mục đích | Ví dụ |
|---|---|---|
| **Mutex** | Critical section (mutual exclusion) | `pthread_mutex_lock`, `std::mutex`, `sync.Mutex` |
| **RWMutex** | Read nhiều, write ít | `pthread_rwlock`, `sync.RWMutex` |
| **Condition Variable** | Wait/signal cho điều kiện | `pthread_cond_wait`, `sync.Cond` |
| **Semaphore** | Resource counting | `sem_wait`, `DispatchSemaphore` |
| **Atomic** | Lock-free primitive | `std::atomic`, `sync/atomic`, `AtomicInteger` |
| **Barrier** | Synchronize multiple threads | `pthread_barrier`, `CyclicBarrier` |

### 3. Context Switch (Chuyển ngữ cảnh)
- **Kernel-mode switch:** Save/restore register, switch page table (TLB flush), run scheduler.
- **Chi phí:** ~1-5μs (vs goroutine ~100ns, Erlang process ~100ns).
- **Cache impact:** L1/L2 cache pollution, TLB shootdown.

### 4. Thread Model: 1:1 vs M:N vs User-level
| Model | Mapping | Ví dụ | Ưu/Nhược |
|---|---|---|---|
| **1:1 (Kernel-level)** | 1 user thread = 1 kernel thread | Linux NPTL, Windows, Java (pre-Loom), Go (runtime.LockOSThread) | Simple, true parallelism, nhưng heavy |
| **M:N (Hybrid)** | M user thread → N kernel thread | Go (goroutine), Erlang (process), Java Loom (virtual thread) | Lightweight, scheduler phức tạp |
| **User-level (Green thread)** | N user thread → 1 kernel thread | Old Java Green Thread, old Go (pre-1.0) | Rất nhẹ, không true parallelism |

## So sánh: Thread vs Goroutine vs Erlang Process vs Coroutine

| Tiêu chí | OS Thread (pthread) | Goroutine (Go) | Erlang Process | Coroutine (C++20/async) |
|---|---|---|---|---|
| **Stack** | Cố định 1-8MB | Động ~2KB+ | Động ~300B+ | Stackless (state machine) |
| **Spawn cost** | ~ms, ~MB | ~μs, ~KB | ~μs, ~KB | ~ns (stackless) |
| **Context switch** | Kernel ~1-5μs | User ~100ns | User ~100ns | User (function call) |
| **Scheduler** | Kernel (CFS, priority) | Go runtime (work-stealing) | BEAM (preemptive reduction) | Compiler/Executor |
| **Parallelism** | True (multi-core) | True (M:N) | True (M:N) | Single-threaded (cooperative) |
| **Shared memory** | Mặc định chia sẻ | Convention: không chia sẻ | Không (share-nothing) | Có thể chia sẻ |
| **Fault isolation** | Process crash = all thread die | Panic = process die (recover) | Process crash = isolated | N/A |

## Ví dụ dẫn chứng: Thread Pool (C++)

```cpp
#include <thread>
#include <vector>
#include <queue>
#include <mutex>
#include <condition_variable>
#include <functional>
#include <future>

class ThreadPool {
    std::vector<std::thread> workers;
    std::queue<std::function<void()>> tasks;
    std::mutex mtx;
    std::condition_variable cv;
    bool stop = false;

public:
    ThreadPool(size_t n) {
        for (size_t i = 0; i < n; ++i)
            workers.emplace_back([this] {
                while (true) {
                    std::function<void()> task;
                    {
                        std::unique_lock<std::mutex> lock(mtx);
                        cv.wait(lock, [this] { return stop || !tasks.empty(); });
                        if (stop && tasks.empty()) return;
                        task = std::move(tasks.front());
                        tasks.pop();
                    }
                    task();
                }
            });
    }

    template<class F, class... Args>
    auto enqueue(F&& f, Args&&... args) 
        -> std::future<decltype(f(args...))> {
        using R = decltype(f(args...));
        auto task = std::make_shared<std::packaged_task<R()>>(
            std::bind(std::forward<F>(f), std::forward<Args>(args)...)
        );
        std::future<R> res = task->get_future();
        {
            std::lock_guard<std::mutex> lock(mtx);
            tasks.emplace([task]() { (*task)(); });
        }
        cv.notify_one();
        return res;
    }

    ~ThreadPool() {
        { std::lock_guard<std::mutex> lock(mtx); stop = true; }
        cv.notify_all();
        for (auto& t : workers) t.join();
    }
};
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Concurrency`, `Goroutine`, `Coroutine`, `Green Thread`, `Scheduler`, `Mutex`, `Condition Variable`, `Thread-local Storage`, `Race Condition`, `Deadlock`, `Actor Model`, `CSP`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Web Server:** Apache (prefork/thread), Nginx (event loop + worker process), Tomcat/Jetty (thread pool).
  - **Database:** PostgreSQL (process per connection), MySQL (thread per connection), SQLite (single-threaded).
  - **Game Engine:** Job system (thread pool), render thread, audio thread.
  - **Scientific Computing:** OpenMP, MPI + thread, BLAS multi-threaded.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Thread nhiều = nhanh hơn.** Quá nhiều thread → context switch thrashing, cache pollution, OOM (stack). Dùng **thread pool** (số thread ≈ CPU cores cho CPU-bound).
- **Mutex = giải pháp cho mọi shared state.** Lock contention, deadlock, priority inversion. Ưu tiên: **immutable data**, **message passing**, **lock-free**, **thread-local**, **actor/CSP**.
- **`thread.detach()` = quên đi.** Detached thread không join được → resource leak nếu chưa xong. Chỉ detach khi thread tự quản lý lifecycle (daemon).
- **Thread-local = global variable an toàn.** TLS vẫn là global state — khó test, hidden dependency. Dùng explicit parameter passing.
- **Câu hỏi tự kiểm:** (1) Số thread pool có = CPU cores (CPU-bound) hoặc > cores (I/O-bound) không? (2) Có lock contention không (profile mutex)? (3) Có deadlock potential (lock ordering) không? (4) Có dùng RAII/scope guard cho mutex không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Operating System]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Concurrency]]
  - [[Goroutine]]
  - [[Coroutine]]
  - [[Green Thread]]
  - [[Scheduler]]
  - [[Mutex]]
  - [[Condition Variable]]
  - [[Thread-local Storage]]
  - [[Race Condition]]
  - [[Deadlock]]
  - [[Actor Model]]
  - [[CSP (Communicating Sequential Processes)]]

## Liên kết trong vault

- [[Concurrency]]
- [[Goroutine]]
- [[Coroutine]]
- [[Green Thread]]
- [[Scheduler]]
- [[Mutex]]
- [[Condition Variable]]
- [[Thread-local Storage]]
- [[Race Condition]]
- [[Deadlock]]
- [[Actor Model]]
- [[CSP (Communicating Sequential Processes)]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- POSIX Threads Programming (man pthreads).
- C++11/20 Standard: `<thread>`, `<mutex>`, `<condition_variable>`.
- Java Concurrency in Practice (Goetz et al.).
- Go Runtime: `src/runtime/proc.go`.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
