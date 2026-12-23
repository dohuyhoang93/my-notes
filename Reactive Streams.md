---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222194500'
name: Reactive Streams
skos:prefLabel: Reactive Streams
skos:altLabel:
- Reactive Streams Specification
- Luồng phản ứng
skos:definition: 'Tiêu chuẩn (spec) cho **xử lý luồng bất đồng bộ với backpressure
  không block** (2015). Định nghĩa 4 interface cốt lõi: `Publisher`, `Subscriber`,
  `Subscription`, `Processor`. Nguyên tắc: **Non-blocking backpressure** — Subscriber
  yêu cầu (`request(n)`) số item muốn nhận, Publisher chỉ emit ≤ requested. Tránh
  unbounded buffer, OOM. Triển khai: Project Reactor (Spring), RxJava 2+, Akka Streams,
  Vert.x, Ratpack, SmallRye.'
skos:inScheme: Computer Science
skos:broader:
- '[[Concurrency]]'
- '[[Message Passing]]'
- '[[Backpressure]]'
skos.narrower: []
skos.related:
- '[[ReactiveX]]'
- '[[Project Reactor]]'
- '[[RxJava]]'
- '[[Akka Streams]]'
- '[[Backpressure]]'
- '[[Flow (Java 9+)]]'
- '[[Kafka]]'
- '[[gRPC]]'
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
dateCreated: '2026-12-22T19:45:00+07:00'
dateModified: '2026-12-22T19:45:00+07:00'
inLanguage: vi
keywords:
- reactive-streams
- backpressure
- publisher
- subscriber
- subscription
- processor
- project-reactor
- rxjava
- akka-streams
- flow-api
tags:
- reactive-streams
- backpressure
- publisher
- subscriber
- subscription
- processor
- project-reactor
- rxjava
- akka-streams
- flow-api
creativeWorkStatus: growing
skos:narrower:
- '[[Akka Streams]]'
- '[[ReactiveX]]'
- '[[Graph DSL]]'
---



# Reactive Streams

## Định nghĩa cốt lõi (Definition)

**Reactive Streams** là **tiêu chuẩn (specification)** cho xử lý luồng dữ liệu bất đồng bộ (async stream processing) với **backpressure không block (non-blocking backpressure)** — được công bố 2015 bởi cộng đồng: Lightbend (Akka), Pivotal (Reactor), Netflix (RxJava), Red Hat (Vert.x), Twitter, Oracle.

Vấn đề giải quyết: **Producer nhanh, Consumer chậm** → unbounded queue → OOM. Giải pháp: **Consumer chủ động yêu cầu (pull) dữ liệu** — Publisher chỉ emit khi được allow.

## Trực giác & ẩn dụ

**Vòi nước có van điều khiển:** Publisher = vòi nước. Subscriber = người đựng nước. Van = `Subscription.request(n)`. Người đựng mở van `request(10)` → vòi chảy 10 đơn vị → người đựng xử lý xong → mở van tiếp `request(10)`. Không ai bị tràn nước.

## Giải trừu tượng: 4 Interface cốt lõi

```java
// 1. Publisher: Nguồn dữ liệu
public interface Publisher<T> {
    void subscribe(Subscriber<? super T> s);
}

// 2. Subscriber: Người tiêu dùng
public interface Subscriber<T> {
    void onSubscribe(Subscription s);  // Nhận subscription
    void onNext(T t);                  // Nhận item
    void onError(Throwable t);         // Lỗi
    void onComplete();                 // Hoàn tất
}

// 3. Subscription: Điều khiển luồng (Backpressure handle)
public interface Subscription {
    void request(long n);   // Yêu cầu n item (pull)
    void cancel();          // Hủy subscription
}

// 4. Processor: Cả Publisher lẫn Subscriber (biến đổi luồng)
public interface Processor<T, R> extends Subscriber<T>, Publisher<R> {}
```

**Luồng điều khiển (Protocol):**
```
Publisher.subscribe(Subscriber)
    → Subscriber.onSubscribe(Subscription)
        → Subscriber.request(n)  [Pull: "cho tôi n item"]
            → Publisher.onNext(item) [Push: "này item 1", "này item 2"...]
            → ... (lặp lại request/onNext)
            → Publisher.onComplete() / onError()
```
- **Non-blocking:** `request(n)` không block caller.
- **Asynchronous:** `onNext` có thể gọi từ thread khác.
- **Bounded:** Publisher **không bao giờ** emit > `requested`.

## So sánh: Reactive Streams vs ReactiveX vs CSP/Go vs Actor

| Tiêu chí | Reactive Streams | ReactiveX (RxJava) | CSP/Go Channel | Actor Mailbox |
|---|---|---|---|---|
| **Backpressure** | Native (request/n) | Native (RxJava 2+) | Native (channel block) | Cần bounded mailbox |
| **Model** | Push-pull hybrid | Push-pull (Observable) | Rendezvous/Buffered | Push (async) |
| **Cancel** | `Subscription.cancel()` | `Disposable.dispose()` | Close channel | Stop actor |
| **Error handling** | `onError` terminal | `onError` terminal | Return error value | Supervision |
| **Composition** | Operator chain (map, flatMap) | Operator chain | Pipeline (channel) | Message routing |
| **Standard** | Spec (TCK) | De facto (RxJava) | Language (Go) | Library (Akka) |

## Triển khai phổ biến

| Thư viện | Ngôn ngữ | Đặc trưng |
|---|---|---|
| **Project Reactor** | Java (Spring WebFlux) | `Flux`/`Mono`, rich operator, Spring integration |
| **RxJava 2/3** | Java/Kotlin | `Flowable`/`Single`, Android support |
| **Akka Streams** | Scala/Java | Graph DSL, exactly-once, Akka integration |
| **Vert.x** | Java/Kotlin/JS | Polyglot, event bus integration |
| **SmallRye/Mutiny** | Java (Quarkus) | Unified API, reactive SQL client |
| **Flow API (Java 9+)** | Java | Standard library (`java.util.concurrent.Flow`) |

## Ví dụ dẫn chứng: Project Reactor (Spring WebFlux)

```java
// Publisher: Database query (non-blocking)
Flux<User> users = userRepository.findAll();  // Reactive MongoDB/Postgres

// Subscriber với backpressure
users
    .limitRate(100)  // request(100), sau 75% consumed → request(100) more
    .flatMap(user -> processUser(user), 10)  // concurrency = 10
    .doOnNext(saved -> log.info("Saved: {}", saved))
    .subscribe(
        result -> {},
        error -> log.error("Failed", error),
        () -> log.info("All done")
    );

// Backpressure tự động: Subscriber.request(n) → Publisher chỉ emit ≤ n
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Backpressure`, `ReactiveX`, `Project Reactor`, `RxJava`, `Akka Streams`, `Kafka`, `gRPC`, `Actor Model`, `CSP`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Spring WebFlux:** Reactive web stack (non-blocking I/O end-to-end).
  - **R2DBC:** Reactive relational database driver (PostgreSQL, MySQL, SQL Server).
  - **Kafka Streams / Kafka Consumer:** Reactive consumption (poll → process → commit).
  - **gRPC Streaming:** Server/client/bidi streaming với flow control.
  - **Microservices:** Service-to-service reactive communication (WebFlux, gRPC).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Reactive Streams = ReactiveX.** Reactive Streams = **spec (interface + TCK)**. ReactiveX = **thư viện implement spec + operator phong phú**. RxJava 2+ implement Reactive Streams (`Flowable`).
- **`request(Long.MAX_VALUE)` = unbounded = OK.** Sai — unbounded request = unbounded buffer → OOM. Luôn dùng `limitRate` hoặc custom `request(n)` strategy.
- **Blocking trong `onNext` = OK.** Sai — blocking `onNext` block upstream thread (thường là event loop / scheduler). Dùng `publishOn` / `subscribeOn` để offload blocking work.
- **Credit leak:** Subscriber `request(n)` nhưng không consume → Publisher nghĩ ready → emit thêm → OOM. Luôn consume trước khi request thêm.
- **Câu hỏi tự kiểm:** (1) Subscriber có request đúng rate không? (2) Có blocking call trong operator chain không? (3) Error handling có complete stream không? (4) Có test backpressure behavior không (TestPublisher)?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Message Passing]], [[Backpressure]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[ReactiveX]]
  - [[Project Reactor]]
  - [[RxJava]]
  - [[Akka Streams]]
  - [[Backpressure]]
  - [[Flow (Java 9+)]]
  - [[Kafka]]
  - [[gRPC]]
  - [[Actor Model]]
  - [[CSP (Communicating Sequential Processes)]]

## Liên kết trong vault

- [[ReactiveX]]
- [[Project Reactor]]
- [[RxJava]]
- [[Akka Streams]]
- [[Backpressure]]
- [[Flow (Java 9+)]]
- [[Kafka]]
- [[gRPC]]
- [[Actor Model]]
- [[CSP (Communicating Sequential Processes)]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Reactive Streams Specification: https://www.reactive-streams.org/
- Project Reactor Documentation: https://projectreactor.io/
- RxJava Wiki: https://github.com/ReactiveX/RxJava
- Akka Streams Documentation: https://doc.akka.io/docs/akka/current/stream/
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
