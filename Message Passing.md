---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222174000'
name: Message Passing
skos:prefLabel: Message Passing
skos:altLabel:
- Passing messages
- Gửi thông điệp
- Message-based communication
skos:definition: Phong cách giao tiếp giữa các đơn vị tính toán (object, actor, process,
  thread) nơi **người gửi** đóng gói dữ liệu thành **message** và gửi qua **kênh**
  (channel, mailbox, port), **người nhận** tự quyết định cách xử lý. Khác với **Shared
  Memory** (chia sẻ biến, khóa mutex) và **Remote Procedure Call** (gọi hàm đồng bộ,
  caller biết signature). Là trung tâm của OOP nguyên bản (Kay), Actor Model, CSP.
skos:inScheme: Computer Science
skos:broader:
- '[[Concurrency]]'
- '[[Lập trình hướng đối tượng]]'
skos:narrower:
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[DoesNotUnderstand]]'
- '[[Encapsulation]]'
- '[[Late Binding]]'
- '[[Mailbox]]'
- '[[Reactive Streams]]'
- '[[Backpressure]]'
- '[[Kafka]]'
skos.related:
- '[[Alan Kay]]'
- '[[Smalltalk]]'
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Channel (Go)]]'
- '[[Mailbox]]'
- '[[Shared Memory]]'
- '[[RPC]]'
- '[[Late Binding]]'
- '[[Encapsulation]]'
dateCreated: '2026-12-22T17:40:00+07:00'
dateModified: '2026-12-22T17:40:00+07:00'
inLanguage: vi
keywords:
- message-passing
- communication
- actor-model
- csp
- smalltalk
- alan-kay
- shared-memory
- rpc
tags:
- message-passing
- communication
- actor-model
- csp
- smalltalk
- alan-kay
- shared-memory
- rpc
creativeWorkStatus: growing
---



# Message Passing

## Định nghĩa cốt lõi (Definition)

**Message Passing** (Gửi thông điệp) là mô hình giao tiếp nơi các thành phần **độc lập** trao đổi dữ liệu qua **message** — một gói dữ liệu không biến đổi (immutable) — thay vì truy cập bộ nhớ chung.

Ba trụ cột:
1. **Tách biệt:** Người gửi không truy cập state người nhận.
2. **Tự chủ:** Người nhận **tự quyết định** cách xử lý message (method, pattern match, handler).
3. **Kênh trung gian:** Message đi qua channel, mailbox, port, bus — không con trỏ trực tiếp.

**Khác với:**
- **Shared Memory:** Cùng đọc/ghi biến, cần lock/atomic → race condition, deadlock.
- **RPC (Remote Procedure Call):** Caller biết signature, chờ return value, coupling chặt (synchronous).
- **Function Call:** Cùng address space, stack, caller/callee coupling mạnh.

## Trực giác & ẩn dụ

**Bưu chính vs Chìa khóa phòng:** 
- **Shared memory** = mọi người có chìa khóa phòng nhau, tự vào lấy/đặt đồ → hỗn loạn.
- **Message passing** = gửi thư qua hộp thư. Người gửi không vào được phòng người nhận; người nhận tự quyết định đọc thư khi nào, xử lý thế nào.

## Giải trừu tượng: 4 biến thể chính

### 1. OOP nguyên bản (Smalltalk/Kay) — Sync Message Send
```smalltalk
receiver selector: arg1 with: arg2
"Người gửi block cho đến khi receiver xử lý xong (send-and-wait)"
"Receiver lookup method tại runtime → late binding"
"Không có return value truyền thống — message trả về object (self hoặc object khác)"
```
- **Đồng bộ** (blocking send).
- **Late binding** — method lookup tại runtime.
- **Object = nhận message** — polymorphism tự nhiên.

### 2. Actor Model (Erlang/Akka) — Async Message Passing
```erlang
Pid ! {increment, Ref}.  "Fire-and-forget, non-blocking"
receive
    {increment, Ref} -> NewState = State + 1, Ref ! {ok, NewState}
end.
```
- **Bất đồng bộ** (non-blocking send).
- **Mailbox** = queue (unbounded/bounded).
- **Tuần tự per actor** — không race trên state actor.
- **Location transparency** — PID hoạt động local/remote giống nhau.

### 3. CSP (Go/Hoare) — Channel Rendezvous
```go
ch := make(chan int)  // unbuffered = rendezvous
go func() { ch <- 42 }()  // send block cho đến khi có receiver
val := <-ch  // receive block cho đến khi có sender
```
- **Đồng bộ** (rendezvous) mặc định — sender/receiver **cùng lúc** ready.
- **Buffered channel** = async (giống mailbox nhỏ).
- **Channel first-class** — không địa chỉ process, chỉ channel.

### 4. Event-driven / Pub-Sub — Decoupled Broadcast
```python
# Event bus
bus.publish("order.created", OrderCreatedEvent(order))
# Subscriber đăng ký
bus.subscribe("order.created", handle_order_created)
```
- **One-to-many** (broadcast).
- **Loose coupling** tối đa — publisher không biết subscriber.
- **At-least-once / exactly-once** delivery semantics.

## So sánh bảng

| Đặc điểm | Smalltalk (Kay) | Actor (Erlang/Akka) | CSP (Go) | Pub-Sub | RPC/gRPC | Shared Memory |
|---|---|---|---|---|---|---|
| **Đồng bộ** | Sync (block) | Async | Sync (rendezvous) | Async | Sync | N/A |
| **Kênh** | Implicit (receiver) | Mailbox (PID) | Channel (explicit) | Topic/Bus | Stub/Proxy | Biến chung |
| **Late binding** | ✓ Toàn diện | ✓ (become) | ✗ (static type) | ✓ | ✗ | N/A |
| **Return value** | Object (self) | Không (ask pattern) | Giá trị qua channel | Không | Có | N/A |
| **Phân tán** | Phụ thuộc VM | Native | Không native | Native | Native | Rất khó |
| **Chịu lỗi** | Exception | Supervision tree | panic/recover | Retry/DLQ | Retry/Circuit breaker | Manual |

## Ví dụ dẫn chứng: Cùng một vấn đề — Counter

```smalltalk
"Smalltalk: Sync message, late binding"
counter := Counter new.
counter increment.  "gửi message 'increment'"
counter count.      "gửi message 'count' → 1"
```

```erlang
"Actor: Async message, mailbox, supervision"
CounterPid ! {increment, self()},
receive {ok, Count} -> Count end.
```

```go
"CSP: Channel rendezvous"
ch := make(chan int)
go func() {
    count := 0
    for {
        select {
        case ch <- count:  // send current count
        case count = <-incCh:  // receive increment
        }
    }
}()
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Alan Kay`, `Smalltalk`, `Actor Model`, `CSP`, `Goroutine`, `Late Binding`, `Encapsulation`, `Phân tích Alan Kay...`.
- **Thực tế:** Microservices (message queue: Kafka, RabbitMQ, NATS), Distributed systems (Erlang, Akka, Orleans), Go services (channel), GUI event loop (Qt signals/slots, React event system), Hardware (NoC, AXI), Blockchain (message passing between nodes).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm Message Passing = RPC.** RPC: caller biết signature, chờ return, coupling mạnh. Message passing: sender không biết handler, fire-and-forget (async) hoặc rendezvous (sync), loose coupling.
- **Dùng message passing cho mọi thứ trong cùng process.** Overhead serialization/copy/context switch. Trong cùng process, shared memory + mutex/atomic hoặc function call nhanh hơn. Message passing nổi bật khi **cross boundary** (process, machine, trust domain).
- **Quên backpressure.** Async message passing (Actor mailbox, buffered channel, Kafka) → producer nhanh hơn consumer → OOM/unbounded queue. Luôn thiết kế backpressure (bounded mailbox, credit-based, reactive streams).
- **Câu hỏi tự kiểm:** (1) Message có immutable không? (2) Sender có cần biết handler không? (3) Có backpressure không? (4) Delivery semantics gì (at-most-once, at-least-once, exactly-once)?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Lập trình hướng đối tượng]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Alan Kay]]
  - [[Smalltalk]]
  - [[Actor Model]]
  - [[CSP (Communicating Sequential Processes)]]
  - [[Goroutine]]
  - [[Channel (Go)]]
  - [[Mailbox]]
  - [[Shared Memory]]
  - [[RPC]]
  - [[Late Binding]]
  - [[Encapsulation]]

## Liên kết trong vault

- [[Alan Kay]]
- [[Smalltalk]]
- [[Actor Model]]
- [[CSP (Communicating Sequential Processes)]]
- [[Goroutine]]
- [[Channel (Go)]]
- [[Mailbox]]
- [[Shared Memory]]
- [[Late Binding]]
- [[Encapsulation]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]
- [[Concurrency]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Alan Kay, *The Early History of Smalltalk* (1993).
- Carl Hewitt, *Viewing Control Structures as Patterns of Passing Messages* (1973).
- C.A.R. Hoare, *Communicating Sequential Processes* (1985).
- Joe Armstrong, *Programming Erlang* (2013).
- Go Language Specification.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
