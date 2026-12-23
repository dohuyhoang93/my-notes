---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222221000'
name: DoesNotUnderstand
skos:prefLabel: DoesNotUnderstand
skos:altLabel:
- 'doesNotUnderstand:'
- Message not understood
- Method missing
- 'forwardInvocation:'
skos:definition: 'Hook trong **Smalltalk**, **Objective-C**, **Ruby**, **Groovy**,
  **JavaScript (Proxy)** — được gọi khi object nhận **message/selector mà không có
  method tương ứng**. Cho phép: **Proxy**, **Delegation**, **Dynamic Forwarding**,
  **Remote Messaging**, **DSL**, **Mock Object**, **Method Missing**. Khác với VTable-based
  OOP (C++/Java) — không có hook tương đương (cần reflection/code generation). Là
  biểu hiện của **Late Binding** cực đoan.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Smalltalk]]'
- '[[Late Binding]]'
- '[[Message Passing]]'
skos.narrower: []
skos.related:
- '[[Smalltalk]]'
- '[[Late Binding]]'
- '[[Message Passing]]'
- '[[Proxy Pattern]]'
- '[[Delegation]]'
- '[[Dynamic Forwarding]]'
- '[[Remote Messaging]]'
- '[[Mock Object]]'
- '[[method_missing]]'
- '[[Proxy (JavaScript)]]'
- '[[forwardInvocation:]]'
dateCreated: '2026-12-22T22:10:00+07:00'
dateModified: '2026-12-22T22:10:00+07:00'
inLanguage: vi
keywords:
- doesnotunderstand
- message-not-understood
- method-missing
- forwardinvocation
- proxy
- delegation
- dynamic-forwarding
- remote-messaging
- mock-object
- dsl
tags:
- doesnotunderstand
- message-not-understood
- method-missing
- forwardinvocation
- proxy
- delegation
- dynamic-forwarding
- remote-messaging
- mock-object
- dsl
creativeWorkStatus: growing
---



# DoesNotUnderstand (Message Not Understood)

## Định nghĩa cốt lõi (Definition)

**DoesNotUnderstand** (Smalltalk: `doesNotUnderstand:`, Objective-C: `forwardInvocation:`, Ruby: `method_missing`, JavaScript: `Proxy` handler) là **hook** được gọi khi object nhận **message/selector mà không có method tương ứng** trong class hierarchy.

Cho phép triển khai: **Proxy**, **Delegation**, **Dynamic Forwarding**, **Remote Messaging**, **DSL**, **Mock Object**, **Method Missing**.

Khác biệt với VTable-based OOP (C++/Java/C#): **Không có hook tương đương** — cần reflection/code generation phức tạp.

## Trực giác & ẩn dụ

**Bưu điện chuyển phát (Forwarding):**
- Người gửi gởi thư cho "Phòng A" (message).
- Người nhận không phải "Phòng A" → không hiểu thư (doesNotUnderstand).
- Thay vì trả "không tìm thấy", nhân viên bưu điện **chuyển tiếp** thư cho đúng phòng (forwarding) hoặc **xử lý thay** (proxy).

## Giải trừu tượng: 4 Pattern chính

### 1. Proxy Pattern (Forwarding)
```smalltalk
"Smalltalk: Proxy forwarding all messages"
Proxy >> doesNotUnderstand: aMessage
    ^ target perform: aMessage selector withArguments: aMessage arguments

"Usage: lazy loading, access control, logging"
proxy := Proxy target: RealObject new.
proxy someMessage.  "→ forward to RealObject"
```

```ruby
# Ruby: method_missing
class Proxy
  def initialize(target)
    @target = target
  end

  def method_missing(name, *args, &block)
    @target.send(name, *args, &block)
  end

  def respond_to_missing?(name, include_private = false)
    @target.respond_to?(name) || super
  end
end
```

```javascript
// JavaScript Proxy
const proxy = new Proxy(target, {
  get(target, prop, receiver) {
    if (prop in target) return Reflect.get(target, prop, receiver);
    // Dynamic: fetch from remote, compute, log, etc.
    return fetchFromRemote(prop);
  }
});
```

### 2. Delegation (Behavior Reuse)
```smalltalk
"Smalltalk: Delegation thay vì kế thừa"
Delegator >> doesNotUnderstand: aMessage
    ^ delegate perform: aMessage selector withArguments: aMessage arguments

"Usage: Composition over inheritance, dynamic behavior switching"
delegator := Delegator delegate: SomeObject new.
delegator someMessage.  "→ delegate to SomeObject"
```

### 3. Remote Messaging (Distributed Objects)
```smalltalk
"Smalltalk: Transparent remote messaging"
RemoteProxy >> doesNotUnderstand: aMessage
    "Serialize message, send over network, wait reply, return result"
    ^ network send: aMessage to: remoteHost

"Usage: Transparent RPC, distributed systems"
remote := RemoteProxy host: 'server.example.com'.
remote compute: 42.  "→ RPC call, transparent"
```

### 4. DSL & Mock Object
```ruby
# Ruby: DSL qua method_missing
class QueryBuilder
  def method_missing(name, *args)
    if name.to_s =~ /^where_(.+)/
      @conditions << { field: $1, value: args.first }
      self
    else
      super
    end
  end
end

QueryBuilder.new.where_name("John").where_age(30).to_sql
# => "SELECT * FROM users WHERE name = 'John' AND age = 30"
```

```ruby
# Ruby: Mock object (RSpec style)
class Mock
  def initialize(expectations)
    @expectations = expectations
  end

  def method_missing(name, *args)
    expectation = @expectations[name]
    raise "Unexpected call: #{name}" unless expectation
    expectation.verify_args(args)
    expectation.return_value
  end
end
```

## So sánh: DoesNotUnderstand vs VTable vs Reflection

| Tiêu chí | `doesNotUnderstand:` (Smalltalk) | VTable (C++/Java) | Reflection (Java/C#) |
|---|---|---|---|
| **Trigger** | Message không tồn tại | N/A (compile-time) | Manual call |
| **Dynamic** | ✅ Runtime thêm/xóa method | ❌ Compile-time | ✅ Runtime |
| **Proxy/Delegation** | Native, đơn giản | Phức tạp (bytecode gen) | Phức tạp (Proxy class) |
| **Remote Messaging** | Transparent | Không native | RMI/Remoting framework |
| **Performance** | Cache method dict (PIC) | Fast (direct/indirect) | Chậm (reflection overhead) |
| **Use case** | DSL, Proxy, Remote, Mock | Performance-critical | Framework, serialization |

## Ví dụ: Distributed Smalltalk

```smalltalk
"Client side: Transparent remote call"
remoteObject := RemoteObjectStub host: 'server:1234'.
result := remoteObject heavyComputation: data.
"→ doesNotUnderstand: #heavyComputation:
   → serialize message
   → send TCP
   → wait reply
   → deserialize result
   → return"

"Server side: Actual implementation"
heavyComputation: data
    "Real work here"
    ^ self compute: data.
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **`doesNotUnderstand:` = exception handler.** Không — nó là **hook cho message passing**, không phải `try/catch`. Exception = lỗi, DNU = message không hiểu (có thể forward, compute, log).
- **Performance kém.** Smalltalk VM cache method dictionary lookup (**Polymorphic Inline Cache** - PIC). Hot path: method dict hit → O(1). Chỉ cold path mới walk hierarchy.
- **Chỉ Smalltalk có.** Ruby `method_missing`, Objective-C `forwardInvocation:`, JavaScript `Proxy`, Groovy `methodMissing`, Python `__getattr__`/`__getattribute__` — cùng pattern.
- **Câu hỏi tự kiểm:** (1) Có handle `doesNotUnderstand:` để tránh infinite loop không? (2) Có implement `respond_to?`/`respondsToSelector:` cho proxy không? (3) Có guard against infinite delegation loop không? (4) Có log/audit message không hiểu không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Smalltalk]], [[Late Binding]], [[Message Passing]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Smalltalk]]
  - [[Late Binding]]
  - [[Message Passing]]
  - [[Proxy Pattern]]
  - [[Delegation]]
  - [[Dynamic Forwarding]]
  - [[Remote Messaging]]
  - [[Mock Object]]
  - [[method_missing]]
  - [[Proxy (JavaScript)]]
  - [[forwardInvocation:]]

## Liên kết trong vault

- [[Smalltalk]]
- [[Late Binding]]
- [[Message Passing]]
- [[Proxy Pattern]]
- [[Delegation]]
- [[Dynamic Forwarding]]
- [[Remote Messaging]]
- [[Mock Object]]
- [[method_missing]]
- [[Proxy (JavaScript)]]
- [[forwardInvocation:]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Dan Ingalls, *Design Principles Behind Smalltalk* (1981).
- Smalltalk-80: The Language and Its Implementation.
- Objective-C Runtime Programming Guide: Forwarding.
- Ruby Metaprogramming: method_missing.
- JavaScript Proxy MDN.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
