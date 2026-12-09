---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type": "schema:CollectionPage"
identifier: "20261209140203"
name: "MOC - Tự động hóa và Lean"
description: "Bản đồ nội dung cho cụm sản xuất công nghiệp: tinh gọn dây chuyền trước khi tự động hóa, phân tích rủi ro PFMECA, mô hình hóa trình tự lắp ráp và điểm can thiệp hệ thống."
about:
  - "Sản xuất tinh gọn (Lean)"
  - "Tự động hóa công nghiệp"
  - "PFMECA"
  - "Trình tự lắp ráp"
hasPart:
  - "[[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]]"
  - "[[PFMECA - RPN - APN]]"
  - "[[Trình tự lắp ráp - sản xuất tự động]]"
  - "[[12 điểm đòn bẩy của Donella Meadows]]"
  - "[[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]]"
dateCreated: "2026-12-09T14:02:03+07:00"
dateModified: "2026-12-09T14:02:03+07:00"
inLanguage: "vi"
keywords:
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
- [ ] Thiếu khái niệm Lớp 1: **Lean**, **Lãng phí (Muda)**, **PFMECA**, **RPN/AP**, **OEE**, **Năng lực dây chuyền**.
- [ ] Thiếu note về **an toàn máy** (interlock, emergency stop) dù đã xuất hiện trong ví dụ PFMECA.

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

## Đường đọc gợi ý (detailed)

1. **Trước khi mua robot:** [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]].
2. **Trước khi phê duyệt thiết bị:** [[PFMECA - RPN - APN]] (dùng AP, đừng chỉ dùng RPN).
3. **Khi cần số hóa trình tự:** [[Trình tự lắp ráp - sản xuất tự động]].
4. **Khi cần biện luận với quản lý:** [[12 điểm đòn bẩy của Donella Meadows]] – chọn đúng tầng can thiệp.

## Khoảng trống cần lấp

- [ ] Ba note cốt lõi đều `seed` – nên nâng lên `growing` và bổ sung ví dụ/bằng chứng.
- [ ] Thiếu khái niệm Lớp 1: **Lean**, **Lãng phí (Muda)**, **PFMECA**, **RPN/AP**, **OEE**, **Năng lực dây chuyền**.
- [ ] Thiếu note về **an toàn máy** (interlock, emergency stop) dù đã xuất hiện trong ví dụ PFMECA.

## Related
* [[MOC - AI và Bản thể học]] – nếu tự động hóa dùng LLM/agent.
* [[MOC - SDD và Điều phối tác nhân]] – cùng triết lý process/gate nhưng cho phần mềm.
* [[00 - Knowledge Dashboard]]
## Related
* [[MOC - AI và Bản thể học]] — nếu tự động hóa dùng LLM/agent.
* [[MOC - SDD và Điều phối tác nhân]] — cùng triết lý process/gate nhưng cho phần mềm.
* [[00 - Knowledge Dashboard]]
