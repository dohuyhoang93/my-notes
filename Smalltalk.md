---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222170000'
name: Smalltalk
skos:prefLabel: Smalltalk
skos:altLabel:
- Smalltalk-80
- Squeak
- Pharo
skos:definition: 'Ngôn ngữ lập trình và môi trường phát triển đầu tiên hiện thực hóa
  đầy đủ OOP nguyên bản của Alan Kay (Xerox PARC, 1972-1980). Đặc trưng: mọi thứ là
  object (class, integer, block, stack frame), message passing toàn diện, late binding
  cực đoan, live image (lưu toàn bộ trạng thái runtime), bytecode VM với JIT, garbage
  collection thế hệ.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Lập trình hướng đối tượng]]'
skos:narrower:
- '[[DoesNotUnderstand]]'
- '[[Hot Code Swap]]'
skos:related:
- '[[Alan Kay]]'
- '[[Message Passing]]'
- '[[Late Binding]]'
- '[[Encapsulation]]'
- '[[Actor Model]]'
- '[[Self (language)]]'
- '[[Ruby]]'
- '[[Objective-C]]'
- '[[Live Programming]]'
- '[[Image-based Development]]'
dateCreated: '2026-12-22T17:00:00+07:00'
dateModified: '2026-12-22T17:00:00+07:00'
inLanguage: vi
keywords:
- smalltalk
- alan-kay
- xerox-parc
- message-passing
- late-binding
- live-image
- jit
- garbage-collection
tags:
- smalltalk
- alan-kay
- xerox-parc
- message-passing
- late-binding
- live-image
- jit
- garbage-collection
creativeWorkStatus: growing
---



# Smalltalk

## Định nghĩa cốt lõi (Definition)

**Smalltalk** là ngôn ngữ và môi trường **thực thi OOP nguyên bản của Alan Kay** tại **Xerox PARC** (1972–1980). Không chỉ là ngôn ngữ — là một **hệ thống sống (live system)**: toàn bộ IDE, compiler, debugger, object inspector chạy *bên trong* image, có thể sửa đổi khi chương trình đang chạy.

## Trực giác & ẩn dụ

**Máy ảo là thực thể:** Khác với C/Java (compile → binary → chạy), Smalltalk lưu **toàn bộ bộ nhớ** (objects, classes, stack, compiler) vào file **image**. Khởi động = nạp image → tiếp tục đúng lúc tắt. Giống như **ngủ và thức dậy** thay vì **chết và sinh lại**.

## Giải trừu tượng: 5 tầng kiến trúc

### Tầng 1 — Object Model: "Everything is an Object"
```smalltalk
3 class        "→ SmallInteger"
3 + 4          "→ 3 nhận message '+', argument 4"
true class     "→ True (singleton)"
BlockClosure   "→ block = object = closure"
Class class    "→ Class là object (instance của Metaclass)"
Object class   "→ Object class = Metaclass"
```
Không có kiểu nguyên thủy (primitive) — `Integer`, `Character`, `Float` đều là object. Không có cấu trúc điều khiển đặc biệt — `ifTrue:ifFalse:`, `whileTrue:` là message gửi cho `Boolean`/`Block`.

### Tầng 2 — Message Passing: Giao tiếp thống nhất
```smalltalk
"Cú pháp: receiver selector: arg1 with: arg2 with: arg3"
anArray at: 1 put: 'hello'.
"Tương đương: anArray.at_put_(1, 'hello') nhưng message = 'at:put:'"
```
- **Single dispatch:** Chỉ receiver quyết định method.
- **Selector = tên message** (có thể chứa `:` cho argument).
- **Không overloading** — một selector = một method cho mỗi class.

### Tầng 3 — Late Binding & Lookup
```
Method lookup: Receiver class → Superclass → ... → Object → doesNotUnderstand:
```
- **Tất cả** binding là late: method, variable, thậm chí class hierarchy.
- `doesNotUnderstand:` cho phép **proxy, delegation, dynamic forwarding** — cơ sở của `Distributed Smalltalk`, `Remote messaging`.

### Tầng 4 — Live Image & Reflection
- **Image** = snapshot heap + stack + thread state.
- **Reflection** không phải API — là thao tác thường ngày: `Class browse`, `Method source`, `Debugger inspect frame`, `Change method → resume`.
- **Hot swap:** Sửa method trong debugger → stack frame tiếp theo dùng code mới.

### Tầng 5 — VM & Performance
- **Bytecode VM** (Stack machine) + **JIT** (Dynamic translation → native code).
- **Polymorphic Inline Cache (PIC):** Cache method lookup tại call site theo receiver class.
- **Generational GC:** Scavenge (young) + Mark-sweep (old).
- **Self (con cháu Smalltalk):** Chứng minh dynamic language có thể **nhanh ngang C** (type feedback, adaptive optimization).

## Ví dụ dẫn chứng: Minimal Smalltalk

```smalltalk
"Class definition = message gửi cho superclass"
Object subclass: #Counter
    instanceVariableNames: 'count'
    classVariableNames: ''
    package: 'Demo'.

"Method = message 'count' trả về state"
Counter >> count
    ^ count

"Method = message 'increment' thay đổi state"
Counter >> increment
    count := count + 1.

"Sử dụng"
c := Counter new.
c increment.  "gửi message 'increment'"
c count.      "gửi message 'count' → 1"
```

## So sánh & phân biệt

| Tiêu chí | Smalltalk-80 | Self | Ruby | Python | Java |
|---|---|---|---|---|---|
| Everything is object | ✓ | ✓ | ✓ | ✓ (mostly) | ✗ (primitive) |
| Message passing | ✓ | ✓ | ✓ (method call) | ✓ (method call) | Virtual call |
| Late binding | Toàn diện | Toàn diện | Toàn diện | Toàn diện | Virtual only |
| Live image | ✓ | ✓ | ✗ | ✗ | ✗ |
| Class-based | ✓ | ✗ (Prototype) | ✓ | ✓ | ✓ |
| Metaclass | ✓ | N/A | ✓ (singleton class) | ✓ (type) | ✗ |
| GC | Generational | Generational | Generational | Generational | Generational |
| JIT | ✓ (modern VM) | ✓ (pionner) | ✓ (YJIT/MJIT) | ✓ (PyPy) | ✓ (HotSpot) |

## Ứng dụng trong vault & thực tế

- **Trong vault:**実例 gốc cho `Lập trình hướng đối tượng` (OOP nguyên bản); related `Alan Kay`, `Message Passing`, `Late Binding`, `Encapsulation`, `Actor Model` (Erlang chịu ảnh hưởng), `Live Programming`.
- **Thực tế:** Pharo/Squeak (nghiên cứu, giáo dục), GemStone/S (object database), Seaside (web framework continuation-based), trục ảnh hưởng: Objective-C → Swift, Ruby, Python, Dart, Erlang (message passing), Go (interface = protocol).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nghĩ Smalltalk "chậm" hoặc "đời".** Pharo 12 + Cog VM + Spur memory model chạy nhanh, hỗ trợ ARM64, dùng trong production (finance, logistics).
- **Nhầm "message passing" = "method call".** Smalltalk: *người gửi không biết method signature*; method lookup là hành động runtime. Java/Python: caller biết signature (compile-time hoặc runtime check).
- **Bỏ qua Metaclass.** Mỗi class có một metaclass riêng → class-side method = instance method của metaclass. Đây là cách Smalltalk hiện thực class method, factory method, class variable.
- **Câu hỏi tự kiểm:** (1) Code tôi có tận dụng late binding không? (2) Có dùng `doesNotUnderstand:` pattern cho proxy không? (3) Image-based workflow có phù hợp team không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lập trình hướng đối tượng]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Alan Kay]]
  - [[Message Passing]]
  - [[Late Binding]]
  - [[Encapsulation]]
  - [[Actor Model]]
  - [[Self (language)]]
  - [[Ruby]]
  - [[Objective-C]]
  - [[Live Programming]]
  - [[Image-based Development]]

## Liên kết trong vault

- [[Alan Kay]]
- [[Lập trình hướng đối tượng]]
- [[Message Passing]]
- [[Late Binding]]
- [[Encapsulation]]
- [[Actor Model]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]
- [[Live Programming]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Adele Goldberg & David Robson, *Smalltalk-80: The Language and Its Implementation* (1983).
- Alan Kay, *The Early History of Smalltalk* (1993), HOPL-II.
- Dan Ingalls, *Design Principles Behind Smalltalk* (1981), Byte Magazine.
- Pharo Project: https://pharo.org
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
