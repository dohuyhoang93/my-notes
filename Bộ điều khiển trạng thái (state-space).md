---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180061"
name: "Bộ điều khiển trạng thái (state-space)"
skos:prefLabel: "Bộ điều khiển trạng thái (state-space)"
skos:altLabel:
  - "State-space control"
  - "State feedback"
  - "LQR"
  - "Điều khiển không gian trạng thái"
skos:definition: "Cách thiết kế bộ điều khiển dựa trên mô hình không gian trạng thái x' = Ax + Bu, y = Cx + Du, cho phép điều khiển hệ nhiều đầu vào/nhiều đầu ra và tối ưu theo tiêu chuẩn."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
  - "[[Lý thuyết điều khiển cổ điển]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-17T18:01:01+07:00"
dateModified: "2026-12-18T09:25:00+07:00"
inLanguage: "vi"
keywords:
  - state-space
  - state-feedback
  - lqr
  - observer
tags:
  - state-space
  - state-feedback
  - lqr
  - observer
source: "https://en.wikipedia.org/wiki/State-space_representation"
creativeWorkStatus: "growing"
---

# Bộ điều khiển trạng thái (state-space)

## Định nghĩa cốt lõi (Definition)

Mô hình **không gian trạng thái** mô tả hệ bằng vector trạng thái $x \in \mathbb{R}^n$:

$$\dot x = Ax + Bu, \qquad y = Cx + Du,$$

trong đó $u$ là đầu vào, $y$ là đầu ra. Trạng thái là tập biến nội tại **nhỏ nhất đủ để dự đoán tương lai** khi biết tương lai đầu vào (tính Markov). **Bộ điều khiển trạng thái** dùng luật hồi tiếp $u = -Kx$ để đặt trị riêng của $A-BK$ tại vị trí mong muốn (pole placement); khi không đo được hết $x$ thì dùng bộ quan sát (observer) hoặc lọc Kalman; LQR tối ưu đánh đổi giữa sai lệch trạng thái và năng lượng điều khiển. Khác [[Hàm truyền]] ở chỗ biểu diễn tự nhiên hệ MIMO, điều kiện đầu và cấu trúc nội tại.

## Trực giác & ẩn dụ

Ẩn dụ: **bảng đồng hồ buồng lái máy bay**. Muốn dự đoán máy bay sẽ đi đâu, phi công cần độ cao, tốc độ, góc nghiêng, tốc độ quay — tức toàn bộ *trạng thái* — chứ không chỉ tốc độ đọc được qua radio cho trạm mặt đất (đầu ra $y = Cx$). Bộ điều khiển trạng thái lấy toàn bộ bảng đồng hồ để lái; bộ quan sát đóng vai trò "tái tạo đồng hồ bị hỏng" từ mô hình cộng vài số đo thực.

Vì sao khớp: tương lai hệ tuyến tính chỉ phụ thuộc $x(t)$ và $u(\cdot)$; điều kiện đầu $x(0)$ đi vào nghiệm $e^{At}x(0)$. Chỗ chưa khớp: trạng thái không duy nhất (đổi tọa độ $z=Tx$ cho mô hình tương đương) và thường **không đo trực tiếp** được — cảm biến chỉ đo đầu ra, có nhiễu và trễ; mô hình tuyến tính chỉ xấp xỉ cục bộ, còn hệ phân bố (lò, cánh, dòng chảy) có trạng thái vô hạn chiều.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| Toán | ODE ma trận bậc một; nghiệm $x(t)=e^{At}x(0)+\int_0^t e^{A(t-\tau)}Bu(\tau)d\tau$; trị riêng của $A$ là cực | $G(s)=C(sI-A)^{-1}B+D$ |
| Cấu trúc | Điều khiển được $\operatorname{rank}[B, AB, \dots, A^{n-1}B]=n$; quan sát được qua ma trận $[C; CA; \dots]$ | Đặt cực tuỳ ý khi và chỉ khi điều khiển được |
| Thiết kế | Hồi tiếp $u=-Kx$; observer/Kalman; LQR với chi phí $\int_0^\infty (x^TQx + u^True)\,dt$; nguyên lý tách | $K=R^{-1}B^TP$, $P$ giải phương trình Riccati |
| Hệ thật | Con lắc ngược, cánh tay robot, drone, động cơ servo, hệ treo chủ động | Ước lượng trạng thái từ cảm biến vị trí |
| Trong vault | [[Lý thuyết điều khiển cổ điển]] → **Bộ điều khiển trạng thái (state-space)** | [[MOC - Điều khiển học và Tự động hoá]] |

## Ví dụ dẫn chứng (worked example)

**Ví dụ minh hoạ tự chế — hệ bậc hai kép (double integrator).** Một xe ray chạy bằng lực/ gia tốc: $x_1$ = vị trí (m), $x_2$ = vận tốc (m/s), $u$ = gia tốc (m/s²). Khi đó:

$$A=\begin{bmatrix}0&1\\0&0\end{bmatrix},\quad B=\begin{bmatrix}0\\1\end{bmatrix},\quad C=\begin{bmatrix}1&0\end{bmatrix},\quad D=0.$$

1. **Kiểm điều khiển được:** $[B\ \ AB]=\begin{bmatrix}0&1\\1&0\end{bmatrix}$, hạng 2 ⇒ điều khiển được. Hệ vòng hở có trị riêng $0,0$: không ổn định tiệm cận.
2. **Đặt cực:** muốn $\omega_n=2\ \mathrm{rad/s}$, $\zeta=0{,}707$ ⇒ đa thức đặc trưng $s^2+2\zeta\omega_n s+\omega_n^2 = s^2+2{,}828s+4$. Với $u=-Kx=-k_1x_1-k_2x_2$: $A-BK=\begin{bmatrix}0&1\\-k_1&-k_2\end{bmatrix}$, đa thức $s^2+k_2s+k_1$ ⇒ $k_1=4,\ k_2=2{,}828$, tức $u=-4x_1-2{,}828x_2$.
3. **Bám đặt:** luật trên là bộ ổn định về gốc; để bám giá trị đặt $r$, dùng $u = 4r - Kx$ (hệ số $N=k_1=4$), khi đó $x_1(s)/r(s)=\dfrac{4}{s^2+2{,}828s+4}$ có độ lợi DC bằng 1.
4. **Đo bằng cảm biến vị trí:** $C=[1,0]$, ma trận quan sát $\begin{bmatrix}C\\CA\end{bmatrix}=\begin{bmatrix}1&0\\0&1\end{bmatrix}$ hạng 2 ⇒ observer ước lượng được vận tốc $x_2$ từ đo vị trí.
5. **So với LQR:** với $Q=I_2$, $R=1$, giải Riccati cho $K=R^{-1}B^TP = [1,\ \sqrt{3}] \approx [1,\ 1{,}732]$; vòng kín $s^2+1{,}732s+1$ ($\omega_n=1$, $\zeta=0{,}866$): chậm hơn phương án đặt cực nhưng "êm" hơn và tiêu năng lượng điều khiển ít hơn — đúng tinh thần đánh đổi của LQR.

## So sánh & phân biệt

| Tiêu chí | Không gian trạng thái $(A,B,C,D)$ | [[Hàm truyền]] $G(s)$ | [[Máy trạng thái hữu hạn]] (FSM) |
|---|---|---|---|
| Bản chất trạng thái | Vector thực $x\in\mathbb{R}^n$, vô hạn giá trị | Không hiển thị trạng thái; chỉ quan hệ vào–ra | Hữu hạn chế độ rời rạc + chuyển tiếp |
| Phạm vi | MIMO, điều kiện đầu tuỳ ý, nội tại | SISO (thường), điều kiện đầu bằng 0 | Hệ logic tuần tự, giao thức, điều khiển mẻ |
| Công cụ thiết kế | Đặt cực, LQR, observer/Kalman, MPC | Nyquist, Bode, chỉnh PID | Automaton, kiểm chứng trạng thái hữu hạn |
| Quan hệ | $G(s)=C(sI-A)^{-1}B+D$ | Là một *đặc trưng* vào–ra của mô hình trạng thái | Khác cấp độ: dùng cho trình tự/mode, không cho động học liên tục |

**Phân biệt tiếp:** hồi tiếp trạng thái $u=-Kx$ (biết toàn bộ $x$) khác điều khiển theo đầu ra kiểu [[PID_controller]] (chỉ dùng sai số $e=r-y$), và khác hồi tiếp đầu ra tĩnh $u=-Ky$ (thường kém hơn, cần observer). Hiểu lầm: (1) "state-space chỉ cho MIMO" — không, nó thống nhất cả SISO và xử lý điều kiện đầu; (2) "đặt cực là đủ" — còn nhiễu, sai lệch mô hình, bão hoà; (3) "LQR tự xử lý bão hoà" — LQR tuyến tính không ràng buộc, cần MPC.

## Ứng dụng trong vault & thực tế

- Trong vault, note là cầu nối từ khung cổ điển sang điều khiển hiện đại: [[Hàm truyền]] cho cùng hệ nhưng chỉ thấy một kênh vào–ra; [[Lý thuyết điều khiển cổ điển]] cung cấp tiêu chuẩn ổn định và dự trữ; [[Điều khiển phản hồi]] là nguyên lý chung; [[PID_controller]] thường đủ cho vòng đơn.
- Liên hệ: [[Dead time]] buộc thêm trạng thái trễ hoặc mô hình xấp xỉ; [[Gain scheduling]] và [[Điều khiển tầng (cascade control)]] vẫn hữu ích khi ghép mô hình trạng thái; [[MOC - Điều khiển học và Tự động hoá]] xếp note ở nhóm nền lý thuyết.
- Thực tế: hệ treo chủ động ô tô, cánh tay robot nhiều khớp, quadcopter, con lắc ngược, ước lượng trạng thái pin (SOC) bằng Kalman filter, tàu vũ trụ. Trong công nghiệp quá trình, [[PLC]]/[[DCS]] chủ yếu vẫn chạy PID; mô hình trạng thái xuất hiện trong servo, biến tần cao cấp và MPC đa biến (lọc dầu, lò).
- Thiết bị: [[Cảm biến – cơ cấu chấp hành]] lấy $y$ và đưa $u$; [[Biến tần (VFD)]] thực thi vòng dòng/vận tốc; [[SCADA và HMI]] giám sát.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Bỏ qua tính điều khiển được/quan sát được**: đặt cực tuỳ ý chỉ khả thi khi hệ điều khiển được; observer chỉ tái tạo được trạng thái khi hệ quan sát được — kiểm tra hạng ma trận trước khi thiết kế.
- **Đo trạng thái bằng mọi giá**: gắn cảm biến mọi biến trạng thái tốn kém và nhiễu; observer/Kalman rẻ hơn nếu mô hình tốt, nhưng mô hình sai thì ước lượng lệch.
- **Quên rằng $u=-Kx$ chỉ là bộ ổn định**: thiếu hệ số chuẩn hoá $N$ hoặc khâu tích phân thì vòng kín có sai lệch tĩnh.
- **Tin mô hình tuyến tính đúng toàn vùng**: hệ thực phi tuyến, bão hoà và rời rạc hoá cần kiểm chứng mô phỏng/thực nghiệm; ràng buộc cần MPC.

Câu hỏi tự kiểm: (1) Vì sao trạng thái phải đủ tính Markov, và điều đó dẫn tới phương trình bậc nhất ra sao? (2) Viết $G(s)$ từ $(A,B,C,D)$ và kiểm với hệ bậc một. (3) Khi nào dùng hồi tiếp trạng thái thay vì PID?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Hàm truyền]], [[Lý thuyết điều khiển cổ điển]], [[Điều khiển phản hồi]]

## Liên kết trong vault

- [[Hàm truyền]]
- [[Lý thuyết điều khiển cổ điển]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/State-space_representation>
- **Wikipedia:** [Controllability](https://en.wikipedia.org/wiki/Controllability)
- **Wikipedia:** [Observability](https://en.wikipedia.org/wiki/Observability)
- **Wikipedia:** [Linear–quadratic regulator](https://en.wikipedia.org/wiki/Linear%E2%80%93quadratic_regulator)
- **Wikipedia:** [Kalman filter](https://en.wikipedia.org/wiki/Kalman_filter)
- **Liên kết trong vault:** [[Hàm truyền]]
- **Liên kết trong vault:** [[Lý thuyết điều khiển cổ điển]]
