---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222110004"
name: "Data Assimilation"
skos:prefLabel: "Data Assimilation"
skos:altLabel:
  - "Đồng hóa dữ liệu"
  - "State estimation"
skos:definition: "Tập hợp phương pháp toán học — thống kê kết hợp liên tục dự báo của mô hình động lực học với dữ liệu quan trắc thực tế (nhiễu, rời rạc, không đầy đủ) nhằm tìm ước lượng chính xác nhất về trạng thái hiện tại của hệ thống; vòng lặp hai bước Dự báo (Forecast) → Phân tích (Analysis)."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Bộ điều khiển trạng thái (state-space)]]"
  - "[[Động lực học hệ thống]]"
  - "[[Digital Twin]]"
dateCreated: "2026-12-22T11:40:00+07:00"
dateModified: "2026-12-22T11:45:00+07:00"
inLanguage: "vi"
keywords:
  - data-assimilation
  - kalman-filter
  - state-estimation
  - forecast
tags:
  - data-assimilation
  - kalman-filter
  - state-estimation
  - forecast
source: "_source/system_dynamics_den_complexity_theory.md"
creativeWorkStatus: "growing"
---

# Data Assimilation

## Định nghĩa cốt lõi (Definition)

**Data Assimilation (Đồng hóa dữ liệu)** là tập hợp phương pháp kết hợp hai nguồn thông tin bất toàn — **dự báo của mô hình động lực học** (nhất quán về cơ chế nhưng trôi theo thời gian do sai số điều kiện đầu bị khuếch đại) và **quan trắc thực tế** (chính xác tại điểm đo nhưng nhiễu, gián đoạn, không đo được biến ẩn) — để tìm ước lượng tốt nhất về trạng thái hệ thống. Vòng lặp hai bước: **Dự báo (Forecast)** — mô hình đẩy trạng thái tới; **Phân tích (Analysis)** — dữ liệu mới "kéo" quỹ đạo về sát thực tế, rồi lặp lại. Nếu ví mô hình là "lý thuyết dự đoán" và cảm biến là "mắt thần", thì Data Assimilation là "bộ não trọng tài" cân bằng độ tin giữa hai nguồn.

## Trực giác & ẩn dụ

Giống **người đi rừng dùng cả la bàn lẫn dấu vết trên đất**: la bàn (mô hình) nói hướng đi đúng nhưng trôi dần nếu đi lâu không hiệu chỉnh; dấu vết (dữ liệu) rất thật nhưng rời rạc và có khi là dấu hươu nai (nhiễu). Người giỏi không tin tuyệt đối cái nào — mỗi lúc rẽ nhánh, họ **cân bằng**: dấu vết rõ thì tin dấu vết, dấu vết mờ thì tin la bàn. Đó chính là ý nghĩa của **trọng số Kalman** — lớn hay nhỏ tùy theo độ không chắc chắn của từng nguồn tại thời điểm đó.

## Giải trừu tượng: Kalman Filter và trọng số tối ưu

Ở dạng tuyến tính, Data Assimilation là Kalman Filter với hai dòng cốt lõi. Trạng thái `x` và độ không chắc chắn `P`:

```
DỰ BÁO:   x̂ = F·x            (mô hình đẩy trạng thái tới)
          P̂  = F·P·Fᵀ + Q     (Q: nhiễu quá trình — chắc chắn tăng)
PHÂN TÍCH: K  = P̂·Hᵀ·(H·P̂·Hᵀ + R)⁻¹   (R: nhiễu cảm biến)
          x  = x̂ + K·(z − H·x̂)         (z: phép đo; "độ mới" = z − dự đoán)
          P  = (I − K·H)·P̂             (chắc chắn hơn sau khi đo)
```

Đọc kỹ hai dòng phân tích: `K` (Kalman gain) tự động **lớn khi R nhỏ** (cảm biến tin cậy → tin dữ liệu) và **nhỏ khi P̂ nhỏ** (mô hình đang chắc chắn → ít điều chỉnh). `z − H·x̂` gọi là **độ mới (innovation)** — khoảng cách giữa điều đo được và điều mô hình trông chờ. Phi tuyến mạnh → thay bằng **EnKF/Particle Filter** (chạy cả ensemble/particles song song thay vì đạo hàm giải tích); khớp cả quỹ đạo trên cửa sổ thời gian → **4D-Var** (nền tảng dự báo thời tiết). Kết nối: [[Bộ điều khiển trạng thái (state-space)]] dùng cùng cấu trúc trạng thái–quan sát; observer trong điều khiển chính là Data Assimilation không có đầu vào điều khiển con người.

## Ví dụ dẫn chứng (worked example)

Lò phản ứng chỉ đo được **nhiệt độ vỏ** `z` (cảm biến ngoài), nhưng cần biết **nhiệt độ lõi** (biến ẩn) để an toàn. Mô hình truyền nhiệt cho dự báo lõi từ vỏ; mỗi phút cảm biến đo vỏ → Kalman cập nhật: nếu đo vỏ khớp dự báo (innovation nhỏ) → giữ dự báo lõi; nếu lệch lớn → vừa hiệu chỉnh vỏ vừa **suy ngược** lõi theo cấu trúc mô hình (chống trôi + **suy luận biến ẩn**). Nếu cảm biến hỏng đưa giá trị absurd (85°C khi mô hình chắc chắn 310°C, R nhỏ), innovation khổng lồ và **kiểm tra hợp lý (outlier rejection)** sẽ loại phép đo đó thay vì níu mô hình xuống — vai trò lọc nhiễu.

## So sánh & phân biệt

| Tiêu chí | **Data Assimilation** | Mô hình thuần (SD/ABM) | Dữ liệu thuần (cảm biến) |
|---|---|---|---|
| Nguồn sức | Cơ chế, suy luận được biến ẩn | Cơ chế, suy luận được biến ẩn | Đo thật, kịp thời |
| Nguồn yếu | Trôi (cánh bướm), giả định chuyên gia | Trôi (cánh bướm), giả định chuyên gia | Nhiễu, rời rạc, không đo biến ẩn |
| Xuất giá trị | Trạng thái tối ưu + bất chắc định lượng | Kịch bản what-if | Sự kiện hiện tại |
| Kết hợp | **KF/EnKF/Particle/4D-Var** | — | — |

## Ứng dụng trong vault & thực tế

- **Chuỗi trong vault:** [[Từ System Dynamics đến Complexity Theory]] (Phần 5) → note này → [[Digital Twin]] (twin sống nhờ vòng này) → [[Bộ điều khiển trạng thái (state-space)]] (observer cùng gốc toán học).
- **Thực tế:** dự báo thời tiết/khí hậu (4D-Var, hàng triệu biến), định vị GPS (KF), bảo trì dự đoán, epidemiology (EnKF hiệu chỉnh R₀ theo dữ liệu ca nhiễm).
- **Trong vault:** [[Động lực học hệ thống]], [[MOC - Tư duy hệ thống và Công cụ tư duy]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Tin mô hình tuyệt đối:** không có vòng phân tích → quỹ đạo trôi theo cấp số nhân (cánh bướm).
- **Tin cảm biến tuyệt đối:** nhiễu và lỗi cảm biến kéo mô hình theo nhiễu → hành vi giả.
- **Dùng KF tuyến tính cho hệ phi tuyến mạnh:** cần EKF/UKF/EnKF/Particle — sai phương pháp là sai kết quả dù code đúng.
- **Quên Q (nhiễu quá trình):** P co cụm dần → mô hình "tự tin mù quáng", ngừng lắng nghe dữ liệu.
- Câu hỏi tự kiểm: (1) Innovation của tôi nằm trong khoảng kỳ vọng không? (2) Q và R được hiệu chuẩn từ dữ liệu nào? (3) Biến ẩn nào tôi đang suy ngược và độ chắc chắn là bao nhiêu?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Bộ điều khiển trạng thái (state-space)]], [[Động lực học hệ thống]], [[Digital Twin]]

## Liên kết trong vault

- [[Bộ điều khiển trạng thái (state-space)]]
- [[Động lực học hệ thống]]
- [[Digital Twin]]
- [[Từ System Dynamics đến Complexity Theory]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/system_dynamics_den_complexity_theory.md` (Phần 5).
- **Liên kết trong vault:** [[Digital Twin]] — ứng dụng chính; [[Bộ điều khiển trạng thái (state-space)]] — cùng gốc toán học (observer/Kalman).
