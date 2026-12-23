---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222165000'
name: Lập trình hướng đối tượng
skos:prefLabel: Lập trình hướng đối tượng
skos:altLabel:
- Object-Oriented Programming
- OOP
- Hướng đối tượng
skos:definition: 'Phong cách lập trình tổ chức chương trình quanh các ''đối tượng''
  — đơn vị gom trạng thái (data) và hành vi (methods) lại với nhau. Có hai truyền
  thống: (1) **OOP nguyên bản (Alan Kay/Smalltalk)**: messaging, encapsulation, late
  binding; (2) **OOP hiện đại (Simula/C++/Java/C#/Python)**: class, inheritance, polymorphism,
  static/dynamic dispatch.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Programming]]'
skos:narrower:
- '[[Smalltalk]]'
- '[[OOP hiện đại]]'
- '[[Class-based OOP]]'
- '[[Prototype-based OOP]]'
- '[[Object-Oriented Programming]]'
- '[[Dynamic Dispatch]]'
- '[[Early Binding]]'
- '[[Encapsulation]]'
- '[[Late Binding]]'
- '[[Message Passing]]'
- '[[Polymorphism]]'
- '[[Static Dispatch]]'
- '[[Virtual Method]]'
- '[[VTable]]'
- '[[Class Design]]'
- '[[Inheritance]]'
skos:related:
- '[[Alan Kay]]'
- '[[Smalltalk]]'
- '[[Message Passing]]'
- '[[Late Binding]]'
- '[[Encapsulation]]'
- '[[Inheritance]]'
- '[[Polymorphism]]'
- '[[Actor Model]]'
- '[[Data-Oriented Design]]'
dateCreated: '2026-12-22T16:50:00+07:00'
dateModified: '2026-12-22T16:50:00+07:00'
inLanguage: vi
keywords:
- oop
- object-oriented
- class
- inheritance
- polymorphism
- encapsulation
- messaging
- late-binding
tags:
- oop
- object-oriented
- class
- inheritance
- polymorphism
- encapsulation
- messaging
- late-binding
creativeWorkStatus: growing
---



# Lập trình hướng đối tượng (OOP)

## Định nghĩa cốt lõi (Definition)

**Lập trình hướng đối tượng (Object-Oriented Programming, OOP)** là phong cách tổ chức phần mềm quanh **đối tượng (object)** — đơn vị gom **trạng thái** (data/fields) và **hành vi** (methods/operations) lại với nhau, giao tiếp qua **giao diện** (interface/protocol) thay vì truy cập trực tiếp bộ nhớ.

**Quan trọng:** OOP có **hai truyền thống khác biệt** thường bị nhầm lẫn:

| Truyền thống | Nguồn gốc | Trục trung tâm | Từ khóa |
|---|---|---|---|
| **OOP nguyên bản** | Alan Kay, Smalltalk (1970s, Xerox PARC) | **Messaging** + Encapsulation + Late Binding | `message`, `selector`, `doesNotUnderstand:`, `delegation` |
| **OOP hiện đại** | Simula 67, C++ (1980s), Java, C#, Python | **Class** + Inheritance + Polymorphism + Static/Dynamic Dispatch | `class`, `extends`, `implements`, `virtual`, `vtable`, `MRO` |

Kay (1998): *"OOP to me means only messaging, local retention and protection and hiding of state-process, and extreme late-binding of all things."*

## Trực giác & ẩn dụ

**Ẩn dụ Kay (sinh học):** Tế bào = object. Màng tế bào = encapsulation. Tín hiệu hóa học = message. Nhân = trạng thái riêng. Không tế bào nào chạm vào nhân tế bào khác — chỉ gửi/nhận tín hiệu.

**Ẩn dụ Simula/C++ (kỹ thuật):** Cấu trúc dữ liệu + hàm thao tác trên nó = module. Class = bản thiết kế. Object = bản sao. Kế thừa = mở rộng bản thiết kế.

## Giải trừu tượng: cơ chế cốt lõi

### Tầng 1 — Đơn vị cơ bản: Object
```text
Object = { State (private) } + { Behavior (public protocol) }
```
- **OOP nguyên bản:** State **hoàn toàn ẩn** (chỉ object đó thấy). Behavior = tập thông điệp object hiểu.
- **OOP hiện đại:** State có thể `private`/`protected`/`public`. Behavior = method (có `this`/`self` trỏ vào object).

### Tầng 2 — Giao tiếp: Message Passing vs Method Call
| Cơ chế | OOP nguyên bản (Smalltalk) | OOP hiện đại (Java/C++/Python) |
|---|---|---|
| Cú pháp | `receiver selector: arg1 with: arg2` | `receiver.method(arg1, arg2)` |
| Semantic | Gửi thông điệp, **người nhận tự quyết định** | Gọi hàm, **người gửi biết signature** |
| Dynamic dispatch | Mặc định, mọi lúc | Virtual method (Java/C++), `__getattr__` (Python) |
| Không hiểu message | `doesNotUnderstand:` → proxy/delegate | Compile error / `AttributeError` / `NoSuchMethod` |

### Tầng 3 — Late Binding vs Early/Static Binding
- **Late binding (Kay):** Kiểu, method, thậm chí cấu trúc object quyết định **tại runtime**. Cho phép: hot reload, live coding, dynamic proxy, DSL.
- **Static binding (C++/Java non-virtual):** Quyết định tại compile-time. Nhanh, an toàn kiểu, nhưng cứng.
- **Dynamic dispatch (Java virtual / Python):** Trung gian — method lookup tại runtime nhưng signature cố định.

### Tầng 4 — Encapsulation: ranh giới trạng thái
| Mức độ | Mô tả | Ví dụ |
|---|---|---|
| **Tuyệt đối (Kay)** | Không field nào public; mọi truy cập qua message | Smalltalk, Erlang process, Actor |
| **Ngôn ngữ buộc (Java/C#)** | `private` field, `public` method; reflection vẫn phá được | Java `private`, C# `private` |
| **Quy ước (Python/JS)** | `_private` (convention), `#private` (JS mới) | Python `_x`, `#x` |

### Tầng 5 — Kế thừa vs Delegation vs Composition
- **Kế thừa (OOP hiện đại):** `class B extends A` — *is-a*, reuse code, polymorphism. Vấn đề: fragile base class, diamond problem, tight coupling.
- **Delegation (OOP nguyên bản):** Object chuyển tiếp message cho object khác — *knows-a*, linh hoạt, runtime configurable.
- **Composition:** Object chứa object khác — *has-a*, an toàn nhất, khuyến khích hiện nay (Go, Rust, modern C++).

## Ví dụ dẫn chứng

### Smalltalk (OOP nguyên bản)
```smalltalk
"Tất cả là object, kể cả class, integer, block"
3 + 4  "→ 3 nhận message '+', argument 4"
OrderedCollection new add: 'hello'; yourself
"Block = closure = object"
[ :x | x * 2 ] value: 5  "→ 10"
"doesNotUnderstand: cho proxy"
```

### Java (OOP hiện đại - Class-based)
```java
interface Animal { void speak(); }
class Dog implements Animal { 
    public void speak() { System.out.println("Woof"); }
}
// vtable dispatch, static typing, single inheritance
```

### Go (Không có class, composition + interface)
```go
type Speaker interface { Speak() }
type Dog struct {}
func (d Dog) Speak() { fmt.Println("Woof") }
// Implicit interface satisfaction, no inheritance
```

### Rust (Trait + Struct, zero-cost abstraction)
```rust
trait Speaker { fn speak(&self); }
struct Dog;
impl Speaker for Dog { fn speak(&self) { println!("Woof"); } }
// Static dispatch (monomorphization) hoặc dynamic (dyn Speaker)
```

## So sánh & phân biệt

| Tiêu chí | Smalltalk (Kay) | Java/C++ | Python | Go | Rust |
|---|---|---|---|---|---|
| **Đơn vị** | Object (tất cả) | Class/Struct | Class | Struct | Struct |
| **Giao tiếp** | Message send | Virtual call | Method call | Method call | Trait method |
| **Kiểu** | Dynamic | Static (Java/C++) | Dynamic + typing | Static | Static |
| **Late binding** | Toàn diện | Virtual methods | Toàn diện | Interface | Trait object |
| **Kế thừa** | Không/Delegation | Single/Multiple | Multiple (MRO) | Không (Embedding) | Không (Trait) |
| **Encapsulation** | Tuyệt đối | private/protected | Convention | Unexported fields | Private modules |
| **Memory model** | GC, ref counting | GC / RAII | GC | GC | Ownership/Borrow |

## Ứng dụng trong vault & thực tế

- **Trong vault:** khái niệm cha cho `Smalltalk`, `OOP hiện đại`, `Class-based OOP`, `Prototype-based OOP`; related `Actor Model`, `Data-Oriented Design` (phản ứng chống OOP cho hiệu năng).
- **Thực tế:** GUI frameworks (Qt, Swing, React component), Game engines (Entity-Component-System là phản ứng lại OOP), Microservices (message-based = OOP nguyên bản), Domain-Driven Design (Aggregate = encapsulation boundary).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm Class = Object.** Class là *bản thiết kế*, Object là *thực thể runtime*. Smalltalk không có khái niệm class riêng biệt (class cũng là object).
- **Dùng kế thừa để reuse code.** Composition/delegation an toàn hơn. *"Favor composition over inheritance"* (GoF).
- **Getter/Setter = Encapsulation.** Sai — getter/setter chỉ là field public với cú pháp khác. Encapsulation thật: **không để bên ngoài biết representation**.
- **Câu hỏi tự kiểm:** (1) Object tôi có tự quyết định hành vi khi nhận message không? (2) Trạng thái có bị che giấu hoàn toàn? (3) Có cần late binding không? (4) Kế thừa có tạo coupling không mong muốn không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Programming]]
* **Khái niệm hẹp hơn (Narrower):** [[Smalltalk]], [[OOP hiện đại]], [[Class-based OOP]], [[Prototype-based OOP]]
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Alan Kay]]
  - [[Smalltalk]]
  - [[Message Passing]]
  - [[Late Binding]]
  - [[Encapsulation]]
  - [[Inheritance]]
  - [[Polymorphism]]
  - [[Actor Model]]
  - [[Data-Oriented Design]]

## Liên kết trong vault

- [[Alan Kay]]
- [[Smalltalk]]
- [[Message Passing]]
- [[Late Binding]]
- [[Encapsulation]]
- [[Actor Model]]
- [[Data-Oriented Design]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]
- [[Programming]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Alan Kay, *The Early History of Smalltalk* (1993).
- Bjarne Stroustrup, *The C++ Programming Language*.
- James Gosling, *The Java Language Specification*.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
- GoF, *Design Patterns* (1994) — "Favor composition over inheritance".
