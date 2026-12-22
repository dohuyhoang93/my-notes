---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261221100002"
name: "Problem Solving"
skos:prefLabel: "Problem Solving"
skos:altLabel:
  - "Giải quyết vấn đề"
  - "Solving problems"
skos:definition: "Quá trình nhận diện một vấn đề tồn tại trong thế giới thực (Problem Domain), mô hình hóa nó, và xây dựng giải pháp (Solution Domain) — trong lập trình là viết chương trình giải quyết vấn đề đó, phân biệt với debugging là sửa lỗi bên trong code."
skos:inScheme: "Programming & Software Engineering"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Abstraction]]"
  - "[[Programming]]"
  - "[[Abstract interpretation]]"
  - "[[Thang trùu tính Hayakawa]]"
  - "[[Problem Domain và Solution Domain]]"
  - "[[Cầu Kandinsky-Cousot]]"
dateCreated: "2026-12-21T10:05:00+07:00"
dateModified: "2026-12-22T16:05:00+07:00"
inLanguage: "vi"
keywords:
  - problem-solving
  - programming
  - design
tags:
  - problem-solving
  - programming
  - design
source: "https://en.wikipedia.org/wiki/Problem_solving"
creativeWorkStatus: "growing"
---

# Problem Solving

## Định nghĩa cốt lõi (Definition)

**Giải quyết vấn đề** trong lập trình là quá trình nhận diện một vấn đề tồn tại trong thế giới thực (Problem Domain), mô hình hóa nó, và xây dựng giải pháp trong Solution Domain — tức viết chương trình giải quyết vấn đề đó. Cần phân biệt rõ với **debugging**: debugging là sửa lỗi *bên trong* code đã viết, còn problem solving là viết code để giải quyết vấn đề *tồn tại ngoài code*.

## Trực giác & ẩn dụ

Giảng giả trong chuỗi video "Problem Solving with Abstraction" dùng ẩn dụ **người lặn (diver)**: mặt nước là thế giới thực nơi vấn đề tồn tại (cả người ngoài nghề nhìn thấy được); nước dưới mặt là code (Solution Domain); đáy là platform (ngôn ngữ, framework). Lập trình viên như thợ lặn lội giữa hai thế giới: nghe mô tả vấn đề trên mặt nước, lặn xuống viết code ở tầng cao trùng với ngôn ngữ vấn đề, rồi tiếp tục lặn sâu dần cho đến khi chạm nền tảng.

## Ví dụ dẫn chứng (worked example)

Bài toán "cho tàu bắn asteroid": (1) Viết kế hoạch từ góc độ người dùng — nhấn phím, tàu bắn shot, shot bay lên, trúng asteroid thì cả hai biến mất, bắn được liên tục. (2) Viết hàm `fireShot`, `moveShots` ở tầng cao với thân "Not Implemented". (3) Kẹt khi không có hàm kiểm tra va chạm sẵn → trừu tượng hóa lên trên: nhận ra shots, asteroids và spaceship đều "bay và va chạm" → sao chép logic từ asteroid sang shot. (4) Chỉnh chi tiết khác biệt: đổi hướng bay, đổi hành vi ra khỏi màn hình.

## Sai lầm thường gặp & câu hỏi tự kiểm

- Nhầm problem solving với debugging: nhìn thẳng vào code mà chưa hiểu vấn đề từ góc độ người dùng.
- Bỏ qua bước viết kế hoạch: mất cơ hội phát hiện chi tiết bị sót (như "cần nhiều shot, không phải một").
- Không trừu tượng hóa lên trên khi kẹt: chỉ tìm giải pháp trong vùng đã biết mà không mở rộng khái niệm.
- Câu hỏi tự kiểm: (1) Tôi có mô tả được vấn đề bằng ngôn ngữ người dùng không? (2) Tôi có viết kế hoạch trước khi code không? (3) Khi kẹt, tôi có thử tìm khái niệm chung cao hơn không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Abstraction]], [[Programming]]

## Liên kết trong vault

- [[Abstraction]]
- [[Programming]]
- [[Giải quyết vấn đề bằng sự trừu tượng]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Problem_solving>
- **Liên kết trong vault:** [[Giải quyết vấn đề bằng sự trừu tượng]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]].
