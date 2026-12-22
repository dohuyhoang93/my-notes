---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180052"
name: "Abstract interpretation"
skos:prefLabel: "Abstract interpretation"
skos:altLabel:
  - "Diễn giải trừu tượng"
skos:definition: "Khung lý thuyết của Cousot và Cousot (1977) để xấp xỉ ngữ nghĩa chương trình một cách an toàn: ánh xạ ngữ nghĩa cụ thể sang miền trừu tượng (dàn) và tính điểm bất động."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Phân tích tĩnh (static analysis)]]"
skos:narrower: []
skos:related:
  - "[[Phân tích tĩnh (static analysis)]]"
  - "[[Lý thuyết dàn (lattice)]]"
  - "[[CFG (Control Flow Graph)]]"
  - "[[Abstraction]]"
  - "[[Problem Solving]]"
  - "[[Thang trùu tính Hayakawa]]"
  - "[[Đồ thị khai báo và đồ thị đột sinh]]"
  - "[[Cầu Kandinsky-Cousot]]"
dateCreated: "2026-12-17T18:00:52+07:00"
dateModified: "2026-12-22T15:55:00+07:00"
inLanguage: "vi"
keywords:
  - abstract-interpretation
  - soundness
  - domain-theory
  - static-analysis
tags:
  - abstract-interpretation
  - soundness
  - domain-theory
  - static-analysis
source: "https://en.wikipedia.org/wiki/Abstract_interpretation"
creativeWorkStatus: "growing"
---

# Abstract interpretation

## Định nghĩa cốt lõi (Definition)

**Abstract interpretation** là khung lý thuyết do Patrick Cousot và Radhia Cousot đưa ra năm 1977 để **xấp xỉ ngữ nghĩa chương trình một cách an toàn**: thay vì tính chính xác tập trạng thái cụ thể (thường vô hạn hoặc quá lớn), ta ánh xạ nó sang một **miền trừu tượng** `A` — một [[Lý thuyết dàn (lattice)|dàn]] — qua cặp ánh xạ `α: C → A` (trừu tượng hoá) và `γ: A → C` (cụ thể hoá) thoả `α(S) ≤ a ⟺ S ⊆ γ(a)`, tức một **Galois connection**. Trên miền trừu tượng, mỗi lệnh trở thành hàm chuyển `f#` đơn điệu; lặp từ `⊥` tới điểm bất động cho ta một bất biến **bao phủ mọi trạng thái cụ thể có thể xảy ra** tại mỗi điểm chương trình. Tính chất quyết định là **soundness**: nếu phân tích nói "biến `x` luôn dương" thì mọi lần chạy thật đều có `x > 0`; cái giá là **imprecision** — phân tích có thể khẳng định điều rộng hơn sự thật và sinh báo động giả. Nói ngắn: đây là **tính đúng đắn bảo đảm bằng toán học, còn độ chính xác đến từ miền trừu tượng và ngân sách tính toán**.

## Trực giác & ẩn dụ

Ẩn dụ **bản đồ quận thay vì số nhà**: bạn không cần biết căn hộ nằm ở số 172 phố nào, chỉ cần bản đồ ghi "căn hộ nằm trong quận 1". Bản đồ này **sound**: mọi căn hộ thật đều nằm trong quận được ghi; nếu bản đồ ghi "quận 1" thì câu "nhà tôi ở quận 1" chắc chắn đúng. Nhưng nó **không chính xác**: hai căn khác phường cùng ghi "quận 1", và câu "nhà tôi ở số 172" thì bản đồ không trả lời được. Với chương trình, "quận" là miền trừu tượng (khoảng `[0, 10]`, tập `{+, −, 0}`, ma trận chênh lệch), còn "số nhà" là tập trạng thái cụ thể.

Ẩn dụ khớp ở chỗ **bao phủ có chủ đích**: ta bỏ thông tin để bài toán vô hạn thành hữu hạn, và bỏ theo hướng "chỉ rộng ra, không bao giờ hẹp hơn sự thật". Nó lệch ở ba điểm. Thứ nhất, bản đồ là tĩnh; miền trừu tượng phải **đóng dưới phép join** và có hàm chuyển đơn điệu, nếu không phép lặp có thể dao động hoặc đi sai. Thứ hai, bản đồ quận hữu hạn tự nhiên; nhiều miền trừu tượng (khoảng trên số nguyên) có chuỗi tăng vô hạn chiều dài nên cần **widening** để bảo đảm dừng. Thứ ba, abstract interpretation không chỉ "làm mờ dữ liệu": nó là một phép trừu tượng hoá phải chứng minh tương thích với ngữ nghĩa (tính đơn điệu và điều kiện `f(γ(a)) ⊆ γ(f#(a))`), nếu không thì kết quả chỉ là ước đoán.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| 1. Ngữ nghĩa cụ thể | Tập trạng thái `C`, quan hệ chuyển `→`, collecting semantics | Mỗi điểm CFG: tập các store có thể tới |
| 2. Trừu tượng hoá | Galois connection `α ⊣ γ`; `S ⊆ γ(α(S))` | `α({1, 2, 3}) = [1, 3]` |
| 3. Miền trừu tượng | Dàn giá trị: khoảng, sign, congruence, octagon, polyhedra | `[0, 10]`; `x − y ∈ [−1, 1]` |
| 4. Thuật toán | Hàm chuyển `f#` đơn điệu; lặp Kleene; widening `∇`, narrowing `Δ` | `[0, 1] ∇ [0, 2] = [0, +∞)` |
| 5. Hiện thực | Analyzer tĩnh cho mã nhúng; thư viện abstract domain | Astrée, Polyspace; phân tích giá trị trong compiler |

Đi từ tầng 5 lên tầng 1 là câu hỏi **"kết quả analyzer dựa trên giả định gì?"** — mỗi miền trừu tượng là một tập giả định (bỏ tương quan giữa biến, bỏ quan hệ phi tuyến). Đi từ tầng 1 xuống tầng 5 là câu hỏi **"để chứng minh không có lỗi tràn số, cần bao nhiêu tương quan?"**; câu trả lời là chọn miền sao cho chi phí tính toán thấp hơn lợi ích chứng minh. Lý thuyết đẹp của tầng 2 chỉ có giá trị khi tầng 4 **dừng được** — điều mà widening bảo đảm.

## Ví dụ dẫn chứng (worked example)

Xét đoạn mã C (tự chế để minh hoạ):

```c
int x = 0;
while (x < 10) {
    x = x + 1;
}
int y = 100 / x;
```

Dùng miền **khoảng** trên số nguyên, trạng thái tại đầu vòng lặp là `x ∈ [lo, hi]`. Hàm chuyển của thân: `x ↦ x + 1`; điều kiện `x < 10` lọc miền thành `[lo, min(hi, 9)]`; ở đầu vòng lặp lấy join với nhánh vào `x = 0`:

| Vòng lặp | Đầu vòng lặp | Sau lọc `x < 10` | Sau `x + 1` | Join với `x = 0` |
|---|---|---|---|---|
| 1 | `[0, 0]` | `[0, 0]` | `[1, 1]` | `[0, 1]` |
| 2 | `[0, 1]` | `[0, 1]` | `[1, 2]` | `[0, 2]` |
| … | … | … | … | … |
| 10 | `[0, 9]` | `[0, 9]` | `[1, 10]` | `[0, 10]` |
| 11 | `[0, 10]` | `[0, 9]` | `[1, 10]` | `[0, 10]` (ổn định) |

Điểm bất động: `x ∈ [0, 10]` ở đầu vòng lặp. Ra khỏi vòng, điều kiện phủ định `x ≥ 10` giao với `[0, 10]` cho **`x ∈ [10, 10]`** — nên phép chia `100 / x` **chắc chắn không chia cho 0**. Kết luận này đúng cho mọi đầu vào vì phân tích đã phủ toàn bộ không gian trạng thái, dù ta không chạy chương trình lần nào.

Đổi hằng số thành `1_000_000`: lặp khoảng ngây thơ cần khoảng một triệu bước — đúng nhưng không dùng được. **Widening** ở đầu vòng phát hiện cận trên tăng liên tục và nhảy thẳng `[0, 2] ∇ [0, 3] = [0, +∞)`; sau đó điều kiện `x < 1_000_000` thu miền về `[0, 999_999]`, thân cho `[1, 1_000_000]`, join với `[0, 0]` cho `[0, 1_000_000]`, ổn định sau vài bước. Kết quả vẫn sound (chứa mọi giá trị thật) nhưng kém chính xác hơn; **narrowing** có thể thu hẹp thêm nếu cần. Đây là đánh đổi trung tâm: dừng nhanh bằng cách phóng to, rồi thử thu lại.

## So sánh & phân biệt

| Tiêu chí | Abstract interpretation | Kiểm thử động (testing, fuzzing) | Model checking | Kiểm tra kiểu |
|---|---|---|---|---|
| Phủ gì | Mọi đường thi hành qua xấp xỉ | Một tập hữu hạn đầu vào | Mọi trạng thái của mô hình hữu hạn | Mọi chương trình bằng luật cú pháp |
| Bảo đảm | Sound: không bỏ sót lỗi (nếu ánh xạ đúng) | Không bảo đảm đầy đủ; có thể bỏ sót | Chính xác trên mô hình; vấp bùng nổ trạng thái | Sound cho tính chất kiểu; thô, rẻ |
| Cái giá | Có thể báo nhầm (imprecise) | Chi phí mẫu; phủ không đầy đủ | Cần mô hình hoá và không gian hữu hạn | Không bắt lỗi ngoài hệ thống kiểu |
| Khi nào dùng | Lỗi bộ nhớ, tràn số, giao thức nhúng | Tìm lỗi nhanh, kiểm hồi quy | Giao thức, thuật toán đồng thời | Ngăn chương trình sai "cú pháp" ngay từ đầu |

Hai hiểu lầm phổ biến. **"Kết quả analyzer là con số chính xác"** — không, nó là *bất biến bao phủ*: `x ∈ [0, 10]` nghĩa là mọi lần chạy có `x` trong khoảng đó, không phải `x` luôn bằng 5. **"Sound nghĩa là không bao giờ sai"** — sound chỉ nói không bỏ sót ca thật khi phân tích trả lời "an toàn"; nó không cấm báo "có thể lỗi" cho chương trình thực ra đúng. Ngược lại, một analyzer *không sound* có thể im lặng khi có lỗi — đó mới là thứ nguy hiểm trong hệ an toàn cao. Còn **"miền càng mạnh càng tốt"** là sai: polyhedra diễn đạt được bất biến tuyến tính phức tạp nhưng chi phí có thể bùng nổ; octagon rẻ hơn với ít tương quan hơn.

## Ứng dụng trong vault & thực tế

- **Phân tích tĩnh & compiler:** [[Phân tích tĩnh (static analysis)]] dùng abstract interpretation cho phân tích giá trị (value-range), hằng số, nullness; compiler tối ưu dựa trên các bất biến đó. [[CFG (Control Flow Graph)]] là khung để gắn miền trừu tượng vào từng điểm chương trình; [[Lý thuyết dàn (lattice)]] cung cấp cấu trúc và định lý điểm bất động (Knaster–Tarski) bảo đảm phép lặp hội tụ.
- **Công cụ an toàn cao:** Astrée là ví dụ kinh điển — phân tích mã C nhúng theo miền trừu tượng để chứng minh không có lỗi runtime; Polyspace công nghiệp hoá cùng ý tưởng. Trong compiler hiện đại, phân tích khoảng và lan truyền hằng số dùng biến thể rẻ hơn của cùng khung.
- **Quan hệ với Datalog/Polonius:** [[Datalog]] tính điểm bất động nhỏ nhất trên dàn tập sự kiện — cùng khuôn "hàm đơn điệu + lặp từ `⊥`" nhưng miền trừu tượng là chính các quan hệ; [[Polonius của Rust Borrow checker]] dùng khuôn đó để xấp xỉ vùng sống của loan trên CFG.
- **Vì sao đáng học trong vault:** đây là cây cầu giữa [[Lý thuyết dàn (lattice)|lý thuyết dàn]] trừu tượng và kỹ thuật đảm bảo chất lượng phần mềm thực dụng; đọc abstract interpretation là cách thấy một định lý toán học trở thành một analyzer chạy được.
- **Cầu nối với [[Problem Solving]] và [[Abstraction]]:** abstract interpretation là phiên bản **hình thức hóa toán học** của việc "bỏ chi tiết một cách có kiểm soát" mà problem solving làm trực giác — thang trùu tính ([[Thang trùu tính Hayakawa]]) cho biết *có những tầng nào*, còn cặp ánh xạ α/γ và tính sound cho biết *bỏ chi tiết thế nào là an toàn* (chỉ rộng ra, không hẹp hơn sự thật). Giá phải trả cũng được hình thức hóa: imprecision = báo động giả, đúng như abstraction sai trong giải vấn đề dẫn người đi lạc.
- **Đọc tiếp:** [[MOC - Nền tảng hình thức và Phân tích chương trình]] gom các note nền tảng và phân tích chương trình liên quan.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm soundness với completeness.** Sound = không bỏ sót lỗi; complete = không báo nhầm. Không thể có cả hai một cách hiệu quả (bất định của Rice); analyzer thực tế chọn sound + chấp nhận báo nhầm, hoặc bỏ sound để giảm nhiễu (lint).
- **Quên kiểm điều kiện tương thích.** Phải chứng minh `f#` đơn điệu và `f(γ(a)) ⊆ γ(f#(a))`; nếu chỉ "lấy khoảng rồi cộng" mà không kiểm, kết quả có thể hẹp hơn thực tế và mất tính sound.
- **Dùng phép lặp không widening trên miền có chiều cao vô hạn.** Dàn khoảng không hữu hạn (cận trên có thể tăng mãi) nên vòng lặp không dừng; widening hoặc giới hạn bước lặp là bắt buộc, và nó ảnh hưởng trực tiếp tới độ chính xác.
- **Nghĩ "kết quả âm tính" là bằng chứng duy nhất.** Analyzer có thể trả "không xác định" hoặc hết thời gian; im lặng không đồng nghĩa chứng minh an toàn nếu công cụ không sound hoàn toàn.

Câu hỏi tự kiểm: (1) Miền trừu tượng tôi đang dùng có phải dàn không, `α` và `γ` là gì, và tính sound được chứng minh ở đâu? (2) Hàm chuyển có đơn điệu không, tôi lặp từ `⊥` hay từ trạng thái khác, và widening có làm mất độ chính xác cần thiết không? (3) Kết quả trả về là bất biến "mọi lần chạy" hay chỉ là ước đoán trên một tập mẫu?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Phân tích tĩnh (static analysis)]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Phân tích tĩnh (static analysis)]], [[Lý thuyết dàn (lattice)]], [[CFG (Control Flow Graph)]]

## Liên kết trong vault

- [[Phân tích tĩnh (static analysis)]]
- [[CFG (Control Flow Graph)]]
- [[Polonius của Rust Borrow checker]]
- [[Lý thuyết dàn (lattice)]]
- [[Datalog]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Abstract_interpretation>
- **Cousot & Cousot (1977):** [Abstract interpretation: a unified lattice model for static analysis of programs by construction or approximation of fixpoints](https://doi.org/10.1145/512950.512973) — POPL '77, tr. 238–252.
- [Galois connection](https://en.wikipedia.org/wiki/Galois_connection)
- [Interval arithmetic](https://en.wikipedia.org/wiki/Interval_arithmetic)
- [Knaster–Tarski theorem](https://en.wikipedia.org/wiki/Knaster%E2%80%93Tarski_theorem)
- **Liên kết trong vault:** [[CFG (Control Flow Graph)]], [[Polonius của Rust Borrow checker]], [[Lý thuyết dàn (lattice)]], [[Phân tích tĩnh (static analysis)]]
