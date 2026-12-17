---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:CollectionPage"
identifier: "20261215140550"
name: "MOC - Điều khiển học và Tự động hoá"
description: "Bản đồ nội dung cho cụm điều khiển học: từ vòng phản hồi và hàm truyền tới PID, chỉnh định, cấu trúc điều khiển nâng cao và thiết bị công nghiệp (PLC/DCS). Đây là cụm lớn nhất chưa có MOC trước 2026-12-15."
about:
  - "Lý thuyết điều khiển cổ điển"
  - "Điều khiển phản hồi"
  - "PID_controller"
  - "PLC"
  - "DCS"
  - "SCADA và HMI"
  - "OPC UA"
  - "Biến tần (VFD)"
  - "Cảm biến – cơ cấu chấp hành"
  - "Dead time"
  - "Anti-windup"
  - "Bộ điều khiển trạng thái (state-space)"
  - "An toàn máy (interlock, emergency stop)"
hasPart:
  - "[[Lý thuyết điều khiển cổ điển]]"
  - "[[Điều khiển phản hồi]]"
  - "[[Hàm truyền]]"
  - "[[Biến đổi Laplace]]"
  - "[[Tiêu chuẩn ổn định Nyquist]]"
  - "[[Smith predictor]]"
  - "[[Dead time]]"
  - "[[Integral windup]]"
  - "[[Anti-windup]]"
  - "[[Bộ điều khiển trạng thái (state-space)]]"
  - "[[Feed forward]]"
  - "[[Gain scheduling]]"
  - "[[Điều khiển tầng (cascade control)]]"
  - "[[Phương pháp Ziegler–Nichols]]"
  - "[[PLC]]"
  - "[[DCS]]"
  - "[[SCADA và HMI]]"
  - "[[OPC UA]]"
  - "[[Biến tần (VFD)]]"
  - "[[Cảm biến – cơ cấu chấp hành]]"
  - "[[An toàn máy (interlock, emergency stop)]]"
  - "[[PID_controller]]"
dateCreated: "2026-12-15T14:05:50+07:00"
dateModified: "2026-12-17T19:30:00+07:00"
inLanguage: "vi"
keywords:
  - moc
  - control-theory
  - automation
  - pid
tags:
  - moc
  - control-theory
  - automation
  - pid
creativeWorkStatus: "growing"
---

# MOC - Điều khiển học và Tự động hoá

> [!abstract] Vì sao có MOC này
> Ngày 2026-12-12, 13 khái niệm điều khiển được tạo để neo [[PID_controller]]. Chúng đúng nhưng **không có MOC**, nên chỉ đọc được nếu biết trước tên file. Đây là cụm chưa gom lớn nhất của vault (14 note). MOC này xếp chúng theo đúng thứ tự một kỹ sư đi từ lý thuyết → vòng điều khiển → chỉnh định → thiết bị.

## 1. Nền lý thuyết

| Khái niệm | Vai trò | Trạng thái |
|---|---|---|
| [[Lý thuyết điều khiển cổ điển]] | Khung LTI: hàm truyền, Laplace, tiêu chuẩn ổn định | seed |
| [[Hàm truyền]] | Tỉ số Laplace của đầu ra/đầu vào — đối tượng để thiết kế bộ điều khiển | seed |
| [[Biến đổi Laplace]] | Công cụ biến phương trình vi phân thành đại số | seed |
| [[Tiêu chuẩn ổn định Nyquist]] | Đếm vòng bao điểm −1 trên biểu đồ Nyquist để biết vòng kín có ổn định | seed |
| [[Dead time]] | Trễ vận chuyển thuần e^{-sT}: không làm mềm mà dịch toàn bộ đáp ứng | growing |
| [[Bộ điều khiển trạng thái (state-space)]] | Mô hình x' = Ax + Bu, phản hồi trạng thái, LQR, observer | growing |

## 2. Vòng điều khiển và các biến thể

| Khái niệm | Câu hỏi nó trả lời | Trạng thái |
|---|---|---|
| [[Điều khiển phản hồi]] | Đo sai lệch rồi sửa — vòng kín là gì | seed |
| [[PID_controller]] | Ba thành phần P/I/D ghép lại: khi nào dùng, khi nào bỏ | growing |
| [[Phương pháp Ziegler–Nichols]] | Chỉnh Kp, Ki, Kd bằng thực nghiệm | seed |
| [[Integral windup]] | Vì sao tích phân "no" khi bộ chấp hành bão hoà, và cách chống | seed |
| [[Anti-windup]] | Ba cách chống tích luỹ: conditional, clamping, back-calculation | growing |
| [[Feed forward]] | Sửa trước khi sai lệch xảy ra, dựa trên nhiễu đo được | seed |
| [[Gain scheduling]] | Đổi bộ tham số theo vùng làm việc khi hệ phi tuyến | seed |
| [[Điều khiển tầng (cascade control)]] | Vòng trong nhanh + vòng ngoài chậm cho hệ có nhiễu phụ | seed |
| [[Smith predictor]] | Bù thời gian trễ chết (dead time) bằng mô hình nội | seed |

## 3. Thiết bị và hạ tầng

| Khái niệm | Vai trò | Trạng thái |
|---|---|---|
| [[PLC]] | Bộ điều khiển logic khả trình — nơi vòng PID thực sự chạy trong nhà máy | seed |
| [[DCS]] | Hệ điều khiển phân tán cho dây chuyền liên tục, nhiều vòng | seed |
| [[SCADA và HMI]] | Giám sát thu thập dữ liệu từ xa và giao diện người–máy | growing |
| [[OPC UA]] | Chuẩn giao tiếp công nghiệp có mô hình thông tin và bảo mật | growing |
| [[Cảm biến – cơ cấu chấp hành]] | Cặp phần tử hiện trường: đo biến quá trình và tác động lên quá trình | seed |
| [[Biến tần (VFD)]] | Điều khiển tốc độ động cơ AC bằng tần số/điện áp; tiết kiệm năng lượng | seed |
| [[An toàn máy (interlock, emergency stop)]] | Khoá liên động và dừng khẩn cấp theo ISO 13849 / IEC 62061 | growing |

## 4. Cấu trúc SKOS

```
Lý thuyết điều khiển cổ điển
├── Điều khiển phản hồi
│   ├── Integral windup
│   ├── Anti-windup
│   ├── Feed forward
│   ├── Gain scheduling
│   ├── Điều khiển tầng (cascade control)
│   └── Phương pháp Ziegler–Nichols
├── Hàm truyền
├── Biến đổi Laplace
├── Tiêu chuẩn ổn định Nyquist
├── Dead time
├── Bộ điều khiển trạng thái (state-space)
└── Smith predictor
Điều khiển phản hồi ⇢ PLC, DCS        (related)
Cảm biến – cơ cấu chấp hành ⇢ Biến tần (VFD)
SCADA và HMI ⇢ OPC UA
```

## 5. Đường đọc gợi ý

1. **Hiểu vòng kín:** [[Điều khiển phản hồi]] → [[PID_controller]] (đọc phần ba thành phần trước, phần chỉnh định sau).
2. **Hiểu công cụ toán:** [[Biến đổi Laplace]] → [[Hàm truyền]] → [[Tiêu chuẩn ổn định Nyquist]].
3. **Chỉnh định thực tế:** [[Phương pháp Ziegler–Nichols]] → [[Integral windup]] → [[Feed forward]].
4. **Hệ khó:** [[Smith predictor]] (trễ chết) → [[Điều khiển tầng (cascade control)]] (nhiễu phụ) → [[Gain scheduling]] (phi tuyến).
5. **Xuống thiết bị:** [[PLC]] ↔ [[DCS]].
6. **Nối sang vận hành:** [[MOC - Tự động hóa và Lean]] — chuẩn hoá quy trình trước khi tự động hoá; [[MOC - Nền tảng hình thức và Phân tích chương trình]] — nền toán của hàm truyền và ổn định.

## 6. Khoảng trống cần lấp

- [ ] **Toàn bộ 13 khái niệm đang `seed`**, nhiều note là stub có callout "tạo để neo liên kết". Cần nâng [[Lý thuyết điều khiển cổ điển]], [[Điều khiển phản hồi]] lên `growing` trước.
- [x] Đã có khái niệm Lớp 1: [[SCADA và HMI]], [[OPC UA]], [[Biến tần (VFD)]], [[Cảm biến – cơ cấu chấp hành]], [[Dead time]], [[Anti-windup]], [[Bộ điều khiển trạng thái (state-space)]] — 2026-12-17.
- [ ] Chưa có note Lớp 2 ghi lại **một vòng chỉnh định thật** (số liệu, ảnh hưởng, bài học) — hiện chỉ có lý thuyết.
- [x] Đã nối điều khiển học với an toàn máy: [[An toàn máy (interlock, emergency stop)]] — 2026-12-17.
- [ ] Chưa có ví dụ mô phỏng (Python/`control` library) để so sánh P, PI, PID trên cùng một đối tượng.

## Ghi nguồn tham khảo

- **Wikipedia cơ sở:**
  - [PID controller](https://en.wikipedia.org/wiki/PID_controller)
  - [Classical control theory](https://en.wikipedia.org/wiki/Classical_control_theory)
  - [Ziegler–Nichols method](https://en.wikipedia.org/wiki/Ziegler%E2%80%93Nichols_method)
  - [Programmable logic controller](https://en.wikipedia.org/wiki/Programmable_logic_controller)
  - [Distributed control system](https://en.wikipedia.org/wiki/Distributed_control_system)

- **Nguồn trong vault:** [[PID_controller]] (giữ toàn bộ dẫn chứng và ví dụ gốc), `_source/` cho bài về tự động hoá dây chuyền.

## Related

* [[MOC - Tự động hóa và Lean]] — tầng quy trình: chuẩn hoá trước, điều khiển sau.
* [[MOC - Nền tảng hình thức và Phân tích chương trình]] — Laplace, hàm truyền và ổn định là toán ứng dụng của hệ hình thức.
* [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
