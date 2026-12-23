---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222224000'
name: Early Binding
skos:prefLabel: Early Binding
skos:altLabel:
- Static binding
- Compile-time binding
- Liên kết sớm
- Liên kết tĩnh
skos:definition: 'Cơ chế quyết định **method/function nào được gọi** tại **compile-time**
  dựa trên **static type** (kiểu khai báo) của biến/con trỏ. Ngược với **Late Binding**
  (Dynamic Dispatch). Triển khai: **Direct call** (non-virtual C++, static method,
  final method, private method), **Function template monomorphization** (C++ template,
  Rust generics), **Inline expansion**. Ưu điểm: Zero overhead, cho phép inlining,
  constant propagation, dead code elimination. Nhược điểm: Không polymorphism, không
  extensibility runtime.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Static Dispatch]]'
- '[[Lập trình hướng đối tượng]]'
skos.narrower: []
skos.related:
- '[[Static Dispatch]]'
- '[[Late Binding]]'
- '[[Dynamic Dispatch]]'
- '[[Virtual Method]]'
- '[[VTable]]'
- '[[Monomorphization]]'
- '[[Inlining]]'
- '[[Devirtualization]]'
- '[[Final Method]]'
- '[[Private Method]]'
- '[[Template]]'
- '[[Generics]]'
dateCreated: '2026-12-22T22:40:00+07:00'
dateModified: '2026-12-22T22:40:00+07:00'
inLanguage: vi
keywords:
- early-binding
- static-binding
- compile-time-binding
- static-dispatch
- direct-call
- monomorphization
- inlining
- devirtualization
- final-method
- private-method
- template
- generics
tags:
- early-binding
- static-binding
- compile-time-binding
- static-dispatch
- direct-call
- monomorphization
- inlining
- devirtualization
- final-method
- private-method
- template
- generics
creativeWorkStatus: growing
---



# Early Binding (Liên kết sớm)

## Định nghĩa cốt lõi (Definition)

**Early Binding** (Liên kết sớm / Static Binding / Compile-time Binding) là cơ chế quyết định **method/function nào được gọi** tại **compile-time** dựa trên **static type** (kiểu khai báo) của biến/con trỏ.

Ngược với **Late Binding** (Dynamic Dispatch) — quyết định tại runtime dựa trên dynamic type.

> *"Early binding = Compile-time knows exactly which function to call. Late binding = Runtime decides."*

## Trực giác & ẩn dụ

**Đơn đặt hàng có sẵn (Early) vs Gọi điện đặt hàng (Late):**
- **Early Binding:** Bạn có menu in sẵn, biết chính xác món nào gọi, gọi số cố định → nhanh, chắc chắn.
- **Late Binding:** Bạn gọi "Nhà hàng A" → người nhận điện thoại hỏi "Hôm nay có gì?" → bạn chọn theo menu hôm nay → linh hoạt nhưng chậm hơn một chút.

## Giải trừu tượng: 4 hình thức

### 1. Non-Virtual Method (C++) / Static Method / Final Method / Private Method
```cpp
class Base {
public:
    void nonVirtual() { std::cout << "Base\n"; }      // Early binding
    static void staticMethod() { }                    // Early binding
    final void finalMethod() { }                      // Early binding (C++11)
    private void privateMethod() { }                  // Early binding (không override)
};

Base* ptr = new Derived();
ptr->nonVirtual();   // Base::nonVirtual() — compile-time resolved
ptr->staticMethod(); // Base::staticMethod()
ptr->finalMethod();  // Base::finalMethod()
```
- **Direct call:** Compiler emit `call Base::nonVirtual` trực tiếp.
- **Inlining:** Compiler có thể inline (thay call bằng body function).
- **Zero overhead:** Không indirect call, không vptr load.

### 2. Template / Generics Monomorphization (C++ Template, Rust Generics)
```cpp
// C++ Template: Monomorphization at compile-time
template<typename T>
T max(T a, T b) { return a > b ? a : b; }

// Compiler sinh:
// int max<int>(int, int);
// double max<double>(double, double);
// MyType max<MyType>(MyType, MyType);

// Mỗi instantiation = Early binding, static dispatch
max(3, 5);      // Calls max<int> — direct call
max(3.14, 2.71); // Calls max<double> — direct call
```
- **Zero-cost abstraction:** Không overhead runtime, code sinh riêng cho từng type.
- **Trade-off:** Code bloat (binary size tăng).

### 3. Devirtualization (Compiler Optimization)
```cpp
// Compiler biến Late Binding → Early Binding khi có thể chứng minh type
class Final final { virtual void foo(); };
void call(Final* p) { p->foo(); }  // Devirtualized → direct call

// Local object
void foo() {
    Derived d;
    Base* p = &d;
    p->foo();  // Devirtualized: type known = Derived
}

// PGO (Profile-Guided Optimization): Speculative devirtualization
// Hot call site: if (vptr == Derived_vtable) Derived::foo() else virtual_call()
```

### 4. Inlining (Function Body Substitution)
```cpp
inline int add(int a, int b) { return a + b; }
// Compiler thay call add(3,5) bằng 3+5 = 8 (constant propagation)

// Early binding cho phép inlining
// Late binding (virtual) → khó inline (trừ devirtualization)
```

## So sánh: Early Binding vs Late Binding

| Tiêu chí | Early Binding (Static) | Late Binding (Dynamic) |
|---|---|---|
| **Resolution** | Compile-time (static type) | Runtime (dynamic type) |
| **Mechanism** | Direct call / Inline / Monomorphization | VTable / Message Dispatch / Dictionary |
| **Polymorphism** | Không (Parametric/Ad-hoc) | Subtype (Runtime) |
| **Overhead** | Zero (direct/inline) | 1 indirect call + cache miss |
| **Extensibility** | Compile-time (recompile) | Runtime (plugin, hot reload) |
| **Optimization** | Inlining, constant prop, DCE | Devirtualization, Inline Cache, PGO |
| **Code size** | Larger (monomorphization) | Smaller (shared code) |
| **Debugging** | Dễ (call stack rõ) | Khó (indirect, dynamic) |

## So sánh: Các ngôn ngữ

| Loại | C++ | Java | C# | Rust | Go | Python |
|---|---|---|---|---|---|---|
| **Default** | Early (non-virtual) | Late (virtual) | Early (non-virtual) | Early (monomorph) | Early (static) | Late (all) |
| **Virtual** | `virtual` keyword | Default (non-final) | `virtual` keyword | `dyn Trait` | Interface (implicit) | All methods |
| **Early binding** | Non-virtual, static, final, private, template | `final`, `private`, `static` | `sealed`, `static`, non-virtual | Generics (monomorph), `final` | All (no virtual) | Không có |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Early Binding = không OOP.** Sai — Early binding cho **Parametric Polymorphism** (Generics/Template) và **Ad-hoc Polymorphism** (Overloading, Trait/Concept). Chỉ Subtype Polymorphism dùng Late Binding.
- **Early Binding luôn nhanh hơn.** Thường đúng (zero overhead, inlining), nhưng **code bloat** từ monomorphization có thể gây cache miss, binary size lớn → chậm hơn trong một số trường hợp.
- **Early Binding = không thể thay đổi hành vi.** Sai — **Strategy Pattern** (composition), **Policy-based Design** (template parameter), **Function Pointer/Delegate** cho phép runtime behavior change với early binding core.
- **Câu hỏi tự kiểm:** (1) Hot path này có cần polymorphism không? (2) Có thể dùng template/generics thay vì virtual không? (3) Có `final`/`sealed` cho leaf class/method không? (4) Compiler có devirtualize được không (PGO/LTO)?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Static Dispatch]], [[Lập trình hướng đối tượng]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Static Dispatch]]
  - [[Late Binding]]
  - [[Dynamic Dispatch]]
  - [[Virtual Method]]
  - [[VTable]]
  - [[Monomorphization]]
  - [[Inlining]]
  - [[Devirtualization]]
  - [[Final Method]]
  - [[Private Method]]
  - [[Template]]
  - [[Generics]]

## Liên kết trong vault

- [[Static Dispatch]]
- [[Late Binding]]
- [[Dynamic Dispatch]]
- [[Virtual Method]]
- [[VTable]]
- [[Monomorphization]]
- [[Inlining]]
- [[Devirtualization]]
- [[Final Method]]
- [[Private Method]]
- [[Template]]
- [[Generics]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Bjarne Stroustrup, *The C++ Programming Language*.
- Scott Meyers, *Effective C++* (Item: Prefer non-virtual to virtual).
- C++ Core Guidelines: C.121, C.122.
- Rust Reference: Generics, Monomorphization.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
