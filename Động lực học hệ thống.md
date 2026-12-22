---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209140009"
name: "Động lực học hệ thống"
skos:prefLabel: "Động lực học hệ thống"
skos:altLabel:
  - "System Dynamics"
  - "Tư duy động lực học hệ thống"
skos:definition: "Phương pháp luận mô hình hóa (Jay Forrester, MIT) biểu diễn hệ thống bằng tồn lượng (stock), dòng (flow), vòng phản hồi và độ trễ, rồi mô phỏng để giải thích hành vi động của hệ thống theo thời gian."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader:
  - "[[Tư duy hệ thống]]"
skos:narrower:
  - "[[Archetype hệ thống]]"
  - "[[Tồn lượng và dòng]]"
  - "[[Vòng phản hồi]]"
  - "[[Độ trễ]]"
skos:related:
  - "[[12 điểm đòn bẩy của Donella Meadows]]"
  - "[[Tư duy hệ thống và Động lực học hệ thống]]"
  - "[[Đồ thị khai báo và đồ thị đột sinh]]"
dateCreated: "2026-12-09T14:00:09+07:00"
dateModified: "2026-12-22T14:48:00+07:00"
inLanguage: "vi"
keywords:
  - data-tools
  - system-dynamics
  - feedback-loop
tags:
  - data-tools
  - system-dynamics
  - feedback-loop
creativeWorkStatus: "growing"
---

# Động lực học hệ thống

## Định nghĩa cốt lõi (Definition)

**Động lực học hệ thống** (System Dynamics) là phương pháp mô hình hoá do Jay Forrester và cộng sự tại MIT phát triển, trong đó hành vi theo thời gian của một hệ thống được giải thích **từ cấu trúc nội tại**: các tồn lượng (stock), dòng biến đổi (flow), vòng phản hồi và độ trễ. Thay vì hỏi "biến nào tương quan với biến nào", nó hỏi "cấu trúc nào khiến hệ thống tự sinh ra hành vi tăng trưởng, dao động, quá tải hay sụp đổ".

Nếu [[Tư duy hệ thống]] là lăng kính định tính, động lực học hệ thống là **ngôn ngữ mô hình hoá định lượng** cho cùng đối tượng. Bốn khối dựng là:

1. **Stock** — lượng tích lũy tại một thời điểm: tồn kho, số lỗi đang chờ xử lý, tri thức còn hiệu lực.
2. **Flow** — tốc độ làm thay đổi stock theo thời gian: nhập/xuất, lỗi phát sinh/lỗi được xử lý.
3. **Vòng phản hồi** — reinforcing khuếch đại thay đổi, balancing kéo hệ về mục tiêu; xem [[Vòng phản hồi]].
4. **Độ trễ** — kết quả đến chậm hơn quyết định, khiến người điều khiển dễ phản ứng quá tay; xem [[Độ trễ]].

Giá trị khác biệt: mô hình cho phép hỏi **phản thực tế** — *nếu đổi chính sách này thì quỹ đạo tương lai thay đổi thế nào* — chứ không chỉ mô tả dữ liệu quá khứ. Khung can thiệp nổi tiếng gắn với trường phái này là [[12 điểm đòn bẩy của Donella Meadows]].

## Trực giác & ẩn dụ

Hãy bắt đầu bằng **bồn tắm**: mực nước là stock, vòi chảy vào và lỗ thoát ra là flow. Nếu chỉ nhìn mực nước lúc 9 giờ, bạn không biết nó đang lên hay xuống; phải biết hai dòng. Đây là lý do một công ty có thể "doanh thu tăng" nhưng tiền mặt vẫn cạn: stock tiền phụ thuộc chênh lệch dòng vào–ra, không phụ thuộc danh tiếng của con số doanh thu.

Thêm **vòi sen nhiệt độ có ống dài**: bạn vặn nóng, nước vẫn lạnh vài giây, nên vặn thêm; khi nước nóng tới nơi thì quá tay. Độ trễ biến một vòng balancing thành dao động. Cuối cùng, **vòng củng cố** giống tiếng vang trong phòng: tín hiệu quay lại chính nó và lớn dần; **vòng cân bằng** giống điều nhiệt: sai lệch càng lớn thì lực kéo về càng mạnh.

Ẩn dụ khớp ở cấu trúc tích lũy–dòng–phản hồi–trễ. Nó lệch ở chỗ hệ thật có nhiều stock nối nhau, hệ số phi tuyến, con người thay đổi luật chơi, và dữ liệu không chắc chắn. Vì vậy mô hình SD không phải "cái bồn tắm lớn hơn" mà là giả thuyết có cấu trúc phải kiểm chứng.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Quan sát hành vi** | Chuỗi thời gian: tăng trưởng, dao động, chữ S, quá đà rồi sụt | "Hành vi cần giải thích là gì, theo đơn vị nào?" |
| **CLD định tính** | Causal Loop Diagram: mũi tên nhân quả, dấu +/−, vòng R/B, độ trễ | "Có bao nhiêu liên kết âm trong vòng, vòng đã khép kín chưa?" |
| **SFD & phương trình** | Stock–flow: `dS/dt = dòng vào − dòng ra`; đơn vị, hệ số, hàm phi tuyến | "Stock nào bảo toàn, dòng nào bị đếm hai lần?" |
| **Mô phỏng & kiểm chứng** | Bước thời gian, kiểm đơn vị/giới hạn/độ nhạy, hiệu chuẩn với dữ liệu | "Mô hình tái hiện hành vi tham chiếu không, nhạy tham số nào?" |
| **Chính sách & vault** | Kịch bản can thiệp, [[Archetype hệ thống]], [[12 điểm đòn bẩy của Donella Meadows]] | "Điểm đòn bẩy là tham số, cấu trúc thông tin hay mục tiêu hệ thống?" |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số đơn giản hoá để nhìn thấy cấu trúc; không phải dữ liệu của một tổ chức thật.)* Một đội phần mềm có **stock tồn lỗi** `D`, đơn vị "lỗi chưa xử lý". Hai dòng: `F_incident` — lỗi mới phát sinh mỗi ngày; `F_resolve` — lỗi được xử lý mỗi ngày. Phương trình:

```
dD/dt = F_incident − F_resolve
```

Giả sử ban đầu `D = 100` lỗi. Giai đoạn đầu `F_incident = 20` lỗi/ngày, `F_resolve = 15` lỗi/ngày. Mỗi ngày tồn lỗi tăng `5`; sau 4 ngày, `D = 120`. Nếu chỉ nhìn "đội đã xử lý 15 lỗi/ngày", ta có thể tưởng tình hình tốt, nhưng stock vẫn tăng vì dòng vào lớn hơn dòng ra.

Bây giờ thử hai chính sách:

1. **Tăng năng lực xử lý:** nâng `F_resolve` lên 25. Mỗi ngày `D` giảm 5, sau 4 ngày từ 120 về 100. Đây là vòng balancing: tồn lỗi cao → huy động xử lý → tồn lỗi giảm.
2. **Thêm tính năng để lấy người dùng:** nếu `F_incident` phụ thuộc số lượt dùng, tăng dùng có thể đẩy `F_incident` lên 30; dù `F_resolve = 25`, `D` vẫn tăng 5/ngày. Một chính sách tốt ở tầng tăng trưởng có thể xấu ở tầng vận hành.

Để gần với mô hình trong [[GraphRAG Zero]], có thể thêm **độ trễ huy động nguồn lực**: năng lực xử lý chỉ tăng sau 3 ngày. Trong 3 ngày đó tồn lỗi vẫn leo, nên nếu đội hoảng và tiếp tục đổi chính sách, hệ dễ dao động. Bước kiểm bắt buộc: đơn vị hai dòng phải cùng "lỗi/ngày"; `D` không được âm; và không được đếm lỗi chuyển trạng thái hai lần như một lỗi mới.

## So sánh & phân biệt

| Tiêu chí | **System Dynamics** | Agent-based modeling | Discrete-event simulation | Hồi quy thống kê | Điều khiển học |
|---|---|---|---|---|---|
| Đơn vị mô hình | Stock, flow, feedback | Cá thể có hành vi | Sự kiện và hàng đợi | Quan hệ giữa biến quan sát | Hệ động lực + bộ điều khiển |
| Mức nhìn | Tổng hợp, cấu trúc nội tại | Vi mô nổi lên | Quá trình chi tiết | Tương quan dữ liệu | Ổn định, đáp ứng, sai số |
| Câu hỏi chính | Vì sao hành vi này nổi lên? | Cá thể tạo hành vi gì? | Chờ/xử lý ra sao? | Biến nào dự báo biến nào? | Làm sao bám mục tiêu? |
| Kiểm chứng | Hành vi tham chiếu + độ nhạy | Mô hình cá thể + dữ liệu | Thống kê hàng đợi | Kiểm định mô hình | Phân tích/mô phỏng/thực nghiệm |
| Điểm yếu | Có thể quá tổng hợp | Nhiều tham số, khó hiệu chuẩn | Ít nói cấu trúc dài hạn | Không tự chứng minh nhân quả | Cần mô hình đối tượng đủ đúng |

SD khác [[Tư duy hệ thống]] ở chỗ nó **đi tới phương trình và mô phỏng**, nhưng một CLD đẹp chưa phải mô hình SD hoàn chỉnh. Nó cũng không thay thế thống kê: thống kê giúp hiệu chuẩn và kiểm dữ liệu, SD giúp giải thích cấu trúc sinh hành vi.

## Ứng dụng trong vault & thực tế

- **Mô hình hệ sinh thái AI:** [[GraphRAG Zero]] có phần CLD, stock–flow và phương trình đề xuất cho tri thức còn hiệu lực, người dùng, tồn lỗi; đây là ví dụ trực tiếp của tư duy "cấu trúc sinh hành vi".
- **Sản xuất & Lean:** tồn kho WIP, năng lực dây chuyền, dòng lỗi và vòng cải tiến; liên hệ [[Lean]], [[OEE]], [[Năng lực dây chuyền]], [[Lãng phí (Muda)]].
- **Vận hành tri thức:** kho tri thức là stock, bổ sung/lỗi thời là flow; [[Nhào lộn với hệ thống - Dancing With Systems]] nhắc rằng can thiệp tốt thường bắt đầu bằng việc lắng nghe hệ thống thay vì ép tham số.
- **Chọn điểm can thiệp:** dùng [[12 điểm đòn bẩy của Donella Meadows]] để phân biệt vặn tham số, đổi cấu trúc thông tin, đổi quy tắc và đổi mục tiêu.
- **Nhận diện mẫu lặp:** [[Archetype hệ thống]] như Fixes That Fail, Shifting the Burden hay Limits to Growth giúp đọc nhanh các cấu trúc quen thuộc trước khi mô phỏng.
- **Trong vault:** xem [[MOC - Tư duy hệ thống và Công cụ tư duy]] và tài liệu so sánh [[Tư duy hệ thống và Động lực học hệ thống]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm stock với flow.** "Số lỗi xử lý trong ngày" là flow, "số lỗi còn tồn" là stock; gộp hai loại làm sai đơn vị và sai chính sách.
- **Nghĩ CLD là mô phỏng.** Kiểm dấu +/− chỉ kiểm tính nhất quán cấu trúc, không chứng minh quan hệ nhân quả hay độ mạnh vòng lặp.
- **Đếm hai lần dòng chuyển trạng thái.** Khi tri thức đi từ "còn hiệu lực" sang "lỗi thời", đó là dòng ra của stock này và dòng vào của stock kia, không phải tri thức mới.
- **Bỏ qua độ trễ.** Không có trễ, mô hình dễ lạc quan về tốc độ cải thiện và bỏ sót dao động do phản ứng quá tay.
- **Hiệu chuẩn bằng mắt rồi dừng lại.** Cần kiểm đơn vị, giới hạn, độ nhạy và hành vi cực trị; một đường cong khớp lịch sử không đủ để tin dự báo.
- **Tối ưu một chỉ số.** Tối ưu tốc độ xử lý có thể làm tăng lỗi mới hoặc kiệt sức nguồn lực; phải nhìn cạnh tranh giữa các vòng R/B.

Câu hỏi tự kiểm: (1) Hành vi theo thời gian cần giải thích là gì? (2) Stock nào tích lũy, dòng nào làm nó đổi, đơn vị có khớp không? (3) Vòng nào là R, vòng nào là B, trễ nằm ở đâu? (4) Kết luận có đổi khi tham số quan trọng thay đổi ±30% không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Tư duy hệ thống]]
* **Khái niệm hẹp hơn (Narrower):** [[Archetype hệ thống]], [[Tồn lượng và dòng]], [[Vòng phản hồi]], [[Độ trễ]]
* **Khái niệm liên quan ngang hàng (Related):** [[12 điểm đòn bẩy của Donella Meadows]], [[Tư duy hệ thống và Động lực học hệ thống]]

## Liên kết trong vault

- [[Tư duy hệ thống]]
- [[Archetype hệ thống]]
- [[Tồn lượng và dòng]]
- [[Vòng phản hồi]]
- [[Độ trễ]]
- [[12 điểm đòn bẩy của Donella Meadows]]
- [[Nhào lộn với hệ thống - Dancing With Systems]]
- [[Tư duy hệ thống và Động lực học hệ thống]]
- [[GraphRAG Zero]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Tham chiếu nội bộ:** [[Tư duy hệ thống và Động lực học hệ thống]] — bảng so sánh định tính/định lượng và ví dụ nhà máy.
- **Tham chiếu nội bộ:** [[Nhào lộn với hệ thống - Dancing With Systems]] — bài luận Donella Meadows về cách tiếp cận hệ thống.
- **Tham chiếu nội bộ:** [[GraphRAG Zero]] — ví dụ CLD, stock–flow và phương trình đề xuất cho hệ sinh thái AI.
