---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000003"
name: "Feed forward"
skos:prefLabel: "Feed forward"
skos:altLabel:
  - "Điều khiển mở vòng trước"
skos:definition: "Thành phần điều khiển mở vòng được cộng vào output của bộ điều khiển PID, dựa trên tri thức về hệ thống hoặc nhiễu đo được — cải thiện đáp ứng mà không làm ảnh hưởng độ ổn định vòng kín."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Điều khiển phản hồi]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
  - "[[PID_controller]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-18T09:45:00+07:00"
inLanguage: "vi"
keywords:
  - feed-forward
  - open-loop
  - pid
tags:
  - feed-forward
  - open-loop
  - pid
source: "https://en.wikipedia.org/wiki/Feed_forward_(control)"
creativeWorkStatus: "seed"
---

# Feed forward

## Định nghĩa cốt lõi (Definition)

**Feed forward** (điều khiển truyền thẳng, điều khiển mở vòng) là thành phần tạo tín hiệu điều khiển **từ tri thức trước về hệ thống hoặc từ nhiễu đo được**, không chờ sai lệch phản hồi xuất hiện. Trong một vòng PID, tín hiệu này được **cộng** vào ngõ ra bộ điều khiển: $u(t) = u_{\text{PID}}(t) + u_{\text{ff}}(t)$. Hai dạng chính: (1) **feed forward theo setpoint** — lọc/đạo hàm trước giá trị đặt, ví dụ $u_{\text{ff}}(s) = G_0^{-1}(s)\,r(s)$ nếu bù được động học thuận; (2) **feed forward theo nhiễu đo được** — nếu nhiễu $d$ đo được và tác động qua $G_d(s)$ còn quá trình là $G_p(s)$, chọn $G_{\text{ff}}(s) = -\dfrac{G_d(s)}{G_p(s)}$ để triệt ảnh hưởng của $d$ lên đầu ra. Vì $u_{\text{ff}}$ không nằm trong vòng kín, nó **không làm thay đổi phương trình đặc trưng** của vòng phản hồi (không làm mất ổn định tuyến tính) — nhưng cũng **không bù được** sai lệch mô hình hay nhiễu không đo được; vì vậy thực tế luôn dùng cặp "feed forward + phản hồi".

## Trực giác & ẩn dụ

**Ẩn dụ người đi xe máy biết trước con dốc.** Người chỉ nhìn đồng hồ tốc độ rồi vặn ga khi thấy xe chậm lại là phản hồi thuần. Người nhìn thấy con dốc phía trước (hoặc biết tuyến đường) và **vặn ga trước** khi xe bắt đầu chậm là feed forward: tốc độ gần như không đổi khi vào dốc, đồng hồ chỉ còn dùng để chỉnh sai lệch nhỏ. Ẩn dụ khớp ở điểm cốt lõi: hành động dựa trên **thông tin về nguyên nhân sắp xảy ra**, không dựa trên **hậu quả đã xảy ra**.

**Chỗ ẩn dụ chưa khớp:** (1) người lái ước lượng độ dốc bằng mắt, sai vẫn tự chỉnh khi thấy tốc độ tụt; còn feed forward không tự phát hiện mình sai — nếu mô hình $G_d/G_p$ sai, nó "vặn thừa" một cách tự tin và chỉ phản hồi mới sửa được; (2) không phải nhiễu nào cũng "nhìn thấy trước": nhiệt độ nước lạnh cấp vào bồn trộn có thể đo được tại van, nhưng tổn thất nhiệt dọc đường ống thì không; (3) nếu đối tượng có zero phải (non-minimum phase), muốn khử nhiễu hoàn hảo phải "đạp ga ngược chiều trước" — tín hiệu mà bộ chấp hành không thực hiện được.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đối tượng |
|---|---|---|
| Lý thuyết | $G_{\text{ff}} = -G_d/G_p$ (nhiễu) hoặc $G_{\text{ff}} = G_0^{-1}$ (setpoint); khả thi khi nghịch đảo nhân quả được; không xuất hiện trong $1 + C G_p = 0$ | [[Hàm truyền]], [[Điều khiển phản hồi]] |
| Cấu trúc | Hai bổ nghĩa: luật điều khiển feed forward (gain/lead-lag/hàm phi tuyến) và điểm cộng tín hiệu (summing junction) trước cơ cấu chấp hành | [[PID_controller]] |
| Hiện thực | Khối tính toán trong [[PLC]]/[[DCS]]: nhân với hằng số, hàm truyền lead-lag, bảng tra phi tuyến; cộng vào ngõ ra PID; kiểm tra bão hòa vì $u_{\text{PID}} + u_{\text{ff}}$ dễ chạm giới hạn hơn | [[PLC]], [[DCS]] |
| Hệ thật | Lò hơi: đo lưu lượng hơi để bù nhiên liệu trước khi áp suất bao hơi tụt; bồn trộn: đo lưu lượng/nhiệt độ nước lạnh; đốt: tỉ lệ gió/nhiên liệu (ratio control) | [[Dead time]], [[Điều khiển tầng (cascade control)]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu làm tròn.)* Bồn trộn nước nóng–lạnh, bỏ qua tổn thất nhiệt: lưu lượng ra $F = 2\ \mathrm{kg/s}$, nhiệt độ đặt $T_{sp} = 50\ \mathrm{°C}$; nước nóng $T_h = 80\ \mathrm{°C}$, nước lạnh $T_c = 20\ \mathrm{°C}$. Cân bằng năng lượng $F_h T_h + F_c T_c = F T_{sp}$ với $F_h + F_c = F$:

$$
F_h = F\,\frac{T_{sp} - T_c}{T_h - T_c}
$$

1. **Danh định:** $F_h = 2 \times \dfrac{50 - 20}{80 - 20} = 2 \times 0{,}5 = 1\ \mathrm{kg/s}$ nước nóng, $1\ \mathrm{kg/s}$ nước lạnh. Tín hiệu feed forward lấy trực tiếp từ cảm biến $T_c$ và $F$.
2. **Nhiễu đo được:** $T_c$ tụt còn $10\ \mathrm{°C}$ → $F_h = 2 \times \dfrac{40}{70} = 1{,}143\ \mathrm{kg/s}$ (tăng 14,3%). Bộ feed forward đổi ngay vị trí van **không cần chờ** nhiệt độ sau bồn trộn (có thể trễ 10–30 s do thể tích bồn) biến động rồi vòng phản hồi mới sửa.
3. **Khi mô hình sai / nhiễu không đo được:** van nước nóng bị tắc một phần hoặc áp suất cấp giảm nên lưu lượng thật không đạt $1{,}143\ \mathrm{kg/s}$; feed forward không biết. Vòng PID đo $T$ sau trộn sẽ tích phân sai lệch còn lại (ví dụ đầu ra đang thấp hơn đặt $2\ \mathrm{°C}$) và mở thêm van — đó là phần việc của phản hồi.
4. **Động học bồn trộn:** nếu muốn bù cả thời gian trễ của bồn, khâu feed forward phải gồm **lead** ($1 + T_d s$) trên tín hiệu $T_c$; feed forward tĩnh theo công thức trên chỉ đúng ở xác lập — bài học: "feed forward lượng hoá được thì dùng, nhưng đừng quên phần động học".

## So sánh & phân biệt

| Tiêu chí | Feed forward | Phản hồi (feedback) | Điều khiển tầng (cascade) |
|---|---|---|---|
| Thông tin dùng để ra lệnh | Tri thức mô hình / nhiễu **đo được** | Sai lệch $SP - PV$ **đã xảy ra** | Sai lệch biến chính (vòng ngoài) đặt setpoint cho vòng trong |
| Thời điểm tác động | **Trước** khi sai lệch xuất hiện | Sau khi sai lệch xuất hiện | Vòng trong phản ứng nhanh khi nhiễu phụ chạm vào |
| Có tạo vòng kín không? | Không (mở vòng) → không đổi ổn định | Có, quyết định ổn định | Có, hai vòng lồng nhau |
| Bù được gì | Nhiễu đo được, thay đổi setpoint đã biết | Mọi nhiễu & sai lệch mô hình (chậm hơn) | Nhiễu tác động vào biến phụ |
| Điểm yếu | Phụ thuộc độ chính xác mô hình/cảm biến nhiễu | Chậm khi có [[Dead time]] | Tuning hai vòng phức tạp hơn |

**Hiểu lầm thường gặp:** (a) "feed forward làm hệ dễ mất ổn định" — về nguyên tắc không, vì không thêm vòng; nhưng nó có thể đẩy cơ cấu chấp hành tới bão hòa sớm hơn nên cần giới hạn; (b) "feed forward thay được phản hồi" — không, mô hình luôn sai ít nhiều; (c) "trùng tên với *feedforward neural network* là một" — chỉ giống cách đặt tên "lan truyền một chiều"; trong điều khiển tín hiệu $u_{\text{ff}}$ là tín hiệu đi từ nguồn thông tin (setpoint/nhiễu) tới cơ cấu chấp hành mà không qua sai lệch; (d) "mọi nhiễu đều feed forward được" — chỉ nhiễu **đo được** và có tác động lên đầu ra mô hình hoá được; (e) "cứ nghịch đảo mô hình là xong" — mô hình có độ trễ hay zero phải thì không nghịch đảo chính xác được.

## Ứng dụng trong vault & thực tế

- Thuộc cụm [[MOC - Điều khiển học và Tự động hoá]]; nằm dưới [[Điều khiển phản hồi]] và được nêu trong [[PID_controller]] (mục "Các bổ sung khác").
- Lò hơi nhà máy: feed forward tải hơi (đo lưu lượng hơi) cộng với PID áp suất bao hơi — kết hợp kinh điển "feedforward–feedback"; cũng là ứng dụng của [[Điều khiển tầng (cascade control)]] (vòng lưu lượng gió/nhiên liệu bên trong).
- Bồn trộn/nhiệt độ động cơ: feed forward theo lưu lượng hoặc nhiệt độ vào; kết hợp [[Gain scheduling]] khi độ lợi van thay đổi theo vị trí.
- Ở tầng thiết bị: tín hiệu feed forward được tính trong [[PLC]]/[[DCS]] và cộng tại khối tổng; với hệ có [[Dead time]] lớn, feed forward từ nhiễu đo được thường phản ứng nhanh hơn cả [[Smith predictor]].
- Nối sang tư duy hệ thống: [[Độ trễ]] — dự báo/đi trước để tránh dao động do trễ.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Quên rằng feed forward không sửa được sai lệch bền vững:** nếu không có khâu tích phân trong vòng phản hồi, sai số tĩnh do mô hình sai sẽ tồn tại mãi.
- **Không chuẩn hoá thứ nguyên:** $G_{\text{ff}}$ nối giữa nhiệt độ và % van phải gồm cả hệ số van; sai thang đo là sai lệch thấy rõ.
- **Đặt feed forward ở nơi bị bão hòa:** khi $u_{\text{ff}}$ chiếm hết dải 0–100%, PID chỉ còn "thừa thiếu" → dễ windup, xem [[Integral windup]].
- **Bỏ qua động học:** dùng hằng số tĩnh khi tín hiệu thay đổi nhanh; cần lead-lag hoặc bộ lọc.

Câu hỏi tự kiểm: (1) Vì sao feed forward không làm đổi phương trình đặc trưng vòng kín, và vì sao điều đó không có nghĩa nó "vô hại tuyệt đối"? (2) Trong ví dụ bồn trộn, nếu $T_c$ đo được nhưng lưu lượng nước nóng thực bị thiếu do áp suất giảm, phần nào do feed forward lo, phần nào do phản hồi? (3) Với đối tượng có trễ $e^{-sL}$, vì sao không thể tính $G_{\text{ff}} = G_p^{-1}$ một cách chính xác?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Điều khiển phản hồi]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Hàm truyền]], [[PID_controller]]

## Liên kết trong vault

- [[PID_controller]]
- [[Điều khiển phản hồi]]
- [[Gain scheduling]]
- [[Smith predictor]]
- [[Dead time]]

## Ghi nguồn

- **Wikipedia:** [Feed forward (control)](https://en.wikipedia.org/wiki/Feed_forward_(control))
- **Giáo trình:** Åström & Murray, *Feedback Systems* — chương về feedforward và điều khiển nhiễu đo được.
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Các bổ sung khác".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
