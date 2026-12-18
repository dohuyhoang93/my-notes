---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000002"
name: "Integral windup"
skos:prefLabel: "Integral windup"
skos:altLabel:
  - "Tích lũy khâu tích phân"
skos:definition: "Hiện tượng khâu tích phân (I) của bộ điều khiển PID tiếp tục tích lũy sai số khi đầu ra đã đạt giới hạn (bão hòa), gây vọt lố kéo dài sau khi sai số thay đổi."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Điều khiển phản hồi]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
  - "[[PID_controller]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-18T09:43:00+07:00"
inLanguage: "vi"
keywords:
  - integral-windup
  - anti-windup
  - pid
tags:
  - integral-windup
  - anti-windup
  - pid
source: "https://en.wikipedia.org/wiki/Integral_windup"
creativeWorkStatus: "seed"
---

# Integral windup

## Định nghĩa cốt lõi (Definition)

**Integral windup** (tích lũy tích phân, còn gọi *reset windup*) là hiện tượng bộ điều khiển có khâu tích phân (I của [[PID_controller]], hoặc khâu I trong vòng ngoài của [[Điều khiển tầng (cascade control)]]) tiếp tục tích lũy sai số trong khi **đầu ra thực tế đã bị bão hòa** — van đã mở 100%, bộ gia nhiệt đã kịch công suất, bơm đã hết lưu lượng. Trạng thái tích phân $I(t) = K_i \int_0^t e(\tau)\,d\tau$ vẫn tăng đều theo sai số $e = SP - PV$ dù ngõ ra thực chỉ có thể là $u_{\text{sat}} = 100\%$. Khi PV đuổi kịp setpoint (hoặc vượt qua), khâu I phải "trả nợ" hết phần ảo đã tích để đầu ra kịp đảo chiều — trong lúc đó đầu ra vẫn giữ nguyên ở biên bão hòa, đầu ra quá trình vọt lố cao và kéo dài. Bản chất: **bão hòa cơ cấu chấp hành biến vòng kín thành vòng hở, nhưng bộ tích phân không biết điều đó**.

## Trực giác & ẩn dụ

**Ẩn dụ chân ga lên dốc.** Tài xế muốn giữ 60 km/h khi lên dốc: xe đang chậm 40 km/h, anh ta đạp ga sâu dần cho tới khi ga **kịch sàn**. Xe không nhanh thêm vì động cơ hết công suất, nhưng độ "muốn nhấn thêm" của tài xế vẫn tiếp tục tăng (tức là chân ga lý thuyết muốn nhấn gấp đôi sức máy). Khi xe qua đỉnh dốc, tài xế vẫn giữ nguyên độ "đã định nhấn" đó, xe lao vọt lên 80 km/h rồi mới kịp nhả. Khâu I chính là trí nhớ "vẫn còn thiếu" ấy; bão hòa van là "kịch sàn".

**Chỗ ẩn dụ chưa khớp:** (1) tài xế có thể nhả ga ngay khi thấy xe qua đỉnh, còn bộ điều khiển chỉ giảm tích phân khi sai số **đổi dấu**, mà lúc ấy xe đã vọt lố rồi; (2) trong hệ nhiều tầng, "chân ga" của vòng ngoài là **setpoint** gửi cho vòng trong — nên phần "nhấn quá tay" nằm kín trong setpoint ảo chứ không lộ ra ở van; (3) ẩn dụ không cho thấy khâu tỷ lệ P có thể *giảm* khi sai số đổi dấu trong lúc I vẫn lớn, tạo ra một khoảng "trung tính" kéo dài trước khi đầu ra thực sự giảm.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đối tượng |
|---|---|---|
| Lý thuyết | Hệ trở thành **phi tuyến** do khâu bão hòa $u = \mathrm{sat}(u_{\text{pid}}, u_{\min}, u_{\max})$; phân tích tuyến tính (Nyquist, hàm truyền) không nhìn thấy windup vì nó giả định đầu ra không giới hạn | [[Lý thuyết điều khiển cổ điển]], [[Hàm truyền]] |
| Trạng thái | Trạng thái tích phân $I$ tách khỏi ngõ ra thực: $I$ tăng không giới hạn, còn $u_{\text{cmd}} = P + I + D$ bị cắt; độ lệch $I - I_{\text{hữu ích}}$ đo mức "nợ ảo" | [[Điều khiển phản hồi]], [[PID_controller]] |
| Cơ chế khắc phục | Ngừng tích phân khi bão hòa, kẹp $I$, hoặc tính ngược từ đầu ra thực — xem [[Anti-windup]] | [[Anti-windup]] |
| Hiện thực & nhà máy | Khối PID trong [[PLC]]/[[DCS]] có tùy chọn giới hạn ngõ ra + chống windup; khởi động lò, van hơi mở 100%, [[Biến tần (VFD)]] chạm giới hạn dòng | [[PLC]], [[DCS]], [[Biến tần (VFD)]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu làm tròn để tính tay.)* Bộ PI dạng song song: $u = K_p e + I$, $K_p = 2\ \%/\mathrm{°C}$, $K_i = 0{,}5\ \%/(\mathrm{°C}\cdot s)$, đầu ra lò gia nhiệt giới hạn $[0; 100]\%$, $I(0) = 0$.

1. **Bão hòa.** Ban đầu $e = SP - PV = 20\ \mathrm{°C}$ → $P = 40\%$; $I$ tăng với tốc độ $K_i e = 0{,}5 \times 20 = 10\ \%/s$. Sau 6 s, $I = 60\%$, $u = 100\%$ và bắt đầu bị cắt.
2. **Tích lũy trong bão hòa.** Giả sử trong 60 s tiếp theo nhiệt độ chưa kịp tăng (quán tính nhiệt) nên $e$ vẫn ≈ 20 °C. Không có anti-windup, $I$ tăng thêm $10 \times 60 = 600\%$ → $I = 660\%$, trong khi đầu ra thực vẫn chỉ 100%.
3. **Trả nợ.** Khi PV vượt setpoint tới $e = -5\ \mathrm{°C}$: $P = -10\%$, nhưng $u_{\text{cmd}} = -10 + I$. Ngõ ra chỉ bắt đầu giảm dưới 100% khi $I < 110\%$, tức phải khử $660 - 110 = 550\%$ với tốc độ $K_i\lvert e\rvert = 2{,}5\ \%/s$ → **220 s** nữa lò vẫn đang chạy hết công suất dù đã quá nhiệt. Đó là phần vọt lố kéo dài đặc trưng của windup.
4. **Có anti-windup (ngừng tích phân khi bão hòa):** $I$ dừng ở 60%. Tại $e = 0$: $u = 60\%$; tại $e = -5$: $u = -10 + 60 = 50\%$ — đầu ra giảm ngay thay vì chờ 220 s. Xem cách tính back-calculation trong [[Anti-windup]].

Lưu ý: con số 220 s phụ thuộc giả định "e giữ nguyên"; trong hệ thật $e$ biến thiên nên thời gian khác, nhưng cấu trúc "tích lũy vượt xa biên → trả nợ chậm" là bất biến.

## So sánh & phân biệt

| Tiêu chí | Integral windup | Anti-windup | Bão hòa (saturation) |
|---|---|---|---|
| Là gì | *Hiện tượng* trạng thái tích phân lớn hơn mức cơ cấu chấp hành dùng được | *Cơ chế* giữ trạng thái tích phân khớp với đầu ra thực | *Giới hạn vật lý* của van/động cơ/bộ gia nhiệt |
| Quan hệ nhân quả | Hậu quả của bão hòa kéo dài | Chữa hậu quả, không xóa bão hòa | Nguyên nhân |
| Cách nhận biết | Vọt lố dài, đầu ra ở biên 100% (hoặc 0%) suốt thời gian dài sau khi PV đã vượt SP | Vọt lố ngắn, đầu ra đảo chiều gần như ngay khi $e$ đổi dấu | Van/động cơ không thể làm hơn; đồng hồ đo thấy ngõ ra bị kẹp |

**Phân biệt thêm:** windup khác với *vọt lố do gain quá cao* (dao động nhanh, biên độ lớn, không cần chạm giới hạn) và khác với *sai lệch tĩnh* (do thiếu khâu I). **Hiểu lầm thường gặp:** (a) "đã giới hạn ngõ ra trong code là xong" — kẹp $u$ mà không chạm tới trạng thái $I$ chính là nguyên nhân điển hình của windup; (b) "windup chỉ xảy ra khi khởi động máy" — bất kỳ nhiễu lớn, thay đổi setpoint, hay vòng ngoài cascade bão hòa setpoint cấp cho vòng trong đều gây ra; (c) "giảm $K_i$ là cách chữa" — làm chậm cả đáp ứng bình thường ở mọi điểm làm việc; (d) "trên giấy tờ vòng kín ổn định nên không có windup" — phân tích tuyến tính không thấy khâu bão hòa.

## Ứng dụng trong vault & thực tế

- Thuộc cụm [[MOC - Điều khiển học và Tự động hoá]]; là một trong các khái niệm hẹp hơn của [[Điều khiển phản hồi]].
- Được nhắc trực tiếp trong [[PID_controller]] (mục "Các cải tiến thực tế → Chống integral windup") và là đối tượng của [[Anti-windup]].
- Trong nhà máy: lò nung khởi động (van khí đốt mở 100% suốt 20–30 phút), điều khiển mức bồn nước khi bơm đã hết công suất, điều tốc [[Biến tần (VFD)]] chạm giới hạn dòng, vòng nhiệt độ trong [[DCS]] khi nhiên liệu bị hạn chế.
- Với [[Điều khiển tầng (cascade control)]]: đầu ra vòng ngoài là *setpoint* cho vòng trong; nếu bị kẹp mà vòng ngoài vẫn tích phân, setpoint biểu kiến tăng ảo — khi vòng trong chuyển sang chế độ khác, hệ giật mạnh.
- Với [[Smith predictor]]: mô hình dự báo cũng phải biết giá trị thực đã bị bão hòa; nếu không, mô hình "tưởng" van đang mở theo lệnh và dự báo sai trong suốt thời gian bão hòa.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Kẹp ngõ ra thay vì xử lý trạng thái tích phân** — xem lại mục 1 của ví dụ.
- **Bỏ qua phía âm của bão hòa:** van kẹt ở 0% khi $e$ âm kéo dài (giao mùa, tải nền thấp) cũng gây windup theo chiều ngược lại.
- **Khởi động luôn kèm windup nếu setpoint nhảy bậc:** thực hành tốt là cho setpoint leo dần (ramp) hoặc giới hạn tốc độ thay đổi setpoint — vừa tránh windup vừa tránh sốc nhiệt cho lò.
- **Cho rằng chuyển sang dạng tốc độ (incremental) là miễn nhiễm:** dạng $\Delta u$ chỉ cộng dồn sai phân nên giảm nhẹ triệu chứng, nhưng khi bão hòa kéo dài trạng thái tích lũy vẫn cần cơ chế [[Anti-windup]] rõ ràng.

Câu hỏi tự kiểm: (1) Vì sao windup cần cả hai điều kiện: khâu tích phân *và* cơ cấu chấp hành bị giới hạn? (2) Với ví dụ $I = 660\%$, $e = -5\ \mathrm{°C}$, hãy tính thời gian tới lúc ngõ ra bắt đầu giảm. (3) Nếu bộ điều khiển chỉ có P (không I), có windup không? Vì sao?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Điều khiển phản hồi]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Hàm truyền]], [[PID_controller]]

## Ghi nguồn

- **Wikipedia:** [Integral windup](https://en.wikipedia.org/wiki/Integral_windup)
- **Wikipedia (khái niệm liền kề):** [PID controller — Integral windup](https://en.wikipedia.org/wiki/PID_controller#Integral_windup)
- **Giáo trình:** Åström & Hägglund, *PID Controllers: Theory, Design, and Tuning* (1995), ch. 3 — bão hòa và anti-windup.
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Các cải tiến thực tế / Chống integral windup".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
