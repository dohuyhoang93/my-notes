---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222213000'
name: Virtual Method
skos:prefLabel: Virtual Method
skos:altLabel:
- Phương thức ảo
- Virtual function
- Dynamic dispatch method
skos:definition: Phương thức (method) được khai báo với từ khóa `virtual` (C++), hoặc
  mặc định virtual (Java), cho phép **dynamic dispatch** — method gọi được quyết định
  tại **runtime** dựa trên **dynamic type** của object, không phải static type của
  con trỏ/tham chiếu. Cơ sở của **polymorphism** trong OOP class-based (C++, Java,
  C#). Khác với `final`/`sealed`/`non-virtual` (static dispatch).
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Lập trình hướng đối tượng]]'
- '[[Polymorphism]]'
skos.narrower: []
skos.related:
- '[[Lập trình hướng đối tượng]]'
- '[[Polymorphism]]'
- '[[Dynamic Dispatch]]'
- '[[VTable]]'
- '[[Late Binding]]'
- '[[Override]]'
- '[[Pure Virtual Function]]'
- '[[Abstract Class]]'
- '[[Interface]]'
- '[[Static Dispatch]]'
- '[[Early Binding]]'
dateCreated: '2026-12-22T21:30:00+07:00'
dateModified: '2026-12-22T21:30:00+07:00'
inLanguage: vi
keywords:
- virtual-method
- virtual-function
- dynamic-dispatch
- polymorphism
- vtable
- late-binding
- override
- pure-virtual
- abstract-class
- interface
tags:
- virtual-method
- virtual-function
- dynamic-dispatch
- polymorphism
- vtable
- late-binding
- override
- pure-virtual
- abstract-class
- interface
creativeWorkStatus: growing
skos:narrower:
- '[[VTable]]'
---



# Virtual Method (Phương thức ảo)

## Định nghĩa cốt lõi (Definition)

**Virtual Method** (Phương thức ảo) là phương thức cho phép **dynamic dispatch** — việc quyết định **method nào được gọi** diễn ra tại **runtime** dựa trên **dynamic type** (kiểu thực tế của object), không phải **static type** (kiểu của con trỏ/tham chiếu).

```cpp
// C++
class Base {
public:
    virtual void draw() { std::cout << "Base\n"; }  // Virtual
    void nonVirtual() { std::cout << "Base NV\n"; } // Non-virtual
};

class Derived : public Base {
public:
    void draw() override { std::cout << "Derived\n"; }  // Override
    void nonVirtual() { std::cout << "Derived NV\n"; }  // Hiding, not override
};

Base* ptr = new Derived();
ptr->draw();        // "Derived" — virtual → dynamic dispatch
ptr->nonVirtual();  // "Base" — non-virtual → static dispatch
```

## Trực giác & ẩn dụ

**Menu nhà hàng (Virtual) vs Đơn đặt cứng (Non-virtual):**
- **Virtual:** Khách gọi "Món đặc biệt hôm nay" → đầu bếp nấu theo menu hôm nay (dynamic — thay đổi theo ngày).
- **Non-virtual:** Khách gọi "Cơm gà" → luôn nhận cơm gà (static — cố định, không thay đổi).

## Giải trừu tượng: 3 tầng

### 1. Static Dispatch (Non-virtual / Early Binding)
```cpp
// Compile-time: compiler biết chính xác function address
// Direct call hoặc inline
obj.nonVirtual();  // Base::nonVirtual() — không phụ thuộc dynamic type
Base* ptr = new Derived();
ptr->nonVirtual();  // Vẫn gọi Base::nonVirtual()!
```
- **Compile-time resolution:** Không overhead runtime.
- **Không polymorphism:** Không thể override.

### 2. Dynamic Dispatch (Virtual / Late Binding)
```cpp
// Runtime: lookup vtable → function pointer
ptr->draw();  // Derived::draw() — vì ptr dynamic type = Derived

// C++: virtual keyword
// Java: default virtual (non-final, non-private, non-static)
// C#: virtual keyword + override
// Python: tất cả method đều virtual (dynamic)
```

### 3. VTable (Virtual Table) — Cơ chế triển khai
```cpp
// Mỗi class có virtual method → compiler sinh vtable (static array of function pointers)
// Object chứa hidden pointer (vptr) trỏ đến vtable của class nó

// Base vtable: [&Base::draw, &Base::virtualDestructor]
// Derived vtable: [&Derived::draw, &Derived::virtualDestructor]

// Object layout:
struct Base { void* vptr; /* data */ };
struct Derived { void* vptr; /* Base data */ /* Derived data */ };

// Dispatch:
void call_draw(Base* obj) {
    (*obj->vptr[0])(obj);  // obj->vptr[0] = Derived::draw
}
```
- **Single inheritance:** 1 vptr, vtable tuyến tính.
- **Multiple inheritance:** Nhiều vptr (mỗi base subobject).
- **Virtual inheritance:** Shared base → vptr phức tạp hơn.

## So sánh: Virtual vs Non-virtual vs Pure Virtual vs Final

| Tiêu chí | `virtual` | `non-virtual` | `pure virtual` (`=0`) | `final` / `sealed` |
|---|---|---|---|---|
| **Dispatch** | Dynamic | Static | Dynamic (abstract) | Static (không override) |
| **Override** | Có thể | Không (hiding) | Bắt buộc override | Không được override |
| **Instantiation** | Có thể | Có thể | Không (abstract class) | Có thể |
| **Overhead** | 1 indirect call | Direct/inline | Giống virtual | Direct/inline |
| **Use case** | Polymorphism | Performance, leaf method | Interface contract | Optimization, security |

## Pure Virtual & Abstract Class
```cpp
class Shape {
public:
    virtual double area() const = 0;  // Pure virtual
    virtual ~Shape() {}  // Virtual destructor bắt buộc!
};

class Circle : public Shape {
    double r;
public:
    double area() const override { return 3.14 * r * r; }
};
```
- **Pure virtual (`=0`):** Không implementation, bắt buộc derived override.
- **Abstract class:** Có ≥1 pure virtual → không thể instantiate.
- **Virtual destructor:** BẮT BUỘC cho base class có virtual method — đảm bảo derived destructor chạy khi `delete base_ptr`.

## Override & Hiding
```cpp
class Base {
public:
    virtual void foo() { }
    void bar() { }
};

class Derived : public Base {
public:
    void foo() override { }  // Override: OK, compile check signature
    void bar() { }           // Hiding: Base::bar() bị che, không phải override
    // void foo(int) override { }  // Compile error: signature mismatch
};
```
- **`override` (C++11/C#/Java `@Override`):** Compile-time check — đảm bảo thực sự override virtual method.
- **Hiding:** Non-virtual method cùng tên → derived che base, không polymorphism.

## So sánh: C++ vs Java vs C# vs Python

| Tiêu chí | C++ | Java | C# | Python |
|---|---|---|---|---|
| **Default** | Non-virtual | Virtual (non-final) | Non-virtual | Virtual (all) |
| **Keyword** | `virtual` | (mặc định) | `virtual` | (mặc định) |
| **Override** | `override` (C++11) | `@Override` | `override` | (mặc định) |
| **Pure virtual** | `= 0` | `abstract` | `abstract` | `raise NotImplementedError` |
| **Final/Sealed** | `final` (C++11) | `final` | `sealed` | (không có) |
| **Multiple inheritance** | Có (virtual inheritance) | Không (interface) | Không (interface) | Có (MRO) |
| **VTable** | Explicit per class | Implicit (per class) | Implicit (per class) | Dict per class (`__dict__`) |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Virtual method chậm.** Overhead = 1 indirect call (~1-2 CPU cycles). Modern CPU: branch prediction, speculative execution → gần bằng direct call. Chỉ tránh trong hot loop cực đoan (SIMD, DOD).
- **Destructor không virtual.** `delete base_ptr` → UB nếu derived có resource (memory, file, socket). **Luôn** virtual destructor cho base class có virtual method.
- **`override` không cần.** C++11 `override` catch lỗi signature mismatch tại compile-time. **Luôn dùng**.
- **Private virtual = không override được.** Sai — private virtual **có thể** override (access control ≠ override control). Dùng cho Template Method pattern.
- **Câu hỏi tự kiểm:** (1) Base class có virtual destructor không? (2) Có dùng `override` cho mọi override không? (3) Có cần pure virtual cho interface contract không? (4) Có tránh virtual call trong constructor/destructor không (vptr chưa setup/xóa)?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lập trình hướng đối tượng]], [[Polymorphism]], [[Dynamic Dispatch]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Lập trình hướng đối tượng]]
  - [[Polymorphism]]
  - [[Dynamic Dispatch]]
  - [[VTable]]
  - [[Late Binding]]
  - [[Override]]
  - [[Pure Virtual Function]]
  - [[Abstract Class]]
  - [[Interface]]
  - [[Static Dispatch]]
  - [[Early Binding]]

## Liên kết trong vault

- [[Lập trình hướng đối tượng]]
- [[Polymorphism]]
- [[Dynamic Dispatch]]
- [[VTable]]
- [[Late Binding]]
- [[Override]]
- [[Pure Virtual Function]]
- [[Abstract Class]]
- [[Interface]]
- [[Static Dispatch]]
- [[Early Binding]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Bjarne Stroustrup, *The C++ Programming Language* (4th ed.).
- Scott Meyers, *Effective C++* (Item: Make destructors virtual).
- C++ Core Guidelines: C.121, C.122, C.123.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
