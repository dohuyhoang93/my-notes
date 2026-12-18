---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000006"
name: "Phương pháp Ziegler–Nichols"
skos:prefLabel: "Phương pháp Ziegler–Nichols"
skos:altLabel:
  - "Ziegler–Nichols method"
  - "Chỉnh định Ziegler–Nichols"
skos:definition: "Quy tắc chỉnh định PID cổ điển: phương pháp vòng kín (đẩy hệ đến dao động đẳng biên để đo gain tới hạn Ku và chu kỳ Tu) và phương pháp vòng hở (xấp xỉ đối tượng bằng FOPDT từ curva phản ứng bước)."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Điều khiển phản hồi]]"
skos:narrower: []
skos:related:
  - "[[PID_controller]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-18T09:30:00+07:00"
inLanguage: "vi"
keywords:
  - ziegler-nichols
  - pid-tuning
  - loop-tuning
tags:
  - ziegler-nichols
  - pid-tuning
  - loop-tuning
source: "https://en.wikipedia.org/wiki/Ziegler%E2%80%93Nichols_method"
creativeWorkStatus: "seed"
---

# Phương pháp Ziegler–Nichols

## Định nghĩa cốt lõi (Definition)

**Phương pháp Ziegler–Nichols** là bộ quy tắc chỉnh định PID thực nghiệm do John G. Ziegler và Nathaniel B. Nichols công bố năm 1942 ("*Optimum Settings for Automatic Controllers*", *Transactions of the ASME*). Có hai biến thể:

- **Vòng kín (ultimate gain):** chỉ dùng khâu P, tăng gain tới khi vòng kín dao động đẳng biên (biên độ không đổi); ghi gain tới hạn $K_u$ và chu kỳ dao động $T_u$, rồi tra bảng để chọn $K_p, T_i, T_d$.
- **Vòng hở (reaction curve):** kích một bước nhỏ ở vòng hở, nhận dạng đối tượng bậc nhất có trễ $G(s)=K e^{-Ls}/(Ts+1)$ (FOPDT), rồi chọn tham số theo bảng.

Quy tắc cổ điển nhắm tới đáp ứng suy giảm kiểu "quarter-wave decay" (đỉnh sau bằng khoảng 1/4 đỉnh trước): thiên về chống nhiễu tải, cho gain khá "gắt" và vọt lố đáng kể — là điểm khởi đầu, không phải tối ưu theo nghĩa toán học.

## Trực giác & ẩn dụ

Ẩn dụ: **tiếng rú của micro đặt gần loa**. Khi tăng gain micro tới ngưỡng mà âm thanh vòng lại đủ lớn và ngược pha 180°, hệ tự kêu lên một nốt đều. Ngưỡng đó là $K_u$; chu kỳ nốt rú là $T_u$. Ziegler–Nichols "thử giới hạn chịu đựng" của vòng điều khiển: đẩy tới ngưỡng để đo hai thông số nội tại, rồi lùi về khoảng 60% ($K_p=0{,}6K_u$ cho PID) để vừa nhanh vừa còn ổn định.

Vì sao khớp: tại $K_u$, điểm $-1$ của [[Tiêu chuẩn ổn định Nyquist]] nằm ngay trên đường cong vòng hở, tức $K_u L_0(j\omega_u) = -1$, nên $\omega_u = 2\pi/T_u$. Chỗ chưa khớp: hệ thật có bão hoà, trễ và phi tuyến nên dao động có thể không đều hoặc phá trình; đẩy quá trình tới ngưỡng rú **không an toàn** với nhiều nhà máy, và $K_u, T_u$ phụ thuộc điểm làm việc — vì thế có relay autotuning và các phương pháp ít gắt hơn.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Công thức / ví dụ |
|---|---|---|
| Toán | Điều kiện biên giới ổn định $1+L_0(s)=0$ tại $s=j\omega_u$ | $K_u = 1/\lvert L_0(j\omega_u)\rvert$, $T_u = 2\pi/\omega_u$ |
| Mô hình | Vòng kín: $(K_u,T_u)$; vòng hở: FOPDT $(K,L,T)$ | $G(s)=Ke^{-Ls}/(Ts+1)$ |
| Bảng quy tắc | Vòng kín PID: $K_p=0{,}6K_u$, $T_i=0{,}5T_u$, $T_d=0{,}125T_u$; vòng hở PID: $K_p=1{,}2T/(KL)$, $T_i=2L$, $T_d=0{,}5L$ | Đổi sang dạng song song: $K_i=K_p/T_i$, $K_d=K_pT_d$ |
| Cải tiến | Relay autotune $K_u\approx 4d/(\pi a)$; Tyreus–Luyben, Cohen–Coon, SIMC/Skogestad ít gắt hơn | Tự chỉnh trong [[PLC]]/[[DCS]] |
| Trong vault | [[Điều khiển phản hồi]] → **Phương pháp Ziegler–Nichols** | [[PID_controller]], [[MOC - Điều khiển học và Tự động hoá]] |

## Ví dụ dẫn chứng (worked example)

**Ví dụ minh hoạ tự chế — vòng kín.** Cho đối tượng $G(s)=\dfrac{1}{(s+1)^3}$, phản hồi âm đơn vị, chỉ dùng P gain $K_u$. Phương trình đặc trưng: $(s+1)^3 + K_u = 0$. Tại $K_u=8$: $s^3+3s^2+3s+9 = (s+3)(s^2+3)$ — có hai nghiệm thuần ảo $s=\pm j\sqrt{3}$ và một nghiệm $-3$: vòng kín dao động đẳng biên.

- $\omega_u = \sqrt{3} \approx 1{,}732\ \mathrm{rad/s} \Rightarrow T_u = 2\pi/\omega_u \approx 3{,}628\ \mathrm{s}$ (kiểm: $1 + 8/(1+j\omega)^3 = 0$ tại $\omega=\sqrt{3}$ vì $|1+j\sqrt{3}|^3 = 2^3 = 8$ và pha $-3\cdot 60^\circ = -180^\circ$).
- Tra bảng PID cổ điển: $K_p = 0{,}6K_u = 4{,}8$; $T_i = 0{,}5T_u \approx 1{,}814\ \mathrm{s}$; $T_d = 0{,}125T_u \approx 0{,}454\ \mathrm{s}$.
- Đổi sang dạng song song: $K_i = K_p/T_i = 1{,}2K_u/T_u \approx 2{,}646\ \mathrm{s}^{-1}$; $K_d = K_p T_d = 0{,}075K_uT_u \approx 2{,}177\ \mathrm{s}$.

**Ví dụ minh hoạ tự chế — vòng hở.** Đối tượng FOPDT có $K=2$, $T=10\ \mathrm{s}$, $L=2\ \mathrm{s}$ (từ thí nghiệm bước). Quy tắc PID: $K_p = 1{,}2T/(KL) = 1{,}2\cdot10/(2\cdot2) = 3$; $T_i = 2L = 4\ \mathrm{s}$; $T_d = 0{,}5L = 1\ \mathrm{s}$. Nếu chọn PI thay vì PID: $K_p = 0{,}9T/(KL) = 2{,}25$, $T_i = 3L = 6\ \mathrm{s}$ — êm hơn, phù hợp khi đo nhiễu làm khâu D bất lợi.

## So sánh & phân biệt

| | Ziegler–Nichols vòng kín | Ziegler–Nichols vòng hở | Relay autotuning (Åström–Hägglund) |
|---|---|---|---|
| Thí nghiệm | Vòng kín, chỉ P, tăng gain tới dao động đẳng biên | Vòng hở, kích một bước nhỏ | Vòng kín, mắc rơ-le thay bộ điều khiển |
| Thông số | $K_u, T_u$ | $K, L, T$ của FOPDT | Biên độ rơ-le $d$, biên độ dao động $a$ ⇒ $K_u \approx 4d/(\pi a)$ |
| Rủi ro | Đẩy quá trình tới bờ mất ổn định (process upset) | Bước nhỏ nhưng nhiễu đo làm sai đường tiếp tuyến; cần chế độ tay | Dao động giới hạn nhỏ, an toàn hơn |
| Dùng khi | Đối tượng cho phép dao động thử, ổn định với P | Có thể kích bước an toàn, đường đáp ứng dạng chữ S | Bộ điều khiển công nghiệp hiện đại (autotune) |

Phân biệt với [[PID_controller]]: PID là *cấu trúc* bộ điều khiển cần tham số; Ziegler–Nichols là *quy tắc chọn tham số* cho cấu trúc đó. So với chỉnh thử–sai thủ công, ZN cho điểm xuất phát có hệ thống chỉ trong vài bước nhưng thường "gắt"; Tyreus–Luyben hay SIMC/Skogestad được dùng khi cần êm hơn hoặc có trễ lớn.

**Hiểu lầm thường gặp:** (1) "optimum" trong tên bài báo nghĩa là tối ưu toán học — thực ra chỉ là tiêu chí kinh nghiệm quarter-wave decay; (2) $K_u$ là gain **làm hệ ổn định biên** (dao động đẳng biên), vượt nhẹ sẽ dao động tăng hoặc bão hoà chứ không tức khắc nổ tung; (3) bảng ZN phụ thuộc dạng bộ điều khiển (song song, chuẩn, nối tiếp) — $T_i, T_d$ khác $K_i, K_d$, đổi đơn vị sai là lỗi phổ biến; (4) dùng công thức vòng hở cho quá trình có khâu tích phân hoặc đáp ứng không dạng chữ S.

## Ứng dụng trong vault & thực tế

- Trong vault, note là nhánh con của [[Điều khiển phản hồi]] và là cẩm nang chỉnh định cho [[PID_controller]]: nối trực tiếp với [[Lý thuyết điều khiển cổ điển]], [[Hàm truyền]], [[Tiêu chuẩn ổn định Nyquist]] (điểm $-1$ của vòng hở), và [[Dead time]] (thông số $L$ trong FOPDT).
- Vận hành: sau khi áp tham số ZN cần kiểm tra [[Integral windup]] / [[Anti-windup]] khi van bão hoà, và cân nhắc [[Feed forward]] nếu có nhiễu đo được lớn; vòng nào trễ rất lớn thì ZN không đủ, cần [[Smith predictor]].
- Thiết bị: chức năng autotune có sẵn trong [[PLC]], [[DCS]] và nhiều bộ PID độc lập dùng relay autotuning rồi tra bảng kiểu ZN; [[SCADA và HMI]] hiển thị còn kỹ sư hiệu chỉnh thêm.
- Ứng dụng điển hình: vòng nhiệt độ lò (chậm, dạng FOPDT, thí nghiệm bước hợp lý), vòng lưu lượng (nhanh, ít trễ), vòng mức (tích phân, thận trọng với cả hai phương pháp). Nền cho bản đồ [[MOC - Điều khiển học và Tự động hoá]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Đẩy quá trình thật tới dao động đẳng biên** mà không đánh giá an toàn: có thể gây xáo trộn sản phẩm, quá áp, quá nhiệt hoặc kích hoạt interlock; với quy trình không cho phép dao động hãy chọn phương pháp vòng hở, relay autotune, hoặc chỉnh dựa mô hình.
- **Trộn dạng bộ điều khiển**: dùng $K_p, T_i, T_d$ (dạng chuẩn của ZN) nhưng nạp vào bộ điều khiển cấu hình song song hoặc nối tiếp mà không quy đổi — tương đương nhân/chia sai tham số.
- **Nhận dạng FOPDT kém**: đường đáp ứng không có dạng chữ S, nhiễu đo làm đường tiếp tuyến điểm uốn sai, hoặc chọn bước quá lớn đẩy hệ ra khỏi miền tuyến tính; $L$ bị ước lượng quá nhỏ sẽ cho gain quá cao.
- **Dừng ở ZN "gắt"**: quarter-wave decay vẫn còn 25% đỉnh sau nên nhiều vòng cần giảm thêm gain hoặc dùng Tyreus–Luyben/SIMC; ZN chỉ là điểm xuất phát, phải đo đáp ứng thực tế rồi tinh chỉnh, kiểm tra cả chống nhiễu và bão hoà.

Câu hỏi tự kiểm: (1) Vì sao chỉ P gain tới $K_u$ lại cho dao động hình sin chu kỳ $T_u$? (2) "Quarter-wave decay" nghĩa là gì và vì sao nó không phải tối ưu? (3) Khi nào chọn phương pháp vòng hở thay vì vòng kín, và cần kiểm tra gì ở dữ liệu bước trước khi tra bảng?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Điều khiển phản hồi]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[PID_controller]]

## Ghi nguồn

- **Wikipedia:** [Ziegler–Nichols method](https://en.wikipedia.org/wiki/Ziegler%E2%80%93Nichols_method)
- **Wikipedia:** [PID controller](https://en.wikipedia.org/wiki/PID_controller)
- **Bài báo gốc:** Ziegler, J. G.; Nichols, N. B. (1942), [Optimum Settings for Automatic Controllers](https://asmedigitalcollection.asme.org/fluidsengineering/article/64/8/759/1155342/Optimum-Settings-for-Automatic-Controllers), *Transactions of the ASME* **64**, 759–768.
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Chỉnh định tham số".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
