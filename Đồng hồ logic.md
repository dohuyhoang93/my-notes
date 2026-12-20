---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180011"
name: "Đồng hồ logic"
skos:prefLabel: "Đồng hồ logic"
skos:altLabel:
  - "Logical clock"
  - "Lamport clock"
  - "Vector clock"
  - "Đồng hồ Lamport"
skos:definition: "Cơ chế gán nhãn thời gian cho sự kiện trong hệ phân tán sao cho nếu a happens-before b thì nhãn(a) < nhãn(b), dùng đồng hồ Lamport (một số) hoặc vector clock (một vector)."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Happens-before]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Bakery algorithm]]"
dateCreated: "2026-12-17T18:00:11+07:00"
dateModified: "2026-12-18T09:15:00+07:00"
inLanguage: "vi"
keywords:
  - logical-clock
  - vector-clock
  - lamport-clock
tags:
  - logical-clock
  - vector-clock
  - lamport-clock
source: "https://en.wikipedia.org/wiki/Lamport%27s_distributed_algorithm"
creativeWorkStatus: "growing"
---

# Đồng hồ logic

## Định nghĩa cốt lõi (Definition)

**Đồng hồ logic** là cơ chế gán số (hoặc vector) cho các sự kiện trong hệ phân tán để **tôn trọng quan hệ [[Happens-before]]**: nếu `a → b` thì nhãn của `a` nhỏ hơn nhãn của `b`. Có hai họ hay dùng: **đồng hồ Lamport** (một số nguyên, 1978) — mỗi tiến trình tăng bộ đếm khi có sự kiện, khi nhận thông điệp lấy `max(bộ đếm cục bộ, nhãn thông điệp) + 1`; và **vector clock** (Fidge, Pattern, 1988) — mỗi nút giữ một vector đếm cho tất cả các nút, cho phép **phát hiện cả quan hệ nhân quả lẫn quan hệ đồng thời**. Cả hai **không đo thời gian vật lý**; chúng mã hoá *thông tin nhân quả* để lại trong hệ.

## Trực giác & ẩn dụ

Ẩn dụ: **tem đánh số trên thư từ chuyển tiếp**. Mỗi tiến trình là một người viết thư, giữ một cuốn sổ ghi số "lần gửi gần nhất". Trước khi gửi thư, anh ta tăng số của mình và viết số lên thư. Khi nhận thư ghi số 5 trong khi sổ mình đang ở 2, anh ta biết *phải có ít nhất 5 việc đã xảy ra trước chuyện này* nên nâng sổ mình lên 6 (lớn hơn cả 5) trước khi làm việc tiếp. Ở bản **vector**, anh ta không giữ một số mà giữ **bảng điểm từng người**; khi nhận thư, anh ta lấy điểm cao nhất theo từng cột — như cộng dồn "tôi biết anh biết ai đã làm gì".

Ẩn dụ khớp ở chỗ: số trên thư **tăng khi đi xuôi chuỗi nhân quả**, và không hề dùng đồng hồ báo thức. Chỗ **chưa khớp**: với đồng hồ Lamport, số nhỏ hơn **không có nghĩa là xảy ra trước** — thư của người A số 3 và thư của người B số 4 có thể hoàn toàn độc lập; ẩn dụ dễ khiến ta tưởng "số nhỏ hơn là sớm hơn". Vector clock sửa chỗ này nhưng cái giá là ẩn dụ "bảng điểm" phình to theo **số tiến trình**: mỗi thông điệp mang O(N) số, và nút mới tham gia phải biết bảng chỉ mục.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Xuống tầng dưới còn gì |
|---|---|---|
| **Lý thuyết** | [[Happens-before]] là thứ tự bộ phận trên các sự kiện | Đồng hồ là cách **hiện thực** quan hệ đó bằng dữ liệu hữu hạn |
| **Đồng hồ Lamport** | `C(e)`: tăng 1 tại sự kiện cục bộ; nhận `m` thì `C = max(C, m.C) + 1` | Bảo đảm một chiều: `a → b ⇒ C(a) < C(b)`; đủ để sắp thứ tự toàn phần bằng tie-break `(C, pid)` |
| **Vector clock (và biến thể)** | Vector `V[i]`: tăng cột mình; nhận thì lấy max từng cột rồi tăng cột mình | Đủ hai chiều: `a → b ⇔ V(a) < V(b)`; phát hiện được đồng thời. Biến thể: version vector, dotted vector, interval tree clock |
| **Hệ thống thật** | **HLC** (Hybrid Logical Clock, Kulkarni et al. 2014) trong CockroachDB; vector clock/version vector trong Dynamo, Riak, Cassandra; cursor/commit token trong [[Giao dịch phân tán]] | Kết hợp thời gian vật lý + logic để giữ thứ tự gần nhân quả, tránh phình O(N) |
| **Trong vault này** | [[Mô hình nhất quán]], [[Đồng thuận phân tán]], [[Bakery algorithm]], [[Event Sourcing]] | Là công cụ nền cho causal consistency và phát hiện xung đột ghi |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế: 3 tiến trình P1, P2, P3.)*

**Đồng hồ Lamport** — bắt đầu `C = 0` mỗi tiến trình:

| Bước | Sự kiện | Tính toán | `C` |
|---|---|---|---|
| 1 | P1 nội bộ `a1` | 0 + 1 | 1 |
| 2 | P1 **gửi** `m` (mang nhãn 1) | 1 + 1 | 2 |
| 3 | P3 nội bộ `c1` (chưa biết `m`) | 0 + 1 | 1 |
| 4 | P2 **nhận** `m` | `max(0, 1) + 1` | 2 |
| 5 | P2 **gửi** `n` (mang nhãn 2) | 2 + 1 | 3 |
| 6 | P3 **nhận** `n` | `max(1, 2) + 1` | 3 |
| 7 | P3 **gửi** `p` | 3 + 1 | 4 |
| 8 | P1 **nhận** `p` | `max(2, 4) + 1` | 5 |

Kiểm chứng: `a1 → m → n → p`, và `C` đi 1 → 2 → 3 → 4 đúng tăng. Nhưng `c1` (bước 3, `C=1`) và `a1` (bước 1, `C=1`) **không so sánh được** dù cùng số; nếu ai đó nói "cùng `C` là cùng thời điểm" thì sai.

**Vector clock** — mỗi vector `(P1,P2,P3)`, khởi đầu `(0,0,0)`:

- `a1`: P1 tăng cột 1 → `(1,0,0)`; `m` gửi: `(2,0,0)`, mang theo `(2,0,0)`.
- `c1` tại P3: `(0,0,1)`.
- P2 nhận `m`: lấy max từng cột `max((0,0,0),(2,0,0)) = (2,0,0)`, tăng cột 2 → `(2,2,0)`.
- `n` gửi (mang `(2,2,0)`): P2 tăng cột 2 → `(2,3,0)`.
- P3 nhận `n`: `max((0,0,1),(2,3,0)) = (2,3,0)`, tăng cột 3 → `(2,3,2)`; `p` gửi → `(2,3,3)`.
- P1 nhận `p`: `max((2,0,0),(2,3,3)) = (2,3,3)`, tăng cột 1 → `(3,3,3)`.

So sánh: `c1=(0,0,1)` và `a1=(1,0,0)` — cột 1: 0 < 1 nhưng cột 3: 1 > 0 ⇒ **không so sánh được** ⇒ đồng thời. Ngược lại `(2,0,0) < (2,2,0)` từng cột (nhỏ hơn hoặc bằng, ít nhất một cột nhỏ hơn) ⇒ `m → nhận m`. Như vậy vector clock trả lời được câu hỏi mà Lamport clock bất lực: **"hai sự kiện này thực sự nhân quả hay đồng thời?"**

## So sánh & phân biệt

| Tiêu chí | **Đồng hồ Lamport** | **Vector clock** | **Đồng hồ vật lý (NTP/PTP)** |
|---|---|---|---|
| Kích thước | Một số nguyên | Vector N chiều | Một số thời gian |
| Bảo đảm | `a → b ⇒ C(a) < C(b)` (một chiều) | `a → b ⇔ V(a) < V(b)` (hai chiều) | Không bảo đảm nhân quả; có thể lệch |
| Phát hiện đồng thời? | **Không** | **Có** (vector không so sánh được) | Không |
| Dùng khi nào | Cần thứ tự toàn phần đơn giản (tie-break bằng ID) | Cần phát hiện xung đột/đồng thời, causal delivery | Đo độ trễ, timeout, log timestamp |

**Hiểu lầm thường gặp:** (a) "`C(a) < C(b)` thì `a` xảy ra trước `b`" — chỉ đúng chiều `→`; số nhỏ hơn có thể chỉ là làm ít việc hơn. (b) "Đồng hồ Lamport đo thời gian" — nó chỉ đếm sự kiện và lan truyền thông tin nhân quả; không có giây phút nào. (c) "Vector clock cho thứ tự toàn phần" — không, nó vẫn là **bộ phận**; so sánh vector không so sánh được là đồng thời. (d) "Cùng `C` nghĩa là cùng lúc" — không; bằng nhau chỉ có nghĩa *không thể* có `a → b` (vì nếu có thì phải nhỏ hơn).

## Ứng dụng trong vault & thực tế

- **Phát hiện xung đột ghi:** trong hệ [[NoSQL]] kiểu Dynamo, mỗi phiên bản dữ liệu mang vector clock; nếu hai bản ghi đồng thời, hệ có thể báo xung đột thay vì âm thầm ghi đè (tránh bẫy last-write-wins). Liên hệ [[Mô hình nhất quán]] (causal/eventual) và [[Lý thuyết CAP]].
- **CRDT & Event Sourcing:** vector/dotted version làm nền cho bộ đếm, tập hợp nhân quả có thể gộp không cần đồng thuận; [[Event Sourcing]] lưu chuỗi sự kiện có nhãn logic. Xem [[Replicated state machine]].
- **Đồng thuận & loại trừ tương hỗ:** [[Bakery algorithm]] dùng bộ số thứ tự cục bộ + ID để sắp thứ tự (cùng tinh thần không cần đồng hồ vật lý); [[Đồng thuận phân tán]] dùng term/ballot tăng đơn điệu thay cho thời gian. Nền lịch sử: [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]].
- **Hạ tầng thực:** CockroachDB dùng HLC (kết hợp vật lý + logic); trace phân tán (OpenTelemetry) dùng quan hệ cha–con/trace context — một dạng đồng hồ logic nhẹ; [[TLA+ (kiểm chứng mô hình)]] mô hình hoá đồng hồ để kiểm chứng bất biến nhân quả.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1:** Dùng đồng hồ Lamport để suy ra "xảy ra trước" theo chiều ngược — sai; cần vector clock nếu cần hai chiều.
- **Lỗi 2:** Quên rằng khi nhận thông điệp phải tăng sau khi lấy max — nếu không, `C(nhận)` có thể bằng `C(gửi)`, phá safety `C(a) < C(b)`.
- **Lỗi 3:** Cho rằng vector clock phát hiện được mọi "xung đột nghiệp vụ" — nó chỉ nói quan hệ nhân quả; hai ghi đồng thời không nhân quả vẫn có thể **tương thích** và gộp được.
- **Hỏi:** Vì sao đồng hồ Lamport không phân biệt được đồng thời với "xảy ra muộn hơn nhưng chậm hơn"? Vector clock tốn bao nhiêu bộ nhớ cho N nút? Trong ví dụ trên, nếu P1 chưa từng nhận `p`, P1 có biết `n` đã được gửi không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Happens-before]], [[Đồng thuận phân tán]], [[Bakery algorithm]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Happens-before]]
- [[Đồng thuận phân tán]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Lamport%27s_distributed_algorithm>
- **Bài báo gốc:** L. Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System* (CACM 1978); C. Fidge / F. Pattern, *Vector clocks* (1988); S. Kulkarni et al., *Hybrid Logical Clocks* (2014).
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Happens-before]]
