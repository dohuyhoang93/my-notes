---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180003"
name: "Mô hình nhất quán"
skos:prefLabel: "Mô hình nhất quán"
skos:altLabel:
  - "Consistency model"
  - "Consistency models"
  - "Mô hình nhất quán dữ liệu"
skos:definition: "Tập quy tắc xác định giá trị mà một thao tác đọc được khi có nhiều bản sao và thao tác đồng thời — từ linearizability (mạnh nhất) qua sequential, causal, tới eventual consistency (yếu nhất)."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Lý thuyết CAP]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Giao dịch phân tán]]"
  - "[[ACID]]"
dateCreated: "2026-12-17T18:00:03+07:00"
dateModified: "2026-12-19T08:21:00+07:00"
inLanguage: "vi"
keywords:
  - consistency-model
  - linearizability
  - eventual-consistency
  - causal
tags:
  - consistency-model
  - linearizability
  - eventual-consistency
  - causal
source: "https://en.wikipedia.org/wiki/Consistency_model"
creativeWorkStatus: "growing"
---

# Mô hình nhất quán

## Định nghĩa cốt lõi (Definition)

**Mô hình nhất quán** là tập quy tắc xác định **giá trị nào một thao tác đọc được phép trả về** khi dữ liệu có nhiều bản sao và nhiều thao tác diễn ra đồng thời. Nó là *hợp đồng giữa hệ thống và người dùng*: hệ thống hứa các lịch thực thi sẽ thoả quy tắc nào, người dùng dựa vào đó để suy luận.

Thang phổ biến từ mạnh tới yếu:

- **Linearizability:** mọi thao tác trông như xảy ra **tức thời tại một điểm** giữa lúc gọi và lúc trả về, và thứ tự đó tôn trọng thời gian thực. Đọc luôn thấy ghi mới nhất đã hoàn tất.
- **Sequential consistency:** có một thứ tự tuần tự của mọi thao tác tôn trọng **thứ tự chương trình của từng tiến trình**, nhưng không bắt buộc khớp thời gian thực.
- **Causal consistency:** chỉ các thao tác có quan hệ nhân quả ([[Happens-before]]) bắt buộc được thấy cùng thứ tự; thao tác độc lập có thể được quan sát khác thứ tự.
- **Eventual consistency:** nếu ngừng ghi, mọi bản sao **cuối cùng** hội tụ — không hứa khi nào, và trước đó đọc có thể trả giá trị cũ.

Đừng nhầm chữ "consistency" ở đây với chữ C trong [[ACID]] (bất biến nghiệp vụ) hoặc với C trong [[Lý thuyết CAP]] (thường chỉ linearizability). Cùng một từ, ba tầng nghĩa khác nhau.

## Trực giác & ẩn dụ

Hãy nghĩ tới **bảng tin chung của một công ty có nhiều chi nhánh**. Linearizability giống hệ thống có **một bảng duy nhất với người ghi trực tiếp**: ai nhìn sau khi thông báo được dán đều thấy thông báo mới nhất; không ai thấy lại thông báo cũ sau khi đã thấy cái mới. Eventual consistency giống **fax tới từng chi nhánh**: chi nhánh A sửa bảng, chi nhánh B vẫn đọc bản cũ vài giờ; khi ngừng fax, mọi bảng sẽ giống nhau.

Causal consistency giống quy tắc **"thư trả lời phải đi sau thư hỏi"**: hai chi nhánh có thể nhận hai thư độc lập theo thứ tự khác nhau, nhưng không ai được đọc câu trả lời trước câu hỏi. Sequential consistency giống yêu cầu **in lại một cuốn nhật ký chung** mà mỗi người thấy các dòng của mình đúng thứ tự, còn giờ ghi trên đồng hồ không quan trọng.

Ẩn dụ lệch ở chỗ: trong hệ thật, "nhìn thấy" là thao tác đọc có thời điểm gọi và trả về, và các bản sao có thể hội tụ theo cách phức tạp hơn fax. Nhưng nó nắm đúng ý chính: **mô hình càng yếu, người lập trình càng phải tự lo thứ tự và dữ liệu cũ**.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Lịch thao tác (history), thứ tự thời gian thực, thứ tự chương trình, happens-before | "Lịch này có được phép theo mô hình đã chọn không?" |
| **Mô hình** | Linearizable, sequential, causal, session guarantees, eventual | "Đọc có thể trả giá trị nào, sau ghi nào?" |
| **Cơ chế** | Đồng thuận/leader, quorum, vector clock/dependency, anti-entropy, read repair | "Thứ tự và độ mới được bảo đảm bằng cơ chế nào?" |
| **Đánh đổi hệ thống** | Độ trễ, throughput, sẵn sàng khi phân mảnh; [[Lý thuyết CAP]] và PACELC | "Khi mạng lỗi, hệ chọn từ chối hay trả dữ liệu cũ?" |
| **Trong vault này** | Broader: [[Cơ sở dữ liệu quan hệ]]; related: [[Đồng thuận phân tán]], [[ACID]], [[Giao dịch phân tán]] | Xem [[MOC - Cơ sở dữ liệu và Hệ phân tán]] |

## Giải trừu tượng: từ khẩu hiệu xuống lịch thao tác và quan hệ thứ tự

**Tầng mô hình toán.** Một thao tác là cặp `(invocation, response)` với thời điểm gọi và trả về; ghi ký hiệu `W(x, v)`, đọc `R(x) → v`. Thao tác `a` **đứng trước** `b` theo thời gian thực (`a <_rt b`) nếu `response(a)` xảy ra trước `invocation(b)`. Một **lịch** `H` là tập thao tác của mọi tiến trình kèm hai quan hệ đó.

Một thanh ghi `x` có **đặc tả tuần tự**: chuỗi thao tác hợp lệ nếu mỗi `R(x)` trả giá trị của `W(x)` gần nhất đứng trước nó trong chuỗi (hoặc giá trị khởi tạo nếu chưa có ghi).

- **Linearizable:** tồn tại một thứ tự toàn phần `≺` trên mọi thao tác sao cho (1) `≺` tôn trọng `<_rt`, và (2) chuỗi theo `≺` là hợp lệ theo đặc tả thanh ghi. Trực giác: mỗi thao tác có một **điểm tuyến tính hoá** nằm giữa invocation và response.
- **Sequential consistency:** như trên nhưng chỉ cần `≺` tôn trọng **thứ tự chương trình của từng tiến trình** — bỏ yêu cầu thời gian thực. Vì vậy một ghi đã hoàn tất trước khi đọc bắt đầu vẫn có thể bị xếp *sau* đọc trong chuỗi hợp lệ, miễn không vi phạm thứ tự trong từng tiến trình.
- **Causal consistency:** dùng [[Happens-before]] `→`: thứ tự chương trình + "đọc từ ghi" (`W(x,v) → R(x)→v` trên tiến trình khác) + bắc cầu. Mọi tiến trình phải quan sát các thao tác có quan hệ `→` theo cùng thứ tự; hai thao tác **concurrent** (không `a→b` cũng không `b→a`) có thể được thấy theo thứ tự khác nhau.
- **Eventual consistency:** `∀ bản sao r, r': nếu không còn ghi thì ∃ T sao cho sau T, r và r' có cùng trạng thái`. Không có ràng buộc nào trên từng lần đọc trước T.

**Hệ quả quan trọng:** linearizability kéo theo sequential consistency, sequential kéo theo causal, causal kéo theo các bảo đảm yếu hơn. Chi phí cũng đi cùng chiều: muốn thứ tự thời gian thực, hệ thường phải đồng thuận hoặc đi qua một điểm điều phối — tức trả bằng độ trễ và sẵn sàng.

**Cạm bẫy quorum.** Công thức `R + W > N` (đọc R bản sao, ghi W bản sao trên N bản) chỉ cho trực giác "hai tập giao nhau", **không tự bảo đảm linearizability**: vẫn có thể đọc bản cũ nếu ghi chưa hoàn tất trên một bản sao được chọn, hoặc nếu không có cơ chế sửa đọc/đồng bộ. Muốn bảo đảm, cần thêm giao thức — đây là lý do [[Đồng thuận phân tán]] tồn tại như một lớp riêng.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, thanh ghi x khởi tạo 0.)*

**Lịch 1:** tiến trình P1: `W(x,1)` xong lúc t=5; tiến trình P2: `R(x)` bắt đầu lúc t=6, trả về `0`.

- Linearizable? **Không**: ghi hoàn tất trước khi đọc bắt đầu nên `W(x,1) <_rt R(x)`, mọi thứ tự hợp lệ đều bắt đọc thấy 1.
- Sequential consistency? **Có thể**: xếp `R(x)→0` trước `W(x,1)` trong chuỗi; thứ tự chương trình của P1 và P2 riêng lẻ không bị vi phạm. Vậy lịch này sequential-consistent nhưng không linearizable.

**Lịch 2:** P1: `W(x,1)`; P2 đọc được 1 rồi ghi `W(y,7)`; P3 đọc `y` được 7, sau đó đọc `x` được 0.

- Causal consistency? **Không**: `W(x,1) → W(y,7)` (vì P2 đọc từ ghi đó), và `W(y,7) → R(x)` theo thứ tự chương trình P3; nên P3 phải thấy `x = 1`. Đây là vi phạm thứ tự nhân quả dù mỗi bản sao "cuối cùng" có thể hội tụ.

**Lịch 3:** P1 ghi `W(x,1)`, P2 ghi `W(x,2)` độc lập; P3 thấy `(1,2)`, P4 thấy `(2,1)`. Causal consistency **cho phép** vì hai ghi concurrent; eventual consistency chỉ yêu cầu cuối cùng cả bốn thống nhất một giá trị (ví dụ bằng luật last-write-wins hoặc CRDT). Bài học: khi mô hình yếu, ứng dụng phải quyết định luật hội tụ — không có "tự nhiên đúng".

## So sánh & phân biệt

| Mô hình | Tôn trọng thứ tự nào | Đọc có thể thấy | Chi phí/đánh đổi chính |
|---|---|---|---|
| Linearizable | Thời gian thực + đặc tả | Chỉ giá trị mới nhất theo thứ tự thật | Đồng thuận/điều phối, độ trễ cao, giảm sẵn sàng khi lỗi mạng |
| Sequential | Thứ tự chương trình | Có thể giá trị cũ hơn thời gian thực | Vẫn cần thứ tự toàn cục |
| Causal | Happens-before | Concurrent có thể khác thứ tự | Metadata nhân quả, vector clock/dependency |
| Eventual | Không ràng buộc đọc | Giá trị cũ bất kỳ trước hội tụ | Rẻ, sẵn sàng cao, ứng dụng tự xử lý xung đột |

Mô hình nhất quán khác **mức cô lập giao dịch** trong [[ACID]]: một bên nói về đọc/ghi trên bản sao và thứ tự quan sát, một bên nói về anomaly giữa các giao dịch trên một hệ. Hai trục có thể kết hợp nhưng không thay nhau.

## Ứng dụng trong vault & thực tế

- **Chọn mô hình theo nghiệp vụ:** số dư/tồn kho thường cần linearizable cho thao tác then chốt; feed mạng xã hội/bộ đếm có thể chấp nhận causal hoặc eventual.
- **Session guarantees:** read-your-writes, monotonic reads, writes-follow-reads là các bảo đảm thực dụng nằm giữa causal và eventual — hữu ích hơn tranh luận "mạnh hay yếu" chung chung.
- **Đo độ cũ:** eventual consistency nên được vận hành bằng metric độ trễ hội tụ và tỉ lệ đọc cũ, không phải khẩu hiệu "cuối cùng cũng đúng".
- **Liên hệ:** [[Lý thuyết CAP]], [[Đồng thuận phân tán]], [[Happens-before]], [[Đồng hồ logic]], [[ACID]], [[Giao dịch phân tán]], [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]].
- **Trong vault:** [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Eventual consistency nghĩa là sai tạm thời rồi tự đúng, nên không cần thiết kế."** Không có luật hội tụ rõ thì "đúng cuối cùng" cũng có thể là giá trị sai theo nghiệp vụ.
- **"R + W > N là strong consistency."** Chỉ là điều kiện giao tập; không có giao thức đi kèm thì vẫn đọc được dữ liệu cũ.
- **"Sequential consistency là như thời gian thực."** Nó chỉ giữ thứ tự chương trình; linearizability mới ràng buộc thời gian thực.
- **"Causal là đủ cho mọi ứng dụng."** Hai ghi concurrent vẫn có thể mâu thuẫn; cần chiến lược giải quyết xung đột.
- **"C trong ACID = C trong CAP."** Một bên là bất biến ứng dụng, một bên là thuộc tính đọc/ghi trên bản sao.

Câu hỏi tự kiểm: (1) Với lịch thao tác cụ thể, giá trị đọc nào được phép theo mô hình của bạn? (2) Nếu mạng tách đôi, hệ chọn trả dữ liệu cũ hay từ chối? (3) Ứng dụng cần bảo đảm nào: read-your-writes, monotonic reads, hay linearizable cho thao tác nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Lý thuyết CAP]], [[Đồng thuận phân tán]], [[Giao dịch phân tán]], [[ACID]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Đồng thuận phân tán]]
- [[Lý thuyết CAP]]
- [[Happens-before]]
- [[Đồng hồ logic]]
- [[ACID]]
- [[Giao dịch phân tán]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Consistency_model>
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
