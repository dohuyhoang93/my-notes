---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180024"
name: "Vòng phản hồi"
skos:prefLabel: "Vòng phản hồi"
skos:altLabel:
  - "Feedback loop"
  - "Vòng lặp phản hồi"
  - "Reinforcing loop"
  - "Balancing loop"
skos:definition: "Cấu trúc trong đó kết quả của một hành động quay lại ảnh hưởng chính hành động đó — vòng tăng cường (reinforcing) khuếch đại thay đổi, vòng cân bằng (balancing) chống lại thay đổi."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader:
  - "[[Động lực học hệ thống]]"
skos:narrower: []
skos:related:
  - "[[Tồn lượng và dòng]]"
  - "[[Độ trễ]]"
  - "[[Archetype hệ thống]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-17T18:00:24+07:00"
dateModified: "2026-12-18T23:18:00+07:00"
inLanguage: "vi"
keywords:
  - feedback-loop
  - reinforcing
  - balancing
  - systems-thinking
tags:
  - feedback-loop
  - reinforcing
  - balancing
  - systems-thinking
source: "https://en.wikipedia.org/wiki/Feedback"
creativeWorkStatus: "growing"
---

# Vòng phản hồi

## Định nghĩa cốt lõi (Definition)

**Vòng phản hồi** (*feedback loop*) là chuỗi quan hệ nhân quả khép kín: thay đổi ở một biến quay trở lại — trực tiếp hay qua nhiều khâu — tác động lên chính nguyên nhân sinh ra nó. Trong [[Động lực học hệ thống]], cấu trúc này giải thích vì sao nhiều hệ tự tăng trưởng, tự điều chỉnh hoặc dao động mà không cần người chỉ huy bên ngoài.

Có hai cực cơ bản:

- **Vòng tăng cường** (*reinforcing*, ký hiệu **R**): khuếch đại chiều thay đổi — biến tăng kéo biến kia tăng, rồi quay lại làm biến đầu tăng nữa — sinh tăng trưởng hoặc suy sụp theo cấp số.
- **Vòng cân bằng** (*balancing*, ký hiệu **B**): chống lại thay đổi để kéo hệ về một **mục tiêu**, ngưỡng hoặc giới hạn; tạo hành vi hướng đích, ổn định, hoặc dao động khi có [[Độ trễ]].

Một vòng được xác định bằng **cấu trúc nhân quả**, không bằng cảm tính về kết quả. Quy ước thường dùng: đếm số mắt xích làm biến đổi *ngược chiều* (dấu −); vòng có số dấu − **chẵn** (kể cả 0) là R, **lẻ** là B. Hầu hết hành vi thực tế là kết quả của **nhiều vòng chồng nhau**, mỗi thời kỳ một vòng chiếm ưu thế, chứ không phải một vòng đơn độc.

## Trực giác & ẩn dụ

Ẩn dụ **máy điều hoà nhiệt độ**: phòng lạnh hơn mục tiêu 25°C → máy bật → nhiệt độ tới gần mục tiêu → máy ngừng. Đây là vòng **B**: lỗ hổng giữa thực tế và mục tiêu càng lớn, hành động điều chỉnh càng mạnh. Ngược lại, **lãi kép** là vòng **R**: lãi nhập vốn → vốn lớn hơn → lãi kỳ sau nhiều hơn.

Ẩn dụ khớp ở chỗ **kết quả quay lại làm đầu vào cho chính quá trình**. Cần tránh hai hiểu lệch: (1) "phản hồi dương" không đồng nghĩa "điều tốt" — nó chỉ là khuếch đại, nên lãi kép và tin đồn lan nhanh đều là R; (2) vòng B không "xấu", nó là cơ chế giữ nhiệt độ cơ thể, tồn kho hay huyết áp ổn định. Và vòng phản hồi không đồng nghĩa với hệ thống kỹ thuật có cảm biến — nó là ngôn ngữ mô tả bất kỳ hệ nào có quan hệ nhân quả vòng tròn.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đi xuống tầng dưới bắt gì |
|---|---|---|
| **Lý thuyết nền** | Nhân quả vòng tròn trong [[Động lực học hệ thống]]; R và B là hai cấu trúc sinh hành vi | Phân biệt nhân quả tuyến tính với quan hệ khép kín |
| **Ngôn ngữ mô hình** | Sơ đồ nhân quả: mũi tên +/−, ký hiệu R/B, dấu trễ `//`, nhận diện vòng ưu thế | Muốn nói "càng… càng…" phải vẽ được vòng khép kín |
| **Cơ chế hành vi** | R → tăng/giảm hàm mũ; B → hướng mục tiêu; B + [[Độ trễ]] → dao động, vọt lố | Cùng cấu trúc có thể sinh nhiều hành vi tuỳ tham số và độ trễ |
| **Hệ thống thật** | Điều hoà nhiệt độ, tồn kho, dân số, lãi suất, chuỗi cung ứng, dịch bệnh, sức khoẻ cá nhân | Cần thêm [[Tồn lượng và dòng]] và độ trễ mới giải thích được đường đi |
| **Trong vault này** | [[Điều khiển phản hồi]], [[PID_controller]], [[Điều khiển tầng (cascade control)]] | Kỹ thuật thu gọn vòng B thành sơ đồ khối: cảm biến → bộ điều khiển → cơ cấu chấp hành |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải dữ liệu thật.)* Một câu lạc bộ đọc sách nhỏ có khoảng 12 thành viên thường xuyên:

1. **Vòng R — lan truyền bằng hứng khởi:** thành viên dự đều → buổi thảo luận sôi nổi → họ rủ thêm bạn → số người tăng → thảo luận càng sôi nổi. Mọi mắt xích cùng chiều (dấu +).
2. **Vòng B — giới hạn năng lực phát biểu:** số người tăng → thời gian phát biểu mỗi người ít đi → người rụt rè không dám nói → ít quay lại → số người giảm. Vòng này kéo về một ngưỡng thoải mái ngầm định (khoảng 12–15 người).
3. **Thêm trễ:** phải hai–ba buổi mới biết người mới có quay lại không. Nếu ban tổ chức thấy đông liền tăng gấp đôi số buổi, tác động quá tải chưa kịp lộ ra nên dễ kết luận sai rằng "càng đông càng tốt".

**Diễn giải:** đầu kỳ vòng R mạnh hơn → số người tăng; vượt ngưỡng chịu đựng thì vòng B mạnh lên và chiếm ưu thế → con số chững lại hoặc dao động quanh ngưỡng. Can thiệp tốt là **nâng giới hạn của vòng B** (chia nhóm nhỏ, có điều phối viên cho người ít nói), không phải giảm hứng khởi.

## So sánh & phân biệt

| Tiêu chí | **Vòng phản hồi** | **[[Điều khiển phản hồi]]** | **[[Archetype hệ thống]]** |
|---|---|---|---|
| Bản chất | Cấu trúc nhân quả khép kín, mô tả hệ thống | Kỹ thuật điều chỉnh hệ vật lý bằng cảm biến và bộ điều khiển | Mẫu cấu trúc gồm nhiều vòng R/B và độ trễ, lặp lại ở nhiều lĩnh vực |
| Phạm vi | Mọi hệ: sinh thái, xã hội, kinh tế, tổ chức | Chủ yếu kỹ thuật, tự động hoá | Chẩn đoán cấu trúc sinh ra một khuôn mẫu hành vi |
| Ký hiệu đặc trưng | Mũi tên +/−, R/B | Sơ đồ khối: setpoint → bộ điều khiển → đối tượng → cảm biến | Tên mẫu: *limits to growth*, *shifting the burden*… |
| Mục đích sử dụng | Hiểu vì sao hệ tăng, giảm, ổn định hay dao động | Thiết kế tính ổn định, độ vượt, thời gian xác lập | Chọn tầng can thiệp thay vì xử lý triệu chứng |

## Ứng dụng trong vault & thực tế

- **Điều khiển tự động:** [[PID_controller]] và [[Điều khiển phản hồi]] là vòng B: sai lệch giữa đại lượng đo và đặt trị được phản hồi liên tục để ra lệnh cho cơ cấu chấp hành. [[Điều khiển tầng (cascade control)]] lồng nhiều vòng; [[Feed forward]] bổ sung nhánh dự báo để giảm phụ thuộc vòng phản hồi thuần.
- **Tổ chức:** đo lường tạo vòng phản hồi lên hành vi con người. Khi một chỉ số thành mục tiêu tuyệt đối, vòng B "giữ chỉ số đẹp" có thể lấn át mục tiêu thật (hiện tượng Goodhart) — lý do [[12 điểm đòn bẩy của Donella Meadows]] xếp mục tiêu và quy tắc cao hơn tham số.
- **Lean và sản xuất:** kanban là cơ chế phản hồi trực tiếp để điều tiết dòng sản xuất; thiếu tín hiệu phản hồi, sai lệch tích tụ thành lỗi hàng loạt. Xem [[Lean]], [[Năng lực dây chuyền]], [[OEE]].
- **Trong vault:** [[Tư duy hệ thống và Động lực học hệ thống]]; ví dụ hệ ghi chú có vòng R "dễ tra cứu → viết thêm → liên kết thêm" nhưng cũng có vòng B "quá nhiều ghi chú → khó bảo trì → khó tra cứu".
- **Hệ phức tạp:** [[Complex Systems]] nhấn mạnh phi tuyến và hành vi nổi lên từ nhiều vòng tương tác.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — Đánh đồng "phản hồi dương" với "tốt":** vòng R chỉ là khuếch đại; tốt hay xấu tuỳ cực của vòng.
- **Lỗi 2 — Cho rằng thêm vòng phản hồi là hệ ổn định hơn:** vòng ngược chiều kèm trễ dài có thể gây dao động dữ dội hơn.
- **Lỗi 3 — Phân tích một vòng duy nhất:** bỏ qua vòng cạnh tranh và sự chuyển đổi vòng chiếm ưu thế theo thời gian.
- **Lỗi 4 — Nhầm tương quan với quan hệ vòng tròn:** hai biến cùng tăng chưa có nghĩa giữa chúng có đường quay về.
- **Tự kiểm:** (a) Vòng R/B nào đang chi phối giai đoạn hiện tại? (b) Mũi tên nào ngược chiều? (c) Nếu bỏ một mắt xích, hành vi đổi thế nào? (d) Điều gì sẽ làm vòng khác mạnh lên?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Động lực học hệ thống]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Tồn lượng và dòng]], [[Độ trễ]], [[Archetype hệ thống]], [[Điều khiển phản hồi]]

## Liên kết trong vault

- [[Tư duy hệ thống và Động lực học hệ thống]]
- [[12 điểm đòn bẩy của Donella Meadows]]
- [[Nhào lộn với hệ thống - Dancing With Systems]]
- [[Điều khiển phản hồi]]
- [[PID_controller]]
- [[Complex Systems]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Feedback>
- **Liên kết trong vault:** [[Tư duy hệ thống và Động lực học hệ thống]]
- **Liên kết trong vault:** [[12 điểm đòn bẩy của Donella Meadows]]
