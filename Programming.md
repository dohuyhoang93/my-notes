---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261221100003'
name: Programming
skos:prefLabel: Programming
skos:altLabel:
- Lập trình
- Coding
- Software development
skos:definition: Hoạt động viết mã nguồn để máy tính thực thi một tác vụ; về mặt nhận
  thức, là quá trình dịch một mô tả vấn đề từ Problem Domain (ngôn ngữ con người)
  xuống Solution Domain (code) và cuối cùng xuống Platform (ngôn ngữ máy).
skos:inScheme: Programming & Software Engineering
skos:broader: []
skos:narrower:
- '[[Abstraction]]'
- '[[Problem Domain và Solution Domain]]'
- '[[Refactoring]]'
- '[[Separation of Concerns]]'
- '[[Data-Oriented Design]]'
- '[[Live Programming]]'
- '[[Lập trình hướng đối tượng]]'
- '[[Object-Oriented Programming]]'
- '[[Polymorphism]]'
- '[[Design by Contract]]'
- '[[Developer Experience]]'
- '[[Performance Engineering]]'
- '[[Scala]]'
- '[[Software Design]]'
- '[[gRPC]]'
- '[[JVM]]'
skos:related:
- '[[Abstraction]]'
- '[[Problem Solving]]'
dateCreated: '2026-12-21T10:10:00+07:00'
dateModified: '2026-12-22T13:20:00+07:00'
inLanguage: vi
keywords:
- programming
- abstraction
- software
tags:
- programming
- abstraction
- software
source: https://en.wikipedia.org/wiki/Computer_programming
creativeWorkStatus: growing
---



# Programming

## Định nghĩa cốt lõi (Definition)

**Lập trình** là hoạt động viết mã nguồn để máy tính thực thi một tác vụ. Về mặt nhận thức, lập trình là quá trình dịch liên tục giữa các tầng trừu tượng: từ mô tả vấn đề bằng ngôn ngữ con người (Problem Domain), xuống mã nguồn (Solution Domain), và cuối cùng xuống nền tảng (Platform — ngôn ngữ lập trình, framework, thư viện). Khả năng di chuyển linh hoạt và có trật tự giữa các tầng này là kỹ năng cốt lõi của lập trình viên giỏi.

## Trực giác & ẩn dụ

Giảng giả chuỗi video "Problem Solving with Abstraction" dùng ẩn dụ **người lặn**: code gần mặt nước dùng ngôn ngữ của thế giới thực (`spaceship`, `asteroid`, `isColliding` — người ngoài nghề cũng hiểu); lặn sâu hơn, code trở nên "code-like" (phép tính Pythagoras, sqrt); chạm đáy là platform. Lập trình viên giỏi giống khỉ trên cây theo Hayakawa: di chuyển nhanh, khéo léo **và có trật tự** giữa các tầng — không rơi tự do, không teleport.

## Ví dụ dẫn chứng (worked example)

Trong game asteroid, một hàm `tick` chứa: phép tính delta (sát đáy), lời gọi `moveSpaceship`/`moveAsteroids` (gần mặt nước), vòng lặp va chạm (giữa), phần vẽ trực quan (mơ hồ giữa hai tầng). Người đọc bị "teleport" giữa các tầng. Nguyên tắc **Single Level of Abstraction** khuyến nghị: tách các tầng này thành hàm riêng để mỗi hàm chỉ chứa một tầng — người đọc có quyền bỏ qua hoặc đi sâu vào từng hàm như thợ lặn chọn hang động.

## Sai lầm thường gặp & câu hỏi tự kiểm

- Trộn nhiều tầng trừu tượng trong một hàm: buộc người đọc liên tục đổi "chiều cao" khi đọc.
- Nhầm debugging (sửa lỗi trong code) với problem solving (giải vấn đề từ thế giới thực).
- Viết code không có "dây chỉ": người đọc không biết đường quay lại, dễ lạc trong các tầng chi tiết.
- Câu hỏi tự kiểm: (1) Hàm này có nằm ở một tầng trừu tượng duy nhất không? (2) Người đọc có thể bỏ qua phần thân hàm mà vẫn hiểu luồng chính không? (3) Tên hàm/biến có thuộc ngôn ngữ Problem Domain không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept)
* **Khái niệm hẹp hơn (Narrower):** [[Problem Domain và Solution Domain]], [[Refactoring]], [[Separation of Concerns]]
* **Khái niệm liên quan ngang hàng (Related):** [[Abstraction]], [[Problem Solving]]

## Liên kết trong vault

- [[Abstraction]]
- [[Problem Solving]]
- [[Giải quyết vấn đề bằng sự trừu tượng]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Computer_programming>
- **Liên kết trong vault:** [[Giải quyết vấn đề bằng sự trừu tượng]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]].
