---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261215113741"
name: "Lý thuyết phạm trù"
skos:prefLabel: "Lý thuyết phạm trù"
skos:altLabel:
  - "Category Theory"
  - "Phạm trù học"
skos:definition: "Ngành toán học nghiên cứu cấu trúc qua vật (object) và cấu xạ (morphism) giữa chúng, cùng phép hợp thành kết hợp và cấu xạ đồng nhất; nhờ bỏ qua cấu trúc bên trong vật, cùng một định lý dùng được cho tập hợp, không gian tô-pô, kiểu trong ngôn ngữ lập trình và lược đồ cơ sở dữ liệu."
skos:inScheme: "Mathematics"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Lý thuyết tập hợp]]"
  - "[[CFG (Control Flow Graph)]]"
  - "[[Datalog]]"
  - "[[Logic toán học]]"
dateCreated: "2026-12-15T11:37:41+07:00"
dateModified: "2026-12-15T11:37:41+07:00"
inLanguage: "vi"
keywords:
  - math
  - category-theory
  - functor
  - monad
tags:
  - math
  - category-theory
  - functor
  - monad
source: "https://en.wikipedia.org/wiki/Category_theory"
creativeWorkStatus: "growing"
---

# Lý thuyết phạm trù

## Định nghĩa cốt lõi (Definition)

Một **phạm trù** C gồm: một lớp vật ob(C); với mỗi cặp vật A, B một tập cấu xạ C(A, B); với mỗi vật A một cấu xạ đồng nhất id_A : A → A; và phép hợp thành ∘ kết hợp, có đơn vị. Điểm cốt lõi không nằm ở định nghĩa mà ở **kỷ luật nhìn**: không được nhìn vào bên trong vật, chỉ được nhìn cấu xạ đi vào và đi ra. Nhờ vậy cùng một định lý đúng cho tập hợp, nhóm, không gian tô-pô, kiểu trong ngôn ngữ lập trình và lược đồ cơ sở dữ liệu.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** (gốc của hệ Mathematics — không có cha)
* **Khái niệm hẹp hơn (Narrower):** (chưa tách nhánh con: hàm tử, monad, đối phổ dụng)
* **Khái niệm liên quan ngang hàng (Related):** [[Lý thuyết tập hợp]], [[CFG (Control Flow Graph)|CFG]], [[Datalog]], [[Logic toán học]]

## Diễn giải & Ví dụ thực tế

### Bậc thang trừu tượng

| Khái niệm | Định nghĩa ngắn | Ví dụ |
|---|---|---|
| Phạm trù | Vật + cấu xạ + hợp thành + id | **Set**: vật = tập, cấu xạ = hàm |
| Hàm tử (functor) | Ánh xạ giữa hai phạm trù, giữ hợp thành và id | `Vec`, `Option`, `map` trong Rust/Haskell; ánh xạ lược đồ CSDL |
| Biến đổi tự nhiên | "Hàm giữa các hàm tử", vuông giao hoán | `collect()` biến `Vec<Option<T>>` ↔ `Option<Vec<T>>` theo quy luật |
| Đối phổ dụng | Định nghĩa vật bằng quan hệ với mọi vật khác, sai khác tới đẳng cấu | tích Descartes, pullback, tập thương |
| Monad | Triple (T, η, μ) đóng gói hiệu ứng và cách nối chúng | `Promise.then`, `Result`/`?` trong Rust, `IO` trong Haskell |

**Đẳng cấu Yoneda** phát biểu: một vật được xác định hoàn toàn bởi quan hệ của nó với mọi vật khác. Đây là bản thể luận *quan hệ* — trùng với triết lý của đồ thị tri thức và bản thể học: một thực thể không có "bản chất bên trong", nó là tập hợp các quan hệ mà ta khai báo.

### Ba cầu nối trong vault

**1 → [[Lý thuyết tập hợp]].** `Set` chính là phạm trù của tập hợp và hàm. ETCS (Lawvere) đảo chiều nền tảng: định nghĩa *tập hợp* bằng ngôn ngữ phạm trù — "phần tử của A" trở thành cấu xạ 1 → A (với 1 là vật đầu cuối). Nói cách khác, lý thuyết phạm trù **tổng quát hoá** lý thuyết tập hợp: hom-set thay cho tập phần tử, cấu xạ thay cho hàm.

**2 → [[CFG (Control Flow Graph)|CFG]].** Mọi đồ thị có hướng G sinh ra **phạm trù tự do** F(G): vật = đỉnh, cấu xạ = đường đi hữu hạn, hợp thành = nối đường, id = đường rỗng. Vì thế các bài toán "theo đường" trên CFG — tiếp cận được, dominator, vòng lặp — chính là bài toán trên phạm trù tự do này; và mỗi phân tích chương trình là một **hàm tử** từ phạm trù đường đi sang phạm trù giá trị trừu tượng. Đây là lý do hình thức của câu "cùng một khung phân tích dùng lại cho nhiều bài toán".

**3 → [[Datalog]].** Ngữ nghĩa của Datalog là điểm bất động nhỏ nhất, xây trên **dàn** (lattice) các tập sự kiện với trật tự bao hàm và hàm hệ quả đơn điệu — chính là ngôn ngữ của lý thuyết trật tự/phạm trù (định lý Knaster–Tarski). Ở tầng ứng dụng, **categorical databases** (Spivak, Schultz & Wisnesky) mô hình hoá lược đồ như một phạm trù và phép di trú dữ liệu như hàm tử — cùng ý tưởng "đổi lược đồ = áp hàm tử" thay vì viết tay từng câu SQL.

### Vì sao kỹ sư nên biết (và khi nào không nên)

* **Hợp thành là đơn vị thiết kế.** Middleware, pipeline, decorator, `and_then` — tất cả là bài toán "hợp thành có kết hợp và có đơn vị", tức bài toán phạm trù. Monad là lý do `Promise.then` "dính" được mà không cần biến tạm.
* **Đối phổ dụng chấm dứt tranh luận cú pháp.** Khi hai thiết kế thoả cùng một đối phổ dụng, chúng *đẳng cấu* — khác biệt chỉ là tên gọi. Dùng điều này để cắt các cuộc tranh luận "API nào đẹp hơn".
* **Ngôn ngữ nền của công cụ kiểm chứng.** Lean 4, Coq, Agda dùng lý thuyết kiểu phụ thuộc, có nguồn gốc trực tiếp từ lý thuyết phạm trù; hiểu phạm trù giúp đọc tài liệu về chúng mà không bị "thuật ngữ hoá".
* **Cảnh báo:** mức trừu tượng cao rất dễ thành trang trí. Tiêu chí sử dụng: nếu ký hiệu phạm trù **giảm** số định nghĩa phải viết hoặc chỉ ra hai thứ là một, hãy dùng; nếu chỉ làm câu văn khó hơn, bỏ.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn tham khảo

- [Category theory](https://en.wikipedia.org/wiki/Category_theory)
- [Monad (category theory)](https://en.wikipedia.org/wiki/Monad_(category_theory))
- [Yoneda lemma](https://en.wikipedia.org/wiki/Yoneda_lemma)
- nLab — [category theory](https://ncatlab.org/nlab/show/category+theory)
