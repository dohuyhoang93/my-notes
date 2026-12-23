---
'@context': null
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222195000'
name: OTP (Open Telecom Platform)
skos:prefLabel: OTP (Open Telecom Platform)
skos:altLabel:
- OTP
- Open Telecom Platform
- Erlang/OTP
skos:definition: 'Bộ thư viện, behaviour, và công cụ chuẩn của **Erlang/OTP** để xây
  dựng hệ thống **phân tán, chịu lỗi, đồng thời lớn, bảo trì không ngừng**. Cung cấp:
  **Behaviour** (GenServer, Supervisor, GenStage, Application), **Supervision Tree**,
  **Release handling** (hot code upgrade), **Logging/Metrics** (logger, telemetry),
  **Database** (Mnesia, ETS, DETS), **Network** (gen_tcp, gen_udp, inet, SSH, SSL),
  **Tooling** (observer, dialyzer, xref, eunit, common_test). Là "batteries included"
  của Erlang.'
skos:inScheme: Computer Science
skos:broader:
- '[[Erlang]]'
- '[[Fault Tolerance]]'
- '[[Actor Model]]'
skos.narrower:
- '[[GenServer]]'
- '[[Supervision Tree]]'
- '[[Application (OTP)]]'
- '[[GenStage]]'
- '[[Mnesia]]'
- '[[ETS/DETS]]'
- '[[Release Handling]]'
skos.related:
- '[[Erlang]]'
- '[[Supervision Tree]]'
- '[[GenServer]]'
- '[[Let It Crash]]'
- '[[Hot Code Swap]]'
- '[[Akka]]'
- '[[BEAM VM]]'
- '[[Elixir]]'
dateCreated: '2026-12-22T19:50:00+07:00'
dateModified: '2026-12-22T19:50:00+07:00'
inLanguage: vi
keywords:
- otp
- open-telecom-platform
- erlang
- behaviour
- genserver
- supervision-tree
- release
- hot-code-swap
- mnesia
- ets
tags:
- otp
- open-telecom-platform
- erlang
- behaviour
- genserver
- supervision-tree
- release
- hot-code-swap
- mnesia
- ets
creativeWorkStatus: growing
skos:narrower:
- '[[GenServer]]'
- '[[Hot Code Swap]]'
- '[[Restart Strategy]]'
- '[[Scheduler (BEAM)]]'
---

# OTP (Open Telecom Platform)

## Định nghĩa cốt lõi (Definition)

**OTP (Open Telecom Platform)** là **framework chuẩn** của **Erlang/OTP** — bộ thư viện, behaviour, design pattern, và tooling để xây dựng hệ thống **phân tán (distributed), chịu lỗi (fault-tolerant), đồng thời lớn (massive concurrency), bảo trì không ngừng (zero-downtime upgrade)**.

Khác với "thư viện thường": OTP định nghĩa **cách tư duy** (design principle) + **công cụ thực thi** (behaviour, tooling) — là "batteries included" của Erlang.

## Trực giác & ẩn dụ

**Hộp công cụ chuẩn cho kiến trúc sư hệ thống:** Không cần tự viết supervision tree, gen_server, release handling, logging, metrics, database, network stack — OTP đã có sẵn, tested ở production (Ericsson, WhatsApp, RabbitMQ, Discord) 30+ năm.

## Giải trừu tượng: 5 trụ cột

### 1. Behaviour (Behaviour Pattern) — Khuôn mẫu thiết kế
```erlang
% GenServer: Generic Server (stateful process)
-behaviour(gen_server).
-export([init/1, handle_call/3, handle_cast/2, handle_info/2, terminate/2, code_change/3]).

% Supervisor: Quản lý vòng đời child
-behaviour(supervisor).
-export([init/1]).

% GenStage: Producer/Consumer với backpressure
-behaviour(gen_stage).

% Application: Đóng gói component có supervision tree
-behaviour(application).
```
- **Behaviour = Callback module + Generic logic.** Generic logic (loop, message handling, supervision) do OTP cung cấp; Developer chỉ implement callback.

### 2. Supervision Tree (Fault Tolerance)
```
Application Supervisor
  ├─ Kernel Supervisor
  │   ├─ Logger
  │   └─ ...
  ├─ SASL Supervisor
  └─ MyApp Supervisor
      ├─ Worker Supervisor (one_for_one)
      │   ├─ GenServer A (permanent)
      │   └─ GenServer B (transient)
      └─ Dynamic Supervisor (simple_one_for_one)
          └─ Worker Pool (spawn on demand)
```
- **Hierarchical isolation:** Crash con không lan cha (trừ escalation).
- **Restart strategy:** `one_for_one`, `one_for_all`, `rest_for_one`, `simple_one_for_one`.

### 3. Release Handling (Hot Code Upgrade)
```erlang
% relup (release upgrade) script
{"1.0.1",
 [{kernel, "8.2", "8.3"}, {stdlib, "3.17", "3.18"}],
 [{add_module, new_module}, {update_module, my_server, {advanced, []}}],
 []}.
```
- **Appup/Relup:** Script upgrade/downgrade phiên bản.
- **Code_change/3:** Callback migrate state giữa version.
- **Zero-downtime:** Process migrate mà không restart VM.

### 4. Distributed Database & Storage
| Component | Mô tả |
|---|---|
| **Mnesia** | Distributed DB (RAM/disc), transactions, fragmentation, replication |
| **ETS (Erlang Term Storage)** | In-memory table, O(1) lookup, per-table ownership, no transactions |
| **DETS** | Disk-based ETS (persistent), limited size (2GB) |
| **Persistent Term** | Erlang 18+, global constant, fast read, slow update (global GC) |

### 5. Tooling & Observability
| Tool | Chức năng |
|---|---|
| **Observer** | GUI: processes, memory, applications, network, trace |
| **Dialyzer** | Static analysis (success typing), tìm bug kiểu dữ liệu |
| **Xref** | Cross reference (call graph, unused function) |
| **EUnit / Common Test** | Unit test / Integration test framework |
| **Telemetry / Prometheus Exporter** | Metrics, tracing, structured logging |
| **Rebar3 / Mix (Elixir)** | Build tool, dependency management, release assembly |

## So sánh: OTP vs Akka vs Spring Boot vs Kubernetes

| Tiêu chí | OTP (Erlang) | Akka (JVM) | Spring Boot | Kubernetes |
|---|---|---|---|---|
| **Supervision** | Native (behaviour) | Library (Akka) | Manual / Actuator | Pod restart policy |
| **Hot upgrade** | Native (relup/appup) | Không (rolling deploy) | Không | Rolling update |
| **Distribution** | Native (cluster, rpc) | Akka Cluster | Spring Cloud / gRPC | Service mesh |
| **Stateful** | GenServer, Mnesia | Akka Persistence | JPA/Redis | StatefulSet |
| **Observability** | Observer, Telemetry | Akka Monitoring | Micrometer | Prometheus/Grafana |
| **Runtime** | BEAM VM | JVM | JVM | Container (any) |

## Ví dụ dẫn chứng: OTP Application

```erlang
% my_app.app.src
{application, my_app,
 [{description, "My OTP Application"},
  {vsn, "1.0.0"},
  {modules, [my_app_sup, my_worker]},
  {registered, [my_app_sup]},
  {applications, [kernel, stdlib, sasl]},
  {mod, {my_app, []}},
  {start_phases, []}]}.

% my_app.erl (Application callback)
-module(my_app).
-behaviour(application).
-export([start/2, stop/1]).

start(_Type, _Args) ->
    my_app_sup:start_link().

stop(_State) ->
    ok.

% my_app_sup.erl (Top supervisor)
-module(my_app_sup).
-behaviour(supervisor).
-export([start_link/0, init/1]).

start_link() -> supervisor:start_link({local, ?MODULE}, ?MODULE, []).

init([]) ->
    {ok, {{one_for_one, 5, 60},
          [#{id => worker_sup, start => {worker_sup, start_link, []},
            restart => permanent, type => supervisor}]}}.
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Erlang`, `Supervision Tree`, `GenServer`, `Let It Crash`, `Hot Code Swap`, `BEAM VM`, `Elixir`, `Akka`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **WhatsApp:** FreeBSD + Erlang/OTP, 2M conn/server, 50 engineers.
  - **RabbitMQ:** Message broker, clustering, federation, quorum queue.
  - **Ejabberd:** XMPP server, Mnesia, clustering.
  - **Discord (Elixir/OTP):** 5M+ concurrent, voice gateway Rust + OTP.
  - **Klarna/Adyen:** Payment, high availability, audit trail.
  - **Grindr/Heroku/Whatsapp:** Large-scale messaging.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **OTP = GenServer.** OTP = **hệ sinh thái đầy đủ** (Behaviour, Supervision, Release, DB, Network, Tooling). GenServer chỉ là một behaviour.
- **Hot upgrade = dễ dàng.** Cần tuân thủ `code_change/3`, state migration, schema evolution, test thoroughly. Không phải free lunch.
- **Mnesia = replacement cho PostgreSQL.** Mnesia = embedded, distributed, Erlang-term DB. Không có SQL, JOIN phức tạp, index phức tạp. Dùng cho state nhỏ, truy cập nhanh, replication đơn giản.
- **OTP chỉ cho Erlang.** Elixir dùng **toàn bộ OTP** (GenServer, Supervisor, Task, Agent, Registry, Phoenix). Gleam cũng target BEAM/OTP.
- **Câu hỏi tự kiểm:** (1) Application có supervision tree đúng không? (2) Restart strategy có phù hợp dependency không? (3) Release upgrade có test `code_change` không? (4) Có dùng Telemetry/Observer cho observability không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Erlang]], [[Fault Tolerance]], [[Actor Model]]
* **Khái niệm hẹp hơn (Narrower):**
  - [[GenServer]]
  - [[Supervision Tree]]
  - [[Application (OTP)]]
  - [[GenStage]]
  - [[Mnesia]]
  - [[ETS/DETS]]
  - [[Release Handling]]
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Erlang]]
  - [[Supervision Tree]]
  - [[GenServer]]
  - [[Let It Crash]]
  - [[Hot Code Swap]]
  - [[Akka]]
  - [[BEAM VM]]
  - [[Elixir]]

## Liên kết trong vault

- [[Erlang]]
- [[Supervision Tree]]
- [[GenServer]]
- [[Let It Crash]]
- [[Hot Code Swap]]
- [[Akka]]
- [[BEAM VM]]
- [[Elixir]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Erlang/OTP Documentation: https://erlang.org/doc/
- Joe Armstrong, *Programming Erlang* (2013).
- Fred Hébert, *Erlang in Anger* (2014).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
