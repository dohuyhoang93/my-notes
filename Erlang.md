---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222185500'
name: Erlang
skos:prefLabel: Erlang
skos:altLabel:
- Erlang/OTP
- BEAM
- Open Telecom Platform
skos:definition: 'Ngôn ngữ lập trình và runtime (BEAM) thiết kế cho **hệ thống phân
  tán, chịu lỗi, đồng thời lớn** (Ericsson, 1986). Đặc trưng: process siêu nhẹ (~300
  bytes), message passing bất đồng bộ, share-nothing, hot code swap, supervision tree
  (OTP), garbage collection per-process, soft real-time. Chạy WhatsApp, RabbitMQ,
  Ejabberd, Klarna, Discord backend.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Actor Model]]'
- '[[Fault Tolerance]]'
- '[[Concurrency]]'
skos.narrower: []
skos.related:
- '[[Actor Model]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[BEAM VM]]'
- '[[Elixir]]'
- '[[GenServer]]'
- '[[Supervision Tree]]'
- '[[Process Link]]'
- '[[Monitor]]'
- '[[Let It Crash]]'
- '[[Akka]]'
- '[[Goroutine]]'
- '[[Smalltalk]]'
dateCreated: '2026-12-22T18:55:00+07:00'
dateModified: '2026-12-22T18:55:00+07:00'
inLanguage: vi
keywords:
- erlang
- otp
- beam
- actor-model
- fault-tolerance
- concurrency
- hot-code-swap
- supervision-tree
- whatsapp
- rabbitmq
tags:
- erlang
- otp
- beam
- actor-model
- fault-tolerance
- concurrency
- hot-code-swap
- supervision-tree
- whatsapp
- rabbitmq
creativeWorkStatus: growing
skos:narrower:
- '[[GenServer]]'
- '[[Hot Code Swap]]'
- '[[Process (Erlang)]]'
- '[[Scheduler (BEAM)]]'
- '[[OTP (Open Telecom Platform)]]'
---



# Erlang

## Định nghĩa cốt lõi (Definition)

**Erlang** là ngôn ngữ và runtime (**BEAM VM**) được thiết kế tại **Ericsson** (1986) cho **hệ thống viễn thông** — yêu cầu: **đồng thời lớn (concurrency), chịu lỗi (fault tolerance), phân tán (distributed), bảo trì không ngừng (hot code swap)**.

Triết lý: *"Let it crash"* — viết code cho happy path, để supervisor lo failure path.

## Trực giác & ẩn dụ

**Hệ thống viễn thông:** Mỗi cuộc gọi = một **process** Erlang. Mיליons cuộc gọi cùng lúc = mılıions process. Một cuộc gọi lỗi (crash) → chỉ cuộc gọi đó chết, hệ thống vẫn chạy. Nâng cấp phần mềm khi đang chạy (hot swap) — không ngắt cuộc gọi nào.

## Giải trừu tượng: 5 trụ cột

### 1. Process siêu nhẹ (Lightweight Process)
```
Erlang process: ~300 bytes initial stack, grow/shrink dynamic
OS thread:      ~1-8 MB fixed stack
Spawn cost:     ~microsecond
Context switch: User-space (BEAM scheduler), ~100ns
```
- **M:N Scheduling:** BEAM scheduler map nhiều process lên ít OS thread (core).
- **Per-process GC:** Không "stop-the-world" — GC riêng cho từng process, không block process khác.

### 2. Message Passing bất đồng bộ (Async Message Passing)
```erlang
Pid ! {msg, Data}.  % Send: non-blocking, copy Data vào mailbox
receive
    {msg, Data} -> handle(Data)
after 5000 ->
    timeout
end.
```
- **Share-nothing:** Message = **deep copy** (trừ large binary > 64KB — refcounted shared readonly).
- **Mailbox:** Unbounded queue (default), FIFO per sender.

### 3. Supervision Tree (OTP) — Fault Tolerance
```erlang
% Supervisor behaviour
init([]) ->
    {ok, {{one_for_one, 5, 60}, [
        #{id => worker, start => {worker, start_link, []},
          restart => permanent, shutdown => 5000, type => worker}
    ]}}.
```
- **Worker** crash → **Supervisor** nhận exit signal → restart theo strategy.
- **Let it crash:** Worker không try-catch — để crash, supervisor lo restart/escalate.

### 4. Hot Code Swap — Zero-downtime Upgrade
```erlang
% Module v1
-export([start/0, loop/1]).
loop(State) ->
    receive
        {update, NewCode} -> NewCode:loop(State);  % Switch to new version
        Msg -> handle(Msg, State)
    end.

% Upgrade: code:load_file(Module).  % Atomic, per-module
```
- **Phiên bản cũ và mới cùng tồn tại** trong VM.
- Process migrate qua `code_change/3` callback.

### 5. Distribution & Clustering
```erlang
net_kernel:start([{name, node1@host}]).
net_adm:ping(node2@host).
% Process trên node1 gửi message cho Pid trên node2 — CÙNG CÚ PHÁP
Pid2 ! {msg, Data}.
```
- **Location transparency:** Local/remote message passing giống hệt nhau.
- **Global registry:** `global:register_name/2`, `pg2` (process groups).

## So sánh: Erlang vs Go vs Akka vs Java Thread

| Tiêu chí | Erlang (BEAM) | Go (Goroutine) | Akka (JVM) | Java Thread |
|---|---|---|---|---|
| **Process/Goroutine** | ~300 bytes | ~2KB | Object (~KB) | ~1MB stack |
| **Scheduler** | Preemptive (reduction count) | Cooperative (work-stealing) | ForkJoinPool | OS kernel |
| **GC** | Per-process | Global (stop-the-world) | Global (G1/ZGC) | Global |
| **Hot swap** | Native (code_change) | Không (plugin) | Không | Không (JRebel) |
| **Distribution** | Native (cluster) | Không native | Akka Cluster | RMI/gRPC |
| **Fault tolerance** | Supervision tree (OTP) | Manual (recover) | Supervision (Akka) | Manual |
| **Soft real-time** | Có (priority, latency) | Không | Không | Không |

## Ví dụ dẫn chứng: GenServer (OTP Behaviour)

```erlang
-module(counter).
-behaviour(gen_server).
-export([start_link/0, increment/1, get/1]).
-export([init/1, handle_call/3, handle_cast/2, handle_info/2]).

start_link() -> gen_server:start_link({local, ?MODULE}, ?MODULE, [], []).
increment(Pid) -> gen_server:cast(Pid, increment).
get(Pid) -> gen_server:call(Pid, get).

init([]) -> {ok, 0}.

handle_call(get, _From, State) -> {reply, State, State}.
handle_cast(increment, State) -> {noreply, State + 1}.
handle_info(_Info, State) -> {noreply, State}.
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Actor Model`, `OTP`, `BEAM VM`, `Elixir`, `GenServer`, `Supervision Tree`, `Process Link`, `Monitor`, `Let It Crash`, `Akka`, `Goroutine`, `Smalltalk`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **WhatsApp:** 2M connections/server, 50 engineers, Erlang + FreeBSD.
  - **RabbitMQ:** Message broker, clustering, federation.
  - **Ejabberd:** XMPP server, millions of users.
  - **Klarna:** Payment, high availability.
  - **Discord (backend):** Elixir + Erlang, 5M+ concurrent users.
  - **AdTech/Messaging/Telecom:** Billing, SMS gateway, diameter.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Erlang chậm vì dynamic typing.** BEAM JIT (HiPE) + per-process GC + async message passing → throughput cao cho I/O-bound, soft real-time. CPU-bound → dùng NIF (Native Implemented Function) Rust/C.
- **Mailbox unbounded = an toàn.** Producer nhanh hơn consumer → mailbox explode → OOM. Dùng `gen_server:call` (sync backpressure) hoặc bounded mailbox library.
- **Hot swap = dễ dàng.** Cần tuân thủ `code_change/3`, state migration, schema evolution. Không phải free lunch.
- **Distribution = magic.** Network partition, latency, partial failure vẫn áp dụng. Erlang giúp manage, không loại bỏ complexity.
- **Câu hỏi tự kiểm:** (1) Process này có crash thì supervisor restart đúng không? (2) Mailbox có bounded/backpressure không? (3) Hot swap có test state migration không? (4) Có dùng NIF cho CPU-bound không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Actor Model]], [[Fault Tolerance]], [[Concurrency]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[OTP (Open Telecom Platform)]]
  - [[BEAM VM]]
  - [[Elixir]]
  - [[GenServer]]
  - [[Supervision Tree]]
  - [[Process Link]]
  - [[Monitor]]
  - [[Let It Crash]]
  - [[Akka]]
  - [[Goroutine]]
  - [[Smalltalk]]

## Liên kết trong vault

- [[Actor Model]]
- [[OTP (Open Telecom Platform)]]
- [[BEAM VM]]
- [[Elixir]]
- [[GenServer]]
- [[Supervision Tree]]
- [[Process Link]]
- [[Monitor]]
- [[Let It Crash]]
- [[Akka]]
- [[Goroutine]]
- [[Smalltalk]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Joe Armstrong, *Programming Erlang* (2013).
- Erlang/OTP Documentation: https://erlang.org/doc/
- BEAM Book: https://beam-book.com/
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
