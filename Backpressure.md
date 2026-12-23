---
'@context': null
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222182000'
name: Backpressure
skos:prefLabel: Backpressure
skos:altLabel:
- Flow control
- Kiềm áp ngược
- Điều khiển luồng
- Back-pressure
skos:definition: 'Cơ chế **người tiêu dùng (consumer) báo cho người sản xuất (producer)
  biết "tôi đang bận, hãy chậm lại"** để tránh tràn bộ đệm (buffer overflow), OOM,
  hoặc tình trạng unbounded queue. Trong async message passing (Actor mailbox, buffered
  channel, Kafka, Reactive Streams): producer nhanh hơn consumer → mailbox/queue tăng
  không giới hạn → crash. Backpressure = tín hiệu ngược (credit, window, pause, NACK)
  buộc producer chậm lại hoặc dừng.'
skos:inScheme: Computer Science
skos:broader:
- '[[Concurrency]]'
- '[[Message Passing]]'
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
skos:narrower:
- '[[Reactive Streams]]'
- '[[Bounded Buffer]]'
- '[[Flow Control]]'
- '[[TCP Flow Control]]'
skos.related:
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Goroutine]]'
- '[[Channel (Go)]]'
- '[[Reactive Streams]]'
- '[[ReactiveX]]'
- '[[Kafka]]'
- '[[TCP Flow Control]]'
- '[[Supervision Tree]]'
- '[[Mailbox]]'
- '[[Bounded Buffer]]'
- '[[Flow Control]]'
dateCreated: '2026-12-22T18:20:00+07:00'
dateModified: '2026-12-22T18:20:00+07:00'
inLanguage: vi
keywords:
- backpressure
- flow-control
- reactive-streams
- actor-model
- csp
- channel
- mailbox
- bounded-buffer
- kafka
- tcp
tags:
- backpressure
- flow-control
- reactive-streams
- actor-model
- csp
- channel
- mailbox
- bounded-buffer
- kafka
- tcp
creativeWorkStatus: growing
---

# Backpressure (Kiềm áp ngược)

## Định nghĩa cốt lõi (Definition)

**Backpressure** (Kiềm áp ngược / Flow Control) là cơ chế **consumer báo cho producer** biết "tôi đang không kịp xử lý, hãy chậm lại". Vấn đề cốt lõi: **producer nhanh hơn consumer** → message tích lũy trong mailbox/queue/buffer → **unbounded growth** → OOM, latency spike, crash.

Khác với **blocking call** (sync RPC): caller tự chờ callee. Backpressure hoạt động trong **async system** nơi producer không chờ (fire-and-forget), cần tín hiệu ngược tường minh.

## Trực giác & ẩn dụ

**Vòi nước và chai:** Producer = vòi nước mở to. Consumer = người đựng nước vào chai. Nếu vòi nước chảy nhanh hơn người đựng → nước tràn (overflow). Backpressure = người đựng nắm vòi nước (hoặc báo "chậm lại") để cân bằng tốc độ.

**TCP Sliding Window:** Receiver quảng cáo `rwnd` (receive window) = buffer còn trống. Sender không gửi quá `rwnd` byte chưa ACK. Đây là backpressure cổ điển tại tầng transport.

## Giải trừu tượng: 5 cơ chế chính

### 1. Bounded Buffer / Bounded Mailbox (CSP Channel, Akka Bounded Mailbox)
```go
// Go: buffered channel = bounded buffer
ch := make(chan int, 100)  // capacity = 100
go func() { for i := 0; i < 1000; i++ { ch <- i } }()  // block khi full
```
- **Unbuffered channel** (`make(chan int)`) = rendezvous = backpressure **tuyệt đối** (send block cho đến khi receive).
- **Buffered channel** = cho phép burst ≤ capacity, sau đó block.
- **Akka:** `BoundedMailbox` (capacity + push-timeout) thay vì default unbounded.

### 2. Credit-Based / Window-Based (Reactive Streams, TCP, RSocket)
```java
// Reactive Streams (Publisher/Subscriber)
subscriber.onSubscribe(subscription);
subscription.request(100);  // consumer xin 100 item (credit)
publisher.send(items);      // publisher chỉ gửi ≤ requested
// Khi consumer xử lý xong → request thêm
```
- **Credit = số item consumer sẵn sàng nhận.**
- Publisher **không bao giờ** gửi vượt credit.
- Tự nhiên handle: slow consumer → request ít → producer chậm; fast consumer → request nhiều.

### 3. Explicit NACK / Pull-Based (Kafka Consumer, AMQP)
```java
// Kafka: consumer poll, xử lý, commit offset
while (running) {
    ConsumerRecords<String, String> records = consumer.poll(Duration.ofMillis(100));
    for (record : records) { process(record); }
    consumer.commitSync();  // chỉ commit khi xử lý xong
}
// Nếu consumer chậm → poll ít hơn → broker giữ message (retention)
```
- **Pull model:** Consumer chủ động kéo dữ liệu → tự nhiên backpressure (consumer quyết định rate).
- **Offset commit** = acknowledgment. Chưa commit = chưa xử lý xong → broker không xóa.

### 4. Sync Channel / Rendezvous (Go unbuffered, CSP)
```go
ch := make(chan int)  // no buffer
go func() { ch <- 1 }()  // sender block
<-ch  // receiver unblock sender
```
- **Zero buffer** = backpressure hoàn hảo: sender **không thể** chạy nhanh hơn receiver.
- Trade-off: throughput thấp hơn (context switch mỗi message), nhưng an toàn nhất.

### 5. Application-Level Protocol (Custom ACK, Window)
```erlang
% Erlang: explicit ACK protocol
Pid ! {request, Ref, Data},
receive
    {ack, Ref} -> ok;
    {nack, Ref, Reason} -> retry(Reason)
after 5000 -> timeout
end.
```
- **Application-defined** ACK/NACK/Window.
- Linh hoạt nhất nhưng phức tạp: cần handle timeout, retry, ordering, idempotency.

## So sánh 5 cơ chế

| Cơ chế | Ví dụ | Ưu điểm | Nhược điểm |
|---|---|---|---|
| **Bounded Buffer** | Go buffered channel, Akka BoundedMailbox | Đơn giản, tự nhiên block sender | Cần chọn capacity; burst > capacity → block |
| **Credit/Window** | Reactive Streams, TCP, RSocket, gRPC flow control | Mượt mà, thích ứng rate động | Phức tạp implement đúng (credit leak, deadlock) |
| **Pull-Based** | Kafka Consumer, AMQP, GraphQL subscription | Consumer toàn quyền rate | Producer không biết consumer state; latency cao |
| **Sync/Rendezvous** | Go unbuffered channel, CSP | An toàn tuyệt đối, đơn giản | Throughput thấp (context switch mỗi msg) |
| **Explicit Protocol** | Custom ACK/NACK, Erlang gen_server:call | Kiểm soát toàn diện | Phức tạp, dễ bug (timeout, duplicate, ordering) |

## Ví dụ dẫn chứng: Reactive Streams (Java/Project Reactor)

```java
// Publisher: unbounded source (database, file, network)
Flux<Integer> source = Flux.range(1, 1_000_000)
    .publishOn(Schedulers.boundedElastic());  // offload blocking IO

// Subscriber: slow consumer (processing 10 items/sec)
source
    .limitRate(100)  // request 100, then 100 more after 75% consumed
    .flatMap(i -> slowProcess(i), 10)  // concurrency = 10
    .subscribe(
        result -> save(result),
        error -> log.error("Failed", error),
        () -> log.info("Done")
    );
// Backpressure tự động: subscriber.request(n) → publisher chỉ emit n
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Actor Model`, `CSP`, `Goroutine`, `Channel (Go)`, `Reactive Streams`, `ReactiveX`, `Kafka`, `TCP Flow Control`, `Supervision Tree`, `Mailbox`, `Bounded Buffer`, `Flow Control`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Network:** TCP sliding window, QUIC flow control, HTTP/2 stream flow control.
  - **Messaging:** Kafka consumer group, RabbitMQ prefetch, NATS flow control, Pulsar backpressure.
  - **Streaming:** Reactive Streams (Project Reactor, RxJava, Akka Streams), Flink watermark/backpressure, Spark backpressure.
  - **Go:** Channel (buffered/unbuffered), context cancellation, `semaphore` pattern.
  - **Actor:** Akka bounded mailbox, Akka Streams, Orleans grain call queue.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Unbounded mailbox/channel = "an toàn vì có GC".** Sai — GC không giải quyết producer nhanh hơn consumer. Memory tăng → GC pressure → latency spike → OOM kill.
- **Không cần backpressure vì "hệ thống đủ nhanh".** Chỉ cần một spike (GC pause, network hiccup, slow query) → producer vẫn chạy → queue explode. Backpressure là **bảo hiểm**, không phải tối ưu.
- **Credit leak (Reactive Streams).** Subscriber `request(n)` nhưng không xử lý → publisher nghĩ consumer ready → gửi thêm → OOM. Luôn `request` sau khi xử lý xong (hoặc dùng `limitRate`).
- **Deadlock cycle backpressure.** A chờ B, B chờ A qua backpressure channel. Cần timeout, circuit breaker, hoặc thiết kế acyclic flow.
- **Câu hỏi tự kiểm:** (1) Producer có thể nhanh hơn consumer không? (2) Buffer/mailbox có bounded không? (3) Consumer có báo hiệu "chậm lại" không? (4) Có handle timeout/retry cho backpressure protocol không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Message Passing]], [[Actor Model]], [[CSP (Communicating Sequential Processes)]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[CSP (Communicating Sequential Processes)]]
  - [[Goroutine]]
  - [[Channel (Go)]]
  - [[Reactive Streams]]
  - [[ReactiveX]]
  - [[Kafka]]
  - [[TCP Flow Control]]
  - [[Supervision Tree]]
  - [[Mailbox]]
  - [[Bounded Buffer]]
  - [[Flow Control]]

## Liên kết trong vault

- [[Actor Model]]
- [[CSP (Communicating Sequential Processes)]]
- [[Goroutine]]
- [[Channel (Go)]]
- [[Reactive Streams]]
- [[ReactiveX]]
- [[Kafka]]
- [[TCP Flow Control]]
- [[Supervision Tree]]
- [[Mailbox]]
- [[Bounded Buffer]]
- [[Flow Control]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Reactive Streams Specification: https://www.reactive-streams.org/
- TCP RFC 793: Flow Control (sliding window).
- Akka Documentation: Mailboxes, Streams Backpressure.
- Go Blog: *Concurrency is not Parallelism*, *Go Channels*.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
