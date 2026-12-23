---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type': schema:CollectionPage
identifier: '20261223151100'
name: MOC - Thiết kế phần mềm và Lập trình hướng đối tượng
description: 'Bản đồ nội dung cho cụm thiết kế phần mềm và lập trình hướng đối tượng: nguyên
  lý ghép nối (coupling, cohesion, SOLID, che giấu thông tin), mô hình đối tượng và phân phối
  lời gọi, thiết kế hướng miền, và dòng tư tưởng Alan Kay – Smalltalk – lập trình trực tiếp.'
about:
- Software Design
- Coupling
- Cohesion
- SOLID
- Lập trình hướng đối tượng
- Polymorphism
- Dynamic Dispatch
- Static Dispatch
- Design by Contract
- Domain-Driven Design
- Alan Kay
- Smalltalk
- Live Programming
hasPart:
- '[[Programming & Software Engineering]]'
- '[[Software Design]]'
- '[[Design by Contract]]'
- '[[Invariant]]'
- '[[Coupling]]'
- '[[Cohesion]]'
- '[[Coupling vs Cohesion]]'
- '[[Information Hiding]]'
- '[[Module]]'
- '[[Class Design]]'
- '[[SOLID]]'
- '[[Single Responsibility Principle]]'
- '[[Composition over Inheritance]]'
- '[[Delegation]]'
- '[[Fragile Base Class]]'
- '[[Getter-Setter Anti-pattern]]'
- '[[Design Patterns]]'
- '[[GoF]]'
- '[[Domain-Driven Design]]'
- '[[Entity]]'
- '[[Value Object]]'
- '[[Lập trình hướng đối tượng]]'
- '[[Object-Oriented Programming]]'
- '[[OOP hiện đại]]'
- '[[Class-based OOP]]'
- '[[Prototype-based OOP]]'
- '[[Object]]'
- '[[Class]]'
- '[[Abstract Class]]'
- '[[Sealed Class]]'
- '[[Interface]]'
- '[[Constructor]]'
- '[[Access Modifier]]'
- '[[Encapsulation]]'
- '[[Inheritance]]'
- '[[Polymorphism]]'
- '[[Static Dispatch]]'
- '[[Early Binding]]'
- '[[Dynamic Dispatch]]'
- '[[Late Binding]]'
- '[[Virtual Method]]'
- '[[VTable]]'
- '[[Alan Kay]]'
- '[[Smalltalk]]'
- '[[DoesNotUnderstand]]'
- '[[Dynabook]]'
- '[[Live Programming]]'
- '[[Hot Reload]]'
- '[[Developer Experience]]'
- '[[Human-Computer Interaction]]'
- '[[GUI]]'
- '[[Personal Computing]]'
- '[[JVM]]'
- '[[Scala]]'
- '[[Phân tích Alan Kay - OOP, Actor Model, CSP]]'
dateCreated: '2026-12-23T15:11:00+07:00'
dateModified: '2026-12-23T15:11:00+07:00'
inLanguage: vi
keywords: &id001
- software-design
- oop
- moc
- design-patterns
- dispatch
tags: *id001
creativeWorkStatus: growing
---

# MOC - Thiết kế phần mềm và Lập trình hướng đối tượng

> [!abstract] Vì sao có MOC này
> Cụm này trả lời hai câu hỏi liền nhau. Một là: *module nên được chia và ghép thế nào để thay đổi không lan rộng* (coupling, cohesion, che giấu thông tin, SOLID). Hai là: *đối tượng thực chất là gì và lời gọi method được phân phối ra sao* (class-based so với prototype-based, dispatch tĩnh so với động, vtable).
> Dòng Alan Kay – Smalltalk – Dynabook nối hai câu hỏi với ý tưởng gốc của OOP là gửi thông điệp, và với lập trình trực tiếp (live programming, hot reload).

## 1. Khái niệm nền (Lớp 1)

### 1a. Nền tảng và hợp đồng thiết kế

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Programming & Software Engineering]] | Lĩnh vực nghiên cứu và thực hành phát triển phần mềm: programming language, software architecture, design pattern… | seed |
| [[Software Design]] | Quy trình và nguyên tắc tổ chức cấu trúc phần mềm để đạt được các thuộc tính mong muốn: maintainability, scalability… | seed |
| [[Design by Contract]] | Phương pháp thiết kế phần mềm (Bertrand Meyer, Eiffel) nơi module được định nghĩa bằng contract: precondition (yêu… | seed |
| [[Invariant]] | Điều kiện luôn đúng tại các điểm cụ thể trong vòng đời chương trình/đối tượng | growing |

### 1b. Ghép nối, che giấu thông tin và nguyên lý thiết kế

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Coupling]] | Độ đo mức độ phụ thuộc giữa các module/class/component | growing |
| [[Cohesion]] | Độ đo mức độ liên quan giữa các thành phần (method, field, class) bên trong một module/class | growing |
| [[Coupling vs Cohesion]] | Hai khái niệm cặp đôi: Low coupling (module độc lập, thay đổi ít ảnh hưởng nhau) + High cohesion (module tập trung 1… | seed |
| [[Information Hiding]] | Nguyên tắc thiết kế phần mềm: che giấu chi tiết triển khai (implementation details) của một module/class/component… | growing |
| [[Module]] | Đơn vị tổ chức code lớn hơn class: package, namespace, assembly, crate, module (Go, Rust, JS ES6, Java 9+, Python… | seed |
| [[Class Design]] | Nguyên tắc thiết kế class: SRP, encapsulation, immutability preference, composition over inheritance, interface… | seed |
| [[SOLID]] | Nguyên tắc thiết kế hướng đối tượng: Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation… | seed |
| [[Single Responsibility Principle]] | SRP (SOLID): Class chỉ có một lý do để thay đổi — một trách nhiệm duy nhất | seed |
| [[Composition over Inheritance]] | Nguyên tắc thiết kế: ưu tiên composition (has-a) hơn inheritance (is-a) để reuse code: flexible, loose coupling… | seed |
| [[Delegation]] | Pattern: object delegate responsibility cho object khác thay vì inheritance | seed |
| [[Fragile Base Class]] | Vấn đề khi subclass phụ thuộc vào implementation detail của base class: thay đổi base class phá vỡ subclass | seed |
| [[Getter-Setter Anti-pattern]] | Anti-pattern phổ biến: class chỉ chứa private field + public getter/setter cho mọi field — về bản chất là public… | growing |
| [[Design Patterns]] | Giải pháp tái sử dụng cho vấn đề thiết kế phổ biến: Creational (Factory, Builder, Singleton), Structural (Adapter… | seed |
| [[GoF]] | Gang of Four: Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides | seed |

### 1c. Thiết kế hướng miền

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Domain-Driven Design]] | Phương pháp thiết kế phần mềm phức tạp: focus core domain, ubiquitous language, bounded context, entity/value object… | seed |
| [[Entity]] | Domain-Driven Design: object có identity duy nhất (ID), mutable state, lifecycle management | seed |
| [[Value Object]] | Domain-Driven Design: object immutable, không identity, so sánh bằng giá trị (structural equality) | seed |

### 1d. Mô hình đối tượng

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Lập trình hướng đối tượng]] | Phong cách lập trình tổ chức chương trình quanh các 'đối tượng' — đơn vị gom trạng thái (data) và hành vi (methods)… | growing |
| [[Object-Oriented Programming]] | Xem [[Lập trình hướng đối tượng]] — note chính tiếng Việt cho khái niệm này | growing |
| [[OOP hiện đại]] | Phong cách OOP phổ biến từ Simula/C++/Java/C#/Python: class-based, inheritance, polymorphism, encapsulation | seed |
| [[Class-based OOP]] | Mô hình OOP nơi object được tạo từ class (blueprint): class định nghĩa structure (field) và behavior (method)… | seed |
| [[Prototype-based OOP]] | Mô hình OOP không có class: object được tạo bằng cloning từ prototype (object mẫu), inheritance bằng delegation | seed |
| [[Object]] | Instance của class trong OOP: có identity, state (field), behavior (method) | seed |
| [[Class]] | Blueprint/template để tạo object trong class-based OOP: định nghĩa field (state) và method (behavior) | seed |
| [[Abstract Class]] | Class không thể instantiate trực tiếp: chứa abstract method (chưa implement), có thể có concrete method | seed |
| [[Sealed Class]] | Class không thể inherit: C# sealed, Java final class, Kotlin sealed (restricted hierarchy) | seed |
| [[Interface]] | Contract định nghĩa tập method mà class phải implement: multiple implementation, polymorphism, dependency inversion | seed |
| [[Constructor]] | Method đặc biệt khởi tạo object: cấp phát memory, khởi tạo field, thiết lập invariant | seed |
| [[Access Modifier]] | Kiểm soát visibility: public (mọi nơi), private (chỉ class), protected (class + subclass), internal/package-private… | seed |
| [[Encapsulation]] | Nguyên tắc thiết kế: che giấu trạng thái bên trong (internal state/representation) của một module/object/actor, chỉ… | growing |
| [[Inheritance]] | Cơ chế OOP cho phép class con (derived) kế thừa field và method từ class cha (base): code reuse, polymorphism… | seed |
| [[Polymorphism]] | Khả năng code xử lý nhiều kiểu dữ liệu khác nhau thông qua giao diện chung (common interface) | growing |

### 1e. Phân phối lời gọi (dispatch)

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Static Dispatch]] | Cơ chế phân phối lời gọi hàm/method tại compile-time dựa trên static type — compiler emit direct call (hoặc inline)… | growing |
| [[Early Binding]] | Cơ chế quyết định method/function nào được gọi tại compile-time dựa trên static type (kiểu khai báo) của biến/con trỏ | growing |
| [[Dynamic Dispatch]] | Cơ chế quyết định method/function nào được gọi tại runtime dựa trên dynamic type (kiểu thực tế) của object, thay vì… | growing |
| [[Late Binding]] | Cơ chế quyết định phương thức/hàm/thành phần nào sẽ được thực thi tại runtime thay vì compile-time | growing |
| [[Virtual Method]] | Phương thức (method) được khai báo với từ khóa virtual (C++), hoặc mặc định virtual (Java), cho phép dynamic dispatch… | growing |
| [[VTable]] | Cấu trúc dữ liệu runtime dùng để triển khai dynamic dispatch (virtual method) trong OOP class-based (C++, Java, C#, D) | growing |

### 1f. Dòng Alan Kay, Smalltalk và lập trình trực tiếp

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Alan Kay]] | Khoa học máy tính người Mỹ, Turing Award 2003, cha đẻ của Smalltalk, OOP nguyên bản, GUI, Dynabook | growing |
| [[Smalltalk]] | Ngôn ngữ lập trình và môi trường phát triển đầu tiên hiện thực hóa đầy đủ OOP nguyên bản của Alan Kay (Xerox PARC… | growing |
| [[DoesNotUnderstand]] | Hook trong Smalltalk, Objective-C, Ruby, Groovy, JavaScript (Proxy) — được gọi khi object nhận message/selector mà… | growing |
| [[Dynabook]] | Khái niệm máy tính cá nhân di động do Alan Kay đề xuất (1968, 1972) — 'Personal computer for children of all ages' | growing |
| [[Live Programming]] | Phong cách lập trình nơi feedback loop giữa sửa code và thấy kết quả gần như tức thì — chương trình chạy liên tục… | growing |
| [[Hot Reload]] | Khả năng cập nhật code/module khi ứng dụng đang chạy mà không mất state (UI state, variable, session) | growing |
| [[Developer Experience]] | Tổng thể trải nghiệm của lập trình viên khi sử dụng công cụ, framework, API, platform: documentation quality… | seed |
| [[Human-Computer Interaction]] | Lĩnh vực nghiên cứu thiết kế, đánh giá, và triển khai hệ thống computing tương tác với con người: usability… | seed |
| [[GUI]] | Giao diện người dùng dựa trên đồ họa (hình ảnh, biểu tượng, cửa sổ) thay vì dòng lệnh văn bản (CLI) | growing |
| [[Personal Computing]] | Mô hình máy tính phục vụ cá nhân (khác với mainframe/time-sharing): máy tính để bàn, laptop, tablet, smartphone | seed |

### 1g. Ngôn ngữ và nền chạy

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[JVM]] | Java Virtual Machine — máy ảo thực thi bytecode Java và các ngôn ngữ khác (Scala, Kotlin, Clojure, Groovy...) | seed |
| [[Scala]] | Ngôn ngữ lập trình multi-paradigm (OOP + Functional) chạy trên JVM: type inference, pattern matching, case class… | seed |

## 2. Tài liệu (Lớp 2)

| Note | Nội dung cốt lõi | Trạng thái |
|---|---|---|
| [[Phân tích Alan Kay - OOP, Actor Model, CSP]] | So sánh bốn mô hình quanh triết lý thông điệp của Alan Kay: Smalltalk, OOP hiện đại, Actor Model (Erlang/Akka) và Goroutine/CSP (Go); khung Paul–Elder | growing |

## 3. Đường đọc gợi ý

1. **Ghép nối và che giấu:** [[Coupling]] → [[Cohesion]] → [[Coupling vs Cohesion]] → [[Information Hiding]] → [[Encapsulation]].
2. **Nguyên lý thiết kế:** [[Single Responsibility Principle]] → [[SOLID]] → [[Composition over Inheritance]] → [[Delegation]] → [[Fragile Base Class]].
3. **Mô hình đối tượng:** [[Lập trình hướng đối tượng]] → [[Class-based OOP]] và [[Prototype-based OOP]] → [[Inheritance]] → [[Polymorphism]].
4. **Lời gọi được phân phối thế nào:** [[Static Dispatch]] → [[Early Binding]] → [[Dynamic Dispatch]] → [[Late Binding]] → [[Virtual Method]] → [[VTable]].
5. **Hợp đồng và bất biến:** [[Design by Contract]] → [[Invariant]].
6. **Thiết kế hướng miền:** [[Domain-Driven Design]] → [[Entity]] → [[Value Object]].
7. **Tư tưởng gốc của OOP:** [[Alan Kay]] → [[Smalltalk]] → [[DoesNotUnderstand]] → [[Dynabook]] → [[Phân tích Alan Kay - OOP, Actor Model, CSP]] → [[MOC - Lập trình đồng thời và Mô hình Actor]].
8. **Lập trình trực tiếp:** [[Live Programming]] → [[Hot Reload]] → [[Developer Experience]].

## 4. Khoảng trống cần lấp

- [ ] Viết sâu 32 note còn là khung (thân bài còn `[Cần bổ sung]`, phần lớn `seed`) theo chuẩn §3.5 của AGENTS.md; ưu tiên note được nhiều note khác nhắc tới.
- [ ] **Devirtualization** — được 4 note nhắc tới nhưng chưa có note riêng: [[Dynamic Dispatch]], [[Early Binding]], [[Static Dispatch]], [[VTable]].
- [ ] **Field** — được 3 note nhắc tới nhưng chưa có note riêng: [[Access Modifier]], [[Constructor]], [[Object]].
- [ ] **Final Method** — được 3 note nhắc tới nhưng chưa có note riêng: [[Early Binding]], [[Sealed Class]], [[Static Dispatch]].
- [ ] **Generics** — được 3 note nhắc tới nhưng chưa có note riêng: [[Early Binding]], [[Polymorphism]], [[Static Dispatch]].
- [ ] **Monomorphization** — được 3 note nhắc tới nhưng chưa có note riêng: [[Dynamic Dispatch]], [[Early Binding]], [[Static Dispatch]].
- [ ] **Rich Domain Model** — được 3 note nhắc tới nhưng chưa có note riêng: [[Entity]], [[Getter-Setter Anti-pattern]], [[Value Object]].
- [ ] **Trait** — được 3 note nhắc tới nhưng chưa có note riêng: [[Inheritance]], [[Interface]], [[Polymorphism]].
- [ ] **AR/VR Interface** — được 2 note nhắc tới nhưng chưa có note riêng: [[GUI]], [[Human-Computer Interaction]].
- [ ] **Aggregate** — được 2 note nhắc tới nhưng chưa có note riêng: [[Domain-Driven Design]], [[Entity]].
- [ ] **Assertion** — được 2 note nhắc tới nhưng chưa có note riêng: [[Design by Contract]], [[Invariant]].
- [ ] **Decorator** — được 2 note nhắc tới nhưng chưa có note riêng: [[Delegation]], [[Design Patterns]].
- [ ] **Dependency Inversion** — được 2 note nhắc tới nhưng chưa có note riêng: [[Coupling]], [[Interface]].
- [ ] **Desktop Metaphor** — được 2 note nhắc tới nhưng chưa có note riêng: [[GUI]], [[Human-Computer Interaction]].
- [ ] **Developer Velocity** — được 2 note nhắc tới nhưng chưa có note riêng: [[Hot Reload]], [[Live Programming]].
- [ ] **Direct Manipulation** — được 2 note nhắc tới nhưng chưa có note riêng: [[GUI]], [[Human-Computer Interaction]].
- [ ] **Identity** — được 2 note nhắc tới nhưng chưa có note riêng: [[Entity]], [[Object]].
- [ ] **Inlining** — được 2 note nhắc tới nhưng chưa có note riêng: [[Early Binding]], [[Static Dispatch]].
- [ ] **Interface Segregation Principle** — được 2 note nhắc tới nhưng chưa có note riêng: [[Interface]], [[SOLID]].
- [ ] **Liskov Substitution Principle** — được 2 note nhắc tới nhưng chưa có note riêng: [[Inheritance]], [[SOLID]].
- [ ] **Metamedium** — được 2 note nhắc tới nhưng chưa có note riêng: [[Dynabook]], [[Personal Computing]].
- [ ] **Method** — được 2 note nhắc tới nhưng chưa có note riêng: [[Access Modifier]], [[Object]].
- [ ] **Overloading** — được 2 note nhắc tới nhưng chưa có note riêng: [[Polymorphism]], [[Static Dispatch]].
- [ ] **Postcondition** — được 2 note nhắc tới nhưng chưa có note riêng: [[Design by Contract]], [[Invariant]].
- [ ] **Precondition** — được 2 note nhắc tới nhưng chưa có note riêng: [[Design by Contract]], [[Invariant]].
- [ ] **Private Method** — được 2 note nhắc tới nhưng chưa có note riêng: [[Early Binding]], [[Static Dispatch]].
- [ ] **REPL** — được 2 note nhắc tới nhưng chưa có note riêng: [[Developer Experience]], [[Live Programming]].
- [ ] **Template** — được 2 note nhắc tới nhưng chưa có note riêng: [[Early Binding]], [[Static Dispatch]].
- [ ] **Time Travel Debugging** — được 2 note nhắc tới nhưng chưa có note riêng: [[Developer Experience]], [[Live Programming]].
- [ ] **Touch Interface** — được 2 note nhắc tới nhưng chưa có note riêng: [[GUI]], [[Human-Computer Interaction]].

> [!note]- Tham chiếu tiến chỉ nhắc một lần hoặc là tên riêng/công nghệ (102)
> Các tên dưới đây từng là link `[[...]]` trỏ vào chỗ trống; đã chuyển thành văn bản thường để không còn link gãy. Theo AGENTS.md §12.2, tên riêng và ví dụ không tự thành khái niệm Lớp 1; chỉ lập note khi đủ căn cứ.
>
> Ad-hoc Polymorphism; Adapter; Aggregate Root; Anti-pattern; Architecture; Behavioral; Bounded Context; Bret Victor; Builder; Bytecode; CI/CD; CLI; Clojure; Coupling Metrics; Creational; DCEVM; Default Constructor; Dependency Inversion Principle; Dependency Management; DevOps; Domain Event; Duck Typing; Eiffel; Equality; Eric Evans; Erlang Hot Upgrade; Example-Based Programming; Factory; Final Class; Functional Programming; Garbage Collection; Go Embedding; HotswapAgent; Image-based Development; Immutable; Initializer; Inline Cache; Interface Segregation; JIT; JRebel; Java; JavaScript; Jupyter; Kotlin; Kotlin Delegation; Laptop; Larry Constantine; Law of Demeter; Light Table; Liskov Substitution; Lisp; Methodology; Mock Object; Module System; Money; Multiple Inheritance; Objective-C; Open/Closed Principle; Override; Package; Parametric Polymorphism; Parnas; Private; Protected; Protocol; Proxy; Proxy (JavaScript); Proxy Pattern; Public; Pure Virtual; Pure Virtual Function; RTTI; Remote Messaging; Repository; Restricted Hierarchy; Robert C. Martin; Ruby; Runtime Assertion; Sealed Interface; Self (language); Singleton; Smalltalk Live Image; Software Architecture; Strategy; Structural; Structural Typing; Subtype Polymorphism; TUI; Tablet Computer; Tell Don't Ask; Template Method; Templates; Testing; ThinLTO; Type Class; Type Invariant; Type System; Ubiquitous Language; Virtual Inheritance; Wrapper; Xerox PARC; iPad.

## Ghi nguồn tham khảo

- Tài liệu trong vault: [[Phân tích Alan Kay - OOP, Actor Model, CSP]] (Lớp 2, có nguồn gốc ở `_source/`).

## Related

* * [[MOC - Lập trình đồng thời và Mô hình Actor]] — mô hình Actor và CSP, nơi ý tưởng "gửi thông điệp" của Alan Kay đi tiếp.
* * [[MOC - Nền tảng hình thức và Phân tích chương trình]] — nền tảng hình thức: kiểu, hợp đồng và phân tích chương trình.
* * [[MOC - Cơ sở dữ liệu và Hệ phân tán]] — Event Sourcing, CQRS và hệ phân tán, nơi thiết kế hướng miền gặp dữ liệu.
* * [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
