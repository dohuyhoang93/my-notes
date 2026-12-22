---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222110007"
name: "Parallel Discrete Event Simulation"
skos:prefLabel: "Parallel Discrete Event Simulation"
skos:altLabel:
  - "PDES"
  - "Mô phỏng sự kiện rời rạc song song"
  - "Virtual Time"
  - "Time Warp"
skos:definition: "Kỹ thuật chạy Discrete Event Simulation trên nhiều nút tính toán song song bằng cách gán mỗi nút một đồng hồ thời gian ảo (virtual time) riêng; dùng đồng bộ bảo thủ (chờ) hoặc lạc quan Time Warp (tua ngược rollback khi sự kiện quá khứ đến muộn) để bảo toàn trật tự nhân quả của sự kiện."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader:
  - "[[Discrete Event Simulation]]"
skos:narrower: []
skos:related:
  - "[[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]"
  - "[[Agent-Based Modeling]]"
dateCreated: "2026-12-22T11:20:00+07:00"
dateModified: "2026-12-22T11:25:00+07:00"
inLanguage: "vi"
keywords:
  - pdes
  - time-warp
  - virtual-time
  - rollback
  - hpc
tags:
  - pdes
  - time-warp
  - virtual-time
  - rollback
  - hpc
source: "_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md"
creativeWorkStatus: "growing"
---

# Parallel Discrete Event Simulation

## Định nghĩa cốt lõi (Definition)

**PDES** chạy mô phỏng sự kiện rời rạc trên nhiều nút tính toán song song. Vấn đề cốt lõi: mỗi nút có **đồng hồ thời gian ảo (LVT — local virtual time)** riêng; nếu nút A đã chạy tới `t = 100` mà nhận được một sự kiện từ nút B gắn nhãn `t = 80`, trật tự nhân quả bị vi phạm. Hai cách giải: **đồng bộ bảo thủ** (nút chờ tới khi chắc chắn không còn sự kiện sớm hơn) — an toàn nhưng chờ nhiều; và **đồng bộ lạc quan Time Warp** (chạy mải, khi sự kiện quá khứ đến muộn thì **rollback**: khôi phục trạng thái đã lưu, phát **anti-message** hủy tác động cũ, rồi xử lý lại). Time Warp bảo toàn **100% trật tự nhân quả gốc** — điều mà nhịp `tick` đồng bộ của GPU không làm được.

## Trực giác & ẩn dụ

Giống **một nhóm người soạn lại biên bản họp** khi có lệnh "sửa biên bản tại dòng 12" đến muộn: không sửa đè lên bản hiện tại, mà **lùi về đúng chỗ dòng 12**, gỡ mọi kết luận đã rút ra từ đoạn đó (anti-message), rồi chép lại từ đó trở đi. Wasteful về giấy — nhưng bản cuối cùng luôn đúng thứ tự sự thật. Ẩn dụ lệch ở chỗ: rollback trong PDES có thể tạo thêm anti-message khác (phản ứng dây chuyền), cần cơ chế phủ định toàn bộ hiệu ứng phụ.

## Giải trừu tượng: Time Warp và ba chi phí

```python
while events:
    e = priority_queue.pop()          # sự kiện có nhãn thời gian sớm nhất
    if e.time < local_virtual_time:   # tín hiệu QUÁ KHỨ đến muộn?
        rollback_to(e.time)           # khôi phục snapshot đã lưu
        send_anti_messages(e)         # hủy các tác động đã phát tán
    apply(e)                          # xử lý lại đúng trật tự
    save_checkpoint()                 # lưu để rollback sau này nếu cần
```

Ba chi phí phải trả: (1) **bộ nhớ checkpoint** lưu trạng thái tại từng mốc để tua ngược; (2) **anti-messages** truyền qua mạng để hủy tác động đã lan sang nút khác; (3) **thừa tính toán** — phần công việc bị rollback là công làm hai lần. Đổi lại: không cần biết trước luồng phụ thuộc (khác đồng bộ bảo thủ), và framework **ROSS** đạt hàng tỷ sự kiện/giây trên cụm CPU.

**Vì sao khó chạy GPU thuần:** rollback + rẽ nhánh theo sự kiện làm các luồng GPU rẽ hướng khác nhau (**warp divergence**) — cả warp phải chờ luồng chậm nhất; Priority queue cũng kém tương thích với kiến trúc mảng phẳng. Do đó PDES thường chạy trên cụm CPU (xem [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] — một đỉnh của tam giác Fidelity–Scale–Speed).

## Ví dụ dẫn chứng (worked example)

Mô phỏng giao thông một thành phố 5 triệu xe, chia 200 nút theo quận. Nút 7 mô phỏng xe chờ đèn đỏ tới `t = 320 s`; đồng thời nhận sự kiện từ nút 8: "xechange lane tại `t = 305 s`". Không Time Warp: nút 7 phải bỏ kết quả từ 305–320 và tính lại. Với Time Warp: rollback về 305, hủy các cú vượt đã ghi, xử lý lại. Kết quả cuối: trật tự nhân quả đúng — xe nào vào làn trước thì chiếm làn đó, không phụ thuộc thứ tự nút xử lý ngẫu nhiên.

## So sánh & phân biệt

| Tiêu chí | **Đồng bộ bảo thủ** | **Time Warp (lạc quan)** | **Tick đồng bộ GPU** |
|---|---|---|---|
| Nguyên tắc | Chờ tới khi an toàn | Chạy trước, sai thì rollback | Cả hệ bước cùng Δt |
| Nhân quả | Bảo toàn | Bảo toàn 100% | **Mất** (race condition) |
| Chi phí | Thời gian chờ (nhàn rỗi) | Bộ nhớ checkpoint + anti-message | Độ trung thực |
| Phần cứng | CPU cluster, MPI | CPU cluster (ROSS) | Multi-GPU (SoA) |
| Khi hợp | Mạng phụ thuộc dày | Sự kiện thưa, phụ thuộc lỏng | Cần tốc độ tối đa, chấp nhận xấp xỉ |

## Ứng dụng trong vault & thực tế

- **Mô phỏng quy mô tỷ sự kiện:** giao thông đô thị, mạng viễn thông, chiến tranh số, dịch tễ chi tiết từng cá thể (tham chiếu EpiSimdemics).
- **So sánh với tick-GPU:** [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] — hai đỉnh "Quy mô + Trung thực" của tam giác đánh đổi.
- **Trong vault:** [[Discrete Event Simulation]] (khái niệm cha), [[Agent-Based Modeling]], [[MOC - Tư duy hệ thống và Công cụ tư duy]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Chạy lạc quan mà không có checkpoint:** rollback không thể thực hiện → kết quả sai trật tự mà không biết.
- **Quên anti-message lan truyền:** hủy tác động cục bộ nhưng bỏ sót tác động đã gửi sang nút khác → trạng thái phân mảnh sai.
- **Kỳ vọng chạy PDES trên GPU thuần:** warp divergence làm cả block chờ; cần thiết kế lại thuật toán (hoặc dùng wavefronts/graph coloring).
- Câu hỏi tự kiểm: (1) LVT của mỗi nút được bảo toàn thế nào khi nhận sự kiện quá khứ? (2) Anti-message có bị hủy nối tiếp (cascade) không? (3) Bộ nhớ checkpoint giới hạn tốc độ rollback ra sao?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Discrete Event Simulation]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]], [[Agent-Based Modeling]]

## Liên kết trong vault

- [[Discrete Event Simulation]]
- [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]
- [[Agent-Based Modeling]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md` (Phần 4).
- **Liên kết trong vault:** [[Discrete Event Simulation]] — khái niệm cha; [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] — vị trí trong tam giác đánh đổi.
