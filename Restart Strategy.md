---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222201500'
name: Restart Strategy
skos:prefLabel: Restart Strategy
skos:altLabel:
- Chiến lược khởi động lại
- Supervisor restart strategy
- Erlang restart strategy
skos:definition: 'Quy tắc của **Supervisor (OTP)** quyết định hành động khi **child
  process crash**. 4 chiến lược: `one_for_one` (chỉ restart child crash), `one_for_all`
  (restart tất cả children), `rest_for_one` (restart crash + children start sau nó),
  `simple_one_for_one` (dynamic worker pool). Kết hợp với `MaxRestart`/`MaxTime` (intensity)
  và `restart type` per child (`permanent`, `transient`, `temporary`).'
skos:inScheme: Computer Science
skos:broader:
- '[[Supervision Tree]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[Fault Tolerance]]'
skos:narrower: []
skos:related:
- '[[Supervision Tree]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[Fault Tolerance]]'
- '[[Let It Crash]]'
- '[[Erlang]]'
- '[[Akka]]'
- '[[GenServer]]'
- '[[Process Link]]'
- '[[Monitor]]'
dateCreated: '2026-12-22T20:15:00+07:00'
dateModified: '2026-12-23T15:10:00+07:00'
inLanguage: vi
keywords:
- restart-strategy
- supervisor
- one-for-one
- one-for-all
- rest-for-one
- simple-one-for-one
- maxrestart
- maxtime
- permanent
- transient
- temporary
tags:
- restart-strategy
- supervisor
- one-for-one
- one-for-all
- rest-for-one
- simple-one-for-one
- maxrestart
- maxtime
- permanent
- transient
- temporary
creativeWorkStatus: growing
---



# Restart Strategy (Chiến lược khởi động lại)

## Định nghĩa cốt lõi (Definition)

**Restart Strategy** là quy tắc của **Supervisor (OTP)** quyết định **hành động khi child process crash**. Định nghĩa trong `init/1` của supervisor:

```erlang
{ok, {{Strategy, MaxRestart, MaxTime}, [ChildSpec, ...]}}.
```

- **Strategy:** 4 loại (xem dưới).
- **MaxRestart / MaxTime (Intensity):** Nếu số restart > `MaxRestart` trong `MaxTime` giây → Supervisor **tự crash** (escalate lên cha).
- **ChildSpec.restart:** `permanent` | `transient` | `temporary` — quyết định child cụ thể có được restart không.

## 4 Chiến lược (Strategy)

### 1. `one_for_one` — Chỉ restart child crash (Mặc định, phổ biến nhất)
```
Child A crash → Restart A
Child B, C không bị ảnh hưởng
```
- **Dùng khi:** Children **độc lập**, không shared state, không dependency chặt.
- **Ví dụ:** Worker pool xử lý request riêng lẻ, connection pool.

### 2. `one_for_all` — Restart **tất cả** children
```
Child A crash → Restart A, B, C (tất cả)
```
- **Dùng khi:** Children có **shared state** hoặc **dependency chặt chẽ** — crash một làm state khác inconsistent.
- **Ví dụ:** Master-worker với shared cache, distributed transaction coordinator.

### 3. `rest_for_one` — Restart crash + children **start sau nó**
```
Children start order: A → B → C
B crash → Restart B, C (A không bị restart)
```
- **Dùng khi:** Khởi tạo **tuần tự**, child sau **phụ thuộc** child trước.
- **Ví dụ:** Database connection → Transaction manager → Query worker.

### 4. `simple_one_for_one` — **Dynamic worker pool** (không static children)
```
Supervisor spec chỉ có 1 child template
Children spawn động: supervisor:start_child(Sup, Args)
```
- **Dùng khi:** Số lượng worker **không biết trước**, thay đổi runtime.
- **Ví dụ:** Connection pool, HTTP handler pool, dynamic task worker.

## Child Restart Type (Per Child)

| Type | Restart khi | Dùng cho |
|---|---|---|
| `permanent` | **Luôn** restart (mặc định) | Worker quan trọng, phải luôn chạy |
| `transient` | Chỉ restart khi **abnormal exit** (≠ `normal`, `shutdown`, `shutdown`) | Worker có thể shutdown bình thường |
| `temporary` | **Không bao giờ** restart | One-off task, fire-and-forget job |

## Intensity Control: `MaxRestart` / `MaxTime`

```erlang
{ok, {{one_for_one, 5, 60}, [...}}.
% MaxRestart = 5, MaxTime = 60s
% Nếu >5 restart trong 60s → Supervisor crash (escalate)
```
- **Mục đích:** Tránh **restart loop** (crash → restart → crash → restart...).
- **Tuning:** Dựa trên MTBF/MTTR mong muốn. Quá thấp → false positive escalate. Quá cao → restart loop kéo dài.

## So sánh: OTP vs Akka

| Tiêu chí | OTP (Erlang) | Akka (JVM) |
|---|---|---|
| **Strategy** | `one_for_one`, `one_for_all`, `rest_for_one`, `simple_one_for_one` | `OneForOneStrategy`, `OneForAllStrategy` (customizable) |
| **Intensity** | `MaxRestart`/`MaxTime` (global) | `maxNrOfRetries`/`withinTimeRange` (per child) |
| **Child type** | `permanent`/`transient`/`temporary` | `Restart`/`Stop`/`Escalate` (directive) |
| **Escalation** | Supervisor crash → parent supervisor | Parent supervisor decides |

## Ví dụ: Cấu hình đầy đủ

```erlang
-module(my_sup).
-behaviour(supervisor).
-export([start_link/0, init/1]).

start_link() -> supervisor:start_link({local, ?MODULE}, ?MODULE, []).

init([]) ->
    {ok, {{one_for_one, 10, 3600},  % 10 restart/giờ
          [
            % Worker quan trọng: luôn restart
            #{id => critical_worker,
              start => {critical_worker, start_link, []},
              restart => permanent,
              shutdown => 5000,
              type => worker},

            % Cache: transient (có thể shutdown bình thường)
            #{id => cache,
              start => {cache, start_link, []},
              restart => transient,
              shutdown => 2000,
              type => worker},

            % One-off task: temporary
            #{id => email_sender,
              start => {email_sender, start_link, []},
              restart => temporary,
              shutdown => 1000,
              type => worker}
          ]}}.
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **`one_for_one` luôn đúng.** Sai — nếu children shared state (ETS table, socket, cache), crash một làm state khác corrupt → cần `one_for_all` hoặc `rest_for_one`.
- **`MaxRestart`/`MaxTime` để default (3/5).** Quá thấp → escalate sớm khi burst error. Quá cao → restart loop kéo dài. Cần tuning theo workload.
- **`temporary` = không quan trọng.** `temporary` = không restart **bao giờ**. Dùng cho one-off job (gửi email, cleanup). Không dùng cho worker dịch vụ.
- **Dynamic worker dùng `simple_one_for_one` nhưng quên `shutdown`.** Worker pool cần `shutdown` timeout hợp lý (ví dụ 5000ms) để graceful shutdown.
- **Câu hỏi tự kiểm:** (1) Children có shared state không? (2) Khởi tạo có tuần tự dependency không? (3) Intensity có tuning theo SLA không? (4) Child type có khớp business criticality không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Supervision Tree]], [[OTP (Open Telecom Platform)]], [[Fault Tolerance]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Supervision Tree]]
  - [[OTP (Open Telecom Platform)]]
  - [[Fault Tolerance]]
  - [[Let It Crash]]
  - [[Erlang]]
  - [[Akka]]
  - [[GenServer]]
  - [[Process Link]]
  - [[Monitor]]

## Liên kết trong vault

- [[Supervision Tree]]
- [[OTP (Open Telecom Platform)]]
- [[Fault Tolerance]]
- [[Let It Crash]]
- [[Erlang]]
- [[Akka]]
- [[GenServer]]
- [[Process Link]]
- [[Monitor]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Erlang/OTP Documentation: Supervisor Behaviour.
- Joe Armstrong, *Programming Erlang* (2013).
- Francesco Cesarini, *Designing for Scalability with Erlang/OTP* (2016).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
