---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222215000'
name: Polymorphism
skos:prefLabel: Polymorphism
skos:altLabel:
- Đa hình
- Polymorphic
- Đa hình học
skos:definition: 'Khả năng code xử lý **nhiều kiểu dữ liệu khác nhau** thông qua **giao
  diện chung (common interface)**. 4 loại chính: (1) **Subtype polymorphism** (OOP
  virtual method, interface) — dynamic dispatch; (2) **Parametric polymorphism** (Generics,
  Templates) — compile-time, type parameter; (3) **Ad-hoc polymorphism** (Overloading,
  Type class, Trait) — cùng tên, hành vi khác theo kiểu; (4) **Coercion polymorphism**
  (Implicit conversion) — tự động chuyển kiểu. Polymorphism cho phép **code reuse**
  và **extensibility** mà không sửa code client.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Lập trình hướng đối tượng]]'
- '[[Programming]]'
skos.narrower: []
skos.related:
- '[[Lập trình hướng đối tượng]]'
- '[[Virtual Method]]'
- '[[Dynamic Dispatch]]'
- '[[Generics]]'
- '[[Templates]]'
- '[[Type Class]]'
- '[[Trait]]'
- '[[Interface]]'
- '[[Overloading]]'
- '[[Duck Typing]]'
- '[[Structural Typing]]'
- '[[Ad-hoc Polymorphism]]'
- '[[Parametric Polymorphism]]'
- '[[Subtype Polymorphism]]'
dateCreated: '2026-12-22T21:50:00+07:00'
dateModified: '2026-12-22T21:50:00+07:00'
inLanguage: vi
keywords:
- polymorphism
- da-hinh
- subtype-polymorphism
- parametric-polymorphism
- ad-hoc-polymorphism
- generics
- templates
- type-class
- trait
- interface
- overloading
- duck-typing
tags:
- polymorphism
- da-hinh
- subtype-polymorphism
- parametric-polymorphism
- ad-hoc-polymorphism
- generics
- templates
- type-class
- trait
- interface
- overloading
- duck-typing
creativeWorkStatus: growing
skos:narrower:
- '[[Dynamic Dispatch]]'
- '[[Virtual Method]]'
---



# Polymorphism (Đa hình)

## Định nghĩa cốt lõi (Definition)

**Polymorphism (Đa hình)** là khả năng một đoạn code (function, method, operator) hoạt động chính xác với **nhiều kiểu dữ liệu khác nhau** thông qua **một giao diện chung**.

> *"Polymorphism allows you to write code that works with multiple types, as long as they share a common interface."*

## 4 Loại Polymorphism (Cardelli & Wegner, 1985)

### 1. Subtype Polymorphism (Polymorphism kiểu con) — OOP Classic
```cpp
// C++: Virtual method
class Animal { public: virtual void speak() = 0; };
class Dog : public Animal { void speak() override { cout << "Woof"; } };
class Cat : public Animal { void speak() override { cout << "Meow"; } };

void makeSpeak(Animal* a) { a->speak(); }  // Polymorphic: works with any Animal*
```
- **Dynamic dispatch:** Method quyết định tại runtime dựa trên dynamic type.
- **Liskov Substitution Principle:** Derived type có thể thay thế Base type.
- **Languages:** C++ (virtual), Java (default), C# (virtual), Python (all methods).

### 2. Parametric Polymorphism (Polymorphism tham số) — Generics/Templates
```cpp
// C++ Template
template<typename T>
T max(T a, T b) { return a > b ? a : b; }

// Java Generics
<T extends Comparable<T>> T max(T a, T b) { return a.compareTo(b) > 0 ? a : b; }

// Rust Generics
fn max<T: PartialOrd>(a: T, b: T) -> T { if a > b { a } else { b } }

// Haskell: parametric polymorphism thuần túy
max :: Ord a => a -> a -> a
max a b = if a > b then a else b
```
- **Compile-time:** Type parameter `T` thay thế bằng concrete type.
- **Monomorphization (C++/Rust):** Code sinh ra cho mỗi type cụ thể → zero-cost.
- **Type Erasure (Java):** Runtime chỉ còn raw type, cast ngầm.

### 3. Ad-hoc Polymorphism (Polymorphism ad-hoc) — Overloading / Type Class / Trait
```cpp
// C++ Overloading
void print(int x) { cout << "int: " << x; }
void print(double x) { cout << "double: " << x; }
void print(string x) { cout << "string: " << x; }

// Haskell Type Class
class Show a where show :: a -> String
instance Show Int where show = ...
instance Show Bool where show = ...

// Rust Trait
trait Display { fn fmt(&self, f: &mut Formatter) -> Result; }
impl Display for Int { ... }
impl Display for String { ... }

// Swift Protocol
protocol CustomStringConvertible { var description: String { get } }
```
- **Overloading:** Cùng tên function, khác signature (compile-time resolution).
- **Type Class / Trait / Protocol:** Định nghĩa behavior contract, implement cho type bất kỳ (retroactive).

### 4. Coercion Polymorphism (Polymorphism ép kiểu) — Implicit Conversion
```cpp
// C++ Implicit Conversion
void func(double x) { cout << x; }
func(42);  // int → double (widening)

// C++ User-defined Conversion
struct Rational {
    int num, den;
    operator double() const { return double(num) / den; }
};
Rational r{1, 2};
double d = r;  // Rational → double (user-defined)
```
- **Implicit:** Compiler tự chèn conversion.
- **Explicit:** Cần cast (`static_cast`, `as`, `into()`).

## So sánh 4 Loại

| Loại | Thời điểm resolve | Cơ chế | Ví dụ ngôn ngữ | Overhead |
|---|---|---|---|---|
| **Subtype** | Runtime | Dynamic dispatch (vtable) | C++ virtual, Java, Python | 1 indirect call |
| **Parametric** | Compile-time | Monomorphization / Type erasure | C++ template, Java generics, Rust generics | Zero (monomorph) / Cast (erasure) |
| **Ad-hoc** | Compile-time | Overloading resolution / Dictionary passing | C++ overload, Haskell typeclass, Rust trait | Zero (compile-time) |
| **Coercion** | Compile-time | Implicit conversion | C++ conversion, Scala implicit | Conversion cost |

## Polymorphism trong các ngôn ngữ

| Loại | C++ | Java | C# | Rust | Python | Go |
|---|---|---|---|---|---|---|
| **Subtype** | `virtual` | Mặc định | `virtual`/`override` | `dyn Trait` | Mọi method | Interface (implicit) |
| **Parametric** | Template | Generics (erasure) | Generics (reified) | Generics (monomorph) | Không (duck typing) | Generics (1.18+) |
| **Ad-hoc** | Overload, Concept | Overload, default method | Overload, default interface | Trait, Overload (trait) | Duck typing, `@singledispatch` | Interface, Overload (không) |
| **Coercion** | Conversion constructor, `operator T()` | Widening, boxing | Implicit conversion, `implicit` | `From`/`Into`, `AsRef` | `__float__`, `__int__` | Không |

## Polymorphism & Design Principles

| Nguyên tắc | Mô tả | Polymorphism hỗ trợ |
|---|---|---|
| **Open/Closed** | Mở cho extension, đóng cho modification | Subtype: thêm Derived mới không sửa Base/Client. Parametric: thêm type mới không sửa generic code. |
| **Liskov Substitution** | Derived có thể thay Base | Subtype polymorphism yêu cầu contract bảo toàn. |
| **Interface Segregation** | Nhiều interface nhỏ hơn 1 lớn | Subtype: implement interface nhỏ. Ad-hoc: trait cho capability cụ thể. |
| **Dependency Inversion** | Depend on abstraction | Subtype: depend on Base/Interface. Parametric: depend on Type Class/Trait. |

## Ví dụ: Shape Hierarchy (Subtype + Parametric)

```cpp
// Subtype polymorphism
class Shape {
public:
    virtual double area() const = 0;
    virtual ~Shape() {}
};

class Circle : public Shape {
    double r;
public:
    double area() const override { return 3.14159 * r * r; }
};

class Rectangle : public Shape {
    double w, h;
public:
    double area() const override { return w * h; }
};

// Parametric polymorphism: Algorithm works for any Shape container
template<typename Container>
double totalArea(const Container& shapes) {
    double sum = 0;
    for (const auto& s : shapes) sum += s->area();  // Subtype polymorphism
    return sum;
}

// Usage
std::vector<std::unique_ptr<Shape>> shapes;
shapes.push_back(std::make_unique<Circle>(5));
shapes.push_back(std::make_unique<Rectangle>(3, 4));
cout << totalArea(shapes);  // Works with any container of Shape*
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Polymorphism = Inheritance.** Sai — Polymorphism có 4 loại, chỉ Subtype dùng inheritance. Parametric (Generics), Ad-hoc (Trait/Overload), Coercion không cần inheritance.
- **Virtual = Polymorphism.** Virtual method chỉ là **một cơ chế** cho Subtype polymorphism. Parametric/Ad-hoc không cần virtual.
- **Duck Typing = Subtype Polymorphism.** Duck typing = structural typing (nếu có method thì dùng) — không cần kế thừa interface. Python/Go/TypeScript dùng structural.
- **Polymorphism luôn tốt.** Overhead: virtual call (indirect), template bloat (code size), trait object (fat pointer). Dùng đúng chỗ, tránh lạm dụng.
- **Câu hỏi tự kiểm:** (1) Loại polymorphism nào phù hợp: Subtype/Parametric/Ad-hoc? (2) Có vi phạm LSP không? (3) Có template bloat/code bloat không? (4) Có dùng `final`/`sealed` cho leaf class không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lập trình hướng đối tượng]], [[Programming]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Lập trình hướng đối tượng]]
  - [[Virtual Method]]
  - [[Dynamic Dispatch]]
  - [[Generics]]
  - [[Templates]]
  - [[Type Class]]
  - [[Trait]]
  - [[Interface]]
  - [[Overloading]]
  - [[Duck Typing]]
  - [[Structural Typing]]
  - [[Ad-hoc Polymorphism]]
  - [[Parametric Polymorphism]]
  - [[Subtype Polymorphism]]

## Liên kết trong vault

- [[Lập trình hướng đối tượng]]
- [[Virtual Method]]
- [[Dynamic Dispatch]]
- [[Generics]]
- [[Templates]]
- [[Type Class]]
- [[Trait]]
- [[Interface]]
- [[Overloading]]
- [[Duck Typing]]
- [[Structural Typing]]
- [[Ad-hoc Polymorphism]]
- [[Parametric Polymorphism]]
- [[Subtype Polymorphism]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Cardelli & Wegner, *On Understanding Types, Data Abstraction, and Polymorphism* (1985).
- Bjarne Stroustrup, *The C++ Programming Language*.
- Philip Wadler, *Theorems for Free!* (Parametricity).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
