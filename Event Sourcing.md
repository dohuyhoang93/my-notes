---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261217180033'
name: Event Sourcing
skos:prefLabel: Event Sourcing
skos:altLabel:
- Event sourcing
- Lưu trữ hướng sự kiện
skos:definition: Mẫu kiến trúc lưu mọi thay đổi trạng thái dưới dạng chuỗi sự kiện
  bất biến (append-only); trạng thái hiện tại được dựng lại bằng cách phát lại sự
  kiện, không ghi đè bản ghi.
skos:inScheme: Computer Science
skos:broader:
- '[[Máy trạng thái hữu hạn]]'
skos:narrower:
- '[[Akka Persistence]]'
- '[[CQRS]]'
- '[[Projection]]'
- '[[Snapshot]]'
skos:related:
- '[[Máy trạng thái hữu hạn]]'
- '[[Replicated state machine]]'
- '[[AI-Agent]]'
dateCreated: '2026-12-17T18:00:33+07:00'
dateModified: '2026-12-19T08:22:00+07:00'
inLanguage: vi
keywords:
- event-sourcing
- event-log
- append-only
- audit
tags:
- event-sourcing
- event-log
- append-only
- audit
source: https://en.wikipedia.org/wiki/Event_sourcing
creativeWorkStatus: growing
---



# Event Sourcing

## Định nghĩa cốt lõi (Definition)

**Event Sourcing** là mẫu kiến trúc trong đó **nguồn sự thật là một chuỗi sự kiện bất biến, chỉ thêm vào cuối (append-only)**: mỗi thay đổi trạng thái được ghi lại thành một sự kiện (`ĐãNạp 100`, `ĐãRút 30`), còn trạng thái hiện tại được **dựng lại bằng cách phát lại** chuỗi đó. Bảng trạng thái, nếu có, chỉ là **hình chiếu (projection)** phái sinh — có thể xoá và xây lại từ log.

Ba điểm làm nên bản chất: (1) sự kiện là **quá khứ đã xảy ra**, không phải mệnh lệnh cần thực hiện; (2) log **không sửa/xoá**, nên lịch sử đầy đủ để audit và "time travel"; (3) mọi trạng thái đọc được phải là **hàm của log**, nên log phải đủ thông tin và thứ tự phát lại phải xác định.

## Trực giác & ẩn dụ

Hãy nghĩ tới **sổ cái kế toán** thay vì bảng số dư viết trên bảng trắng. Bảng trắng chỉ ghi số dư hiện tại: xoá số cũ, ghi số mới — nhìn thì nhanh nhưng không ai biết vì sao ra con số đó. Sổ cái ghi từng bút toán theo thứ tự; muốn biết số dư ngày hôm qua, cộng từ đầu tới hôm qua. Muốn kiểm tra một nghiệp vụ sai, đọc lại đúng bút toán, không phải đoán từ con số cuối.

Ẩn dụ khớp ở chỗ **log là nguồn sự thật, số dư là hình chiếu**. Nó lệch ở hai điểm: kế toán có quy tắc sửa sổ bằng bút toán điều chỉnh, còn event sourcing cũng phải làm thế — *không sửa sự kiện sai, thêm sự kiện bù*; và trong hệ phần mềm, phát lại hàng triệu bút toán mỗi lần đọc là quá chậm, nên cần **snapshot** và projection được cập nhật liên tục.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | [[Máy trạng thái hữu hạn]]: trạng thái + hàm chuyển; phép gập (fold) trên chuỗi | "Trạng thái có phải hàm thuần của chuỗi sự kiện không?" |
| **Cấu trúc log** | Offset tăng, append-only, thứ tự theo partition, khoá idempotency | "Hai lần phát lại cùng log có ra cùng trạng thái không?" |
| **Cơ chế đọc/ghi** | Projection cập nhật dần, snapshot + replay đuôi, upcasting schema | "Đọc nhanh thế nào mà không phát lại toàn bộ?" |
| **Hệ phân tán** | [[Replicated state machine]]: các nút áp cùng log thì cùng trạng thái; at-least-once delivery, dedup | "Nút mới vào cụm bắt kịp bằng cách nào?" |
| **Trong vault này** | Broader: [[Máy trạng thái hữu hạn]]; related: [[Replicated state machine]], [[AI-Agent]] | Xem [[Triển khai guardrail ontology cho agent - từ slide tới code]] |

## Giải trừu tượng: từ "phát lại sự kiện" xuống hàm chuyển trạng thái và phép gập

**Tầng mô hình toán.** Một hệ event sourcing là máy trạng thái:

```
S_0        = trạng thái khởi tạo
S_{t+1}    = δ(S_t, e_t)        với e_t là sự kiện ở offset t
S_n        = fold(δ, S_0, [e_0, e_1, …, e_{n-1}])
```

`δ` là **hàm chuyển trạng thái**, và toàn bộ khái niệm đứng trên hai tính chất:

1. **Tính xác định:** `δ` phải là hàm thuần của `(S_t, e_t)` — không được phụ thuộc đồng hồ, random, hay dịch vụ ngoài. Nếu `δ` gọi API tỉ giá, hai lần replay có thể ra hai trạng thái khác nhau và log mất vai trò nguồn sự thật.
2. **Tính đầy đủ:** mọi thông tin cần cho `δ` phải nằm trong sự kiện. Nếu sự kiện chỉ ghi "đã cập nhật địa chỉ" mà không ghi địa chỉ mới, không replay được.

Một **projection** là một fold khác trên cùng log: `P_n = fold(π, P_0, log)`, có thể chọn lọc/tổng hợp khác (bảng số dư, bảng thống kê theo ngày). Vì cùng từ một log, nhiều projection độc lập có thể được xây lại song song — đây là lý do event sourcing kết hợp tự nhiên với CQRS (tách ghi/đọc).

**Tầng offset và snapshot.** Offset là số thứ tự tăng trong log (hoặc trong từng partition). Lưu snapshot `S_k` tại offset `k`, trạng thái hiện tại chỉ cần:

```
S_n = fold(δ, S_k, [e_k, …, e_{n-1}])
```

Snapshot hợp lệ khi và chỉ khi nó là kết quả của cùng `δ` trên cùng tiền tố log; khi đổi `δ` hoặc schema sự kiện, phải **upcast** sự kiện cũ về dạng mới hoặc replay toàn bộ với phiên bản tương thích. Nếu không, snapshot và log sẽ kể hai câu chuyện khác nhau.

**Tầng ghi và idempotency.** Hệ phân tán thường chỉ bảo đảm *at-least-once delivery*: cùng sự kiện có thể đến hai lần. Vì `fold(δ, S, [e, e])` nói chung khác `fold(δ, S, [e])` (nạp 100 hai lần thành +200), cần **khoá idempotency** — mỗi sự kiện một id, projection bỏ qua id đã xử lý — hoặc thiết kế `δ` idempotent theo khoá nghiệp vụ. "Exactly-once" trong thực tế hầu như là *at-least-once + dedup*.

**Tầng thứ tự.** Thứ tự toàn cục trên nhiều partition là không có sẵn; thứ tự thường chỉ được bảo đảm **trong một partition** (ví dụ theo `accountId`). Chọn khoá partition sai sẽ làm hai sự kiện của cùng một thực thể bị đọc lệch thứ tự — lỗi logic khó thấy hơn lỗi hạ tầng.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế.)* Tài khoản bắt đầu `S_0 = 0`. Log:

| Offset | Sự kiện | `δ` áp dụng |
|---:|---|---|
| 0 | `Nạp(100)` | `S = S + 100 = 100` |
| 1 | `Rút(30)` | `S = S − 30 = 70` |
| 2 | `Nạp(50)` | `S = S + 50 = 120` |

- **Replay đầy đủ:** `fold(δ, 0, log) = 120`.
- **Snapshot tại offset 2:** lưu `S_2 = 70`; khi có sự kiện mới `Nạp(50)` ở offset 2, chỉ cần `70 + 50 = 120` — không đọc lại hai sự kiện đầu.
- **Time travel tại offset 1:** trạng thái là 100, bất kể trạng thái hiện tại.
- **Sự kiện lặp:** nếu offset 2 `Nạp(50)` được giao hai lần và không dedup, kết quả thành 170 — sai. Với bảng `processed_event_ids`, lần hai bị bỏ qua, kết quả vẫn 120.
- **Sự kiện không hợp lệ:** `Rút(500)` khi `S = 70`. Máy trạng thái phải quyết định: từ chối ở tầng command (không sinh sự kiện), hoặc nếu log cho phép thì `δ` phải định nghĩa rõ hành vi (nợ, ngoại lệ). Không định nghĩa thì replay sẽ "bịa" ra trạng thái không ai kiểm chứng.

Về **sửa sai**: nếu offset 1 lẽ ra là `Rút(20)` chứ không phải 30, không sửa log; thêm `ĐiềuChỉnh(+10)` kèm tham chiếu sự kiện gốc. Lịch sử vẫn đầy đủ: `120` hiện tại và lý do điều chỉnh đều truy được.

## So sánh & phân biệt

| Tiêu chí | **Event Sourcing** | CRUD (ghi đè trạng thái) | Change Data Capture | Message queue |
|---|---|---|---|---|
| Nguồn sự thật | Log sự kiện nghiệp vụ | Bảng hiện tại | Log thay đổi của CSDL | Thường là hệ thống khác |
| Lịch sử | Đầy đủ, replay được | Mất khi ghi đè | Có, nhưng ở tầng dữ liệu | Có thể hết hạn giữ |
| Time travel | Tự nhiên | Không | Có thể, phụ thuộc giữ log | Không mặc định |
| Sửa sai | Sự kiện bù | Ghi đè mất vết | Theo bản ghi | Không áp dụng |
| Độ phức tạp | Cao: schema, projection, dedup | Thấp | Trung bình | Trung bình |

Event sourcing khác **event streaming**: stream là kênh vận chuyển sự kiện, còn event sourcing là quyết định *log là nguồn sự thật của trạng thái*. Có stream chưa chắc có event sourcing; có event sourcing thường cần stream/log bền.

## Ứng dụng trong vault & thực tế

- **Audit/tài chính:** mọi thay đổi số dư, tồn kho, trạng thái đơn đều truy vết được; sửa sai bằng sự kiện bù thay vì ghi đè.
- **Tái hiện lỗi:** replay log tới trước thời điểm lỗi để debug trên môi trường thử.
- **Agent:** [[AI-Agent]] có thể lưu chuỗi quan sát–quyết định–hành động; kết hợp [[Máy trạng thái hữu hạn]] để kiểm thứ tự hợp lệ và [[Triển khai guardrail ontology cho agent - từ slide tới code]] cho guardrail/repair.
- **Hệ phân tán:** [[Replicated state machine]] là trường hợp đặc biệt — các nút áp cùng log sẽ hội tụ cùng trạng thái; snapshot giúp nút mới bắt kịp.
- **Trong vault:** [[MOC - Cơ sở dữ liệu và Hệ phân tán]], [[MOC - AI và Bản thể học]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Log append-only nên không cần lo dữ liệu sai."** Sai vẫn nằm trong log mãi; phải có mô hình sự kiện bù và quy trình upcast khi đổi schema.
- **"Replay là thuần tuý đọc lại."** Chỉ đúng khi `δ` xác định và sự kiện đầy đủ; phụ thuộc ngoài làm replay không tái lập được.
- **"Exactly-once delivery giải quyết hết."** Thực tế cần idempotency/dedup; không có thì sự kiện lặp làm sai trạng thái.
- **"Snapshot là tuỳ chọn vô hại."** Snapshot sai phiên bản `δ` sẽ làm trạng thái sau replay khác với replay từ đầu.
- **"Dùng event sourcing cho mọi bảng."** CRUD đơn giản rẻ hơn nhiều; event sourcing trả giá bằng projection, schema, dedup và vận hành log.

Câu hỏi tự kiểm: (1) `δ` của bạn có thuần hàm không, có gọi ngoài không? (2) Sự kiện có đủ dữ kiện để replay không? (3) Nếu một sự kiện đến hai lần, trạng thái có đổi không? (4) Khi đổi schema, sự kiện cũ được đọc bằng cách nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Máy trạng thái hữu hạn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Máy trạng thái hữu hạn]], [[Replicated state machine]], [[AI-Agent]]

## Liên kết trong vault

- [[Máy trạng thái hữu hạn]]
- [[Replicated state machine]]
- [[AI-Agent]]
- [[Triển khai guardrail ontology cho agent - từ slide tới code]]
- [[ACID]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Event_sourcing>
- **Liên kết trong vault:** [[Máy trạng thái hữu hạn]]
- **Liên kết trong vault:** [[Triển khai guardrail ontology cho agent - từ slide tới code]]
