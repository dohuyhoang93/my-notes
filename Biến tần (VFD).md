---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180057"
name: "Biến tần (VFD)"
skos:prefLabel: "Biến tần (VFD)"
skos:altLabel:
  - "VFD"
  - "Variable Frequency Drive"
  - "Variable Speed Drive"
  - "Inverter"
skos:definition: "Variable Frequency Drive — thiết bị điều khiển tốc độ động cơ xoay chiều bằng cách thay đổi tần số và điện áp cấp cho động cơ, thay vì bật/tắt hoặc dùng van tiết lưu."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Cảm biến – cơ cấu chấp hành]]"
skos:narrower: []
skos:related:
  - "[[Điều khiển phản hồi]]"
  - "[[Cảm biến – cơ cấu chấp hành]]"
  - "[[PLC]]"
dateCreated: "2026-12-17T18:00:57+07:00"
dateModified: "2026-12-20T10:30:00+07:00"
inLanguage: "vi"
keywords:
  - vfd
  - variable-frequency-drive
  - motor-control
  - energy
  - pwm
tags:
  - vfd
  - variable-frequency-drive
  - motor-control
  - energy
  - pwm
source: "https://en.wikipedia.org/wiki/Variable-frequency_drive"
creativeWorkStatus: "growing"
---

# Biến tần (VFD)

## Định nghĩa cốt lõi (Definition)

**Biến tần** (Variable Frequency Drive – VFD, còn gọi Variable Speed Drive hoặc Inverter) là thiết bị điều khiển tốc độ động cơ xoay chiều bằng cách **thay đổi đồng thời tần số và điện áp** cấp cho động cơ, thay vì bật/tắt cường độ hoặc dùng van tiết lưu để giảm công suất.

Cơ sở vật lý là quan hệ giữa tần số cấp điện và tốc độ đồng kỳ của động cơ xoay chiều: tốc độ tỷ lệ thuận với tần số (n = 120·f / p, với p là số cực). Khi biến tần giảm tần số từ 50 Hz xuống 25 Hz, tốc độ động cơ giảm một nửa — và công suất tiêu thụ của bơm/quạt giảm theo cấp lập phương (affinity laws), giúp tiết kiệm năng lượng đáng kể khi tải thay đổi.

VFD không chỉ “chậm động cơ”. Nó là một hệ thống điện lực đóng gồm ba khối chính: rectifier (chỉnh lưu AC→DC), DC link (lọc và ổn định dòng liên tục), và inverter (nghịch lưu DC→AC bằng kỹ thuật PWM tạo ra sóng AC tần số thay đổi). Đây là điểm khác biệt cơ bản với van tiết lưu: van tiết lưu “xả” phần năng lượng thừa qua giảm áp, còn VFD giảm năng lượng đầu vào theo đúng nhu cầu tải.

## Trực giác & ẩn dụ

Hãy hình dung một **vòi nước trong bếp**. Cách truyền thống (van tiết lưu) là mở vòi lớn nhất, rồi kn nút trên vòi để chỉ đục một dòng nước nhỏ — nước vẫn đẩy đầy ống, áp lực lớn, nhưng phần lớn năng lượng bị lãng ở nút kn. Cách dùng VFD là **thay đổi sức đẩy của máy bơm**: bơm ít nước hơn, ống không cần đầy, năng lượng tiêu thụ giảm ngay từ nguồn.

Ẩn dụ này khớp ở chỗ: cả hai đều giảm dòng nước ra vòi, nhưng VFD làm điều đó bằng cách **giảm công suất đầu vào** thay vì “chắn” đầu ra. Nó lệch ở chỗ: trong hệ thống thực, việc giảm tốc độ quá mạnh có thể làm động cơ quá nóng (quạt tản nhiệt trên trục động cơ cũng quay chậm hơn), hoặc làm hệ thống kém ổn định nếu tải phụ thuộc áp lực (ví dụ hệ thống cấp nước có áp lực tối thiểu phải duy trì). VFD không phải panacea cho mọi tình huống.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

### Tầng 1 — Bài toán: làm sao điều khiển tốc độ động cơ một cách linh hoạt và tiết kiệm

Trước VFD, cách duy nhất điều chỉnh công suất bơm/quạt là dùng **van tiết lưu** hoặc **bật/tắt động cơ** (thủ công hoặc qua tách biệt). Cả hai đều kém hiệu quả: van tiết lưu xả năng lượng vào giảm áp, bật/tắt gây sốc nước (water hammer) và khô thông nhịp. Bài toán mà VFD giải quyết là: *làm sao thay đổi tốc độ động cơ mượt mà, trong phạm vi rộng, đồng thời giữ được momentos quay và không làm quá nóng động cơ?*

### Tầng 2 — Cấu trúc điện: rectifier → DC link → inverter

Một VFD điển hình gồm ba khối:

1. **Rectifier (chỉnh lưu):** chuyển điện AC từ lưới (3 pha 380 V, 50 Hz) thành DC. Có thể là diodes (không thể chỉnh) hoặc thyristor/IGBT (có thể chỉnh yếu điện thế).
2. **DC link (đường liên kết DC):** gồm điện dung khử sóng và manchmal dòng chokes, làm mịn dòng DC và ổn định điện thế trung gian.
3. **Inverter (nghịch lưu):** dùng các khoá IGBT bật/tắt nhanh theo kỹ thuật **PWM** (Pulse Width Modulation) để tạo ra sóng AC tần số thay đổi từ điện thế DC trung gian.

Khi thay đổi tần số đầu ra, VFD cũng phải thay đổi điện áp theo tỷ lệ **V/f** (điện áp trên tần số) để giữ từ thông trong चुMB từ của động cơ gần như không đổi. Nếu tần số giảm nhưng điện áp không giảm tương ứng, từ thông bão hoá, động cơ nóng và hỏng; nếu điện áp giảm quá mạnh, momentos quay kém, động cơ bị khựng.

### Tầng 3 — Điều khiển tốc độ và momentos quay

Hai chiến lược phổ biến:

- **V/f控制 (quản trị V/f cố định):** giữ tỷ lệ V/f không đổi, thích hợp cho bơm, quạt, băng tải (tải moments quay ít thay đổi với tốc độ).
- **Vector control (điều khiển vector):** tách دوره fluct của moments quay và moments cuộn dây, cho hiệu suất cao hơn ở tốc độ thấp và tải nhẹ, thích hợp cho máy tọa, máy thép.

Mô-men quay của động cơ xoay chiều tỷ lệ với tích của dòng cuộn dây và từ thông. Khi giảm tốc độ, nếu giữ V/f, dòng cuộn dây không đổi -> moments quay không đổi -> công xuất (moments × tốc độ) giảm tỷ lệ thuận với tốc độ. Đối với bơm/quạt, tải moments quay tự giảm theo bình phương tốc độ (affinity laws), nên công suất điện tiêu thụ giảm theo lập phương tốc độ — đây là nguồn lợi chính của VFD.

### Tầng 4 — Ảnh hưởng ngoài động cơ: sóng hài, nhiễu, cable

Không khí của PWM tạo ra **sóng hài (harmonics)** trên đường điện, làm nóng biến압 và gây nhiễu các thiết bị lân cận. VFD cũng tạo ra **dv/dt lớn** (thay đổi điện thế nhanh trên thời gian ngắn), có thể phá vỡ cách ly điện của động cơ nếu cable quá dài, và gây **dòng tiêu cực qua trục** (shaft current) làm hỏng biço nếu không có đường phân tán (bearing grounding).

Do đó, lắp đặt VFD không chỉ là cắm máy vào ống và bật lên: cần cân nhắc bộ lọc sóng hài, cable schilded, reactor đầu vào/đầu ra, cách ly động cơ, và thiết lập thời gian tăng/giảm tốc (accel/decel time) phù hợp để tránh sốc cơ học.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu đơn giản hoá để nhìn thấy cơ chế, không phải thông số của một thiết bị thực tế.)* Một bơm nước thải công nghiệp có công suất 15 kW, động cơ 4 cực, cấp điện 380 V/50 Hz. Tốc độ đồng kỳ = 120 × 50 / 4 = 1500 vòng/phút.

**Trường hợp 1: Van tiết lưu.** Bơm luôn chạy 1500 vòng/phút. Để giảm lưu lượng xuống một nửa, kn van tiết lưu kín một nửa. Động cơ vẫn tiêu thụ gần 15 kW (một phần năng lượng bị xả ở van).

**Trường hợp 2: VFD.** Giảm tần số xuống 25 Hz, tốc độ động cơ = 750 vòng/phút. Theo affinity laws, lưu lượng giảm một nửa, áp lực giảm một nửa, nhưng công suất điện giảm theo lập phương: 15 kW × (1/2)³ = ~1,9 kW. Tiết kiệm hơn 80 % năng lượng so với van tiết lưu.

**Chi tiết thực tế:**
- VFD cần thiết lập accel time = 10 giây (tăng từ 0 lên 50 Hz) và decel time = 10 giây để tránh sốc nước.
- Nếu cable từ VFD đến động cơ dài hơn 50 m, cần thêm bộ lọc dv/dt hoặc reactor đầu ra để bảo vệ cách ly động cơ.
- Cần cài đặt ngưỡng quá tải (overload) ở 110 % dòng định danh để bảo vệ động cơ khi tắc bơm.

## So sánh & phân biệt

| Tiêu chí | **Biến tần (VFD)** | Van tiết lưu | Bật/tắt động cơ | Soft starter |
|---|---|---|---|---|
| Điều khiển tốc độ | Liên tục, mượt mà | Không đổi tốc độ, chỉ thay đổi lưu lượng qua áp lực | Không có (chỉ bật/tắt) | Chỉ lúc khởi động |
| Tiết kiệm năng lượng (tải thay đổi) | Rất cao (lập phương tốc độ) | Thấp (xả năng lượng ở van) | Không áp dụng | Không áp dụng |
| Sốc cơ học khi khởi động | Thấp (ramp tăng tốc) | Cao (bật full tốc độ) | Rất cao | Trung bình |
| Sóng hài / nhiễu điện từ | Có, cần lọc | Không | Không | Thấp |
| Chi phí đầu tư | Cao | Thấp | Rất thấp | Trung bình |
| Phù hợp tải | Bơm, quạt, băng tải, máy tọa | Van, đèn, ngõn resistive | Máy nén, máy bơm đơn giản | Động cơ lớn khởi động nặng |

VFD khác **soft starter**: soft starter chỉ giúp động cơ khởi động mượt mà (giảm dòng khởi động), sau đó bịt bypass và chạy full tốc độ; VFD kiểm soát tốc độ toàn bộ quá trình vận hành.

## Ứng dụng trong vault & thực tế

- **Hệ thống cấp nước / thoát nước:** VFD điều chỉnh tốc độ bơm theo áp lực ống, giảm năng lượng khi tiêu thụ thấp; liên hệ [[Điều khiển phản hồi]] cho vòng PID điều khiển áp lực.
- **Hệ thống HVAC:** VFD điều khiển tốc độ quạt và nén lọc theo nhiệt độ phòng, tiết kiệm điện so với bật/tắt máy nén.
- **Dây chuyền sản xuất:** VFD điều chỉnh tốc độ băng tải sao cho đồng bộ với công tác lắp ráp; PLC gửi tín hiệu setpoint cho VFD qua giao diện [[OPC UA]] hoặc Modbus.
- **Trong vault:** xem [[PLC]] (gửi lệnh cho VFD), [[Điều khiển phản hồi]] (vòng PID đóng qua VFD), [[Cảm biến – cơ cấu chấp hành]] (VFD là cơ cấu chấp hành cấp cuối), [[MOC - Điều khiển học và Tự động hoá]] cho tổng quan điều khiển công nghiệp.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"VFD tiết kiệm năng lượng mọi lúc."** Chỉ tiết kiệm khi tải thay đổi và cần giảm tốc độ. Nếu bơm luôn chạy full tải 24/7, VFD chỉ thêm pertes chuyển đổi (khoảng 3–5 %) và làm tăng chi phí đầu tư.
- **"Giảm tần số quá thấp là an toàn."** Ở tốc độ quá thấp, quạt tản nhiệt trên trục động cơ quay chậm, động cơ dễ quá nóng ngay cả khi moments quay nhẹ. Cần động cơ đặc biệt (dàn tản nhiệt độc lập) hoặc giới hạn tốc độ tối thiểu.
- **"Cable VFD-common cable là được."** PWM tạo ra nhiễu cao tần; cần cable schilded và cách ly đúng để tránh làm hỏng cảm biến và thiết bị lân cận.
- **"Quên thiết lập accel/decel time."** Nếu để mặc định quá ngắn, động cơ có thể quá dòng khi khởi động hoặc sốc nước khi dừng bơm lớn.

Câu hỏi tự kiểm: (1) Tải của bạn có thay đổi theo thời gian không — nếu không, VFD có thật sự tiết kiệm? (2) Bạn đã thiết lập thời gian tăng/giảm tốc phù hợp với độ lớn của khối lượng xoay chưa? (3) Cable từ VFD đến động cơ có schilded và cách ly không, đặc biệt khi khoảng cách lớn?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cảm biến – cơ cấu chấp hành]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Điều khiển phản hồi]], [[Cảm biến – cơ cấu chấp hành]], [[PLC]]

## Liên kết trong vault

- [[PLC]]
- [[Điều khiển phản hồi]]
- [[Cảm biến – cơ cấu chấp hành]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Variable-frequency_drive>
- **Liên kết trong vault:** [[PLC]] — thiết bị gửi tín hiệu điều khiển cho VFD; [[Điều khiển phản hồi]] — vòng PID đóng qua VFD; [[Cảm biến – cơ cấu chấp hành]] — VFD là cơ cấu chấp hành cấp cuối.
