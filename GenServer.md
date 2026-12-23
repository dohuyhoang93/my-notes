---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222195500'
name: GenServer
skos:prefLabel: GenServer
skos:altLabel:
- Generic Server
- Erlang GenServer
- OTP GenServer
skos:definition: Behaviour (khuôn mẫu) chuẩn của **OTP** cho **process có trạng thái
  (stateful)** — xử lý request đồng bộ (`call`), message bất đồng bộ (`cast`), event
  hệ thống (`info`), quản lý vòng đời (`init`, `terminate`, `code_change`). Tách biệt
  **logic nghiệp vụ** (callback) khỏi **logic generic** (message loop, error handling,
  supervision). Là building block phổ biến nhất trong Erlang/Elixir.
skos:inScheme: Computer Science
skos:broader:
- '[[OTP (Open Telecom Platform)]]'
- '[[Actor Model]]'
- '[[Erlang]]'
skos.narrower: []
skos.related:
- '[[OTP (Open Telecom Platform)]]'
- '[[Erlang]]'
- '[[Actor Model]]'
- '[[Supervision Tree]]'
- '[[GenStage]]'
- '[[Agent (Elixir)]]'
- '[[Process (Erlang)]]'
- '[[Mailbox]]'
- '[[Message Passing]]'
dateCreated: '2026-12-22T19:55:00+07:00'
dateModified: '2026-12-22T19:55:00+07:00'
inLanguage: vi
keywords:
- genserver
- otp
- behaviour
- callback
- call
- cast
- stateful-process
- erlang
- elixir
tags:
- genserver
- otp
- behaviour
- callback
- call
- cast
- stateful-process
- erlang
- elixir
creativeWorkStatus: growing
---



# GenServer (Generic Server)

## Định nghĩa cốt lõi (Definition)

**GenServer** (Generic Server) là **behaviour** chuẩn của **OTP** cho **process có trạng thái (stateful process)**. Cung cấp khung sẵn:
- **Message loop** (receive loop) generic.
- **Request/Response đồng bộ:** `call/2`, `call/3` (client block cho đến reply/timeout).
- **Fire-and-forget bất đồng bộ:** `cast/2` (client không chờ).
- **System event:** `handle_info/2` (timeout, exit signal, monitor DOWN).
- **Lifecycle:** `init/1`, `terminate/2`, `code_change/3` (hot upgrade).
- **Error handling:** Crash → Supervisor restart (theo strategy).

Tách biệt: **Logic generic** (OTP) vs **Logic nghiệp vụ** (callback module).

## Trực giác & ẩn dụ

**Nhân viên quầy thủ tục:** Khách gửi yêu cầu (`call`) → nhân viên xử lý → trả kết quả. Khách gửi đơn không cần trả lời (`cast`) → nhân viên xử lý nền. Hệ thống gửi thông báo (`info`) → nhân viên phản ứng. Nhân viên ốm (crash) → quản lý (supervisor) tuyển người mới,交接 state (nếu persistent).

## Giải trừu tượng: 6 Callback cốt lõi

```erlang
-behaviour(gen_server).

% 1. Khởi tạo
init(Args) -> {ok, State} | {ok, State, Timeout} | {ok, State, hibernate} | {stop, Reason} | ignore.

% 2. Đồng bộ (Request-Reply) — Client block
handle_call(Request, From, State) ->
    {reply, Reply, NewState} |
    {reply, Reply, NewState, Timeout} |
    {noreply, NewState} |
    {noreply, NewState, Timeout} |
    {stop, Reason, Reply, NewState} |
    {stop, Reason, NewState}.

% 3. Bất đồng bộ (Fire-and-forget) — Client không chờ
handle_cast(Request, State) ->
    {noreply, NewState} |
    {noreply, NewState, Timeout} |
    {stop, Reason, NewState}.

% 4. System event (timeout, DOWN, EXIT)
handle_info(Info, State) ->
    {noreply, NewState} |
    {noreply, NewState, Timeout} |
    {stop, Reason, NewState}.

% 5. Kết thúc (cleanup)
terminate(Reason, State) -> ok.

% 6. Hot code upgrade
code_change(OldVsn, State, Extra) -> {ok, NewState}.
```

## Client API

```erlang
% Khởi động
gen_server:start_link({local, Name}, Module, Args, Options) -> {ok, Pid} | {error, Reason}.

% Đồng bộ: call/2,3 (block cho đến reply/timeout)
gen_server:call(Pid, Request) -> Reply.
gen_server:call(Pid, Request, Timeout) -> Reply.

% Bất đồng bộ: cast/2 (non-blocking)
gen_server:cast(Pid, Request) -> ok.

% Multi-call: gọi nhiều server cùng lúc
gen_server:multi_call(Nodes, Name, Request) -> {Replies, BadNodes}.

% Introspection
gen_server:reply(From, Reply) -> true.  % Reply thủ công (async reply)
```

## Ví dụ đầy đủ: Counter với Supervision

```erlang
-module(counter).
-behaviour(gen_server).
-export([start_link/0, increment/1, get/1, reset/1]).
-export([init/1, handle_call/3, handle_cast/2, handle_info/2, terminate/2, code_change/3]).

%% Client API
start_link() -> gen_server:start_link({local, ?MODULE}, ?MODULE, [], []).
increment(Pid) -> gen_server:cast(Pid, increment).
get(Pid) -> gen_server:call(Pid, get).
reset(Pid) -> gen_server:cast(Pid, reset).

%% Callbacks
init([]) -> {ok, #{count => 0}}.

handle_call(get, _From, State) ->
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

## So sánh: GenServer vs Akka Actor vs Go Channel vs Raw Process

| Tiêu chí | GenServer (OTP) | Akka Typed Actor | Go Channel + Struct | Raw `spawn` + `receive` |
|---|---|---|---|---|
| **Boilerplate** | Thấp (callback) | Trung bình (Behavior) | Thấp (struct + func) | Cao (manual loop) |
| **Call/Cast** | Native (`call`/`cast`) | Native (`ask`/`tell`) | Manual (channel pair) | Manual |
| **Supervision** | Tích hợp (Supervisor) | Tích hợp (Supervisor) | Manual (recover) | Manual |
| **Hot upgrade** | Native (`code_change`) | Không | Không | Manual |
| **Timeout** | Built-in (`call` timeout) | Built-in (`ask` timeout) | `context.WithTimeout` | Manual `after` |
| **State management** | Explicit `State` param | Explicit `Behavior` param | Struct field | Loop variable |
| **Testing** | `gen_server:call` test | `TestKit` / `TestProbe` | Unit test | Integration test |

## GenStage: GenServer + Backpressure

```erlang
% Producer
-behaviour(gen_stage).
handle_demand(Demand, State) ->
    Events = produce(Demand, State),
    {noreply, Events, NewState}.

% Consumer
handle_events(Events, _From, State) ->
    processed = process(Events),
    {noreply, [], NewState}.

% ConsumerProducer (transform)
handle_events(Events, _From, State) ->
    transformed = transform(Events),
    {noreply, transformed, NewState}.
```
- **Demand-driven:** Consumer gửi `demand` → Producer emit ≤ demand.
- **Backpressure native:** Không unbounded mailbox.

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `OTP`, `Erlang`, `Actor Model`, `Supervision Tree`, `GenStage`, `Process (Erlang)`, `Mailbox`, `Message Passing`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Phoenix/Elixir:** `GenServer` = `Agent`, `Task`, `Registry`, `DynamicSupervisor`.
  - **RabbitMQ:** Mỗi queue/connection = GenServer.
  - **Ejabberd:** Session, room, router = GenServer.
  - **Riak/KV:** Vnode = GenServer.
  - **Phoenix Channels:** Channel process = GenServer.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **GenServer = mọi process.** Không — dùng `Task` cho one-off job, `Agent` cho simple state, `GenStage` cho stream, `DynamicSupervisor` cho worker pool. GenServer cho **stateful, long-running, supervised**.
- **`handle_call` luôn reply ngay.** Có thể **async reply**: `{noreply, State}` → sau đó `gen_server:reply(From, Reply)`. Dùng cho slow operation (offload).
- **State quá lớn.** GenServer state lưu trong heap process. State lớn → GC pressure, message copy chậm. Dùng ETS/Mnesia/external DB cho state lớn.
- **Blocking trong callback.** `handle_call`/`handle_cast`/`handle_info` chạy trên **mailbox process** — blocking ở đây block toàn bộ process (không nhận message khác). Dùng `Task`/`GenStage`/offload cho blocking I/O.
- **Câu hỏi tự kiểm:** (1) Call hay Cast phù hợp hơn? (2) Timeout có set hợp lý không (5s default)? (3) State có quá lớn không? (4) Có blocking call trong callback không? (5) `terminate` có cleanup resource không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[OTP (Open Telecom Platform)]], [[Actor Model]], [[Erlang]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[OTP (Open Telecom Platform)]]
  - [[Erlang]]
  - [[Actor Model]]
  - [[Supervision Tree]]
  - [[GenStage]]
  - [[Agent (Elixir)]]
  - [[Process (Erlang)]]
  - [[Mailbox]]
  - [[Message Passing]]

## Liên kết trong vault

- [[OTP (Open Telecom Platform)]]
- [[Erlang]]
- [[Actor Model]]
- [[Supervision Tree]]
- [[GenStage]]
- [[Agent (Elixir)]]
- [[Process (Erlang)]]
- [[Mailbox]]
- [[Message Passing]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Erlang/OTP Documentation: `gen_server`.
- Joe Armstrong, *Programming Erlang* (2013).
- Francesco Cesarini, Steve Vinoski, *Designing for Scalability with Erlang/OTP* (2016).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
