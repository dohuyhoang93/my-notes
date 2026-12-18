---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180050"
name: "Lý thuyết dàn (lattice)"
skos:prefLabel: "Lý thuyết dàn (lattice)"
skos:altLabel:
  - "Lattice theory"
  - "Dàn"
  - "Lý thuyết trật tự"
skos:definition: "Nhánh lý thuyết trật tự nghiên cứu các tập được sắp bộ phận trong đó mọi cặp phần tử có supremum (join) và infimum (meet); là nền của ngữ nghĩa điểm bất động."
skos:inScheme: "Mathematics"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Lý thuyết tập hợp]]"
  - "[[Abstract interpretation]]"
  - "[[Datalog]]"
  - "[[Lý thuyết phạm trù]]"
dateCreated: "2026-12-17T18:00:50+07:00"
dateModified: "2026-12-18T10:07:00+07:00"
inLanguage: "vi"
keywords:
  - lattice
  - order-theory
  - fixed-point
  - domain-theory
tags:
  - lattice
  - order-theory
  - fixed-point
  - domain-theory
source: "https://en.wikipedia.org/wiki/Lattice_(order)"
creativeWorkStatus: "growing"
---

# Lý thuyết dàn (lattice)

## Định nghĩa cốt lõi (Definition)

Một **dàn (lattice)** là một tập được sắp bộ phận `(L, ≤)` trong đó **mọi cặp phần tử** `a, b` đều có **join** `a ⊔ b` (cận trên nhỏ nhất) và **meet** `a ⊓ b` (cận dưới lớn nhất). Nếu mọi tập con — không chỉ cặp — đều có join/meet, ta có **dàn đầy đủ (complete lattice)**, và khi đó tồn tại phần tử nhỏ nhất `⊥` và lớn nhất `⊤`. Định lý **Knaster–Tarski** nói: mọi hàm đơn điệu `f : L → L` trên dàn đầy đủ có điểm bất động, và tập các điểm bất động cũng là một dàn đầy đủ; điểm bất động nhỏ nhất là giới hạn của dãy `⊥, f(⊥), f²(⊥), …`. Đây là định lý làm cho [[Abstract interpretation]] và [[Datalog]] hoạt động được: mọi phân tích lặp đều đang leo/ trượt trên một dàn.

## Trực giác & ẩn dụ

Hãy tưởng tượng **mạng lưới đường phố có hướng từ thấp lên cao**, trong đó mỗi hai giao lộ bất kỳ luôn có một "ngã tư chung gần nhất ở phía trên" (join) và một "ngã tư chung gần nhất ở phía dưới" (meet). Trật tự `a ≤ b` nghĩa là "từ `a` đi được lên `b`".

Ẩn dụ này khớp ở chỗ nó giải thích vì sao dàn là **cấu trúc của "hợp nhất thông tin"**: join hợp hai xấp xỉ thành xấp xỉ kém chính xác hơn, meet giao hai ràng buộc thành ràng buộc chặt hơn. Nó lệch ở chỗ: mạng phố thật có thể không có chung ngã tư gần nhất cho mọi cặp (mới cần *complete* lattice), hoặc có nhiều "gần nhất" ngang nhau — chính điều kiện join/meet độc nhất loại bỏ sự nhập nhằng đó.

Một ví dụ trực quan hơn: tập `{∅, {a}, {b}, {a,b}}` với thứ tự bao hàm. `{a}` và `{b}` có join `{a,b}` (hợp), meet `∅` (giao). Đây là dàn 4 phần tử — hình thoi hoàn hảo.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Khái niệm | Nội dung | Ví dụ |
|---|---|---|---|
| 1. Trật tự | quan hệ ≤ phản xạ, phản xứng, bắc cầu | phần tử nhỏ/lớn | thứ tự tập con ⊆ trên `P(S)` |
| 2. Dàn | join/meet tồn tại cho mọi cặp | `a ⊔ b` nhỏ nhất, `a ⊓ b` lớn nhất | dàn 4 phần tử ở trên |
| 3. Dàn đầy đủ | join/meet cho mọi tập con | có `⊥`, `⊤` | `P(S)` với `⊔ = ∪`, `⊓ = ∩`; dàn miền trừu tượng |
| 4. Điểm bất động | hàm đơn điệu + Tarski | lặp từ `⊥` hội tụ tới lfp | lặp quan hệ trong [[Datalog]]; phân tích vòng lặp |
| 5. Thực hành | ngữ nghĩa xấp xỉ, solver, analyzer | bảo đảm dừng + đúng (sound) | [[Abstract interpretation]], static analyzer, proof assistant |

## Ví dụ dẫn chứng (worked example)

**Ví dụ 1 — dàn tập con.** Cho `S = {a, b}`. Các phần tử là `∅, {a}, {b}, {a,b}` xếp theo `⊆`.

- `{a} ⊔ {b} = {a,b}`, `{a} ⊓ {b} = ∅`.
- `⊥ = ∅`, `⊤ = {a,b}`.
- Hàm `f(X) = X ∪ {a}` đơn điệu (nếu `X ⊆ Y` thì `X ∪ {a} ⊆ Y ∪ {a}`). Lặp từ `⊥`: `∅ → {a} → {a} → …` chạm điểm bất động nhỏ nhất `{a}` sau một bước. Kiểm Knaster–Tarski: lfp = `{a}`, gfp = `{a,b}` (cũng là điểm bất động).

**Ví dụ 2 — dàn khoảng trong phân tích chương trình.** Một biến nguyên có miền giá trị vô hạn; analyzer xấp xỉ bằng các khoảng `[lo, hi]` cộng `⊤` ("không biết") và `⊥` ("không chạm tới"). Trật tự: `[1,3] ⊑ [0,5]` (khoảng đầu *chặt hơn*, đúng hơn cho tới khi sai). Phép join `[1,3] ∪ [4,5] = [1,5]` (bao trùm); meet `[1,5] ∩ [2,3] = [2,3]`. Phân tích một vòng lặp `while` lặp `f` trên dàn khoảng từ `⊥`; vì chiều cao hữu hạn (sau widening) nên hội tụ. **Mọi con số analyzer in ra là điểm bất động của hàm đơn điệu trên dàn**: đó là lý do nó *chắc chắn* không bỏ sót lỗi (sound) dù có thể báo thừa (imprecise).

**Ví dụ 3 — vì sao cần "đơn điệu".** Nếu hàm `f` không đơn điệu, lặp từ `⊥` có thể nhảy qua nhảy lại (ví dụ `f(X) = ¬X` trên `{T, F}`? trật tự `F ≤ T`: `f(F) = T`, `f(T) = F`, không đơn điệu; lặp dao động). Đơn điệu là điều kiện để "hợp thông tin" không mất thông tin đã có — tức là để analyzer **dừng** và **kết quả không giảm chất lượng khi thêm giả thiết**.

## So sánh & phân biệt

| | Dàn (lattice) | Thứ tự toàn phần (total order) | Dàn Boolean / tập mờ |
|---|---|---|---|
| Join/meet | Tồn tại cho mọi cặp (hoặc mọi tập con) | Mọi cặp so sánh được; join = max, meet = min | `M = {0, 1/2, 1}`: `1/2 ⊔ 1 = 1`, `1/2 ⊓ 1 = 1/2` |
| Quan hệ | Chỉ bộ phận (có cặp không so sánh được) | Đầy đủ, không có cặp không so sánh | Mở rộng Bool để có trung gian |
| Dùng cho | Ngữ nghĩa xấp xỉ, điểm bất động | Tối ưu hoá một biến | Logic mờ, xác suất định tính |

Cẩn thận hai hiểu lầm: (1) **dàn không phải "danh sách" hay "tập hợp có thứ tự"** — cần cả join lẫn meet cho mọi cặp; (2) **join không phải max theo số** — nó là *nhỏ nhất trong các cận trên* theo trật tự đang xét; đổi trật tự, join đổi. Ngoài ra, "dàn" trong "dàn phẳng" hay "dàn mái" hoàn toàn không liên quan (từ đồng âm tiếng Việt); trong toán học dùng lattice.

## Ứng dụng trong vault & thực tế

- **Phân tích chương trình:** [[Abstract interpretation]] là ứng dụng lớn nhất: mỗi miền trừu tượng là một dàn; mỗi phép chuyển trạng thái là hàm đơn điệu; điểm bất động là kết quả. [[Phân tích tĩnh (static analysis)]] như phân tích tiếp cận, miền số, miền kiểu đều dựng trên dàn.
- **Cơ sở dữ liệu & logic:** [[Datalog]] tính điểm bất động nhỏ nhất trên dàn tập sự kiện (`⊔ = ∪`); ngữ nghĩa khai báo đơn điệu là lý do thêm sự kiện không làm mất kết quả cũ (monotonic). Đây cũng là nền của một số cách hiểu “closed-world” và vật chất hoá luật.
- **Trừu tượng hoá:** [[Lý thuyết phạm trù]] liên hệ qua lý thuyết Galois kết nối (adjunction `F ⊣ G` sinh một dàn các khái niệm đóng — phân tích hình thức khái niệm); [[Lý thuyết tập hợp]] cung cấp dàn `P(S)` mẫu mực.
- **Thực tế khác:** dàn trong xử lý ảnh (morphology lattice), kiểm chứng phân tán (trật tự sự kiện như [[Happens-before]] là trật tự bộ phận; join/meet của vector clock chính là dàn), hợp nhất phiên bản CRDT (join bán dàn).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nghĩ mọi trật tự bộ phận là dàn.** Ví dụ `a < b, a < c` không có phần tử nào lớn nhất nhỏ hơn cả `b` và `c` → thiếu join; không phải dàn.
- **Nhầm "đủ join" với "đủ mọi tập con".** Dàn chỉ cần join mọi *cặp*; join mọi tập con là dàn đầy đủ. Nhưng trong đại số, "có join mọi cặp + `⊥`" là chưa đủ cho mọi tập vô hạn — với hữu hạn thì tương đương.
- **Dùng điểm bất động nào cũng được.** Trong phân tích, phải là điểm bất động **nhỏ nhất** (lfp) mới cho kết quả "chắc chắn có thể xảy ra"; gfp cho "có thể xảy ra" (dùng trong kiểm tra an toàn hơn vs bảo toàn hơn).
- **Quên kiểm đơn điệu.** Nếu hàm chuyển không đơn điệu (ví dụ dùng điều kiện phủ định không thích hợp), analyzer có thể ra kết quả sai hoặc dao động — phải chứng minh đơn điệu trước khi lặp.

Câu hỏi tự kiểm: (1) Miền xấp xỉ của bạn có phải dàn không; join và meet là gì? (2) Hàm biến đổi có đơn điệu không, và bạn lặp từ `⊥` hay từ đâu? (3) Kết quả bạn cần là lfp hay gfp, và nó an toàn theo hướng nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Mathematics`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Lý thuyết tập hợp]], [[Abstract interpretation]], [[Datalog]], [[Lý thuyết phạm trù]]

## Liên kết trong vault

- [[Lý thuyết tập hợp]]
- [[Datalog]]
- [[Abstract interpretation]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Lattice_(order)>
- [Knaster–Tarski theorem](https://en.wikipedia.org/wiki/Knaster%E2%80%93Tarski_theorem)
- [Complete lattice](https://en.wikipedia.org/wiki/Complete_lattice)
- [Formal concept analysis](https://en.wikipedia.org/wiki/Formal_concept_analysis)
- **Liên kết trong vault:** [[Lý thuyết tập hợp]]
- **Liên kết trong vault:** [[Datalog]]
- **Liên kết trong vault:** [[MOC - Nền tảng hình thức và Phân tích chương trình]]
