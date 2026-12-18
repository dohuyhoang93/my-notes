---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000005"
name: "Điều khiển tầng (cascade control)"
skos:prefLabel: "Điều khiển tầng (cascade control)"
skos:altLabel:
  - "Cascade control"
  - "Điều khiển nhiều vòng"
skos:definition: "Kiến trúc hai vòng PID xếp chồng: vòng ngoài điều khiển biến chính (ví dụ nhiệt độ bể nước) đặt giá trị đặt cho vòng trong điều khiển biến phụ nhanh hơn (ví dụ nhiệt độ thanh gia nhiệt), giúp từ chối nhiễu sớm."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Điều khiển phản hồi]]"
skos:narrower: []
skos:related:
  - "[[PID_controller]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-18T10:20:00+07:00"
inLanguage: "vi"
keywords:
  - cascade-control
  - pid
  - nested-loop
tags:
  - cascade-control
  - pid
  - nested-loop
source: "https://en.wikipedia.org/wiki/Cascade_control"
creativeWorkStatus: "growing"
---

# Điều khiển tầng (cascade control)

## Định nghĩa cốt lõi (Definition)

Điều khiển tầng (cascade control) là kiến trúc **hai vòng điều khiển lồng nhau**: vòng ngoài đo **biến chính** (biến ta thực sự muốn giữ, ví dụ nhiệt độ sản phẩm) và sinh ra **giá trị đặt** cho vòng trong; vòng trong đo **biến phụ** (biến trung gian phản ứng nhanh hơn, ví dụ lưu lượng hơi hoặc dòng điện gia nhiệt) và điều khiển cơ cấu chấp hành. Điều kiện để kiến trúc này có lợi là vòng trong **nhanh hơn đáng kể** vòng ngoài (thường 3–10 lần về băng thông), biến phụ **đo được và có quan hệ nhân quả rõ** với biến chính, và cơ cấu chấp hành có đủ quyền điều khiển. Khi đó nhiễu tác động vào vòng trong bị dập trước khi kịp lan ra biến chính — ta không phải chờ cả quán tính nhiệt của thiết bị mới phản ứng.

## Trực giác & ẩn dụ

Hãy hình dung **một người lái xe giữ tốc độ trên đường đèo**. Người lái không nhìn tốc độ rồi mới quyết định mở bướm ga từng giây; thay vào đó, chân ga điều chỉnh *công suất động cơ* (vòng trong, rất nhanh), còn mắt và kim tốc độ quyết định *cần bao nhiêu công suất* (vòng ngoài, chậm hơn). Khi xe gặp dốc, vòng công suất phản ứng trước; tốc độ chỉ dao động nhẹ.

Ẩn dụ này khớp ở cấu trúc **hai tầng mục tiêu**: tầng ngoài đặt "bao nhiêu", tầng trong lo "làm thế nào". Nó lệch ở chỗ người lái còn dùng mắt nhìn đường để *feed forward* (dự báo dốc), còn cascade thuần túy chỉ phản hồi; và trong xe, vòng công suất không phải một bộ PID độc lập. Điểm cần nhớ: **cascade không làm vòng ngoài nhanh hơn** — nó chỉ ngăn nhiễu nội bộ lan vào vòng ngoài. Nếu bản thân biến chính có dead time lớn, cascade vẫn không xóa được dead time đó; nó chỉ giảm phần nhiễu đến từ vòng trong.

Một ẩn dụ tổ chức: **giám đốc đặt mục tiêu doanh số theo quý** (vòng ngoài), **trưởng nhóm điều chỉnh kế hoạch tuần** (vòng trong). Khi một nhân viên nghỉ ốm, trưởng nhóm xoay ca ngay; giám đốc không cần họp lại từng tuần. Nhưng nếu mục tiêu quý phi thực tế, vòng trong dù chạy tốt cũng không cứu được — đó là giới hạn của cấu trúc.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| **Lý thuyết điều khiển** | Hai vòng phản hồi lồng nhau; phân tích bằng hai thang thời gian (two-time-scale), tách vòng trong rồi thiết kế vòng ngoài trên mô hình đã đóng vòng trong | Vòng trong có hằng số thời gian `τ_i = 2 s`, vòng ngoài `τ_o = 60 s`; tỉ số 30 |
| **Cấu trúc & tín hiệu** | Vòng ngoài: `SP_o → PID_o → SP_i`; vòng trong: `SP_i → PID_i → u`; phản hồi phụ lấy từ cảm biến trung gian | Lưu đồ: nhiệt độ sản phẩm → bộ điều khiển nhiệt độ → lưu lượng hơi đặt → bộ điều khiển van hơi |
| **Cơ chế thực thi** | Quét vòng trong nhanh hơn (chu kỳ PLC ngắn), vòng ngoài chậm hơn; giới hạn đầu ra vòng ngoài; chống windup; chuyển đổi không xóc (bumpless transfer) | Vòng trong 100 ms, vòng ngoài 1 s; đầu ra vòng ngoài kẹp trong `0–100 %` |
| **Thiết bị thật** | Lò hơi: nhiệt độ hơi quá nhiệt (ngoài) + lưu lượng nước phun (trong); tháp chưng: nồng độ đỉnh (ngoài) + lưu lượng hồi lưu (trong); HVAC: nhiệt độ phòng (ngoài) + độ mở van nước nóng (trong) | Động cơ: tốc độ (ngoài) + dòng phần ứng/mô-men (trong); bình mức: mức (ngoài) + lưu lượng ra (trong) |
| **Trong vault** | [[PID_controller]] → [[Điều khiển phản hồi]] → **Điều khiển tầng**; công cụ liên quan: [[Feed forward]], [[Gain scheduling]], [[Anti-windup]], [[Dead time]], [[Smith predictor]] | [[PLC]], [[DCS]], [[SCADA và HMI]], [[Cảm biến – cơ cấu chấp hành]], [[Biến tần (VFD)]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu đơn giản hoá để nhìn thấy cơ chế; không phải thông số của một thiết bị cụ thể.)*

Xét một bể gia nhiệt có **vòng ngoài** giữ nhiệt độ nước ở `80 °C` và **vòng trong** giữ nhiệt độ thanh gia nhiệt ở `120 °C`. Vòng trong có quán tính nhỏ (`τ_i ≈ 2 s`), vòng ngoài có quán tính lớn (`τ_o ≈ 60 s`) do khối nước.

1. **Khởi động.** Vòng ngoài đặt `SP_i = 120 °C` cho vòng trong. Vòng trong điều khiển công suất để thanh gia nhiệt đạt 120 °C trong vài giây; nhiệt độ nước tăng từ từ.
2. **Nhiễu ở vòng trong.** Điện áp lưới tụt 10 %, cùng độ mở van nhưng công suất thực giảm. Cảm biến thanh gia nhiệt thấy nhiệt độ giảm; vòng trong tăng công suất sau khoảng một hằng số thời gian `τ_i`. Nhiệt độ nước gần như không đổi.
3. **Nếu chỉ có một vòng.** Cùng nhiễu đó, bộ điều khiển chỉ thấy nhiệt độ nước giảm sau khi khối nước đã mất nhiệt; nó phản ứng chậm, nhiệt độ có thể lệch vài độ trước khi hồi phục. Cascade biến một nhiễu "xảy ra bên trong" thành nhiễu "đã bị chặn ở cửa".
4. **Kiểm tra tính khả thi.** Nếu vòng trong không bao giờ đạt `120 °C` vì công suất tối đa không đủ, đầu ra vòng ngoài bị kẹp ở 100 % và hệ mất tính điều khiển — phải kiểm **khả năng cấp** trước khi thiết kế.
5. **Chỉnh định.** Chỉnh vòng trong trước (P/I, thời gian tích phân ngắn hơn `τ_i`), đóng vòng trong, rồi chỉnh vòng ngoài trên đáp ứng đã làm phẳng. Nếu chỉnh vòng ngoài trước, vòng trong chưa ổn định sẽ làm vòng ngoài dao động và ta dễ kết luận sai rằng "cascade không hiệu quả".

Một phép kiểm bằng tần số: nếu băng thông vòng trong chỉ gấp 1,5 lần vòng ngoài, hai vòng tương tác mạnh; khi đó cascade có thể *làm xấu* so với một vòng đơn được chỉnh tốt. Quy tắc thực dụng là vòng trong phải nhanh hơn ít nhất 3 lần, lý tưởng 5–10 lần.

## So sánh & phân biệt

| | **Điều khiển tầng** | **Điều khiển phản hồi đơn vòng** | **Feed forward** | **Gain scheduling** |
|---|---|---|---|---|
| Cần đo gì | Biến chính + biến phụ trung gian | Chỉ biến chính | Biến chính + nhiễu đo được | Biến chính + biến vận hành (điểm làm việc) |
| Chống nhiễu | Tốt nếu nhiễu vào vòng trong | Chậm, phải đợi biến chính lệch | Rất tốt với nhiễu đo được, không cần phản hồi | Không trực tiếp chống nhiễu; đổi tham số theo điểm làm việc |
| Điều kiện | Vòng trong nhanh hơn 3–10 lần, đo được, đủ quyền | Đủ cho hệ đơn giản, ít nhiễu nội bộ | Có mô hình/nhiễu đo được | Hệ phi tuyến, nhiều điểm làm việc |
| Rủi ro | Cộng hưởng hai vòng, bão hoà vòng trong, sai cảm biến phụ | Chậm, sai lệch kéo dài | Sai mô hình → bù quá/thiếu | Phức tạp, cần lịch trình tin cậy |

Cascade thường **kết hợp** với feed forward: feed forward xử lý nhiễu đo được (ví dụ lưu lượng nguyên liệu thay đổi), cascade xử lý nhiễu không đo được trong vòng trong. Nó cũng khác **điều khiển tầng trong tổ chức** (hierarchical control) — cùng chữ "tầng" nhưng một bên là vòng PID lồng nhau, một bên là phân cấp quyết định.

## Ứng dụng trong vault & thực tế

- **Lò hơi / nhiệt điện:** vòng ngoài giữ nhiệt độ hơi quá nhiệt; vòng trong điều khiển lưu lượng nước phun hoặc van khói. Đây là ứng dụng kinh điển vì nhiệt độ hơi có quán tính lớn, còn lưu lượng phun phản ứng nhanh.
- **Tháp chưng cất:** vòng ngoài giữ nồng độ sản phẩm đỉnh; vòng trong giữ lưu lượng hồi lưu. Nếu đo nồng độ chậm (sắc ký), cascade giúp vòng trong vẫn ổn định giữa các lần phân tích.
- **HVAC:** vòng ngoài nhiệt độ phòng → vòng trong độ mở van nước nóng hoặc tốc độ quạt. [[Biến tần (VFD)]] điều khiển quạt/bơm là cơ cấu chấp hành thường gặp.
- **Truyền động:** vòng ngoài tốc độ → vòng trong dòng điện/mô-men, đặc biệt khi tải thay đổi nhanh; [[Bộ điều khiển trạng thái (state-space)]] mô tả hệ nhiều biến này gọn hơn.
- **Mức – lưu lượng:** vòng ngoài giữ mức bể → vòng trong giữ lưu lượng ra; van lưu lượng tuyến tính hơn van mức nên vòng trong dễ điều khiển.
- **Trong vault:** xem [[PID_controller]] cho thuật toán PID, [[Điều khiển phản hồi]] cho nguyên lý, [[Dead time]] và [[Smith predictor]] khi có trễ, [[Anti-windup]] cho bão hoà, [[Gain scheduling]] khi điểm làm việc thay đổi, và [[MOC - Điều khiển học và Tự động hoá]] để đọc theo cụm.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Chỉnh vòng ngoài trước.** Vòng trong chưa ổn định thì vòng ngoài chỉ đang "lái" một hệ thay đổi; kết quả thường là dao động và kết luận sai. Luôn đóng vòng trong trước.
- **Chọn biến phụ quá chậm.** Nếu biến phụ có quán tính gần bằng biến chính, cascade không còn lợi ích và có thể gây cộng hưởng. Kiểm tỉ số thời gian trước khi đầu tư cảm biến thứ hai.
- **Bỏ qua bão hoà và windup.** Đầu ra vòng ngoài có thể vượt giới hạn vật lý của vòng trong; cần kẹp `SP_i`, chống windup và có chế độ chuyển đổi an toàn khi cảm biến phụ hỏng.
- **Đặt cảm biến phụ sai vị trí.** Cảm biến phải nằm giữa cơ cấu chấp hành và nhiễu cần chặn; nếu đặt sau điểm nhiễu, vòng trong không "thấy" nhiễu.
- **Nghĩ cascade thay được feed forward.** Cascade chỉ phản hồi sau khi biến phụ đã lệch; feed forward có thể bù trước khi lệch xảy ra. Hai cơ chế bổ sung nhau.

Câu hỏi tự kiểm: (1) Biến phụ của bạn có nhanh hơn biến chính ít nhất 3 lần và đo được không? (2) Khi vòng trong bão hoà, vòng ngoài có biết để ngừng tích phân không? (3) Nếu cảm biến phụ hỏng, hệ chuyển sang chế độ nào và ai được cảnh báo?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Điều khiển phản hồi]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[PID_controller]]

## Liên kết trong vault

- [[PID_controller]]
- [[Điều khiển phản hồi]]
- [[Feed forward]]
- [[Gain scheduling]]
- [[Anti-windup]]
- [[Dead time]]
- [[Smith predictor]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Ghi nguồn

- **Wikipedia:** [Cascade control](https://en.wikipedia.org/wiki/Cascade_control)
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Các bổ sung khác".

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
