---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261221100001'
name: Abstraction
skos:prefLabel: Abstraction
skos:altLabel:
- Sự trừu tượng
- Trừu tượng hóa
skos:definition: Quá trình loại bỏ chi tiết để tập trung vào những đặc điểm thiết
  yếu của một đối tượng, hệ thống hoặc vấn đề; cho phép di chuyển giữa các tầng biểu
  diễn — từ mô tả thế giới thực đến mã máy — mà không mất ý nghĩa cốt lõi.
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Programming]]'
skos:narrower:
- '[[Cầu Kandinsky-Cousot]]'
- '[[Data-Oriented Design]]'
- '[[Gate và Approval]]'
- '[[Implementation Manifest]]'
- '[[Independent Review]]'
- '[[Problem Solving]]'
- '[[Problem Domain và Solution Domain]]'
- '[[Refactoring]]'
- '[[Separation of Concerns]]'
skos:related:
- '[[Problem Solving]]'
- '[[Programming]]'
- '[[Abstract interpretation]]'
- '[[Thang trùu tính Hayakawa]]'
- '[[Problem Domain và Solution Domain]]'
- '[[Cầu Kandinsky-Cousot]]'
dateCreated: '2026-12-21T10:00:00+07:00'
dateModified: '2026-12-22T16:00:00+07:00'
inLanguage: vi
keywords:
- abstraction
- programming
- design
tags:
- abstraction
- programming
- design
source: https://en.wikipedia.org/wiki/Abstraction_(computer_science)
creativeWorkStatus: growing
---



# Abstraction

## Định nghĩa cốt lõi (Definition)

**Sự trừu tượng** là quá trình loại bỏ chi tiết để tập trung vào những đặc điểm thiết yếu của một đối tượng, hệ thống hoặc vấn đề. Trong lập trình, nó cho phép di chuyển giữa các tầng biểu diễn — từ mô tả thế giới thực (Problem Domain) xuống mã máy (Platform) — mà không mất ý nghĩa cốt lõi. Thang trùu tính của Hayakawa minh họa điều này bằng ví dụ: từ con bò cụ thể "Bessie" lên từ "bò" (cow), rồi lên "động vật" (animal) — một khái niệm không tồn tại như vật thể cụ thể nhưng giúp nhóm hóa và suy luận.

## Trực giác & ẩn dụ

Sự trừu tượng giống như **bản đồ**: bản đồ đường bộ bỏ qua độ cao địa hình, bản đồ địa chất bỏ qua đường sá — mỗi bản đồ giữ lại đúng những gì cần cho mục đích của nó. Trong code, một hàm tên `isColliding` là một "bản đồ" ẩn giấu phép tính Pythagoras bên trong; người gọi hàm không cần biết chi tiết đó.

## Ví dụ dẫn chứng (worked example)

Trong game asteroid: `spaceship`, `asteroid` và `shot` là ba đối tượng khác nhau về chi tiết, nhưng đều chia sẻ khái niệm trừu tượng "cái bay trong không gian và có thể va chạm". Nhờ nhận ra điểm chung này, có thể sao chép logic di chuyển và va chạm từ asteroid sang shot, chỉ chỉnh sửa nơi khác biệt (hướng bay, hành vi khi ra khỏi màn hình).

## So sánh & phân biệt

| Tiêu chí | Trừu tượng hóa (Abstraction) | Chi tiết hóa (Refinement) |
|---|---|---|
| Hướng di chuyển | Lên thang: bỏ chi tiết, giữ bản chất | Xuống thang: thêm chi tiết, hiện thực hóa |
| Mục đích | Hiểu, nhóm hóa, tái sử dụng | Triển khai, chạy được |
| Rủi ro | Mất thông tin cần thiết nếu bỏ sai chi tiết | Chìm trong chi tiết, quên mục tiêu |

## Sai lầm thường gặp & câu hỏi tự kiểm

- Nhầm lẫn trừu tượng với "mơ hồ": trừu tượng tốt vẫn xác định rõ ranh giới và hành vi.
- Trừu tượng hóa sai tầng: đặt logic platform (ví dụ tính delta) vào hàm mang tên Problem Domain.
- Câu hỏi tự kiểm: (1) Tên hàm/biến của tôi có nói đúng ngôn ngữ của vấn đề không? (2) Một hàm có trộn nhiều tầng trừu tượng không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept)
* **Khái niệm hẹp hơn (Narrower):** [[Cầu Kandinsky-Cousot]]
* **Khái niệm liên quan ngang hàng (Related):** [[Problem Solving]], [[Programming]]

## Liên kết trong vault

- [[Problem Solving]]
- [[Programming]]
- [[Abstract interpretation]] — phiên bản **hình thức hóa toán học**: bỏ chi tiết một cách AN TOÀN (sound — chỉ rộng ra, không hẹp hơn sự thật) qua cặp ánh xạ α/γ trên dàn; thang Hayakawa trực giác, abstract interpretation chứng minh
- [[Thang trùu tính Hayakawa]] — thang bậc ngôn ngữ học: mỗi bậc là một phép mở rộng tập hợp
- [[Problem Domain và Solution Domain]] — hai đầu của cùng phép trừu tượng hóa
- [[Giải quyết vấn đề bằng sự trừu tượng]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Abstraction_(computer_science)>
- **Liên kết trong vault:** [[Giải quyết vấn đề bằng sự trừu tượng]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]].
