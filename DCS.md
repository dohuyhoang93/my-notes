---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000008"
name: "DCS"
skos:prefLabel: "DCS"
skos:altLabel:
  - "Distributed Control System"
  - "Hệ thống điều khiển phân tán"
skos:definition: "Hệ thống điều khiển phân tán dùng nhiều bộ điều khiển phân tán trên toàn nhà máy, kết nối bằng mạng truyền thông và tập trung hình ảnh điều khiển tại trạm điều khiển trung tâm; thường chạy nhiều vòng PID songsoon và quản lý quy trình liên tục lớn."
skos:inScheme: "Industrial Automation & Lean"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Điều khiển phản hồi]]"
  - "[[PLC]]"
  - "[[SCADA và HMI]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-20T09:10:00+07:00"
inLanguage: "vi"
keywords:
  - dcs
  - distributed-control-system
  - process-control
  - industrial-automation
tags:
  - dcs
  - distributed-control-system
  - process-control
  - industrial-automation
source: "https://en.wikipedia.org/wiki/Distributed_control_system"
creativeWorkStatus: "growing"
---

# DCS

## Định nghĩa cốt lõi (Definition)

**DCS** (Distributed Control System — Hệ thống điều khiển phân tán) là hệ thống điều khiển quy trình công nghiệp lớn, trong đó nhiều **bộ điều khiển phân tán** được đặt gần các khu vực quy trình (để giảm thời gian phản hồi và cableing), kết nối với nhau bằng mạng truyền thông và gửi dữ liệu đến **trạm điều khiển trung tâm** (operator workstation / HMI) để vận hành viên theo dõi và can thiệp.

Khác với PLC đơn lẻ điều khiển một dây chuyền, DCS tối ưu cho **quy trình liên tục lớn** (x trang trại hóa, nhà máy hóa chất, nhà máy nhớt, điện lực) với hàng trăm đến hàng ngàn điểm cảm biến và cơ cấu chấp hành, nhiều vòng PID chạy song song, và yêu cầu tính sẵn sàng cực cao (không được phép ngắt hệ thống). Hệ thống thường sử dụng một **cơ sở dữ liệu thẻ duy nhất (tag database)** cho toàn nhà máy, cho phép mọi module và trạm làm việc trên cùng một ngữ cảnh dữ liệu.

## Trực giác & ẩn dụ

Hãy hình dung một **nhà máy tinh dầu dầu mınt** có mười ngàn van, bơm, cảm biến nhiệt độ và áp suất. Nếu đặt một PLC lớn ở trung tâm điều khiển tất cả, dây điện từ mỗi cảm biến về trung tâm sẽ dài chục kilômét, dễ hỏng và nếu PLC sập thì toàn nhà máy nghỉ怎么办. DCS giải quyết bằng cách đặt các bộ điều khiển nhỏ gọn (node/controller) ngay tại từng khu vực (tầng trường): mỗi node chỉ quản lý khu vực gần nó, kết nối lại với nhau bằng mạng, và gửi tóm tắt đến phòng điều khiển trung tâm nơi vận hành viên ngồi trước màn hình lớn.

Ẩn dụ khớp ở chỗ: DCS giống một **quốc hội khu vực** — mỗi khu vực tự quản lý mình nhưng báo cáo lênQuốc hội trung tâm. Nó lệch ở chỗ: trong quốc hội, thành viên có ý chí riêng; trong DCS, mọi node tuân theo cùng một cơ sở dữ liệu thẻ và cùng một quy trình vận hành, không được “làm theo kiểu riêng”.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

### Tầng 1 — Bài toán: điều phối quy trình lớn, liên tục, nhiều biến

DCS ra đời để trả lời: *làm sao điều phối hàng trăm/ngàn vòng PID, cảm biến và cơ cấu chấp hành trên một nhà máy mà vẫn đồng bộ, an toàn, dễ bảo trì và trực quan cho vận hành viên?* Quy trình liên tục lớn (hóa chất, nhớt, điện lực) không thể chia thành các dây chuyền độc lập như dây lắp ráp — một biến thay đổi ở khu vực A ảnh hưởng ngay khu vực B. Do đó cần hệ thống vừa phân tán (để giảm độ trễ và cableing) vừa tập trung (để có hình ảnh toàn cảnh và can thiệp điều khiển tập trung).

### Tầng 2 — Kiến trúc lầu (l layers)

DCS được chia thành các tầng chức năng, mỗi tầng có vai trò riêng:

| Tầng | Thành phần | Vai trò |
|---|---|---|
| **Tầng trường (Field)** | Cảm biến, van, động cơ, cơ cấu chấp hành | Đo và tác động trực tiếp vào vật chất |
| **Tầng điều khiển (Control)** | Bộ điều khiển phân tán (node/controller), module I/O | Chạy vòng PID, xử lý tín hiệu, điều khiển cục bộ |
| **Tầng điều phối (Supervisory)** | Trạm vận hành viên (HMI/operator station), server điều khiển | Hiển thị sơ đồ quy trình, nhận cảnh báo, can thiệp thủ công |
| **Tầng thông tin (Information)** | Historian, máy chủ lưu trữ, kết nối MES/ERP | Lưu dữ liệu lịch sử, báo cáo, phân tích hiệu quả |

Mỗi tầng giao tiếp với tầng liền kề qua giao thức truyền thông (Ethernet, Profibus, Modbus, OPC UA). Tầng trường không nói trực tiếp với tầng thông tin — dữ liệu phải đi qua tầng điều khiển và điều phối, tạo ranh giới rõ ràng và dễ bảo mật hơn.

### Tầng 3 — Cơ sở dữ liệu thẻ duy nhất (tag database)

Một đặc trưng then chốt của DCS là **tag database duy nhất cho toàn hệ thống**. Một biến như “nhiệt độ bể 반응 1” được định nghĩa một lần với một tag (ví dụ `TT101.PV`), và mọi module — từ bộ điều khiển cục bộ tới trạm vận hành viên — đều đọc/ghi tag đó. Điều này tránh việc mỗi subsystem lại có một bản sao dữ liệu không đồng nhất (không phải “dữ liệu vùng A khác dữ liệu vùng B”).

Tag database cũng lưu **metadata**: đơn vị, giới hạn cao/thấp, mức độ ưu tiên cảnh báo, mô tả kỹ thuật. Khi kỹ sư thay đổi cái gì ở tag, thay đổi lan truyền toàn hệ thống — mạnh mẽ nhưng cũng nguy hiểm nếu sai sót.

### Tầng 4 — Độ sẵn sàng và dự phòng (redundancy)

Vì nhà máy không được phép ngắt hệ thống (ngắt dây đầm nhà máy hóa chất có thể mất hàng tỷ đồng và gây nguy hiểm), DCS được thiết kế dự phòng ở nhiều cấp:

- **Dự phòng bộ điều khiển:** hai node chạy song song, một dự bị sẵn sàng thay thế ngay lập tức (hot standby) khi chủ sập.
- **Dự phòng mạng:** hai cáp truyền thông Song song, nếu một cáp bị cắt thì cáp kia vẫn vận hành.
- **Dự phòng nguồn:** nguồn cung cấp dự phòng, ngay cả pin dự phòng cho bộ điều khiển.
- **Dự phòng máy chủ:** trạm điều khiển trung tâm có máy dự phòng.

Chi phí dự phòng cao, nhưng so với chi phí ngắt hệ thống thì lại rẻ.

### Tầng 5 — Từ DCS tới quy mô lớn

DCS không dùng cho nhà máy nhỏ hoặc dây chuyền đơn giản — chi phí đầu tư và phức tạp quá lớn. Khi quy trình lớn và cần điều phối chặt chẽ, DCS là lựa chọn tiêu chuẩn. PLC thường được dùng cùng DCS: PLC điều khiển cấp đáy (đơn mesin, dây conveyor ngắn), DCS điều khiển cấp trên (quy trình liên tục lớn). Khi cần kết nối DCS với hệ thống lập kế hoạch sản xuất (MES) hoặc quản lý doanh nghiệp (ERP), người ta dùng giao diện **OPC UA** (xem [[OPC UA]]).

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu đơn giản hoá để nhìn thấy cơ chế.)* Một nhà sản xuất nhớt có ba khu vực: khu đậu thô, khu tinh chế, khu đóng gói. Mỗi khu có một node DCS riêng quản lý các vòng PID của nó (nhiệt độ thùng đậu, áp suất cột tinh chế, tốc độ máy đóng gói).

**Kịch bản:** Nhiet độ thùng đậu khu A tăng đột ngột do nóng ngoài trời. Node khu A điều khiển PID để giảm nhiệt độ bằng cách mở van làm mát thêm. Đồng thời, dữ liệu nhiệt độ được gửi lên trạm điều khiển trung tâm. Vận hành viên nhìn thấy trên màn hình sơ đồ toàn nhà máy: thùng đậu vùng A biến màu cam (cảnh báo nhiệt độ cao). Vận hành viên có thể:
- Chấp nhận hành động tự động của PID (dùng P), hoặc
- Can thiệp thủ công: điều chỉnh setpoint của PID hoặc chuyển PID sang chế độ thủ công (manual mode) và đóng/mở van bằng tay.

**Chi tiết kỹ thuật:** Giả sử scan time của node khu A = 100 ms. Nếu nhiệt độ tăng nhanh hơn PID có thể phản ứng (ví dụ nóng ngoài trời đột ngột + bơm thô tăng lưu lượng), vận hành viên cần can thiệp sớm. Nếu mạng giữa node và trạm trung tâm bị chậm (ví dụ 1 giây do quá tải), hình ảnh trên màn hình vận hành viên sẽ chậm hơn thực tế 1 giây — đủ để sai lầm nếu vận hành viên quyết định dựa trên ảnh đã cũ. Do đó DCS yêu cầu mạng truyền thông đủ nhanh và đủ ổn định.

## So sánh & phân biệt

| Tiêu chí | **DCS** | PLC | SCADA |
|---|---|---|---|
| Phạm vi | Toàn nhà máy, quy trình liên tục lớn | Một dây chuyền / đơn mesin | Theo dõi và điều khiển từ xa, phạm vi địa lý rộng |
| Kiến trúc | Nhiều node phân tán + trạm trung tâm | Một bộ điều khiển đơn (hoặc một vài) | Mãi trạm trung tâm kết nối nhiều trạm xa |
| Cơ sở dữ liệu | Tag database duy nhất toàn hệ thống | Biến cục bộ trong PLC | Cơ sở dữ liệu riêng, thường lưu trữ lịch sử |
| Ứng dụng chính | Nhà máy hóa chất, nhớt, điện lực | Dây chuyền lắp ráp, đơn máy | Dầu khí transmits, cấp nước, điện phân phối |
| Độ sẵn sàng | Rất cao (dự phòng nhiều cấp) | Cao (nhưng ít hơn DCS) | Cao (dự phòng máy chủ) |

DCS khác SCADA: DCS tập trung **điều khiển và tối ưu quy trình** tại nhà máy (nhiều vòng PID, phản hồi nhanh); SCADA tập trung **giám sát và thu thập dữ liệu từ xa** (đường ống dầu khí chạy trăm kilômét, hệ thống cấp nước thành phố), thường chậm hơn và không chạy PID phức tạp như DCS.

## Ứng dụng trong vault & thực tế

- **Nhà máy hóa chất / nhớt:** DCS điều khiển cột tinh chế, thùng phản ứng, bình lưu trữ; liên hệ [[Lý thuyết điều khiển cổ điển]] cho PID.
- **Nhà máy điện lực:** DCS điều khiển máy phát, qua transform, hệ thống phân phối điện.
- **Kết nối PLC:** PLC điều khiển cấp đáy, DCS điều khiển cấp trên; liên hệ [[PLC]].
- **Kết nối SCADA/HMI:** DCS cung cấp hình ảnh điều khiển trung tâm, tương tự SCADA nhưng phạm vi nội bộ nhà máy; liên hệ [[SCADA và HMI]].
- **Trong vault:** xem [[MOC - Điều khiển học và Tự động hoá]] và [[OPC UA]] cho giao diện kết nối hệ thống doanh nghiệp.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"DCS chỉ là nhiều PLC kết nối lại."** Không chính xác: DCS có tag database duy nhất, kiến trúc lầu rõ ràng, dự phòng sâu và tối ưu cho quy trình liên tục lớn; PLC kém về hình ảnh toàn cảnh và đồng bộ hóa lớn.
- **"DCS không bao giờ sập."** DCS giảm nguy cơ sập nhờ dự phòng, nhưng vẫn có thể sập nếu lỗi thiết kế, lỗi phần mềm hoặc tấn công mạng. Dự phòng giảm rủi ro, không loại bỏ hẳn.
- **"Mọi nhà máy lớn đều cần DCS."** Nhà máy lớn nhưng quy trình rời rạc (lắp ráp xe hơi) thường dùng PLC + MES, không nhất thiết DCS. DCS tối ưu cho quy trình liên tục.
- **"Thêm node DCS là dễ."** Thêm node cần cập nhật tag database, cấu hình mạng, kiểm tra tương thích và huấn luyện vận hành viên — không phải cắm cáp là xong.

Câu hỏi tự-check: (1) Quy trình của bạn có cần điều phối nhiều biến cùng lúc không, hay chỉ cần điều khiển riêng lẻ từng thiết bị? (2) Nếu một node DCS sập, hệ thống có tiếp tục vận hành không, và trong bao lâu? (3) Tag database của bạn có duy nhất cho toàn nhà máy hay mỗi khu vực có một bản sao riêng?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Industrial Automation & Lean`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Điều khiển phản hồi]], [[PLC]], [[SCADA và HMI]]

## Liên kết trong vault

- [[Điều khiển phản hồi]]
- [[PLC]]
- [[SCADA và HMI]]
- [[OPC UA]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Distributed_control_system>
- **Liên kết trong vault:** [[PLC]] — bộ điều khiển cấp đáy thường dùng cùng DCS; [[SCADA và HMI]] — hình ảnh điều khiển trung tâm.
