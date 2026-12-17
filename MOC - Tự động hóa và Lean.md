---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:CollectionPage"
identifier: "20261209140203"
name: "MOC - Tự động hóa và Lean"
description: "Bản đồ nội dung cho cụm sản xuất công nghiệp: tinh gọn dây chuyền trước khi tự động hóa, phân tích rủi ro PFMECA, mô hình hóa trình tự lắp ráp và điểm can thiệp hệ thống."
about:
  - "Lean"
  - "Tự động hóa công nghiệp"
  - "PFMECA"
  - "RPN-AP"
  - "Trình tự lắp ráp"
  - "Lãng phí (Muda)"
  - "OEE"
  - "Năng lực dây chuyền"
hasPart:
  - "[[Lean]]"
  - "[[Lãng phí (Muda)]]"
  - "[[OEE]]"
  - "[[Năng lực dây chuyền]]"
  - "[[PFMECA]]"
  - "[[RPN-AP]]"
  - "[[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]]"
  - "[[PFMECA - RPN - APN]]"
  - "[[Trình tự lắp ráp - sản xuất tự động]]"
  - "[[12 điểm đòn bẩy của Donella Meadows]]"
  - "[[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]"
dateCreated: "2026-12-09T14:02:03+07:00"
dateModified: "2026-12-17T19:30:00+07:00"
inLanguage: "vi"
keywords:
  - moc
  - automation
  - lean
  - manufacturing
  - risk
tags:
  - moc
  - automation
  - lean
  - manufacturing
  - risk
creativeWorkStatus: "evergreen"
---

# MOC - Tự động hóa và Lean

> [!abstract] Vì sao có MOC này
> Cụm này là **kinh nghiệm vận hành thật** (nhà máy, dây chuyền, tủ điện) chứ không phải lý thuyết đọc được. Ba note hiện có trả lời ba câu hỏi khác nhau: *chuẩn hóa trước khi tự động hóa* (Lean), *rủi ro nào phải xử lý ngay* (PFMECA/AP), và *mô hình hóa trình tự công đoạn* (DSL → SQL → UI).

## 1. Nội dung cốt lõi
| Ghi chú | Câu hỏi nó trả lời | Trạng thái |
|---|---|---|
| [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]] | Loại bỏ lãng phí **trước** khi đưa robot/điều khiển vào dây chuyền | seed |
| [[PFMECA - RPN - APN]] | RPN đo *rủi ro lớn bao nhiêu*; AP trả lời *có phải hành động ngay không* | seed |
| [[Trình tự lắp ráp - sản xuất tự động]] | Biên dịch trình tự công đoạn bằng DSL + dataclass + SQL + UI (tư duy hàm) | seed |

### 1b. Khái niệm nền (Lớp 1)
| Khái niệm | Vai trò | Trạng thái |
|---|---|---|
| [[Lean]] | Triết lý loại bỏ lãng phí trước khi tự động hóa | growing |
| [[Lãng phí (Muda)]] | Bảy dạng lãng phí (TIMWOOD) — sản xuất thừa là gốc | growing |
| [[OEE]] | Overall Equipment Effectiveness = A × P × Q; đo tổn thất thiết bị | seed |
| [[Năng lực dây chuyền]] | Sản lượng giới hạn bởi nút cổ chai; takt time | seed |
| [[PFMECA]] | Phân tích rủi ro theo chức năng và chế độ hỏng | growing |
| [[RPN-AP]] | Hai cách ưu tiên hành động: điểm rủi ro vs hành động phòng ngừa | growing |

## 2. Cầu nối sang cụm tư duy hệ thống
* [[12 điểm đòn bẩy của Donella Meadows]] — cấp 10 (cấu trúc tồn lượng/dòng) và cấp 5 (quy tắc hệ thống) là nơi Lean/PFMECA thực chất đang can thiệp.
* [[Tư duy hệ thống]] và [[Động lực học hệ thống]] — khung để hiểu vì sao sửa một công đoạn có thể làm hỏng cả dây chuyền.
* [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]] — cùng logic PFMECA nhưng áp cho tác nhân AI trong dây chuyền quyết định.

## 3. Nguồn tham khảo
* [[Reducing Excess Inventory Through Data-Driven Optimization Frameworks _ HackerNoon]] — tối ưu tồn kho bằng ma trận ABC-XYZ.
* [[I replaced my entire stack with Postgres]] — hạ tầng dữ liệu cho hệ thống vận hành.

## 4. Đường đọc gợi ý
1. **Trước khi mua robot:** [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]].
2. **Trước khi phê duyệt thiết bị:** [[PFMECA - RPN - APN]] (dùng AP, đừng chỉ dùng RPN).
3. **Khi cần số hóa trình tự:** [[Trình tự lắp ráp - sản xuất tự động]].
4. **Khi cần biện luận với quản lý:** [[12 điểm đòn bẩy của Donella Meadows]] — chọn đúng tầng can thiệp.

## 5. Khoảng trống cần lấp
- [ ] Ba note cốt lõi đều `seed` — đây là tri thức đã dùng thật nhưng chưa được đúc kết; nên nâng lên `growing` và bổ sung ví dụ/bằng chứng.
- [x] Đã có khái niệm Lớp 1: [[Lãng phí (Muda)]], [[OEE]], [[Năng lực dây chuyền]] — 2026-12-17.
- [x] Đã có note về an toàn máy: [[An toàn máy (interlock, emergency stop)]] — đặt trong [[MOC - Điều khiển học và Tự động hoá]] — 2026-12-17.

## Ghi nguồn tham khảo

- **Wikipedia cơ sở:**
  - [Lean manufacturing](https://vi.wikipedia.org/wiki/Lean_manufacturing)
  - [PFMEA](https://vi.wikipedia.org/wiki/PFMEA)
  - [RPN](https://vi.wikipedia.org/wiki/Risk_Priority_Number)

- **Nguồn bài nghiên cứu / article:**
  - [ASQ – PFMEA Quality Resources](https://asq.org/quality-resources/pfmea)
  - [Lean.org – What is Lean?](https://lean.org/what-is-lean/)
  - [Clippings/Why Agentic Systems Need Ontologies] – Clipping song ngữ có block-ID (^blk-...)

- **Nguồn tài liệu trong vault:**
  - _source/ – Bài viết về tối ưu dây chuyền, tự động hóa
  - _support/ – Transcript và tài liệu hỗ trợ
  - Clippings/ – Clipping song ngữ

## Related
* [[MOC - AI và Bản thể học]] — nếu tự động hóa dùng LLM/agent.
* [[MOC - Điều khiển học và Tự động hoá]] — tầng điều khiển bên dưới: PID, PLC/DCS, chỉnh định vòng.
* [[MOC - Tư duy hệ thống và Công cụ tư duy]] — khung đọc "sửa một công đoạn có thể hỏng cả dây chuyền".
* [[MOC - SDD và Điều phối tác nhân]] — cùng triết lý process/gate nhưng cho phần mềm.
* [[Thiết kế công nghiệp]] — giao điểm giữa thiết kế sản phẩm và tự động hóa công nghiệp.
* [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
