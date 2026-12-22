---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222110002"
name: "Discrete Event Simulation"
skos:prefLabel: "Discrete Event Simulation"
skos:altLabel:
  - "DES"
  - "Mô phỏng sự kiện rời rạc"
  - "Queuing simulation"
skos:definition: "Phương pháp mô phỏng hệ thống dưới dạng chuỗi các sự kiện xảy ra tại những mốc thời gian rời rạc, xoay quanh hàng đợi (queue), quy trình tuần tự và tranh chấp tài nguyên giới hạn; thời gian mô phỏng chỉ nhảy từ sự kiện này sang sự kiện tiếp theo, bỏ qua khoảng trống ở giữa."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader: []
skos:narrower:
  - "[[Parallel Discrete Event Simulation]]"
skos:related:
  - "[[Agent-Based Modeling]]"
  - "[[Động lực học hệ thống]]"
  - "[[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]"
dateCreated: "2026-12-22T11:10:00+07:00"
dateModified: "2026-12-22T11:15:00+07:00"
inLanguage: "vi"
keywords:
  - des
  - discrete-event-simulation
  - queue
  - simulation
tags:
  - des
  - discrete-event-simulation
  - queue
  - simulation
source: "_source/system_dynamics_den_complexity_theory.md"
creativeWorkStatus: "growing"
---

# Discrete Event Simulation

## Định nghĩa cốt lõi (Definition)

**Discrete Event Simulation (DES)** mô tả hệ thống như một chuỗi **sự kiện** xảy ra tại các mốc thời gian rời rạc: khách đến quầy, máy hỏng, lô hàng về, ca làm việc kết thúc. Giữa hai sự kiện, **không có gì thay đổi**, nên đồng hồ mô phỏng (virtual time) chỉ cần **nhảy thẳng** tới sự kiện kế tiếp — không quét đều thời gian như System Dynamics. Ba cấu phần cốt lõi: **thực thể** (entity — cái đi qua hệ thống), **tài nguyên** (resource — có giới hạn, gây xếp hàng), và **hàng đợi** (queue).

## Trực giác & ẩn dụ

DES giống **quản lý một phòng khám**: bạn không cần đứng nhìn đồng hồ từng giây — bạn chỉ quan tâm khoảnh khắc "bệnh nhân 7 đến", "bác sĩ xong bệnh nhân 3", "kết quả xét nghiệm về". Giữa các khoảnh khắc đó, mọi thứ tĩnh lặng. Sổ hẹn giờ (event list) ghi sẵn các sự kiện sắp tới theo thứ tự thời gian; bạn rút sự kiện sớm nhất, xử lý, hẹn sự kiện mới — đó là toàn bộ động cơ DES.

## Giải trừu tượng: vòng lặp sự kiện và thời gian ảo

Toàn bộ DES quy về một priority queue và bốn dòng lệnh:

```python
while event_queue:
    event = event_queue.pop_min()        # sự kiện SỚM NHẤT (virtual time)
    now = event.time                     # đồng hồ nhảy thẳng tới đó
    handler = dispatch(event.type)       # đến / phục vụ xong / máy hỏng...
    new_events = handler(event)          # thay đổi trạng thái, tài nguyên
    event_queue.push(new_events)         # hẹn các sự kiện kế tiếp
# 1 tỷ sự kiện/giây đạt được khi chạy phân tán: PDES (xem note hẹp hơn)
```

**Song song hóa (PDES):** khi chia hệ thống cho nhiều nút, mỗi nút giữ virtual time riêng; hai chiến lược đồng bộ — **bảo thủ** (chờ chắc chắn không có sự kiện quá khứ đến muộn) và **lạc quan Time Warp** (chạy mải, nếu sự kiện quá khứ đến muộn thì **rollback** + phát anti-message hủy tác động cũ). Time Warp bảo toàn 100% trật tự nhân quả nhưng tốn bộ nhớ lịch sử để tua ngược (chi tiết: [[Parallel Discrete Event Simulation]]).

## Ví dụ dẫn chứng (worked example)

Một quầy giao dịch có 3 nhân viên, khách đến trung bình mỗi 4 phút (phân phối mũ), phục vụ trung bình 10 phút. Mô phỏng 8 giờ × 100 ngày: phân bố độ dài hàng đợi, thời gian chờ trung bình, tỷ lệ khách bỏ đi. Kết quả chính sách: thêm nhân viên thứ 4 lúc cao điểm giảm thời gian chờ bao nhiêu %, so với chi phí — câu hỏi mà phương trình vi phân của SD khó trả lời vì số khách là **số nguyên rời rạc** và đợi xếp **hàng đợi** chứ không chảy đều.

## So sánh & phân biệt

| Tiêu chí | **DES** | [[Agent-Based Modeling]] | [[Động lực học hệ thống]] |
|---|---|---|---|
| Thời gian | Nhảy theo sự kiện (virtual time) | Nhịp quét (tick) hoặc sự kiện | Liên tục, bước đều Δt |
| Trạng thái | Rời rạc, gắn với thực thể/tài nguyên | Liên tục hoặc rời rạc theo tác tử | Liên tục (stock tích phân flow) |
| Câu hỏi điển hình | "Đợi bao lâu, cần mấy quầy?" | "Hành vi vĩ mô gì tự đột sinh?" | "Vòng phản hồi kéo hệ về đâu?" |
| Đơn vị đếm | Lượt, chiếc, ca (nguyên) | Cá thể (nguyên, có dị biệt) | Lượng tích lũy (thực) |

## Ứng dụng trong vault & thực tế

- **Kho bãi – logistics:** mô phỏng lệnh nhập/xuất, container, cẩu — tối ưu số cẩu và bãi đỗ.
- **Bệnh viện:** luồng bệnh nhân qua tiếp nhận → khám → xét nghiệm → thanh toán; tìm nút cổ chai.
- **Dây chuyền sản xuất:** máy hỏng (sự kiện), hàng đợi giữa công đoạn, cân bằng nhịp — kết nối [[OEE]].
- **Trong vault:** [[Agent-Based Modeling]] (cùng cụm mô phỏng), [[Động lực học hệ thống]] (song hành), [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] (PDES ở quy mô tỷ sự kiện), [[MOC - Tư duy hệ thống và Công cụ tư duy]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Dùng tick đều thay cho event list:** lãng phí hàng triệu bước "không có gì xảy ra" —DES chỉ tính đúng lúc cần.
- **Quên phân phối đến/phục vụ:** dùng trung bình thay vì phân phối mũ/định mức thực → hàng đợi thực tế dài hơn nhiều (định luật Little cộng biến động).
- **Không seed/số lần chạy:** một lần chạy DES là một mẫu ngẫu nhiên — cần nhiều lần chạy (replication) và khoảng tin cậy.
- **PDES thiếu rollback:** chạy lạc quan mà không có cơ chế tua ngược → vi phạm trật tự nhân quả (xem [[Parallel Discrete Event Simulation]]).
- Câu hỏi tự kiểm: (1) Đồng hồ mô phỏng của tôi nhảy theo sự kiện hay quét đều? (2) Phân phối đến/phục vụ lấy từ dữ liệu nào? (3) Chạy bao nhiêu lần lặp độc lập để kết luận tin được?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept)
* **Khái niệm hẹp hơn (Narrower):** [[Parallel Discrete Event Simulation]]
* **Khái niệm liên quan ngang hàng (Related):** [[Agent-Based Modeling]], [[Động lực học hệ thống]], [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]

## Liên kết trong vault

- [[Agent-Based Modeling]]
- [[Parallel Discrete Event Simulation]]
- [[Động lực học hệ thống]]
- [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/system_dynamics_den_complexity_theory.md` (Phần 2, 4) và `_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md` (Phần 4 — PDES).
- **Liên kết trong vault:** [[Agent-Based Modeling]] — cùng cụm mô phỏng; [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] — PDES bảo toàn nhân quả.
