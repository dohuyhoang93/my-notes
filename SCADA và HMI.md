---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180055"
name: "SCADA và HMI"
skos:prefLabel: "SCADA và HMI"
skos:altLabel:
  - "SCADA"
  - "HMI"
  - "Human–Machine Interface"
  - "Supervisory Control and Data Acquisition"
skos:definition: "SCADA (Supervisory Control and Data Acquisition) là hệ giám sát và thu thập dữ liệu từ xa trên nhiều trạm; HMI (Human–Machine Interface) là giao diện người–máy để vận hành, xem trạng thái và báo động."
skos:inScheme: "Industrial Automation & Lean"
skos:broader: []
skos:narrower:
  - "[[OPC UA]]"
skos:related:
  - "[[DCS]]"
  - "[[PLC]]"
  - "[[OPC UA]]"
dateCreated: "2026-12-17T18:00:55+07:00"
dateModified: "2026-12-20T10:00:00+07:00"
inLanguage: "vi"
keywords:
  - scada
  - hmi
  - industrial-control
  - alarm
tags:
  - scada
  - hmi
  - industrial-control
  - alarm
source: "https://en.wikipedia.org/wiki/SCADA"
creativeWorkStatus: "growing"
---

# SCADA và HMI

## Định nghĩa cốt lõi (Definition)

**SCADA** (Supervisory Control and Data Acquisition) là hệ thống giám sát và thu thập dữ liệu từ xa trên nhiều trạm, thường phân tán trên khu vực địa lý rộng (đường ống dầu khí, hệ thống cấp nước thành phố, lưới điện phân phối). Nó thu thập tín hiệu từ các thiết bị hiện trường (cảm biến, PLC, RTU), truyền về trung tâm điều khiển, lưu trữ lịch sử và cho phép vận hành viên can thiệp điều khiển từ trung tâm.

**HMI** (Human–Machine Interface) là lớp giao diện người–máy: màn hình hiển thị sơ đồ quy trình, xu hướng biến thiên, báo động (alarm) và nút bấm điều khiển, giúp vận hành viên nắm bắt trạng thái và đưa ra quyết định. HMI thường là mặt tiền trực quan của SCADA, nhưng cũng có thể đứng độc lập gắn với một PLC duy nhất.

SCADA giải quyết bài toán **quản lý từ xa, đa trạm**; HMI giải quyết bài toán **truyền thông giữa người và máy móc**. Cả hai cùng nằm trong tầng điều phối (supervisory) của hệ thống tự động hóa công nghiệp.

## Trực giác & ẩn dụ

Hãy hình dung một **hệ thống cấp nước thành phố** với chín trạm bơm phân tán ở các khu vực khác nhau. Nếu không có SCADA, nhân viên phải lái xe đến mỗi trạm, đọc đồng hồ áp lực bằng tay, ghi vào sổ và quyết định bật/tắt bơm — chậm, tốn kém và dễ sai. Với SCADA, mỗi trạm có PLC/RTU đo áp suất, lưu lượng, bật tắt bơm theo lệnh cục bộ, và gửi số liệu về phòng điều khiển trung tâm qua mạng truyền thông.

Trên màn hình HMI ở phòng điều khiển, người vận hành nhìn thấy bản đồ thành phố với chín trạm bơm biểu diễn bằng biểu tượng màu xanh (bình thường) hoặc đỏ (cảnh báo). Nhấn vào một trạm, người ta nhìn thấy xu hướng áp suất 24 giờ qua, mở van hoặc tắt bơm từ chỗ ngồi. Nếu áp suất một khu vực giảm bất thường, HMI phát ra tiếng chuông và nháy đỏ — đây là **alarm** (báo động).

Ẩn dụ khớp ở chỗ: SCADA giống **một mạng Augen (mắt và tai)** trải khắp thành phố, và HMI giống **bàn điều khiển của phi công** — tổng hợp hàng chục chỉ số thành một màn hình để quyết định trong giây phút. Nó lệch ở chỗ: phi công có chỉ một máy bay, còn vận hành viên SCADA phải theo dõi hàng trăm đến hàng trăm ngàn điểm dữ liệu đồng thời; nếu thiết kế HMI kém, người ta dễ bị **quá tải nhận thức** (cognitive overload) khi có sự cố — thấy quá nhiều báo động đỏ đồng thời mà không biết trước tiên xử lý cái nào.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

### Tầng 1 — Bài toán: làm sao nắm bắt và can thiệp quy trình từ xa, đa trạm

SCADA ra đời để giải quyết bài toán: *làm sao theo dõi và điều khiển các quy trình phân tán trên diện rộng mà không cần người trực tiếp ở mỗi trạm?* Các ứng dụng điển hình: đường ống dầu khí chạy trăm kilômét, hệ thống cấp nước thành phố với chín trạm bơm, lưới điện phân phối với trăm trạm biến áp. Bài toán khác với PLC đơn lẻ (điều khiển một dây chuyền) và DCS (điều khiển liên tục trong một nhà máy) ở chỗ **khoảng cách và phân tán địa lý** là thách thức chính, không chỉ độ phức tạp của quy trình.

### Tầng 2 — Kiến trúc: từ cảm biến tới màn hình người vận hành

Một hệ thống SCADA điển hình gồm bốn tầng nối tiếp nhau:

| Tầng | Thành phần | Vai trò |
|---|---|---|
| **Hiện trường (Field)** | Cảm biến, van, động cơ, PLC/RTU | Đo tín hiệu vật lý và thực hiện điều khiển cục bộ |
| **Tuyên truyền (Communication)** | Mạng truyền thông (radio, Ethernet, fiber, cellular) | Gửi dữ liệu từ hiện trường đến trung tâm và ngược lại |
| **Trung tâm (Supervisory)** | Server SCADA, historian, cơ sở dữ liệu lịch sử | Thu thập, lưu trữ, xử lý và phân phối dữ liệu |
| **Giao diện (HMI)** | Màn hình vận hành, báo động, báo cáo | Cho người vận hành xem trạng thái và đưa ra quyết định |

**RTU** (Remote Terminal Unit) là thiết bị hiện trường chuyên dụng cho SCADA, chịu được môi trường khắc nghiệt và thường hoạt động bằng pin hoặc năng lượng mặt trời ở các địa điểm xa xôi. **PLC** cũng có thể đóng vai trò RTU trong các hệ thống nhỏ hơn. Mỗi trạm gửi dữ liệu theo định kỳ (ví dụ mỗi 1–10 giây) hoặc khi có sự kiện (ngoài ngưỡng, thiết bị bị lỗi).

### Tầng 3 — HMI và thiết kế giao diện: con người là nút thắt cuối cùng

HMI không chỉ là "màn hình hiển thị số". Một HMI tốt phải giải quyết bài toán nhận thức: trong quý giờ cao điểm hoặc khi có sự cố, hàng chục alarm có thể kêu cùng lúc. Vận hành viên không thể xử lý hết cùng lúc, nên thiết kế HMI phải:

- **Ưu tiên alarm:** phân loại mức độ nghiêm trọng (cao, trung bình, thấp), không cho alarms nhỏ đè alarms lớn.
- **Hiển thị tình trạng tổng thể:** sơ đồ quy trình với mã màu, không phải danh sách thô số-written.
- **Cho phép khám phá chi tiết:** nhấn vào biểu tượng thiết bị để xem chi tiết, không hiển thị tất cả cùng lúc (tránh quá tải nhận thức).
- **Lưu trữ lịch sử sự kiện:** để sau sự cố có thể xem lại "ai đã làm gì, khi nào, tại sao".

Thiết kế HMI kém là nguyên nhân trực tiếp của nhiều sự cố công nghiệp lớn: vận hành viên bỏ qua một alarm quan trọng vì bị chìm trong hàng trăm alarm ít quan trọng, hoặc không nhận ra quy trình đang vào trạng thái nguy hiểm vì màn hình quá rải rác.

### Tầng 4 — SCADA vs DCS vs PLC: ranh giới và vị trí

| Tiêu chí        | **SCADA**                                    | **DCS**                                       | **PLC**                              |
| --------------- | -------------------------------------------- | --------------------------------------------- | ------------------------------------ |
| Phạm vi         | Đa trạm, trải rộng địa lý                    | Một nhà máy, quy trình liên tục lớn           | Một dây chuyền / đơn mesin           |
| Đối tượng chính | Giám sát, thu thập dữ liệu, điều khiển từ xa | Điều khiển liên tục, nhiều vòng PID song song | Điều khiển rời rạc, trình tự bật/tắt |
| Cơ sở dữ liệu   | Lịch sử sự kiện, dữ liệu cảm biến            | Tag database duy nhất toàn hệ thống           | Biến cục bộ trong PLC                |
| Điểm mạnh       | Khoảng cách xa, nhiều trạm                   | Đồng bộ chặt chẽ trong nhà máy                | Ngắn gọn, rẻ, nhanh cho đơn máy      |
| Ví dụ           | Đường ống dầu khí, lưới điện, cấp nước       | Nhà máy nhớt, hóa chất, điện lực              | Dây chuyền lắp ráp xe hơi            |

SCADA không thay thế DCS: SCADA tối ưu cho giám sát và điều khiển từ xa ở phạm vi địa lý rộng; DCS tối ưu cho điều khiển liên tục chặt chẽ trong một nhà máy. PLC thường là thiết bị cấp đáy của cả hai: SCADA thu thập từ PLC/RTU, DCS điều khiển bằng các node phân tán trong nhà máy.

### Tầng 5 — Bảo mật và vận hành thực tế

Lịch sử, SCADA được thiết kế trước khi an toàn thông tin công nghiệp trở thành mối quan tâm chính. Các giao thức cũ (Modbus, DNP3) thường không mã hóa, không xác thực, và nhiều hệ thống SCADA ban đầu được kết nối trực tiếp với internet mà không tường lửa. Điều này làm chúng dễ bị tấn công từ xa — có thể giả mạo lệnh bật tắt van, chặn dữ liệu cảm biến, hoặc làm sập hệ thống.

Vận hành SCADA thực tế cần:
- **Phân vùng mạng:** tách mạng điều khiển khỏi mạng văn phòng và internet công cộng.
- **Xác thực và mã hóa:** mỗi trạm và người vận hành phải được xác thực trước khi truy cập.
- **Sao lưu và khôi phục:** dữ liệu lịch sử và cấu hình hệ thống phải được sao lưu định kỳ.
- **Đào tạo vận hành viên:** người ta không chỉ cài HMI, mà phải đào tạo người đọc được sơ đồ, phân biệt alarm thật và alarm giả, biết khi nào can thiệp thủ công.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu đơn giản hoá để nhìn thấy cơ chế, không phải thông số của một hệ thống thực tế.)* Một hệ thống cấp nước thành phố có 5 trạm bơm, mỗi trạm đo áp suất và lưu lượng, gửi dữ liệu về phòng điều khiển trung tâm mỗi 5 giây.

**Trạng thái bình thường:** Màn hình HMI hiển thị 5 biểu tượng xanh, áp suất mỗi trạm trong khoảng 4–6 bar, lưu lượng ổn định.

**Sự cố:** Một van kiểm soát ở trạm 3 bị kín một phần, áp suất trạm 3 giảm từ 5.0 bar xuống 3.2 bar trong vòng 2 phút.

**Realtime trên HMI:**
1. Giây 0–120: Trạm 3 chuyển màu vàng (cảnh báo áp suất thấp), báo động kêu nhẹ nhàng.
2. Giây 120–180: Vận hành viên nhấn vào biểu tượng trạm 3, xem xu hướng áp suất 30 phút qua, xác định van kín một phần.
3. Giây 180–240: Vận hành viên mở bỏ Van 4 (trạm kế tiếp) để bù áp suất cho khu vực affected, đồng thời gửi nhân viên sửa van trạm 3.
4. Giây 240+: Áp suất trạm 3 tăng trở lại 4.8 bar, biểu tượng quay lại xanh, báo động tắt.

**Nếu HMI thiết kế kém:** Thay vì chỉ trạm 3 báo động, hệ thống cũng kích hoạt alarms của 4 trạm khác do áp suất dao động lan tỏa. Vận hành viên nhìn thấy 5 biểu tượng đỏ đồng thời, không biết trước tiên xử lý cái nào, và quyết định sai — tắt bơm trạm 1 khiến khu vực khác mất nước. Đây là ví dụ cho **quá tải nhận thức** và tại sao ưu tiên alarm và thiết kế HMI quan trọng hơn số lượng cảm biến.

## So sánh & phân biệt

| Tiêu chí | **SCADA** | **HMI** | **DCS** | **PLC** |
|---|---|---|---|---|
| Vai trò chính | Giám sát & điều khiển từ xa | Giao diện người vận hành | Điều khiển liên tục trong nhà máy | Điều khiển rời rạc dây chuyền |
| Phạm vi địa lý | Rất rộng (trăm km) | Một trạm / một máy | Một nhà máy | Một dây chuyền |
| Người dùng chính | Vận hành viên trung tâm | Vận hành viên tại máy | Kỹ sư quy trình | Kỹ sư điện / điều khiển |
| Output chính | Báo động, báo cáo, lệnh điều khiển | Sơ đồ,警報, nút bấm | Điều khiển PID liên tục | Tín hiệu bật/tắt, PID rời rạc |

SCADA và HMI thường đi cùng nhưng không đồng nhất: SCADA là hệ thống toàn cầu (cảm biến → mạng → server → HMI), HMI chỉ là lớp giao diện cuối cùng. Một PLC có thể có HMI tích lập mà không phải là SCADA; một hệ thống SCADA luôn có HMI nhưng cũng bao gồm nhiều thành phần khác.

## Ứng dụng trong vault & thực tế

- **Hệ thống cấp nước / thoát nước thành phố:** SCADA theo dõi áp suất, lưu lượng, chất lượng nước ở nhiều trạm bơm và trạm xử lý; HMI cho phép vận hành viên điều chỉnh từ phòng điều khiển.
- **Đường ống dầu khí:** SCADA giám sát áp suất, nhiệt độ, vị trí van trên hàng trăm kilômét; phát hiện rò rỉ sớm để ngăn chặn thảm họa môi trường.
- **Lưới điện phân phối:** SCADA theo dõi điện áp, dòng điện, trạng thái mở đóng của trạm biến áp; tự động khôi phục điện sau sự cố (self-healing grid).
- **Nhà máy sản xuất:** HMI gắn với PLC cho phép kỹ sư điều khiển dây chuyền tại chỗ; SCADA tập trung nếu nhà máy có nhiều dây chuyền phân khu vực.
- **Trong vault:** xem [[DCS]] cho hệ thống lớn trong nhà máy, [[PLC]] cho thiết bị cấp đáy, [[OPC UA]] cho giao diện kết nối hệ thống doanh nghiệp, [[MOC - Điều khiển học và Tự động hoá]] cho tổng quan điều khiển công nghiệp.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"SCADA và HMI là cùng một thứ."** Không: SCADA là hệ thống toàn bộ, HMI chỉ là lớp giao diện. Có thể có HMI không phải SCADA, nhưng SCADA không thể thiếu HMI.
- **"Cứ thêm nhiều cảm biến và alarm là an toàn hơn."** Thêm alarm không phân biệt mức độ nghiêm trọng gây quá tải nhận thức, dẫn đến bỏ qua alarm thật. Phải ưu tiên và nhóm alarm.
- **"Kết nối SCADA trực tiếp với internet là tiện."** Giao thức cũ thường không mã hóa, không xác thực; kết nối trực tiếp internet là lỗ hổng bảo mật lớn. Phải tách mạng và dùng tường lửa.
- **"HMI chỉ cần hiển thị con số là đủ."** Vận hành viên cần tình trạng tổng thể (sơ đồ mã màu), không chỉ danh sách con số. Thiết kế HMI kém là nguyên nhân trực tiếp của nhiều sự cố công nghiệp.

Câu hỏi tự kiểm: (1) Hệ thống của bạn giám sát bao nhiêu trạm, khoảng cách giữa các trạm ra sao? (2) Khi có sự cố, bao nhiêu alarm kêu đồng thời, và vận hành viên biết trước tiên xử lý cái nào không? (3) Mạng SCADA có được tách khỏi mạng văn phòng và internet công cộng không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Industrial Automation & Lean`)
* **Khái niệm hẹp hơn (Narrower):** [[OPC UA]]
* **Khái niệm liên quan ngang hàng (Related):** [[DCS]], [[PLC]], [[OPC UA]]

## Liên kết trong vault

- [[PLC]]
- [[DCS]]
- [[OPC UA]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/SCADA>
- **Liên kết trong vault:** [[PLC]] — thiết bị cấp đáy thường gửi dữ liệu cho SCADA; [[DCS]] — hệ thống điều khiển liên tục trong nhà máy, khác SCADA ở phạm vi và mục đích; [[OPC UA]] — giao thức kết nối SCADA với hệ thống doanh nghiệp.
