---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222192000'
name: Dynabook
skos:prefLabel: Dynabook
skos:altLabel:
- Dynabook concept
- Personal dynamic media
skos:definition: 'Khái niệm máy tính cá nhân di động do **Alan Kay** đề xuất (1968,
  1972) — ''Personal computer for children of all ages''. Kích thước sách, màn hình
  phẳng, bàn phím, pin lâu, mạng không dây, giao diện đồ họa (GUI), hướng đối tượng
  (Smalltalk). Tiền thân trực tiếp của **laptop, tablet, iPad** hiện đại. Triết lý:
  máy tính là **siêu phương tiện (metamedium)** — mô phỏng mọi phương tiện biểu đạt:
  văn bản, âm thanh, hình ảnh, mô phỏng tương tác.'
skos:inScheme: Computer Science
skos:broader:
- '[[Alan Kay]]'
- '[[GUI]]'
skos.narrower: []
skos.related:
- '[[Alan Kay]]'
- '[[Smalltalk]]'
- '[[GUI]]'
- '[[Xerox PARC]]'
- '[[Tablet Computer]]'
- '[[Laptop]]'
- '[[iPad]]'
- '[[Metamedium]]'
dateCreated: '2026-12-22T19:20:00+07:00'
dateModified: '2026-12-22T19:20:00+07:00'
inLanguage: vi
keywords:
- dynabook
- alan-kay
- personal-computing
- gui
- tablet
- laptop
- ipad
- metamedium
- xerox-parc
tags:
- dynabook
- alan-kay
- personal-computing
- gui
- tablet
- laptop
- ipad
- metamedium
- xerox-parc
creativeWorkStatus: growing
---



# Dynabook

## Định nghĩa cốt lõi (Definition)

**Dynabook** là khái niệm **máy tính cá nhân di động** do **Alan Kay** trình bày trong bài báo *"A Personal Computer for Children of All Ages"* (1972) — dựa trên ý tưởng từ 1968 khi Kay làm việc tại **Xerox PARC**.

Đặc điểm thiết kế:
- **Kích thước:** Kích thước cuốn sách (A4), trọng lượng < 1kg.
- **Màn hình:** Màn hình phẳng (flat-panel display), độ phân giải cao.
- **Nhập liệu:** Bàn phím vật lý + bút cảm ứng (stylus).
- **Pin:** Đủ dùng cả ngày.
- **Kết nối:** Mạng không dây (packet radio / WiFi tiền thân).
- **Phần mềm:** **Smalltalk** — môi trường lập trình live, OOP nguyên bản, GUI.
- **Đối tượng mục tiêu:** Trẻ em (nhưng "children of all ages" = mọi người).

## Trực giác & ẩn dụ

**Sổ tay ma thuật:** Một cuốn sổ tay có thể: viết chữ, vẽ tranh, chơi nhạc, chạy mô phỏng vật lý, lập trình, kết nối với bạn bè — tất cả trong một thiết bị cầm tay. Không phải "máy tính" theo nghĩa truyền thống (máy tính toán) mà là **siêu phương tiện (metamedium)** — chứa đựng và mô phỏng mọi phương tiện khác.

## Giải trừu tượng: 4 tầng tầm nhìn

### 1. Phần cứng: Tiền thân Laptop/Tablet
| Dynabook (1972) | Thực tế hiện nay |
|---|---|
| Kích thước sách | iPad, MacBook Air, Surface |
| Màn hình phẳng | LCD/OLED/Retina |
| Bút cảm ứng | Apple Pencil, Surface Pen |
| Mạng không dây | WiFi, 4G/5G |
| Pin cả ngày | 10-18h thực tế |

**Lịch sử:** Xerox NoteTaker (1976) → GRiD Compass (1982) → Toshiba T1100 (1985) → Apple Newton (1993) → iPad (2010).

### 2. Phần mềm: Smalltalk + Live Programming
```
Dynabook OS = Smalltalk Image
- Mọi thứ là object (class, method, window, font, sound)
- Lập trình bằng message passing
- Debugger/Inspector/Browser chạy trong image
- Sửa code khi chạy → hot swap
- Lưu image = lưu toàn bộ trạng thái (session persistence)
```
- Không có "file" truyền thống — chỉ object graph.
- **Metamedium:** Mô phỏng paper, paintbrush, piano, oscilloscope, simulator...

### 3. Giao diện: GUI (WIMP) — Window, Icon, Menu, Pointer
- **Overlapping windows** (đối lập với full-screen terminal).
- **Icons** đại diện object.
- **Menu** chọn hành động.
- **Mouse/Pointer** thao tác trực tiếp (direct manipulation).
- **Tiền thân:** Sketchpad (Ivan Sutherland, 1963) → NLS (Engelbart, 1968) → Smalltalk-72/76/80 → Lisa (1983) → Macintosh (1984) → Windows (1985).

### 4. Triết lý: "Computer as Metamedium"
> *"The computer is a medium that can simulate any other medium."*
- **Văn bản:** Word processor → Hypertext → Web.
- **Đồ họa:** Paint → Photoshop → Figma.
- **Âm thanh:** Synthesizer → DAW (Ableton, Logic).
- **Mô phỏng:** Physics engine → Game engine → Digital Twin.
- **Lập trình:** End-user programming (children can program).

## So sánh: Dynabook vs Personal Computer truyền thống

| Tiêu chí | Dynabook (Kay) | PC truyền thống (1980s-90s) |
|---|---|---|
| **Mục đích** | Siêu phương tiện, sáng tạo, học tập | Công cụ văn phòng, tính toán |
| **Người dùng** | Trẻ em, mọi người | Chuyên gia, doanh nghiệp |
| **Lập trình** | End-user (Smalltalk) | Professional (C, BASIC) |
| **Môi trường** | Live image, object-oriented | File-based, compile-run-debug |
| **Giao diện** | GUI, direct manipulation | CLI → GUI sau |
| **Kết nối** | Mạng peer-to-peer, wireless | Standalone → LAN → Internet |

## Ví dụ dẫn chứng: Dòng dõi Dynabook

```
1968: Kay thesis "The Reactive Engine" (FLEX machine)
1972: "A Personal Computer for Children of All Ages" (Dynabook concept)
1973: Xerox Alto (first GUI workstation, vertical screen)
1976: Xerox NoteTaker (portable Alto, 10kg, $50k)
1981: Xerox Star (commercial, $16k, influenced Lisa/Mac)
1983: Apple Lisa (mouse, GUI, $10k)
1984: Macintosh 128K (popularize GUI, $2.5k)
1991: PowerBook (laptop form factor)
1993: Apple Newton (tablet, handwriting recognition)
2001: Tablet PC (Microsoft, stylus)
2010: iPad (multi-touch, App Store, 1.5lb)
2018: iPad Pro + Apple Pencil (gần nhất Dynabook vision)
```

## Ứng dụng trong vault & thực tế

- **Trong vault:** trung tâm của `Alan Kay`, `Smalltalk`, `GUI`, `Xerox PARC`, `Tablet Computer`, `Laptop`, `iPad`, `Metamedium`, `Personal Computing`, `Phân tích Alan Kay...`.
- **Thực tế:** 
  - **iPad/iPhone:** Gần nhất tầm nhìn Dynabook (touch, App Store, Pencil, cellular).
  - **Surface Pro:** Tablet + laptop, stylus, full Windows.
  - **Chromebook:** Education focus, cloud-first, children-friendly.
  - **OLPC (One Laptop per Child):** Kay tham gia, trực tiếp hiện thực hóa Dynabook cho trẻ em nghèo.
  - **Swift Playgrounds / Scratch:** End-user programming cho trẻ em.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Dynabook = iPad.** iPad là **một hiện thực hóa** của Dynabook — nhưng thiếu: end-user programming (không Smalltalk trên iPad), file system mở, multi-user, mở rộng phần cứng.
- **Kay phát minh GUI.** Kay + nhóm PARC (Adele Goldberg, Dan Ingalls, Larry Tesler...) **phổ biến và hoàn thiện** GUI. Ivan Sutherland (Sketchpad, 1963) và Doug Engelbart (NLS, 1968) là tiền thân.
- **Dynabook thất bại.** Thực tế: **thành công gián tiếp** — mọi laptop, tablet, smartphone ngày nay đều mang gene Dynabook.
- **Câu hỏi tự kiểm:** (1) Thiết bị tôi có phải metamedium không? (2) Có cho phép end-user programming không? (3) Có phải live environment không? (4) Giao diện có direct manipulation không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Alan Kay]], [[Personal Computing]], [[GUI]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Alan Kay]]
  - [[Smalltalk]]
  - [[GUI]]
  - [[Xerox PARC]]
  - [[Tablet Computer]]
  - [[Laptop]]
  - [[iPad]]
  - [[Metamedium]]

## Liên kết trong vault

- [[Alan Kay]]
- [[Smalltalk]]
- [[GUI]]
- [[Xerox PARC]]
- [[Tablet Computer]]
- [[Laptop]]
- [[iPad]]
- [[Metamedium]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Alan Kay, *A Personal Computer for Children of All Ages* (1972).
- Alan Kay, *The Early History of Smalltalk* (1993).
- Xerox PARC Historical Archives.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
