---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261211000002"
name: "Lý thuyết điều khiển cổ điển"
skos:prefLabel: "Lý thuyết điều khiển cổ điển"
skos:altLabel:
  - "Classical control theory"
skos:definition: "Nhánh kỹ thuật điều khiển nghiên cứu hệ tuyến tính bất biến theo thời gian (LTI) bằng hàm truyền, biến đổi Laplace và các tiêu chuẩn ổn định trong miền thời gian – tần số."
skos:inScheme: "Industrial Automation & Lean"
skos:broader: []
skos:narrower:
  - "[[Điều khiển phản hồi]]"
  - "[[Hàm truyền]]"
  - "[[Biến đổi Laplace]]"
  - "[[Tiêu chuẩn ổn định Nyquist]]"
  - "[[Smith predictor]]"
  - "[[Bộ điều khiển trạng thái (state-space)]]"
  - "[[Dead time]]"
skos:related:
  - "[[Hệ thống hình thức]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-18T09:20:00+07:00"
inLanguage: "vi"
keywords:
  - control-theory
  - lti
  - stability
tags:
  - control-theory
  - lti
  - stability
source: "https://en.wikipedia.org/wiki/Classical_control_theory"
creativeWorkStatus: "seed"
---

# Lý thuyết điều khiển cổ điển

## Định nghĩa cốt lõi (Definition)

**Lý thuyết điều khiển cổ điển** (classical control theory) là nhánh kỹ thuật điều khiển nghiên cứu hệ tuyến tính bất biến theo thời gian (LTI), chủ yếu một vào–một ra (SISO), bằng **hàm truyền** trong miền Laplace và các công cụ miền tần số: Nyquist, Bode, quỹ đạo nghiệm (root locus), cùng tiêu chuẩn đại số Routh–Hurwitz. Chất lượng đo bằng đáp ứng bước (thời gian lên, vọt lố, thời gian xác lập, sai lệch tĩnh); ổn định đánh giá qua dự trữ biên độ/pha. Nhánh này hình thành từ lý thuyết servo và khuếch đại phản hồi đầu thế kỷ 20 (Maxwell 1868, Minorsky 1922, Nyquist 1932, Ziegler–Nichols 1942).

## Trực giác & ẩn dụ

Ẩn dụ: **ống nghe bác sĩ**. Bác sĩ không cần chụp toàn bộ nội tạng (mô hình trạng thái bên trong) — chỉ cần đặt ống nghe nghe nhịp tim và mạch (đặc tuyến tần số vòng hở $L(j\omega)$) là đọc được sức khoẻ tổng thể: đều hay loạn, còn bao nhiêu "biên an toàn" trước khi suy sụp. Mỗi tần số cho một độ lợi và một độ lệch pha; đặt chúng lên các trục ta có ngay dự trữ biên độ và pha.

Vì sao khớp: với hệ LTI, một đường cong tần số đặc trưng trọn vẹn hành vi vòng kín, và khoảng cách tới điểm $-1$ là thước đo trực quan độ bền vững. Chỗ chưa khớp: ống nghe chỉ nghe được một "nhịp" (một vòng SISO), không thấy nhiều đầu vào/ra hay ràng buộc nội tại; với hệ phi tuyến, "nhịp tim" đổi theo điểm làm việc nên phải tuyến tính hoá từng vùng ([[Gain scheduling]]); nó cũng không thay thế thiết kế tối ưu đa biến.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| Toán | ODE tuyến tính hệ số hằng; [[Biến đổi Laplace]]; giải tích phức (nguyên lý argument); đại số đa thức (Routh–Hurwitz) | $\mathcal{L}\{y\}=G(s)U(s)$ |
| Mô hình | [[Hàm truyền]], cực–zero, sơ đồ khối, vòng hở $L=CG$, vòng kín $T=L/(1+L)$ | Mất ổn định khi $1+L(s)=0$ có nghiệm nửa phải |
| Phương pháp | Đáp ứng bước ($t_r, M_p, t_s, e_{ss}$); [[Tiêu chuẩn ổn định Nyquist]], Bode, quỹ đạo nghiệm; chỉnh PID | [[Phương pháp Ziegler–Nichols]] |
| Hệ thật | Vòng tốc độ/vị trí động cơ, nhiệt độ, lưu lượng, mức trong nhà máy; servo, bộ điều áp | [[PID_controller]], [[Dead time]], [[DCS]] |
| Trong vault | Gốc của nhánh Industrial Automation & Lean trong cây SKOS điều khiển | [[MOC - Điều khiển học và Tự động hoá]] |

## Ví dụ dẫn chứng (worked example)

**Ví dụ minh hoạ tự chế — thiết kế bằng tiêu chuẩn cổ điển.** Cho đối tượng chuyển động $G(s)=\dfrac{1}{s(s+1)}$ (một khối lượng có ma sát), phản hồi âm đơn vị.

1. **Chỉ dùng P với $K_p=4$:** $T(s)=\dfrac{4}{s^2+s+4}$. Dạng chuẩn $\omega_n^2/(s^2+2\zeta\omega_n s+\omega_n^2)$ cho $\omega_n=2\ \mathrm{rad/s}$, $2\zeta\omega_n=1 \Rightarrow \zeta=0{,}25$; cực $-0{,}5 \pm j1{,}94$. Hệ số tắt thấp nên vọt lố $M_p=e^{-\pi\zeta/\sqrt{1-\zeta^2}} \approx 44{,}4\%$, thời gian xác lập 2% $t_s \approx 4/(\zeta\omega_n)=8\ \mathrm{s}$; $T(0)=1$ nên không có sai lệch tĩnh (đối tượng đã chứa khâu tích phân).
2. **Thêm khâu vi phân $C(s)=4+s$ (PD):** $L(s)=\dfrac{s+4}{s(s+1)}$, vòng kín $T(s)=\dfrac{s+4}{s^2+2s+4}$. Vẫn $\omega_n=2$ nhưng $2\zeta\omega_n=2 \Rightarrow \zeta=0{,}5$; $M_p=e^{-\pi(0{,}5)/\sqrt{0{,}75}} \approx 16{,}3\%$; $t_s \approx 4/(\zeta\omega_n)=4\ \mathrm{s}$; $T(0)=4/4=1$.
3. **Đối chiếu Nyquist:** $L(s)=K_p/[s(s+1)]$ có pha luôn nằm giữa $-90^\circ$ và $-180^\circ$, không bao giờ đạt $-180^\circ$ tại tần số hữu hạn ⇒ không bao $-1$ với mọi $K_p>0$: hệ ổn định với mọi gain (nhưng càng tăng $K_p$ thì $\zeta$ càng nhỏ, dao động càng mạnh). Khâu D thêm zero $-4$ kéo cực ra xa trục ảo theo hướng chéo, tăng tắt mà không đổi độ lợi DC.

## So sánh & phân biệt

| Tiêu chí | Lý thuyết điều khiển cổ điển | Điều khiển hiện đại (không gian trạng thái) | Điều khiển phi tuyến |
|---|---|---|---|
| Mô hình | [[Hàm truyền]] $G(s)$ (vào–ra) | $(A,B,C,D)$, biến trạng thái nội | Phương trình phi tuyến, hàm mô tả |
| Phạm vi | SISO, LTI; tuyến tính hoá quanh điểm làm việc | MIMO, mọi điều kiện đầu, ước lượng trạng thái | Hệ phi tuyến, bão hoà, ma sát, lưu lượng |
| Công cụ | Nyquist, Bode, root locus, Routh–Hurwitz | Trị riêng, LQR, Kalman, tối ưu | Lyapunov, sliding mode, backstepping |
| Điểm mạnh | Trực quan, dự trữ rõ, đo tần số thực nghiệm được | Tối ưu, đa biến, xử lý điều kiện đầu | Bao vùng làm việc rộng, xử lý ràng buộc vật lý |
| Hạn chế | Khó cho MIMO, ràng buộc, phi tuyến mạnh | Cần mô hình chính xác, khó giải thích | Phân tích, chứng minh phức tạp |

Phân biệt với [[PID_controller]]: PID là một họ bộ điều khiển nằm trong khung cổ điển; lý thuyết cổ điển là hệ phương pháp mô tả, phân tích ổn định và thiết kế. Hiểu lầm: (1) "cổ điển chỉ đúng cho hệ tuyến tính nên vô dụng" — thực tế tuyến tính hoá quanh điểm làm việc và đo tần số trực tiếp được; (2) "[[Bộ điều khiển trạng thái (state-space)]] thuộc cổ điển" — vault xếp nó làm narrower cho tiện điều hướng, nhưng nội dung là điều khiển hiện đại; (3) "ổn định là đủ" — còn dự trữ, băng thông, nhiễu, bão hoà.

## Ứng dụng trong vault & thực tế

Lý thuyết điều khiển cổ điển là **gốc của nhánh điều khiển** trong vault.

- Công cụ toán: [[Biến đổi Laplace]] chuyển ODE thành đại số; [[Hàm truyền]] đóng gói đối tượng; [[Tiêu chuẩn ổn định Nyquist]] kiểm tra ổn định từ tần số.
- Vòng kín: [[Điều khiển phản hồi]] là nguyên lý; [[PID_controller]] là bộ điều khiển trung tâm; [[Phương pháp Ziegler–Nichols]] chỉnh tham số; [[Integral windup]] và [[Anti-windup]] xử lý bão hoà; [[Feed forward]], [[Gain scheduling]], [[Điều khiển tầng (cascade control)]] là cấu trúc nâng cao.
- Hệ khó: [[Dead time]], [[Smith predictor]]; [[Bộ điều khiển trạng thái (state-space)]] mở sang hướng hiện đại.
- Nhà máy: [[PLC]], [[DCS]] hiện thực vòng điều khiển; [[SCADA và HMI]] giám sát; [[Biến tần (VFD)]] và [[Cảm biến – cơ cấu chấp hành]] là phần tử trường; [[An toàn máy (interlock, emergency stop)]] tách riêng khỏi vòng điều khiển.
- Nối sang tư duy hệ thống: [[Vòng phản hồi]], [[Độ trễ]]; [[Hệ thống hình thức]] là họ hàng toán học của mô hình điều khiển.
- Bản đồ đọc: [[MOC - Điều khiển học và Tự động hoá]], [[MOC - Nền tảng hình thức và Phân tích chương trình]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Đồng nhất mô hình tuyến tính với nhà máy thật**: mọi vòng công nghiệp đều phi tuyến ít nhiều (deadband, bão hoà, ma sát, trễ đo); lý thuyết cổ điển chỉ là xấp xỉ cục bộ, phải kiểm chứng thực nghiệm và giữ dự trữ đủ rộng.
- **Bỏ qua bão hoà cơ cấu chấp hành**: phân tích tần số giả định hệ tuyến tính; khi ngõ ra chạm giới hạn, vòng kín có thể tự dao động hoặc tích phân "no" ([[Integral windup]]).
- **Chỉ nhìn đáp ứng bước**: hệ bám bậc thang đẹp vẫn có thể kém dự trữ pha và mất ổn định khi gặp nhiễu tần số cao hoặc trễ tăng; cần xem cả miền tần số.
- **Áp PID không mô hình hoá đối tượng**: chỉnh thử–sai trên hệ trễ lớn hoặc nguy cơ an toàn dễ thất bại; cần nhận dạng sơ bộ ($K$, $\tau$, $L$).

Câu hỏi tự kiểm: (1) Vì sao chỉ cần $G(j\omega)$ vòng hở để kết luận ổn định vòng kín? (2) Bốn chỉ tiêu đáp ứng bước tương ứng cực/zero nào? (3) Khi nào nên rời khung cổ điển để dùng [[Bộ điều khiển trạng thái (state-space)]] hoặc điều khiển phi tuyến?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** —
* **Khái niệm hẹp hơn (Narrower):** [[Điều khiển phản hồi]], [[Hàm truyền]], [[Biến đổi Laplace]], [[Tiêu chuẩn ổn định Nyquist]], [[Smith predictor]], [[Bộ điều khiển trạng thái (state-space)]], [[Dead time]]
* **Khái niệm liên quan (Related):** [[Hệ thống hình thức]]

## Ghi nguồn

- **Wikipedia:** [Classical control theory](https://en.wikipedia.org/wiki/Classical_control_theory)
- **Wikipedia:** [Control theory](https://en.wikipedia.org/wiki/Control_theory)
- **Wikipedia:** [PID controller](https://en.wikipedia.org/wiki/PID_controller)
- **Wikipedia:** [Bode plot](https://en.wikipedia.org/wiki/Bode_plot)
- **Ứng dụng trong vault:** [[PID_controller]] — bộ điều khiển ba khâu là ví dụ trung tâm.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
