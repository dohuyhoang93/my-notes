---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261211000003"
name: "Điều khiển phản hồi"
skos:prefLabel: "Điều khiển phản hồi"
skos:altLabel:
  - "Feedback control"
  - "Điều khiển vòng kín"
skos:definition: "Sơ đồ điều khiển vòng kín dùng giá trị đo của đầu ra để tính sai số so với giá trị đặt và tạo tín hiệu điều chỉnh, nhằm giảm ảnh hưởng của nhiễu và sai lệch mô hình."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower:
  - "[[Integral windup]]"
  - "[[Feed forward]]"
  - "[[Gain scheduling]]"
  - "[[Điều khiển tầng (cascade control)]]"
  - "[[Phương pháp Ziegler–Nichols]]"
  - "[[Anti-windup]]"
skos:related:
  - "[[PLC]]"
  - "[[DCS]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-18T09:15:00+07:00"
inLanguage: "vi"
keywords:
  - feedback
  - closed-loop
  - control
tags:
  - feedback
  - closed-loop
  - control
source: "https://en.wikipedia.org/wiki/Control_theory"
creativeWorkStatus: "seed"
---

# Điều khiển phản hồi

## Định nghĩa cốt lõi (Definition)

**Điều khiển phản hồi** (feedback control, điều khiển vòng kín) là nguyên lý: đo đầu ra của quá trình — giá trị quá trình (PV) — so với giá trị đặt (SP) để lấy sai số $e = r - y$, đưa sai số qua bộ điều khiển $C(s)$ tạo tín hiệu điều chỉnh $u$ (biến thao tác) tác động lên đối tượng $G(s)$, rồi đo lại. Vòng kín tự bù được nhiễu không đo được và sai lệch mô hình mà không cần biết chính xác nguyên nhân; cái giá là nguy cơ mất ổn định khi gain quá cao hoặc trễ lớn.

## Trực giác & ẩn dụ

Ẩn dụ: **lái xe giữ làn trên đường cao tốc**. Mắt nhìn vạch làn (đo đầu ra), bạn nhận ra xe lệch (tính sai số), tay đánh lái ngược lại (tín hiệu điều chỉnh) và xe dần về giữa làn. Bạn không cần tính trước quán tính của xe hay sức gió (nhiễu) — chỉ cần thấy lệch là sửa.

Vì sao khớp: phản hồi sửa lỗi **sau khi lỗi đã xảy ra** dựa trên thông tin đo được, nên chịu được mô hình sai và nhiễu lạ. Chỗ chưa khớp: nếu bạn chỉ liếc kính chiếu hậu thay vì nhìn phía trước (đo có trễ), bạn sẽ đánh lái quá đà rồi lạng qua lạng lại — đúng hiện tượng mất ổn định do [[Dead time]]/[[Độ trễ]]. Vô lăng có giới hạn quay (bão hoà) hay vạch làn nhoè (nhiễu đo) cũng làm vòng kín tệ hơn lý thuyết tuyến tính.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Biểu thức / ví dụ |
|---|---|---|
| Điều khiển học | Vòng hở $L=CG$; vòng kín $T = L/(1+L)$; độ nhạy $S = 1/(1+L)$; $S+T=1$; ổn định khi nghiệm $1+L=0$ nằm nửa trái | Mất ổn định khi $L=-1$ ([[Tiêu chuẩn ổn định Nyquist]]) |
| Cơ chế | Phản hồi âm; tích phân trong vòng triệt tiêu sai lệch tĩnh bậc thang; băng thông bị trễ giới hạn | Khâu I: $1/s$ ⇒ sai lệch xác lập bằng 0 |
| Kiến trúc thực tế | Bật–tắt có trễ (relay), PID, tầng nối tầng, tỉ lệ, bù trước, đổi tham số theo vùng | [[PID_controller]], [[Điều khiển tầng (cascade control)]], [[Gain scheduling]], [[Feed forward]] |
| Hệ thật | Điều hoà nhiệt độ, cruise control, mức bồn, tốc độ động cơ, nhiệt lò, pH | [[PLC]], [[DCS]], [[Biến tần (VFD)]], [[Cảm biến – cơ cấu chấp hành]] |
| Trong vault | [[Lý thuyết điều khiển cổ điển]] → **Điều khiển phản hồi** → [[PID_controller]] | [[MOC - Điều khiển học và Tự động hoá]] |

## Ví dụ dẫn chứng (worked example)

**Ví dụ minh hoạ tự chế.** Xét đối tượng bậc một $G(s)=\dfrac{1}{s+1}$ (đơn vị: đầu ra/$u$), phản hồi âm đơn vị.

**Chỉ dùng tỉ lệ (P) $C=K_c$:** $T(s)=\dfrac{K_c}{s+1+K_c}$. Với $K_c=4$: cực tại $s=-5$ (nhanh, $\tau=0{,}2\ \mathrm{s}$), nhưng với bậc thang đơn vị giá trị xác lập là $T(0)=4/5=0{,}8$ ⇒ còn **sai lệch tĩnh 20%**.

**Thêm tích phân (PI) $C(s)=K_p+K_i/s$ với $K_p=4$, $K_i=10$:**

$$T(s)=\frac{4s+10}{s^2+5s+10}, \quad \omega_n=\sqrt{10}\approx 3{,}16\ \mathrm{rad/s}, \quad \zeta=\frac{5}{2\sqrt{10}}\approx 0{,}79.$$

Cực $-2{,}5 \pm j1{,}94$; $T(0)=10/10=1$ nên **sai lệch tĩnh bằng 0**; vọt lố $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}} \approx 1{,}7\%$; thời gian xác lập 2% xấp xỉ $4/(\zeta\omega_n)=1{,}6\ \mathrm{s}$.

**Bài học:** P cho đáp ứng nhanh hơn nhưng đánh đổi sai lệch tĩnh; I triệt tiêu sai lệch tĩnh nhưng thêm dao động và chậm hơn; D (xem [[PID_controller]]) thêm hãm để giảm vọt lố. Không có bộ điều khiển "tốt cho mọi mục tiêu" — chọn tham số là chọn điểm cân bằng giữa bám đặt (tracking), chống nhiễu (regulation) và độ bền vững.

## So sánh & phân biệt

| | Điều khiển phản hồi (vòng kín) | Điều khiển mở (open-loop) | [[Feed forward]] |
|---|---|---|---|
| Thông tin dùng | Đo sai số $e=r-y$ | Không đo đầu ra; chỉ đặt $u$ theo lịch | Mô hình + nhiễu đo được, tính trước $u$ |
| Khi nào sửa | Sau khi sai lệch xuất hiện | Không sửa | Trước khi sai lệch xảy ra |
| Chống nhiễu lạ | Có (mọi nhiễu tác động vào đầu ra) | Không | Chỉ nhiễu đã mô hình/đo được |
| Rủi ro | Mất ổn định nếu gain cao, trễ lớn, hoặc nhiễu đo | Sai lệch theo hiệu chuẩn và trôi | Phụ thuộc độ chính xác mô hình |
| Khi nào dùng | Khi mô hình không chắc, cần chính xác | Khi quá trình đơn giản, đã hiệu chuẩn | Khi có nhiễu đo được lớn và biết mô hình |

**Phân biệt với [[Vòng phản hồi]] (tư duy hệ thống):** đó là khái niệm *mô tả* (vòng cân bằng/tăng cường trong hệ sinh thái, kinh tế, cơ thể); còn điều khiển phản hồi là khái niệm *thiết kế kỹ thuật* — có bộ điều khiển, hàm truyền, tiêu chuẩn ổn định và chỉnh định. Cùng một logic nhưng một bên hỏi "hệ hành xử ra sao", một bên hỏi "làm sao giữ loop ổn định và nhanh".

Hiểu lầm thường gặp: "gain càng cao càng tốt" (thực tế vọt lố, nhiễu và mất ổn định tăng); "phản hồi luôn làm hệ ổn định" (phản hồi có thể gây dao động); "PID luôn khử sạch sai lệch" (chỉ khâu I trong vòng mới khử được sai lệch tĩnh bậc thang).

## Ứng dụng trong vault & thực tế

- [[PID_controller]]: hiện thân phổ biến nhất của điều khiển phản hồi với ba khâu P, I, D; là tài liệu Lớp 2 trung tâm trong vault.
- Các mở rộng: [[Integral windup]] và [[Anti-windup]] (bão hoà cơ cấu chấp hành), [[Feed forward]] (bù trước), [[Gain scheduling]] (phi tuyến), [[Điều khiển tầng (cascade control)]] (nhiễu phụ), [[Smith predictor]] (trễ lớn), [[Phương pháp Ziegler–Nichols]] (chỉnh định).
- Nền tảng: [[Lý thuyết điều khiển cổ điển]], [[Hàm truyền]], [[Biến đổi Laplace]], [[Tiêu chuẩn ổn định Nyquist]].
- Thiết bị: [[PLC]] và [[DCS]] là nơi vòng PID thực sự chạy; [[SCADA và HMI]] hiển thị SP/PV/MV; [[Cảm biến – cơ cấu chấp hành]] là cặp biến đổi vật lý hai đầu vòng; [[Biến tần (VFD)]] hiện thực vòng tốc độ/mô-men.
- Thực tế: điều hoà nhiệt độ phòng, cruise control ô tô, mức dung dịch trong bồn, nhiệt độ lò hơi. An toàn: vòng điều khiển phản hồi **không** là lớp an toàn; khoá liên động/dừng khẩn cấp là [[An toàn máy (interlock, emergency stop)]] tách riêng và độc lập.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Tăng gain cho tới khi hệ rung**: thay vì dừng ở độ dự trữ ổn định (GM/PM), người chỉnh thực nghiệm dễ đẩy gain quá ngưỡng rồi kết luận "PID dở".
- **Bỏ qua bão hoà và trễ**: mô hình tuyến tính không thấy van đã mở 100% hay cảm biến phản hồi chậm; hậu quả là [[Integral windup]] hoặc dao động khó hiểu — cần [[Anti-windup]] và [[Smith predictor]] khi trễ lớn.
- **Nhầm phản hồi với bù trước**: thêm [[Feed forward]] không thay thế được vòng phản hồi (mô hình sai là lệch), và thêm phản hồi không thay thế được bù trước khi nhiễu đo được lớn.
- **Chỉ tối ưu một mục tiêu**: chỉnh theo bám đặt nhanh nhưng chống nhiễu kém (hoặc ngược lại) vì hai mục tiêu dùng chung một bậc tự do; muốn tách chúng cần cấu trúc 2 bậc tự do hoặc setpoint weighting.

Câu hỏi tự kiểm: (1) Vì sao phản hồi sửa được nhiễu mà không cần biết nguyên nhân? (2) Vì sao $S+T=1$ thể hiện đánh đổi không thể tránh giữa chống nhiễu và bám đặt? (3) Khi nào nên thêm [[Feed forward]] thay vì chỉ tăng gain?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** [[Integral windup]], [[Feed forward]], [[Gain scheduling]], [[Điều khiển tầng (cascade control)]], [[Phương pháp Ziegler–Nichols]], [[Anti-windup]]
* **Khái niệm liên quan (Related):** [[PLC]], [[DCS]]

## Ghi nguồn

- **Wikipedia:** [Control theory](https://en.wikipedia.org/wiki/Control_theory)
- **Wikipedia:** [PID controller](https://en.wikipedia.org/wiki/PID_controller)
- **Wikipedia:** [Negative feedback](https://en.wikipedia.org/wiki/Negative_feedback)
- **Ứng dụng trong vault:** [[PID_controller]] — PID là bộ điều khiển phản hồi phổ biến nhất.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
