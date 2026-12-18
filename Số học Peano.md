---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209140005"
name: "Số học Peano"
skos:prefLabel: "Số học Peano"
skos:altLabel:
  - "Peano Axioms"
  - "Tiên đề Peano"
skos:definition: "Hệ tiên đề do Giuseppe Peano (1889) mô tả số tự nhiên bằng năm tiên đề: tồn tại số 0; mỗi số có đúng một số kế tiếp; 0 không là số kế tiếp của số nào; hàm kế tiếp là đơn ánh; và nguyên lý quy nạp."
skos:inScheme: "Mathematics"
skos:broader:
  - "[[Hệ tiên đề hình thức]]"
skos:narrower: []
skos:related:
  - "[[Định lý bất toàn - Godel]]"
dateCreated: "2026-12-09T14:00:05+07:00"
dateModified: "2026-12-18T10:03:00+07:00"
inLanguage: "vi"
keywords:
  - math
  - arithmetic
  - peano
tags:
  - math
  - arithmetic
  - peano
creativeWorkStatus: "growing"
---

# Số học Peano

## Định nghĩa cốt lõi (Definition)

Số học Peano (PA) là hệ tiên đề bậc một mô tả số tự nhiên bằng hai khái niệm nguyên thuỷ: **số 0** và **hàm kế tiếp** `S(n)`. Năm tiên đề nói rằng: `0` là số tự nhiên; `S(n)` là số tự nhiên; `0` không nằm trong ảnh của `S`; `S` là đơn ánh (`S(m) = S(n) ⇒ m = n`); và **quy nạp** — nếu `0` có tính chất `P` và `P(n) ⇒ P(S(n))` thì mọi số tự nhiên đều có `P`. Từ đó người ta *định nghĩa* phép cộng và phép nhân bằng đệ quy. Đây là hệ đủ mạnh để mã hoá số học, thuật toán và cả chính chứng minh — nên cũng là nơi [[Định lý bất toàn - Godel]] giáng đòn nặng nhất.

## Trực giác & ẩn dụ

Hãy nghĩ tới **domino vô hạn xếp thành hàng**. Tiên đề "tồn tại số 0" là quân domino đầu tiên. "Mỗi số có số kế tiếp" là quân sau của mỗi quân đều có quân tiếp. "0 không là số kế tiếp" nói không có vòng quay ngược về gốc. "S đơn ánh" nói hai quân khác nhau không cùng một quân kế tiếp (không có chỗ hai nhánh nhập lại). Và "quy nạp" chính là câu: **nếu quân đầu đổ và mỗi quân đổ làm quân sau đổ thì cả hàng đổ**.

Ẩn dụ này khớp đến mức gần như là định nghĩa: nó giải thích vì sao quy nạp là công cụ chứng minh chứ không phải một tiên đề "phụ". Nhưng nó lệch ở chỗ: trong toán học, hàng domino không có "hạt bụi" hay "quân ngoài hàng"; còn PA bậc một không ghim được duy nhất hàng chuẩn — nó cho phép các **mô hình không chuẩn** có thêm những "quân" đứng sau vô hạn quân chuẩn. Đó là lý do "số tự nhiên" trong PA rộng hơn trực giác đếm ngón tay.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Ý nghĩa | Ví dụ |
|---|---|---|
| 1. Tiên đề | 5 tiên đề về 0, S, quy nạp | `S(m) = S(n) ⇒ m = n` |
| 2. Định nghĩa đệ quy | Dựng phép cộng, nhân từ `S` | `0 + n = n`; `S(m) + n = S(m + n)` |
| 3. Số học cơ bản | Chứng minh tính chất, bất đẳng thức, chia dư | `1 + 1 = 2`, `a + b = b + a` |
| 4. Mã hoá Gödel | Mã số cho ký hiệu, công thức, chứng minh | câu "không có chứng minh nào của 0 = 1" |
| 5. Thực hành máy | Kiểu dữ liệu đệ quy, chứng minh bằng `induction`, trợ lý Lean/Coq | `Nat.rec`, `induction n with ...` |

## Ví dụ dẫn chứng (worked example)

**Đề bài:** với định nghĩa `0 + n = n` và `S(m) + n = S(m + n)`, chứng minh `1 + 1 = 2` với `1 = S(0)`, `2 = S(S(0))`.

1. `S(0) + S(0)` — cần tính vế trái.
2. Áp định nghĩa cộng ở dạng đệ quy trên đối số thứ nhất: `S(0) + S(0) = S(0 + S(0))`.
3. Áp định nghĩa cơ sở `0 + n = n`: `0 + S(0) = S(0)`.
4. Thay vào: `S(0) + S(0) = S(S(0))`, tức `1 + 1 = 2`. ∎

**Đề bài 2 (dùng quy nạp):** chứng minh `n + 0 = n`. Cơ sở `n = 0`: `0 + 0 = 0` theo định nghĩa. Bước quy nạp: giả sử `n + 0 = n`; cần `S(n) + 0 = S(n)`. Theo định nghĩa, `S(n) + 0 = S(n + 0) = S(n)` (dùng giả thiết quy nạp). Vậy mọi `n` có `n + 0 = n`.

Hai ví dụ cho thấy đặc trưng của PA: mọi thứ bắt đầu từ **rất ít khái niệm** và lớn lên bằng **đệ quy + quy nạp**. Cũng chính vì PA mã hoá được chuỗi ký hiệu và dãy chứng minh nên nó "nói được về chính nó" — điều kiện để định lý bất toàn thứ nhất áp dụng.

## So sánh & phân biệt

| Hệ | Mạnh yếu | Điểm khác PA | Hệ quả |
|---|---|---|---|
| [[Số học Peano|PA]] (bậc một) | Đủ mạnh cho số học; có quy nạp | Chuẩn so sánh | Có mô hình không chuẩn; bất toàn nếu nhất quán |
| Số học Robinson (`Q`) | Rất yếu: không có lược đồ quy nạp, chỉ vài tiên đề về `+`, `·` | Yếu hơn PA | Vẫn đủ để định lý bất toàn áp dụng — chứng tỏ giới hạn không phải lỗi của quy nạp |
| Số học bậc hai | Lượng hoá được trên *tập* số | Mạnh hơn PA | Phân loại được mô hình chuẩn duy nhất (categorical) nhưng không có hệ chứng minh đầy đủ hữu hiệu |
| [[Lý thuyết tập hợp|ZFC]] | Dựng được ℕ và nhiều hơn | PA nằm trong ZFC | PA nhất quán *nếu* ZFC nhất quán — không ai chứng minh được điều này trong chính hệ |

Đừng lẫn **tiên đề Peano** với **định nghĩa von Neumann của số tự nhiên trong [[Lý thuyết tập hợp]]** (`0 = ∅`, `n + 1 = n ∪ {n}`): cùng thoả các tiên đề Peano, nhưng khác bản thể — một bên là số nguyên thuỷ, một bên là tập hợp. Đây là ví dụ đẹp cho câu "mô hình khác nhau, lý thuyết một".

## Ứng dụng trong vault & thực tế

- **Nền của giới hạn:** [[Định lý bất toàn - Godel]] phát biểu cho PA (và mọi hệ mở rộng đủ mạnh, nhất quán, hữu hiệu).
- **Kiểm chứng chương trình:** chứng minh thuộc tính đệ quy (ví dụ `reverse (reverse xs) = xs`) dùng đúng cấu trúc quy nạp; trong Lean/Coq, kiểu đệ quy như `Nat` là PA được hiện thực hoá.
- **Lập trình hàm và kiểu:** `data Nat = Zero | Succ Nat` trong Haskell/Agda là bản dịch trực tiếp của `0` và `S`; [[Lý thuyết kiểu (type theory)]] dùng chính cấu trúc này cho chứng minh quy nạp.
- **Mã hoá trong lý thuyết:** Gödel đánh số các công thức bằng số tự nhiên (mã hoá Gödel) — PA nói về số, nhưng nhờ mã hoá mà nói được về công thức và chứng minh.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nghĩ quy nạp chỉ là "cách chứng minh".** Trong PA, quy nạp là một *lược đồ tiên đề* (một tiên đề cho mỗi tính chất `P`); bỏ nó ra thì hệ yếu đi rất nhiều.
- **Nhầm `n + 1 = S(n)` với tiên đề.** Đó là định nghĩa/quy ước trên nền tiên đề `S`; còn `1 + 1 = 2` phải suy ra được từ định nghĩa phép cộng.
- **Nghĩ PA chứng minh được "PA nhất quán".** Định lý thứ hai của Gödel nói điều ngược lại (nếu PA nhất quán).
- **Nghĩ "số tự nhiên" là duy nhất theo tiên đề.** Chỉ số học bậc hai mới phân loại được mô hình chuẩn; PA bậc một có mô hình không chuẩn.

Câu hỏi tự kiểm: (1) Vì sao chỉ cần `0` và `S` là dựng được `+` và `·`? (2) Quy nạp khác "kiểm vài trường hợp" ở điểm nào? (3) Vì sao số học Robinson yếu hơn PA nhưng vẫn bị định lý bất toàn "bắt"?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)
* **Khái niệm rộng hơn (Broader):** [[Hệ tiên đề hình thức]]
* **Khái niệm hẹp hơn (Narrower):**
* **Khái niệm liên quan ngang hàng (Related):** [[Định lý bất toàn - Godel]]

## Các tài liệu nhắc đến khái niệm này
```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- [Peano axioms](https://en.wikipedia.org/wiki/Peano_axioms)
- [Robinson arithmetic](https://en.wikipedia.org/wiki/Robinson_arithmetic)
- [Gödel numbering](https://en.wikipedia.org/wiki/G%C3%B6del_numbering)
- [Natural number](https://en.wikipedia.org/wiki/Natural_number)
