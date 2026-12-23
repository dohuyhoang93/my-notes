---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
- schema:Person
identifier: '20261222164500'
name: Alan Kay
skos:prefLabel: Alan Kay
skos:altLabel:
- Alan Curtis Kay
- Kay, Alan
skos:definition: Khoa học máy tính người Mỹ, Turing Award 2003, cha đẻ của Smalltalk,
  OOP nguyên bản, GUI, Dynabook. Tiếp cận điện toán qua lăng kính sinh học phân tử
  và âm nhạc jazz; nhấn mạnh messaging, encapsulation, late binding thay vì kế thừa
  tĩnh.
skos:inScheme: Computer Science
skos:broader: []
skos:narrower:
- '[[Dynabook]]'
- '[[GUI]]'
- '[[Personal Computing]]'
skos:related:
- '[[Smalltalk]]'
- '[[Lập trình hướng đối tượng]]'
- '[[Message Passing]]'
- '[[Late Binding]]'
- '[[Encapsulation]]'
- '[[Dynabook]]'
- '[[GUI]]'
- '[[Object-Oriented Programming]]'
dateCreated: '2026-12-22T16:45:00+07:00'
dateModified: '2026-12-22T16:45:00+07:00'
inLanguage: vi
keywords:
- alan-kay
- smalltalk
- oop
- messaging
- late-binding
- dynabook
- turing-award
tags:
- alan-kay
- smalltalk
- oop
- messaging
- late-binding
- dynabook
- turing-award
creativeWorkStatus: growing
---



# Alan Kay

## Định nghĩa cốt lõi (Definition)

**Alan Curtis Kay** (sinh 1940) là khoa học máy tính người Mỹ, đoạt **Turing Award 2003** cho công trình tiên phong về **lập trình hướng đối tượng (OOP)** và **Smalltalk** tại **Xerox PARC** (thập niên 1970). Ông là người **khai sinh thuật ngữ "Object-Oriented Programming"** — nhưng với ý nghĩa gốc: *thông điệp (messaging), bao đóng (encapsulation), liên kết muộn (late binding)*, **không phải** kế thừa class hay đa hình tĩnh như OOP hiện đại.

## Trực giác & ẩn dụ

Kay nhìn phần mềm như **hệ sinh thái sống** (sinh học phân tử): tế bào cô lập trạng thái, giao tiếp qua tín hiệu hóa học, không chia sẻ nhân. Ẩn dụ **jazz**: các nhạc công improvisation trong khuôn khổ chung, giao tiếp real-time, không có "conductor" tập trung. Hai ẩn dụ này dẫn đến: object = tế bào, message = tín hiệu, late binding = improvisation.

## Giải trừu tượng: ba trụ cột OOP nguyên bản

### 1. Messaging (Thông điệp) — trung tâm, không phải Object
```smalltalk
"Smalltalk: mọi thứ là gửi thông điệp"
anObject aMessage: withArguments.
"Người nhận tự quyết định cách xử lý — có thể ủy quyền, chuyển tiếp, doesNotUnderstand:"
```
Khác với lời gọi hàm (function call) hay virtual method: **người gửi không biết cấu trúc nội bộ người nhận**. Đây là sự tách biệt giao diện (protocol) khỏi triển khai.

### 2. Encapsulation (Bao đóng) — ranh giới trạng thái tuyệt đối
Mỗi object là một **máy trạng thái hữu hạn** (FSM) riêng biệt. Trạng thái chỉ thay đổi khi object **chọn** phản hồi thông điệp. Không có `public field`, không có `getter/setter` — chỉ có protocol.

### 3. Late Binding (Liên kết muộn) — quyết định tại runtime
Kiểu, phương pháp, thậm chí cấu trúc object có thể thay đổi khi chương trình đang chạy. `doesNotUnderstand:` cho phép proxy, delegation, dynamic forwarding. Đây là cơ sở của **live programming** (sửa code khi đang chạy).

## Ví dụ dẫn chứng: Dynabook & GUI

| Ý tưởng | Năm | Mô tả | Di sản hiện tại |
|---|---|---|---|
| **Dynabook** | 1968 | "Personal computer for children of all ages" — tablet/sổ tay mô phỏng mọi phương tiện | iPad, laptop, Surface |
| **GUI (WIMP)** | 1973 | Window, Icon, Menu, Pointer — Smalltalk-72/76/80 | Macintosh (1984), Windows, X11 |
| **Smalltalk** | 1972-80 | Live image, bytecode VM, JIT, garbage collection | Self, Strongtalk, Pharo, Squeak; ảnh hưởng Ruby, Python, Objective-C, Swift |

## So sánh & phân biệt: Kay vs OOP hiện đại

| Tiêu chí | Alan Kay (Smalltalk) | OOP hiện đại (Java/C++/Python) |
|---|---|---|
| Đơn vị cốt lõi | Object = tế bào giao tiếp | Class/Struct/Interface = khuôn mẫu |
| Giao tiếp | Message send (selector + args) | Virtual call / vtable / MRO / Protocol |
| Kiểu | Dynamic, late binding mặc định | Static (Java/C++) hoặc Gradual (Python) |
| Kế thừa | Không trung tâm; delegation/prototype | Trung tâm: single/multiple inheritance |
| Trạng thái | Cô lập trong object, chỉ message chạm | public/private field, getter/setter phổ biến |
| Mục tiêu | Mô phỏng, live programming, siêu phương tiện | Kiểm soát kiểu, hiệu năng, quy mô team |

**Kay tự nhận (1998):** *"I invented the term Object-Oriented, and I can tell you I did not have C++ in mind."*

## Ứng dụng trong vault & thực tế

- **Trong vault:** trục gốc cho `Phân tích Alan Kay - OOP, Actor Model, CSP.md`; nối `Smalltalk`, `Message Passing`, `Late Binding`, `Encapsulation`, `Actor Model`, `CSP`.
- **Thực tế:** Erlang/Elixir (Actor + message passing + supervision), Go (CSP + channel), Rust (ownership + message passing qua channel), microservices (message-based), React/Elm (message loop).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm OOP = Class/Inheritance.** Đây là định nghĩa *sau* (Simula/C++), không phải Kay. Kay: *"OOP to me means only messaging, local retention and protection and hiding of state-process, and extreme late-binding of all things."*
- **Nghĩ Smalltalk chậm.** JIT + polymorphic inline cache + generational GC làm Smalltalk nhanh ngang C cho nhiều workload; Self (con cháu Smalltalk) chứng minh dynamic language có thể tối ưu cực tốt.
- **Bỏ qua late binding.** Không có late binding thì proxy, hot reload, live debugging, dynamic DSL đều không tự nhiên.
- **Câu hỏi tự kiểm:** (1) Code tôi có dùng message passing thật hay chỉ gọi method? (2) Trạng thái có thực sự bị bao đóng không? (3) Có nơi nào quyết định kiểu/hành vi ở compile-time mà nên để runtime không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** —
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Smalltalk]]
  - [[Lập trình hướng đối tượng]]
  - [[Message Passing]]
  - [[Late Binding]]
  - [[Encapsulation]]
  - [[Dynabook]]
  - [[GUI]]
  - [[Object-Oriented Programming]]

## Liên kết trong vault

- [[Smalltalk]]
- [[Lập trình hướng đối tượng]]
- [[Message Passing]]
- [[Late Binding]]
- [[Encapsulation]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]
- [[Actor Model]]
- [[CSP (Communicating Sequential Processes)]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Alan Kay, *The Early History of Smalltalk* (1993), ACM HOPL-II.
- Alan Kay, *Programming in the 2020s* (các bài nói 2020+).
- Turing Award Lecture 2003.
- Dan Ingalls, *Design Principles Behind Smalltalk* (1981), Byte Magazine.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (tổng hợp 2026-12-22).
