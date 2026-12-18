---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180060"
name: "Anti-windup"
skos:prefLabel: "Anti-windup"
skos:altLabel:
  - "Chống windup"
  - "Integral anti-windup"
skos:definition: "Cơ chế chống tích luỹ sai lệch tích phân khi cơ cấu chấp hành bão hoà: ngừng tích phân, kẹp giá trị hoặc tính ngược (back-calculation) để bộ điều khiển thoát bão hoà nhanh."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Điều khiển phản hồi]]"
skos:narrower: []
skos:related:
  - "[[Integral windup]]"
  - "[[Điều khiển phản hồi]]"
  - "[[PID_controller]]"
dateCreated: "2026-12-17T18:01:00+07:00"
dateModified: "2026-12-18T09:44:00+07:00"
inLanguage: "vi"
keywords:
  - anti-windup
  - pid
  - integral-windup
  - saturation
tags:
  - anti-windup
  - pid
  - integral-windup
  - saturation
source: "https://en.wikipedia.org/wiki/PID_controller#Integral_windup"
creativeWorkStatus: "growing"
---

# Anti-windup

## Định nghĩa cốt lõi (Definition)

**Anti-windup** (chống tích luỹ tích phân) là họ cơ chế gắn thêm vào bộ điều khiển có hành động tích phân nhằm giữ **trạng thái tích phân khớp với đầu ra mà cơ cấu chấp hành thực sự phát ra** khi bị bão hòa. Ba cách kinh điển: (1) **conditional integration** — ngừng (hoặc treo) tích phân khi ngõ ra đã bão hòa và sai số còn đẩy sâu vào bão hòa; (2) **clamping** — kẹp trạng thái I trong khoảng $[u_{\min} - P,\; u_{\max} - P]$ (hoặc trong biên cố định); (3) **back-calculation** — tính ngược từ độ lệch giữa lệnh và thực: thêm vào tích phân số hạng tỉ lệ $\frac{1}{T_t}(u_{\text{sat}} - u_{\text{cmd}})$. Đặc trưng: khi chưa bão hòa, anti-windup **không tác động gì** — đáp ứng tuyến tính và các tham số $K_p, K_i, T_t$ giữ nguyên; nó chỉ "lên tiếng" đúng lúc cơ cấu chấp hành chạm giới hạn. Nó chữa [[Integral windup]] chứ không xoá bão hòa.

## Trực giác & ẩn dụ

**Ẩn dụ bàn tay vặn núm âm lượng có cữ chặn.** Bàn tay là bộ tích phân; núm là van. Không có anti-windup, bàn tay "vặn thêm" liên tục kể cả khi núm đã chạm cữ max 100%: tay ghi nhớ một góc vặn ảo rất lớn. Khi cần giảm âm lượng, tay phải vặn ngược hết phần ảo đó trước, còn núm thì ngồi im — đó là khoảng vọt lố kéo dài. Anti-windup có ba kiểu "phụ tùng": (a) **cái chốt logic** "hễ núm chạm cữ thì ngừng vặn" → conditional integration; (b) **cái chặn hành trình** của tay → clamping; (c) **ly hợp trượt** nối tay với núm: khi núm chặn, tay vẫn quay được nhưng góc lệch bị kéo về theo vị trí núm thật → back-calculation.

**Chỗ ẩn dụ chưa khớp:** ly hợp (c) không cố định tay tại mép cữ mà vẫn cho tay tiến lên một chút trong lúc bão hòa — phần "vượt mép" ấy phụ thuộc độ cứng của ly hợp $1/T_t$; nếu ly hợp quá cứng ($T_t$ quá nhỏ), tay và núm gần như bị ghép chặt, mất tác dụng tích phân trong lúc bão hòa và có thể gây giật khi rời bão hòa. Ngoài ra khác một núm xoay, bộ điều khiển thật có thể có nhiều vòng (cascade) nên mỗi "tay vặn" bị chặn bởi một cơ cấu ở hạ lưu.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đối tượng |
|---|---|---|
| Lý thuyết | Windup là sự **lệch trạng thái**: trạng thái I vượt khỏi miền mà tín hiệu điều khiển còn tác dụng; anti-windup là vòng phản hồi bổ sung quanh khâu bão hòa (back-calculation) hoặc luật lai (conditional, clamping) | [[Điều khiển phản hồi]], [[Integral windup]] |
| Công thức | *Conditional:* $I[k] = I[k-1] + K_i e[k]\Delta t$ chỉ khi chưa bão hòa hoặc $e$ kéo ngõ ra ra khỏi bão hòa. *Back-calc:* $I[k] = I[k-1] + K_i e[k]\Delta t + \dfrac{\Delta t}{T_t}\bigl(u_{\text{sat}}[k-1] - u_{\text{cmd}}[k-1]\bigr)$ | [[PID_controller]] |
| Hiện thực | Khối PID công nghiệp có tùy chọn "anti-windup / output tracking / external reset feedback"; dạng tốc độ (incremental) cộng thêm giới hạn; chuyển chế độ tay–tự động cần "bumpless transfer" | [[PLC]], [[DCS]] |
| Hệ thật | Lò khởi động, van mở 100%, bơm liều kịch lưu lượng, [[Biến tần (VFD)]] chạm giới hạn dòng, vòng ngoài của [[Điều khiển tầng (cascade control)]] kẹp setpoint cấp cho vòng trong | [[PID_controller]], [[Biến tần (VFD)]] |

## Ví dụ dẫn chứng (worked example)

*(Tiếp ví dụ tự chế của [[Integral windup]]: $K_p = 2\%/\mathrm{°C}$, $K_i = 0{,}5\%/(\mathrm{°C}\cdot s)$, giới hạn van $[0;100]\%$, bão hòa giữ 60 s ở $e = 20\ \mathrm{°C}$, khi đó $P = 40\%$ và $I$ tăng $10\%/s$.)*

1. **Không anti-windup:** sau 6 s $I = 60\%$ và van bắt đầu kẹp; thêm 60 s nữa $I = 60 + 600 = 660\%$. Tại $e = -5\ \mathrm{°C}$ phải khử về dưới $110\%$ với tốc độ $2{,}5\%/s$ → **220 s** van vẫn ở 100%.
2. **Conditional integration (ngừng tích phân khi bão hòa):** $I$ dừng ở $60\%$. Khi $e = 0$: $u = 60\%$; khi $e = -5$: $u = -10 + 60 = 50\%$ — van giảm ngay lập tức.
3. **Clamping theo ngõ ra:** kẹp $I \in [u_{\min} - P,\; u_{\max} - P] = [-40,\; 60]\%$ → cũng dừng ở $60\%$; lưu ý biên này **trôi theo P**, nên nếu P giảm thì biên trên nới ra và I có thể tích lại — cần hiểu rõ biến thể mình chọn.
4. **Back-calculation với $T_t = 10$ s:** khi bão hòa,
   $$
   \frac{dI}{dt} = K_i e + \frac{u_{\text{sat}} - (P + I)}{T_t} = 10 + \frac{100 - 40 - I}{10} = 16 - 0{,}1 I
   $$
   → cân bằng tại $I_\infty = 160\%$ (với hằng số thời gian $T_t = 10$ s). Tại $e = -5\ \mathrm{°C}$: lệnh $-10 + 160 = 150\%$ vẫn bị kẹp, nhưng $\frac{dI}{dt} = -2{,}5 + \frac{100 - 150}{10} = -7{,}5\%/s$, nên $I$ từ $160$ về $110$ mất $\approx 6{,}7$ s — van bắt đầu hạ sau khoảng **7 s** thay vì 220 s.
5. **Chọn $T_t$:** công thức chung $I_\infty = (u_{\max} - P) + T_t K_i e = 60 + 10T_t$ (%). Chọn $T_t = 2$ s → $I_\infty = 80\%$, van hạ nhanh hơn nhưng ít "mượt"; chọn $T_t = 20$ s → $I_\infty = 260\%$, phục hồi chậm. Thực hành thường lấy $T_t \approx \sqrt{T_i T_d}$ (hoặc cỡ $T_i/2 \text{–} T_i$) rồi chỉnh theo đáp ứng.

## So sánh & phân biệt

| Tiêu chí | Conditional integration | Clamping | Back-calculation |
|---|---|---|---|
| Bản chất | Luật logic bật/tắt tích phân | Giới hạn cứng biên trạng thái I | Vòng phản hồi mềm từ ngõ ra thực về trạng thái I |
| Điểm mạnh | Đơn giản, không cần thêm tham số, I không "vượt mép" | Rất dễ cài, bảo đảm I có biên | Chuyển tiếp êm, không giật khi rời bão hòa, hợp với hệ bão hòa nhiều mức (rate limit) |
| Điểm yếu | Có thể "treo" I ở giá trị chưa tối ưu; nhạy logic đổi dấu | Biên phụ thuộc P (thay đổi theo thời gian); kẹp quá tay mất tích phân hữu ích | Cần chọn $T_t$; $T_t$ quá nhỏ làm hệ gắt, có thể dao động |
| Khi dùng | Vòng đơn giản, đối tượng chậm | Giới hạn an toàn bổ sung, khởi động | [[DCS]]/[[PLC]] hiện đại, vòng có nhiều cơ cấu chấp hành hoặc cần bump-less |

**Phân biệt với khái niệm lân cận:** anti-windup ≠ **giới hạn ngõ ra** (output limit chỉ cắt tín hiệu, chính là điều *gây ra* windup nếu thiếu cơ chế trạng thái); ≠ **tắt khâu I** (vẫn cần I để triệt sai lệch tĩnh ở xác lập); ≠ **bão hòa** (bão hòa là thuộc tính vật lý, anti-windup là thuật toán). **Hiểu lầm thường gặp:** (a) "kẹp ngõ ra trong code là đủ" — thiếu điều chỉnh trạng thái I; (b) "$T_t$ càng nhỏ càng tốt" — kéo ly hợp quá cứng, mất độ mượt và có thể gây vọt lố ngược; (c) "bật anti-windup xong phải chỉnh lại PID" — khi chưa bão hòa đáp ứng tuyến tính không đổi, nên tham số giữ nguyên; chỉ hành vi lúc bão hòa thay đổi; (d) "cascade chỉ cần cơ chế ở vòng trong" — vòng ngoài kẹp setpoint cũng phải có giới hạn/anti-windup riêng.

## Ứng dụng trong vault & thực tế

- Là note anh em của [[Integral windup]] trong cụm [[MOC - Điều khiển học và Tự động hoá]]; được nhắc trong [[PID_controller]] (mục "Chống integral windup", dạng song song/back-calculation).
- Trong nhà máy: khối PID của [[PLC]] và [[DCS]] thường có tham số "output high/low limit" đi kèm "anti-windup" hoặc đầu vào "external reset feedback" (tín hiệu vị trí van thật quay về khối tích phân); khi chuyển tay/tự động cần bumpless transfer để tránh giật.
- Với [[Điều khiển tầng (cascade control)]]: đầu ra vòng ngoài là setpoint vòng trong, phải kẹp trong dải mà vòng trong làm được; nếu không, vòng ngoài tích phân vô ích và khi vòng trong đổi chế độ sẽ giật.
- Với [[Smith predictor]]: mô hình dự báo phải nhận đúng tín hiệu đã bão hòa $u_{\text{sat}}$, nếu không dự báo lệch trong suốt thời gian van kẹp.
- Với [[Biến tần (VFD)]]: giới hạn dòng/mô-men làm ngõ ra "bão hòa" mà người dùng thường không để ý.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Đối xử với anti-windup như một bộ điều khiển mới:** nó là phần bổ sung quanh khâu bão hòa; cấu trúc tuyến tính $C(s)$ không đổi.
- **Quên anti-windup ở vòng ngoài của cascade hoặc ở mô hình Smith predictor:** bão hòa xảy ra ở "biên giới" giữa các khối, không chỉ ở van.
- **Dùng clamping với biên cố định mà không tính đến P:** $I$ có thể kẹp ở 100% khiến $u = P + I$ vượt xa 100% ngay khi rời bão hòa → vẫn vọt lố; nên kẹp theo $u_{\max} - P$ hoặc dùng back-calculation.
- **Chỉ thử nghiệm chế độ khởi động:** kiểm tra cả bước setpoint lớn giữa chừng, nhiễu tải lớn và chuyển tay/tự động.

Câu hỏi tự kiểm: (1) Ba cách anti-windup trên khác nhau ở chỗ nào về mặt "trạng thái I lúc bão hòa"? (2) Với ví dụ trên, tính $I_\infty$ khi $T_t = 5$ s và $T_t = 20$ s; giải thích ý nghĩa đánh đổi. (3) Vì sao nói anti-windup không làm thay đổi đáp ứng tuyến tính của vòng kín?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Điều khiển phản hồi]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Integral windup]], [[Điều khiển phản hồi]], [[PID_controller]]

## Liên kết trong vault

- [[Integral windup]]
- [[PID_controller]]
- [[Điều khiển phản hồi]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/PID_controller#Integral_windup>
- **Wikipedia (khái niệm rộng):** [PID controller](https://en.wikipedia.org/wiki/PID_controller)
- **Wikipedia (hiện tượng):** [Integral windup](https://en.wikipedia.org/wiki/Integral_windup)
- **Giáo trình:** Åström & Hägglund, *PID Controllers: Theory, Design, and Tuning* (1995); Åström & Murray, *Feedback Systems*, ch. 11.
- **Liên kết trong vault:** [[Integral windup]]
- **Liên kết trong vault:** [[PID_controller]]
- **Liên kết trong vault:** [[Điều khiển phản hồi]]
