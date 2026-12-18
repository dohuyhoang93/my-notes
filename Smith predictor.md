---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000001"
name: "Smith predictor"
skos:prefLabel: "Smith predictor"
skos:altLabel:
  - "Bộ dự báo Smith"
skos:definition: "Cấu trúc bộ đệm dự báo dùng để bù trễ chết (dead time) lớn trong hệ điều khiển: ước lượng output trễ rồi dịch nhánh phản hồi về thời điểm hiện tại, tránh làm dao động hệ."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-18T09:41:00+07:00"
inLanguage: "vi"
keywords:
  - smith-predictor
  - dead-time
  - control
tags:
  - smith-predictor
  - dead-time
  - control
source: "https://en.wikipedia.org/wiki/Smith_predictor"
creativeWorkStatus: "seed"
---

# Smith predictor

## Định nghĩa cốt lõi (Definition)

**Smith predictor** (bộ dự báo Smith; O. J. M. Smith, 1957) là cấu trúc bù trễ chết cho vòng điều khiển phản hồi. Đối tượng có trễ được mô hình thành $G(s)e^{-sL}$: phần động học $G(s)$ (không trễ) mắc song song với một bản sao có trễ $G(s)e^{-sL}$ trong máy tính. Bộ điều khiển không nhận giá trị đo thật $y(t)$ mà nhận **giá trị dự báo**

$$
\hat{y}(t) = y_0(t) + \bigl[y(t) - y_0(t-L)\bigr]
$$

trong đó $y_0(t)$ là đầu ra của mô hình không trễ và $y_0(t-L)$ là đầu ra mô hình bị làm trễ bởi $L$. Số hạng trong ngoặc là **hiệu chỉnh sai lệch mô hình**: bằng 0 khi mô hình đúng. Khi đó vòng kín có phương trình đặc trưng $1 + C(s)G(s) = 0$ thay vì $1 + C(s)G(s)e^{-sL} = 0$ — trễ chết bị đẩy ra khỏi bài toán ổn định dù đầu ra thật vẫn bị trễ $L$.

## Trực giác & ẩn dụ

**Ẩn dụ vòi sen nước nóng.** Bạn mở vòi và mất khoảng $L$ giây nước nóng mới tới đầu sen. Người không có mô hình trong đầu sẽ mở thêm nóng vì "vẫn lạnh", rồi bị bỏng khi nước nóng tới; người có mô hình tự tính "mình đang mở *bao nhiêu* nước nóng, $L$ giây nữa đầu sen sẽ ở khoảng bao nhiêu độ" — người đó điều chỉnh theo nhiệt độ *dự báo*, còn nhiệt độ thật đo được chỉ dùng để sửa mô hình (ví dụ phát hiện đường ống bị tắc). Ẩn dụ khớp ở chỗ: tín hiệu điều khiển vẫn phải "chờ" vật lý, nhưng quyết định điều khiển thì không còn chờ thông tin.

**Chỗ ẩn dụ chưa khớp:** (1) mô hình của bạn phải đúng cả ba tham số — gain $K$, hằng số thời gian $T$ và trễ $L$; nếu bạn tính sai $L$, "nhiệt độ dự báo" lệch và sai lệch đó cũng chỉ hiện ra sau $L$ giây. (2) Ẩn dụ giả định đường ống không bao giờ tự đổi độ dài; trong nhà máy $L$ thay đổi theo lưu lượng (lưu lượng giảm → trễ tăng). (3) Nếu đối tượng vốn không ổn định khi hở (open-loop unstable, ví dụ bình phản ứng đang tự tăng nhiệt), dự báo dựa trên mô hình không trễ có thể phân kỳ — cần biến thể Smith sửa đổi (modified Smith predictor).

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đối tượng |
|---|---|---|
| Lý thuyết | $e^{-sL}$ có $\lvert e^{-j\omega L}\rvert = 1$ — không giảm biên độ, chỉ trừ pha tuyến tính theo $\omega$; đó là lý do trễ chết phá ổn định nhanh hơn một khâu quán tính | [[Lý thuyết điều khiển cổ điển]], [[Hàm truyền]], [[Dead time]] |
| Cấu trúc | Vòng trong máy tính: mô hình $G(s)$ + bộ làm trễ $e^{-sL}$ + khâu bù sai lệch; tương đương một dạng của Internal Model Control (IMC) | [[Điều khiển phản hồi]], [[PID_controller]] |
| Hiện thực số | Mô hình rời rạc FOPDT chạy trong [[PLC]]/[[DCS]]: bộ đệm vòng lưu $u$ hoặc $y_0$ qua $L/\Delta t$ mẫu | [[PLC]], [[DCS]] |
| Hệ thật | Lò hơi quá nhiệt, cột chưng cất, pH sau bồn trộn, sấy băng tải — nơi $L \gtrsim T$ | [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu làm tròn để tính tay.)* Đối tượng bậc nhất có trễ: $G_p(s) = \dfrac{2\,e^{-20s}}{10s + 1}$ (thang đo: %.°C⁻¹; thời gian tính bằng giây).

1. **Không bù (PI chỉnh thận trọng, luật SIMC với $\tau_c = L = 20$ s):**
   $K_c = \dfrac{T}{K(\tau_c + L)} = \dfrac{10}{2 \cdot 40} = 0{,}125$; $T_i = \min(T, 4(\tau_c+L)) = 10$ s.
   Vòng kín có hằng số thời gian trội $\approx \tau_c + L = 40$ s, nên thời gian xác lập 2% cỡ $4 \times 40 = 160$ s (chưa kể 20 s đầu "chết" hoàn toàn).
2. **Có Smith predictor, mô hình đúng:** vòng hở bộ điều khiển nhìn thấy $G(s) = 2/(10s+1)$, chọn $\lambda = 2$ s:
   $K_c = \dfrac{T}{K\lambda} = \dfrac{10}{2\cdot 2} = 2{,}5$ (gấp **20 lần**), $T_i = T = 10$ s.
   Tần số cắt $\omega_c \approx K_c K / T = 0{,}5$ rad/s. Kiểm tra pha tại $\omega_c$: khâu quán tính $-\arctan(10 \cdot 0{,}5) = -78{,}7^\circ$; khâu I của PI $-\arctan(1/(T_i\omega_c)) = -\arctan(0{,}2) = -11{,}3^\circ$; cộng lại $-90^\circ$ → biên dự trữ pha **90°**. Sau 20 s trễ bắt buộc, đầu ra xác lập trong thêm $3\lambda\text{–}4\lambda \approx 6\text{–}8$ s, tổng ≈ 26–28 s.
3. **Sai mô hình 4 s:** trễ thật 24 s, mô hình ghi 20 s. Tại $\omega_c = 0{,}5$ rad/s, trễ dư 4 s thêm $-\omega \cdot 4\ \text{rad} = -2\ \text{rad} = -114{,}6^\circ$ → pha tổng $\approx -205^\circ$, biên dự trữ pha **âm** → vòng dao động/mất ổn định. Phải giảm $K_c$ khoảng 3 lần (hoặc tăng $\lambda$ lên 4–6 s) để trễ dư chỉ còn chiếm $\le 30\text{–}40^\circ$ pha.

Bài học: lợi ích lớn nhất của Smith predictor đi kèm yêu cầu **đo $L$ chính xác và theo dõi nó khi lưu lượng thay đổi**.

## So sánh & phân biệt

| Tiêu chí | Smith predictor | PI thuần (giảm gain) | IMC / bộ bù trễ tổng quát | MPC |
|---|---|---|---|---|
| Cần mô hình quá trình? | Có, $K$, $T$, $L$ (hoặc mô hình rời rạc) | Không bắt buộc | Có, đầy đủ hơn | Có, đa biến |
| Ảnh hưởng trễ chết tới ổn định | Bị loại khỏi phương trình đặc trưng nếu mô hình đúng | Vẫn còn trong vòng; phải chọn $\omega_c L$ nhỏ | Tương tự Smith (Smith là IMC cho trễ) | Dự báo qua mô hình, xử lý được ràng buộc |
| Bền với sai lệch mô hình | Kém hơn | **Tốt nhất** | Trung bình | Tốt nhưng đắt |
| Khi nào dùng | $L$ lớn, đo được, ổn định | $L \le 0{,}5T$; thà chậm mà chắc | Cần chiết tách mô hình mạnh | Nhiều biến, ràng buộc |

**Hiểu lầm thường gặp:** "Smith predictor làm đầu ra thật xuất hiện sớm hơn $L$" — sai; đầu ra vật lý không thể đáp ứng trước $L$, thứ được cải thiện là **biên ổn định** để bộ điều khiển được phép mạnh hơn. Hiểu lầm thứ hai: "lắp Smith predictor xong không cần chỉnh định" — vẫn phải chọn $C(s)$ cho phần không trễ $G(s)$; Smith predictor chỉ dịch chuyển bài toán.

## Ứng dụng trong vault & thực tế

- Là một trong bảy khái niệm Lớp 1 gom bởi [[MOC - Điều khiển học và Tự động hoá]]; đọc cùng [[Dead time]] (nguyên nhân gốc) và [[PID_controller]] (mục "Hạn chế").
- Trong [[DCS]]/[[PLC]], Smith predictor được cấu hình như khối tính toán bổ sung (delay block trên đầu ra mô hình) trước khối PID; nghĩa vụ vận hành là kiểm tra định kỳ thời gian vận chuyển thực tế (băng tải, đường ống) xem còn khớp $L$ đã nhập.
- Liên hệ với [[Feed forward]]: nếu đo được nhiễu trước khi nó đi qua trễ, feed forward phản ứng được sớm hơn cả Smith predictor; hai cơ chế bổ sung cho nhau.
- Nối sang tư duy hệ thống: [[Độ trễ]] — cùng một hiện tượng "hành động hôm nay, kết quả thấy sau", được người điều khiển bằng mô hình nội thay vì tăng liều.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm bù trễ với xoá trễ:** dự báo giúp chọn gain lớn hơn, nhưng thời gian xác lập không thể nhỏ hơn $L$. Nếu chỉ tiêu đặt ra là "đáp ứng < 20 s" với $L = 20$ s thì bài toán không có lời giải bằng điều khiển.
- **Chỉ mô hình hoá gain:** bỏ qua sai khác $T$ và đặc biệt $L$; nhớ rằng sai $L$ chỉ biểu hiện sau $L$ giây nên trong 20 s đầu hệ "có vẻ đúng".
- **Dùng cho đối tượng không ổn định khi hở** mà không sửa cấu trúc: mô hình không trễ vẫn chứa cực bên phải; sai lệch nhỏ cũng phân kỳ.
- **Quên khâu bão hoà:** nếu van bão hoà 100%, phần dự báo vẫn "tưởng" mình đang điều khiển mạnh hơn thực tế → tích lũy tích phân, xem [[Integral windup]].

Câu hỏi tự kiểm: (1) Với $G_p = 2e^{-20s}/(10s+1)$, vì sao cùng một PI mà $K_c$ được phép gấp 20 lần khi có Smith predictor? (2) Nếu băng tải chạy chậm đi một nửa, tham số nào của mô hình sai và sai lệch xuất hiện khi nào? (3) Trong sơ đồ khối, số hạng $y(t) - y_0(t-L)$ có giá trị gì khi mô hình đúng, và nó bù cái gì khi mô hình sai?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Hàm truyền]], [[Điều khiển phản hồi]]

## Ghi nguồn

- **Wikipedia:** [Smith predictor](https://en.wikipedia.org/wiki/Smith_predictor)
- **Bài báo gốc:** O. J. M. Smith (1957), "Closer control of loops with dead time", *Chemical Engineering Progress*, 53(5), 217–219.
- **Giáo trình:** Åström & Murray, *Feedback Systems*, ch. 11 (mục Smith predictor / dead-time compensation).
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Hạn chế" trỏ đến đây cho đối tượng có trễ chết lớn.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
