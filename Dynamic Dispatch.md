---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222220000'
name: Dynamic Dispatch
skos:prefLabel: Dynamic Dispatch
skos:altLabel:
- Phân phối động
- Late binding dispatch
- Runtime dispatch
skos:definition: 'Cơ chế quyết định **method/function nào được gọi** tại **runtime**
  dựa trên **dynamic type** (kiểu thực tế) của object, thay vì static type (kiểu khai
  báo). Cơ sở của **subtype polymorphism** (virtual method, interface, trait object).
  Triển khai chính: **VTable** (C++, Java, C#), **Message Dispatch** (Smalltalk, ObjC),
  **Dictionary Passing** (Haskell typeclass, Rust trait). Overhead: 1 indirect call
  + cache miss. Optimization: **Devirtualization** (final, local, PGO, LTO, monomorphization).'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Lập trình hướng đối tượng]]'
- '[[Polymorphism]]'
skos.narrower: []
skos.related:
- '[[Lập trình hướng đối tượng]]'
- '[[Polymorphism]]'
- '[[Virtual Method]]'
- '[[VTable]]'
- '[[Late Binding]]'
- '[[Message Passing]]'
- '[[Devirtualization]]'
- '[[Monomorphization]]'
- '[[Inline Cache]]'
- '[[Static Dispatch]]'
- '[[Early Binding]]'
dateCreated: '2026-12-22T22:00:00+07:00'
dateModified: '2026-12-22T22:00:00+07:00'
inLanguage: vi
keywords:
- dynamic-dispatch
- late-binding
- virtual-dispatch
- polymorphism
- vtable
- devirtualization
- monomorphization
- inline-cache
- static-dispatch
- early-binding
tags:
- dynamic-dispatch
- late-binding
- virtual-dispatch
- polymorphism
- vtable
- devirtualization
- monomorphization
- inline-cache
- static-dispatch
- early-binding
creativeWorkStatus: growing
skos:narrower:
- '[[VTable]]'
---



# Dynamic Dispatch (Phân phối động)

## Định nghĩa cốt lõi (Definition)

**Dynamic Dispatch (Phân phối động)** là cơ chế quyết định **method/function nào được gọi** tại **runtime** dựa trên **dynamic type** (kiểu thực tế của object), không phải **static type** (kiểu khai báo của biến/con trỏ).

> *"Dynamic dispatch enables polymorphism: the same code can invoke different implementations depending on the actual object type at runtime."*

Là cơ sở của **Subtype Polymorphism** — một trong 4 loại polymorphism.

## Trực giác & ẩn dụ

**Tra cứu danh bạ (Runtime) vs Sổ địa chỉ in sẵn (Compile-time):**
- **Static Dispatch:** Bạn có sổ địa chỉ in sẵn — tìm "Nguyễn Văn A" → luôn gọi số 0123456789 (cố định).
- **Dynamic Dispatch:** Bạn tra Google Maps real-time — tìm "Cà phê gần đây" → kết quả thay đổi theo vị trí bạn (runtime context).

## Giải trừu tượng: 4 triển khai chính

### 1. VTable (Virtual Table) — C++, Java, C#, D
```cpp
// C++: VTable per class, vptr per object
class Base { virtual void foo(); };
class Derived : public Base { void foo() override; };

// Dispatch:
void call(Base* p) {
    // p->vptr[0]()  -- indirect call qua function pointer
    p->foo();  // Derived::foo() nếu p trỏ đến Derived
}
```
- **Overhead:** 1 vptr load + 1 indirect call + potential cache miss.
- **Optimization:** Devirtualization (final, local, PGO, LTO).

### 2. Message Dispatch — Smalltalk, Objective-C, Ruby
```smalltalk
"Smalltalk: Message send"
anObject aMessage: withArguments.
"Lookup: receiver class → methodDict[selector] → superclass chain → doesNotUnderstand:"

"Objective-C: objc_msgSend"
objc_msgSend(receiver, selector, args...);
"Cache: selector -> IMP (method implementation) per class"
```
- **Selector-based:** Method = selector (string/symbol), không phải vtable index.
- **Inline Cache:** Cache selector→IMP tại call site (polymorphic inline cache).
- **Dynamic:** Có thể thêm method tại runtime, `doesNotUnderstand:`/`forwardInvocation:`.

### 3. Dictionary Passing — Haskell Typeclass, Rust Trait Object
```haskell
-- Haskell: Typeclass = implicit dictionary parameter
class Show a where show :: a -> String
instance Show Int where show = ...
-- show @Int 42  -- GHC passes Show Int dictionary implicitly

-- Rust: dyn Trait = fat pointer (data ptr + vtable ptr)
trait Draw { fn draw(&self); }
struct Circle { r: f64 }
impl Draw for Circle { fn draw(&self) { ... } }
fn draw_all(shapes: &[&dyn Draw]) { for s in shapes { s.draw(); } }
-- &dyn Draw = { data_ptr: *const Circle, vtable_ptr: &DrawVTable }
```
- **Explicit dictionary:** Function nhận thêm parameter (dictionary/vtable) chứa method pointers.
- **Monomorphization (Rust generics):** `fn draw<T: Draw>(t: &T)` → compile-time monomorphization → static dispatch.
- **Trait Object:** `dyn Draw` → dynamic dispatch qua fat pointer.

### 4. Multimethod / Multiple Dispatch — Julia, Clojure, Dylan
```julia
# Julia: Multiple dispatch trên tất cả arguments
abstract type Shape end
struct Circle <: Shape r::Float64 end
struct Rect <: Shape w::Float64; h::Float64 end

area(c::Circle) = π * c.r^2
area(r::Rect) = r.w * r.h

# Dispatch trên TẤT CẢ arguments
intersect(c::Circle, r::Rect) = ...
intersect(r::Rect, c::Circle) = intersect(c, r)  # Symmetric
```
- **Dispatch trên N arguments** — không chỉ receiver.
- **Type-based:** Chọn method khớp nhất (most specific) theo type hierarchy.

## So sánh: Dispatch Mechanisms

| Cơ chế | Ngôn ngữ | Lookup | Overhead | Extensibility |
|---|---|---|---|---|
| **VTable** | C++, Java, C#, D | Index (O(1)) | 1 indirect call | Compile-time (class) |
| **Message Dispatch** | Smalltalk, ObjC, Ruby | Hash/selector (O(1) amortized) | Cache lookup | Runtime (add method) |
| **Dictionary/Interface Table** | Haskell, Rust, Go | Hash/linear (O(1) amortized) | 1-2 deref | Runtime (impl anywhere) |
| **Multimethod** | Julia, Clojure | Type lattice (O(log n)) | Cache + guard | Runtime (defmethod) |

## Optimization: Devirtualization & Inline Cache

### Devirtualization (Static Dispatch từ Dynamic)
```cpp
// 1. Final class/method
class Final final { virtual void foo(); };
void call(Final* p) { p->foo(); }  // → direct call

// 2. Local object, known type
void foo() {
    Derived d;
    Base* p = &d;
    p->foo();  // Devirtualized: type known
}

// 3. Profile-Guided Optimization (PGO)
    // Hot call site: speculative devirtualization + guard
    if (obj->vptr == &Derived_vtable) Derived::foo(obj);
    else virtual_call(obj);

// 4. Link-Time Optimization (LTO/ThinLTO)
    // Whole-program analysis across TUs

// 5. Monomorphization (Rust/C++ Template)
template<typename T> void draw(T& t) { t.draw(); }  // → static dispatch per T
// Zero overhead, code bloat trade-off
```

### Inline Cache (Message Dispatch / JVM)
```java
// JVM: Inline Cache at call site
// Monomorphic: 1 type seen → direct call + guard
// Polymorphic: 2-4 types → inline cache array
// Megamorphic: >4 types → vtable lookup (slow)

// V8 (JavaScript): Inline Cache + Hidden Class (Map)
// property access: obj.x → Map transition → fast property load
```

## So sánh: Dynamic vs Static Dispatch

| Tiêu chí | Dynamic Dispatch | Static Dispatch |
|---|---|---|
| **Resolution** | Runtime (dynamic type) | Compile-time (static type) |
| **Mechanism** | VTable / Message / Dictionary | Direct call / Inline / Monomorphization |
| **Polymorphism** | Subtype (runtime) | Parametric (compile-time) / Ad-hoc |
| **Overhead** | Indirect call + cache miss | Zero (direct/inline) |
| **Extensibility** | Runtime (plugin, hot reload) | Compile-time (recompile) |
| **Optimization** | Devirtualization, Inline Cache | Inlining, Constant propagation |
| **Code size** | Small (shared code) | Large (monomorphization bloat) |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Dynamic dispatch chậm.** Overhead ~1-2 cycles (indirect call) + cache miss. Modern CPU: branch prediction, speculative execution → gần bằng static. Chỉ tránh trong hot loop cực đoan (SIMD, DOD).
- **Virtual call không thể inline.** Devirtualization (final, local, PGO, LTO) + monomorphization → inline được. JIT (JVM, V8) inline hot virtual call.
- **Trait object = zero-cost abstraction.** `dyn Trait` = fat pointer (data + vtable) + dynamic dispatch. Zero-cost chỉ với generics (monomorphization).
- **Câu hỏi tự kiểm:** (1) Hot path có dynamic dispatch có thể devirtualize không? (2) Có dùng `final`/`sealed` cho leaf class không? (3) Profile-guided optimization có bật không? (4) Có cần monomorphization cho hot generic code không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lập trình hướng đối tượng]], [[Polymorphism]], [[Virtual Method]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Lập trình hướng đối tượng]]
  - [[Polymorphism]]
  - [[Virtual Method]]
  - [[VTable]]
  - [[Late Binding]]
  - [[Message Passing]]
  - [[Devirtualization]]
  - [[Monomorphization]]
  - [[Inline Cache]]
  - [[Static Dispatch]]
  - [[Early Binding]]

## Liên kết trong vault

- [[Lập trình hướng đối tượng]]
- [[Polymorphism]]
- [[Virtual Method]]
- [[VTable]]
- [[Late Binding]]
- [[Message Passing]]
- [[Devirtualization]]
- [[Monomorphization]]
- [[Inline Cache]]
- [[Static Dispatch]]
- [[Early Binding]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Bjarne Stroustrup, *The C++ Programming Language*.
- Iain Craig, *Object-Oriented Programming Languages: Interpretation*.
- Rust Reference: Trait Objects.
- JVM Specification: Method Invocation.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
