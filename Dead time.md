---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180059"
name: "Dead time"
skos:prefLabel: "Dead time"
skos:altLabel:
  - "Transport delay"
  - "Thời gian trễ chết"
  - "Thời gian trễ vận chuyển"
skos:definition: "Thời gian trễ thuần giữa lúc tác động điều khiển thay đổi và lúc cảm biến thấy thay đổi, biểu diễn bằng khâu e^{-sT} trong hàm truyền; còn gọi là transport delay."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Smith predictor]]"
  - "[[Độ trễ]]"
  - "[[Hàm truyền]]"
  - "[[Lý thuyết điều khiển cổ điển]]"
dateCreated: "2026-12-17T18:00:59+07:00"
dateModified: "2026-12-18T09:42:00+07:00"
inLanguage: "vi"
keywords:
  - dead-time
  - transport-delay
  - process-control
  - time-delay
tags:
  - dead-time
  - transport-delay
  - process-control
  - time-delay
source: "https://en.wikipedia.org/wiki/Dead_time"
creativeWorkStatus: "growing"
---

# Dead time

## Định nghĩa cốt lõi (Definition)

**Dead time** (thời gian trễ chết, *transport delay*, *pure time delay*) là khoảng thời gian $L$ trôi qua giữa lúc tín hiệu vào của đối tượng thay đổi và lúc cảm biến **bắt đầu** thấy tín hiệu ra thay đổi. Trong miền Laplace nó là khâu $e^{-sL}$ (thuần trễ, không khuếch đại, không làm mềm): đối tượng điển hình có dạng $G_p(s) = G_0(s)\,e^{-sL}$, và với đầu vào bậc thang thì đầu ra **giữ nguyên giá trị cũ suốt $L$ giây** rồi mới bắt đầu chuyển động theo đúng đường cong của $G_0$. Nguồn gốc vật lý là tốc độ hữu hạn: vật liệu trên băng tải, chất lỏng trong đường ống, khí trong ống dẫn, hoặc thời gian vận chuyển mẫu tới máy phân tích bù trực tuyến. $e^{-sL}$ có biên độ 1 ở mọi tần số và pha $-\omega L$ — trừ pha tỉ lệ thuận với tần số, không có giới hạn; đó là lý do nó nguy hiểm cho vòng kín hơn một khâu quán tính.

## Trực giác & ẩn dụ

**Ẩn dụ ống nước tưới vườn.** Bạn mở van ở đầu ống; nước ở ngay van chảy ngay, nhưng đầu tưới cách đó 20 m phải chờ đúng thời gian nước chảy hết đoạn ống rồi mới ướt. Mở van thêm trong lúc "vẫn chưa thấy nước" không làm nước tới sớm hơn — chỉ làm **khi nước tới thì nhiều hơn dự kiến**. Ẩn dụ khớp ở cấu trúc: thông tin phản hồi bị dịch trễ nguyên khối, còn bản thân tín hiệu không bị bóp méo.

**Chỗ ẩn dụ chưa khớp:** (1) trong ống thật, dòng chảy rối và khuếch tán làm sườn bậc thang bị nhoè — trễ chết đi kèm khâu quán tính chứ không tách bạch; (2) áp suất truyền đi gần như tức thời, thứ bị trễ là *nhiệt độ* hoặc *nồng độ* của khối vật chất; (3) tín hiệu điện trong dây dẫn hầu như không có dead time, nhưng bộ đệm truyền thông, chu kỳ quét [[PLC]] hoặc mẫu máy phân tích lại cộng thêm dead time "kỹ thuật số" không nhìn thấy bằng mắt.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đối tượng |
|---|---|---|
| Lý thuyết LTI | $e^{-sL}$ là hàm siêu việt, không phân thức hữu tỉ; xấp xỉ Padé bậc 1: $e^{-sL} \approx \dfrac{1 - sL/2}{1 + sL/2}$ (dùng được khi $\omega L \lesssim 1$ rad) | [[Hàm truyền]], [[Biến đổi Laplace]] |
| Ổn định | Pha trễ $-\omega L$ tiêu hết dự trữ pha ở tần số $\omega \approx \pi/(2L)$ trở lên; "trần" băng thông vòng kín cỡ $\omega_c \lesssim \text{dự trữ pha}/L$ | [[Tiêu chuẩn ổn định Nyquist]], [[Lý thuyết điều khiển cổ điển]] |
| Thiết kế | Giảm $L$ vật lý (đặt cảm biến gần, bù trừ, đo nhiệt độ thành ống), hoặc bù bằng mô hình: [[Smith predictor]], [[Feed forward]], [[Điều khiển tầng (cascade control)]] | [[PID_controller]], [[Phương pháp Ziegler–Nichols]] |
| Thiết bị & vận hành | Cộng thêm trễ chu kỳ quét, trễ truyền thông, trễ van; nhận diện $L$ từ đáp ứng bậc thang (đường tiếp tuyến tại điểm uốn cắt mức ban đầu) | [[PLC]], [[DCS]], [[Cảm biến – cơ cấu chấp hành]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu làm tròn.)*

1. **Đo $L$ từ vật lý.** Băng tải dài 12 m, tốc độ 0,4 m/s → $L = 12/0{,}4 = 30$ s. Đường ống tiết diện 5 cm² = $5 \times 10^{-4}$ m², dài 20 m → thể tích $0{,}01$ m³ = 10 L; lưu lượng 0,5 L/s → $L = 10/0{,}5 = 20$ s. Nếu lưu lượng giảm còn 0,25 L/s, $L$ tăng gấp đôi lên 40 s — **trễ chết phụ thuộc điểm làm việc**.
2. **Vòng chỉ có trễ thuần và khâu P.** Phương trình $1 + K_c e^{-sL} = 0$ cho $K_c e^{-j\omega L} = -1$: phải có $K_c = 1$ và $\omega L = \pi$. Vậy với $K_c < 1$ hệ ổn định; $K_c = 1$ dao động duy trì với chu kỳ $2\pi/\omega = 2L$ (với $L = 20$ s → chu kỳ 40 s); $K_c > 1$ mất ổn định. Đây là giới hạn lý thuyết đẹp nhưng bi quan vì đối tượng thật còn có quán tính làm suy giảm biên độ.
3. **Thêm quán tính.** Với $G_p(s) = 2e^{-20s}/(10s+1)$, muốn biên dự trữ pha 60° thì pha tại tần số cắt phải là $-120° = -2{,}094$ rad: $\arctan(10\omega) + 20\omega = 2{,}094$. Thử $\omega = 0{,}073$ rad/s: $\arctan(0{,}73) = 36{,}1° = 0{,}631$ rad và $20\omega = 1{,}46$ rad → tổng $2{,}091$ rad ≈ 120°. Tại đó $\lvert G_0(j\omega)\rvert = 2/\sqrt{1 + 0{,}73^2} = 2/1{,}238 = 1{,}615$, nên $K_c \le 1/1{,}615 \approx 0{,}62$. Con số 0,62 này là mốc so sánh trực tiếp với $K_c = 2{,}5$ khi có [[Smith predictor]] — chính chênh lệch "trần gain do trễ" mà Smith predictor gỡ bỏ.

## So sánh & phân biệt

| Tiêu chí | Dead time ($e^{-sL}$) | Khâu quán tính bậc một ($1/(Ts+1)$) | "Độ trễ" trong tư duy hệ thống |
|---|---|---|---|
| Bản chất | Không có phản ứng gì trong $L$ giây, sau đó đáp ứng đúng như không trễ | Đáp ứng bắt đầu ngay, tăng dần theo hàm mũ | Độ trễ thông tin/phản hồi nói chung: đo, ra quyết định, vận chuyển, phản hồi |
| Đáp ứng bậc thang | Phẳng ở giá trị cũ, gãy khúc tại $t = L$ | Dốc tại $t = 0$, tiệm cận dần | Tùy hệ |
| Miền tần số | Biên độ = 1, pha $-\omega L$ không giới hạn | Biên độ giảm, pha từ $0$ tới $-90°$ | Định tính |
| Cách đối phó | Không tăng gain được; cần mô hình dự báo, feed forward, hoặc giảm $L$ vật lý | Tăng gain/khâu I để bù; ổn định dễ hơn | Giảm độ dài vòng phản hồi, dự báo |

**Hiểu lầm thường gặp:** (a) "Dead time chỉ là cảm biến chậm, lọc nhiễu là hết" — lọc chỉ thêm quán tính, không dịch được khối thời gian; (b) "Khâu D dự báo nên bù được trễ chết" — D cho tối đa ~90° vượt pha và khuếch đại nhiễu, trong khi pha của $e^{-sL}$ giảm mãi không có trần; (c) "Ở trạng thái xác lập dead time không ảnh hưởng nên bỏ qua" — đúng ở xác lập, sai ở mọi quá trình động; (d) "Trễ chết luôn là hằng số" — trong ống dẫn hoặc băng tải nó thay đổi theo lưu lượng/tốc độ.

## Ứng dụng trong vault & thực tế

- Là khái niệm nền của [[MOC - Điều khiển học và Tự động hoá]]; nối trực tiếp với [[Smith predictor]] (cấu trúc bù), [[Hàm truyền]] (vị trí của $e^{-sL}$), [[PID_controller]] (mục "Hạn chế": trễ chết lớn làm PID kém hiệu quả).
- Trong nhà máy: đặt cảm biến nhiệt độ sát thành ống thay vì nhúng sâu giữa dòng; dùng phép đo bù (compensated temperature) để ước lượng nhiệt độ trước khi trễ; tách vòng điều khiển tầng để vòng trong "kịp" trước khi trễ lan tới biến chính.
- Liên hệ với [[Phương pháp Ziegler–Nichols]]: phương pháp đường phản ứng (reaction curve) đọc $L$ và $T$ chính từ dấu hiệu trễ chết trên đồ thị đáp ứng bậc thang.
- Nối sang tư duy hệ thống: [[Độ trễ]] và [[Vòng phản hồi]] — cùng hiện tượng nhưng nhìn ở tầng định tính; [[Động lực học hệ thống]] gọi hiện tượng "can thiệp mạnh tay vì chưa thấy kết quả" là dao động do trễ.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm dead time với hằng số thời gian:** dead time không làm mềm đáp ứng, nó dịch cả đường cong sang phải; nhầm lẫn này dẫn tới chẩn đoán sai (tưởng "hệ chậm" nên tăng gain).
- **Đo $L$ một lần rồi cố định mãi:** ở hệ có lưu lượng biến thiên, $L$ thay đổi 20–100%; mô hình [[Smith predictor]] và feed forward đều mất hiệu lực nếu bảng trễ không được cập nhật.
- **Bỏ qua dead time trong vòng số:** chu kỳ lấy mẫu $\Delta t$ quá lớn (gần bằng $L$) làm trễ chết "lượng tử hoá" thành bội số của $\Delta t$, cộng thêm trễ pha không mong muốn; quy tắc thực dụng $\Delta t \le 0{,}1L$ (và nhỏ hơn nhiều so với hằng số thời gian trội).
- **Dùng khâu D để chống trễ:** D chỉ hiệu quả khi nhiễu thấp và trễ nhỏ; với $L$ lớn nó chỉ đẩy nhanh mất ổn định.

Câu hỏi tự kiểm: (1) Vì sao $e^{-sL}$ có biên độ 1 nhưng vẫn phá ổn định, còn $1/(Ts+1)$ thì không? (2) Với vòng chỉ có trễ thuần và khâu P, hãy chứng minh $K_c = 1$ là biên giới và chu kỳ dao động là $2L$. (3) Băng tải chạy chậm còn một nửa thì $L$, $K$, $T$ trong mô hình FOPDT thay đổi thế nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Smith predictor]], [[Độ trễ]], [[Hàm truyền]], [[Lý thuyết điều khiển cổ điển]]

## Liên kết trong vault

- [[Smith predictor]]
- [[Hàm truyền]]
- [[PID_controller]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Dead_time>
- **Liên kết trong vault:** [[Smith predictor]]
- **Liên kết trong vault:** [[Hàm truyền]]
- **Liên kết trong vault:** [[PID_controller]]
