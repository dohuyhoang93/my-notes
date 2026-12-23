---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222175000'
name: Late Binding
skos:prefLabel: Late Binding
skos:altLabel:
- Dynamic binding
- Dynamic dispatch
- Liên kết muộn
- Phân phối động
skos:definition: 'Cơ chế quyết định **phương thức/hàm/thành phần nào sẽ được thực
  thi** tại **runtime** thay vì compile-time. Trong OOP nguyên bản (Alan Kay/Smalltalk):
  *toàn bộ* binding là late — method lookup, variable access, thậm chí class hierarchy.
  Trong OOP hiện đại: chỉ virtual method / interface method là late binding. Cho phép:
  polymorphism, hot reload, proxy, dynamic DSL, live programming.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Lập trình hướng đối tượng]]'
- '[[Message Passing]]'
skos:narrower:
- '[[DoesNotUnderstand]]'
skos.related:
- '[[Alan Kay]]'
- '[[Smalltalk]]'
- '[[Message Passing]]'
- '[[Virtual Method]]'
- '[[VTable]]'
- '[[Polymorphism]]'
- '[[Dynamic Dispatch]]'
- '[[DoesNotUnderstand]]'
- '[[Hot Reload]]'
- '[[Live Programming]]'
- '[[Early Binding]]'
- '[[Static Dispatch]]'
dateCreated: '2026-12-22T17:50:00+07:00'
dateModified: '2026-12-22T17:50:00+07:00'
inLanguage: vi
keywords:
- late-binding
- dynamic-dispatch
- dynamic-binding
- polymorphism
- smalltalk
- vtable
- hot-reload
- live-programming
- doesnotunderstand
tags:
- late-binding
- dynamic-dispatch
- dynamic-binding
- polymorphism
- smalltalk
- vtable
- hot-reload
- live-programming
- doesnotunderstand
creativeWorkStatus: growing
---



# Late Binding (Liên kết muộn)

## Định nghĩa cốt lõi (Definition)

**Late Binding** (Liên kết muộn / Dynamic Dispatch) là cơ chế **trì hoãn quyết định** "code nào chạy" đến **runtime**. Ngược với **Early Binding** (Static Binding) — quyết định tại compile-time/link-time.

Trong triết lý **Alan Kay (Smalltalk)**: *toàn bộ* binding là late — method lookup, variable access, class hierarchy, thậm chí control structure (`ifTrue:ifFalse:` là message gửi cho `Boolean`). Đây là điều kiện cần cho **live programming** (sửa code khi chạy).

## Trực giác & ẩn dụ

**Bưu điện vs Danh bạ điện thoại cố định:**
- **Early binding:** Bạn tra số trong danh bạ in sẵn (compile-time), gọi số đó. Nếu người đó chuyển nhà, danh bạ sai → phải in lại (recompile).
- **Late binding:** Bạn gửi thư đến "Người quản lý bộ phận X" (runtime lookup). Bưu điện tra hệ thống hiện tại, chuyển thư đến người đang giữ vị trí đó. Người thay đổi → thư vẫn đến đúng người.

## Giải trừu tượng: 4 tầng cơ chế

### Tầng 1 — Method Lookup: từ Static đến Dynamic
| Cơ chế | Early Binding (Static) | Late Binding (Dynamic) |
|---|---|---|
| **C++ non-virtual** | Compiler biết chính xác hàm → direct call / inline | — |
| **C++ virtual / Java** | Compile-time: biết *signature*; Runtime: **vtable lookup** → indirect call | Single dispatch |
| **Python** | — | `__getattribute__` → MRO walk → descriptor protocol |
| **Smalltalk** | — | **Message send** → receiver class → method dictionary → superclass chain → `doesNotUnderstand:` |
| **Go interface** | Compile-time: type check; Runtime: **itable lookup** | Dynamic dispatch qua interface |

**VTable (Virtual Table):** Mảng con trỏ hàm per class. `obj->vtable[offset]()` — O(1) nhưng cần offset compile-time.

**Smalltalk Method Dictionary:** Hash map `selector → CompiledMethod`. Lookup: `receiver class → methodDict[selector] → if nil: superclass → ... → doesNotUnderstand:`. Linh hoạt hơn vtable (có thể thêm/xóa method runtime).

### Tầng 2 — DoesNotUnderstand: Hook mở rộng
```smalltalk
Object >> doesNotUnderstand: aMessage
    "Default: raise exception"
    ^ self error: 'Message not understood'

"Proxy pattern: forward message sang object khác"
Forwarder >> doesNotUnderstand: aMessage
    ^ target perform: aMessage selector withArguments: aMessage arguments
```
- Cho phép: **Proxy, Delegation, Dynamic Forwarding, Remote Messaging, DSL**.
- Không có trong vtable-based OOP (C++/Java) — cần code generation hoặc reflection phức tạp.

### Tầng 3 — Polymorphism không cần Inheritance
```smalltalk
"Duck typing thực thụ: object nào hiểu message 'quack' đều là Duck"
duck := Duck new.
robot := Robot new.
robot methodFor: #quack.  "→ CompiledMethod (nếu robot implement quack)"

"Collection protocol: do:, collect:, select:, reject: — chỉ cần hiểu message"
#(1 2 3) do: [:each | Transcript show: each].
```
- **Protocol** = tập message object cam kết hỗ trợ.
- Không cần `implements Interface` / kế thừa base class.
- **Structural typing** tại runtime.

### Tầng 4 — Live Programming & Hot Reload
```
Runtime state: [Objects] + [Method Dicts] + [Stack Frames]
User sửa method 'foo' trong Browser
→ Compiler compile method mới → CompiledMethod mới
→ Update class methodDict['foo'] = newMethod
→ Stack frame tiếp theo gọi 'foo' → dùng method mới
```
- **Không restart, không mất state.** Chỉ method mới dùng code mới.
- C++/Java: hot swap hạn chế (chỉ đổi body method, không đổi signature/field/class hierarchy).
- Smalltalk/Self: đổi *bất cứ gì* tại runtime.

## So sánh & phân biệt

| Tiêu chí | Smalltalk | Java/C++ (virtual) | Python | Go (interface) | Rust (dyn Trait) |
|---|---|---|---|---|---|
| **Phạm vi** | Toàn diện (method, var, class) | Chỉ virtual method | Toàn diện (attribute) | Chỉ interface method | Chỉ dyn Trait |
| **Cơ chế** | Message send → dict lookup | VTable offset | MRO + descriptor | Itable lookup | VTable (fat pointer) |
| **DoesNotUnderstand** | ✓ Native | ✗ (reflection) | `__getattr__` | ✗ | ✗ |
| **Hot reload** | Toàn diện (method, class) | Hạn chế (JVM Hotswap) | Module reload | Không (recompile) | Không |
| **Chi phí** | Hash lookup + cache (PIC) | 1 indirect call (vtable) | Dict lookup + cache | 1-2 indirect calls | 1 indirect call |
| **Type safety** | Runtime (message not understood) | Compile-time + runtime | Runtime | Compile-time + runtime | Compile-time + runtime |

## Ví dụ dẫn chứng: Polymorphism không kế thừa

```smalltalk
"Smalltalk: Protocol = tập message"
Printer >> print: anObject
    anObject printOn: self  "Yêu cầu anObject hiểu 'printOn:'"

TextFile >> printOn: aStream
    aStream nextPutAll: self contents.

Bitmap >> printOn: aStream
    aStream nextPutAll: 'Bitmap(', self width, 'x', self height, ')'.

"Printer không care class của anObject — chỉ cần hiểu printOn:"
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Alan Kay`, `Smalltalk`, `Message Passing`, `Lập trình hướng đối tượng`, `Polymorphism`, `Hot Reload`, `Live Programming`, `DoesNotUnderstand`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **Proxy/Decorator:** Dynamic proxy (Java `Proxy`, Go `interface{}`), RPC stub.
  - **Plugin/Extension:** IDE plugin, Vim/Emacs extension, browser extension.
  - **ORM/Serialization:** Dynamic method generation (ActiveRecord, Hibernate proxy).
  - **Testing:** Mock object (Mockito, gomock) — implement interface tại runtime.
  - **DSL:** Internal DSL (Ruby Rake, RSpec), External DSL parser.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm Late Binding = Dynamic Typing.** Late binding = *dispatch mechanism*. Dynamic typing = *type checking at runtime*. Có thể late binding + static typing (Java virtual, Go interface, Rust dyn Trait). Smalltalk: late binding + dynamic typing.
- **Sợ chi phí hiệu năng.** Modern VM: **Polymorphic Inline Cache (PIC)** cache lookup tại call site. Monomorphic call site → direct call sau warmup. Chi phí gần bằng static dispatch.
- **Lạm dụng Reflection/DoesNotUnderstand.** Mất type safety, khó debug, hiệu năng kém. Chỉ dùng tại boundary (plugin, RPC, serialization).
- **Câu hỏi tự kiểm:** (1) Code này có cần late binding không? (2) Có dùng `doesNotUnderstand` pattern cho proxy không? (3) Hot reload có được hỗ trợ không? (4) Protocol có được định nghĩa rõ (tập message) không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lập trình hướng đối tượng]], [[Message Passing]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Alan Kay]]
  - [[Smalltalk]]
  - [[Message Passing]]
  - [[Virtual Method]]
  - [[VTable]]
  - [[Polymorphism]]
  - [[Dynamic Dispatch]]
  - [[DoesNotUnderstand]]
  - [[Hot Reload]]
  - [[Live Programming]]
  - [[Early Binding]]
  - [[Static Dispatch]]

## Liên kết trong vault

- [[Alan Kay]]
- [[Smalltalk]]
- [[Message Passing]]
- [[Lập trình hướng đối tượng]]
- [[Polymorphism]]
- [[Virtual Method]]
- [[VTable]]
- [[DoesNotUnderstand]]
- [[Hot Reload]]
- [[Live Programming]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Alan Kay, *The Early History of Smalltalk* (1993).
- Dan Ingalls, *Design Principles Behind Smalltalk* (1981).
- Urs Hölzle, *Adaptive Optimization for Self* (1994) — PIC.
- Go Language Specification — Interface.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
