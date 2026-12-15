---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261215113740"
name: "Lý thuyết tập hợp"
skos:prefLabel: "Lý thuyết tập hợp"
skos:altLabel:
  - "Set Theory"
  - "Lý thuyết tập hợp tiên đề"
  - "ZFC"
skos:definition: "Nền tảng của toán học hiện đại: nghiên cứu tập hợp, quan hệ thuộc (∈) và các phép toán trên tập, với hệ tiên đề ZFC quy định tập nào được phép tồn tại; mọi đối tượng toán học — quan hệ, hàm, số — đều biểu diễn được dưới dạng tập."
skos:inScheme: "Mathematics"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Lý thuyết phạm trù]]"
  - "[[Logic toán học]]"
  - "[[Hệ thống hình thức]]"
  - "[[Datalog]]"
dateCreated: "2026-12-15T11:37:40+07:00"
dateModified: "2026-12-15T11:37:40+07:00"
inLanguage: "vi"
keywords:
  - math
  - set-theory
  - zfc
  - foundation
tags:
  - math
  - set-theory
  - zfc
  - foundation
source: "https://en.wikipedia.org/wiki/Set_theory"
creativeWorkStatus: "growing"
---

# Lý thuyết tập hợp

## Định nghĩa cốt lõi (Definition)

Tập hợp là việc gom các đối tượng (phần tử) thành một thể; quan hệ nền là **thuộc** (∈). Điều làm lý thuyết tập hợp thành *nền tảng* không phải vì nó "cơ bản" theo nghĩa dễ, mà vì **mọi đối tượng toán học đều mã hoá được thành tập**: số tự nhiên theo von Neumann (0 = ∅, n+1 = n ∪ {n}), cặp có thứ tự theo Kuratowski, hàm = tập các cặp, quan hệ = tập con của tích Descartes. Tập hợp là "hợp ngữ" của toán học: định nghĩa lại được mọi thứ khác mà không cần thêm tiên đề.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** (gốc của hệ Mathematics — không có cha)
* **Khái niệm hẹp hơn (Narrower):** (chưa tách nhánh con; xem "Khoảng trống" ở MOC)
* **Khái niệm liên quan ngang hàng (Related):** [[Lý thuyết phạm trù]], [[Logic toán học]], [[Hệ thống hình thức]], [[Datalog]]

## Diễn giải & Ví dụ thực tế

### Từ "tập hợp trực giác" tới ZFC

Cantor định nghĩa tập hợp là bất kỳ sưu tập đối tượng nào được xác định rõ. Frege nâng thành tiên đề *comprehension*: mọi vị từ P(x) xác định một tập {x | P(x)}. Bertrand Russell chỉ ra điều này tự phá huỷ: đặt R = {x | x ∉ x}. Khi đó R ∈ R ⟺ R ∉ R — không có giá trị nào thoả.

ZFC sửa bằng cách **không cho phép tạo tập từ hư không theo vị từ tuỳ ý**:

| Tiên đề | Nội dung thực dụng |
|---|---|
| Extensionality | Hai tập bằng nhau khi có cùng phần tử |
| Separation | Chỉ tách tập con **từ một tập đã có**: {x ∈ A : P(x)} |
| Replacement | Ảnh của tập qua một hàm khả định nghĩa vẫn là tập |
| Pairing / Union / Power set | Đóng kín với các phép dựng cơ bản |
| Infinity | Tồn tại tập vô hạn (dựng ℕ) |
| Foundation | Không có chuỗi ∈ giảm vô hạn — chặn nghịch lý "tập chứa chính nó" |
| Choice | Mọi họ tập khác rỗng có hàm chọn (tương đương bổ đề Zorn) |

Bài học lặp lại nhiều lần trong vault: **một hệ tiên đề quá mạnh sẽ tự mâu thuẫn; phải chọn đủ yếu để nhất quán và đủ mạnh để dựng được thứ mình cần.**

### Quan hệ = tập các bộ — cầu nối sang khoa học máy tính

Quan hệ n ngôi là tập con của tích Descartes: R ⊆ A₁ × … × Aₙ. Từ đây suy ra ngay ba điều mà kỹ sư thường coi là "quy ước":

1. **Bảng trong CSDL quan hệ** (mô hình của Codd) là **tập các bộ** ⇒ không có thứ tự hàng, không có hàng trùng. `DISTINCT` không phải "tính năng" mà là khôi phục ngữ nghĩa tập hợp sau khi một phép toán sinh multiset.
2. **RDF triple store** là một tập bộ ba (subject, predicate, object) — cùng một đối tượng toán học, khác cách đánh chỉ mục. Xem [[Đồ thị tri thức]].
3. **Vị từ trong [[Datalog]]** là *tập* các bộ giá trị mà nó đúng; ngữ nghĩa điểm bất động nhỏ nhất chỉ là phép hợp dần các tập đó cho tới khi ổn định.

### Lực lượng và các giới hạn

Cantor: |P(A)| > |A| với mọi A, nên không có "tập lớn nhất". Tập đếm được (ℕ, ℚ) so với continuum (ℝ); giả thuyết continuum độc lập với ZFC (Gödel 1940, Cohen 1963). Ý nghĩa thực hành: **có câu hỏi không trả lời được trong hệ tiên đề đã chọn, và đó không phải lỗi của người làm toán** — cùng bản chất với [[Định lý bất toàn - Godel]].

### Ví dụ trong lập trình

* **Kiểu dữ liệu = tập giá trị.** Quan hệ "kiểu con" là quan hệ bao hàm giữa các tập; kiểm tra kiểu là kiểm tra phần tử có thuộc tập hay không.
* **Rust:** mỗi *loan* sống trên một **tập điểm CFG**; borrow checker kiểm tra hai tập điểm đó có giao nhau không. Xem [[Polonius của Rust Borrow checker]].
* **SQL:** `UNION` / `INTERSECT` / `EXCEPT` là phép toán tập hợp; `NULL` phá vỡ ngữ nghĩa tập hợp (nên cần `IS NULL` thay vì `= NULL`) — một ngoại lệ *có chủ đích* của mô hình quan hệ.

### Vị trí nền tảng: ZFC, ETCS, lý thuyết kiểu

ZFC không phải lựa chọn duy nhất. **ETCS** (Lawvere) định nghĩa tập hợp bằng ngôn ngữ [[Lý thuyết phạm trù]]; **lý thuyết kiểu phụ thuộc** (Lean 4, Coq, Agda) thay ∈ bằng phán đoán `x : A`, và thay đẳng thức mệnh đề bằng đường đi (homotopy type theory). Chọn nền tảng nào là câu hỏi *kỹ thuật*: nó quyết định chứng minh hình thức viết ra trông thế nào.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn tham khảo

- [Set theory](https://en.wikipedia.org/wiki/Set_theory)
- [Zermelo–Fraenkel set theory](https://en.wikipedia.org/wiki/Zermelo%E2%80%93Fraenkel_set_theory)
- [Russell's paradox](https://en.wikipedia.org/wiki/Russell%27s_paradox)
- Stanford Encyclopedia of Philosophy — [Set Theory](https://plato.stanford.edu/entries/set-theory/)
