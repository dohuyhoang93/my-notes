---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222210000'
name: Scheduler (BEAM)
skos:prefLabel: Scheduler (BEAM)
skos:altLabel:
- BEAM scheduler
- Erlang scheduler
- Process scheduler
skos:definition: 'Bộ điều độ (scheduler) của **BEAM VM (Erlang/OTP)** quản lý triệu
  **process siêu nhẹ** trên số lượng nhỏ **OS thread (scheduler thread)**. Kiến trúc
  **M:N**: mỗi scheduler thread chạy một **run queue** (local) + **global queue**,
  dùng **work-stealing** để cân bằng tải. **Preemptive** dựa trên **reduction count**
  (mỗi function call ≈ 1 reduction) — process yield sau ~2000 reductions. Hỗ trợ **priority**
  (max, high, normal, low), **dirty scheduler** cho NIF/CPU-bound, **async thread
  pool** cho blocking I/O.'
skos:inScheme: Computer Science
skos:broader:
- '[[Erlang]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[Concurrency]]'
skos.narrower: []
skos.related:
- '[[Erlang]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[Concurrency]]'
- '[[Process (Erlang)]]'
- '[[Scheduler (Go)]]'
- '[[Preemption]]'
- '[[Reduction Count]]'
- '[[Work Stealing]]'
- '[[Dirty Scheduler]]'
- '[[Async Thread Pool]]'
dateCreated: '2026-12-22T21:00:00+07:00'
dateModified: '2026-12-22T21:00:00+07:00'
inLanguage: vi
keywords:
- beam-scheduler
- erlang-scheduler
- m-n-scheduling
- work-stealing
- reduction-count
- preemptive
- dirty-scheduler
- async-thread-pool
- priority
tags:
- beam-scheduler
- erlang-scheduler
- m-n-scheduling
- work-stealing
- reduction-count
- preemptive
- dirty-scheduler
- async-thread-pool
- priority
creativeWorkStatus: growing
---



# Scheduler (BEAM)

## Định nghĩa cốt lõi (Definition)

**Scheduler (BEAM)** là bộ điều độ tiến trình của **BEAM VM** (Erlang/OTP) — quản lý **triệu process siêu nhẹ** trên một số lượng nhỏ **OS thread (scheduler thread)**.

Kiến trúc **M:N** (User-level scheduling):
- **Scheduler thread** = OS thread (thường 1 per CPU core).
- Mỗi scheduler thread có **local run queue** + truy cập **global run queue**.
- **Work-stealing:** Scheduler rảnh steal process từ scheduler bận hoặc global queue.
- **Preemptive** dựa trên **reduction count** — không phụ thuộc time-slice kernel.

## Trực giác & ẩn dụ

**Quản lý văn phòng hot-desking:**
- **Scheduler thread** = Bàn làm việc (cố định, = CPU core).
- **Process** = Nhân viên (siêu nhẹ, đến đi tự do).
- **Run queue** = Danh sách việc cần làm tại bàn đó.
- **Work-stealing:** Bàn rảnh → lấy việc từ bàn bận.
- **Reduction count** = "Số việc làm xong trước khi nghỉ" — mỗi function call = 1 reduction, sau ~2000 reduction → yield.

## Giải trừu tượng: 5 thành phần

### 1. Kiến trúc M:N & Run Queue
```erlang
% Xem số scheduler
erlang:system_info(scheduler_id).  % 1..N
erlang:system_info(schedulers_online).

% Run queue: local (per scheduler) + global
% Process chọn queue: migration logic dựa trên load
```
- **Local queue:** Mỗi scheduler có queue riêng → cache locality.
- **Global queue:** Cho process mới spawn, hoặc khi local queue rỗng.
- **Migration:** Process có thể migrate giữa scheduler (load balancing).

### 2. Preemption bằng Reduction Count
```
Reduction = "đơn vị công việc"
- Function call ≈ 1 reduction
- BIF (built-in function) ≈ weight reduction
- GC, message send/recv ≈ reduction

Process chạy cho đến khi reduction count ≥ ~2000 → yield (context switch)
```
- **Không dùng time-slice kernel** — preemption ở user-level, deterministic.
- **Fairness:** Mỗi process được ~2000 reductions/lượt → không starvation.
- **Tuning:** `erlang:system_info(reduction_count)`.

### 3. Priority Levels (4 mức)
```erlang
% Priority: max > high > normal > low
process_flag(priority, high).  % Chỉ max/high cho system process
```
- **max:** GC, scheduler management, critical system.
- **high:** Network driver, time-critical.
- **normal:** Default cho user process.
- **low:** Background, cleanup, non-urgent.
- Scheduler ưu tiên run queue cao hơn — nhưng **không starvation** (normal vẫn chạy).

### 4. Dirty Scheduler (Dirty CPU / Dirty I/O)
```erlang
% NIF (Native Implemented Function) long-running → dirty CPU scheduler
% Blocking I/O (file, DNS) → dirty I/O scheduler (async thread pool)
```
- **Dirty CPU scheduler:** Cho NIF tính toán nặng (crypto, image processing) — không block normal scheduler.
- **Dirty I/O scheduler / Async thread pool:** Cho blocking syscall (open, read, write, DNS) — dùng thread pool riêng.
- Cách ly: Normal scheduler không bị block bởi NIF/syscall nặng.

### 4. Async Thread Pool
```erlang
% Cấu hình: +A <size> (default 10, max 1024)
erl +A 64  % 64 async threads
```
- **File I/O:** `file:read_file/1`, `file:write_file/3` → async thread.
- **DNS:** `inet:gethostbyname/1` → async thread.
- **Port/Driver:** Blocking port driver → async thread.
- **Tuning:** `+A` size tùy workload I/O blocking.

## So sánh: BEAM Scheduler vs Go Scheduler vs OS Scheduler

| Tiêu chí | BEAM (Erlang) | Go (Goroutine) | OS (CFS Linux) |
|---|---|---|---|
| **Mapping** | M:N (process → scheduler thread) | M:N (goroutine → OS thread) | 1:1 (thread → CPU) |
| **Preemption** | Reduction count (user-level) | Async preemption (signal, Go 1.14+) | Time-slice (kernel) |
| **Quantum** | ~2000 reductions | ~10-20ms (preempt point) | ~1-5ms (time-slice) |
| **Priority** | 4 levels (max/high/normal/low) | Không (go 1.21+ priority experiment) | Nice value (-20..19) |
| **Work-stealing** | Có (local + global queue) | Có (local + global queue) | Có (CFS runqueue) |
| **Blocking I/O** | Async thread pool (+A) | Netpoller (epoll/kqueue/IOCP) | Kernel block |
| **CPU-bound isolation** | Dirty CPU scheduler | `runtime.LockOSThread` / separate process | Nice/cgroups |
| **Context switch** | ~100ns (user-space) | ~100-200ns (user-space) | ~1-5μs (kernel) |

## Ví dụ: Tuning Scheduler

```erlang
% Khởi động VM với tuning
erl +S 16:16  % 16 scheduler online, 16 total
    +A 64     % 64 async threads
    +sbwt none  % Scheduler bind type (none/very/loose/tight)
    +sub true   % Sub scheduler (experimental)

% Runtime info
erlang:system_info(scheduler_id).        % Current scheduler ID
erlang:system_info(schedulers).          % Total schedulers
erlang:system_info(run_queue).           % Current run queue length
erlang:system_info(reduction_count).     % Reduction count limit
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhiều scheduler = nhanh hơn.** Quá nhiều scheduler (> CPU cores) → contention run queue, cache thrashing. `+S` nên = số CPU cores (hoặc logical cores).
- **Dirty scheduler = cho mọi NIF.** Chỉ cho NIF **long-running** (> 1ms). NIF ngắn (< 100μs) chạy trên normal scheduler nhanh hơn (không overhead migrate).
- **Priority cao = chạy nhanh hơn.** Priority chỉ ảnh hưởng **scheduler selection** — normal process vẫn chạy (không starvation). Chỉ dùng `high`/`max` cho system-critical.
- **Async thread pool nhỏ = tiết kiệm.** Quá nhỏ → blocking I/O sortBlocking normal scheduler (nếu async thread busy). `+A` nên ≥ số concurrent blocking I/O.
- **Câu hỏi tự kiểm:** (1) Số scheduler có = CPU cores không? (2) NIF có được phân loại dirty/normal đúng không? (3) Async thread pool có đủ cho blocking I/O không? (4) Có priority inversion không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Erlang]], [[OTP (Open Telecom Platform)]], [[Concurrency]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Erlang]]
  - [[OTP (Open Telecom Platform)]]
  - [[Concurrency]]
  - [[Process (Erlang)]]
  - [[Scheduler (Go)]]
  - [[Preemption]]
  - [[Reduction Count]]
  - [[Work Stealing]]
  - [[Dirty Scheduler]]
  - [[Async Thread Pool]]

## Liên kết trong vault

- [[Erlang]]
- [[OTP (Open Telecom Platform)]]
- [[Concurrency]]
- [[Process (Erlang)]]
- [[Scheduler (Go)]]
- [[Preemption]]
- [[Reduction Count]]
- [[Work Stealing]]
- [[Dirty Scheduler]]
- [[Async Thread Pool]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- BEAM Book: https://beam-book.com/ (Chapter: Scheduler).
- Erlang/OTP Documentation: `erlang:system_info/1`, `+S`, `+A` flags.
- Erik Stenman, *Inside the Erlang VM* (2016).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
