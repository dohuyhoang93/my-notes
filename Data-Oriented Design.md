---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222110006"
name: "Data-Oriented Design"
skos:prefLabel: "Data-Oriented Design"
skos:altLabel:
  - "DoD"
  - "SoA"
  - "Structure of Arrays"
  - "ECS"
  - "Entity Component System"
skos:definition: "Tư duy thiết kế phần sắp xếp bộ nhớ theo cách dữ liệu được xử lý (mỗi thuộc tính một mảng liên tục — Structure of Arrays), thay vì theo cách thế giới được mô tả (mảng các đối tượng — Array of Structures); mục tiêu tối đa hóa cache hit và cho phép SIMD, thường hiện thực qua kiến trúc Entity Component System."
skos:inScheme: "Programming & Software Engineering"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Programming]]"
  - "[[Abstraction]]"
  - "[[Agent-Based Modeling]]"
dateCreated: "2026-12-22T12:00:00+07:00"
dateModified: "2026-12-22T12:05:00+07:00"
inLanguage: "vi"
keywords:
  - data-oriented-design
  - soa
  - ecs
  - cache
  - simd
  - performance
tags:
  - data-oriented-design
  - soa
  - ecs
  - cache
  - simd
  - performance
source: "_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md"
creativeWorkStatus: "growing"
---

# Data-Oriented Design

## Định nghĩa cốt lõi (Definition)

**Data-Oriented Design (DoD)** là tư duy thiết kế bắt đầu từ câu hỏi: *"dữ liệu được **đọc và xửa** theo mẫu nào?"* thay vì *"thế giới gồm những **đối tượng** nào?"*. Hệ quả cụ thể là thay vì lưu mảng các `struct Agent` đầy đủ thuộc tính (**AoS** — Array of Structures), ta lưu **mỗi thuộc tính một mảng riêng liên tục** (**SoA** — Structure of Arrays): mảng `x[]`, mảng `y[]`, mảng `state[]`, mảng `genome[]`. Kiến trúc hiện thực hóa tư duy này thường gọi là **ECS (Entity Component System)**: thực thể = một ID; thành phần (component) = dữ liệu nằm trong mảng SoA; hệ thống (system) = hàm quét mảng và xửa.

## Trực giác & ẩn dụ

Sự khác biệt giống **tìm kiếm trong thư viện**: AoS là mỗi cuốn sách cầm cả tiểu sử tác giả, ảnh bìa, giá tiền bên trong — muốn biết *tên* 1.000 cuốn phải mở từng cuốn (mở 1.000 lần, mỗi lần lôi cả cuốn ra). SoA là các **hồ sơ mục lục tách riêng**: một sổ ghi tên tác giả, một sổ ghi năm xuất bản — đọc cả cột "tên" chỉ cần lật một cuốn sổ mỏng. Phần cứng cũng vậy: CPU không đọc từng byte mà đọc cả **cache line** (64 byte) một lần.

## Giải trừu tượng: cache line, cache miss và SIMD

CPU nạp dữ liệu từ RAM vào cache theo **khối 64 byte**. Với AoS, một `Agent` nặng ~400 byte (genome 100 float) — muốn đọc `x` của 16 agent phải nạp 16 khối rải rác, và mỗi khối mang theo 396 byte không dùng. Với SoA, 16 giá trị `x` liên tiếp nằm gọn trong **một** cache line (16 × 4 byte = 64 byte) — một lần nạp dùng cạn. Hệ quả: (1) **cache hit** gần 100%; (2) dữ liệu liên tiếp cho phép **SIMD** — một lệnh máy cộng 8 float cùng lúc; (3) GPU đòi hỏi bắt buộc: nhân tính toán chỉ hiệu quả khi đọc các mảng phẳng liên tiếp. Chênh lệch thực tế: hàng trăm lần, không phải vài phần trăm.

```python
# ❌ AoS + vòng lặp Python: mỗi agent một đối tượng trên heap
agents = [Agent(x, y, state, genome) for _ in range(1_000_000)]
for a in agents:
    a.x += a.vx * dt            # mỗi lần chạm: nạp cả đối tượng

# ✓ SoA + vector hóa: mỗi thuộc tính một mảng, cấp phát TRƯỚC
xs, ys = np.zeros(N), np.zeros(N)
states = np.zeros(N, dtype=np.int8)
xs += vx * dt                 # SIMD: một lệnh xửa 8 giá trị
states = update(states, xs)   # GC không bao giờ chạy (không cấp phát mới)
```

## Ví dụ dẫn chứng (worked example)

Mô phỏng 1 triệu agent, mỗi bước chỉ cập nhật vị trí: `x += vx·dt`. Trên AoS: mỗi agent 400 byte → 1 triệu lần cache miss → vài trăm ms. Trên SoA: mảng `x[]` 4 MB đọc liền mạch, SIMD 8 float/lệnh → vài ms. Cùng thuật toán, cùng ngôn ngữ (C++), chỉ khác **cách sắp bộ nhớ** — chênh 100 lần. Đây là lý do [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] khẳng định nút thắt không nằm ở ngôn ngữ (GC hay không GC) mà ở kiến trúc dữ liệu.

## So sánh & phân biệt

| Tiêu chí | **DoD (SoA/ECS)** | OOP truyền thống (AoS) |
|---|---|---|
| Đơn vị tổ chức | Mảng thuộc tính theo cột | Đối tượng theo hàng |
| Cache | Hit liên tục, SIMD được | Miss rải rác |
| Khả năng đọc code | Tốt cho thao tác quét lớn | Tốt cho mô hình hóa "thế giới" |
| Đổi hành vi lúc chạy | Khó (layout cố định) | Dễ (đa hình) |
| Phù hợp | Simulation, game engine, xử lý hàng triệu thực thể | Ứng dụng nghịch nghiệp, số lượng đối tượng nhỏ |

## Ứng dụng trong vault & thực tế

- **ABM quy mô lớn:** [[Agent-Based Modeling]] + GA hàng vạn thế hệ chỉ khả thi với SoA/ECS — tham chiếu FLAME GPU 2, Bevy ECS (Rust), EnTT/Flecs (C++), [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]].
- **Game engine:** ECS là kiến trúc chuẩn của các engine hiện đại (Unity DOTS, Bevy) — hàng nghìn thực thể cập nhật mỗi khung hình.
- **Kết nối [[Abstraction]]:** DoD là một lựa chọn **tầng trừu tượng khác** — thay vì trừu tượng theo "đối tượng thế giới", trừu tượng theo "luồng dữ liệu"; đây là ví dụ cho bài học trừu tượng hóa không có dạng duy nhất.
- **Trong vault:** [[Programming]], [[MOC - Nền tảng hình thức và Phân tích chương trình]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Áp dụng DoD mọi nơi:** với 100 đối tượng, AoS dễ đọc hơn và không ai đo được chênh lệch — DoD có chi phí khả năng đọc.
- **Nhầm ECS với OOP đổi tên:** ECS bỏ kế thừa; hành vi nằm trong system quét mảng, không nằm trong đối tượng.
- **Cấp phát động trong vòng lặp:**即使是 SoA, nếu tạo mảng mới mỗi bước thì GC/tọa allocator lại thành nút thắt — phải pre-allocate.
- **Quên đo:** profile trước và sau; sự chênh lệch 100× là giả thuyết — phải đo bằng profiler trên chính tải của bạn.
- Câu hỏi tự kiểm: (1) Mẫu truy cập dữ liệu của tôi là quét cột hay chạm ngẫu nhiên? (2) Profiler có chỉ ra cache miss là nút thắt thật không? (3) Tôi có sẵn sàng trả giá khả năng đọc cho tốc độ không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Programming]], [[Abstraction]], [[Agent-Based Modeling]]

## Liên kết trong vault

- [[Programming]]
- [[Abstraction]]
- [[Agent-Based Modeling]]
- [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md` (Phần 1).
- **Liên kết trong vault:** [[Agent-Based Modeling]] — ứng dụng chính; [[Abstraction]] — lựa chọn tầng trừu tượng theo luồng dữ liệu.
