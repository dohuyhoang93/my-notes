---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222120003"
name: "Problem Domain và Solution Domain"
skos:prefLabel: "Problem Domain và Solution Domain"
skos:altLabel:
  - "Miền vấn đề và miền giải pháp"
  - "Problem domain"
  - "Solution domain"
skos:definition: "Problem Domain là thế giới thực nơi vấn đề tồn tại và được mô tả bằng ngôn ngữ người dùng hiểu (mặt nước trong mô hình người lặn); Solution Domain là thế giới code nơi giải pháp được xây (nước dưới mặt); lập trình là hoạt động dịch liên tục giữa hai miền này, với Platform (ngôn ngữ, framework) là đáy của Solution Domain."
skos:inScheme: "Programming & Software Engineering"
skos:broader:
  - "[[Programming]]"
skos:narrower: []
skos:related:
  - "[[Abstraction]]"
  - "[[Problem Solving]]"
  - "[[Thang trùu tính Hayakawa]]"
  - "[[Data-Oriented Design]]"
dateCreated: "2026-12-22T12:20:00+07:00"
dateModified: "2026-12-22T12:20:00+07:00"
inLanguage: "vi"
keywords:
  - problem-domain
  - solution-domain
  - programming
  - abstraction
tags:
  - problem-domain
  - solution-domain
  - programming
  - abstraction
source: "_source/problem_solving_abstract_001.txt"
creativeWorkStatus: "growing"
---

# Problem Domain và Solution Domain

## Định nghĩa cốt lõi (Definition)

**Problem Domain** là thế giới thực nơi vấn đề tồn tại — nơi người dùng, khách hàng, vận hành viên mô tả nhu cầu bằng ngôn ngữ của họ ("tàu phải bắn được asteroid", "khách hàng chờ quá lâu"). **Solution Domain** là thế giới code nơi giải pháp được xây dựng — chỉ lập trình viên thấy được. Hai miền nối với nhau bằng hoạt động **dịch**: từ mô tả vấn đề (trên mặt nước) xuống code (nước dưới mặt), và **đáy** của Solution Domain là **Platform** — ngôn ngữ lập trình, framework, thư viện, nơi code trở thành thứ ta không tự viết nữa. Định hướng đặt tên của giảng giả: *càng khó để người ngoài nghề hiểu từ ngữ ta dùng, tầng trừu tượng càng thấp.*

## Trực giác & ẩn dụ

Hai miền giống **hai bờ của một dòng sông**: bờ này nói tiếng "kinh doanh", bờ kia nói tiếng "kỹ thuật". Lập trình viên là **người phiên dịch** sống ở cả hai bờ — nghe "khách chờ quá lâu" và dịch thành `queue.waitTime > SLA`, rồi dịch ngược "cache miss rate tăng" thành "hệ thống chậm lúc 9 giờ sáng". Giảng giả chuỗi Problem Solving dùng ẩn dụ **người lặn**: mặt nước là ranh giới; lặn xuống là viết code, bơi lên là kiểm tra với người dùng. Ai chỉ sống một bờ — chỉ kinh doanh không biết code, hoặc chỉ code không hỏi người dùng — sẽ dịch sai.

## Giải trừu tượng: tên gọi là thước đo tầng

Chỉ số nhanh nhất xác định một dòng code đang ở **gần bờ nào**: nhìn các từ trong tên hàm/biến.

```
 GẦN BỜ PROBLEM DOMAIN (người dùng hiểu):
     fireShot()  moveShots()  checkCollisions()
     spaceship, asteroid, score, health
        │  (lặn xuống — tên dần kỹ thuật hóa)
        ▼
 GIỮA:
     isColliding = distance(a, b) < a.r + b.r
        │
        ▼
 GẦN BỜ SOLUTION DOMAIN (platform):
     sqrt(dx*dx + dy*dy)   ← thư viện toán của ngôn ngữ
     document.querySelector(...)  ← API trình duyệt
```

Quy tắc thực hành: **hàm ở gần bờ Problem Domain nên được đặt tên bằng từ vựng của người dùng** (nếu người dùng không hiểu tên hàm, đó là tín hiệu tầng trừu tượng đã trôi xuống thấp); và **mỗi lần cần từ vựng platform ngay giữa code dùng từ vựng vấn đề → tách thành hàm** (Single Level of Abstraction). Ranh giới hai miền cũng là ranh giới bảo mật: từ vựng platform (SQL, đường dẫn file, tên bảng) **không được phép** lọt lên tầng giao tiếp người dùng.

## Ví dụ dẫn chứng (worked example)

Tính năng "bắn asteroid" (chuỗi Problem Solving): mô tả trên bờ Problem Domain — *"nhấn phím, tàu bắn shot; shot bay lên; trúng asteroid thì cả hai biến mất; bắn liên tục"*. Dịch xuống bờ Solution Domain: `fireShot()` tạo một object với thuộc tính `x, y, w, h, s` và push vào mảng `shots`; `moveShots()` cộng `s` (âm) vào `y`; khi `y < 0` gọi `removeShot`. Gần đáy: `document.createElement('div')`, `indexOf`, `splice`. Mỗi lần dịch một bậc là một lần **mất người đọc bên kia bờ**: người dùng không hiểu `splice`, và `sqrt` không quan tâm ai dùng nó. Nhiệm vụ của lập trình viên: giữ cả hai bờ đều có "người bản xứ" hiểu được phần của mình.

## So sánh & phân biệt

| Tiêu chí | **Problem Domain** | **Solution Domain** | **Platform** |
|---|---|---|---|
| Ngôn ngữ | Của người dùng, nghiệp vụ | Code, cấu trúc dữ liệu, thuật toán | Cú pháp/API của ngôn ngữ, framework |
| Ai hiểu | Người dùng, quản lý | Lập trình viên | Lập trình viên + nhà sản xuất platform |
| Thay đổi khi nào | Khi nghiệp vụ đổi | Khi giải pháp đổi | Khi đổi ngôn ngữ/framework |
| Ví dụ | "đơn hàng", "khách chờ" | `Queue`, `hash map`, `index` | `Array.prototype.splice`, GC |

Đôi ứng dụng cùng chạy trên một platform có thể có **Problem Domain khác nhau hoàn toàn** — và ngược lại, cùng vấn đề có thể giải trên nhiều platform; sự tách bạch này là cơ sở của tính di động.

## Ứng dụng trong vault & thực tế

- **Chuỗi Problem Solving:** khái niệm nền của cả 3 note [[Giải quyết vấn đề bằng sự trừu tượng]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]] — mô hình người lặn, single level of abstraction, và việc đặt tên hàm đều bắt nguồn từ ranh giới hai miền.
- **Kết nối [[Thang trùu tính Hayakawa]]:** bờ Problem Domain ≈ tầng cao của thang; Platform ≈ tầng thấp kỹ thuật; lập trình viên là người leo thang hai chiều.
- **Kết nối [[Data-Oriented Design]]:** một cách trừu tượng hóa lệch bờ — tổ chức theo luồng dữ liệu thay vì theo đối tượng thế giới; hợp lệ nếu trả giá khả năng đọc được tính toán.
- **Trong vault:** [[Programming]], [[Problem Solving]], [[Abstraction]], [[MOC - Nền tảng hình thức và Phân tích chương trình]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Từ vựng platform lọt lên bờ vấn đề:** hàm tên `updateHashMapEntry` trong module khách hàng nhìn thấy — người nghiệp vụ không đọc được bất cứ gì.
- **Từ vựng vấn đề biến mất ở tầng sâu:** quên dịch ngược khi báo lỗi — "index out of range" thay vì "mã đơn hàng không tồn tại".
- **Lẫn hai miền trong một hàm:** trộn từ vựng hai bờ trong cùng một hàm chính là vi phạm Single Level of Abstraction.
- **Nghĩ dịch một chiều:** dịch sai phải phát hiện được từ cả hai phía — test từ góc độ người dùng, không chỉ unit test theo code.
- Câu hỏi tự kiểm: (1) Người dùng có đọc hiểu tên các hàm tầng gần mặt nước của tôi không? (2) Có từ platform nào lọt lên tầng nghiệp vụ không? (3) Khi báo lỗi, tôi dịch về ngôn ngữ bên nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Programming]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Abstraction]], [[Problem Solving]], [[Thang trùu tính Hayakawa]], [[Data-Oriented Design]]

## Liên kết trong vault

- [[Programming]]
- [[Abstraction]]
- [[Problem Solving]]
- [[Thang trùu tính Hayakawa]]
- [[Data-Oriented Design]]
- [[Giải quyết vấn đề bằng sự trừu tượng]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/problem_solving_abstract_001.txt` và `_source/problem_solving_abstract_002.txt` (mô hình Diver).
- **Liên kết trong vault:** chuỗi Problem Solving — ứng dụng chính; [[Abstraction]] — cơ chế dịch giữa hai miền.
