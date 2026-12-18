---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000004"
name: "Gain scheduling"
skos:prefLabel: "Gain scheduling"
skos:altLabel:
  - "Lập lịch gain"
skos:definition: "Kỹ thuật thay đổi bộ tham số PID theo vùng làm việc (điểm thiết lập hoặc biến quá trình) để xử lý hệ phi tuyến; mỗi vùng có một tập gain riêng và chuyển tiếp mượt mà giữa chúng."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Điều khiển phản hồi]]"
skos:narrower: []
skos:related:
  - "[[PID_controller]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-18T09:46:00+07:00"
inLanguage: "vi"
keywords:
  - gain-scheduling
  - pid
  - nonlinear
tags:
  - gain-scheduling
  - pid
  - nonlinear
source: "https://en.wikipedia.org/wiki/Gain_scheduling"
creativeWorkStatus: "seed"
---

# Gain scheduling

## Định nghĩa cốt lõi (Definition)

**Gain scheduling** (lập lịch gain, chỉnh định theo vùng làm việc) là kỹ thuật phi tuyến trong đó **tham số bộ điều khiển được chọn như một hàm của biến làm việc đo được** (scheduling variable: lưu lượng, tải, nhiệt độ, tốc độ, áp suất, Mach…), thay vì giữ một bộ gain cố định. Cách làm chuẩn: tuyến tính hoá đối tượng tại nhiều điểm làm việc $\alpha_1, \alpha_2, \dots$; thiết kế một bộ điều khiển tuyến tính $C_i(s)$ cho từng điểm; khi vận hành, đo $\alpha$ và **nội suy (hoặc chuyển chuyển tiếp mượt)** giữa các bộ $C_i$: $C(\alpha) = \sum_i \lambda_i(\alpha)\,C_i$, với $\sum_i \lambda_i(\alpha) = 1$. Đây là **thích nghi mở vòng** (open-loop adaptation): bộ điều khiển không ước lượng tham số đối tượng từ dữ liệu vòng kín như điều khiển thích nghi thực (MRAC, self-tuning); nó chỉ tra bảng theo một biến đã biết trước. Gain scheduling không biến hệ phi tuyến thành tuyến tính toàn cục — nó chỉ bảo đảm mỗi "lát cắt" làm việc có bộ gain hợp lý riêng.

## Trực giác & ẩn dụ

**Ẩn dụ hộp số tự động.** Một tỉ số truyền duy nhất không thể vừa êm ở tốc độ thấp vừa đủ lực ở tốc độ cao; hộp số chọn tỉ số theo tốc độ xe (biến lập lịch), mỗi tỉ số được "thiết kế" cho một dải tốc độ. Gain scheduling giống vậy: mỗi vùng làm việc có một bộ gain (một "tỉ số") riêng, và việc chuyển vùng phải êm như sang số không giật (bumpless transfer).

**Chỗ ẩn dụ chưa khớp:** (1) hộp số cơ khí chuyển bậc rời rạc, còn gain scheduling phải **nội suy liên tục** giữa các bộ gain để tránh tín hiệu điều khiển giật; (2) độ ổn định của xe không phụ thuộc vào việc chọn tỉ số nào, còn với hệ điều khiển, "chuyển số" quá nhanh hoặc nội suy giữa hai bộ điều khiển ổn định **không tự động** cho hệ ổn định; (3) biến lập lịch không phải lúc nào cũng "ngoài vòng" như tốc độ xe — trong điều khiển pH, người ta lập lịch theo chính pH (một biến của đối tượng), tạo thêm một đường phản hồi phi tuyến cần phân tích kỹ.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đối tượng |
|---|---|---|
| Lý thuyết | Họ hệ phi tuyến/họ mô hình $G(s;\alpha)$; ổn định "đóng băng tham số" tại từng $\alpha$ + điều kiện biến lập lịch **biến thiên chậm** (quasi-static, LPV); chuyển mạch tuỳ ý giữa các bộ ổn định không bảo đảm ổn định | [[Điều khiển phản hồi]], [[Lý thuyết điều khiển cổ điển]] |
| Thiết kế | Chọn biến lập lịch; chọn lưới 2–5 điểm làm việc; chỉnh PID tại mỗi điểm ([[Phương pháp Ziegler–Nichols]] hoặc quy tắc mô hình như SIMC); nội suy $K_p(\alpha), T_i(\alpha), T_d(\alpha)$; kiểm tra điểm giữa | [[PID_controller]] |
| Hiện thực | Bảng tra/đường cong gain trong [[PLC]]/[[DCS]]; lọc hoặc giới hạn tốc độ biến lập lịch; khởi tạo trạng thái tích phân để chuyển vùng không giật (bumpless) | [[PLC]], [[DCS]] |
| Hệ thật | pH (đường chuẩn độ dốc cực mạnh gần điểm tương đương), lò hơi ở tải thấp/cao, động cơ phản lực/khi quyển (nguồn gốc thuật ngữ trong điều khiển bay), [[Biến tần (VFD)]] ở vùng tốc độ khác nhau | [[Điều khiển tầng (cascade control)]], [[Biến tần (VFD)]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu làm tròn để tính tay.)* Đối tượng bậc nhất có trễ, tham số đổi theo lưu lượng (biến lập lịch $\alpha$):

| Trạng thái | $K$ (%/°C) | $T$ (s) | $L$ (s) |
|---|---|---|---|
| Tải thấp | 0,5 | 40 | 2 |
| Tải cao | 2,0 | 10 | 2 |

Dùng luật PI kiểu SIMC cho đối tượng ưu thế quán tính: $K_c = \dfrac{T}{K(\tau_c + L)}$, $T_i = T$, chọn $\tau_c = 1$ s → $\tau_c + L = 3$ s.

1. **Tải thấp:** $K_c = \dfrac{40}{0{,}5 \times 3} = 26{,}7$; $T_i = 40$ s. Tích loop-gain $K_c K / T = 26{,}7 \times 0{,}5/40 = 0{,}333\ \mathrm{s}^{-1}$.
2. **Tải cao:** $K_c = \dfrac{10}{2 \times 3} = 1{,}67$; $T_i = 10$ s. $K_c K / T = 1{,}67 \times 2/10 = 0{,}333\ \mathrm{s}^{-1}$ — **giữ nguyên độ lợi vòng** dù gain đối tượng tăng 4 lần và hằng số thời gian giảm 4 lần.
3. **Nếu phớt lờ mà dùng mãi bộ số tải thấp ở tải cao:** $K_c K/T = 26{,}7 \times 2/10 = 5{,}33\ \mathrm{s}^{-1}$ — **gấp 16 lần** thiết kế → vòng dao động mất ổn định. Ngược lại dùng bộ tải cao cho tải thấp thì chậm đi 16 lần. Đây là động cơ của gain scheduling.
4. **Cài đặt:** bảng hai điểm với nội suy tuyến tính theo $\alpha$: $K_c(\alpha)$ từ 26,7 xuống 1,67; $T_i(\alpha)$ từ 40 xuống 10 s. Lưu ý nội suy $K_c$ tuyến tính có thể lệch so với công thức phi tuyến tại điểm giữa: nếu giả sử tải giữa có $K = 1{,}25$, $T = 25$ s thì công thức cho $K_c = 6{,}67$ còn nội suy cho $\approx 14{,}2$ (gấp ~2 lần) — nên hoặc nội suy **tham số mô hình** $K(\alpha), T(\alpha)$ rồi tính $K_c$, hoặc thêm điểm lưới/kiểm tra tại điểm giữa.

## So sánh & phân biệt

| Tiêu chí | Gain scheduling | PID cố định | Điều khiển thích nghi (MRAC / self-tuning) | [[Feed forward]] |
|---|---|---|---|---|
| Cơ sở thay đổi | Bảng/công thức gain theo biến làm việc đo được | Một bộ gain cho mọi vùng | Ước lượng tham số trực tuyến từ dữ liệu vòng kín rồi tính lại luật | Cộng tín hiệu mở vòng từ setpoint/nhiễu đo được |
| Cần mô hình trước? | Có (mô hình tại các điểm thiết kế) | Không | Có cấu trúc mô hình + luật cập nhật | Có ($G_d/G_p$) |
| Xử lý phi tuyến | Tốt trong phạm vi điểm đã thiết kế, biến đổi chậm | Kém: đúng một điểm | Tốt cả khi tham số trôi, nhưng phức tạp, dễ mất ổn định khi ước lượng sai | Bù nhiễu đo được, không đổi cấu trúc vòng |
| Rủi ro chính | Chuyển vùng giật; ổn định không bảo đảm khi $\alpha$ biến đổi nhanh | Dao động hoặc chậm ở vùng khác | Cửa sổ ước lượng, nhiễu mô hình | Sai mô hình → sai lệch |

**Hiểu lầm thường gặp:** (a) "gain scheduling biến hệ phi tuyến thành tuyến tính toàn cục" — chỉ đúng theo nghĩa gia đình bộ điều khiển tuyến tính tại từng điểm; (b) "nội suy hai bộ gain ổn định là ra bộ thứ ba ổn định" — không có định lý nào như vậy; phải kiểm tra điểm giữa và điều kiện biến thiên chậm; (c) "gain scheduling là điều khiển thích nghi" — thiếu vòng ước lượng tham số trực tuyến; (d) "chọn biến lập lịch nào cũng được" — biến phải đo được, phản ánh đúng sự đổi động học và biến thiên đủ chậm so với động học vòng kín; (e) "chỉ đổi $K_p$ là đủ" — $T_i$, $T_d$ và cả [[Dead time]] (nếu $L$ đổi theo lưu lượng) cũng có thể phải lập lịch.

## Ứng dụng trong vault & thực tế

- Nằm trong cụm [[MOC - Điều khiển học và Tự động hoá]] và dưới [[Điều khiển phản hồi]]; được nêu trong [[PID_controller]] (mục "Các bổ sung khác") và trong [[MOC - Điều khiển học và Tự động hoá]] ("đổi bộ tham số theo vùng làm việc khi hệ phi tuyến").
- Quá trình công nghiệp: pH trung hoà (hệ số khuếch đại đổi hàng chục lần quanh điểm tương đương) là ví dụ kinh điển; lò hơi ở tải thấp/cao; tháp chưng cất; bình phản ứng đẳng nhiệt.
- Hàng không & động cơ: từ điều khiển bay (lập lịch theo Mach/độ cao) tới bản đồ động cơ ô tô; cùng ý tưởng "bảng tra theo chế độ" trong bộ điều khiển nhúng.
- Liên hệ [[Smith predictor]]: khi lưu lượng thay đổi, mô hình trễ $L$ và $G_0$ cũng đổi; có thể lập lịch cả tham số mô hình Smith.
- Liên hệ [[Biến tần (VFD)]]: động cơ ở vùng từ thông yếu (giảm tốc độ) có động học thay đổi — bộ điều khiển tốc độ/dòng phải lập lịch gain.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Quên chuyển mượt (bumpless):** khi đổi bộ gain tức thời, khâu tích phân nhảy giá trị, ngõ ra giật → van/động cơ bị sốc; cần lọc biến lập lịch hoặc tính lại trạng thái tích phân.
- **Chỉ thiết kế hai đầu mút:** hệ có thể kém ổn định nhất ở giữa dải (phi tuyến không đơn điệu); hãy kiểm tra điểm giữa và ngoài lưới.
- **Lập lịch theo biến biến động nhanh:** nếu $\alpha$ đổi nhanh cỡ thời gian đáp ứng vòng kín, lý thuyết đóng băng tham số sụp đổ; phải lọc/giới hạn hoặc chuyển sang điều khiển phi tuyến khác.
- **Dùng biến lập lịch bị trễ so với nguyên nhân:** đo tải của lò bằng nhiệt độ nước ra (trễ) thay vì lưu lượng hơi (nhanh) khiến bộ gain chuyển vùng muộn.

Câu hỏi tự kiểm: (1) Vì sao cùng $K_c K/T = 0{,}333\ \mathrm{s}^{-1}$ lại tương ứng hai bộ gain rất khác nhau giữa tải thấp và tải cao? (2) Nếu nội suy tuyến tính $K_c$ giữa hai đầu mút, vì sao điểm giữa có thể lệch? (3) Nêu một điều kiện để gain scheduling đáng tin cậy và một tình huống làm nó mất hiệu lực.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Điều khiển phản hồi]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[PID_controller]]

## Liên kết trong vault

- [[PID_controller]]
- [[Điều khiển phản hồi]]
- [[Feed forward]]
- [[Dead time]]
- [[Smith predictor]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Ghi nguồn

- **Wikipedia:** [Gain scheduling](https://en.wikipedia.org/wiki/Gain_scheduling)
- **Giáo trình:** Åström & Murray, *Feedback Systems* — chương về điều khiển phi tuyến, gain scheduling và điều kiện biến thiên chậm.
- **Giáo trình:** Åström & Hägglund, *PID Controllers: Theory, Design, and Tuning* (1995) — tham số PID theo vùng làm việc.
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Các bổ sung khác".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
