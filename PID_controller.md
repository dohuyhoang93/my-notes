---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:TechArticle"
identifier: "20261211000001"
name: "PID controller"
alternateName:
  - "Bộ điều khiển PID"
  - "Proportional–integral–derivative controller"
  - "Bộ điều khiển ba khâu"
genre: "Industrial Automation & Lean"
about:
  - "Điều khiển phản hồi"
  - "Lý thuyết điều khiển cổ điển"
  - "Phương pháp Ziegler–Nichols"
mentions:
  - "[[Điều khiển phản hồi]]"
  - "[[Lý thuyết điều khiển cổ điển]]"
  - "[[Hàm truyền]]"
  - "[[Biến đổi Laplace]]"
  - "[[Tiêu chuẩn ổn định Nyquist]]"
  - "[[Integral windup]]"
  - "[[Feed forward]]"
  - "[[Gain scheduling]]"
  - "[[Điều khiển tầng (cascade control)]]"
  - "[[Smith predictor]]"
  - "[[Phương pháp Ziegler–Nichols]]"
  - "[[PLC]]"
  - "[[DCS]]"
isPartOf:
  - "[[MOC - Điều khiển học và Tự động hoá]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-15T14:13:00+07:00"
inLanguage: "vi"
keywords:
  - pid
  - control-theory
  - feedback
  - loop-tuning
tags:
  - pid
  - control-theory
  - feedback
  - loop-tuning
source: "https://en.wikipedia.org/wiki/PID_controller"
creativeWorkStatus: "growing"
---

# PID controller

> [!abstract] Tóm tắt
> **PID controller** (bộ điều khiển **tỷ lệ – tích phân – vi phân**, *proportional–integral–derivative*), còn gọi là **bộ điều khiển ba khâu** (*three-term controller*), là cơ chế điều khiển phản hồi vòng kín phổ biến nhất trong công nghiệp. Bộ điều khiển liên tục tính sai số $e(t)$ giữa **giá trị đặt** (setpoint, SP) và **giá trị đo của biến quá trình** (process variable, PV), rồi tạo tín hiệu điều khiển $u(t)$ từ tổng của ba thành phần: **P** phản ứng với sai số *hiện tại*, **I** tích lũy sai số *quá khứ* để triệt tiêu sai lệch tĩnh, **D** dự báo *xu hướng tương lai* của sai số để giảm vọt lố và tăng độ ổn định.[^wiki][^ni]

---

## Nguyên lý hoạt động

Trong vòng lặp phản hồi ([[Điều khiển phản hồi]]), với $r(t)$ là setpoint và $y(t)$ là giá trị đo:

$$
e(t) = r(t) - y(t)
$$

Bộ điều khiển cực tiểu hóa sai số theo thời gian bằng cách điều chỉnh **biến thao tác** $u(t)$ (manipulated variable — độ mở van, dòng điện động cơ, công suất gia nhiệt…):[^wiki]

- **P (Proportional):** ngõ ra tỷ lệ với sai số hiện tại. Dùng P đơn thuần sẽ luôn còn **sai lệch tĩnh** (offset), vì cần sai số khác 0 để tạo ngõ ra.[^wiki]
- **I (Integral):** tích phân sai số theo thời gian, xử lý phần sai lệch dư mà P không triệt tiêu được; khi sai số về 0 thì khâu I ngừng tăng.[^wiki]
- **D (Derivative):** phản ứng với *tốc độ biến thiên* của sai số — còn gọi là "anticipatory control"; sai số biến thiên càng nhanh, tác động hãm càng mạnh.[^wiki]

> [!info] Chiều tác động (direct / reverse acting)
> Mô hình chuẩn dùng chiều *direct*: sai số dương tăng → ngõ ra tăng. Một số cơ cấu chấp hành yêu cầu chiều *reverse* (ví dụ van nước làm mát mở 100% khi tín hiệu điều khiển là 0% để bảo đảm fail-safe).[^wiki]

Việc cân bằng ba thành phần bằng cách chọn các hệ số $K_p, K_i, K_d$ gọi là **chỉnh định** (*loop tuning*) — xem [[#Chỉnh định tham số (loop tuning)]].[^wiki]

---

## Phương trình điều khiển

### Dạng song song (parallel / ideal form)

$$
u(t) = K_p\,e(t) + K_i \int_0^t e(\tau)\,\mathrm{d}\tau + K_d\,\frac{\mathrm{d}e(t)}{\mathrm{d}t}
$$

với $K_p, K_i, K_d \ge 0$ lần lượt là hệ số khuếch đại của khâu tỷ lệ, tích phân, vi phân.[^wiki]

Hàm truyền trong miền Laplace ([[Biến đổi Laplace]], [[Hàm truyền]]):

$$
C(s) = K_p + \frac{K_i}{s} + K_d\,s = \frac{K_d s^2 + K_p s + K_i}{s}
$$

Đây là dạng tổng quát, linh hoạt nhất nhưng các tham số ít mang ý nghĩa vật lý trực quan; thường dùng trong phân tích lý thuyết.[^wiki]

### Dạng chuẩn (standard / ISA form)

$$
u(t) = K_p \left( e(t) + \frac{1}{T_i} \int_0^t e(\tau)\,\mathrm{d}\tau + T_d\,\frac{\mathrm{d}e(t)}{\mathrm{d}t} \right)
$$

với **thời gian tích phân** $T_i = K_p / K_i$ và **thời gian vi phân** $T_d = K_d / K_p$.[^wiki]

Ý nghĩa vật lý: khâu D "dự đoán" sai số sau $T_d$ giây (giả sử xu hướng không đổi); khâu I bù đắp tổng sai số quá khứ với mục tiêu triệt tiêu chúng trong $T_i$ giây. Đây là dạng phổ biến nhất trong thiết bị công nghiệp và trong các thuật toán tuning.[^wiki]

### Dạng nối tiếp (series / interacting form)

$$
C(s) = K_c \left( 1 + \frac{1}{\tau_i s} \right) \left( \tau_d s + 1 \right)
$$

tương đương dạng chuẩn với $\alpha = 1 + \tau_d/\tau_i$, khi đó $K_p = K_c\,\alpha$, $T_i = \tau_i\,\alpha$, $T_d = \tau_d/\alpha$. Bản chất là một khâu PI mắc nối tiếp một khâu PD.[^wiki]

### Proportional band (dải tỷ lệ)

Trong thiết bị công nghiệp, gain thường được biểu diễn nghịch đảo dưới dạng **proportional band** $PB = 100/K_p$ — khoảng biến thiên của PV (tính theo % thang đo) làm ngõ ra chạy từ 0% đến 100%. Dải càng hẹp → gain càng cao.[^wiki]

---

## Vai trò của từng khâu P, I, D

Bảng quy tắc kinh nghiệm về ảnh hưởng khi **tăng riêng từng tham số** lên đáp ứng vòng kín:[^ctms]

| Tăng tham số | Rise time (thời gian lên) | Overshoot (vọt lố) | Settling time (thời gian xác lập) | Sai số xác lập (SSE) |
| --- | --- | --- | --- | --- |
| $K_p$ | Giảm | Tăng | Thay đổi ít | Giảm (không triệt tiêu) |
| $K_i$ | Giảm | Tăng | Tăng | **Triệt tiêu** |
| $K_d$ | Thay đổi ít | Giảm | Giảm | Không đổi (về lý thuyết) |

> [!warning] Chỉ là quy tắc gần đúng
> Ba tham số tương tác với nhau nên bảng trên chỉ mang tính định hướng, không phải quy luật độc lập. $K_p$ quá lớn gây dao động và mất ổn định; khâu I tích lũy quá mức gây vọt lố và [[Integral windup]]; khâu D rất nhạy với nhiễu đo nên thực tế thường dùng $T_d$ nhỏ hoặc tắt hẳn (bộ điều khiển **PI** rất phổ biến khi tín hiệu đo nhiễu).[^ni][^wiki]

Các biến thể: đặt tham số không dùng bằng 0 sẽ được bộ điều khiển **P, PI, PD, I**.[^wiki]

---

## Ổn định vòng kín

Với hàm truyền bộ điều khiển $C(s)$ và đối tượng $G(s)$, hàm truyền vòng kín:

$$
H(s) = \frac{C(s)\,G(s)}{1 + C(s)\,G(s)}
$$

Hệ mất ổn định khi $C(s)G(s) = -1$, tức $\lvert C(s)G(s) \rvert = 1$ với pha lệch 180°. Điều kiện đủ thực dụng: giữ $\lvert C(s)G(s) \rvert < 1$ tại các tần số có pha trễ lớn; hình thức tổng quát là [[Tiêu chuẩn ổn định Nyquist]]. Chọn sai các gain (đặc biệt gain quá lớn khi đối tượng có trễ đáng kể) có thể khiến ngõ ra phân kỳ cho tới khi bão hòa hoặc hỏng cơ khí.[^wiki][^fbs2e]

---

## Chỉnh định tham số (loop tuning)

Tuning là đánh đổi giữa các mục tiêu thường mâu thuẫn: đáp ứng nhanh, ít vọt lố, ổn định bền vững (regulation — chống nhiễu) và bám setpoint (command tracking). Chỉ có 3 tham số nhưng tuning là bài toán khó trong thực tế.[^wiki]

### Thử–sai (manual / trial-and-error)

Quy trình thực dụng được NI mô tả:[^ni]

1. Đặt $K_i = K_d = 0$; tăng $K_p$ đến khi vòng lặp bắt đầu dao động, rồi giảm để có đáp ứng nhanh mà ổn định.
2. Tăng khâu I để khử sai lệch tĩnh (đánh đổi: vọt lố tăng).
3. Tăng khâu D để giảm vọt lố, tăng độ "êm" (đánh đổi: nhạy nhiễu).

### Ziegler–Nichols — phương pháp vòng kín (ultimate gain)

Đặt $K_i = K_d = 0$, tăng $K_p$ đến khi ngõ ra dao động **ổn định, đẳng biên** → ghi nhận **gain tới hạn** $K_u$ và **chu kỳ dao động** $T_u$, rồi tra bảng:[^zn-wiki][^zn1942]

| Kiểu điều khiển | $K_p$ | $T_i$ | $T_d$ |
| --- | --- | --- | --- |
| P | $0{,}5K_u$ | – | – |
| PI | $0{,}45K_u$ | $0{,}83T_u$ | – |
| PD | $0{,}8K_u$ | – | $0{,}125T_u$ |
| **PID cổ điển** | $0{,}6K_u$ | $0{,}5T_u$ | $0{,}125T_u$ |
| PID không vọt lố | $0{,}2K_u$ | $0{,}5T_u$ | $0{,}33T_u$ |

Quy đổi sang dạng song song cho PID cổ điển: $K_i = 1{,}2K_u/T_u$, $K_d = 0{,}075K_u T_u$.[^zn-wiki]

Quy tắc cổ điển tạo đáp ứng suy giảm kiểu "quarter-wave decay", thiên về **chống nhiễu tải**, cho gain khá "gắt" và có vọt lố đáng kể.[^zn-wiki]

> [!warning] Rủi ro của Ziegler–Nichols
> Phương pháp này cố tình đưa vòng lặp tới bờ mất ổn định để đo $K_u$ — có thể gây quá trình bị xáo trộn (process upset), không phù hợp với đối tượng có trễ lớn hoặc quy trình không cho phép dao động. Khi đó dùng biến thể ít gắt hơn (Tyreus–Luyben) hoặc phương pháp dựa mô hình.[^wiki][^zn-wiki]

### Ziegler–Nichols — phương pháp vòng hở (reaction curve)

Kích một bước thay đổi ngõ vào, xấp xỉ đối tượng bằng mô hình bậc nhất có trễ (FOPDT): $G(s) = \dfrac{K\,e^{-Ls}}{1 + Ts}$, rồi chọn:[^ah1995][^zn1942]

| Kiểu | $K_p$ | $T_i$ | $T_d$ |
| --- | --- | --- | --- |
| P | $T/(KL)$ | – | – |
| PI | $0{,}9\,T/(KL)$ | $3L$ | – |
| PID | $1{,}2\,T/(KL)$ | $2L$ | $0{,}5L$ |

### Relay autotuning (Åström–Hägglund)

Thay vì đẩy hệ tới mất ổn định, mắc phản hồi **rơ-le** để tạo dao động giới hạn biên độ an toàn; từ biên độ rơ-le $d$ và biên độ dao động $a$ ước lượng gain tới hạn $K_u \approx \dfrac{4d}{\pi a}$, rồi áp dụng bảng kiểu Ziegler–Nichols. Đây là nền tảng của chức năng **autotune** trong bộ điều khiển công nghiệp hiện đại.[^ah1984][^wiki]

### Phương pháp khác và công cụ phần mềm

- **Tyreus–Luyben:** mở rộng của Ziegler–Nichols, cho tham số "êm" hơn.[^wiki]
- **Cohen–Coon:** phù hợp đối tượng bậc nhất có trễ; thực hiện offline.[^wiki]
- **SIMC / Skogestad:** quy tắc giải tích dựa mô hình, rất phổ biến trong điều khiển quá trình.[^skogestad2003]
- **Công cụ chính hãng:** MATLAB/Simulink có `pidtune`, app **PID Tuner**, autotune thời gian thực trên đối tượng thật;[^mw] LabVIEW có **PID Autotuning VI** và **PID Gain Schedule VI**.[^ni]

---

## Hiện thực rời rạc (digital PID)

Trên vi điều khiển/PLC, PID được rời rạc hóa với chu kỳ trích mẫu $\Delta t$. Mã giả dạng "position" kinh điển:[^wiki]

```text
previous_error := 0
integral := 0
loop:
    error      := setpoint − measured_value
    integral   := integral + error × dt
    derivative := (error − previous_error) / dt
    output     := Kp × error + Ki × integral + Kd × derivative
    previous_error := error
    wait(dt)
    goto loop
```

Dạng đệ quy "velocity" (chỉ tính lượng tăng của ngõ ra, tiện cho cộng dồn và xử lý bão hòa), suy từ sai phân lùi:[^wiki]

$$
u[k] = u[k-1] + \left(K_p + K_i\Delta t + \frac{K_d}{\Delta t}\right)e[k] + \left(-K_p - \frac{2K_d}{\Delta t}\right)e[k-1] + \frac{K_d}{\Delta t}\,e[k-2]
$$

> [!tip] Lưu ý khi cài đặt
> - Khi $u$ và $e$ cùng đơn vị: $K_p$ không thứ nguyên, $K_i$ có đơn vị $\mathrm{s}^{-1}$, $K_d$ có đơn vị $\mathrm{s}$.[^wiki]
> - Chu kỳ vòng lặp phải đều và đủ nhanh so với động học đối tượng; `wait(dt)` ngây thơ không bù thời gian tính toán/pre-emption.[^wiki][^ni]
> - Lựa chọn công thức tích phân rời rạc (Forward Euler, Backward Euler, Trapezoidal/Tustin) ảnh hưởng trực tiếp tới độ ổn định và độ bám đáp ứng liên tục — Backward Euler và Trapezoidal luôn rời rạc hóa hệ ổn định thành hệ ổn định.[^mw-pid]

---

## Các cải tiến thực tế

### Chống integral windup

Sau một thay đổi setpoint lớn hoặc khi cơ cấu chấp hành bão hòa, khâu I tiếp tục tích lũy ("windup") gây vọt lố kéo dài. Khắc phục: tạm ngưng tích phân khi bão hòa, giới hạn biên tích phân (clamping), hoặc **back-calculation** — tính ngược khâu I để kéo ngõ ra về biên khả thi.[^wiki][^fbs2e][^ni]

### Lọc khâu vi phân

Khâu D lý tưởng khuếch đại nhiễu tần số cao. Thực tế dùng vi phân có lọc thông thấp bậc nhất; MathWorks mô hình hóa dạng song song với hằng số lọc $T_f$:[^mw-pid][^wiki]

$$
C(s) = K_p + \frac{K_i}{s} + K_d\,\frac{s}{T_f\,s + 1}, \qquad T_f = \frac{T_d}{N}
$$

với $N$ là hệ số lọc (Wikipedia gợi ý khoảng $3 \le N \le 10$).[^wiki]

### Tránh "derivative kick" khi đổi setpoint

Bước nhảy setpoint làm $\mathrm{d}e/\mathrm{d}t$ tăng vọt. Giải pháp: **setpoint ramping** (trượt giá trị đặt), lấy **vi phân theo PV** thay vì theo sai số, hoặc **setpoint weighting** (nhân hệ số 0–1 vào setpoint ở nhánh P và D; riêng nhánh I bắt buộc dùng sai số thật để không sinh sai lệch tĩnh). Hầu hết bộ điều khiển thương mại lấy vi phân theo PV.[^wiki]

### Các bổ sung khác

- **[[Feed forward]]:** cộng thành phần mở vòng dựa tri thức hệ thống (gia tốc, quán tính, nhiễu đo được) — cải thiện đáp ứng mà không ảnh hưởng ổn định.[^wiki]
- **Bumpless transfer:** tính lại bộ tích phân I khi đổi tham số/chế độ để ngõ ra không bị giật.[^wiki][^ni]
- **Deadband ngõ ra:** giảm tần suất tác động cơ cấu (van) để hạn chế mài mòn.[^wiki]
- **[[Gain scheduling]]:** đổi bộ tham số theo vùng làm việc để xử lý phi tuyến.[^wiki][^ni]
- **[[Điều khiển tầng (cascade control)]]:** PID vòng ngoài đặt setpoint cho PID vòng trong nhanh hơn (ví dụ: nhiệt độ bể nước → nhiệt độ thanh gia nhiệt).[^wiki]

---

## Hạn chế

- PID **không bảo đảm** điều khiển tối ưu hay ổn định; tham số chỉnh sai có thể gây mất ổn định.[^wiki]
- Kém hiệu quả với đối tượng có **trễ chết (dead time) lớn** — cần bù lead–lag hoặc [[Smith predictor]].[^wiki][^mw]
- Hoạt động tốt nhất với vòng lặp **tuyến tính và đối xứng**; hệ phi tuyến/bất đối xứng (ví dụ HVAC chỉ sưởi chủ động, làm nguội thụ động) làm giảm chất lượng điều khiển.[^wiki]
- Khâu D nhạy nhiễu đo; nhiều ứng dụng thực tế chỉ dùng PI.[^wiki][^ni]

---

## Lịch sử

- **1868** — James Clerk Maxwell đặt nền tảng lý thuyết ổn định bộ điều tốc trong bài *On Governors*; bộ điều tốc ly tâm của James Watt trước đó chỉ là khâu P và có sai lệch tĩnh theo tải.[^wiki][^bennett1996]
- **1911** — Elmer Sperry chế tạo bộ lái tàu tự động kiểu PID theo trực giác.[^wiki]
- **1922** — **Nicolas Minorsky** lần đầu suy ra luật điều khiển ba khâu bằng phân tích toán học, từ quan sát người lái tàu, cho Hải quân Hoa Kỳ. Thử nghiệm trên USS *New Mexico*: PI cho sai lệch hướng ±2°, thêm D còn ±1/6° — tốt hơn hầu hết thủy thủ lái tay.[^minorsky1922][^wiki]
- **1930s** — Clesson E. Mason (Foxboro) chế tạo bộ điều khiển khí nén "Stabilog" (PI, sau thêm D); chuẩn tín hiệu khí nén 3–15 psi thống trị công nghiệp nhiều thập kỷ.[^wiki][^bennett1996]
- **1942** — John G. Ziegler và Nathaniel B. Nichols công bố *Optimum Settings for Automatic Controllers* trên *Transactions of the ASME*, đưa ra quy tắc chỉnh định mang tên họ.[^zn1942]
- **1950s → nay** — bộ PID điện tử với chuẩn dòng 4–20 mA, rồi chuyển sang phần mềm trong [[PLC]] và [[DCS]]; PID tương tự rời rạc vẫn còn dùng ở các ngách băng thông cao, nhiễu thấp (ví dụ điều khiển laser diode).[^wiki]

---

## Ứng dụng

Điều khiển hầu như mọi đại lượng đo được: nhiệt độ, áp suất, lưu lượng, mức, tốc độ, vị trí, lực, thành phần hóa học…[^wiki][^ni]

> [!example] Cruise control ô tô
> Khi xe lên dốc, nếu giữ nguyên công suất máy thì tốc độ giảm. Bộ PID so sánh tốc độ thực (PV) với tốc độ đặt (SP) và tăng công suất để đưa xe về đúng tốc độ mong muốn, với độ trễ và vọt lố tối thiểu.[^wiki]

Ví dụ khác: cánh tay robot định vị bằng dòng điện động cơ (PV = vị trí, MV = dòng motor);[^wiki] lò gia nhiệt điều khiển nhiệt độ bằng bộ PID + SSR; vòng tốc độ động cơ, vòng vị trí đĩa từ, nguồn điện.[^wiki][^ni]

---

## Ghi chú liên quan

- [[Điều khiển phản hồi]] · [[Lý thuyết điều khiển cổ điển]]
- [[Hàm truyền]] · [[Biến đổi Laplace]] · [[Tiêu chuẩn ổn định Nyquist]]
- [[Integral windup]] · [[Phương pháp Ziegler–Nichols]]
- [[Feed forward]] · [[Điều khiển tầng (cascade control)]] · [[Gain scheduling]] · [[Smith predictor]]
- [[PLC]] · [[DCS]]

---

## Tham khảo

[^wiki]: Wikipedia, "[PID controller](https://en.wikipedia.org/wiki/PID_controller)" (truy cập 2026-12-11). Nguồn chính cho định nghĩa, các dạng phương trình, hiện thực rời rạc, mã giả, các cải tiến thuật toán và lịch sử.

[^zn-wiki]: Wikipedia, "[Ziegler–Nichols method](https://en.wikipedia.org/wiki/Ziegler%E2%80%93Nichols_method)" (truy cập 2026-12-11). Bảng tham số chỉnh định vòng kín và đánh giá quarter-wave decay.

[^zn1942]: Ziegler, J. G.; Nichols, N. B. (1942). "Optimum Settings for Automatic Controllers". *Transactions of the ASME*, **64**, 759–768. [ASME Digital Collection](https://asmedigitalcollection.asme.org/fluidsengineering/article/64/8/759/1155342/Optimum-Settings-for-Automatic-Controllers). Bài báo gốc của phương pháp Ziegler–Nichols.

[^minorsky1922]: Minorsky, N. (1922). "Directional stability of automatically steered bodies". *Journal of the American Society for Naval Engineers*, **34**(2), 280–309. DOI: [10.1111/j.1559-3584.1922.tb04958.x](https://doi.org/10.1111/j.1559-3584.1922.tb04958.x). Bài báo gốc hình thức hóa luật điều khiển ba khâu.

[^ni]: National Instruments, "[The PID Controller & Theory Explained](https://www.ni.com/en/shop/labview/pid-theory-explained.html)" (cập nhật 2025-03-07, truy cập 2026-12-11). White paper chính hãng về vòng kín, thuật ngữ đáp ứng, tuning thử–sai, Ziegler–Nichols và bộ công cụ PID của LabVIEW.

[^mw]: MathWorks, "[What Is PID Control?](https://www.mathworks.com/discovery/pid-control.html)" (truy cập 2026-12-11). Tài liệu chính hãng về vai trò P/I/D, cấu hình khối PID (parallel/standard, anti-windup), PID Tuner và autotune thời gian thực; ví dụ Smith predictor cho trễ lớn.

[^mw-pid]: MathWorks, "[pid — PID controller in parallel form](https://www.mathworks.com/help/control/ref/pid.html)" (tài liệu R2026b, truy cập 2026-12-11). Công thức vi phân có lọc $K_d\,s/(T_f s+1)$, hệ số lọc $N$ của dạng chuẩn (`pidstd`), các công thức tích phân rời rạc ForwardEuler/BackwardEuler/Trapezoidal.

[^fbs2e]: Åström, K. J.; Murray, R. M. *Feedback Systems: An Introduction for Scientists and Engineers*, 2nd ed., Princeton University Press. Chương 11 — "PID Control" (PDF miễn phí do tác giả cung cấp): [FBSwiki](https://fbswiki.org/wiki/index.php/PID_Control).

[^ah1995]: Åström, K. J.; Hägglund, T. (1995). *PID Controllers: Theory, Design, and Tuning*, 2nd ed., ISA (Instrumentation, Systems, and Automation Society). Chuyên khảo chuẩn mực về PID, gồm bảng Ziegler–Nichols vòng hở (reaction curve).

[^ah1984]: Åström, K. J.; Hägglund, T. (1984). "Automatic Tuning of Simple Regulators". *IFAC Proceedings Volumes*, **17**(2), 1867–1872. DOI: [10.1016/S1474-6670(17)61248-5](https://doi.org/10.1016/S1474-6670(17)61248-5). Bài báo gốc của phương pháp relay autotuning.

[^skogestad2003]: Skogestad, S. (2003). "Simple analytic rules for model reduction and PID controller tuning". *Journal of Process Control*, **13**(4), 291–309. DOI: [10.1016/S0959-1524(02)00062-8](https://doi.org/10.1016/S0959-1524(02)00062-8). Quy tắc SIMC.

[^ctms]: University of Michigan, *Control Tutorials for MATLAB and Simulink* — "[Introduction: PID Controller Design](https://ctms.engin.umich.edu/CTMS/index.php?example=Introduction&section=ControlPID)" (truy cập 2026-12-11). Bảng ảnh hưởng của $K_p, K_i, K_d$ lên đáp ứng vòng kín.

[^bennett1996]: Bennett, S. (1996). "A brief history of automatic control". *IEEE Control Systems Magazine*, **16**(3), 17–25. DOI: [10.1109/37.506394](https://doi.org/10.1109/37.506394).