---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222171000'
name: Actor Model
skos:prefLabel: Actor Model
skos:altLabel:
- Actor model
- Mô hình Actor
- Hewitt Actor Model
skos:definition: 'Mô hình tính toán đồng thời (Carl Hewitt, 1973) trong đó **Actor**
  là đơn vị cơ bản: một thực thể cô lập trạng thái, giao tiếp **chỉ qua message passing
  bất đồng bộ**, mỗi actor có mailbox (hàng đợi), xử lý message tuần tự, có thể tạo
  actor mới, gửi message cho actor biết địa chỉ, thay đổi hành vi cho message tiếp
  theo. Triết lý: ''Everything is an Actor'' — tương tự ''Everything is an Object''
  của Kay nhưng cho đồng thời phân tán.'
skos:inScheme: Computer Science
skos:broader:
- '[[Concurrency]]'
- '[[Message Passing]]'
skos:narrower:
- '[[Akka]]'
- '[[Erlang]]'
- '[[GenServer]]'
- '[[Let It Crash]]'
- '[[Mailbox]]'
- '[[Monitor]]'
- '[[Process (Erlang)]]'
- '[[Process Link]]'
- '[[Share-nothing Architecture]]'
- '[[Supervision Tree]]'
- '[[Backpressure]]'
- '[[OTP (Open Telecom Platform)]]'
skos:related:
- '[[Erlang]]'
- '[[Akka]]'
- '[[Message Passing]]'
- '[[Share-nothing Architecture]]'
- '[[Supervision Tree]]'
- '[[Backpressure]]'
- '[[Mailbox]]'
- '[[Process (Erlang)]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Smalltalk]]'
- '[[Alan Kay]]'
dateCreated: '2026-12-22T17:10:00+07:00'
dateModified: '2026-12-22T17:10:00+07:00'
inLanguage: vi
keywords:
- actor-model
- carl-hewitt
- concurrency
- message-passing
- erlang
- akka
- supervision-tree
- backpressure
- share-nothing
tags:
- actor-model
- carl-hewitt
- concurrency
- message-passing
- erlang
- akka
- supervision-tree
- backpressure
- share-nothing
creativeWorkStatus: growing
---



# Actor Model

## Định nghĩa cốt lõi (Definition)

**Actor Model** (Carl Hewitt, 1973; phát triển bởi Erlang/OTP, Akka) là mô hình tính toán đồng thời nơi **Actor** là đơn vị cơ bản:

1. **Cô lập trạng thái:** Mỗi actor có trạng thái riêng, **không chia sẻ bộ nhớ** (share-nothing).
2. **Message Passing bất đồng bộ:** Giao tiếp **chỉ** qua gửi message (fire-and-forget). Không có lời gọi đồng bộ, không có giá trị trả về trực tiếp.
3. **Mailbox:** Message đến được xếp hàng trong mailbox (queue), xử lý **tuần tự** (FIFO) — đảm bảo không race condition trên trạng thái actor.
4. **Hành vi động:** Actor có thể thay đổi hành vi cho message tiếp theo (`become` trong Erlang/Akka).
5. **Tạo actor & gửi message:** Actor có thể spawn actor mới, gửi message cho bất kỳ actor nào biết địa chỉ (PID/ActorRef).
6. **Không có giả định về thứ tự delivery** giữa các actor khác nhau — chỉ đảm bảo ordering per sender-receiver pair (Erlang) hoặc không đảm bảo (Akka default).

**Triết lý:** *"Everything is an Actor"* — tương tự *"Everything is an Object"* của Kay, nhưng mở rộng cho **đồng thời, phân tán, chịu lỗi**.

## Trực giác & ẩn dụ

**Văn phòng bưu chính:** Actor = nhân viên ngồi trong phòng kín (cô lập trạng thái). Mailbox = hộp thư trước cửa. Message = thư. Nhân viên mở thư một cái một (tuần tự), có thể viết thư trả lời (gửi message), tuyển nhân viên mới (spawn), thay đổi quy trình xử lý (become). Không nhân viên nào vào phòng nhân viên khác đọc giấy tờ (no shared memory).

## Giải trừu tượng: 4 tầng cốt lõi

### Tầng 1 — Đơn vị: Actor = State + Behavior + Mailbox
```erlang
% Erlang gen_server skeleton
loop(State) ->
    receive
        {call, From, Msg} ->
            {Reply, NewState} = handle_call(Msg, State),
            From ! {reply, Reply},
            loop(NewState);
        {cast, Msg} ->
            NewState = handle_cast(Msg, State),
            loop(NewState)
    end.
```
- **State:** Immutable data (Erlang term). Thay đổi = trả về `NewState` cho vòng lặp tiếp theo.
- **Behavior:** Pattern match trên message → quyết định action + new state.
- **Mailbox:** Hàng đợi không giới hạn (Erlang) hoặc bounded (Akka).

### Tầng 2 — Giao tiếp: Async Message Passing
```
Sender ───[Message]──→ Mailbox ──[dequeue]──→ Receiver
```
- **Fire-and-forget:** `Pid ! Msg` (Erlang) / `actorRef.tell(msg)` (Akka) — trả về ngay lập tức.
- **Không có return value** — cần *ask pattern* (`?` / `ask`) để request-response, nhưng đó là **hai message** (request + reply), không phải lời gọi đồng bộ.
- **Location transparency:** `Pid` / `ActorRef` hoạt động giống nhau local và remote.

### Tầng 3 — Chịu lỗi: Supervision Tree (Let It Crash)
```
Supervisor
  ├─ Worker A (restart: permanent)
  ├─ Worker B (restart: transient)
  └─ Supervisor B (child supervisor)
       └─ Worker C
```
- **Phân tách:** Code xử lý nghiệp vụ (worker) **không** chứa logic restart/recovery. Supervisor **chỉ** quản lý vòng đời.
- **Chiến lược:** `one_for_one`, `one_for_all`, `rest_for_one` — quyết định ai restart khi một worker crash.
- **Isolation:** Crash của một actor **không lan** sang actor khác (không shared memory).

### Tầng 4 — Backpressure & Flow Control
- **Mailbox unbounded** (Erlang default) → rủi ro OOM nếu producer nhanh hơn consumer.
- **Giải pháp:** Bounded mailbox (Akka), `gen_server:call` (sync backpressure), `max_queue_size`, explicit flow control protocol (TCP-like window), Reactive Streams (Akka Streams).

## Ví dụ dẫn chứng: Counter Actor (Erlang)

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

## So sánh & phân biệt

| Tiêu chí | Actor Model (Erlang/Akka) | Smalltalk (Kay) | CSP/Go (Goroutine) | Thread + Lock |
|---|---|---|---|---|
| **Đơn vị** | Actor (process) | Object | Goroutine | Thread |
| **Giao tiếp** | Async message | Sync message send | Channel (sync/async) | Shared memory + lock |
| **Chia sẻ state** | Không (share-nothing) | Có thể | Có thể (con trỏ) | Có (mặc định) |
| **Đồng thời** | Nhất quán per actor | Sequential per object | Goroutine scheduler | Manual locking |
| **Phân tán** | Native (location transparency) | Phụ thuộc triển khai | Phục vụ qua network | Rất khó |
| **Chịu lỗi** | Supervision tree (let it crash) | Exception handling | panic/recover + context | Manual |
| **Backpressure** | Mailbox/ask pattern/Streams | Caller blocks | Channel blocking/buffer | Condition variable |

## Ứng dụng trong vault & thực tế

- **Trong vault:** related `CSP`, `Goroutine`, `Message Passing`, `Share-nothing Architecture`, `Supervision Tree`, `Backpressure`, `Erlang`, `Akka`, `Phân tích Alan Kay...`.
- **Thực tế:** Erlang/OTP (telecom, WhatsApp, RabbitMQ), Akka (JVM, Akka Cluster, Akka Streams), Orleans (.NET), Pulsar Functions, Cloudflare Workers (actor-like), Microsoft Orleans, Akka.NET.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm Actor = Thread/Object.** Actor có **mailbox**, xử lý tuần tự, **không chia sẻ state**. Thread chia sẻ heap; Object có thể gọi method trực tiếp.
- **Dùng Ask (`?`) quá nhiều.** Ask = request-reply = **đồng bộ hóa** actor → mất lợi thế async. Chỉ dùng khi thực sự cần reply; ưu tiên `tell` + protocol tự thiết kế.
- **Mailbox unbounded = an toàn.** Sai — producer nhanh hơn consumer → OOM. Luôn cân nhắc bounded mailbox hoặc backpressure protocol.
- **Supervision = Try-Catch.** Không. Supervision tách **logic nghiệp vụ** khỏi **logic phục hồi**. Worker crash → Supervisor quyết định restart/escalate/stop.
- **Câu hỏi tự kiểm:** (1) Actor này có state mutable không? (2) Có dùng `tell` thay vì `ask` khi không cần reply? (3) Supervisor strategy có phù hợp không? (4) Mailbox có bounded không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Message Passing]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Erlang]]
  - [[Akka]]
  - [[Message Passing]]
  - [[Share-nothing Architecture]]
  - [[Supervision Tree]]
  - [[Backpressure]]
  - [[Mailbox]]
  - [[Process (Erlang)]]
  - [[CSP (Communicating Sequential Processes)]]
  - [[Goroutine]]
  - [[Smalltalk]]
  - [[Alan Kay]]

## Liên kết trong vault

- [[Erlang]]
- [[Akka]]
- [[Message Passing]]
- [[Share-nothing Architecture]]
- [[Supervision Tree]]
- [[Backpressure]]
- [[CSP (Communicating Sequential Processes)]]
- [[Goroutine]]
- [[Smalltalk]]
- [[Alan Kay]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]
- [[Concurrency]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Carl Hewitt, *Viewing Control Structures as Patterns of Passing Messages* (1973).
- Joe Armstrong, *Programming Erlang* (2007/2013).
- Akka Documentation: https://doc.akka.io
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
