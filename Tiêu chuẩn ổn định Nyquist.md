---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261211000006"
name: "Tiêu chuẩn ổn định Nyquist"
skos:prefLabel: "Tiêu chuẩn ổn định Nyquist"
skos:altLabel:
  - "Nyquist stability criterion"
skos:definition: "Tiêu chuẩn xác định ổn định vòng kín từ đường cong Nyquist của hàm truyền vòng hở và số cực không ổn định, dựa trên nguyên lý argument."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-11T00:00:00+07:00"
dateModified: "2026-12-18T09:10:00+07:00"
inLanguage: "vi"
keywords:
  - nyquist
  - stability
  - frequency-response
tags:
  - nyquist
  - stability
  - frequency-response
source: "https://en.wikipedia.org/wiki/Nyquist_stability_criterion"
creativeWorkStatus: "seed"
---

# Tiêu chuẩn ổn định Nyquist

## Định nghĩa cốt lõi (Definition)

Xét vòng hở $L(s) = C(s)G(s)H(s)$ và phương trình đặc trưng vòng kín $1 + L(s) = 0$. **Tiêu chuẩn Nyquist** phát biểu: gọi $P$ là số cực của $L(s)$ nằm nửa phải mặt phẳng phức; vẽ đường cong $L(j\omega)$ khi $\omega$ chạy từ $-\infty$ tới $+\infty$; gọi $N$ là số vòng bao quanh điểm $-1$ theo chiều kim đồng hồ. Khi đó số cực bất ổn của hệ vòng kín là $Z = P + N$, và hệ ổn định khi và chỉ khi $Z = 0$.

Hệ quả thực dụng: nếu vòng hở ổn định ($P=0$), chỉ cần đường cong **không bao** $-1$; nếu vòng hở đã bất ổn ($P>0$), bắt buộc phải bao $-1$ theo chiều ngược kim đồng hồ đúng $P$ vòng mới ổn định hoá được.

## Trực giác & ẩn dụ

Điểm $-1$ là **điểm chết của phản hồi âm**: khi $L(j\omega) = -1$, tín hiệu lòng vòng quay về cùng biên độ nhưng ngược pha $180^\circ$, biến phản hồi âm thành phản hồi dương ⇒ hệ tự kích dao động (giống micro đặt gần loa rú lên). Tiêu chuẩn Nyquist làm việc như **đếm số vòng quấn quanh cột mốc** trên bản đồ: lấy đường $s=j\omega$ (trục ảo), ánh xạ qua $L(s)$ thành một vòng, rồi đếm số vòng quấn quanh $-1$; nguyên lý argument bảo đảm con số này cho biết có bao nhiêu cực vòng kín lọt sang nửa phải.

Vì sao khớp: quấn vòng là khái niệm tô-pô — chỉ phụ thuộc số cực/zero bên trong đường bao, không phụ thuộc hình dáng cụ thể của $L(s)$. Chỗ chưa khớp: cảm giác "tránh xa $-1$" chỉ đúng khi $P=0$; với vòng hở bất ổn, muốn ổn định phải **chủ động** bao $-1$ theo hướng ngược kim đồng hồ. Ngoài ra đếm vòng có dấu (âm/dương), không chỉ "có bao hay không".

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| Giải tích phức | Nguyên lý argument (Cauchy) cho $1+L(s)$ trên đường bao nửa phải | $Z = P + N$ |
| Đồ hoạ | Ánh xạ trục $j\omega$ và nửa đường tròn vô cực; tìm điểm cắt trục thực âm | Đường Nyquist, biểu đồ cực |
| Thiết kế | Dự trữ biên độ (GM), dự trữ pha (PM), băng thông | Cắt trục âm tại $-1/\mathrm{GM}$ |
| Hệ thật | Vòng có trễ: $L(j\omega)$ xoay pha không giới hạn, quấn xoắn ốc quanh $-1$ | [[Dead time]], [[Smith predictor]] |
| Trong vault | [[Lý thuyết điều khiển cổ điển]] → **Tiêu chuẩn ổn định Nyquist** | [[PID_controller]], [[MOC - Điều khiển học và Tự động hoá]] |

## Ví dụ dẫn chứng (worked example)

**Ví dụ minh hoạ tự chế.** Xét $L(s) = \dfrac{K}{s(s+1)(s+2)}$ với phản hồi âm đơn vị. Vòng hở có $P=0$ (các cực $0,-1,-2$ đều không nằm nửa phải; cực tại gốc xử lý bằng đường né nhỏ sang phải).

1. Thay $s=j\omega$: mẫu số $= (j\omega)^3 + 3(j\omega)^2 + 2j\omega = -3\omega^2 + j\omega(2-\omega^2)$.
2. Pha đạt $-180^\circ$ khi phần ảo bằng 0: $2-\omega^2=0 \Rightarrow \omega_{180} = \sqrt{2} \approx 1{,}414\ \mathrm{rad/s}$. Tại đó $L(j\omega_{180}) = -K/6$.
3. Với $K=1$: điểm cắt trục thực âm là $-1/6$, nằm **bên phải** $-1$ ⇒ đường cong không bao $-1$ ($N=0$) ⇒ $Z=0+0=0$: ổn định. Dự trữ biên độ $\mathrm{GM} = 1/(1/6) = 6 \approx 15{,}56\ \mathrm{dB}$.
4. Tần số cắt biên độ ($|L(j\omega_c)|=1$): $\omega_c\sqrt{(1+\omega_c^2)(4+\omega_c^2)}=1$ cho $\omega_c \approx 0{,}446\ \mathrm{rad/s}$. Pha tại đó $\approx -90^\circ - \arctan(0{,}446) - \arctan(0{,}223) \approx -126{,}6^\circ$, nên $\mathrm{PM} \approx 53{,}4^\circ$.
5. Tăng $K$ tới $6$: đường cong đi **qua** $-1$ (biên giới ổn định, dao động không tắt). Với $K>6$: điểm cắt trục thực âm nhỏ hơn $-1$, đường cong bao $-1$ theo chiều kim đồng hồ ($N=1$) ⇒ $Z=1$: hệ vòng kín có một cực nửa phải, mất ổn định. Kiểm chéo bằng Routh trên $s^3+3s^2+2s+K$: ổn định khi $0<K<6$.

## So sánh & phân biệt

| | Tiêu chuẩn Nyquist | Routh–Hurwitz | Bode | Quỹ đạo nghiệm |
|---|---|---|---|---|
| Dữ liệu cần | Đáp ứng tần số vòng hở $L(j\omega)$ (mô hình hoặc đo) | Hệ số đa thức đặc trưng | Biên độ–pha theo tần số | Phương trình đặc trưng theo tham số $K$ |
| Kết luận | Ổn định + số cực RHP vòng kín qua $Z=P+N$ | Số cực RHP; không cho dự trữ | Độ dự trữ GM/PM trực quan | Quỹ đạo cực theo $K$ trong mặt phẳng $s$ |
| Trễ $e^{-sT}$ | Xoay pha, dựng được từ thí nghiệm | Không | Được | Khó (vô hạn cực) |
| Dùng khi | Có mô hình/đo tần số; vòng hở bất ổn; có trễ | Kiểm nhanh đa thức bậc thấp–trung | Thiết kế bù, đọc GM/PM | Khảo sát theo một tham số gain |

**Hiểu lầm thường gặp**: (1) "Không bao $-1$ thì luôn ổn định" — chỉ đúng khi $P=0$; vòng hở có cực nửa phải cần bao ngược chiều. (2) "Đường cong đi qua $-1$ là mất ổn định" — thực ra là biên giới (dao động đẳng biên). (3) Nhầm quy ước dấu $N$: nhiều sách định nghĩa $N$ ngược chiều kim đồng hồ và viết $Z=P-N$; chỉ cần khớp công thức với quy ước. (4) Cho rằng Nyquist áp dụng nguyên trạng cho hệ MIMO — cần mở rộng (định lý Nyquist đa biến, singular values).

## Ứng dụng trong vault & thực tế

- [[PID_controller]] (mục "Ổn định vòng kín"): mất ổn định khi $C(s)G(s)=-1$; Nyquist cho tiêu chí chính xác và GM/PM để chỉnh $K_p, K_i, K_d$ an toàn.
- [[Hàm truyền]]: cần $L(s)=C(s)G(s)H(s)$ để vẽ đường cong; [[Biến đổi Laplace]] cho phép thay $s=j\omega$.
- [[Dead time]]: khâu $e^{-j\omega T}$ xoay pha mà không đổi biên độ ⇒ đường Nyquist xoắn ốc, dễ quấn $-1$ khi tăng gain; vì thế vòng có trễ lớn phải giảm gain hoặc dùng [[Smith predictor]].
- [[Điều khiển phản hồi]]: dự trữ ổn định đánh đổi với tốc độ đáp ứng và khả năng chống nhiễu.
- Thực tế nhà máy: [[PLC]] và [[DCS]] chạy PID, kỹ sư kiểm độ bền vững bằng thí nghiệm tần số; [[Biến tần (VFD)]] chỉnh vòng tốc độ/dòng theo băng thông và dự trữ pha.
- Trong vault: [[MOC - Điều khiển học và Tự động hoá]] xếp note ở tầng nền lý thuyết, nối với [[Lý thuyết điều khiển cổ điển]], [[Hàm truyền]], [[Biến đổi Laplace]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Chỉ vẽ nửa $\omega>0$** rồi quên nhánh đối xứng liên hợp ($\omega<0$) và đoạn khép kín: dễ đếm thiếu vòng bao quanh $-1$.
- **Sai dấu/dB của dự trữ biên độ**: $\mathrm{GM_{dB}} = -20\log_{10}\lvert L(j\omega_{180})\rvert$; với $L(j\omega_{180})=-1/6$ ta được $+15{,}56\ \mathrm{dB}$, không phải $-15{,}56\ \mathrm{dB}$.
- **Bỏ qua cực trên trục ảo hoặc tại gốc**: đường bao Nyquist phải né sang phải và đếm thêm vòng ở vô cực.
- **Tin rằng GM và PM dương là đủ**: hệ bậc cao hoặc có điều kiện (conditional stability) vẫn có thể mất ổn định khi gain thay đổi; cần kiểm cả dải gain hoặc đối chiếu Routh–Hurwitz.

Câu hỏi tự kiểm: (1) Vì sao vòng hở bất ổn ($P>0$) vẫn có thể ổn định khi đóng vòng kín, và Nyquist diễn tả điều đó ra sao? (2) Điểm cắt trục thực âm tại $-1/6$ nói gì về giới hạn gain? (3) Khoảng cách từ đường cong tới $-1$ liên hệ gì với GM/PM?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Hàm truyền]], [[Điều khiển phản hồi]]

## Ghi nguồn

- **Wikipedia:** [Nyquist stability criterion](https://en.wikipedia.org/wiki/Nyquist_stability_criterion)
- **Wikipedia:** [Bode plot](https://en.wikipedia.org/wiki/Bode_plot)
- **Wikipedia:** [Phase margin](https://en.wikipedia.org/wiki/Phase_margin)
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Ổn định vòng kín".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
