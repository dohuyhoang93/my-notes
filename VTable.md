---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222214000'
name: VTable
skos:prefLabel: VTable
skos:altLabel:
- Virtual Table
- Bảng ảo
- Dispatch table
- V-table
skos:definition: 'Cấu trúc dữ liệu runtime dùng để triển khai **dynamic dispatch**
  (virtual method) trong OOP class-based (C++, Java, C#, D). Mỗi class có virtual
  method → compiler sinh một **static array of function pointers** (vtable). Mỗi object
  chứa **vptr (vtable pointer)** ẩn trỏ đến vtable của class nó. Dispatch: `obj->vptr[index]()`.
  Overhead: 1 indirect call + cache miss tiềm ẩn. Single inheritance: 1 vptr. Multiple
  inheritance: nhiều vptr. Virtual inheritance: shared base vptr.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Lập trình hướng đối tượng]]'
- '[[Virtual Method]]'
- '[[Dynamic Dispatch]]'
skos.narrower: []
skos.related:
- '[[Lập trình hướng đối tượng]]'
- '[[Virtual Method]]'
- '[[Dynamic Dispatch]]'
- '[[Late Binding]]'
- '[[Polymorphism]]'
- '[[Multiple Inheritance]]'
- '[[Virtual Inheritance]]'
- '[[RTTI]]'
- '[[ThinLTO]]'
- '[[Devirtualization]]'
dateCreated: '2026-12-22T21:40:00+07:00'
dateModified: '2026-12-22T21:40:00+07:00'
inLanguage: vi
keywords:
- vtable
- virtual-table
- dispatch-table
- vptr
- dynamic-dispatch
- virtual-method
- multiple-inheritance
- virtual-inheritance
- devirtualization
- rtti
tags:
- vtable
- virtual-table
- dispatch-table
- vptr
- dynamic-dispatch
- virtual-method
- multiple-inheritance
- virtual-inheritance
- devirtualization
- rtti
creativeWorkStatus: growing
---



# VTable (Virtual Table)

## Định nghĩa cốt lõi (Definition)

**VTable (Virtual Table / Bảng ảo)** là cấu trúc dữ liệu **static** (compile-time) dùng để triển khai **dynamic dispatch** cho **virtual method** trong các ngôn ngữ OOP class-based (C++, Java, C#, D, Rust `dyn Trait`).

- **Mỗi class** có virtual method → compiler sinh **một static array** (vtable) chứa **function pointers** trỏ đến implementation của các virtual method.
- **Mỗi object** instance của class đó chứa **hidden pointer (vptr)** trỏ đến vtable của class nó.
- **Dispatch:** `obj->vptr[index]()` — 1 indirect call qua function pointer.

## Trực giác & ẩn dụ

**Bảng tra cứu chức năng (Function directory):**
- Class = phòng ban. VTable = danh sách điện thoại nội bộ của phòng ban.
- Object = nhân viên. vptr = badge chỉ phòng ban nhân viên thuộc về.
- Gọi virtual method = "Gọi nội bộ theo số trên badge" — tra bảng phòng ban, gọi số tương ứng.

## Giải trừu tượng: 4 khía cạnh

### 1. Cấu trúc VTable & Object Layout (Single Inheritance)

```cpp
// C++ typical layout (Itanium ABI / MSVC similar)
class Base {
    virtual void foo();   // index 0
    virtual void bar();   // index 1
    virtual ~Base();      // index 2 (destructor)
    int x;
};

class Derived : public Base {
    virtual void foo() override;  // index 0 (override)
    virtual void baz();           // index 3 (new virtual)
    int y;
};

// VTable (static, per class)
// Base vtable: [&Base::foo, &Base::bar, &Base::~Base]
// Derived vtable: [&Derived::foo, &Derived::bar, &Derived::~Derived, &Derived::baz]

// Object layout:
struct Base { void* vptr; int x; };           // sizeof = 16 (64-bit)
struct Derived { void* vptr; int x; int y; }; // sizeof = 24 (64-bit)
// vptr trỏ đến vtable của class thực tế (Derived)
```

### 2. Dispatch Mechanism
```cpp
// Pseudo-code của dynamic dispatch
void call_foo(Base* obj) {
    // obj->vptr trỏ đến vtable của dynamic type (Derived)
    // Index 0 = foo()
    using FuncPtr = void (*)(Base*);
    FuncPtr func = reinterpret_cast<FuncPtr*>(obj->vptr)[0];
    func(obj);  // Indirect call: Derived::foo()
}

// Assembly (x86-64 typical):
// mov rax, [rdi]      ; load vptr from object
// mov rax, [rax]      ; load function pointer at index 0
// call rax            ; indirect call
```

### 3. Multiple Inheritance & Virtual Inheritance

```cpp
// Multiple Inheritance: Multiple vptrs
class Base1 { virtual void f1(); int a; };
class Base2 { virtual void f2(); int b; };
class Derived : public Base1, public Base2 {
    virtual void f1() override;
    virtual void f2() override;
    virtual void f3();
    int c;
};

// Object layout (typical):
// [vptr1 -> Base1 vtable] [a] [vptr2 -> Base2 vtable] [b] [c]
// Derived có 2 vptr (mỗi base subobject)
// Derived::f1() ở Base1 vtable index 0
// Derived::f2() ở Base2 vtable index 0
// Derived::f3() ở Derived vtable (phần mở rộng)

// Virtual Inheritance: Shared base
class Base { virtual void f(); };
class Derived1 : virtual public Base { };
class Derived2 : virtual public Base { };
class Final : public Derived1, public Derived2 { };
// Chỉ 1 Base subobject → 1 vptr cho Base
// Cần thunk (adjuster) để điều chỉnh this pointer khi gọi Base::f()
```

### 4. Devirtualization (Compiler Optimization)

```cpp
// Compiler có thể devirtualize (biến dynamic → static) khi:
// 1. Final class / final method
class Final final { virtual void foo(); };
void call(Final* p) { p->foo(); }  // Devirtualized → direct call

// 2. Local object, known type
void foo() {
    Derived d;
    Base* p = &d;
    p->foo();  // Devirtualized: p dynamic type known = Derived
}

// 3. Profile-guided optimization (PGO)
    // Hot virtual call → speculative devirtualization + guard
    if (obj->vptr == &Derived_vtable) Derived::foo(obj);
    else virtual_call(obj);

// 4. Link-time optimization (LTO/ThinLTO)
// Whole-program analysis → devirtualize across translation units
```

## So sánh: C++ vs Java vs C# vs Rust

| Tiêu chí | C++ (Itanium/MSVC) | Java (JVM) | C# (CLR) | Rust (`dyn Trait`) |
|