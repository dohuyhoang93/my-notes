---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222200500'
name: Process Link
skos:prefLabel: Process Link
skos:altLabel:
- Erlang link
- Link (Erlang)
- Process linking
skos:definition: 'Cơ chế **liên kết hai chiều (bidirectional)** giữa hai process Erlang:
  khi một process **thoát (exit) với reason khác `normal`**, process kia nhận **exit
  signal** và mặc định cũng bị kill (trừ khi `trap_exit = true`). Dùng cho **supervision**
  (supervisor link tới worker) và **error propagation**. Khác với `monitor` (một chiều).'
skos:inScheme: Computer Science
skos:broader:
- '[[Process (Erlang)]]'
- '[[Actor Model]]'
- '[[Supervision Tree]]'
skos.narrower: []
skos.related:
- '[[Process (Erlang)]]'
- '[[Monitor]]'
- '[[Supervision Tree]]'
- '[[Let It Crash]]'
- '[[Erlang]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[Exit Signal]]'
- '[[Trap Exit]]'
dateCreated: '2026-12-22T20:05:00+07:00'
dateModified: '2026-12-22T20:05:00+07:00'
inLanguage: vi
keywords:
- process-link
- erlang-link
- link
- trap-exit
- exit-signal
- supervision
- erlang
tags:
- process-link
- erlang-link
- link
- trap-exit
- exit-signal
- supervision
- erlang
creativeWorkStatus: growing
---



# Process Link (Erlang)

## Định nghĩa cốt lõi (Definition)

**Process Link** (Liên kết process) là mối quan hệ **hai chiều (bidirectional)** giữa hai process Erlang:

- Tạo bằng: `link(Pid)` hoặc `spawn_link(Fun)`.
- Khi một process **thoát (exit) với reason ≠ `normal`** → process kia nhận **exit signal** `{'EXIT', FromPid, Reason}`.
- Mặc định: Process nhận exit signal → **cũng bị kill** (cascading crash).
- **Trap exit:** `process_flag(trap_exit, true)` → exit signal biến thành message thường `{'EXIT', Pid, Reason}` → process **không bị kill**, tự xử lý (dùng cho Supervisor).

## Trực giác & ẩn dụ

**Dây an toàn đôi (twin lanyard):** Hai người leo núi buộc dây vào nhau. Một người rơi (crash) → dây kéo người kia (exit signal). Nếu người kia có **bảo hiểm (trap_exit)** → họ không bị kéo rơi, mà chỉ nhận thông báo "đối tác rơi" và quyết định xử lý.

## Giải trừu tượng: 4 khía cạnh

### 1. Tạo Link: `spawn_link` / `link`
```erlang
% spawn_link: tạo process + link (atomic, no race)
Pid = spawn_link(fun worker/0).

% link/1: link process hiện tại với Pid
link(Pid).

% unlink/1: hủy link
unlink(Pid).
```

### 2. Exit Signal & Propagation
```erlang
% Process A exit(normal) → B không nhận signal (normal = clean)
exit(normal).

% Process A exit(Reason) với Reason ≠ normal → B nhận {'EXIT', A, Reason}
exit(crash_reason).
exit(kill).  % Uncatchable, immediate kill

% Exit signal format nhận được (khi trap_exit = true):
{'EXIT', FromPid, Reason}.
```

### 3. Trap Exit: Supervisor Pattern
```erlang
% Supervisor bật trap_exit
init([]) ->
    process_flag(trap_exit, true),
    {ok, {{one_for_one, 5, 60}, [...}}.

% Khi linked worker crash (exit(crash)):
% Supervisor nhận message: {'EXIT', WorkerPid, crash_reason}
% Thay vì bị kill, Supervisor quyết định restart/escalate/stop
handle_info({'EXIT', Pid, Reason}, State) ->
    % Apply restart strategy
    {noreply, NewState}.
```

### 4. Link vs Monitor
| Tiêu chí | `link` / `spawn_link` | `monitor` / `spawn_monitor` |
|---|---|---|
| **Chiều** | Hai chiều (bidirectional) | Một chiều (unidirectional) |
| **Crash A → B** | B nhận EXIT, crash (mặc định) | B nhận DOWN message, không crash |
| **Crash B → A** | A nhận EXIT, crash (mặc định) | A **không** nhận gì |
| **Hủy** | `unlink(Pid)` | `demonitor(Ref)` |
| **Dùng cho** | Supervision (cùng sinh cùng tử) | Observing (theo dõi, không muốn crash) |

## Ví dụ: Supervision với Link

```erlang
% Supervisor
-module(my_sup).
-behaviour(supervisor).
-export([start_link/0, init/1]).

start_link() -> supervisor:start_link({local, ?MODULE}, ?MODULE, []).

init([]) ->
    process_flag(trap_exit, true),  % Quan trọng!
    {ok, {{one_for_one, 5, 60},
          [#{id => worker, start => {worker, start_link, []},
            restart => permanent, shutdown => 5000, type => worker}]}}.
```

```erlang
% Worker (spawn_link bởi supervisor)
-module(worker).
-export([start_link/0, loop/0]).

start_link() -> spawn_link(fun loop/0).

loop() ->
    receive
        {compute, X} ->
            Result = risky_computation(X),  % Có thể crash
            loop()
    end.
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Link = Monitor.** Sai — link hai chiều, monitor một chiều. Link dùng cho supervision (cùng sinh cùng tử), monitor dùng cho observing (theo dõi không muốn crash).
- **`spawn` + `link` = `spawn_link`.** Sai — có **race condition**: process có thể crash giữa `spawn` và `link`. Luôn dùng `spawn_link` (atomic).
- **Trap exit = bắt mọi lỗi.** Trap exit chỉ chuyển exit signal thành message. Process vẫn có thể bị kill bởi `exit(Pid, kill)` (uncatchable) hoặc `erlang:error/1` (nếu không trap).
- **Link lan crash vô hạn.** Nếu A link B, B link C, C link A → crash một → tất cả crash. Supervision tree phải **cây (tree)**, không phải **đồ thị (graph)**.
- **Câu hỏi tự kiểm:** (1) Có dùng `spawn_link` thay vì `spawn` + `link` không? (2) Supervisor có `trap_exit` không? (3) Link có tạo cycle không? (4) Có `unlink` khi cần thiết không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Process (Erlang)]], [[Actor Model]], [[Supervision Tree]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Process (Erlang)]]
  - [[Monitor]]
  - [[Supervision Tree]]
  - [[Let It Crash]]
  - [[Erlang]]
  - [[OTP (Open Telecom Platform)]]
  - [[Exit Signal]]
  - [[Trap Exit]]

## Liên kết trong vault

- [[Process (Erlang)]]
- [[Monitor]]
- [[Supervision Tree]]
- [[Let It Crash]]
- [[Erlang]]
- [[OTP (Open Telecom Platform)]]
- [[Exit Signal]]
- [[Trap Exit]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Joe Armstrong, *Programming Erlang* (2013).
- Erlang/OTP Documentation: Processes, Links.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
