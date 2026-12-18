---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180026"
name: "Độ trễ"
skos:prefLabel: "Độ trễ"
skos:altLabel:
  - "Delay"
  - "Time lag"
  - "Độ trễ hệ thống"
skos:definition: "Khoảng thời gian giữa hành động và khi tác động của nó được quan sát; độ trễ dài làm người điều khiển phản ứng quá mức và gây dao động."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader:
  - "[[Động lực học hệ thống]]"
skos:narrower: []
skos:related:
  - "[[Vòng phản hồi]]"
  - "[[Tồn lượng và dòng]]"
  - "[[Dead time]]"
  - "[[Smith predictor]]"
dateCreated: "2026-12-17T18:00:26+07:00"
dateModified: "2026-12-18T23:18:00+07:00"
inLanguage: "vi"
keywords:
  - delay
  - lag
  - oscillation
  - systems-thinking
tags:
  - delay
  - lag
  - oscillation
  - systems-thinking
source: "https://en.wikipedia.org/wiki/System_dynamics"
creativeWorkStatus: "growing"
---

# Độ trễ

## Định nghĩa cốt lõi (Definition)

**Độ trễ** (*delay*, *time lag*) là khoảng thời gian giữa lúc một nguyên nhân thay đổi và lúc tác động của nó được quan sát hoặc trở thành kết quả. Trong [[Động lực học hệ thống]], độ trễ không phải "nhiễu" cần bỏ qua mà là **thành phần cấu trúc**: nó xuất hiện ở khâu đo lường, ra quyết định, vận chuyển và phản hồi vật lý, khiến vòng phản hồi đáng lẽ ổn định lại trở thành nguồn dao động.

Hai họ thường gặp:

- **Trễ vật chất** (*material delay*): hàng đang đi trên đường, quyết định tuyển dụng đang chờ người vào việc. Vật chất rời nơi này nhưng chỉ xuất hiện ở nơi kia sau một thời gian; thường được mô hình hoá thành chuỗi [[Tồn lượng và dòng]] trung gian (*pipeline*).
- **Trễ thông tin** (*information delay*): cảm biến báo muộn, báo cáo tháng chỉ có sau khi tháng đã qua, nhận thức chậm rằng thị trường đã đổi; thường là bộ làm mượt bậc nhất (*first-order lag*).

Trong điều khiển kỹ thuật, trễ vận chuyển thuần gọi là **[[Dead time]]**, còn quán tính của tồn lượng gắn với hằng số thời gian của [[Hàm truyền]]. Điểm chung dễ nhớ: **độ trễ rút ngắn phần "nhìn thấy" của vòng phản hồi, khiến người điều khiển ra tay khi thông tin đã cũ**.

## Trực giác & ẩn dụ

Ẩn dụ gần gũi là **vòi sen nóng lạnh đặt xa bình nóng lạnh**. Bạn thấy nước hơi mát, vặn mạnh hơn về phía nóng. Nước ấm chưa tới ngay vì còn đi qua đoạn ống; không thấy đổi, bạn vặn tiếp. Khi nước nóng cuối cùng cũng tới, nó phỏng cho bạn một cái; bạn vội vặn lạnh sang cực kia — và từ đó vòi sen thành trò chơi "nóng – lạnh" lặp lại.

Ẩn dụ khớp ở chỗ: **hành động điều chỉnh đúng hướng nhưng sai thời điểm**; thất bại không do thiếu nỗ lực mà do thiếu kiên nhẫn với độ trễ. Chỗ chưa bao trùm: khi độ trễ rất dài ở nhiều khâu (ví dụ đào tạo giáo viên), pha trễ có thể khiến người ta xây thêm trường đúng lúc dân số đã giảm.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đi xuống tầng dưới bắt gì |
|---|---|---|
| **Lý thuyết & điều khiển** | Trễ làm tăng độ trễ pha (*phase lag*) theo tần số; biên ổn định của vòng kín co lại khi trễ tăng | Vòng phản hồi có lợi ích nhưng quá trễ sẽ mất ổn định |
| **Mô hình hóa** | Dấu trễ `//` trên mũi tên nhân quả; mô phỏng bằng chuỗi tồn lượng trung gian hoặc khâu trễ thuần `e^(−Ls)` | Phải xác định trễ nằm ở kênh vật chất hay thông tin, và dài bao nhiêu so với nhịp thay đổi của hệ |
| **Cơ chế hành vi** | Vọt lố (*overshoot*), dao động tắt dần hoặc không tắt, "bò" liên tục (*hunting*), hiệu ứng cái roi da (*bullwhip*) | Cùng mức phản ứng "vừa phải" có thể ổn định hay dao động chỉ vì thay đổi độ trễ |
| **Hệ thống thật** | Tuyển dụng và đào tạo, phê duyệt xây dựng, chính sách tiền tệ, chuỗi cung ứng, phản hồi trong đánh giá | Độ trễ thường bị số liệu ngắn hạn che khuất nên dễ suy diễn sai |
| **Trong vault & điều khiển** | [[Dead time]], [[Smith predictor]], [[Hàm truyền]], [[Tiêu chuẩn ổn định Nyquist]], [[Integral windup]] | Nơi độ trễ được định lượng bằng toán thay vì mô tả bằng lời |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải dữ liệu thật.)* Một phòng họp có lò sưởi điện ở góc phòng và cảm biến nhiệt đặt gần cửa sổ. Nhiệt độ phòng là một **tồn lượng**, công suất lò là **dòng** nhiệt vào. Giả sử cảm biến chỉ thấy thay đổi khoảng 30 phút sau khi lò bật/tắt, và nhiệt độ còn trôi thêm một lúc do quán tính.

1. Phòng 19°C, mục tiêu 20°C: lò bật hết công suất.
2. Sau 30 phút cảm biến mới thấy tăng; khi nó đọc 20°C thì phòng thực đã khoảng 23–24°C.
3. Bộ điều khiển ngắt lò, nhưng đà nhiệt còn đẩy phòng lên cao hơn. Vài giờ sau phòng lạnh dần; cảm biến chỉ báo 19°C khi phòng đã xuống khoảng 16–17°C, và lò lại bật tối đa.
4. Kết quả: nhiệt độ **dao động quanh 20°C với biên độ rộng** dù lò chỉ có hai trạng thái bật hết/tắt hẳn.

**Cách xử lý theo độ trễ:** (a) *giảm "gain"* — dùng van tỷ lệ, bật công suất tăng dần theo mức lệch thay vì bật/tắt nhị phân; (b) *giảm trễ quan sát* — đặt cảm biến gần vùng cần kiểm soát hơn, đo sớm hoặc tính dự báo; (c) *bù trễ bằng mô hình* — ý tưởng của [[Smith predictor]] cho [[Dead time]]; (d) *chờ đủ lâu trước khi kết luận* — đừng đánh giá chế độ vận hành mới trước khi nó vượt qua độ trễ của chính hệ.

## So sánh & phân biệt

| Tiêu chí | **Độ trễ** | **[[Dead time]]** | **[[Tồn lượng và dòng]]** | **[[Vòng phản hồi]]** |
|---|---|---|---|---|
| Bản chất | Khoảng thời gian giữa nguyên nhân và tác động quan sát được | Trễ vận chuyển thuần: đầu vào chưa tạo đầu ra nào trong khoảng L | Đại lượng tích luỹ và tốc độ thay đổi của nó | Chuỗi nhân quả khép kín |
| Biểu diễn | Dấu `//`, trễ thông tin/vật chất | Hàm truyền có thừa số `e^(−Ls)` | `dx/dt = inflow − outflow` | Mũi tên +/−, R/B |
| Hậu quả chính | Phản ứng chậm, vọt lố và dao động khi điều chỉnh mạnh | Giới hạn tần số đáp ứng của bộ điều khiển | Quán tính, bộ nhớ của hệ | Tăng cường hoặc cân bằng |
| Quan hệ | Là thuộc tính thời gian của cấu trúc | Một dạng cực đoan của độ trễ | Tồn lượng lớn thường tạo ra trễ | Vòng B cộng trễ dài dễ dao động |
| Ví dụ | Vòi sen đặt xa bình nóng, báo cáo tháng | Băng chuyền dài, đường ống dài | Mực nước bồn, nợ, hàng tồn | Máy điều nhiệt, lãi kép |

## Ứng dụng trong vault & thực tế

- **Chuỗi cung ứng:** đặt hàng vượt nhu cầu thực, kết hợp trễ giao hàng và trễ thông tin, sinh hiệu ứng cái roi da (*bullwhip*): nhu cầu bán lẻ dao động nhẹ nhưng đơn hàng về nhà máy dao động rất mạnh.
- **Chính sách công và tổ chức:** hiệu lực của đầu tư giáo dục, y tế, hạ tầng hay chính sách tiền tệ thường đến muộn hơn chu kỳ chính trị; đổi chính sách mỗi kỳ mà không chờ hết trễ thì các chính sách đánh nhau thay vì cộng hưởng.
- **Điều khiển kỹ thuật:** [[Dead time]] làm giảm biên ổn định; [[Smith predictor]] dùng mô hình nội để "trừ" ảnh hưởng của trễ; chỉnh định theo [[Phương pháp Ziegler–Nichols]] phải chọn đáp ứng đủ chậm để không dao động; [[Tiêu chuẩn ổn định Nyquist]] xác định biên an toàn; [[Anti-windup]] xử lý hệ quả phía bộ tích phân khi ngõ ra bão hoà trong lúc chờ hệ phản hồi.
- **Trong vault & ghi chú:** độ trễ giữa lúc viết một ghi chú và lúc nó quay lại giúp bạn khiến giá trị tích luỹ khó cảm nhận. [[Nhào lộn với hệ thống - Dancing With Systems]] nhắc "mở rộng phạm vi thời gian" và chờ đủ lâu; [[12 điểm đòn bẩy của Donella Meadows]] xếp độ dài độ trễ so với nhịp thay đổi của hệ là một tầng can thiệp đáng kể.
- **Tác nhân AI:** vòng lặp [[Vòng lặp Perceive–Decide–Act]] có độ trễ quan sát từ công cụ; nếu agent hành động liên tiếp mà không chờ kết quả, nó có thể "vặn nóng – lạnh" nhiều lần lên cùng một vấn đề. Xem thêm [[AI-Agent]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — Phản ứng mạnh tay khi chưa thấy kết quả:** tăng liều điều khiển trong lúc hệ còn đang "ngấm" là cách nhanh nhất tạo dao động.
- **Lỗi 2 — Kết luận quá sớm (hoặc quá muộn):** đánh giá chương trình sau vài tuần khi độ trễ là vài tháng; hoặc cho rằng "không thấy tác dụng" nghĩa là "không có tác dụng".
- **Lỗi 3 — Nhầm loại trễ:** xử lý trễ thông tin bằng cách mua thêm thiết bị, hoặc xử lý trễ vật chất bằng cách thêm báo cáo.
- **Lỗi 4 — Gán nguyên nhân sai thời điểm:** so sánh sự kiện hôm nay với phản ứng của nguyên nhân từ tháng trước rồi kết luận không có quan hệ.
- **Tự kiểm:** (a) Độ trễ nằm ở đo lường, quyết định, vận chuyển hay phản ứng vật lý? (b) Nó dài bao nhiêu so với chu kỳ thay đổi của hệ? (c) Nếu tăng gấp đôi mức điều chỉnh, hệ sẽ ổn định hơn hay dao động mạnh hơn? (d) Có thể đo sớm, song song hoá hay bù bằng mô hình thay vì tăng liều không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Động lực học hệ thống]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Vòng phản hồi]], [[Tồn lượng và dòng]], [[Dead time]], [[Smith predictor]]

## Liên kết trong vault

- [[Tư duy hệ thống và Động lực học hệ thống]]
- [[Nhào lộn với hệ thống - Dancing With Systems]]
- [[Dead time]]
- [[Smith predictor]]
- [[Hàm truyền]]
- [[Tiêu chuẩn ổn định Nyquist]]
- [[Vòng phản hồi]]
- [[Tồn lượng và dòng]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/System_dynamics>
- **Liên kết trong vault:** [[Tư duy hệ thống và Động lực học hệ thống]]
- **Liên kết trong vault:** [[Nhào lộn với hệ thống - Dancing With Systems]]
