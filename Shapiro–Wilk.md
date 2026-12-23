---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261223163000"
name: "Shapiro–Wilk"
skos:prefLabel: "Shapiro–Wilk"
skos:altLabel:
  - "Kiểm định Shapiro–Wilk"
  - "Shapiro-Wilk test"
  - "W-test"
  - "Kiểm định tính chuẩn"
skos:definition: "Kiểm định thống kê cho giả thuyết H0 rằng một mẫu được rút từ phân phối chuẩn; thống kê W so bình phương của một tổ hợp tuyến tính các giá trị đã sắp thứ tự với tổng bình phương lệch quanh trung bình, W gần 1 thì mẫu giống phân phối chuẩn, W nhỏ thì bác bỏ H0."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Data Analytics & Thinking Tools]]"
  - "[[Discrete Event Simulation]]"
  - "[[Tư duy phản biện Paul-Elder]]"
dateCreated: "2026-12-23T16:30:00+07:00"
dateModified: "2026-12-23T16:30:00+07:00"
inLanguage: "vi"
keywords:
  - statistics
  - normality-test
  - hypothesis-testing
  - shapiro-wilk
  - normal-distribution
tags:
  - statistics
  - normality-test
  - hypothesis-testing
  - shapiro-wilk
  - normal-distribution
source: "https://en.wikipedia.org/wiki/Shapiro%E2%80%93Wilk_test"
creativeWorkStatus: "growing"
---

# Shapiro–Wilk

## Định nghĩa cốt lõi (Definition)

**Kiểm định Shapiro–Wilk** trả lời một câu hỏi hẹp: *mẫu số liệu này có tương thích với việc được rút ra từ một phân phối chuẩn hay không?* Giả thuyết không H0 là "dữ liệu đến từ phân phối chuẩn" (trung bình và độ lệch chuẩn không cần biết trước). Kiểm định tính một thống kê **W** nằm trong khoảng (0, 1]. W càng gần 1 thì các điểm dữ liệu càng nằm đúng chỗ mà một mẫu chuẩn sẽ nằm; W nhỏ kèm p-value nhỏ là bằng chứng chống lại tính chuẩn.

Kiểm định do Samuel S. Shapiro và Martin B. Wilk công bố năm 1965 trong *Biometrika*. Bản gốc dùng bảng hệ số cho cỡ mẫu nhỏ (n ≤ 50); Patrick Royston về sau đưa ra xấp xỉ cho phép dùng tới khoảng n = 5000. Ngày nay nó là kiểm định tính chuẩn mặc định của nhiều phần mềm thống kê.

## Trực giác & ẩn dụ

Hình dung bạn xếp các giá trị đã đo từ nhỏ đến lớn rồi đặt chúng lên một **giấy kẻ Q–Q**: trục ngang là vị trí mà mỗi điểm *đáng lẽ* nằm nếu dữ liệu là chuẩn, trục dọc là giá trị thực. Nếu dữ liệu chuẩn, các điểm xếp gần một đường thẳng. Shapiro–Wilk biến "gần một đường thẳng" thành **một con số**: nó chính là bình phương của hệ số tương quan giữa giá trị thực và vị trí kỳ vọng dưới phân phối chuẩn (xấp xỉ, với hệ số đã hiệu chỉnh theo tương quan giữa các thống kê thứ tự).

Ẩn dụ đời thường: kiểm định giống một thợ may so một cuộn vải với tờ giấy rập. Giấy rập là "đường cong chuẩn" đã biết; W là độ khít giữa vải và rập. Vải khít (W ≈ 1) không *chứng minh* vải được dệt đúng quy cách, nó chỉ nói rằng ta không thấy chỗ nào lệch. Vải lệch rõ (W nhỏ) thì ta có lý do để nghi ngờ.

## Các tầng trừu tượng

### Tầng 1 — Câu hỏi thực hành: "tôi có được dùng t-test/ANOVA không?"
Nhiều phương pháp (t-test, ANOVA, hồi quy tuyến tính khi suy luận trên sai số, khoảng tin cậy dựa trên phân phối chuẩn, chỉ số năng lực quá trình Cp/Cpk) giả định dữ liệu hoặc sai số xấp xỉ chuẩn. Tầng này tồn tại để kiểm tra nhanh giả định đó. Giá phải trả: kết quả của kiểm định chỉ là *một* bằng chứng, cần đọc cùng biểu đồ (histogram, Q–Q plot) chứ không thay thế chúng.

### Tầng 2 — Thống kê kiểm định và p-value
Tầng 1 cần một quy tắc quyết định có kiểm soát sai lầm. Ta đặt H0 = "chuẩn", tính W từ mẫu, rồi hỏi: *nếu H0 đúng, xác suất thấy W nhỏ ít nhất như thế này là bao nhiêu?* Xác suất đó là **p-value**. Nếu p < α (thường α = 0,05) thì bác bỏ H0. Cái ta đổi được: một quyết định nhị phân có tỉ lệ dương tính giả danh nghĩa bằng α. Cái ta trả: p-value lớn **không** có nghĩa dữ liệu là chuẩn, chỉ là *không đủ bằng chứng để bác bỏ*; với mẫu nhỏ, kiểm định có sức mạnh thấp nên gần như không bao giờ bác bỏ.

### Tầng 3 — Cấu trúc của W
Để biến "độ khít" thành số, Shapiro và Wilk so hai ước lượng khác nhau của cùng một phương sai (σ²): một ước lượng dựa trên **hệ số tuyến tính tối ưu của các thống kê thứ tự** (tử số), một là **phương sai mẫu thông thường** (mẫu số). Nếu dữ liệu chuẩn, hai ước lượng cùng cỡ nên tỉ số xấp xỉ 1; nếu dữ liệu lệch hoặc có đuôi dày, hai ước lượng tách nhau và tỉ số tụt xuống. Điều này giải thích vì sao W bắt được cả độ lệch (skewness) lẫn đuôi dày (kurtosis) trong cùng một phép tính.

### Tầng 4 — Giải trừu tượng tới phép tính (xem mục dưới)
Tầng này tách W thành các phép cộng, nhân, sắp thứ tự mà bạn có thể tự làm bằng tay với n = 3 hoặc n = 5.

## Giải trừu tượng: từ "tính chuẩn" xuống phép tính trên mẫu đã sắp thứ tự

Gọi mẫu đã sắp xếp là x₍₁₎ ≤ x₍₂₎ ≤ … ≤ x₍ₙ₎ và trung bình mẫu là x̄. Thống kê

```
        ( Σᵢ aᵢ · x₍ᵢ₎ )²
W  =  ─────────────────────
          Σᵢ ( xᵢ − x̄ )²
```

- **Mẫu số** là tổng bình phương lệch quanh trung bình, đại lượng quen thuộc của phương sai (nhân với n − 1).
- **Tử số** là bình phương của một tổng có trọng số các giá trị đã sắp thứ tự. Vector hệ số a = (a₁,…,aₙ) được tính từ **kỳ vọng m và ma trận hiệp phương sai V của các thống kê thứ tự** của một mẫu cỡ n từ phân phối chuẩn tắc: a = mᵀV⁻¹ / (mᵀV⁻¹V⁻¹m)^½. Vì vậy a chỉ phụ thuộc n, không phụ thuộc dữ liệu, và Σaᵢ² = 1. Hệ số phản đối xứng: aₙ₊₁₋ᵢ = −aᵢ, nên tử số thực chất là tổng của các **khoảng cách giữa điểm lớn thứ i và điểm nhỏ thứ i**, có trọng số: điểm ở hai đuôi được trọng số lớn nhất.
- Vì tử số là bình phương của một ước lượng độ rộng dữ liệu theo cách "chuẩn kỳ vọng", còn mẫu số là độ rộng theo cách "thực đo", nên **W ≤ 1** và bằng 1 chỉ khi các điểm nằm chính xác trên đường chuẩn kỳ vọng.

### Ví dụ số tối thiểu: n = 3
Với n = 3, các hệ số là a = (−1/√2, 0, +1/√2) ≈ (−0,7071; 0; 0,7071). Chúng ta kiểm tra hai mẫu:

| Mẫu | Trung bình | Mẫu số (SS) | Tử số = (0,7071·(x₍₃₎ − x₍₁₎))² | W |
|---|---|---|---|---|
| (1, 2, 3) | 2 | 2 | (0,7071·2)² = 2 | **1,000** |
| (1, 2, 6) | 3 | 4 + 1 + 9 = 14 | (0,7071·5)² = 12,5 | **0,893** |

Mẫu (1, 2, 3) cách đều nhau nên khít hoàn hảo, W = 1. Mẫu (1, 2, 6) có một điểm xa hẳn nên W tụt xuống 0,893. Với n = 3 có công thức p-value đúng: p = (6/π)·(arcsin√W − arcsin√0,75). Cho W = 0,893 ta được p ≈ 0,363. Bất chấp điểm 6 trông "xa", **với 3 quan sát ta không đủ bằng chứng để bác bỏ tính chuẩn**; đây là minh hoạ trực tiếp cho vấn đề sức mạnh thấp ở cỡ mẫu nhỏ.

### Ví dụ n = 5
Hệ số làm tròn cho n = 5: a ≈ (−0,6646; −0,2413; 0; 0,2413; 0,6646).
- Mẫu (1, 2, 3, 4, 5): tử số ≈ (0,6646·4 + 0,2413·2)² ≈ 9,866; SS = 10; **W ≈ 0,987**.
- Mẫu (1, 2, 3, 4, 20): trung bình 6, SS = 250; tử số ≈ (0,6646·19 + 0,2413·2)² ≈ 171,9; **W ≈ 0,688**. Một điểm ngoại lai kéo W xuống mạnh. Cần phần mềm để chuyển W thành p-value ở cỡ mẫu này; kết quả cụ thể nên tính lại bằng công cụ thay vì tin con số làm tròn ở đây.

Chi phí tính toán: sắp xếp O(n log n), phần còn lại O(n). Hệ số a được tra bảng hoặc tính bằng xấp xỉ (Royston) nên không phải giải ma trận n×n mỗi lần.

## Bóc tách theo 8 thành tố Paul–Elder

- **Mục đích:** có một kiểm tra khách quan, tái lập được, cho giả định "chuẩn" mà nhiều phương pháp thống kê dựa vào.
- **Câu hỏi trọng tâm:** mẫu này có đủ bằng chứng để nói là *không* chuẩn hay không?
- **Thông tin & bằng chứng:** W và p-value tính từ mẫu; phần thực sự đo được là độ khít với đường chuẩn kỳ vọng. Phần chỉ là giả định: các quan sát độc lập và cùng phân phối.
- **Khái niệm nền tảng:** thống kê thứ tự (các giá trị sau khi sắp xếp), giả thuyết không, p-value, sức mạnh kiểm định (khả năng bắt được độ lệch có thật), phân phối chuẩn.
- **Giả định ngầm:** mẫu độc lập; dữ liệu liên tục (nhiều giá trị trùng nhau làm sai lệch kiểm định); không có sai số đo gây nhóm giá trị.
- **Suy luận:** W nhỏ → mẫu khác xa hình dạng chuẩn → p-value nhỏ → bác bỏ H0. Chiều ngược lại không hợp lệ: p lớn → *không bác bỏ*, không phải *chấp nhận* tính chuẩn.
- **Góc nhìn:** góc nhìn kiểm định giả thuyết xem tính chuẩn là H0 cần bác bỏ. Góc nhìn khác (đồ thị, độ lớn hiệu ứng) hỏi "lệch bao nhiêu và có làm hỏng phương pháp sau đó không", điều mà p-value tự nó không trả lời.
- **Hàm ý & hệ quả:** nên dùng cùng Q–Q plot. Cỡ mẫu rất lớn khiến kiểm định bác bỏ cả những độ lệch quá nhỏ để quan trọng; cỡ mẫu quá nhỏ khiến nó không bác bỏ gì. Nhiều phương pháp (như t-test) khá bền với độ lệch nhẹ khi mẫu đủ lớn, nên bác bỏ tính chuẩn không tự động có nghĩa là phải đổi phương pháp.

## So sánh & phân biệt

| Kiểm định | Dựa trên | Ghi chú |
|---|---|---|
| **Shapiro–Wilk** | Tương quan giữa mẫu đã sắp thứ tự và điểm chuẩn kỳ vọng | Thường được xem là có sức mạnh tốt cho cỡ mẫu nhỏ đến vừa |
| Kolmogorov–Smirnov (có hiệu chỉnh Lilliefors) | Khoảng cách lớn nhất giữa hàm phân phối mẫu và hàm chuẩn | Kém nhạy ở đuôi hơn; nếu dùng KS gốc phải biết trước trung bình và độ lệch chuẩn |
| Anderson–Darling | Khoảng cách có trọng số, nhấn mạnh đuôi | Nhạy với đuôi dày |
| D'Agostino–Pearson | Độ lệch (skewness) và độ nhọn (kurtosis) | Cần cỡ mẫu vừa trở lên |
| Q–Q plot | Quan sát bằng mắt | Không cho p-value nhưng cho thấy *kiểu* lệch |

Không có kiểm định nào thắng ở mọi dạng lệch; chọn theo cỡ mẫu và kiểu lệch bạn lo ngại.

## Sai lầm thường gặp & câu hỏi tự kiểm

1. **"p > 0,05 nên dữ liệu chuẩn."** Sai. Chỉ là chưa đủ bằng chứng bác bỏ; với n nhỏ gần như không bao giờ bác bỏ.
2. **Chỉ nhìn p-value mà bỏ qua đồ thị.** Cỡ mẫu lớn làm p-value nhỏ ngay cả với độ lệch vô hại.
3. **Dùng trên dữ liệu có nhiều giá trị trùng** (dữ liệu làm tròn, đếm). Giả định liên tục bị vi phạm.
4. **Kiểm định trên dữ liệu thô khi giả định thuộc về sai số.** Với hồi quy, phải kiểm tra phần dư chứ không phải biến phụ thuộc.
5. **Quên kiểm tra tính độc lập.** Dữ liệu chuỗi thời gian tự tương quan làm hỏng kết luận dù W trông tốt.

Câu hỏi tự kiểm: với mẫu (1, 2, 6), vì sao p ≈ 0,363 lớn dù 6 trông xa các điểm còn lại? Nếu có 10.000 quan sát và p = 0,001 thì có nên bỏ t-test không?

## Ứng dụng trong vault & thực tế

- Trong **mô phỏng sự kiện rời rạc** ([[Discrete Event Simulation]]), trước khi dựng khoảng tin cậy cho trung bình từ các lần chạy lặp, người ta kiểm tra xem các kết quả lặp có xấp xỉ chuẩn không.
- Trong sản xuất và kiểm soát chất lượng: kiểm tra giả định trước khi tính các chỉ số năng lực quá trình.
- Khi đánh giá thử nghiệm, phần dư của mô hình hồi quy thường được kiểm bằng kiểm định này trước khi diễn giải khoảng tin cậy.
- Về phương pháp tư duy, việc tách "bằng chứng chống lại H0" khỏi "bằng chứng ủng hộ H0" là một ví dụ thực hành của [[Tư duy phản biện Paul-Elder]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (khái niệm gốc của lĩnh vực *Data Analytics & Thinking Tools*; chưa có note thống kê rộng hơn)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Data Analytics & Thinking Tools]], [[Discrete Event Simulation]], [[Tư duy phản biện Paul-Elder]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Bài gốc:** Shapiro, S. S. và Wilk, M. B. (1965), "An analysis of variance test for normality (complete samples)", *Biometrika* 52(3–4), tr. 591–611.
- **Mở rộng cỡ mẫu:** Royston, P. (1995), "Remark AS R94: A remark on Algorithm AS 181: The W-test for normality", *Applied Statistics* 44(4), tr. 547–551.
- **Tham khảo tổng quan:** <https://en.wikipedia.org/wiki/Shapiro%E2%80%93Wilk_test>
- **Ghi chú kiểm chứng:** các ví dụ n = 3 và n = 5 trong note được tính lại bằng tay/script; hệ số n = 5 là số làm tròn 4 chữ số, nên W có thể lệch ở chữ số thập phân cuối so với phần mềm.
- **Liên kết trong vault:** [[Data Analytics & Thinking Tools]], [[Discrete Event Simulation]], [[Tư duy phản biện Paul-Elder]]
