---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180025"
name: "Tồn lượng và dòng"
skos:prefLabel: "Tồn lượng và dòng"
skos:altLabel:
  - "Stock and flow"
  - "Tồn lượng"
  - "Dòng chảy"
skos:definition: "Cặp khái niệm nền của động lực học hệ thống: tồn lượng (stock) là lượng tích luỹ tại một thời điểm, dòng (flow) là tốc độ thay đổi tồn lượng theo thời gian."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader:
  - "[[Động lực học hệ thống]]"
skos:narrower: []
skos:related:
  - "[[Vòng phản hồi]]"
  - "[[Độ trễ]]"
  - "[[Động lực học hệ thống]]"
dateCreated: "2026-12-17T18:00:25+07:00"
dateModified: "2026-12-18T23:18:00+07:00"
inLanguage: "vi"
keywords:
  - stock-and-flow
  - accumulation
  - systems-thinking
tags:
  - stock-and-flow
  - accumulation
  - systems-thinking
source: "https://en.wikipedia.org/wiki/Stock_and_flow"
creativeWorkStatus: "growing"
---

# Tồn lượng và dòng

## Định nghĩa cốt lõi (Definition)

**Tồn lượng** (*stock*) là một lượng tích luỹ đo được tại một thời điểm: nước trong bồn, tiền trong tài khoản, ghi chú đang chờ xử lý. **Dòng** (*flow*) là tốc độ thay đổi tồn lượng theo thời gian: vòi đổ vào, thu nhập, nhịp ghi chú mới mỗi ngày. Trong [[Động lực học hệ thống]] (gắn với Jay Forrester và Donella Meadows), cặp đại lượng này là **ô nhớ của hệ thống**: tồn lượng chỉ thay đổi thông qua dòng vào và dòng ra, nên tạo ra quán tính, [[Độ trễ]] và khả năng chống thay đổi tức thời.

Quan hệ nền: `Tồn lượng(t + Δt) = Tồn lượng(t) + (Dòng vào − Dòng ra) × Δt`. Hai hệ quả cần khắc cốt: (1) **đơn vị khác nhau** — tồn lượng đo bằng số lượng, dòng đo bằng số lượng / thời gian; (2) mọi thông tin, quyết định hay cảm biến chỉ tác động lên tồn lượng *gián tiếp* qua việc điều khiển van dòng vào/ra, không có mũi tên thông tin nào cộng thẳng vào tồn lượng.

## Trực giác & ẩn dụ

Ẩn dụ kinh điển là **bồn tắm**: mực nước là tồn lượng, vòi vào và lỗ xả là hai dòng. Nếu cả hai cùng 5 lít/phút, mực nước đứng yên dù cả hai dòng đều đang chảy; muốn giảm mực nước, phải cho dòng xả lớn hơn dòng vào trong một khoảng thời gian — hô khẩu hiệu "giảm nước" không thay đổi được mực nước.

Hình ảnh thứ hai là **số dư tài khoản** và dòng thu chi: "tháng này thâm hụt 500 nghìn" cho biết một *dòng ròng* âm, không phải độ lớn khoản nợ. Chỗ ẩn dụ chưa bao trùm: một số tồn lượng là vô hình như *uy tín*, *niềm tin* hay *nợ kỹ thuật* — vẫn tích luỹ và tiêu hao theo thời gian nhưng khó đong bằng lít.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đi xuống tầng dưới bắt gì |
|---|---|---|
| **Toán học / khái niệm** | Biến trạng thái `x(t)`, `dx/dt = inflow − outflow`, tích phân theo thời gian, bảo toàn dòng vào–ra | Phân biệt biến trạng thái (kho) với biến tốc độ (van) |
| **Ngôn ngữ mô hình** | Sơ đồ tồn lượng–dòng: hình chữ nhật (tồn lượng), van/ống (dòng), đám mây (nguồn/nơi chứa), mũi tên thông tin | Không cho mũi tên thông tin chạm trực tiếp vào hộp tồn lượng |
| **Cơ chế hành vi** | Tích luỹ, quán tính, "trí nhớ" của hệ, làm mượt biến động, dao động khi có trễ điều khiển | Tồn lượng lớn phản ứng chậm; hệ vẫn có thể đi xuống dù dòng vào đã tăng |
| **Hệ thống thật** | Tồn kho, hàng chờ, nợ công, nồng độ khí nhà kính, thanh khoản, danh tiếng, kỹ năng | Cần thêm [[Vòng phản hồi]] và [[Độ trễ]] để mô tả đường đi thực tế |
| **Trong vault & sản xuất** | Việc đang làm dở (WIP), hàng chờ kiểm tra, số ghi chú trong Inbox, lượng tồn kho | Xem [[Lean]], [[Lãng phí (Muda)]], [[Năng lực dây chuyền]], [[OEE]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải dữ liệu thật.)* Một người dùng vault có **hộp thư đến** gồm các ghi chú chờ phân loại. Đầu kỳ có 40 ghi chú đang chờ; mỗi ngày có thêm 6 ghi chú mới vào Inbox và anh ta xử lý được 5 ghi chú/ngày.

| Ngày | Tồn lượng đầu ngày | Dòng vào/ngày | Dòng ra/ngày | Tồn lượng cuối ngày |
|---:|---:|---:|---:|---:|
| 1 | 40 | 6 | 5 | 41 |
| 5 | 44 | 6 | 5 | 45 |
| 10 | 49 | 6 | 5 | 50 |

**Điều rút ra:** dòng ròng là +1 ghi chú/ngày nên tồn lượng tăng tuyến tính (mỗi 10 ngày thêm 10 ghi chú) dù "vẫn chăm chỉ mỗi ngày". Muốn Inbox cạn phải đổi **dòng ra lớn hơn dòng vào**: xử lý 6–7 ghi chú/ngày hoặc giảm dòng vào còn 4 ghi chú/ngày. Nếu dòng ra phụ thuộc vào tồn lượng (càng tồn nhiều càng ngại xử lý), ta có thêm một vòng phản hồi tăng cường khiến nợ Inbox phình ra. "Đổ thêm công cụ" hay "thêm động lực" không thay thế việc sửa cấu trúc dòng.

## So sánh & phân biệt

| Tiêu chí | **Tồn lượng (stock)** | **Dòng (flow)** | **[[Vòng phản hồi]]** | **[[Độ trễ]]** |
|---|---|---|---|---|
| Định nghĩa | Lượng tích luỹ tại một thời điểm | Tốc độ thay đổi tồn lượng | Chuỗi nhân quả khép kín | Khoảng cách thời gian giữa nhân và quả |
| Đơn vị | Số lượng | Số lượng / thời gian | Không có đơn vị | Thời gian |
| Vai trò | Tạo quán tính, bộ nhớ, điểm tựa của hệ | Van duy nhất làm tồn lượng thay đổi | Cơ chế lớn lên hoặc tự chỉnh | Khiến phản ứng muộn, gây dao động |
| Ẩn dụ | Mực nước trong bồn | Vòi vào, lỗ xả | Máy điều nhiệt, lãi kép | Vòi sen đặt xa bình nóng |
| Câu hỏi kiểm | "Cái gì đang được tích lại?" | "Mỗi giờ chảy vào/ra bao nhiêu?" | "Kết quả quay lại ảnh hưởng nguyên nhân thế nào?" | "Bao lâu mới thấy tác động?" |

## Ứng dụng trong vault & thực tế

- **Quản lý vận hành:** tồn kho, hàng chờ và WIP là tồn lượng; tuyển người, mua thiết bị hay tăng ca là van dòng. Định luật Little (quan hệ chuẩn: lượng việc đang làm dở ≈ tốc độ hoàn thành × thời gian dẫn) nhắc rằng giảm thời gian dẫn phải kéo cả hai đầu. Xem [[Năng lực dây chuyền]] và [[Lãng phí (Muda)]].
- **Kinh tế và môi trường:** phát thải hằng năm là *dòng*, nồng độ khí nhà kính trong khí quyển là *tồn lượng*; cắt dòng về 0 chỉ làm tồn lượng ngừng tăng. Thâm hụt ngân sách là dòng, nợ công là tồn lượng.
- **Phần mềm & tổ chức:** nợ kỹ thuật, lỗi chưa xử lý, niềm tin khách hàng, kỹ năng đội ngũ đều là tồn lượng; quyết định chỉ đổi được dòng, còn tồn lượng cũ cần thời gian tiêu hao.
- **Trong vault:** số ghi chú trong Inbox, số liên kết gãy, số khái niệm chưa đủ sâu là bằng chứng của tồn lượng "nợ tri thức". [[12 điểm đòn bẩy của Donella Meadows]] xếp kích thước và cấu trúc tồn lượng–dòng ở nhóm đòn bẩy trung bình, thấp hơn quy tắc và mục tiêu — chỉ vặn van mà không đổi luật chơi thì hiệu quả ngắn hạn.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — Lẫn tồn lượng với dòng:** "giảm thâm hụt" khác "giảm nợ"; "giảm số ghi chú chờ" khác "giảm tốc độ ghi thêm". Sai đơn vị dẫn tới kỳ vọng sai về thời gian.
- **Lỗi 2 — Cho tồn lượng chỉnh được ngay:** muốn giảm hàng tồn phải chờ tiêu thụ; muốn giảm nợ kỹ thuật phải qua nhiều chu kỳ refactor.
- **Lỗi 3 — Vẽ mũi tên thông tin chạm thẳng vào tồn lượng:** thông tin chỉ tác động lên dòng thông qua quyết định mở/đóng van.
- **Lỗi 4 — Chỉ nhìn một dòng:** tăng dòng vào mà quên dòng ra đang lớn hơn thì tồn lượng vẫn tăng; bỏ qua nơi chứa dẫn tới kỳ vọng "tăng trưởng mãi".
- **Tự kiểm:** (a) Tồn lượng cốt lõi và đơn vị của nó? (b) Dòng nào làm nó tăng, dòng nào làm nó giảm, dòng nào bạn điều khiển được? (c) Nếu ngừng mọi dòng vào hôm nay, tồn lượng mất bao lâu để thay đổi? (d) Bạn đang cố sửa tồn lượng hay đang vặn van dòng?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Động lực học hệ thống]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Vòng phản hồi]], [[Độ trễ]], [[Động lực học hệ thống]]

## Liên kết trong vault

- [[Tư duy hệ thống và Động lực học hệ thống]]
- [[12 điểm đòn bẩy của Donella Meadows]]
- [[Vòng phản hồi]]
- [[Độ trễ]]
- [[Lean]]
- [[Năng lực dây chuyền]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Stock_and_flow>
- **Liên kết trong vault:** [[Tư duy hệ thống và Động lực học hệ thống]]
- **Liên kết trong vault:** [[12 điểm đòn bẩy của Donella Meadows]]
