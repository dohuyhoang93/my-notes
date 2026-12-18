---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261211000005"
name: "Biến đổi Laplace"
skos:prefLabel: "Biến đổi Laplace"
skos:altLabel:
  - "Laplace transform"
skos:definition: "Phép biến đổi tích phân chuyển hàm thời gian sang miền phức, dùng để giải phương trình vi phân và biểu diễn hệ tuyến tính bằng hàm truyền."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-18T09:00:00+07:00"
inLanguage: "vi"
keywords:
  - laplace
  - transform
  - math
tags:
  - laplace
  - transform
  - math
source: "https://en.wikipedia.org/wiki/Laplace_transform"
creativeWorkStatus: "seed"
---

# Biến đổi Laplace

## Định nghĩa cốt lõi (Definition)

**Biến đổi Laplace** một phía gán cho hàm thời gian $f(t)$ (xét với $t \ge 0$) một hàm của biến phức $s = \sigma + j\omega$:

$$F(s) = \mathcal{L}\{f(t)\} = \int_0^\infty f(t)\,e^{-st}\,\mathrm{d}t.$$

Điểm mạnh cốt lõi nằm ở ba định lý: đạo hàm thành phép nhân với $s$, cụ thể $\mathcal{L}\{f'\} = sF(s) - f(0)$; tích phân thành phép chia cho $s$; và tích chập thành phép nhân $\mathcal{L}\{f * g\} = F(s)G(s)$. Nhờ đó [[Hàm truyền]] và [[Lý thuyết điều khiển cổ điển]] làm việc bằng đại số đa thức thay vì giải phương trình vi phân.

## Trực giác & ẩn dụ

Ẩn dụ khớp nhất: **bảng logarit**. Logarit biến phép nhân thành phép cộng; biến đổi Laplace biến việc giải phương trình vi phân (đạo hàm, tích phân) thành việc giải phương trình đại số (nhân, chia đa thức). Sau khi tìm ra $Y(s)$, ta tra ngược về miền thời gian như lấy $10^x$ để đưa kết quả logarit về số thật.

Vì sao khớp: hạt nhân $e^{-st}$ là **hàm riêng** của toán tử đạo hàm — $\frac{\mathrm{d}}{\mathrm{d}t}e^{st} = s\,e^{st}$. Trong "tọa độ" các hàm mũ, đạo hàm chỉ còn là phép nhân với số phức $s$.

Chỗ chưa khớp: bảng logarit chỉ có một nghĩa, còn $F(s)$ chỉ xác định duy nhất $f(t)$ khi biết miền hội tụ (ROC); không phải mọi tín hiệu đều có biến đổi, và biến đổi ngược nói chung cần tích phân Bromwich hoặc tra bảng — "phép tra ngược" không luôn dễ như mũ.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| Toán giải tích | Tích phân suy rộng với hạt nhân $e^{-st}$; các định lý tuyến tính, đạo hàm, tích chập; điều kiện hội tụ | $\mathcal{L}\{e^{-at}\} = \dfrac{1}{s+a}$ với $\operatorname{Re}(s) > -a$ |
| Đại số | Biến ODE thành đa thức hữu tỉ; phân tích thành phân thức đơn giản; đọc cực và zero | $\mathcal{L}\{f'\} = sF(s) - f(0)$; bảng tra $1$, $t$, $\sin\omega t$, $e^{-at}$ |
| Cơ chế điều khiển | Định nghĩa $G(s)=Y(s)/U(s)$; tích phân $1/s$; trễ $e^{-sT}$ | Khâu I của PID có hàm truyền $K_i/s$ |
| Hệ thật | Mạch RC, động cơ DC, lò nhiệt, băng tải | Đáp ứng bậc một theo hằng số thời gian $\tau$ |
| Trong vault | [[Lý thuyết điều khiển cổ điển]] → **Biến đổi Laplace** → [[Hàm truyền]] → [[Tiêu chuẩn ổn định Nyquist]] | [[PID_controller]], [[MOC - Điều khiển học và Tự động hoá]] |

## Ví dụ dẫn chứng (worked example)

**Ví dụ minh hoạ tự chế.** Xét lò gia nhiệt xấp xỉ bậc một: $\tau \dfrac{\mathrm{d}y}{\mathrm{d}t} + y = K u(t)$, với $\tau = 2\,\mathrm{s}$, $K = 3$, $y(0)=0$. Cho đầu vào bậc thang đơn vị $u(t)=1$, tức $U(s)=1/s$.

1. Lấy Laplace hai vế với $\mathcal{L}\{y'\} = sY(s) - y(0) = sY(s)$:
   $\tau s Y(s) + Y(s) = K/s \;\Rightarrow\; Y(s) = \dfrac{K}{s(\tau s + 1)}$.
2. Tách phân thức: $\dfrac{K}{s(\tau s+1)} = \dfrac{K}{s} - \dfrac{K}{s + 1/\tau}$.
3. Tra ngược: $y(t) = K\left(1 - e^{-t/\tau}\right) = 3\left(1 - e^{-t/2}\right)$.
4. Kiểm bằng số: tại $t = \tau = 2\,\mathrm{s}$, $y = 3(1-e^{-1}) = 1{,}896$ — đúng $63{,}2\%$ giá trị xác lập; tại $t = 4\tau = 8\,\mathrm{s}$, $y = 3(1-e^{-4}) = 2{,}945$ (98,2%). Hằng số thời gian $\tau$ và hệ số $K$ hiện ngay trên $Y(s)/U(s) = 3/(2s+1)$.

Nếu điều kiện đầu khác 0, định lý đạo hàm vẫn xử lý được: $y' + 2y = 0$, $y(0)=5$ cho $sY - 5 + 2Y = 0 \Rightarrow Y = 5/(s+2) \Rightarrow y(t)=5e^{-2t}$ — khớp với cách tách biến.

## So sánh & phân biệt

| | Biến đổi Laplace | Biến đổi Fourier | Biến đổi z |
|---|---|---|---|
| Miền | $s = \sigma + j\omega$ (liên tục) | $j\omega$ (trục ảo) | $z = e^{sT}$ (rời rạc) |
| Đối tượng | Tín hiệu/hệ nhân quả, kể cả quá độ và bất ổn | Tín hiệu năng lượng hữu hạn / phổ tần số | Hệ và tín hiệu rời rạc (lấy mẫu) |
| Mạnh ở | Điều kiện đầu, đạo hàm, tích chập, ổn định qua cực | Phổ tần số, lọc, tín hiệu ổn định/tuần hoàn | Phương trình sai phân, vi điều khiển, PLC |
| Khi nào dùng | Giải ODE, dựng [[Hàm truyền]] | Phân tích tần số (Bode, [[Tiêu chuẩn ổn định Nyquist]]) | Hiện thực số của bộ điều khiển |

Hiểu lầm thường gặp: đồng nhất $s$ với $j\omega$. Thực tế $G(j\omega) = G(s)\big|_{s=j\omega}$ chỉ là **đáp ứng tần số** (trạng thái xác lập hình sin) khi hệ ổn định; thông tin về quá độ và tăng/giảm mũ nằm ở phần thực của cực. Một hiểu lầm khác: dùng $\mathcal{L}\{f'\} = sF(s)$ mà quên trừ $f(0)$ — với bài toán khởi động hoặc có nhiễu, sai sót này cho kết quả sai hoàn toàn.

## Ứng dụng trong vault & thực tế

- [[Hàm truyền]]: $G(s)=Y(s)/U(s)$ chỉ tồn tại nhờ định lý tích chập; [[PID_controller]] viết $C(s) = K_p + K_i/s + K_d s$ — khâu tích phân chính là $1/s$.
- [[Lý thuyết điều khiển cổ điển]] và [[Tiêu chuẩn ổn định Nyquist]]: đường Nyquist là ảnh của $G(s)$ trên trục $j\omega$; ổn định đọc từ vị trí cực trong mặt phẳng $s$.
- [[Dead time]]: trễ thuần có Laplace $e^{-sT}$, không phải hàm hữu tỉ nên phải xấp xỉ Padé khi làm đại số; [[Smith predictor]] bù nó bằng mô hình nội.
- [[Bộ điều khiển trạng thái (state-space)]]: lấy Laplace của $\dot x = Ax + Bu$ cho $(sI-A)^{-1}$, nối không gian trạng thái về lại hàm truyền.
- Thực tế nhà máy: [[PLC]] và [[DCS]] hiện thực PID rời rạc (xấp xỉ $1/s$ bằng tích phân số); hiểu Laplace giúp đọc đúng lý do chọn chu kỳ lấy mẫu và công thức Tustin.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Bỏ qua miền hội tụ (ROC)**: hai hàm thời gian khác nhau có thể cùng biểu thức $F(s)$; trong điều khiển nhân quả, ta ngầm định ROC nằm bên phải mọi cực.
- **Quên điều kiện đầu** khi dùng $sF(s)$ cho đạo hàm, hoặc quên rằng [[Hàm truyền]] định nghĩa với điều kiện đầu bằng 0.
- **Coi Laplace là Fourier**: bỏ mất phần thực của cực thì không đánh giá được tốc độ tắt và ổn định.
- **Nghĩ $e^{-sT}$ là đa thức**: nó là hàm siêu việt, làm hệ có vô hạn "cực" trên lý thuyết.

Câu hỏi tự kiểm: (1) Vì sao đạo hàm thành phép nhân với $s$, và số hạng nào xuất hiện khi $f(0)\neq 0$? (2) Cực nằm nửa mặt phẳng phải của $s$ nói lên điều gì về tín hiệu thời gian? (3) Vì sao tín hiệu trễ $u(t-T)$ có Laplace $e^{-sT}U(s)$?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Hàm truyền]]

## Ghi nguồn

- **Wikipedia:** [Laplace transform](https://en.wikipedia.org/wiki/Laplace_transform)
- **Wolfram MathWorld:** [Laplace Transform](https://mathworld.wolfram.com/LaplaceTransform.html)
- **Ứng dụng trong vault:** [[PID_controller]] — dùng để suy ra hàm truyền của bộ điều khiển.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
