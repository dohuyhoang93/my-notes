---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180053"
name: "Lý thuyết kiểu (type theory)"
skos:prefLabel: "Lý thuyết kiểu (type theory)"
skos:altLabel:
  - "Type theory"
  - "Lý thuyết kiểu"
  - "Curry-Howard"
skos:definition: "Nghiên cứu hệ thống gán kiểu cho biểu thức và chương trình, trong đó kiểu đóng vai trò mệnh đề và chương trình là chứng minh (Curry–Howard); nền của ngôn ngữ lập trình và trợ lý chứng minh."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Logic toán học]]"
skos:narrower: []
skos:related:
  - "[[Logic toán học]]"
  - "[[Hệ thống hình thức]]"
  - "[[Phân tích tĩnh (static analysis)]]"
dateCreated: "2026-12-17T18:00:53+07:00"
dateModified: "2026-12-18T10:08:00+07:00"
inLanguage: "vi"
keywords:
  - type-theory
  - curry-howard
  - dependent-types
  - lambda-calculus
tags:
  - type-theory
  - curry-howard
  - dependent-types
  - lambda-calculus
source: "https://en.wikipedia.org/wiki/Type_theory"
creativeWorkStatus: "growing"
---

# Lý thuyết kiểu (type theory)

## Định nghĩa cốt lõi (Definition)

Lý thuyết kiểu nghiên cứu cách gán **kiểu** (`A : Type`) cho các hạng (term) như biến, hàm, chương trình, và các luật cho phép suy ra kiểu mới từ kiểu đã có (ví dụ: nếu `f : A → B` và `x : A` thì `f x : B`). Ở dạng nền tảng nhất — **Curry–Howard** — có một đối ngẫu chính xác: *mệnh đề* tương ứng *kiểu*, *chứng minh* tương ứng *chương trình*, *kiểm chứng kiểu* tương ứng *kiểm chứng minh*. Từ logic bậc đơn giản (`A → B`), lý thuyết kiểu mở rộng tới kiểu phụ thuộc (dependent types), nơi kiểu có thể phụ thuộc giá trị — nhờ đó viết được mệnh đề như "mảng có độ dài `n`" và chứng minh bằng chính chương trình.

## Trực giác & ẩn dụ

Hãy hình dung **một hệ thống đơn từ chống gửi nhầm**. Mỗi món hàng có một nhãn (kiểu): "táo", "cam"; một dây chuyền chỉ nhận đúng loại (hàm `f : Táo → Nước táo`). Khi bạn đưa một quả cam vào dây chuyền `f`, hệ thống từ chối ngay *trước khi chạy* — vì nhãn không khớp. Kiểm tra kiểu là kiểm tra nhãn tĩnh; chạy chương trình là thực sự ép nước.

Ẩn dụ này khớp với phần "an toàn" của kiểu, nhưng lệch ở phần sâu hơn — Curry–Howard: nhãn không chỉ là chống nhầm, *nhãn còn là một mệnh đề*, và món hàng bạn đưa vào (chương trình) chính là *bằng chứng* mệnh đề đó đúng. Ví dụ hàm `f : A → B` vừa là "cỗ máy biến `A` thành `B`" vừa là "chứng minh: từ `A` suy ra `B`". Sự lệch này là lý do trợ lý chứng minh như Lean/Coq thực chất là **ngôn ngữ lập trình có kiểu rất mạnh**: viết chương trình = viết chứng minh.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Hệ kiểu | Ý nghĩa | Ví dụ |
|---|---|---|---|
| 1. Kiểu đơn giản | `A → B`, kiểu cơ sở | mệnh đề hàm; kiểm nhãn tĩnh | `add : Nat → Nat → Nat` |
| 2. Kiểu đa hình | `∀α. α → α` | một hàm dùng cho nhiều kiểu ("táo hay cam") | `id : ∀α. α → α`; generics |
| 3. Kiểu phụ thuộc | kiểu phụ thuộc giá trị | mệnh đề nói về giá trị cụ thể | `Vec n a`, `x < y` là kiểu |
| 4. Curry–Howard | quan hệ kiểu ↔ logic | chương trình = chứng minh | `f : A → B` ⊢ `f x : B` giống modus ponens |
| 5. Công cụ | trợ lý chứng minh & ngôn ngữ | kiểm chứng minh bằng kernel | Lean 4, Coq/Rocq, Agda, Isabelle; Rust affine type |

## Ví dụ dẫn chứng (worked example)

**Ví dụ 1 — modus ponens chính là áp dụng hàm.** Trong logic: từ `A` và `A → B` suy ra `B`. Trong lý thuyết kiểu: giả sử `f : A → B` và `x : A`. Luật áp dụng (application) cho `f x : B`. Không có "bước suy luận" nào ngoài việc kiểm kiểu của `f x` — nhưng đó chính là một bước chứng minh của modus ponens. Đây là toàn bộ nội dung Curry–Howard ở mức nhỏ nhất.

**Ví dụ 2 — kiểu như ràng buộc tại biên dịch.** Trong Rust, một hàm `fn first<'a, T>(xs: &'a [T]) -> Option<&'a T>` có chữ ký nghĩa là: trả về tham chiếu sống không quá vòng đời của `xs`; trình biên dịch kiểm điều này bằng các quy tắc kiểu (borrow checker). Trong một ngôn ngữ không kiểu, cùng hàm đó có thể trả về con trỏ treo (dangling pointer) — lỗi xảy ra khi chạy. Kiểu đã loại được cả lớp lỗi **trước khi chạy**.

**Ví dụ 3 — kiểu đại diện cho bất biến.** `type NonEmpty<T> = List<T>` — nhưng kiểu thực sự khác với `List`; hàm nhận `NonEmpty` không cần kiểm `length > 0` vì chính kiểu đảm bảo. Trong Lean, một định lý `theorem add_zero (n : Nat) : n + 0 = n` là một mệnh đề về một kiểu; chương trình chứng minh là một hạng có kiểu đó; kernel kiểm từng bước. Nếu chứng minh sai, hạng không được nhận kiểu — không cần chạy thử.

## So sánh & phân biệt

| | [[Lý thuyết kiểu (type theory)]] | [[Lý thuyết tập hợp]] | [[Logic toán học]] |
|---|---|---|---|
| Đối tượng nền | Hạng (term) và kiểu; phán đoán `x : A` | Phần tử và tập; `x ∈ A` | Công thức, mô hình, chứng minh |
| "Chứng minh" là gì | Một hạng có kiểu của mệnh đề | Một công thức được suy từ tiên đề | Dãy công thức theo luật |
| Quan hệ | Kiểu là vị từ; `x : A` thay `x ∈ A` | `∈` là quan hệ nền | Cung cấp luật để kiểm |
| Dùng cho | Ngôn ngữ lập trình, trợ lý chứng minh | Nền toán học, định nghĩa tập | Ngành nghiên cứu suy luận hợp lệ |

Đừng lẫn **kiểu tĩnh trong lập trình thông thường** (`int`, `String`) với toàn bộ lý thuyết kiểu: mọi ngôn ngữ có kiểu đều dùng một phần của nó, nhưng chỉ Curry–Howard mới nói "kiểu = mệnh đề". Cũng đừng nhầm **type theory** với **kiểu dữ liệu** (data structure) hay **typedef**.

## Ứng dụng trong vault & thực tế

- **Nền của kiểm chứng:** [[Logic toán học]] và [[Hệ thống hình thức]] là cầu nối: một chứng minh hình thức là một hạng kiểu mệnh đề. [[Chứng minh phân cấp]] mô tả chứng minh thành cây bước — trong Lean/Coq, cây này là chương trình.
- **Ngôn ngữ lập trình thực:** TypeScript/Java/C# (kiểu đơn giản + generic), Haskell/OCaml (HM inference, [[Phân tích tĩnh (static analysis)]]), Rust (affine/borrow), Lean/Coq/Agda (kiểu phụ thuộc).
- **Phân tích tĩnh:** kiểm chứng kiểu là một dạng phân tích tĩnh; [[Abstract interpretation]] và [[Lý thuyết dàn (lattice)]] cung cấp khung lý thuyết cho các phân tích khác chạy cùng chương trình.
- **Trong vault:** [[Số học Peano]] xuất hiện trực tiếp như kiểu `Nat` (đệ quy `Zero | Succ`), nối với [[Định lý bất toàn - Godel]]: hệ kiểu mạnh cũng không thoát giới hạn của hệ hình thức.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nghĩ kiểu làm chương trình chạy nhanh hơn.** Kiểu chủ yếu loại lỗi (safety) và làm rõ ý định; đôi khi giúp tối ưu nhưng không phải mục đích.
- **Lẫn "compile được" với "đúng ý định".** `x : Nat` không ngăn bạn cộng nhầm hai đại lượng; muốn chứng minh đúng đặc tả cần kiểu phụ thuộc hoặc chứng minh hình thức.
- **Nghĩ kiểu phụ thuộc chỉ để làm toán.** Trong công nghiệp, chúng dùng để đặc tả bất biến (mảng có độ dài, trạng thái giao thức) và sinh kiểm chứng; kiểm tra kiểu vẫn là kiểm điều kiện đủ, không phải điều kiện cần hoàn hảo.
- **Nhầm Curry–Howard với "chứng minh tự động".** Curry–Howard nói *chương trình kiểu đúng* là *chứng minh*; nó không nói máy tự tìm ra chương trình. Việc tìm chứng minh vẫn khó (và nói chung không quyết định được).

Câu hỏi tự kiểm: (1) Kiểu `A → B` trong code của bạn tương ứng mệnh đề gì? (2) Bất biến nào của dữ liệu bạn đang kiểm lúc chạy mà có thể đẩy lên kiểu để máy kiểm lúc biên dịch? (3) Nếu chương trình là chứng minh, bạn đang chứng minh mệnh đề nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Logic toán học]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Logic toán học]], [[Hệ thống hình thức]], [[Phân tích tĩnh (static analysis)]]

## Liên kết trong vault

- [[Logic toán học]]
- [[Hệ thống hình thức]]
- [[Phân tích tĩnh (static analysis)]]
- [[Lý thuyết dàn (lattice)]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Type_theory>
- [Curry–Howard correspondence](https://en.wikipedia.org/wiki/Curry%E2%80%93Howard_correspondence)
- [Dependent type](https://en.wikipedia.org/wiki/Dependent_type)
- [Lean (proof assistant)](https://en.wikipedia.org/wiki/Lean_(proof_assistant))
- **Liên kết trong vault:** [[Logic toán học]]
- **Liên kết trong vault:** [[Hệ thống hình thức]]
