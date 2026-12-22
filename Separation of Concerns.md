---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222120005"
name: "Separation of Concerns"
skos:prefLabel: "Separation of Concerns"
skos:altLabel:
  - "SoC"
  - "Tách biệt mối quan tâm"
skos:definition: "Nguyên tắc thiết kế (Edsger Dijkstra, 1974 — 'On the role of scientific thought') chia hệ thống thành các phần riêng biệt, mỗi phần giải quyết MỘT mối quan tâm (concern) duy nhất — một khía cạnh có lý do thay đổi riêng — để mỗi phần có thể hiểu, sửa và thay thế độc lập."
skos:inScheme: "Programming & Software Engineering"
skos:broader:
  - "[[Programming]]"
skos:narrower: []
skos:related:
  - "[[Abstraction]]"
  - "[[Refactoring]]"
  - "[[Giải quyết vấn đề bằng sự trừu tượng - phần 3]]"
  - "[[MCP (Model Context Protocol)]]"
dateCreated: "2026-12-22T12:40:00+07:00"
dateModified: "2026-12-22T12:40:00+07:00"
inLanguage: "vi"
keywords:
  - separation-of-concerns
  - soc
  - dijkstra
  - design-principle
tags:
  - separation-of-concerns
  - soc
  - dijkstra
  - design-principle
source: "_source/problem_solving_abstract_003.txt"
creativeWorkStatus: "growing"
---

# Separation of Concerns

## Định nghĩa cốt lõi (Definition)

**Separation of Concerns (SoC)** là nguyên tắc thiết kế do Edsger Dijkstra phát biểu năm 1974: chia hệ thống thành các phần riêng, mỗi phần giải quyết **một mối quan tâm duy nhất**. Một "concern" không phải là một chức năng, mà là **một lý do thay đổi** — phần nào có lý do thay đổi khác thì nên tách. SoC hoạt động ở mọi quy mô: giữa các hàm (mỗi hàm một việc), giữa các module (mỗi module một trách nhiệm), giữa các tầng kiến trúc (giao diện tách dữ liệu), thậm chí giữa các vai trò tổ chức (ai quyết, ai làm, ai kiểm).

## Trực giác & ẩn dụ

SoC giống **bếp nhà hàng**: đầu bếp nấu, phụ bếp sơ chế, nhân viên phục vụ lên món, thu ngân tính tiền — mỗi người một concern. Nhà máy chạy ngon vì ai cũng giỏi việc của mình và giao tiếp qua "đơn món" (giao diện). Nếu đầu bếp vừa nấu vừa chạy ra thu ngân, bếp chết ngay khi khách đông. Ẩn dụ lệch ở chỗ: trong phần mềm, "đơn món" (interface) phải được thiết kế tường minh — các phần không tự hiểu nhau.

## Giải trừu tượng: concern = lý do thay đổi; đo bằng coupling và cohesion

Hai thước đo kiểm SoC: **cohesion** (tính gắn kết — mọi thành phần trong một phần phục vụ cùng một concern) cần **cao**; **coupling** (độ phụ thuộc giữa các phần) cần **thấp**. Tách đúng trục nghĩa là tách theo **lý do thay đổi**: trong ví dụ shot của chuỗi Problem Solving, hình ảnh hiển thị (đổi khi đổi giao diện) và dữ liệu trạng thái (đổi khi đổi luật chơi) là **hai lý do thay đổi khác nhau** — nên tách `addShotToScreen` khỏi `addShotToList`. Nếu trộn, mỗi lần đổi giao diện phải đụng vào code game và ngược lại — lỗi lan qua ranh giới không cần thiết.

```python
# ❌ Trộn 2 concern: giao diện + dữ liệu trong một hàm
def fireShot():
    div = document.createElement("div")   # concern GIAO DIỆN
    div.classList.add("shot")
    document.body.appendChild(div)
    shots.append({"x": ship.x, "y": ship.y,
                  "visual": div})          # concern DỮ LIỆU

# ✓ SoC: mỗi concern một hàm; fireShot chỉ điều phối
def fireShot():
    visual = addShotToScreen()             # concern GIAO DIỆN
    addShotToList(visual)                  # concern DỮ LIỆU
# Lợi ích đo được: đổi giao diện không đụng luật chơi;
# kiểm thử dữ liệu không cần trình duyệt.
```

## Ví dụ dẫn chứng (worked example)

Trong [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]], tách `fireShot` thành `addShotToScreen` + `addShotToList` giúp **đoán đúng** cấu trúc của `removeShot` ngay lập tức: đối ngẫu của tạo là hủy — `removeShotFromScreen` + `removeShotFromList`. Nếu hai concern trộn trong một hàm, đối ngẫu này vô hình. SoC cũng hiện diện ở [[MCP (Model Context Protocol)]] (tách công cụ khỏi mô hình) và tách tầng trong kiến trúc hệ thống lớn.

## So sánh & phân biệt

| Tiêu chí | **SoC** | Single Level of Abstraction | Encapsulation (đóng gói) |
|---|---|---|---|
| Chia theo | Lý do thay đổi (concern) | Tầng trừu tượng | Ranh giới truy cập |
| Phạm vi | Giữa các phần/module | Trong một hàm | Trong một đối tượng/module |
| Câu hỏi kiểm | "Lý do thay đổi này có khác không?" | "Tầng nào đang bị trộn?" | "Ai được phép đụng cái này?" |
| Liên hệ | SoC là SLA mở rộng ra module | SLA là SoC thu nhỏ vào hàm | Công cụ thực thi SoC |

## Ứng dụng trong vault & thực tế

- **Trong vault:** [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]] (tách visual/data của shot; nhắc SoC là chủ đề video tương lai), [[Refactoring]] (extract function là công cụ thực thi SoC), [[MCP (Model Context Protocol)]] (tách agent khỏi công cụ), [[Triển khai guardrail ontology cho agent - từ slide tới code]] (tách tầng kiểm tra).
- **Thực tế:** MVC/MVVM (tách giao diện — logic — dữ liệu), microservices (tách theo bounded context), tách code sản xuất khỏi cấu hình, tách hạ tầng khỏi nghiệp vụ.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Tách quá nhỏ:** "rừng hàm" — mỗi gọi hàm phải nhảy 10 lần mới hiểu một luồng; SoC không phải phân rã vô tận ([[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]: "so many functions... you actually do get lost").
- **Tách sai trục:** tách theo tầng kỹ thuật (mọi database code gom một file) trong khi lý do thay đổi là theo nghiệp vụ → mỗi thay đổi phải đụng mọi file.
- **Tách xong vẫn coupling ẩn:** hai phần "riêng" nhưng chia sẻ biến toàn cục hoặc giả định thứ tự gọi — coupling trở về dưới dạng vô hình.
- **Quên mặt trái của OOP kế thừa:** kế thừa sâu trộn nhiều concern vào một cây class — chính là ví dụ "abstraction gây hại" trong tài liệu nguồn.
- Câu hỏi tự kiểm: (1) Phần này thay đổi vì những lý do nào — có hơn một không? (2) Sửa concern A có bắt đụng code của concern B không? (3) Ranh giới tách có trục theo lý do thay đổi hay theo tiện kỹ thuật?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Programming]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Abstraction]], [[Refactoring]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]], [[MCP (Model Context Protocol)]]

## Liên kết trong vault

- [[Programming]]
- [[Abstraction]]
- [[Refactoring]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]]
- [[MCP (Model Context Protocol)]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/problem_solving_abstract_003.txt` (Closing remarks — Separation of Concerns; Phần 1 — tách visual/data của shot).
- **Liên kết trong vault:** [[Refactoring]] — công cụ thực thi SoC; [[Abstraction]] — nguyên tắc chị em.
