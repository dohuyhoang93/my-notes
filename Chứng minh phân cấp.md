---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180023"
name: "Chứng minh phân cấp"
skos:prefLabel: "Chứng minh phân cấp"
skos:altLabel:
  - "Hierarchical proof"
  - "Structured proof"
  - "Chứng minh có cấu trúc"
skos:definition: "Cách viết chứng minh có cấu trúc nhiều tầng của Lamport: mỗi bước được chứng minh bằng các bước con ở tầng thấp hơn, cho phép kiểm tra cục bộ mà không phải đọc toàn bộ lập luận."
skos:inScheme: "Mathematics"
skos:broader:
  - "[[Logic toán học]]"
skos:narrower: []
skos:related:
  - "[[TLA+ (kiểm chứng mô hình)]]"
  - "[[Hệ tiên đề hình thức]]"
  - "[[Logic toán học]]"
dateCreated: "2026-12-17T18:00:23+07:00"
dateModified: "2026-12-18T10:05:00+07:00"
inLanguage: "vi"
keywords:
  - structured-proof
  - hierarchical-proof
  - lamport
  - formal-proof
tags:
  - structured-proof
  - hierarchical-proof
  - lamport
  - formal-proof
source: "https://lamport.azurewebsites.net/pubs/proof.pdf"
creativeWorkStatus: "growing"
---

# Chứng minh phân cấp

## Định nghĩa cốt lõi (Definition)

Chứng minh phân cấp (hierarchical proof) là cách trình bày một chứng minh thành **cây các bước**: bước gốc khẳng định kết quả; mỗi bước có một *khẳng định (assertion)*, một *biện minh (justification)* và — nếu chưa đủ rõ — các *bước con* chứng minh biện minh đó. Người đọc (hoặc máy) kiểm từng bước bằng cách chỉ nhìn bước gốc, các bước con trực tiếp và định nghĩa/giả thiết được dẫn ra, **không cần giữ toàn bộ lập luận trong đầu**. Lamport đề xuất kỷ luật này như cách viết chứng minh vừa đọc được vừa kiểm được, đặc biệt cho các chứng minh thuật toán phân tán trong [[TLA+ (kiểm chứng mô hình)]].

## Trực giác & ẩn dụ

Hãy hình dung **báo cáo kiểm toán của một công ty lớn**. Báo cáo tổng không dẫn từng hoá đơn; nó ghi: "Doanh thu 12 tỷ" — biện minh: "tổng 3 bộ phận" — với ba báo cáo bộ phận ở tầng dưới; mỗi báo cáo bộ phận lại dẫn báo cáo chi nhánh; cuối cùng mới tới hoá đơn. Kiểm toán viên **kiểm từng tầng một**, không phải đọc hết 10.000 hoá đơn để hiểu báo cáo tổng.

Ẩn dụ này khớp ở điểm cốt lõi: *giảm tải nhận thức* bằng cách phân cấp và đóng gói biện minh. Nó lệch ở chỗ: kiểm toán có thể "chấp nhận mức trọng yếu" (bỏ qua sai số nhỏ), còn chứng minh phân cấp thì mỗi bước con phải **đúng chính xác** theo định nghĩa — không có mức trọng yếu. Đó cũng là lý do nó tự nhiên khi viết chứng minh trong trợ lý Lean/Coq: mỗi tactic là một bước, hệ thống kiểm cây bước bằng kernel.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Thành phần | Câu hỏi kiểm | Ví dụ |
|---|---|---|---|
| 1. Logic nền | Quy tắc suy luận hợp lệ, định nghĩa | "Bước này dùng luật nào?" | định nghĩa `a + b`, luật thay thế bằng |
| 2. Bước có cấu trúc | Assertion + justification + bước con | "Từ giả thiết tới assertion có bước con nào?" | "Vì `a + b = b + a` (bước 2.1)" |
| 3. Cây chứng minh | Nhiều tầng, mỗi tầng kiểm cục bộ | "Mọi bước con đóng chưa?" | chứng minh thuật toán bầu cử chịu lỗi |
| 4. Ngữ nghĩa đặc tả | Chứng minh về thuộc tính của hệ chứ không phải số học | "Mọi trạng thái chạm tới đều an toàn?" | safety/liveness trong [[TLA+ (kiểm chứng mô hình)]] |
| 5. Thực hành | Viết proof trong LaTeX/PDF, trong Lean, hoặc dùng Lamport's proof checker | "Người khác đọc có kiểm lại được?" | bài báo, chứng minh TLA+, thư viện Mathlib |

## Ví dụ dẫn chứng (worked example)

**Đề bài:** chứng minh `a + b = b + a` với số tự nhiên theo định nghĩa Peano (`0 + n = n`; `S(m) + n = S(m + n)`). Chứng minh phân cấp thay vì viết một mạch:

- **Bước 1.** `a + b = b + a` với mọi `a, b`.
  - *Biện minh:* quy nạp trên `a`.
  - **1.1.** Cơ sở `a = 0`: `0 + b = b + 0`.
    - *Biện minh*: `0 + b = b` (định nghĩa); `b + 0 = b` (bổ đề `n + 0 = n`, chứng minh ở 1.2).
  - **1.2.** `n + 0 = n` với mọi `n`: quy nạp trên `n` (bước con 1.2.1: `0 + 0 = 0`; bước 1.2.2: `S(n) + 0 = S(n + 0) = S(n)`).
  - **1.3.** Bước quy nạp: giả sử `a + b = b + a`; cần `S(a) + b = b + S(a)`.
    - *Biện minh:* `S(a) + b = S(a + b)` (định nghĩa) `= S(b + a)` (giả thiết quy nạp) `= b + S(a)` (bổ đề `b + S(a) = S(b + a)`, bước 1.4).
  - **1.4.** Bổ đề `b + S(a) = S(b + a)`: quy nạp trên `b`.

Mỗi bước con chính là một *nút lá hoặc gần lá* mà người đọc có thể kiểm trong vài giây: "tôi tin 1.3 vì 1.3 dùng định nghĩa và 1.4; tôi tin 1.4 vì..." Cây chứng minh có thể dài hàng nghìn bước mà không ai phải nạp cả nghìn bước vào đầu cùng lúc.

**Vì sao quan trọng với kỹ sư:** khi viết chứng minh cho thuật toán đồng thuận ([[Paxos]], [[Raft]]) hay giao thức, lỗi thường nằm ở *một bước suy diễn ngầm* ("rõ ràng là..."). Bắt mỗi "rõ ràng" thành một bước con là cách duy nhất để người khác — và máy — tìm thấy nó.

## So sánh & phân biệt

| | [[Chứng minh phân cấp]] | Chứng minh viết mạch thông thường | Chứng minh bằng máy (kernel) |
|---|---|---|---|
| Cấu trúc | Cây bước; mỗi bước có assertion + justification | Văn xuôi, bước ẩn | Dãy tactic/term; mỗi bước do kernel kiểm |
| Ai kiểm | Người đọc kiểm cục bộ từng bước | Người đọc phải tái dựng cả lập luận | Máy kiểm hình thức |
| Mức tin cậy | Phụ thuộc kỷ luật người viết | Thấp nếu viết vội | Rất cao (nhưng còn tin cậy kernel) |
| Ứng dụng | Chứng minh thuật toán, bài báo | Ghi chú, thảo luận | Lean, Coq, Isabelle, TLA+ model checking |

[[Chứng minh phân cấp]] không thay thế chứng minh hình thức trong máy: nó là **cấu trúc** giữa văn xuôi và máy, đặc biệt hữu ích khi ta cần chứng minh *một thuộc tính* của hệ lớn mà chưa có formal proof toàn bộ. Cũng đừng lẫn với **chứng minh bằng quy nạp**: quy nạp là một *luật*; phân cấp là một *cách trình bày* — một chứng minh phân cấp vẫn dùng quy nạp.

## Ứng dụng trong vault & thực tế

- **Chứng minh thuật toán phân tán:** [[Paxos]], [[Raft]], [[FLP impossibility]] và [[Byzantine fault tolerance]] đều có các bài chứng minh dài; cách trình bày phân cấp là chuẩn mà Lamport dùng trong bài báo về Paxos và trong [[TLA+ (kiểm chứng mô hình)]].
- **Lý thuyết nền:** [[Logic toán học]], [[Hệ thống hình thức]], [[Hệ tiên đề hình thức]] cung cấp luật và định nghĩa cho từng bước; [[Nhất quán và đầy đủ]] là câu hỏi siêu lý thuyết ở tầng trên cùng.
- **Phỏng vấn Lamport:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] — nơi Lamport nhấn mạnh rằng "suy nghĩ rõ ràng" là viết từng bước nhỏ để chính mình kiểm được, không phải viết tắt.
- **Phần mềm thật:** cấu trúc "mỗi bước có biện minh cục bộ" chính là cấu trúc của một proof script dễ bảo trì, hoặc của một kiểm chứng từng bước trong kiểm thử thuộc tính (mỗi bước là một assert).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhảy bước mà không đánh dấu.** Bước lớn "hiển nhiên" thường là nơi lỗi trú. Ghi rõ "bước con" cho mọi chỗ ta đã dùng trực giác.
- **Tuyên bố biện minh quá mạnh.** Viết "theo định lý X" mà định lý X cần giả thiết chưa có. Biện minh phải chỉ rõ giả thiết và định lý/số hiệu bước.
- **Trộn tầng.** Một bước cấp 1 dẫn trực tiếp định nghĩa cấp 5 của một hệ khác; khi đọc lại không biết đường đi. Hãy giữ mỗi bước chỉ trỏ tới bước con cùng cây hoặc định nghĩa/giả thiết được nêu tường minh.
- **Nghĩ cây càng sâu càng tốt.** Mục tiêu là để người đọc kiểm được từng bước trong vài giây, không phải tạo cây sâu 20 tầng cho một phép cộng.

Câu hỏi tự kiểm: (1) Trong lập luận gần nhất của bạn, bước nào là "rõ ràng là"? (2) Nếu bước đó sai, nó là một nút cấp nào trong cây? (3) Người đọc chỉ được phép nhìn một bước và các bước con trực tiếp của nó có kiểm được bước đó không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Logic toán học]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[TLA+ (kiểm chứng mô hình)]], [[Hệ tiên đề hình thức]], [[Logic toán học]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Hệ thống hình thức]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://lamport.azurewebsites.net/pubs/proof.pdf>
- [Leslie Lamport — How to Write a Proof](https://lamport.azurewebsites.net/pubs/proof.pdf)
- [TLA+](https://lamport.azurewebsites.net/tla/tla.html)
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Hệ thống hình thức]]
