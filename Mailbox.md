---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222191000'
name: Mailbox
skos:prefLabel: Mailbox
skos:altLabel:
- Message queue
- Hộp thư
- Actor mailbox
skos:definition: 'Hàng đợi (queue) chứa message đến dành cho một **Actor** (hoặc process).
  Mỗi actor có **một mailbox**. Message được enqueue khi gửi (send), dequeue khi actor
  xử lý (receive). Đặc trưng: unbounded (mặc định Erlang/Akka) hoặc bounded (backpressure),
  FIFO per-sender, priority mailbox (có thể). Là điểm tích lũy backpressure — producer
  nhanh hơn consumer → mailbox tăng → OOM risk.'
skos:inScheme: Computer Science
skos:broader:
- '[[Actor Model]]'
- '[[Message Passing]]'
skos.narrower: []
skos.related:
- '[[Actor Model]]'
- '[[Message Passing]]'
- '[[Backpressure]]'
- '[[Bounded Buffer]]'
- '[[Erlang]]'
- '[[Akka]]'
- '[[Process (Erlang)]]'
- '[[Supervision Tree]]'
dateCreated: '2026-12-22T19:10:00+07:00'
dateModified: '2026-12-22T19:10:00+07:00'
inLanguage: vi
keywords:
- mailbox
- message-queue
- actor-model
- backpressure
- erlang
- akka
- unbounded
- bounded
tags:
- mailbox
- message-queue
- actor-model
- backpressure
- erlang
- akka
- unbounded
- bounded
creativeWorkStatus: growing
---



# Mailbox (Hộp thư)

## Định nghĩa cốt lõi (Definition)

**Mailbox** (Hộp thư) là **hàng đợi (queue)** chứa các **message đến** dành cho một **Actor** (hoặc process Erlang). Mỗi actor có **duy nhất một mailbox**.

Quy trình:
1. **Sender** gọi `Pid ! Msg` (Erlang) / `actorRef.tell(msg)` (Akka) → message được **enqueue** vào mailbox của receiver.
2. **Receiver** thực hiện `receive` / `handleMessage` → message được **dequeue** và xử lý.
3. Xử lý **tuần tự (FIFO)** — đảm bảo không race condition trên state actor.

## Trực giác & ẩn dụ

**Hộp thư vật lý:** Người gửi bỏ thư vào hộp (enqueue). Người nhận mở hộp, lấy thư ra đọc theo thứ tự (dequeue). Nếu người gửi nhanh hơn người đọc → hộp thư đầy (unbounded) hoặc từ chối thư mới (bounded).

## Giải trừu tượng: 4 biến thể

### 1. Unbounded Mailbox (Mặc định Erlang/Akka)
```erlang
% Erlang: mailbox không giới hạn
Pid ! {msg, Data}.  % Luôn thành công, không block
```
- **Ưu:** Producer không bao giờ block, throughput cao khi consumer kịp.
- **Nhược:** Consumer chậm → mailbox tăng không giới hạn → **OOM**.
- **Erlang:** Large binary (>64KB) được **shared refcounted** (không copy) — giảm memory pressure.

### 2. Bounded Mailbox (Backpressure)
```scala
// Akka: BoundedMailbox (capacity + push-timeout)
val props = Props[Worker]().withMailbox("bounded-mailbox")
```
```hocon
# application.conf
bounded-mailbox {
  mailbox-type = "akka.dispatch.BoundedMailbox"
  mailbox-capacity = 1000
  mailbox-push-timeout-time = 1s
}
```
- **Capacity:** Giới hạn số message (ví dụ 1000).
- **Push timeout:** Sender block tối đa `push-timeout` khi full → sau đó throw exception / return failure.
- **Backpressure:** Tự nhiên ngăn producer quá nhanh.

### 3. Priority Mailbox
```scala
// Akka: PriorityMailbox (so sánh priority)
class PriorityMailbox(settings: ActorSystem.Settings, config: Config)
  extends UnboundedPriorityMailbox(
    PriorityGenerator {
      case HighPriorityMsg => 0
      case NormalMsg => 1
      case LowPriorityMsg => 2
    }
  )
```
- **Use case:** System message (terminate, watch) ưu tiên hơn user message.
- **Risk:** Starvation low-priority message.

### 4. Stash (Tạm trữ message khi busy)
```scala
// Akka: Stash trait
class Worker extends Actor with Stash {
  def receive = {
    case "open" =>
      unstashAll()
      context.become(open)
    case msg => stash()  // lưu tạm khi chưa ready
  }
  def open: Receive = {
    case "close" => context.unbecome()
    case msg => handle(msg)
  }
}
```
- **Stash:** Lưu message khi actor ở trạng thái không xử lý được → `unstashAll()` khi ready.
- **Khác với mailbox:** Stash là buffer **phía actor** (application-level), mailbox là **phía runtime**.

## So sánh: Mailbox vs Channel (CSP/Go)

| Tiêu chí | Mailbox (Actor) | Channel (CSP/Go) |
|---|---|---|
| **Ownership** | Thuộc receiver (actor) | First-class, độc lập |
| **Addressing** | Gửi đến Actor (PID/ActorRef) | Gửi vào Channel |
| **Buffer** | Unbounded (mặc định) | Unbuffered (rendezvous) hoặc Buffered |
| **Backpressure** | Cần bounded mailbox / explicit protocol | Tự nhiên (unbuffered block sender) |
| **Ordering** | FIFO per sender | FIFO per channel |
| **Multiple receivers** | Không (1 actor = 1 mailbox) | Có (multiple goroutine read same channel) |

## Ví dụ dẫn chứng: Mailbox Overflow (Erlang)

```erlang
% Producer nhanh, consumer chậm
producer(Consumer) ->
    lists:foreach(fun(I) -> Consumer ! {data, I} end, lists:seq(1, 10_000_000)),
    ok.

consumer() ->
    receive
        {data, _} -> timer:sleep(10), consumer()  % 10ms/item
    after 1000 -> ok
    end.

% Chạy: producer(spawn(fun consumer/0)).
% Kết quả: Mailbox consumer tăng lên hàng triệu message → VM OOM crash.
```

**Giải pháp:** Bounded mailbox, `gen_server:call` (sync), hoặc explicit flow control.

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Actor Model`, `Message Passing`, `Backpressure`, `Bounded Buffer`, `Erlang`, `Akka`, `Process (Erlang)`, `Supervision Tree`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Erlang/BEAM:** Default unbounded, large binary optimization.
  - **Akka:** Default unbounded, có `BoundedMailbox`, `PriorityMailbox`, `ControlAwareMailbox`.
  - **Orleans:** Activation mailbox, turn-based concurrency.
  - **Pulsar Functions:** Built-in backpressure via bounded queue.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Unbounded mailbox = "không bao giờ block producer = tốt".** Sai — producer nhanh hơn consumer → memory leak → crash toàn bộ VM. Luôn cân nhắc bounded mailbox hoặc sync protocol (`gen_server:call`).
- **Mailbox FIFO = ordering toàn cục.** Chỉ **per-sender FIFO**. Message từ A và B có thể interleaved tùy scheduler.
- **Large message = copy expensive.** Erlang: binary > 64KB = refcounted shared (không copy). Akka: serialization overhead, cân nhắc off-heap (Agrona) hoặc chunking.
- **Câu hỏi tự kiểm:** (1) Mailbox này có bounded không? (2) Consumer có kịp xử lý peak load không? (3) Có priority message cần ưu tiên không? (4) Có dùng stash cho state machine không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Actor Model]], [[Message Passing]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[Message Passing]]
  - [[Backpressure]]
  - [[Bounded Buffer]]
  - [[Erlang]]
  - [[Akka]]
  - [[Process (Erlang)]]
  - [[Supervision Tree]]

## Liên kết trong vault

- [[Actor Model]]
- [[Message Passing]]
- [[Backpressure]]
- [[Bounded Buffer]]
- [[Erlang]]
- [[Akka]]
- [[Process (Erlang)]]
- [[Supervision Tree]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Joe Armstrong, *Programming Erlang* (2013) — Mailbox, Process.
- Akka Documentation: Mailboxes, BoundedMailbox, Stash.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
