---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222180000'
name: Encapsulation
skos:prefLabel: Encapsulation
skos:altLabel:
- Bao đóng
- Information hiding
- Che giấu thông tin
skos:definition: 'Nguyên tắc thiết kế: **che giấu trạng thái bên trong** (internal
  state/representation) của một module/object/actor, chỉ cho phép truy cập qua **giao
  diện công khai** (public interface/protocol/message). Mục tiêu: giảm coupling, cho
  phép thay đổi triển khai không phá vỡ client, bảo vệ bất biến (invariant). Trong
  OOP nguyên bản (Kay): encapsulation **tuyệt đối** — không field public, mọi truy
  cập qua message. Trong OOP hiện đại: `private` field + `public` method (getter/setter
  thường vi phạm tinh thần).'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Lập trình hướng đối tượng]]'
- '[[Message Passing]]'
skos:narrower:
- '[[Information Hiding]]'
- '[[Getter-Setter Anti-pattern]]'
- '[[Access Modifier]]'
skos.related:
- '[[Alan Kay]]'
- '[[Smalltalk]]'
- '[[Message Passing]]'
- '[[Actor Model]]'
- '[[CSP (Communicating Sequential Processes)]]'
- '[[Information Hiding]]'
- '[[Invariant]]'
- '[[Coupling]]'
- '[[Cohesion]]'
- '[[Getter/Setter Anti-pattern]]'
- '[[Data-Oriented Design]]'
dateCreated: '2026-12-22T18:00:00+07:00'
dateModified: '2026-12-22T18:00:00+07:00'
inLanguage: vi
keywords:
- encapsulation
- information-hiding
- coupling
- cohesion
- invariant
- getter-setter
- alan-kay
- smalltalk
- actor-model
tags:
- encapsulation
- information-hiding
- coupling
- cohesion
- invariant
- getter-setter
- alan-kay
- smalltalk
- actor-model
creativeWorkStatus: growing
---



# Encapsulation (Bao đóng)

## Định nghĩa cốt lõi (Definition)

**Encapsulation** (Bao đóng / Information Hiding) là nguyên tắc: **trạng thái bên trong** của một đơn vị (object, actor, module, process) **không được truy cập trực tiếp** từ bên ngoài. Mọi tương tác phải qua **giao diện** (interface, protocol, message, method).

Hai mức độ:
1. **Tuyệt đối (Kay/Smalltalk/Actor):** Không field public. State chỉ đổi khi object/actor **chọn** phản hồi message. Bên ngoài không biết representation.
2. **Ngôn ngữ/Convention (Java/C#/Python/Go):** `private` field, `public` method. Nhưng `getter/setter` thường **lộ representation** → vi phạm tinh thần.

**Mục tiêu:** Bảo vệ **invariant** (bất biến), giảm **coupling**, cho phép **refactor** triển khai không phá client.

## Trực giác & ẩn dụ

**Cái hộp đen:** Bạn chỉ thấy nút bấm (interface). Bên trong có thể là cơ khí, điện tử, phần mềm — không quan trọng miễn sao nút bấm hoạt động đúng. Đổi bên trong → nút bấm vẫn hoạt động.

**Khác với "Get/Set = Encapsulation":** Nếu hộp đen có nút "lấy giá trị x" và "đặt giá trị x" → đó không phải encapsulation, đó là **public field với cú pháp khác**.

## Giải trừu tượng: 4 tầng

### Tầng 1 — Ran hranh trạng thái: Ai được đọc/ghi?
| Mức độ | Quy tắc | Ví dụ |
|---|---|---|
| **Tuyệt đối** | State **chỉ** owner thấy. Message → owner quyết định đọc/ghi/từ chối. | Smalltalk, Erlang process, Actor, Rust (ownership) |
| **Ngôn ngữ** | `private` field, `public` method. Reflection có thể phá. | Java `private`, C# `private`, Rust `priv` |
| **Quy ước** | `_private` (Python), `#private` (JS), unexported (Go). | Python `_x`, Go `field` (lowercase) |
| **Không có** | Mọi field public. Struct = data bag. | C struct, Go public struct, JS object |

### Tầng 2 — Giao diện: Protocol vs Getter/Setter
```smalltalk
"Smalltalk: Protocol = tập message"
Counter >> increment  "Message: tăng"
Counter >> count      "Message: đọc giá trị"
"Không có getCount()/setCount() — client không biết 'count' là integer, float, string..."
```

```java
"Java: Getter/Setter lộ representation"
class Counter {
    private int count;  // representation = int
    public int getCount() { return count; }  // lộ type
    public void setCount(int c) { count = c; }  // cho phép ghi tùy ý
}
```
**Vấn đề getter/setter:** Client phụ thuộc vào *representation* (type, tên field). Đổi `int` → `long` → phá binary compatibility. Encapsulation thật: **client không biết representation**.

### Tầng 3 — Invariant: Bảo vệ tính đúng đắn
```smalltalk
"Smalltalk: Invariant được enforce bởi object"
BankAccount >> withdraw: anAmount
    anAmount > 0 ifFalse: [self error: 'Amount must be positive'].
    anAmount <= balance ifFalse: [self error: 'Insufficient funds'].
    balance := balance - anAmount.
    ^ true
```
- Object **tự validate** mọi state change qua message.
- Không thể bypass validation (không có `balance := -100` từ bên ngoài).

```rust
"Rust: Ownership + Type system enforce invariant"
struct BankAccount { balance: u64 }
impl BankAccount {
    fn withdraw(&mut self, amount: u64) -> Result<(), Error> {
        if amount > self.balance { return Err(Error::InsufficientFunds); }
        self.balance -= amount; Ok(())
    }
}
```
- `&mut self` đảm bảo exclusive access (no data race).
- Type system ngăn chặn logic sai (unsigned amount).

### Tầng 4 — Module/Actor Boundary: Encapsulation ở scale lớn
| Scale | Encapsulation boundary | Mechanism |
|---|---|---|
| **Object** | Instance variable | Message / private method |
| **Actor** | Process state | Mailbox + message passing |
| **Module** | Internal struct/function | Unexported (Go), `private` (Rust), `__all__` (Python) |
| **Service** | Database, internal API | Network API (gRPC, REST, Message Queue) |
| **System** | Bounded Context (DDD) | Context Map, Anti-Corruption Layer |

## So sánh & phân biệt

| Tiêu chí | Smalltalk (Kay) | Java/C# | Python | Go | Rust | Actor (Erlang) |
|---|---|---|---|---|---|---|
| **State access** | Chỉ qua message | `private` + method | Convention `_x` | Unexported field | `priv` / ownership | Chỉ qua message |
| **Getter/Setter** | Không (protocol) | Phổ biến (vi phạm) | Property / descriptor | Method (không convention) | Method (không convention) | Không (message) |
| **Invariant** | Object tự enforce | Method validate | Method validate | Method validate | Type system + method | Actor tự enforce |
| **Reflection phá** | Không (không reflection) | Có (`setAccessible`) | Có (`__dict__`) | Không (unexported) | Không (privacy) | Không |
| **Representation hiding** | Tuyệt đối | Yếu (getter/setter) | Yếu | Tốt (unexported) | Tốt (ownership) | Tuyệt đối |

## Ví dụ dẫn chứng: Counter — 3 cách

```smalltalk
"1. Smalltalk: Protocol, state hidden"
Counter >> increment [ count := count + 1 ]
Counter >> count [ ^ count ]
"Client: counter increment. counter count."
```

```go
"2. Go: Unexported field, method"
type Counter struct { count int }
func (c *Counter) Increment() { c.count++ }
func (c *Counter) Count() int { return c.count }
"Client: c.Increment(); c.Count()"
```

```rust
"3. Rust: Ownership, method takes &mut self"
struct Counter { count: u64 }
impl Counter {
    fn increment(&mut self) { self.count += 1; }
    fn count(&self) -> u64 { self.count }
}
"Client: let mut c = Counter{count: 0}; c.increment(); c.count()"
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Alan Kay`, `Smalltalk`, `Message Passing`, `Lập trình hướng đối tượng`, `Actor Model`, `CSP`, `Information Hiding`, `Invariant`, `Coupling`, `Cohesion`, `Getter/Setter Anti-pattern`, `Data-Oriented Design`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **DDD (Domain-Driven Design):** Aggregate = encapsulation boundary, invariant enforcement.
  - **Microservices:** Service boundary = encapsulation tại level network.
  - **Rust Ownership:** Compile-time encapsulation (borrow checker).
  - **Actor/Erlang:** Process = encapsulation unit, mailbox = interface.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Getter/Setter = Encapsulation.** Sai — getter/setter chỉ là **public field với cú pháp khác**. Encapsulation thật: **client không biết representation**.
- **Public readonly field = OK.** Vẫn lộ representation (type, layout). Dùng method `count()` → có thể đổi implementation (cache, computed, lazy).
- **Reflection/Unsafe = "cần thiết".** Chỉ dùng ở boundary (serialization, ORM, plugin). Trong domain logic → vi phạm encapsulation.
- **Câu hỏi tự kiểm:** (1) Client có phụ thuộc vào representation (type, layout) của object này không? (2) Invariant có được enforce tại mọi entry point không? (3) Có thể thay đổi internal structure mà không sửa client không? (4) Có dùng getter/setter cho mọi field không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lập trình hướng đối tượng]], [[Message Passing]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Alan Kay]]
  - [[Smalltalk]]
  - [[Message Passing]]
  - [[Actor Model]]
  - [[CSP (Communicating Sequential Processes)]]
  - [[Information Hiding]]
  - [[Invariant]]
  - [[Coupling]]
  - [[Cohesion]]
  - [[Getter/Setter Anti-pattern]]
  - [[Data-Oriented Design]]

## Liên kết trong vault

- [[Alan Kay]]
- [[Smalltalk]]
- [[Message Passing]]
- [[Lập trình hướng đối tượng]]
- [[Actor Model]]
- [[CSP (Communicating Sequential Processes)]]
- [[Information Hiding]]
- [[Invariant]]
- [[Coupling]]
- [[Cohesion]]
- [[Getter/Setter Anti-pattern]]
- [[Data-Oriented Design]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Alan Kay, *The Early History of Smalltalk* (1993).
- David Parnas, *On the Criteria To Be Used in Decomposing Systems into Modules* (1972) — Information Hiding.
- Bertrand Meyer, *Object-Oriented Software Construction* (1988) — Design by Contract.
- Eric Evans, *Domain-Driven Design* (2003) — Aggregate boundary.
- Rust Book: Ownership & Borrowing.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
