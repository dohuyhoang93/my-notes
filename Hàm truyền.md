---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261211000004"
name: "Hàm truyền"
skos:prefLabel: "Hàm truyền"
skos:altLabel:
  - "Transfer function"
skos:definition: "Tỉ số giữa biến đổi Laplace của tín hiệu ra và tín hiệu vào của hệ tuyến tính bất biến theo thời gian, với điều kiện đầu bằng 0."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Biến đổi Laplace]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-18T09:05:00+07:00"
inLanguage: "vi"
keywords:
  - transfer-function
  - laplace
  - lti
tags:
  - transfer-function
  - laplace
  - lti
source: "https://en.wikipedia.org/wiki/Transfer_function"
creativeWorkStatus: "seed"
---

# Hàm truyền

## Định nghĩa cốt lõi (Definition)

Với hệ tuyến tính bất biến theo thời gian (LTI), một đầu vào $u(t)$ và một đầu ra $y(t)$, **hàm truyền** là tỉ số biến đổi Laplace của đầu ra trên đầu vào với **điều kiện đầu bằng 0**:

$$G(s) = \frac{Y(s)}{U(s)} = \mathcal{L}\{h(t)\} = \frac{b_m s^m + \dots + b_1 s + b_0}{a_n s^n + \dots + a_1 s + a_0},$$

trong đó $h(t)$ là đáp ứng xung. Nó đóng gói toàn bộ "tính cách" vào–ra của hệ: mẫu số cho biết hệ tự dao động thế nào (**cực** — pole), tử số cho biết tín hiệu vào được truyền qua kênh nào (**zero**). Với hệ vật lý nhân quả, bậc tử không vượt bậc mẫu ($n \ge m$, hệ proper).

## Trực giác & ẩn dụ

Ẩn dụ: hàm truyền như **bộ equalizer** của dàn âm thanh. Mỗi tần số đi vào bị nhân bởi một độ lợi và xoay pha; $G(j\omega)$ chính là bảng chỉnh của equalizer. Với hệ LTI, mọi tín hiệu vào đều bị "cân" theo đúng một đặc tuyến tần số đó, nhờ tích chập $y = h * u$ trở thành phép nhân $Y(s)=G(s)U(s)$.

Vì sao khớp: chỉ cần biết đặc tuyến (tử số và mẫu số) là dự đoán được đáp ứng với bất kỳ tín hiệu vào nào, giống nghe đặc tuyến một bộ lọc là đoán được nó sẽ làm gì với bài hát. Chỗ chưa khớp: equalizer chỉ mô tả trạng thái dừng hình sin; hàm truyền bỏ qua điều kiện đầu và trạng thái nội bộ, không áp dụng cho hệ phi tuyến (đặc tuyến đổi theo biên độ và điểm làm việc), và với hệ đa biến thì "bảng chỉnh" phải là ma trận.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| Toán | Hệ LTI: $y = h * u$; Laplace cho $G(s)=\mathcal{L}\{h(t)\}$ | Hệ bậc một $K/(\tau s + 1)$ |
| Đại số | Cực = nghiệm mẫu số; zero = nghiệm tử; dạng chuẩn bậc hai $\omega_n^2/(s^2+2\zeta\omega_n s+\omega_n^2)$; độ lợi DC $G(0)$ | Hệ bậc hai: $\zeta$ quyết định vọt lố |
| Quy tắc ghép | Nối tiếp $G_1G_2$; song song $G_1+G_2$; phản hồi âm $G/(1+GH)$; vòng hở $L=CG$, vòng kín $T=L/(1+L)$ | [[Điều khiển phản hồi]] |
| Hệ thật | Mạch RC $1/(RCs+1)$; lò nhiệt FOPDT $Ke^{-Ls}/(Ts+1)$; động cơ DC, băng tải | [[Dead time]], [[Smith predictor]] |
| Trong vault | [[Lý thuyết điều khiển cổ điển]] → [[Biến đổi Laplace]] → **Hàm truyền** | [[PID_controller]], [[Bộ điều khiển trạng thái (state-space)]] |

## Ví dụ dẫn chứng (worked example)

**Ví dụ minh hoạ tự chế — bậc một.** Cho $G(s) = \dfrac{2}{0{,}5s + 1}$ (tức $K=2$, $\tau=0{,}5\,\mathrm{s}$). Với đầu vào bậc thang đơn vị $U(s)=1/s$:

$$Y(s) = \frac{2}{s(0{,}5s+1)} = \frac{2}{s} - \frac{2}{s+2} \;\Rightarrow\; y(t) = 2\left(1 - e^{-2t}\right).$$

- Cực tại $s=-2$ (nửa mặt phẳng trái) ⇒ ổn định; hằng số thời gian $\tau = 1/2 = 0{,}5\,\mathrm{s}$.
- Độ lợi DC: $G(0)=2$ ⇒ giá trị xác lập bằng $2$.
- Tại $t=\tau=0{,}5\,\mathrm{s}$: $y = 2(1-e^{-1}) = 1{,}264$ (63,2% xác lập); thời gian xác lập 2% xấp xỉ $4\tau = 2\,\mathrm{s}$ ($y(2)=1{,}963$).

**Ví dụ minh hoạ tự chế — vòng kín.** Đối tượng $G(s)=\dfrac{1}{s(s+1)}$, phản hồi âm đơn vị, bộ điều khiển tỉ lệ $C(s)=K$. Khi đó $T(s)=\dfrac{K}{s^2+s+K}$: thêm $K$ làm đổi cả cực lẫn đặc tính động học. Với $K=4$: $\omega_n=2\,\mathrm{rad/s}$, $\zeta = \dfrac{1}{2\sqrt{K}} = 0{,}25$, cực $-0{,}5 \pm j1{,}94$; vọt lố $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}} \approx 44\%$; thời gian xác lập 2% xấp xỉ $4/(\zeta\omega_n) = 8\,\mathrm{s}$. Tăng $K$ làm nhanh hơn nhưng dao động mạnh hơn — giới hạn được phân tích bằng [[Tiêu chuẩn ổn định Nyquist]].

## So sánh & phân biệt

| Tiêu chí | Hàm truyền $G(s)$ | Không gian trạng thái $(A,B,C,D)$ | Đáp ứng tần số $G(j\omega)$ |
|---|---|---|---|
| Phạm vi | SISO, LTI, điều kiện đầu bằng 0 | MIMO, mọi điều kiện đầu, thấy biến nội tại | Trạng thái xác lập hình sin của hệ ổn định |
| Thông tin | Cực, zero, độ lợi DC | Trị riêng của $A$, điều khiển được/quan sát được | Biên độ và pha theo từng tần số |
| Chuyển đổi | — | $G(s)=C(sI-A)^{-1}B+D$ | $G(j\omega)=G(s)\big|_{s=j\omega}$ |
| Dùng khi | Thiết kế theo tiêu chuẩn tần số, đáp ứng bước | Điều khiển tối ưu, đa biến, ước lượng trạng thái | Đo thực nghiệm, đọc biên độ/pha dự trữ |

Phân biệt thêm: **vòng hở** $L(s)=C(s)G(s)H(s)$ (xác định ổn định qua Nyquist) khác **vòng kín** $T(s)=L/(1+L)$ (hàm truyền từ đặt tới ra). Hiểu lầm thường gặp:

- **Triệt tiêu cực–zero trên giấy là vô hại**: nếu một cực bất ổn bị zero triệt tiêu, hàm truyền rút gọn trông ổn định nhưng hệ thực vẫn có mode nội tại phân kỳ (unstable hidden mode) — phải kiểm bằng mô hình trạng thái.
- **Zero làm hệ mất ổn định**: không; zero nằm nửa phải gây đáp ứng ngược (non-minimum phase) và giới hạn băng thông, còn ổn định do cực quyết định.
- **Cực vòng hở là cực vòng kín**: cực vòng kín là nghiệm của $1+C(s)G(s)=0$, không phải nghiệm mẫu số của $G(s)$.

## Ứng dụng trong vault & thực tế

- [[PID_controller]]: bộ điều khiển có hàm truyền $C(s)=K_p+K_i/s+K_d s$; vòng kín $H = CG/(1+CG)$; mất ổn định khi $CG=-1$ ⇒ [[Tiêu chuẩn ổn định Nyquist]].
- [[Phương pháp Ziegler–Nichols]]: phương pháp vòng hở xấp xỉ đối tượng bằng mô hình FOPDT $K e^{-Ls}/(Ts+1)$ rồi tra bảng tham số.
- [[Feed forward]] dùng mô hình nghịch đảo để bù trước; [[Smith predictor]] đưa mô hình $G(s)e^{-Ls}$ vào vòng trong; [[Gain scheduling]] đổi bộ $G(s)$ theo vùng làm việc; [[Điều khiển tầng (cascade control)]] ghép vòng trong nhanh với vòng ngoài chậm.
- [[Dead time]]: khâu $e^{-sT}$ không hữu tỉ nên trong thực hành thường xấp xỉ bằng Padé hay mô hình FOPDT.
- Thực tế nhà máy: [[PLC]] và [[DCS]] chạy khối PID cấu hình sẵn; phần mềm autotune chạy thí nghiệm bước để nhận dạng $K$, $\tau$, $L$ và đề xuất tham số. [[Biến tần (VFD)]] điều khiển tốc độ động cơ qua vòng tuyến tính hoá quanh điểm làm việc.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Dùng $G(s)$ cho hệ phi tuyến tại mọi điểm làm việc**: $G(s)$ chỉ là tuyến tính hoá quanh một điểm; thay đổi tải hoặc nhiệt độ lớn làm tham số trôi (cần [[Gain scheduling]] hoặc mô hình phi tuyến).
- **Quên điều kiện đầu bằng 0**: với khởi động từ trạng thái tích trữ năng lượng, $Y(s) \neq G(s)U(s)$; cần cộng thêm đáp ứng tự do hoặc chuyển sang [[Bộ điều khiển trạng thái (state-space)]].
- **Nhầm độ lợi DC $G(0)$ với độ lợi vòng kín**: $G(0)$ là của đối tượng; vòng kín có độ lợi $T(0)=L(0)/(1+L(0))$.
- **Bỏ qua tính proper/khâu phi lý**: mô hình thực phải có $n \ge m$; dùng mô hình nghịch đảo $1/G(s)$ khi có trễ sẽ sinh khâu vi phân không thực hiện được (phi lý), nên cần bộ lọc.

Câu hỏi tự kiểm: (1) Vì sao cực quyết định ổn định còn zero quyết định hình dạng đáp ứng? (2) Viết $G(s)$ từ mô hình trạng thái $(A,B,C,D)$ và kiểm lại bằng một hệ bậc một. (3) Khi nào phải rời $G(s)$ để dùng không gian trạng thái, và vì sao?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Biến đổi Laplace]], [[Điều khiển phản hồi]]

## Ghi nguồn

- **Wikipedia:** [Transfer function](https://en.wikipedia.org/wiki/Transfer_function)
- **Wikipedia:** [Linear time-invariant system](https://en.wikipedia.org/wiki/Linear_time-invariant_system)
- **Ứng dụng trong vault:** [[PID_controller]] — hàm truyền $C(s) = K_p + K_i/s + K_d s$.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
