---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222200000'
name: Let It Crash
skos:prefLabel: Let It Crash
skos:altLabel:
- Crash early
- Fail fast
- Để nó sập
- Sập thì sập
skos:definition: 'Triết lý thiết kế trong **Erlang/OTP** và **Actor Model**: **Worker
  process không bắt exception (try-catch) cho lỗi không mong đợi** — để process crash,
  **Supervisor** lo việc restart/escalate. Tách biệt: **Logic nghiệp vụ (happy path)**
  ở Worker, **Logic phục hồi (failure path)** ở Supervisor. Giảm complexity worker,
  tập trung fault tolerance ở nơi đúng chỗ.'
skos:inScheme: Computer Science
skos:broader:
- '[[Supervision Tree]]'
- '[[Fault Tolerance]]'
- '[[Actor Model]]'
skos:narrower: []
skos:related:
- '[[Supervision Tree]]'
- '[[Fault Tolerance]]'
- '[[Actor Model]]'
- '[[Erlang]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[GenServer]]'
- '[[Akka]]'
- '[[Process Link]]'
- '[[Monitor]]'
- '[[Restart Strategy]]'
dateCreated: '2026-12-22T20:00:00+07:00'
dateModified: '2026-12-23T15:10:00+07:00'
inLanguage: vi
keywords:
- let-it-crash
- crash-early
- fail-fast
- supervision
- fault-tolerance
- erlang
- otp
- actor-model
tags:
- let-it-crash
- crash-early
- fail-fast
- supervision
- fault-tolerance
- erlang
- otp
- actor-model
creativeWorkStatus: growing
---



# Let It Crash

## Định nghĩa cốt lõi (Definition)

**Let It Crash** (Để nó sập / Crash Early) là triết lý cốt lõi của **Erlang/OTP** và **Actor Model**:

> **Worker không try-catch lỗi không mong đợi — để process crash. Supervisor chịu trách nhiệm restart/escalate.**

Tách biệt rõ ràng:
- **Worker (Logic nghiệp vụ - Happy path):** Chỉ code "nếu mọi thứ tốt đẹp". Không `try-catch` cho `badmatch`, `throw`, `error`, `exit`.
- **Supervisor (Logic phục hồi - Failure path):** Xác định: restart worker này? restart all sibling? escalate lên cha? stop?

## Trực giác & ẩn dụ

**Nhân viên bán hàng vs Quản lý cửa hàng:**
- **Nhân viên (Worker):** Bán hàng, tư vấn, thu tiền. Nếu gặp tình huống không biết xử lý (khách cãi nhau, hệ thống lỗi) → **gọi quản lý** (crash → exit signal).
- **Quản lý (Supervisor):** Quyết định: đổi nhân viên mới (restart), đóng cửa tạm (stop all), báo cáo chủ chuỗi (escalate).

**Không phải:** "Viết code kém chất lượng". Là: **"Viết code tập trung vào happy path, để infrastructure lo failure path."**

## Giải trừu tượng: 4 nguyên tắc

### 1. Tách biệt Concern (Separation of Concerns)
```erlang
% Worker: CHỈ happy path
handle_call(increment, _From, State) ->
    % Không check State =:= undefined, không try-catch
    {reply, ok, State + 1}.

% Supervisor: CHỈ failure path
init([]) ->
    {ok, {{one_for_one, 5, 60},
          [#{id => worker, start => {worker, start_link, []},
            restart => permanent, shutdown => 5000, type => worker}]}}.
```

### 2. Failure Detection: Link + Trap Exit
```erlang
% Supervisor link tới Worker (spawn_link)
Pid = spawn_link(fun worker/0).

% Supervisor trap exit: biến crash thành message
process_flag(trap_exit, true).
% Khi Worker crash: Supervisor nhận {'EXIT', Pid, Reason} thay vì bị kill
```

### 3. Restart Strategy (Supervisor Decision)
| Strategy | Hành động | Khi nào |
|---|---|---|
| `one_for_one` | Chỉ restart worker crash | Worker độc lập |
| `one_for_all` | Restart **tất cả** children | Shared state, dependency chặt |
| `rest_for_one` | Restart crash + worker start sau nó | Khởi tạo tuần tự, phụ thuộc |
| `simple_one_for_one` | Dynamic worker pool | Worker pool, connection pool |

### 4. Escalation (Khi Supervisor cũng fail)
```
Worker crash → Supervisor restart (≤ MaxR/MaxT)
  → Vượt ngưỡng → Supervisor tự crash (exit shutdown)
  → Supervisor cha nhận EXIT → apply strategy của nó
  → ... → Root supervisor → Application/VM decide
```

## So sánh: Let It Crash vs Try-Catch vs Circuit Breaker

| Tiêu chí | Let It Crash (Erlang/OTP) | Try-Catch (Traditional) | Circuit Breaker |
|---|---|---|---|
| **Logic lỗi ở đâu** | Supervisor (tách biệt) | Lẫn trong business logic | Client/Proxy |
| **Granularity** | Per process (fine) | Per function/block | Per service/endpoint |
| **State recovery** | Worker state mất → restart fresh | Có thể recover local state | Không recover state |
| **Isolation** | Share-nothing → crash không lan | Shared memory → corrupt state có thể lan | Network isolation |
| **Code clarity** | Worker clean (happy path only) | Nhiều try-catch lồng nhau | Clean business logic |

## Ví dụ: Worker không try-catch

```erlang
% SAI: Worker try-catch mọi thứ
bad_worker() ->
    receive
        {divide, A, B} ->
            try A / B catch
                error:badarith -> {error, div_by_zero}
            end
    end.

% ĐÚNG: Worker để crash, Supervisor lo
good_worker() ->
    receive
        {divide, A, B} ->
            Result = A / B,  % Crash nếu B = 0 (badarith)
            Result
    end.

% Supervisor: restart worker, client retry
% Client: gen_server:call(Worker, {divide, 10, 0}) -> timeout -> retry
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Supervision Tree`, `Fault Tolerance`, `Actor Model`, `Erlang`, `OTP`, `GenServer`, `Akka`, `Process Link`, `Monitor`, `Restart Strategy`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Erlang/OTP:** 99.9999999% uptime (AXD301 switch).
  - **Kubernetes:** Pod crash → kubelet restart (tương tự Let It Crash tại infra level).
  - **Cloudflare Workers / AWS Lambda:** Function crash → platform restart invocation.
  - **Chaos Engineering:** Inject crash → verify supervisor/restart works.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Let It Crash = "viết code bẩn, để nó sập".** Sai — code vẫn phải đúng, validated input, handle *expected* error (validation, transient network). Chỉ *unexpected* error (bug, hardware fault, resource exhaustion) mới để crash.
- **Worker không bao giờ try-catch.** Sai — `try-catch` dùng cho **expected, recoverable** error: validation, transient network (retry), protocol error. Không dùng cho `badmatch`, `throw`, `error` từ bug logic.
- **Supervisor làm quá nhiều.** Supervisor chỉ: restart/stop/escalate. Logic recovery phức tạp (replay event, compensate) → delegate cho worker khác hoặc separate recovery process.
- **Câu hỏi tự kiểm:** (1) Worker này có crash khi nên crash không? (2) Supervisor strategy có phù hợp dependency không? (3) MaxRestart/MaxTime có thực tế không? (4) Có shared state nào cần tách riêng không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Supervision Tree]], [[Fault Tolerance]], [[Actor Model]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Supervision Tree]]
  - [[Fault Tolerance]]
  - [[Actor Model]]
  - [[Erlang]]
  - [[OTP (Open Telecom Platform)]]
  - [[GenServer]]
  - [[Akka]]
  - [[Process Link]]
  - [[Monitor]]
  - [[Restart Strategy]]

## Liên kết trong vault

- [[Supervision Tree]]
- [[Fault Tolerance]]
- [[Actor Model]]
- [[Erlang]]
- [[OTP (Open Telecom Platform)]]
- [[GenServer]]
- [[Akka]]
- [[Process Link]]
- [[Monitor]]
- [[Restart Strategy]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Joe Armstrong, *Programming Erlang* (2013) — "Let It Crash".
- Erlang/OTP Design Principles: Supervisor Behaviour.
- Fred Hébert, *Erlang in Anger* (2014).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
