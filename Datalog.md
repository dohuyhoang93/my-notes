---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261215113742"
name: "Datalog"
skos:prefLabel: "Datalog"
skos:altLabel:
  - "Datalog"
  - "Ngôn ngữ lập trình logic khai báo"
  - "Datalog program"
skos:definition: "Ngôn ngữ lập trình logic khai báo, tập con của Prolog chỉ dùng vị từ mà không có hàm số: chương trình gồm sự kiện và luật Horn, kết quả là điểm bất động nhỏ nhất của phép suy diễn, nên phép tính luôn dừng và ngữ nghĩa tập hợp là rõ ràng."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Hệ thống hình thức]]"
skos:narrower:
  - "[[Polonius của Rust Borrow checker]]"
skos:related:
  - "[[CFG (Control Flow Graph)]]"
  - "[[Đồ thị tri thức]]"
  - "[[Logic toán học]]"
  - "[[Lý thuyết tập hợp]]"
  - "[[Lý thuyết phạm trù]]"
dateCreated: "2026-12-15T11:37:42+07:00"
dateModified: "2026-12-15T11:47:00+07:00"
inLanguage: "vi"
keywords:
  - cs
  - datalog
  - logic-programming
  - fixpoint
  - static-analysis
tags:
  - cs
  - datalog
  - logic-programming
  - fixpoint
  - static-analysis
source: "https://en.wikipedia.org/wiki/Datalog"
creativeWorkStatus: "growing"
---

# Datalog

## Định nghĩa cốt lõi (Definition)

Datalog là ngôn ngữ lập trình logic **khai báo**: chương trình = tập *sự kiện* (facts) + tập *luật* (rules); mỗi luật là một mệnh đề Horn. Khác Prolog ở ba điểm quyết định: **không có hàm số** (function symbol), **không có cắt** (cut), **không phụ thuộc thứ tự luật**. Chính việc không có hàm số khiến tập hạng từ (Herbrand universe) hữu hạn và phép suy diễn đạt điểm bất động sau hữu hạn bước — nên **Datalog luôn dừng**, một định lý chứ không phải mẹo cài đặt.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Hệ thống hình thức]] — Datalog là hệ hình thức có cú pháp, ngữ nghĩa mô hình và quan hệ hệ quả logic xác định.
* **Khái niệm hẹp hơn (Narrower):** [[Polonius của Rust Borrow checker]] (ứng dụng); chưa tách: Datalog phủ định phân tầng, Datalog ±, Differential Datalog
* **Khái niệm liên quan ngang hàng (Related):** [[CFG (Control Flow Graph)|CFG]], [[Đồ thị tri thức]], [[Logic toán học]], [[Lý thuyết tập hợp]], [[Lý thuyết phạm trù]]

## Diễn giải & Ví dụ thực tế

### Cú pháp tối thiểu

```prolog
edge("a", "b").
edge("b", "c").

path(X, Y) :- edge(X, Y).
path(X, Z) :- path(X, Y), edge(Y, Z).
```

Đọc: "nếu có cạnh X→Y thì có đường X→Y"; "nếu có đường X→Y và cạnh Y→Z thì có đường X→Z". Ba điều cần nắm:

1. **Vị từ ngoại diên (EDB)** là dữ liệu đầu vào; **vị từ nội diên (IDB)** là thứ được suy ra. `edge` là EDB, `path` là IDB.
2. **Biến trùng tên = phép join**, biến chỉ xuất hiện ở thân = biến tồn tại (∃). Không có phép gán, không có trạng thái.
3. **An toàn (range restriction):** mọi biến ở đầu luật phải xuất hiện trong một literal dương ở thân — nếu không, tập kết quả vô hạn và ngữ nghĩa sụp.

### Ngữ nghĩa và chi phí

Gọi I₀ = tập sự kiện EDB; lặp I_{n+1} = I_n ∪ {đầu luật | thân luật ⊆ I_n}. Dãy này tăng đơn điệu trong dàn các tập sự kiện hữu hạn nên dừng tại **điểm bất động nhỏ nhất** — chính là mô hình nhỏ nhất (least model). Đây là ứng dụng trực tiếp của định lý Knaster–Tarski trên [[Lý thuyết tập hợp|dàn tập hợp]]; xem thêm [[Lý thuyết phạm trù]] về ngôn ngữ trật tự.

*Đánh giá:* naive (lặp lại toàn bộ luật) → **semi-naive** (chỉ dùng delta của vòng trước) → **magic sets** (truy vấn theo nhu cầu, tránh suy ra toàn bộ quan hệ). Với chương trình cố định, chi phí là PTime-đầy đủ theo kích thước dữ liệu.

*Phủ định:* `not p(X)` chỉ hợp lệ khi chương trình **phân tầng được** (p không phụ thuộc vòng qua chính vị từ đang định nghĩa). Nhờ vậy Datalog không bao giờ rơi vào nghịch lý kiểu "câu này sai" — đúng tinh thần [[Giả định thế giới đóng]]: không suy ra được thì coi là sai, nhưng chỉ sau khi đã đóng tầng.

### Ứng dụng thật

| Lĩnh vực | Dùng thế nào |
|---|---|
| Phân tích tĩnh | [[Polonius của Rust Borrow checker]] diễn đạt borrow checking của rustc bằng Datalog; Doop (points-to cho Java); Souffle sinh engine Datalog chuyên cho phân tích chương trình |
| Dữ liệu ngữ nghĩa | Truy vấn/duy diễn trên [[Đồ thị tri thức]] và RDF; so với [[SHACL]]: SHACL *kiểm tra* dữ liệu theo shape, Datalog *suy ra* sự kiện mới — hai vai trò bổ sung, không thay thế |
| Hệ phân tán | Differential dataflow / DDlog: Datalog tăng dần (incremental) trên luồng dữ liệu thay đổi |
| Kiểm chứng cấu hình | Mô hình hoá luật tường lửa, chính sách mạng thành quan hệ rồi hỏi "có đường đi từ A tới B không?" |

### Vì sao đáng chú ý trong bối cảnh AI/agent

Mỗi sự kiện suy ra đều có **cây chứng minh** truy ngược được về sự kiện gốc — khác hẳn đầu ra của mô hình ngôn ngữ. Vì thế Datalog là ứng viên cho lớp "ngữ nghĩa" của guardrail: luật đọc được, sửa được, kiểm thử được, và hành vi có thể giải thích từng bước (xem [[Triển khai guardrail ontology cho agent - từ slide tới code]]). Giới hạn: không biểu diễn được số học tổng quát, không có hàm số, nên không thay được ngôn ngữ lập trình đa dụng — và đó chính là cái giá để đổi lấy tính dừng.

### So sánh nhanh

| | Datalog | Prolog | SQL |
|---|---|---|---|
| Bản chất | Tập luật Horn, suy diễn | Tìm kiếm + quay lui, thủ tục | Truy vấn quan hệ |
| Có hàm số | Không | Có (⇒ Turing-complete) | Không (trừ recursive CTE) |
| Luôn dừng | Có | Không | Có (với CTE đệ quy có giới hạn) |
| Đệ quy | Tự nhiên, không cần khai báo | Có | Cần `WITH RECURSIVE` |

`WITH RECURSIVE` trong SQL là bản gần đúng của Datalog: thiếu phủ định phân tầng và thiếu ngữ nghĩa điểm bất động tường minh.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn tham khảo

- [Datalog](https://en.wikipedia.org/wiki/Datalog)
- [Datalog — Wikipedia, "Datalog and recursive queries"](https://en.wikipedia.org/wiki/Datalog#Datalog_and_recursive_queries)
- [Soufflé](https://souffle-lang.github.io/) — engine Datalog cho phân tích chương trình
- [What is Datalog? (Oxford semantic technologies)](https://www.oxfordsemantic.tech/faqs/what-is-datalog)
