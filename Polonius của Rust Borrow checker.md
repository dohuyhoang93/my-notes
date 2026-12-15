---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261215113744"
name: "Polonius của Rust Borrow checker"
skos:prefLabel: "Polonius của Rust Borrow checker"
skos:altLabel:
  - "Polonius"
  - "Rust borrow checker"
  - "Trình kiểm tra mượn"
skos:definition: "Cách diễn đạt lại trình kiểm tra mượn (borrow checker) của Rust thành chương trình Datalog: chương trình được dịch thành sự kiện (loan được tạo, region chứa loan tại một điểm CFG), rồi các luật suy ra điểm nào một mượn còn sống và điểm nào nó bị vi phạm — thay cho thuật toán lan truyền liveness thủ công của NLL."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Datalog]]"
skos:narrower: []
skos:related:
  - "[[CFG (Control Flow Graph)]]"
  - "[[Lý thuyết tập hợp]]"
  - "[[Máy trạng thái hữu hạn]]"
dateCreated: "2026-12-15T11:37:44+07:00"
dateModified: "2026-12-15T11:37:44+07:00"
inLanguage: "vi"
keywords:
  - cs
  - rust
  - borrow-checker
  - polonius
  - datalog
  - static-analysis
tags:
  - cs
  - rust
  - borrow-checker
  - polonius
  - datalog
  - static-analysis
source: "https://rust-lang.github.io/polonius/"
creativeWorkStatus: "growing"
---

# Polonius của Rust Borrow checker

## Định nghĩa cốt lõi (Definition)

Polonius là bản diễn đạt lại **trình kiểm tra mượn** của Rust bằng **các luật [[Datalog]]** thay vì thuật toán lan truyền viết tay. Ý tưởng duy nhất nhưng quyết định: đừng hỏi "biến này còn sống ở đâu" (liveness của biến), hãy hỏi "**loan này còn sống ở những điểm CFG nào**" và tính bằng **khả năng tiếp cận trên CFG**. Một lỗi mượn xảy ra khi một loan bị vô hiệu hoá tại một điểm mà nó vẫn còn sống.

Đây là ví dụ đẹp nhất trong vault về việc hình thức hoá không phải để viết paper: **bộ luật quyết định chương trình nào biên dịch được.**

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Datalog]] — Polonius là một chương trình Datalog chuyên biệt cho bài toán an toàn bộ nhớ.
* **Khái niệm hẹp hơn (Narrower):** (chưa tách: Polonius location-sensitive / location-insensitive, DatafrogOpt)
* **Khái niệm liên quan ngang hàng (Related):** [[CFG (Control Flow Graph)]], [[Lý thuyết tập hợp]], [[Máy trạng thái hữu hạn]]

## Diễn giải & Ví dụ thực tế

### Bối cảnh: ownership và NLL

Rust không có garbage collector. Thay vào đó: mỗi giá trị có **một chủ** (owner); có thể **mượn** `&T` (shared, nhiều bản) hoặc `&mut T` (unique, một bản); không được dùng giá trị khi đang bị mượn mutable. Ba quy tắc này loại bỏ use-after-free và data race **ở thời điểm biên dịch**.

* **Trước Rust 2018:** vùng mượn = vùng từ khai báo tới hết block (lexical) → quá chặt, nhiều chương trình đúng vẫn bị từ chối.
* **NLL (non-lexical lifetimes, Rust 2018, RFC 2094):** vùng mượn = **tập điểm CFG** nơi reference còn được dùng; tính bằng liveness analysis + ràng buộc region. Đây vẫn là bản chạy production hôm nay.
* **Giới hạn của NLL:** liveness lan truyền theo biến, không theo đường. Khi *cùng một biến* được dùng ở hai nhánh khác nhau của một `match`, ràng buộc region lan ngược qua nhánh còn lại → **báo lỗi giả**. Đó chính là "NLL problem case #3".

### Ví dụ kinh điển — NLL problem case #3

```rust
fn get_default<'r, K: Hash + Eq + Copy, V: Default>(
    map: &'r mut HashMap<K, V>,
    key: K,
) -> &'r mut V {
    match map.get_mut(&key) {
        Some(value) => value,
        None => {
            map.insert(key, V::default()); // cần &mut map
            map.get_mut(&key).unwrap()     // trả về &'r mut V
        }
    }
}
```

Với NLL, borrow ở nhánh `Some` được coi là sống tới cuối hàm (vì `value` được trả về), nên lời gọi `insert` ở nhánh `None` bị báo xung đột — dù hai nhánh **loại trừ nhau**. Với Polonius, chỉ các điểm **thực sự trên một đường** từ chỗ tạo loan tới chỗ dùng mới được tính là "loan còn sống"; nhánh `None` không kế thừa loan đó, nên chương trình được chấp nhận. Đây là toàn bộ giá trị của việc đổi "liveness của biến" thành "tính tiếp cận của loan".

### Sự kiện đầu vào và luật suy ra

Đầu vào (sinh từ MIR sau khi hạ cấp):

| Sự kiện | Nghĩa |
|---|---|
| `loan_issued_at(O, L, P)` | Loan L được tạo tại region O, điểm P |
| `universal_region(O)` | O là region bên ngoài (`'static`/tham số của hàm) |
| `cfg_edge(P, Q)` | Có cạnh từ P sang Q — chính là [[CFG (Control Flow Graph)]] |
| `loan_killed_at(L, P)` | Giá trị bị move/drop tại P |
| `subset_base(O1, O2, P)` | Ràng buộc O1 ⊆ O2 phát sinh tại P |
| `loan_invalidated_at(P, L)` | Hành động tại P vi phạm loan L (ghi, move, dùng khi đang mượn mut) |

Đầu ra: `origin_contains_loan_on_entry(O, L, P)`, `loan_live_at(L, P)`, `subset`, `known_contains`, `placeholder`, và cuối cùng `loan_errors_at(P, L)`.

Nguyên tắc các luật: loan sống tại P nếu có điểm Q mà `loan_issued_at(_, L, Q)` và L "chứa trong" một origin còn sống tại P, **và** không bị kill trên mọi đường giữa Q và P. Vì mọi thứ là quan hệ ba ngôi trên không gian điểm CFG, phép tính là điểm bất động nhỏ nhất trên **tập** các bộ — đúng ngữ nghĩa [[Lý thuyết tập hợp]] và [[Datalog]].

### Trạng thái và chi phí

* **Chưa bật mặc định trong rustc.** Thử nghiệm bằng `-Z polonius` trên nightly; engine nằm ở crate `polonius-engine`, dùng `datafrog` (thư viện tính điểm bất động tăng dần).
* **Vì sao chậm hơn NLL:** Datalog lan truyền theo bộ ba (origin, loan, point) thay vì theo biến, nên số sự kiện lớn hơn nhiều. Các biến thể "location-insensitive" (bỏ point khỏi một số quan hệ) và `DatafrogOpt` cố giảm chi phí, đổi lại độ chính xác.
* **Giá trị dài hạn:** biến câu hỏi "compiler có đúng không?" thành "bộ luật có đúng không?" — mỗi luật đọc được, kiểm thử được, và có thể chứng minh tính chất (đơn điệu, dừng) độc lập với cài đặt. Đây là lợi ích chung của việc viết đặc tả bằng [[Datalog]] thay vì bằng code mệnh lệnh.

### Vì sao note này là nút nối của cụm

* [[CFG (Control Flow Graph)]] — cung cấp *không gian điểm* để nói "loan còn sống ở đâu".
* [[Datalog]] — cung cấp *ngôn ngữ luật* và bảo đảm tính dừng.
* [[Lý thuyết tập hợp]] — quan hệ = tập bộ; ngữ nghĩa = điểm bất động trên dàn tập hợp.
* Liên hệ mờ hơn với [[Lý thuyết phạm trù]]: mỗi phân tích là một hàm tử từ phạm trù đường đi của CFG sang phạm trù giá trị; cùng một khuôn "đặc tả bằng luật ⇒ cài đặt bằng điểm bất động".
* [[Máy trạng thái hữu hạn]] — cùng họ "mô hình trạng thái để chặn hành vi sai", nhưng FSM chặn *chuỗi hành động nghiệp vụ*, còn borrow checker chặn *chuỗi thao tác bộ nhớ*.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn tham khảo

- [Polonius — book](https://rust-lang.github.io/polonius/)
- [rust-lang/polonius](https://github.com/rust-lang/polonius) — repo, gồm `polonius-engine`
- [RFC 2094 — non-lexical lifetimes](https://rust-lang.github.io/rfcs/2094-nll.html) — đặc biệt "Problem case #3"
- [The Rust Reference — References and borrowing](https://doc.rust-lang.org/reference/expressions.html)
- Niko Matsakis — [Baby Steps blog](https://smallcultfollowing.com/babysteps/), loạt bài về NLL và Polonius
