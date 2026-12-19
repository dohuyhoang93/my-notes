---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000007"
name: "PLC"
skos:prefLabel: "PLC"
skos:altLabel:
  - "Programmable Logic Controller"
  - "Bộ điều khiển logic lập trình được"
skos:definition: "Máy tính điều khiển công nghiệp chịu được môi trường khắc nghiệt (nhiệt độ cao, rung, bụi, nhiễu điện từ); chạy vòng quét chương trình (thường là ngôn ngữ IEC 61131-3 như Ladder Diagram) và thực hiện điều khiển rời rạc/PID rời rạc trên phần cứng chuyên dụng."
skos:inScheme: "Industrial Automation & Lean"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Điều khiển phản hồi]]"
  - "[[DCS]]"
  - "[[Điều khiển tầng (cascade control)]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-20T09:00:00+07:00"
inLanguage: "vi"
keywords:
  - plc
  - programmable-logic-controller
  - scan-cycle
  - iec-61131-3
  - industrial-automation
tags:
  - plc
  - programmable-logic-controller
  - scan-cycle
  - iec-61131-3
  - industrial-automation
source: "https://en.wikipedia.org/wiki/Programmable_logic_controller"
creativeWorkStatus: "growing"
---

# PLC

## Định nghĩa cốt lõi (Definition)

**PLC** (Programmable Logic Controller) là máy tính điều khiển công nghiệp được thiết kế hoạt động ổn định trong môi trường khắc nghiệt (nhiệt độ cao, rung, bụi, nhiễu điện từ). Khác với máy tính mục đích chung, PLC chịu được tiếng ồn điện từ, nóng lạnh và rung động liên tục mà không sập hệ thống.

Vòng tim của PLC là **chương trình quét (scan cycle)** lặp đi lặp lại mỗi vài đến hàng chục miligiây: đọt các cảm biến vào bộ nhớ ảnh, thực thi chương trình điều khiển, ghi kết quả ra cơ cấu chấp hành, rồi tự kiểm tra sức khỏe (watchdog). Ngôn ngữ lập trình chuẩn là **IEC 61131-3**, phổ biến nhất là **Ladder Diagram** (LD) — trông giống mạch relais電 — cùng Structured Text (ST), Function Block Diagram (FBD), Sequential Function Chart (SFC) và Instruction List (IL).

PLC thường được dùng cho **điều khiển rời rạc** (bật/tắt van, động cơ) và có thể nhúng vòng lặp **PID rời rạc** để điều khiển biến nguyên (nhiệt độ, áp suất, mực độ). Nó không thay DCS cho quy trình khổng lồ phân tán, nhưng là piedra gác của tự động hóa dây chuyền, nhà máy và robot.

## Trực giác & ẩn dụ

Hãy hình dung một **đèn báo trong nhà máy được điều khiển bởi hai nút bấm**: nút START và nút STOP. Với PLC, lập trình viên vẽ trên Ladder Diagram một dải String: “nếu START được nhấn VÀ STOP chưa nhấn VÀ còi cảnh báo không hoạt động thì chạy động cơ”. Mỗi lần quét, PLC kiểm tra các trạng thái này, tính toán và bật tắt tia relay. Ladder Diagram trông giống mạch relais điện mà công nhân bảo dưỡng quen biết — không cần là chuyên viên lập trình C++ cũng đọc được logic.

Ẩn dụ này khớp ở chỗ: PLC **không “hiểu” quy trình sản xuất theo ý nghĩa con người**, nó chỉ tính toán đúng từng chu kỳ quét theo mạch relais số hóa. Nó lệch ở chỗ: người vận hành nghĩ “bật máy là xong”, còn PLC cần biết trình tự bật/tắt, điều kiện khẩn cấp, thời gian chờ và cách khôi phục sau lỗi — tất cả phải được lập trình rõ ràng.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

### Tầng 1 — Bài toán: điều khiển thời gian thực trong môi trường khắc nghiệt

PLC ra đời để giải quyết bài toán: *làm sao điều khiển máy móc, dây chuyền và quy trình sản xuất theo trình tự chặt chẽ, phản ứng nhanh và không bao giờ sập dưới tiếng ồn, nhiệt độ, bụi bặm và rung động liên tục?* Máy tính để bàn (PC) thông thường không chịu được môi trường này và hệ điều hành Windows/Linux không đảm bảo thời gian phản hồi dự đoán được. PLC đáp bài toán bằng phần cứng hardening, hệ điều hành thời gian thực đơn giản và định dạng lập trình trực quan cho kỹ sư điện.

### Tầng 2 — Cơ chế: vòng quét chương trình (scan cycle)

Một chu kỳ quét PLC gồm ba bước lặp đi lặp lại liên tục:

1. **Đọc đầu vào (Read inputs):** PLC quét tất cả các ngõ vào (cảm biến, nút bấm, chuyển clo) và lưu trạng thái vào **bộ nhớ ảnh đầu vào** (input image table).
2. **Thực thi chương trình (Execute program):** CPU chạy đoạn mã điều khiển (Ladder, ST, FBD…) dựa trên ảnh đầu vào đã freeze, tính toán và ghi kết quả vào **bộ nhớ ảnh đầu ra** (output image table).
3. **Ghi đầu ra (Write outputs):** PLC viết ảnh đầu ra ra các ngõ ra (relay, transistor, triac) để động cơ, van, còi bật/tắt.

Sau đó CPU chạy **housekeeping** (xử lý comunica, tự chẩn đoán watchdog) rồi quay lại bước 1. Thời gian một chu kỳ gọi là **scan time** (thường 1–50 ms). Scan time là tham số quyết định: nếu quá lâu so với động lực học quá trình, hệ thống sẽ phản ứng chậm hoặc dao động; nếu quá ngắn, CPU tiêu hao không cần thiết.

### Tầng 3 — Ngôn ngữ lập trình: IEC 61131-3

Tiêu chuẩn IEC 61131-3 định nghĩa năm ngôn ngữ, mỗi ngôn ngữ phục vụ một góc nhìn khác nhau:

| Ngôn ngữ | Hình thức | Dùng khi nào |
|---|---|---|
| **Ladder Diagram (LD)** | Dải mạch relais điện | Điều khiển rời rạc, trình tự bật/tắt, kỹ sư điện đọc được |
| **Structured Text (ST)** | Mã giống Pascal/C | Tính toán phức tạp, xử lý chuỗi, PID |
| **Function Block Diagram (FBD)** | Khối chức năng nối dây | Xử lý tín hiệu liên tục, khối chức năng đóng gói |
| **Sequential Function Chart (SFC)** | Bước và chuyển tiếp | Quy trình có nhiều giai đoạn (khởi động, chạy, dừng khẩn cấp) |
| **Instruction List (IL)** | Mã mnemonic thấp cấp | Tối ưu nhãn nhá, thường bị hạn chế dần |

Mỗi ngôn ngữ là một **xếp tầng trừu tượng** khác nhau: LD gần với mạch relais nhất, ST gần với mã lập trình nhất. Kỹ sư thường kết hợp nhiều ngôn ngữ trong cùng một chương trình.

### Tầng 4 — Phần cứng và độ tin cậy

PLC phân chia thành các module: CPU (bộ xử lý), module đầu vào (DI/AI), module đầu ra (DO/AO), module giao tiếp (Ethernet, Profibus, Modbus), nguồn cung cấp và backing rack. Điểm đặc biệt:

- **Cách ly quang (optocoupler):** ngăn nhiễu điện từ từ công tắc lớn lan vào mạch điều khiển nhạy.
- **Watchdog timer:** nếu chương trình treo, watchdog reset PLC và đưa hệ thống về trạng thái an toàn (safe state).
- **Bộ nhớ không mất dữ liệu:** chương trình và tham số được lưu trong flash/E²PROM, không mất khi mất điện.
- **Nguyên sao (hot standby):** hai PLC chạy song song, một dự bị sẵn sàng thay thế ngay lập tức khi chủ sập.

### Tầng 5 — Từ PLC tới hệ thống tự động hóa

Một PLC đơn lẻ điều khiển một célula hoặc một dây chuyền ngắn. Khi nhà máy có nhiều dây chuyền, nhiều PLC và hàng trăm cảm biến, người ta kết nối chúng bằng mạng truyền thông (Ethernet/IP, Profibus, Modbus TCP) và thêm **trạm điều khiển trung tâm (SCADA/HMI)** để vận hành viên theo dõi. Khi quy trình quá lớn và cần nhiều vòng PID chạy song song trên toàn nhà máy, người ta nâng cấp lên **DCS** (xem [[DCS]]). PLC vẫn nằm ở đáy: điều khiển trực tiếp thiết bị, trong khi DCS/SCADA tập trung trực quan hóa và quản trị cao hơn.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu đơn giản hoá để nhìn thấy cơ chế, không phải thông số của một thiết bị cụ thể.)* Một dây chuyền lắp ráp cần: nhấn START → băng băng chuyển chạy → cảm biến vật liệu đến kín van tưới dầu 2 giây → băng tiếp tục → nếu nút khẩn cấp (E-Stop) nhấn thì tắt toàn bộ ngay lập tức.

**Chương trình Ladder đơn giản:**
- Ngõ vào: I0.0 = START, I0.1 = STOP, I0.2 = E-Stop, I0.3 = Cảm biến vật liệu
- Ngõ ra: Q0.0 = Động cơ băng, Q0.1 = Van tưới dầu

**Logic (viết bằng ý):**
```
IF E-Stop nhấn THEN tắt Q0.0 và Q0.1, báo lỗi
ELSE IF START nhấn VÀ STOP chưa nhấn THEN bật Q0.0
     Nếu Q0.0 bật VÀ cảm biến vật liệu phát hiện THEN bật Q0.1, đếm 2 giây, tắt Q0.1
```

**Vòng quét thực tế:** Giả sử scan time = 10 ms. Khi vật liệu đi qua cảm biến, PLC phát hiện trong vòng tối đa 10 ms và bật van tưới dầu. Việc “đếm 2 giây” được thực hiện bằng bộ đếm thời gian trong chương trình, không phải chờ chương trình dừng. Nếu scan time bị đẩy lên 200 ms do chương trình phức tạp, phản ứng tưới dầu có thể chậm 200 ms — đủ để làm trượt quy trình.

## So sánh & phân biệt

| Tiêu chí | **PLC** | Máy tính PC + phần mềm điều khiển | **DCS** |
|---|---|---|---|
| Môi trường | Khắc nghiệt (nhiệt, rung, nhiễu) | Phòng mát, ít nhiễu | Nhà máy lớn, điều khiển phân tán |
| Thời gian phản hồi | Dự đoán được (ms) | Không đảm bảo (ms đến giây) | Dự đoán được, nhiều vòng PID song song |
| Ngôn ngữ | IEC 61131-3 (Ladder, ST…) | C++, Python, C# | IEC 61131-3 + cấu hình SCADA |
| Khả năng mở rộng | Một đến nhiều modules (đơn mesin/dây chuyền) | Rất linh hoạt nhưng kém cứng | Toàn nhà máy, trăm ngàn điểm I/O |
| Bảo dưỡng | Kỹ sư điện đọc được Ladder | Chuyên viên IT | Đội vận hành chuyên nghiệp |

PLC không thay DCS: PLC tối ưu cho điều khiển trực tiếp thiết bị (đơn mesin, dây chuyền), trong khi DCS tối ưu cho quy trình khổng lồ phân tán trên toàn nhà máy. Hai hệ thường kết nối: PLC điều khiển cấp đáy, DCS tập trung trực quan hóa cấp trên.

## Ứng dụng trong vault & thực tế

- **Dây chuyền lắp ráp:** PLC bật tắtrobot, van, cz đồng hồ theo trình tự; liên hệ [[Điều khiển phản hồi]] cho nguyên lý vòng quét.
- **Nhà máy công nghiệp:** PLC điều khiển động cơ, bơm, van; DCS/SCADA tập trung toàn nhà máy.
- **Robot công nghiệp:** PLC thường là bộ điều khiển cấp thấp của cánh tay robot, nhận lệnh từ điều khiển cao hơn.
- **Trong vault:** xem [[DCS]] cho hệ thống lớn, [[Điều khiển tầng (cascade control)]] cho biến nguyên, [[PID_controller]] cho thuật toán PID rời rạc chạy trên PLC.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"PLC như máy tính thông thường, chỉ cần cài phần mềm là chạy."** PLC cần phần cứng chịu môi trường, vòng quét dự đoán được và cách ly quang; máy tính PC thường sập khi gặp nhiễu điện từ công nghiệp.
- **"Quét càng nhanh càng tốt."** Quét quá nhanh tốn CPU không cần thiết; quét quá chậm gây phản ứng trễ và có thể dao động hệ thống. Phải khớp scan time với động lực học quá trình.
- **"Ladder Diagram là mã lập trình thực sự."** Ladder là biểu diễn trực quan của mạch relais số hóa; nền tảng thực sự là vòng quét và bộ nhớ ảnh đầu vào/đầu ra.
- **"PLC không cần bảo trì."** Nguồn cung cấp, relay tiếp điểm,-module I/O và lưu lượng truyền thông đều phải kiểm tra định kỳ.

Câu hỏi tự kiểm: (1) Vòng quét PLC của bạn bao nhiêu ms, có khớp với động lực học quá trình không? (2) Khi cảm biến phát hiện sự kiện, PLC phát hiện sau bao lâu tối đa? (3) Nếu chương trình treo, watchdog có đưa hệ thống về trạng thái an toàn không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Industrial Automation & Lean`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Điều khiển phản hồi]], [[DCS]], [[Điều khiển tầng (cascade control)]]

## Liên kết trong vault

- [[Điều khiển phản hồi]]
- [[DCS]]
- [[Điều khiển tầng (cascade control)]]
- [[PID_controller]]
- [[MOC - Điều khiển học và Tự động hoá]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Programmable_logic_controller>
- **Ứng dụng trong vault:** [[PID_controller]] — thuật toán PID rời rạc chạy trên PLC; [[Điều khiển phản hồi]] — nguyên lý vòng quét.
