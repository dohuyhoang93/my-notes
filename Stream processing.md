---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180017"
name: "Stream processing"
skos:prefLabel: "Stream processing"
skos:altLabel:
  - "Xử lý luồng"
  - "Streaming"
skos:definition: "Xử lý liên tục các luồng sự kiện không có điểm kết thúc, tính kết quả theo cửa sổ thời gian (window) và phát kết quả khi dữ liệu đến, thay vì chờ nạp lô."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Column store]]"
  - "[[Lakehouse]]"
  - "[[Mô hình nhất quán]]"
dateCreated: "2026-12-17T18:00:17+07:00"
dateModified: "2026-12-19T08:31:00+07:00"
inLanguage: "vi"
keywords:
  - stream-processing
  - event-stream
  - windowing
  - real-time
tags:
  - stream-processing
  - event-stream
  - windowing
  - real-time
source: "https://en.wikipedia.org/wiki/Stream_processing"
creativeWorkStatus: "growing"
---

# Stream processing

## Định nghĩa cốt lõi (Definition)

**Stream processing** là xử lý liên tục các **luồng sự kiện không có điểm kết thúc**: thay vì chờ gom một lô dữ liệu rồi tính, hệ thống duy trì **trạng thái theo khoá**, cập nhật khi sự kiện đến, và phát kết quả theo cửa sổ thời gian hoặc theo điều kiện. Nó trả lời câu hỏi "điều gì đang xảy ra *bây giờ*" với độ trễ thấp, trong khi batch trả lời "điều gì đã xảy ra trong kỳ vừa rồi".

Ba khái niệm làm nên bản chất: **event time** (lúc sự kiện xảy ra) khác **processing time** (lúc hệ thống nhận được); **window** (tumbling, sliding, session) quyết định nhóm sự kiện theo thời gian nào; và **watermark** là mốc hệ thống tuyên bố "đã xem gần hết dữ liệu tới thời điểm này", dùng để đóng cửa sổ mà vẫn xử lý được dữ liệu đến muộn. Muốn kết quả đúng khi lỗi, cần thêm **checkpoint trạng thái** và **sink idempotent hoặc giao dịch** — bản chất "exactly-once" là vấn đề phối hợp trạng thái và đầu ra, không phải khẩu hiệu.

## Trực giác & ẩn dụ

Hãy nghĩ tới **người ghi điểm trận đấu trực tiếp** thay vì tổng hợp báo cáo cuối mùa. Mỗi pha bóng là một sự kiện; bảng điểm là trạng thái được cập nhật ngay. Batch giống đợi hết mùa rồi ngồi cộng sổ.

Nhưng trực tiếp có vấn đề **đồng hồ không đồng nhất**: pha bóng ghi 12:00:01, camera gửi chậm tới 12:00:05 mới đến. Nếu bảng điểm đã "chốt hiệp 1" theo giờ máy, bàn thắng đến muộn bị bỏ sót. Watermark giống quy tắc của trọng tài: *"chờ tối đa X giây cho dữ liệu chậm, sau đó chốt; bàn đến quá muộn thì xử lý bằng cơ chế riêng"* — không có cách nào vừa chốt ngay vừa không bao giờ sót dữ liệu muộn vô hạn.

Ẩn dụ lệch ở chỗ: trong hệ thật, trạng thái nằm trên nhiều máy, sự kiện có thể lặp, và kết quả phát ra ngoài cũng phải được cam kết cùng với trạng thái — nếu không, crash sẽ làm bảng điểm và sổ ghi chép lệch nhau.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Luồng vô hạn, hàm gập trạng thái theo thứ tự sự kiện; cửa sổ như phép nhóm trên trục thời gian | "Kết quả là hàm của gì: toàn bộ lịch sử hay trạng thái tích luỹ?" |
| **Thời gian & cửa sổ** | Event time vs processing time; tumbling/sliding/session; watermark, allowed lateness | "Sự kiện đến muộn được nhận hay loại, và kết quả có sửa lại không?" |
| **Trạng thái & lỗi** | Keyed state, checkpoint, replay từ offset, sink idempotent/2PC | "Crash sau khi phát kết quả thì trạng thái và output có lệch không?" |
| **Hệ thống** | Kafka/Kinesis + Flink/Spark Streaming; tổng hợp cảm biến, giám sát, phát hiện gian lận | "Độ trễ đầu-cuối, throughput, backpressure?" |
| **Trong vault này** | Related: [[Event Sourcing]], [[Mô hình nhất quán]], [[Column store]], [[Lakehouse]] | Xem [[MOC - Cơ sở dữ liệu và Hệ phân tán]] |

## Giải trừu tượng: từ "luồng" xuống hàm gập, cửa sổ và phép toán trạng thái

**Tầng mô hình toán.** Một luồng là chuỗi `(e_0, e_1, …)` có thể vô hạn. Toán tử có trạng thái là:

```
S_{t+1} = δ(S_t, e_t)
out_t   = π(S_t)        khi cần phát kết quả
```

Đây chính là cùng cấu trúc fold với [[Event Sourcing]], nhưng `S_t` thường là **trạng thái theo khoá** (`S_t[key]`), và `π` được kích hoạt theo cửa sổ hoặc trigger. Tính đúng đắn khi replay cũng yêu cầu `δ` xác định và offset được lưu cùng checkpoint.

**Tầng phép gán cửa sổ.** Cửa sổ tumbling độ rộng `H`: sự kiện có event time `ts` thuộc cửa sổ `[⌊ts/H⌋·H, ⌊ts/H⌋·H + H)`. Sliding với bước `s`: một sự kiện thuộc **nhiều** cửa sổ chồng nhau `H/s` cái — nên chi phí trạng thái tăng tương ứng. Session window gom theo khoảng im lặng `gap`: mở phiên khi có sự kiện, đóng khi quá `gap` không có sự kiện mới.

**Tầng tổng hợp.** Vì không thể giữ toàn bộ luồng, hàm tổng hợp phải **cập nhật dần**. Phép cộng/min/max/count có tính kết hợp và giao hoán: `δ(S, e) = S ⊕ e` nên chỉ cần giữ giá trị tích luỹ. Trung bình **không** cập nhật được từ một giá trị trung bình cũ: phải giữ cặp `(sum, count)` rồi `avg = sum/count`. Đây là điểm toán học quyết định thiết kế trạng thái: giữ **cấu trúc đủ để gập**, không phải giữ kết quả cuối.

**Tầng watermark.** Watermark `W` là ước lượng "mọi sự kiện có `ts < W` coi như đã tới". Cách phổ biến: `W = max_ts_đã_thấy − Δ`, với `Δ` là độ trễ cho phép. Cửa sổ kết thúc tại `T_end` được phát khi `W ≥ T_end`. Sự kiện có `ts < W` là **late event**: có thể bị loại, ghi side output, hoặc cập nhật lại kết quả (retraction/upsert). Không tồn tại lựa chọn "không bao giờ sai và phát ngay": chốt sớm thì có thể thiếu, chờ lâu thì tăng độ trễ — `Δ` là tham số đánh đổi phải đo từ dữ liệu thật.

**Tầng exactly-once.** Khi crash, hệ phải đồng bộ ba thứ: **offset đã đọc**, **trạng thái**, **kết quả đã phát**. Checkpoint ghi `(offset, S)` xuống lưu trữ bền; khi phục hồi, replay từ offset đó. Nếu sink ghi lại kết quả đã phát trước crash, có thể bị **duplicate output**. Cách đóng vòng:

- **Sink idempotent:** ghi theo khoá `(window, key)` nên ghi lại cùng giá trị không đổi kết quả.
- **Giao dịch/2PC:** output được commit cùng checkpoint.
- **At-least-once + dedup ở đầu đọc:** đúng tinh thần [[Event Sourcing]].

Vì vậy "exactly-once" thực chất là *at-least-once processing + cơ chế làm cho hiệu ứng chỉ xuất hiện một lần*.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, cửa sổ tumbling 1 phút, `Δ = 5 giây`.)* Cảm biến một máy gửi nhiệt độ:

| Sự kiện | Event time | Hệ nhận lúc |
|---|---|---|
| e1 | 12:00:02 | 12:00:02 |
| e2 | 12:00:20 | 12:00:21 |
| e3 | 12:00:45 | 12:00:46 |
| e4 (muộn) | 12:00:10 | 12:01:20 |

1. **Gán cửa sổ:** cả e1, e2, e3, e4 đều thuộc `[12:00, 12:01)` vì event time nằm trong phút đó.
2. **Trạng thái tích luỹ cho trung bình:** giữ `(sum, count)`. Sau e1: `(80, 1)`; sau e2: `(160, 2)`; sau e3: `(240, 3)`.
3. **Watermark:** sau e3, `max_ts = 12:00:45`, `W = 12:00:40` — chưa tới `12:01` nên cửa sổ chưa phát. Khi một sự kiện khác ở `12:01:10` tới, `W = 12:01:05 ≥ 12:01`: phát `avg = 240/3 = 80`.
4. **e4 đến lúc 12:01:20:** `ts = 12:00:10 < W` nên là late event. Nếu cấu hình cho phép sửa, trạng thái thành `(320, 4)` và phát lại `avg = 80` (trùng số trong ví dụ này, nhưng `(sum, count)` đã đổi); nếu không, e4 đi side output để người vận hành xử lý.
5. **Crash ngay sau khi phát:** checkpoint `(offset, sum, count)` cho phép replay; sink ghi theo khoá `(sensor, 12:00)` nên kết quả ghi lại là idempotent, không tạo hai bản ghi mâu thuẫn.

Ví dụ cũng cho thấy vì sao giữ `(sum, count)` thay vì `avg`: khi e4 được nhận, chỉ cần cộng thêm; nếu chỉ giữ `avg`, không có cách nào sửa đúng mà không biết `count` cũ.

## So sánh & phân biệt

| Tiêu chí | **Stream processing** | Micro-batch | Batch |
|---|---|---|---|
| Đơn vị xử lý | Từng sự kiện/nhóm nhỏ | Lô nhỏ theo giây | Lô lớn theo kỳ |
| Độ trễ | Thấp nhất | Trung bình | Cao |
| Trạng thái/cửa sổ | Tự nhiên, tinh vi | Có, ít mềm hơn | Thường theo kỳ cố định |
| Độ phức tạp vận hành | Cao (watermark, checkpoint, late data) | Vừa | Thấp hơn |
| Phù hợp | Cảnh báo tức thời, fraud, giám sát | Dashboard gần thực | Báo cáo định kỳ, backfill |

Stream processing khác **message queue**: queue vận chuyển và giữ sự kiện, còn stream processing tính toán trạng thái trên đó. Và nó khác [[Event Sourcing]]: event sourcing là quyết định log là nguồn sự thật của *một* hệ, còn stream processing là cách tính liên tục trên luồng — hai bên thường gặp nhau qua offset/replay nhưng không đồng nhất.

## Ứng dụng trong vault & thực tế

- **Nhà máy:** cửa sổ 1 phút cho nhiệt độ/rung; liên hệ [[Cảm biến – cơ cấu chấp hành]], [[SCADA và HMI]] (cảnh báo), [[OEE]] (tổng hợp downtime theo ca).
- **Phát hiện bất thường:** đếm lỗi theo khoá trong cửa sổ trượt; late event phải có chính sách rõ để không làm sai cảnh báo.
- **Đưa vào kho phân tích:** kết quả cửa sổ được ghi theo lô vào [[Column store]]/[[Lakehouse]]; đây là điểm nối streaming–batch.
- **Đồng bộ với mô hình nhất quán:** [[Mô hình nhất quán]] — kết quả cuối cùng đúng không đồng nghĩa người đọc thấy cùng thứ tự ở mọi nơi.
- **Trong vault:** [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Dùng processing time cho nhanh."** Kết quả sẽ sai khi dữ liệu đến trễ hoặc replay; event time mới phản ánh thứ tự nghiệp vụ.
- **"Watermark càng nhỏ càng tốt."** Nhỏ thì phát sớm nhưng loại nhiều late event; phải đo phân phối độ trễ thật.
- **"Giữ kết quả tổng hợp cuối là đủ."** Trung bình, percentile cần cấu trúc trạng thái riêng (`(sum,count)`, sketch), không sửa được từ một số trung bình.
- **"Exactly-once là mặc định."** Cần checkpoint + sink phù hợp; nếu không, duplicate output vẫn xảy ra dù state đúng.
- **"Sliding giống tumbling, chỉ mượt hơn."** Một sự kiện thuộc nhiều cửa sổ nên trạng thái và chi phí nhân lên.

Câu hỏi tự kiểm: (1) Cửa sổ của bạn gán sự kiện theo event time hay processing time? (2) `Δ` của watermark được chọn từ dữ liệu nào? (3) Nếu crash sau khi phát, output có bị duplicate không và dedup ở đâu?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Column store]], [[Lakehouse]], [[Mô hình nhất quán]]

## Liên kết trong vault

- [[Event Sourcing]]
- [[Mô hình nhất quán]]
- [[Column store]]
- [[Lakehouse]]
- [[Cảm biến – cơ cấu chấp hành]]
- [[SCADA và HMI]]
- [[OEE]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Stream_processing>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
