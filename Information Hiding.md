---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222230000'
name: Information Hiding
skos:prefLabel: Information Hiding
skos:altLabel:
- Che giấu thông tin
- Data hiding
- Encapsulation
skos:definition: 'Nguyên tắc thiết kế phần mềm: **che giấu chi tiết triển khai (implementation
  details)** của một module/class/component sau một **giao diện ổn định (stable interface)**.
  Mục tiêu: giảm **coupling**, cho phép **thay đổi triển khai mà không phá vỡ client**,
  bảo vệ **invariant**. Khác với **Encapsulation**: Encapsulation = gom data + behavior;
  Information Hiding = chủ động che giấu decision points (design decisions) dễ thay
  đổi. Nguyên gốc: David Parnas (1972) — ''On the Criteria To Be Used in Decomposing
  Systems into Modules''.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Software Design]]'
- '[[Encapsulation]]'
skos.narrower: []
skos.related:
- '[[Encapsulation]]'
- '[[Invariant]]'
- '[[Coupling]]'
- '[[Cohesion]]'
- '[[Abstraction]]'
- '[[Module]]'
- '[[Interface]]'
- '[[Getter/Setter Anti-pattern]]'
- '[[Data-Oriented Design]]'
- '[[Parnas]]'
dateCreated: '2026-12-22T23:00:00+07:00'
dateModified: '2026-12-22T23:00:00+07:00'
inLanguage: vi
keywords:
- information-hiding
- encapsulation
- parnas
- coupling
- cohesion
- invariant
- abstraction
- module
- interface
- design-decision
tags:
- information-hiding
- encapsulation
- parnas
- coupling
- cohesion
- invariant
- abstraction
- module
- interface
- design-decision
creativeWorkStatus: growing
skos:narrower:
- '[[Invariant]]'
- '[[Getter-Setter Anti-pattern]]'
---



# Information Hiding (Che giấu thông tin)

## Định nghĩa cốt lõi (Definition)

**Information Hiding** (Che giấu thông tin) là nguyên tắc thiết kế: **che giấu chi tiết triển khai (implementation details)** của một module/class/component sau một **giao diện ổn định (stable interface)**.

> *"Every module is characterized by its knowledge of a design decision which it hides from all others."* — David Parnas (1972)

Khác với **Encapsulation**:
| Khía cạnh | Encapsulation | Information Hiding |
|---|---|---|
| **Focus** | Gom data + behavior vào một đơn vị | Che giấu **decision points** (quyết định thiết kế) dễ thay đổi |
| **Mức độ** | Syntax/language feature (private, module) | Architectural principle |
| **Câu hỏi** | "Data có bị gom lại không?" | "Client có phụ thuộc vào chi tiết triển khai không?" |

## Trực giác & ẩn dụ

**Cái hộp đen (Black box):**
- Bạn chỉ thấy **nút bấm** (interface).
- Bên trong có thể là **cơ khí, điện tử, phần mềm** — không quan trọng.
- Đổi bên trong → nút bấm vẫn hoạt động (interface ổn định).

**Khác với "Getter/Setter = Information Hiding":**
- Nếu class có `getX()`, `setX()` cho mọi field → **không information hiding** — client biết representation (type, tên, cấu trúc).
- Information hiding thật: **Client không biết representation** — chỉ biết *gì* (what), không biết *như thế nào* (how).

## Giải trừu tượng: 4 nguyên tắc

### 1. Hide Design Decisions (Che giấu quyết định thiết kế)
```cpp
// SAI: Client phụ thuộc vào representation
class Stack {
public:
    std::vector<int> data;  // Client biết dùng vector
    void push(int x) { data.push_back(x); }
    int pop() { int x = data.back(); data.pop_back(); return x; }
};

// ĐÚNG: Hide representation
class Stack {
    // Private: representation ẩn hoàn toàn
    // Có thể dùng vector, array, linked list, small buffer optimization...
    struct Impl; std::unique_ptr<Impl> pImpl;  // Pimpl idiom
public:
    void push(int x);  // Interface ổn định
    int pop();
    bool empty() const;
};
```

### 2. Stable Interface (Giao diện ổn định)
```cpp
// Interface chỉExpose WHAT, không HOW
interface Repository {
    User findById(ID id);           // WHAT: tìm user
    List<User> findByName(String);  // WHAT: tìm theo tên
    void save(User user);           // WHAT: lưu user
    // KHÔNG expose: SQL, Table name, Column, Index, Cache strategy
}

// Implementation có thể đổi:
// - SQL → NoSQL
// - Table schema change
// - Add cache layer
// - Sharding
// Client code KHÔNG cần sửa
```

### 3. Protect Invariants (Bảo vệ bất biến)
```cpp
// SAI: Public field → invariant có thể vi phạm
class BankAccount {
public:
    double balance = 0;  // Client có thể: account.balance = -1000
};

// ĐÚNG: Method enforce invariant
class BankAccount {
private:
    double balance = 0;  // Private: invariant bảo vệ
public:
    void deposit(double amount) {
        if (amount <= 0) throw InvalidAmount();
        balance += amount;  // Invariant: balance >= 0 luôn đúng
    }
    void withdraw(double amount) {
        if (amount <= 0) throw InvalidAmount();
        if (amount > balance) throw InsufficientFunds();
        balance -= amount;
    }
    double getBalance() const { return balance; }  // Read-only access
};
```

### 4. Reduce Coupling (Giảm coupling)
```
Tight Coupling (No Information Hiding):
Client → knows: class name, field name, field type, method signature, internal algorithm
→ Change implementation → Client break

Loose Coupling (Information Hiding):
Client → knows: interface (method signature, contract)
→ Change implementation → Client unaffected
```

## So sánh: Information Hiding vs Encapsulation vs Abstraction

| Khái niệm | Focus | Mức độ | Ví dụ |
|---|---|---|---|
| **Abstraction** | WHAT (gì) — essential characteristics | Conceptual | Interface, Abstract class |
| **Encapsulation** | Gom data + behavior | Language feature | `class`, `module`, `private` |
| **Information Hiding** | HOW (như thế nào) — design decisions | Architectural principle | Pimpl, Interface, Factory |

## Ví dụ: Pimpl Idiom (C++)

```cpp
// Header (public interface) — compile firewall
class Widget {
public:
    Widget();
    ~Widget();
    Widget(Widget&&) noexcept;
    Widget& operator=(Widget&&) noexcept;
    void draw();      // Stable interface
    void resize(int w, int h);
private:
    struct Impl;              // Forward declaration
    std::unique_ptr<Impl> pImpl;  // Opaque pointer
};

// Source (implementation) — change freely
struct Widget::Impl {
    std::vector<Shape> shapes;  // Representation detail
    Cache cache;                // Implementation detail
    void drawImpl() { /* complex rendering */ }
};

Widget::Widget() : pImpl(std::make_unique<Impl>()) {}
Widget::~Widget() = default;
Widget::Widget(Widget&&) noexcept = default;
Widget& Widget::operator=(Widget&&) noexcept = default;

void Widget::draw() { pImpl->drawImpl(); }
void Widget::resize(int w, int h) { pImpl->resizeImpl(w, h); }

// Lợi ích:
// 1. Header không include <vector>, <Cache>, <Shape> → compile faster
// 2. Change Impl không recompile client
// 3. ABI stable (binary compatible)
// 4. Representation hoàn toàn ẩn
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Getter/Setter = Information Hiding.** Sai — getter/setter cho mọi field = **vi phạm** information hiding (client biết representation). Information hiding = **chỉ expose behavior (method có ý nghĩa business)**.
- **Private field = Information Hiding.** Sai — Private chỉ là **language enforcement**. Nếu getter/setter expose field → vẫn vi phạm. Information hiding = **client không thể suy ra representation**.
- **Interface = Information Hiding.** Interface là **công cụ** để information hiding. Nhưng interface expose quá chi tiết (ví dụ: `List<User> findBySql(String sql)`) → vẫn vi phạm.
- **Câu hỏi tự kiểm:** (1) Client có thể suy ra representation (container type, field name, algorithm) từ interface không? (2) Có thể đổi implementation (container, algorithm, storage) mà không sửa client không? (3) Invariant có được enforce bởi method không? (4) Có dùng Pimpl/Interface/Factory để hide implementation không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Software Design]], [[Encapsulation]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Encapsulation]]
  - [[Invariant]]
  - [[Coupling]]
  - [[Cohesion]]
  - [[Abstraction]]
  - [[Module]]
  - [[Interface]]
  - [[Getter/Setter Anti-pattern]]
  - [[Data-Oriented Design]]
  - [[Parnas]]

## Liên kết trong vault

- [[Encapsulation]]
- [[Invariant]]
- [[Coupling]]
- [[Cohesion]]
- [[Abstraction]]
- [[Module]]
- [[Interface]]
- [[Getter/Setter Anti-pattern]]
- [[Data-Oriented Design]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- David Parnas, *On the Criteria To Be Used in Decomposing Systems into Modules* (1972).
- Bertrand Meyer, *Object-Oriented Software Construction* (1988).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
