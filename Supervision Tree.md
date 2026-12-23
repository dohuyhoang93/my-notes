---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222181000'
name: Supervision Tree
skos:prefLabel: Supervision Tree
skos:altLabel:
- Supervision hierarchy
- Cây giám sát
- Let it crash
- Fault tolerance hierarchy
skos:definition: 'Kiến trúc chịu lỗi (fault tolerance) trong Actor Model (Erlang/OTP,
  Akka) nơi **Supervisor** quản lý vòng đời của **Worker** (actor con). Khi worker
  crash, supervisor quyết định: restart worker, restart all siblings, escalate lên
  supervisor cha, hoặc stop. Tách biệt **logic nghiệp vụ** (worker) khỏi **logic phục
  hồi** (supervisor). Nguyên tắc: "Let it crash" — worker không try-catch, chỉ để
  crash; supervisor lo phần còn lại.'
skos:inScheme: Computer Science
skos:broader:
- '[[Actor Model]]'
- '[[Fault Tolerance]]'
skos:narrower:
- '[[Let It Crash]]'
- '[[Process Link]]'
- '[[Restart Strategy]]'
skos.related:
- '[[Actor Model]]'
- '[[Erlang]]'
- '[[Akka]]'
- '[[Fault Tolerance]]'
- '[[Let It Crash]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[GenServer]]'
- '[[Process Link]]'
- '[[Monitor]]'
- '[[Restart Strategy]]'
- '[[Backpressure]]'
dateCreated: '2026-12-22T18:10:00+07:00'
dateModified: '2026-12-22T18:10:00+07:00'
inLanguage: vi
keywords:
- supervision-tree
- let-it-crash
- fault-tolerance
- erlang
- akka
- otp
- supervisor
- worker
- restart-strategy
- process-link
tags:
- supervision-tree
- let-it-crash
- fault-tolerance
- erlang
- akka
- otp
- supervisor
- worker
- restart-strategy
- process-link
creativeWorkStatus: growing
---



# Supervision Tree (Cây giám sát)

## Định nghĩa cốt lõi (Definition)

**Supervision Tree** là cấu trúc phân cấp quản lý lỗi trong **Actor Model** (Erlang/OTP, Akka). Hai loại actor:
- **Worker:** Chạy logic nghiệp vụ. **Không** bắt exception — để crash khi gặp lỗi không thể xử lý.
- **Supervisor:** Giám sát worker. Khi worker crash (exit signal), supervisor áp dụng **restart strategy** quyết định hành động.

**Nguyên tắc cốt lõi:** *"Let it crash"* — tách **logic nghiệp vụ** (worker) khỏi **logic phục hồi** (supervisor). Worker viết code "happy path"; supervisor viết code "failure path".

## Trực giác & ẩn dụ

**Tổ chức quân sự:** Chiến binh (worker) chiến đấu, nếu bị thương/tử vong → chỉ huy (supervisor) quyết định: thay người mới (restart), rút toàn bộ tiểu đội (restart all), báo cáo cấp trên (escalate), hoặc bỏ vị trí (stop). Chiến binh **không** tự quyết định logistics y tế.

## Giải trừu tượng: 4 tầng

### Tầng 1 — Link & Exit Signal: Cơ chế phát hiện crash
```erlang
% Erlang: link = hai chiều, monitor = một chiều
spawn_link(fun worker/0).  % link: nếu worker crash → supervisor nhận exit signal
spawn_monitor(fun worker/0). % monitor: supervisor nhận {'DOWN', Ref, process, Pid, Reason}

% Exit signal: {'EXIT', FromPid, Reason}
% Reason = normal | shutdown | {error, Term} | killed | ...
```
- **Link:** Hai chiều, bất đối xứng. Một crash → kia nhận signal (nếu không trapping exits).
- **Trap exit:** `process_flag(trap_exit, true)` → supervisor nhận exit signal như message thường (`{'EXIT', Pid, Reason}`) thay vì bị kill theo.

### Tầng 2 — Restart Strategy: Quyết định khi worker crash
```erlang
% Supervisor spec (Erlang/OTP)
{Strategy, MaxRestart, MaxTime} = {one_for_one, 5, 60}.
ChildSpec = #{id => worker, start => {worker, start_link, []},
              restart => permanent, shutdown => 5000, type => worker}.
```
| Strategy | Hành động | Khi nào dùng |
|---|---|---|
| `one_for_one` | Chỉ restart worker crash | Worker độc lập, không shared state |
| `one_for_all` | Restart **tất cả** children | Worker có shared state / dependency chặt |
| `rest_for_one` | Restart worker crash + **các worker start sau nó** | Khởi tạo tuần tự, worker sau phụ thuộc worker trước |
| `simple_one_for_one` | Dynamic children (worker pool) | Worker pool, connection pool |

**Restart type (per child):**
- `permanent` — luôn restart (default).
- `transient` — restart chỉ khi crash abnormal (không `normal`, `shutdown`).
- `temporary` — **không** restart bao giờ.

### Tầng 3 — Escalation: Khi supervisor cũng thất bại
```
Worker crash → Supervisor restart (≤ MaxRestart/MaxTime)
  → Vượt ngưỡng → Supervisor tự crash (exit {shutdown, ...})
  → Supervisor cha nhận exit signal → áp dụng strategy của nó
  → ... → Root supervisor (Application/VM) → quyết định cuối
```
- **Error kernel:** Phần code **không được phép crash** (root supervisor, kernel). Càng nhỏ càng tốt.
- **Isolation:** Crash ở nhánh này **không lan** sang nhánh khác (nhờ share-nothing).

### Tầng 4 — Application & Release: Triển khai production
```erlang
% Application callback
start(_Type, _Args) -> Supervisor.start_link({local, ?MODULE}, ?MODULE, []).

% Release: boot script, heart (watchdog), distributed supervision
% Akka: ActorSystem, Guardian Actor (/system, /user), Cluster Sharding
```
- **Root supervisor** = Application supervisor.
- **Heart (Erlang)** / **Watchdog (Akka)** = process ngoài VM giám sát VM crash → restart OS process.

## Ví dụ dẫn chứng: Supervisor spec (Erlang)

```erlang
-module(my_sup).
-behaviour(supervisor).
-export([start_link/0, init/1]).

start_link() -> supervisor:start_link({local, ?MODULE}, ?MODULE, []).

init([]) ->
    {ok, {{one_for_one, 5, 60},  % Strategy: restart riêng lẻ, max 5 lần/60s
          [
            % Worker 1: permanent, restart luôn
            #{id => cache, start => {cache, start_link, []},
              restart => permanent, shutdown => 5000, type => worker},
            % Worker 2: transient, chỉ restart khi abnormal
            #{id => db_conn, start => {db_conn, start_link, []},
              restart => transient, shutdown => 5000, type => worker},
            % Worker 3: temporary, không restart (fire-and-forget task)
            #{id => email_sender, start => {email_sender, start_link, []},
              restart => temporary, shutdown => 5000, type => worker}
          ]}}.
```

## So sánh & phân biệt

| Tiêu chí | Supervision Tree (Erlang/Akka) | Try-Catch (Traditional) | Circuit Breaker | Kubernetes Restart |
|---|---|---|---|---|
| **Tách logic** | Worker/Supervisor tách hẳn | Lẫn nhau trong cùng function | Client-side / proxy | Infrastructure-level |
| **Granularity** | Per actor (fine-grained) | Per function/block | Per service/endpoint | Per pod/container |
| **State recovery** | Worker state mất (crash) → supervisor quyết định | Bắt exception, có thể recover local state | Không recover state | Pod state mất (emptyDir) |
| **Isolation** | Share-nothing → crash không lan | Shared memory → corrupt state có thể lan | Network isolation | Namespace/cgroup isolation |
| **Escalation** | Tự động lên cây | Manual rethrow | Manual/Config | Manual/Operator |
| **Philosophy** | "Let it crash" (failure is normal) | "Handle all errors" | "Fail fast" | "Cattle not pets" |

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Actor Model`, `Erlang`, `Akka`, `Fault Tolerance`, `Let It Crash`, `OTP`, `GenServer`, `Process Link`, `Monitor`, `Restart Strategy`, `Backpressure`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Erlang/OTP:** Telecom switches (99.9999999% uptime), WhatsApp, RabbitMQ, Ejabberd.
  - **Akka:** Akka Cluster, Akka Persistence, Akka Streams, Lagom, Play Framework.
  - **Kubernetes:** Pod restart policy, liveness/readiness probe (inspired by supervision).
  - **Cloudflare Workers / AWS Lambda:** Function-level isolation + restart.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Worker try-catch mọi thứ.** Sai — worker nên crash khi không biết xử lý. Try-catch chỉ cho lỗi *mong đợi, có thể recover cục bộ* (validation, transient network).
- **Supervisor làm quá nhiều logic.** Supervisor chỉ quản lý vòng đời (restart/stop/escalate). Logic business, recovery state phức tạp → delegate cho worker khác hoặc separate recovery actor.
- **MaxRestart/MaxTime quá lớn.** → Supervisor restart vô tận, treo hệ thống. Nên tính toán dựa trên MTBF/MTTR mong muốn.
- **Shared state giữa worker.** Vi phạm share-nothing → crash một worker làm hỏng state worker khác. Dùng separate process/ETS/Database cho shared state.
- **Câu hỏi tự kiểm:** (1) Worker này có crash khi nên crash không? (2) Supervisor strategy có phù hợp dependency giữa workers không? (3) MaxRestart/MaxTime có thực tế không? (4) Có shared state nào cần tách riêng không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Actor Model]], [[Fault Tolerance]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[Erlang]]
  - [[Akka]]
  - [[Fault Tolerance]]
  - [[Let It Crash]]
  - [[OTP (Open Telecom Platform)]]
  - [[GenServer]]
  - [[Process Link]]
  - [[Monitor]]
  - [[Restart Strategy]]
  - [[Backpressure]]

## Liên kết trong vault

- [[Actor Model]]
- [[Erlang]]
- [[Akka]]
- [[Fault Tolerance]]
- [[Let It Crash]]
- [[OTP (Open Telecom Platform)]]
- [[GenServer]]
- [[Process Link]]
- [[Monitor]]
- [[Restart Strategy]]
- [[Backpressure]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Joe Armstrong, *Programming Erlang* (2013), Chapter "Supervision".
- Erlang/OTP Design Principles: Supervisor Behaviour.
- Akka Documentation: Fault Tolerance, Supervision.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
