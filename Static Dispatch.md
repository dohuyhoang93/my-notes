---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222225000'
name: Static Dispatch
skos:prefLabel: Static Dispatch
skos:altLabel:
- Phân phối tĩnh
- Compile-time dispatch
- Early binding dispatch
skos:definition: 'Cơ chế phân phối lời gọi hàm/method tại **compile-time** dựa trên
  **static type** — compiler emit **direct call** (hoặc inline) thay vì lookup runtime.
  Triển khai: **Non-virtual method** (C++), **Static method**, **Final/sealed method**,
  **Private method**, **Template monomorphization** (C++ template, Rust generics),
  **Function overloading resolution**, **Monomorphization**. Ưu điểm: Zero overhead,
  cho phép inlining, constant propagation, dead code elimination, devirtualization.
  Là cơ sở của **Early Binding** và **Parametric/Ad-hoc Polymorphism**.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Lập trình hướng đối tượng]]'
skos.narrower: []
skos.related:
- '[[Early Binding]]'
- - - Late Binding
- - - Dynamic Dispatch
- - - Virtual Method
- - - VTable
- - - Monomorphization
- - - Inlining
- - - Devirtualization
- - - Overloading
- - - Template
- - - Generics
- - - Final Method
- - - Private Method
- - - Devirtualization
dateCreated: '2026-12-22T22:50:00+07:00'
dateModified: '2026-12-22T22:50:00+07:00'
inLanguage: vi
keywords:
- static-dispatch
- compile-time-dispatch
- early-binding
- direct-call
- monomorphization
- inlining
- devirtualization
- overloading
- template
- generics
- final-method
- private-method
tags:
- static-dispatch
- compile-time-dispatch
- early-binding
- direct-call
- monomorphization
- inlining
- devirtualization
- overloading
- template
- generics
- final-method
- private-method
creativeWorkStatus: growing
skos:narrower:
- '[[Early Binding]]'
---



# Static Dispatch (Phân phối tĩnh)

## Định nghĩa cốt lõi (Definition)

**Static Dispatch** (Phân phối tĩnh / Compile-time Dispatch) là cơ chế compiler **quyết định method/function nào được gọi tại compile-time** và emit **direct call** (hoặc inline) — không có lookup/runtime overhead.

Là cơ chế cốt lõi của **Early Binding** và thực thi **Parametric Polymorphism** (Generics/Template) và **Ad-hoc Polymorphism** (Overloading, Trait/Concept).

## Trực giác & ẩn dụ

**Sổ địa chỉ cá nhân (Static) vs Tra Google Maps (Dynamic):**
- **Static Dispatch:** Bạn có sổ địa chỉ cá nhân — tìm "Anh Nam" → luôn gọi 0909xxxxxx. Nhanh, chắc chắn, nhưng anh Nam đổi số → bạn phải cập nhật sổ (recompile).
- **Dynamic Dispatch:** Bạn tra Google Maps "Cà phê gần đây" → kết quả tùy vị trí, thời gian. Linh hoạt nhưng chậm hơn một chút.

## Giải trừu tượng: 4 hình thức chính

### 1. Non-Virtual / Static / Final / Private Method
```cpp
class Base {
public:
    void nonVirtual() { }           // Static dispatch
    static void staticMethod() { }  // Static dispatch
    final void finalMethod() { }    // Static dispatch (C++11)
    private void privateMethod() { } // Static dispatch (không override)
};

// Compiler emit: call Base::nonVirtual (direct)
// Có thể inline: thay call bằng body function
```

### 2. Template Monomorphization (C++) / Generics (Rust)
```cpp
// C++ Template
template<typename T>
T max(T a, T b) { return a > b ? a : b; }

// Compiler sinh code cho từng type:
max<int>(3, 5);      // Sinh max<int> → direct call
max<double>(3.14, 2.71); // Sinh max<double> → direct call

// Rust Generics: Monomorphization
fn max<T: PartialOrd>(a: T, b: T) -> T { if a > b { a } else { b } }
// rustc sinh max_i32, max_f64, ... → static dispatch
```

### 3. Function Overloading Resolution
```cpp
void print(int x) { std::cout << "int: " << x; }
void print(double x) { std::cout << "double: " << x; }
void print(const std::string& s) { std::cout << "string: " << s; }

// Compiler resolve tại compile-time dựa trên argument type:
print(42);       // → print(int)
print(3.14);     // → print(double)
print("hello");  // → print(string)
// Zero runtime overhead
```

### 4. Monomorphization (Rust/C++ Template) vs Type Erasure (Java)
```rust
// Rust: Monomorphization → Zero-cost abstraction
fn draw<T: Draw>(t: &T) { t.draw(); }
// rustc sinh draw_Circle, draw_Rect, ... → static dispatch per type
// Zero overhead, code bloat trade-off

// Java Generics: Type Erasure
<T extends Draw> void draw(T t) { t.draw(); }
// Runtime: chỉ có raw type Draw, cast ngầm
// Overhead: checkcast, không monomorphization
```

## So sánh: Static vs Dynamic Dispatch

| Tiêu chí | Static Dispatch | Dynamic Dispatch |
|---|---|---|
| **Resolution** | Compile-time (static type) | Runtime (dynamic type) |
| **Mechanism** | Direct call / Inline / Monomorphization | VTable / Message / Dictionary |
| **Polymorphism** | Parametric (Generics) / Ad-hoc (Overload) | Subtype (Virtual) |
| **Overhead** | Zero (direct/inline) | 1 indirect call + cache miss |
| **Inlining** | ✅ Dễ dàng | Khó (trừ devirtualization) |
| **Optimization** | Constant prop, DCE, vectorization | Devirtualization, Inline Cache |
| **Code size** | Larger (monomorphization bloat) | Smaller (shared code) |
| **Extensibility** | Recompile | Runtime (plugin, hot reload) |

## So sánh: Các ngôn ngữ

| Loại | C++ | Rust | Java | C# | Go | Python |
|---|---|---|---|---|---|---|
| **Default** | Static (non-virtual) | Static (monomorph) | Dynamic (virtual) | Static (non-virtual) | Static (interface) | Dynamic |
| **Static dispatch** | Non-virtual, template, static, final | Generics (monomorph), static | `final`, `static`, `private` | `sealed`, `static`, non-virtual | All (no virtual) | Không có |
| **Dynamic dispatch** | `virtual` | `dyn Trait` | Default (non-final) | `virtual` | Interface | All methods |

## Optimization: Inlining & Devirtualization

### Inlining (Function Body Substitution)
```cpp
inline int add(int a, int b) { return a + b; }
// Compiler thay call add(3,5) bằng 3+5
// → Constant propagation: add(3,5) → 8
// → Dead code elimination: if (add(3,5) > 10) ... → if (8 > 10) → false → remove branch

// Static dispatch cho phép inlining aggressive
// Dynamic dispatch → khó inline (trừ devirtualization)
```

### Devirtualization (Static Dispatch từ Dynamic)
```cpp
// Compiler biến virtual call → static dispatch khi chứng minh được type
class Final final { virtual void foo(); };
void call(Final* p) { p->foo(); }  // Devirtualized → direct call

// Local object, known type
void foo() {
    Derived d;
    Base* p = &d;
    p->foo();  // Devirtualized: type known = Derived
}

// PGO/LTO: Speculative devirtualization + guard
if (obj->vptr == &Derived_vtable) Derived::foo(obj);
else virtual_call(obj);
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Static Dispatch = không OOP.** Sai — Static dispatch là cơ chế cho **Parametric Polymorphism** (Generics) và **Ad-hoc Polymorphism** (Overloading, Trait/Concept). OOP không chỉ là Subtype Polymorphism.
- **Static Dispatch luôn nhanh hơn.** Thường đúng (zero overhead, inlining), nhưng **code bloat** từ monomorphization có thể gây **I-cache miss**, binary size lớn → chậm hơn trong một số trường hợp (embedded, mobile).
- **Static Dispatch = không extensibility.** Sai — **Policy-based Design** (template parameter), **Strategy Pattern** (composition), **Function Object/Delegate** cho phép runtime behavior change với static dispatch core.
- **Câu hỏi tự kiểm:** (1) Hot path này có cần polymorphism không? (2) Có thể dùng template/generics thay vì virtual không? (3) Có `final`/`sealed` cho leaf class/method không? (4) Compiler có devirtualize được không (PGO/LTO)?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Early Binding]], [[Lập trình hướng đối tượng]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Early Binding]]
  - [[Late Binding]]
  - [[Dynamic Dispatch]]
  - [[Virtual Method]]
  - [[VTable]]
  - [[Monomorphization]]
  - [[Inlining]]
  - [[Devirtualization]]
  - [[Overloading]]
  - [[Template]]
  - [[Generics]]
  - [[Final Method]]
  - [[Private Method]]
  - [[Devirtualization]]

## Liên kết trong vault

- [[Early Binding]]
- [[Late Binding]]
- [[Dynamic Dispatch]]
- [[Virtual Method]]
- [[VTable]]
- [[Monomorphization]]
- [[Inlining]]
- [[Devirtualization]]
- [[Overloading]]
- [[Template]]
- [[Generics]]
- [[Final Method]]
- [[Private Method]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Bjarne Stroustrup, *The C++ Programming Language*.
- Scott Meyers, *Effective C++* (Item: Prefer non-virtual to virtual).
- Rust Reference: Generics, Monomorphization.
- C++ Core Guidelines: C.121, C.122.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
