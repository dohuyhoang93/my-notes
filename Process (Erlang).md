---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222191500'
name: Process (Erlang)
skos:prefLabel: Process (Erlang)
skos:altLabel:
- Erlang process
- BEAM process
- Lightweight process
skos:definition: Đơn vị thực thi cơ bản trong **Erlang/BEAM** — process siêu nhẹ (~300
  bytes khởi tạo), có **heap riêng, stack riêng, mailbox riêng, garbage collector
  riêng**. Không chia sẻ bộ nhớ (share-nothing). Tạo bằng `spawn/1`, `spawn_link/1`,
  `spawn_monitor/1`. Giao tiếp **chỉ qua message passing**. Crash của một process
  **không ảnh hưởng** process khác (isolation). Mיליons process có thể chạy cùng lúc
  trên một VM.
skos:inScheme: Computer Science
skos:broader:
- '[[Actor Model]]'
- '[[Concurrency]]'
- '[[Erlang]]'
skos.narrower: []
skos.related:
- '[[Actor Model]]'
- '[[Erlang]]'
- '[[Mailbox]]'
- '[[Message Passing]]'
- '[[Supervision Tree]]'
- '[[Process Link]]'
- '[[Monitor]]'
- '[[Goroutine]]'
- '[[Scheduler (BEAM)]]'
- '[[Hot Code Swap]]'
dateCreated: '2026-12-22T19:15:00+07:00'
dateModified: '2026-12-22T19:15:00+07:00'
inLanguage: vi
keywords:
- erlang-process
- beam
- lightweight-process
- share-nothing
- mailbox
- spawn
- isolation
- gc
tags:
- erlang-process
- beam
- lightweight-process
- share-nothing
- mailbox
- spawn
- isolation
- gc
creativeWorkStatus: growing
skos:narrower:
- '[[Monitor]]'
- '[[Process Link]]'
---



# Process (Erlang)

## Định nghĩa cốt lõi (Definition)

**Process (Erlang)** là đơn vị thực thi cơ bản trong **BEAM VM** — **khác hẳn OS process/thread**:

- **Heap riêng:** Mỗi process có heap riêng (bắt đầu ~233 words ≈ 1.8KB), GC riêng (per-process GC, không stop-the-world).
- **Stack riêng:** Stack động, co giãn.
- **Mailbox riêng:** Hàng đợi message đến.
- **PID (Process Identifier):** Định danh duy nhất (local: `<0.123.0>`, remote: `{node, <0.123.0>}`).
- **Share-nothing:** Không chia sẻ biến, con trỏ, bộ nhớ. Giao tiếp **chỉ qua message passing**.
- **Siêu nhẹ:** ~300 bytes khởi tạo, spawn ~microsecond. Miliions process trên một VM.

## Trực giác & ẩn dụ

**Cá nhân trong xã hội:** Mỗi process = một người. Có não bộ riêng (heap), hộp thư riêng (mailbox), đi làm riêng (stack). Trao đổi qua thư (message). Một người ốm (crash) không làm người khác ốm. Miliions người có thể sống trong một thành phố (VM).

## Giải trừu tượng: 5 đặc trưng

### 1. Tạo Process: spawn / spawn_link / spawn_monitor
```erlang
% spawn: tạo process, trả về PID, không link
Pid = spawn(fun() -> loop(State) end).

% spawn_link: tạo + link hai chiều (crash nhau)
Pid = spawn_link(fun() -> loop(State) end).
% Nếu A crash → B nhận exit signal (trừ khi B trap_exit)

% spawn_monitor: tạo + monitor một chiều
{ok, Ref} = spawn_monitor(fun() -> loop(State) end).
% A crash → B nhận {'DOWN', Ref, process, Pid, Reason}
```

### 2. Message Passing: Gửi / Nhận
```erlang
% Gửi: non-blocking, copy message vào mailbox receiver
Pid ! {msg, Data}.

% Nhận: pattern matching, selective receive
receive
    {msg, Data} when is_integer(Data) -> handle_int(Data);
    {msg, Data} -> handle_other(Data)
after 5000 ->
    timeout_handler()
end.

% Selective receive: chỉ lấy message match pattern, message khác giữ lại mailbox
% Rủi ro: mailbox leak nếu pattern không bao giờ match
```

### 3. Link & Monitor: Fault Detection
```erlang
% Link: hai chiều, crash lan
link(Pid).
% Unlink: hủy link
unlink(Pid).

% Trap exit: biến exit signal thành message thường
process_flag(trap_exit, true).
% Khi linked process crash: nhận {'EXIT', Pid, Reason} thay vì bị kill

% Monitor: một chiều, không crash lan
Ref = monitor(process, Pid).
% Khi Pid crash: nhận {'DOWN', Ref, process, Pid, Reason}
% Demonitor: hủy monitor
demonitor(Ref).
```

### 4. Process Dictionary & Registry (Local State)
```erlang
% Process dictionary: key-value store per process (thread-local storage)
put(key, Value).
get(key) -> Value.
erase(key).

% Registry: global name registration
register(my_service, Pid).
whereis(my_service) -> Pid | undefined.
unregister(my_service).

% Global registry (cross-node)
global:register_name(my_service, Pid).
global:whereis_name(my_service).
```

### 5. Lifecycle & Crash
```
Spawn → Running → (normal exit / error exit / kill) → Dead
```
- **Normal exit:** `exit(normal)` hoặc return từ function khởi tạo → linked process nhận `{'EXIT', Pid, normal}` (ignored by default).
- **Error exit:** `exit(Reason)` hoặc crash (badmatch, throw) → linked process nhận `{'EXIT', Pid, Reason}` → crash (trừ khi trap_exit).
- **Kill:** `exit(Pid, kill)` → uncatchable, immediate termination.

## So sánh: Erlang Process vs OS Thread vs Goroutine

| Tiêu chí | Erlang Process | OS Thread (pthread) | Goroutine (Go) |
|---|---|---|---|
| **Memory (start)** | ~300 bytes | ~1-8 MB | ~2 KB |
| **Stack** | Dynamic (heap) | Fixed (mmapped) | Dynamic (copy on grow) |
| **GC** | Per-process (no STW) | N/A (manual/shared) | Global (STW) |
| **Scheduler** | Preemptive (reduction count) | Kernel (time-slice) | Cooperative (work-stealing) |
| **Context switch** | ~100ns (user-space) | ~1-5μs (kernel) | ~100-200ns (user-space) |
| **Isolation** | Full (share-nothing) | None (shared heap) | Convention (share by communicating) |
| **Fault isolation** | Process crash = isolated | Thread crash = process crash | Panic = process crash (recover) |
| **Hot code swap** | Native (code_change) | No | No |
| **Distribution** | Native (location transparency) | No (need RPC) | No (need network lib) |

## Ví dụ dẫn chứng: GenServer (OTP Behaviour)

```erlang
-module(my_server).
-behaviour(gen_server).
-export([start_link/0, call/2, cast/2]).
-export([init/1, handle_call/3, handle_cast/2, handle_info/2, terminate/2, code_change/3]).

start_link() -> gen_server:start_link({local, ?MODULE}, ?MODULE, [], []).
call(Pid, Msg) -> gen_server:call(Pid, Msg).
cast(Pid, Msg) -> gen_server:cast(Pid, Msg).

init([]) -> {ok, #{count => 0}}.

handle_call(get_count, _From, State) ->
    {reply, State#{count}, State};
handle_call(increment, _From, State) ->
    NewState = State#{count := State#{count} + 1},
    {reply, ok, NewState}.

handle_cast(reset, _State) ->
    {noreply, #{count => 0}}.

handle_info(_Info, State) -> {noreply, State}.

terminate(_Reason, _State) -> ok.

code_change(_OldVsn, State, _Extra) -> {ok, State}.
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Actor Model`, `Erlang`, `Mailbox`, `Message Passing`, `Supervision Tree`, `Process Link`, `Monitor`, `Scheduler (BEAM)`, `Hot Code Swap`, `Goroutine`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **WhatsApp:** 2M connections/server, mỗi connection = 1 process.
  - **RabbitMQ:** Mỗi queue/connection/channel = process.
  - **Ejabberd:** Mỗi session/user = process.
  - **Discord (Elixir):** Mỗi guild/channel = process.
  - **Klarna:** Payment processing, high concurrency.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Process = Thread.** Sai — process có heap/GC riêng, thread chia sẻ heap. Process crash không giết VM.
- **Spawn nhiều process = tốn RAM.** Mỗi process ~1-2KB base + state. 1M process ≈ 1-2GB RAM — hợp lý cho server modern.
- **Selective receive không có rủi ro.** Pattern không match → message nằm mãi trong mailbox → leak. Luôn có catch-all pattern hoặc timeout.
- **Link = monitor.** Link = hai chiều (crash lan), Monitor = một chiều (chỉ nhận DOWN). Dùng link cho supervision, monitor cho'observing'.
- **Câu hỏi tự kiểm:** (1) Process này có link/monitor đúng không? (2) Selective receive có catch-all không? (3) Process dictionary có bị lạm dụng không? (4) Có cần trap_exit cho supervisor không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Actor Model]], [[Concurrency]], [[Erlang]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[Erlang]]
  - [[Mailbox]]
  - [[Message Passing]]
  - [[Supervision Tree]]
  - [[Process Link]]
  - [[Monitor]]
  - [[Goroutine]]
  - [[Scheduler (BEAM)]]
  - [[Hot Code Swap]]

## Liên kết trong vault

- [[Actor Model]]
- [[Erlang]]
- [[Mailbox]]
- [[Message Passing]]
- [[Supervision Tree]]
- [[Process Link]]
- [[Monitor]]
- [[Goroutine]]
- [[Scheduler (BEAM)]]
- [[Hot Code Swap]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Joe Armstrong, *Programming Erlang* (2013).
- Erlang/OTP Documentation: Processes, Links, Monitors.
- BEAM Book: https://beam-book.com/
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
