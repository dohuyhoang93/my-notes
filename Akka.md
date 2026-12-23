---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222190000'
name: Akka
skos:prefLabel: Akka
skos:altLabel:
- Akka Toolkit
- Akka Actor
- Akka Streams
- Akka Cluster
skos:definition: 'Toolkit và runtime cho **Actor Model** trên **JVM** (Scala/Java),
  ảnh hưởng bởi Erlang/OTP. Cung cấp: Actor (untyped/typed), Supervision, Cluster
  (sharding, singleton), Streams (Reactive Streams), HTTP, Persistence (Event Sourcing),
  Projection. Dùng cho hệ thống high-concurrency, fault-tolerant, distributed trên
  JVM.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Actor Model]]'
- '[[Fault Tolerance]]'
- '[[Concurrency]]'
skos.narrower: []
skos.related:
- '[[Actor Model]]'
- '[[Erlang]]'
- '[[Supervision Tree]]'
- '[[Akka Cluster]]'
- '[[Akka Streams]]'
- '[[Akka Persistence]]'
- '[[Akka HTTP]]'
- '[[Reactive Streams]]'
- '[[Scala]]'
- '[[Goroutine]]'
- '[[Circuit Breaker]]'
dateCreated: '2026-12-22T19:00:00+07:00'
dateModified: '2026-12-22T19:00:00+07:00'
inLanguage: vi
keywords:
- akka
- actor-model
- jvm
- scala
- supervision
- cluster
- streams
- persistence
- reactive-streams
tags:
- akka
- actor-model
- jvm
- scala
- supervision
- cluster
- streams
- persistence
- reactive-streams
creativeWorkStatus: growing
skos:narrower:
- '[[Akka Cluster]]'
- '[[Akka HTTP]]'
- '[[Akka Persistence]]'
- '[[Akka Streams]]'
---



# Akka

## Định nghĩa cốt lõi (Definition)

**Akka** là toolkit/runtime triển khai **Actor Model** trên **JVM** (Scala 2/3, Java), lấy cảm hứng mạnh mẽ từ **Erlang/OTP**. Cung cấp bộ thư viện tích hợp:

- **Akka Actor:** Untyped/Typed Actor, Supervision, Router, Dispatcher.
- **Akka Cluster:** Membership, Sharding, Singleton, Distributed Data (CRDT).
- **Akka Streams:** Reactive Streams implementation, backpressure, graph DSL.
- **Akka Persistence:** Event Sourcing, CQRS, Snapshot, Query.
- **Akka HTTP:** High-performance HTTP server/client (low-level + high-level DSL).
- **Akka Projection:** Read model projection từ event journal.

## Trực giác & ẩn dụ

**Erlang trên JVM:** Akka mang triết lý "Let it crash", supervision tree, location transparency sang thế giới JVM — nơi có ecosystem lớn (Spring, Kafka, Spark, Cassandra) nhưng thiếu mô hình đồng thời native mạnh như Erlang.

## Giải trừu tượng: 5 module cốt lõi

### 1. Akka Actor (Core)
```scala
// Typed Actor (Akka 2.6+)
object Counter {
  sealed trait Command
  case object Increment extends Command
  final case class Get(replyTo: ActorRef[Int]) extends Command

  def apply(): Behavior[Command] = Behaviors.setup { ctx =>
    var count = 0
    Behaviors.receiveMessage {
      case Increment => count += 1; Behaviors.same
      case Get(replyTo) => replyTo ! count; Behaviors.same
    }
  }
}

// Supervision
Behaviors.supervise(Counter()).onFailure[Exception](SupervisorStrategy.restart)
```
- **Typed Actor:** Compile-time protocol checking (Behavior[Command]).
- **Supervision:** Parent decide restart/stop/escalate (giống Erlang).
- **Dispatcher:** Thread pool config (fork-join, pinned, blocking-io).

### 2. Akka Cluster (Distribution)
```scala
// Cluster Sharding: Entity distributed across nodes
ClusterSharding(system).init(Entity(typeKey)(createBehavior = entityContext =>
  Counter(entityContext.entityId)
))
// Automatic rebalancing, passivation, remember entities
```
- **Membership:** Gossip-based (SWIM), failure detector (Phi Accrual).
- **Sharding:** Entity = actor với ID, tự động phân tán, rebalance khi node join/leave.
- **Singleton:** Chỉ một instance trên cluster (leader election).
- **Distributed Data:** CRDT (ORSet, GCounter, LWWMap) cho eventual consistency.

### 3. Akka Streams (Reactive Streams)
```scala
// Source → Flow → Sink, backpressure tự động
Source(1 to 1000)
  .mapAsync(parallelism = 4)(asyncProcess)
  .groupedWithin(100, 1.second)
  .runWith(Sink.foreach(batch => saveToDb(batch)))
// Backpressure: downstream demand propagated upstream via Subscription.request(n)
```
- **Graph DSL:** Complex topology (fan-in, fan-out, merge, broadcast).
- **Backpressure:** Native Reactive Streams — không buffer unbounded.
- **Integration:** Kafka, Kinesis, S3, JDBC, gRPC connectors.

### 4. Akka Persistence (Event Sourcing)
```scala
// PersistentActor: Command → Event → State
case class State(count: Int)
sealed trait Event
case class Incremented(delta: Int) extends Event

class Counter extends PersistentActor {
  var state = State(0)
  override def persistenceId = "counter-1"
  def receiveCommand = {
    case Increment(d) => persist(Incremented(d)) { e => state = state.copy(count = state.count + d) }
    case Get => sender() ! state.count
  }
  def receiveRecover = { case Incremented(d) => state = state.copy(count = state.count + d) }
}
```
- **Event Journal:** Append-only log (Cassandra, JDBC, LevelDB, DynamoDB).
- **Snapshot:** Periodic state snapshot để giảm replay time.
- **Query:** Read journal for projections (Akka Projection).

### 5. Akka HTTP (Server/Client)
```scala
// High-level routing DSL
val route = path("counter") {
  get { complete(counterActor.ask(Get(_)).mapTo[Int]) } ~
  post { entity(as[Increment]) { inc => complete(counterActor.ask(inc).mapTo[Done]) } }
}
Http().newServerAt("0.0.0.0", 8080).bind(route)
```
- **Low-level:** Flow[ByteString] cho streaming request/response.
- **Client:** Connection pooling, retry, circuit breaker.

## So sánh: Akka vs Erlang vs Go

| Tiêu chí | Akka (JVM) | Erlang (BEAM) | Go (Goroutine) |
|---|---|---|---|
| **Runtime** | JVM (GC global) | BEAM (per-process GC) | Go runtime (GC global) |
| **Process/Actor** | Object (~KB) | Process (~300B) | Goroutine (~2KB) |
| **Scheduler** | ForkJoinPool (cooperative) | Preemptive (reduction) | Work-stealing (M:N) |
| **Hot swap** | Không (OSGi/classloader phức tạp) | Native (code_change) | Không |
| **Distribution** | Akka Cluster (gossip) | Native (EPMD) | Không native |
| **Persistence** | Akka Persistence (Event Sourcing) | Mnesia/ETS/External | External |
| **Streams** | Akka Streams (Reactive Streams) | GenStage | Go channels |
| **Ecosystem** | JVM (Spring, Kafka, Spark) | BEAM (RabbitMQ, Ejabberd) | Go stdlib/cloud-native |

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Actor Model`, `Supervision Tree`, `Akka Cluster`, `Akka Streams`, `Akka Persistence`, `Akka HTTP`, `Reactive Streams`, `Scala`, `Circuit Breaker`, `Erlang`, `Goroutine`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Finance:** High-frequency trading, risk engine (low latency, fault tolerance).
  - **IoT/Telemetry:** Device management, ingestion (Akka Streams + Kafka).
  - **Gaming:** Session management, matchmaking (Cluster Sharding).
  - **E-commerce:** Order processing, Event Sourcing (Akka Persistence).
  - **Streaming:** Real-time analytics (Akka Streams + Flink/Kafka).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Akka = Actor Model chỉ có Actor.** Akka = Actor + Cluster + Streams + Persistence + HTTP — dùng tổ hợp cho hệ thống production.
- **Untyped Actor vẫn OK.** Akka 2.6+ khuyến khích **Typed Actor** — compile-time safety, better supervision, easier testing.
- **Cluster Sharding = magic.** Cần hiểu: passivation (idle entity stop), remember entities (persistent sharding), rebalancing cost. Không phù hợp cho entity stateful lớn.
- **JVM GC = vấn đề cho low latency.** Dùng ZGC/Shenandoah, off-heap (Agrona), hoặc move hot path ra native (JNI/Rust).
- **Câu hỏi tự kiểm:** (1) Typed Actor hay Untyped? (2) Supervision strategy có phù hợp không? (3) Cluster sharding passivation config đúng không? (4) Backpressure có propagate đúng không? (5) Persistence snapshot interval bao nhiêu?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Actor Model]], [[Fault Tolerance]], [[Concurrency]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Actor Model]]
  - [[Erlang]]
  - [[Supervision Tree]]
  - [[Akka Cluster]]
  - [[Akka Streams]]
  - [[Akka Persistence]]
  - [[Akka HTTP]]
  - [[Reactive Streams]]
  - [[Scala]]
  - [[Goroutine]]
  - [[Circuit Breaker]]

## Liên kết trong vault

- [[Actor Model]]
- [[Erlang]]
- [[Supervision Tree]]
- [[Akka Cluster]]
- [[Akka Streams]]
- [[Akka Persistence]]
- [[Akka HTTP]]
- [[Reactive Streams]]
- [[Scala]]
- [[Goroutine]]
- [[Circuit Breaker]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Akka Documentation: https://doc.akka.io/
- Roland Kuhn, Brian Hanafee, Jamie Allen, *Akka in Action* (2016).
- Viktor Klang, *Reactive Streams* (2015).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
