---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180010"
name: "Happens-before"
skos:prefLabel: "Happens-before"
skos:altLabel:
  - "Quan hệ happens-before"
  - "Nhân quả Lamport"
skos:definition: "Quan hệ thứ tự bộ phận do Lamport (1978) định nghĩa: sự kiện a xảy ra trước b nếu cùng tiến trình theo thứ tự, hoặc a là gửi và b là nhận cùng một thông điệp, hoặc qua bắc cầu; hai sự kiện không so sánh được là đồng thời."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Đồng hồ logic]]"
  - "[[Bakery algorithm]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:10+07:00"
dateModified: "2026-12-18T09:14:00+07:00"
inLanguage: "vi"
keywords:
  - happens-before
  - causality
  - logical-time
tags:
  - happens-before
  - causality
  - logical-time
source: "https://en.wikipedia.org/wiki/Happened-before"
creativeWorkStatus: "growing"
---

# Happens-before

## Định nghĩa cốt lõi (Definition)

**Happens-before** (ký hiệu `→`) là quan hệ do Leslie Lamport đưa vào bài *Time, Clocks, and the Ordering of Events in a Distributed System* (1978): quan hệ **thứ tự bộ phận nhỏ nhất** thỏa ba luật — (1) nếu `a` và `b` cùng một tiến trình và `a` xảy ra trước `b` theo chương trình thì `a → b`; (2) nếu `a` là sự kiện **gửi** thông điệp `m` và `b` là sự kiện **nhận** `m` thì `a → b`; (3) nếu `a → b` và `b → c` thì `a → c`. Hai sự kiện **đồng thời** (concurrent) khi không có `a → b` lẫn `b → a`. Nó trả lời câu hỏi "cái gì có thể gây ảnh hưởng lên cái gì" mà **không cần đồng hồ vật lý** — nền tảng của [[Đồng hồ logic]].

## Trực giác & ẩn dụ

Ẩn dụ: **chuỗi domino và thư từ**. Mỗi tiến trình là một hàng domino đổ theo thứ tự. Khi một mắt domino đổ và "thả" một lá thư sang tiến trình khác, mọi mắt từ mắt gửi trở về trước đều *phải* đổ trước bất kỳ mắt nào đổ sau khi lá thư được nhận. Hai mắt domino ở hai phòng khác nhau, không nối với nhau bằng bất kỳ chuỗi thư/domino nào, thì **đồng thời** — dù đồng hồ treo tường nói cái này sớm hơn cái kia.

Ẩn dụ khớp ở chỗ: "trước" ở đây là **có thể ảnh hưởng**, không phải "xảy ra sớm hơn theo giờ UTC"; và bắc cầu chính là chuỗi domino nối phòng này sang phòng kia. Chỗ **chưa khớp**: domino đổ theo một hướng vật lý, còn happens-before là quan hệ trừu tượng trên **sự kiện**; nó không khẳng định điều gì về khoảng cách thời gian, cũng không cấm hai sự kiện đồng thời lại xảy ra lệch nhau vài giây thực tế. Quan trọng hơn: nếu `a` gửi thư lúc 10:00:00 và `b` nhận lúc 10:00:05 thì `a → b`; nhưng nếu `c` ở tiến trình thứ ba xảy ra lúc 10:00:02 theo đồng hồ vật lý thì `c` vẫn có thể **đồng thời** với cả `a` và `b` theo happens-before.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Xuống dưới để lại gì |
|---|---|---|
| **Lý thuyết** | Quan hệ bắc cầu, phản xạ không, đối xứng không: một **thứ tự bộ phận** (DAG; xem [[Lý thuyết đồ thị]]) | Không phải mọi cặp sự kiện đều so sánh được |
| **Đồng hồ & tem** | [[Đồng hồ logic]]: `a → b ⇒ C(a) < C(b)`; bản đồng hồ vector: `a → b ⇔ V(a) < V(b)` | Con số thời gian là *xấp xỉ* của quan hệ nhân quả |
| **Mô hình nhất quán** | Causal consistency: mọi tiến trình thấy các sự kiện có quan hệ nhân quả theo đúng thứ tự đó; liên hệ [[Mô hình nhất quán]] | Các sự kiện đồng thời được phép thấy khác thứ tự |
| **Hệ phân tán thật** | Chứng minh đúng cho [[Bakery algorithm]] và các giao thức [[Đồng thuận phân tán]]; phát hiện xung đột trong CRDT | Thứ tự nhân quả là bất biến cần bảo toàn |
| **Trong vault này** | [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]], [[Chứng minh phân cấp]], [[TLA+ (kiểm chứng mô hình)]] | Dùng để viết bất biến và lập luận về tương tranh |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế: 3 tiến trình P1, P2, P3.)*

Sự kiện và thông điệp:

| Sự kiện | Tiến trình | Ý nghĩa | Lamport clock | Vector (P1,P2,P3) |
|---|---|---|---|---|
| a1 | P1 | bắt đầu | 1 | (1,0,0) |
| a2 | P1 | **gửi** `m` | 2 | (2,0,0) |
| a3 | P1 | bước cục bộ | 3 | (3,0,0) |
| b1 | P2 | bước cục bộ | 1 | (0,1,0) |
| b2 | P2 | **nhận** `m` | max(1,2)+1 = 3 | (2,2,0) |
| b3 | P2 | **gửi** `n` | 4 | (2,3,0) |
| c1 | P3 | bước cục bộ | 1 | (0,0,1) |
| c2 | P3 | **nhận** `n` | max(1,4)+1 = 5 | (2,3,2) |
| c3 | P3 | bước cục bộ | 6 | (2,3,3) |

**Suy ra bằng tay:**
- `a2 → b2` (gửi–nhận `m`), `b2 → b3` (cùng tiến trình), `b3 → c2` (gửi–nhận `n`), nên bắc cầu: `a1 → a2 → b2 → b3 → c2 → c3`.
- `a3` và `b2`: Lamport clock đều bằng 3 — **không** suy ra được gì từ số; vector `(3,0,0)` và `(2,2,0)`: chiều thứ nhất 3 > 2, chiều thứ hai 0 < 2 ⇒ **không so sánh được** ⇒ đồng thời.
- `a3` (clock 3) và `b3` (clock 4): `3 < 4` nhưng vector `(3,0,0)` vs `(2,3,0)` vẫn không so sánh được ⇒ **đồng thời**. Đây là lý do đồng hồ Lamport chỉ **một chiều**: `a → b` kéo theo `C(a) < C(b)`, nhưng `C(a) < C(b)` **không** kéo theo `a → b`.
- Mọi sự kiện đều so sánh được với `c2` trừ `c1`? `c1 → c2`; `a1 → c1`? Không — `(1,0,0)` và `(0,0,1)` không so sánh được, nên `c1` đồng thời với `a1, a2, a3, b1`.

**Từ bộ phận tới toàn phần:** muốn một thứ tự toàn cục, sắp theo `(clock, ID tiến trình)`. Khi đó `a3` (3, P1) đứng trước `b2` (3, P2) — một quy ước phá hoà, **không** phải khẳng định `a3` nhân quả trước `b2`. Chính tinh thần "số thứ tự + ID phá hoà" này xuất hiện trong [[Bakery algorithm]].

## So sánh & phân biệt

| Tiêu chí | **Happens-before (Lamport)** | **Đồng hồ vật lý** | **Happens-before trong mô hình bộ nhớ (Java/C++11)** |
|---|---|---|---|
| Miền áp dụng | Sự kiện trong hệ phân tán | Thời gian tuyệt đối | Thao tác bộ nhớ giữa các luồng |
| Định nghĩa | Chương trình + gửi/nhận + bắc cầu | Thời điểm đo bằng giờ | Quan hệ *synchronizes-with* (lock, volatile/atomic, thread start) + program order |
| Dùng để | Lập luận nhân quả, chứng minh an toàn | Đo độ trễ, timeout | Định nghĩa data race, tính nhìn thấy (visibility) |
| Cảnh báo | Không suy ra thứ tự thời gian thực | Không suy ra nhân quả (đồng hồ lệch) | **Khác định nghĩa** với Lamport dù trùng tên |

**Hiểu lầm thường gặp:** (a) "Happens-before là thứ tự toàn phần" — không, nó **bộ phận**; mới có đồng thời. (b) "`C(a) < C(b)` nghĩa là `a → b`" — chỉ đúng chiều ngược lại. (c) "Đồng thời nghĩa là xảy ra cùng lúc" — chỉ nghĩa là **không có quan hệ nhân quả** biết được; chúng có thể cách nhau bao lâu cũng được. (d) Lẫn happens-before của Lamport với happens-before của Java/C++.

## Ứng dụng trong vault & thực tế

- **Đồng hồ & nhân quả:** [[Đồng hồ logic]] hiện thực hóa happens-before; [[Mô hình nhất quán]] mức **causal** được định nghĩa trực tiếp bằng quan hệ này.
- **Chứng minh thuật toán:** [[Bakery algorithm]] dùng lập luận thứ tự/đồng thời để chứng minh loại trừ tương hỗ; các giao thức [[Đồng thuận phân tán]] dùng happens-before để nói "lệnh nào phải xếp trước lệnh nào".
- **Kiểm chứng hình thức:** [[TLA+ (kiểm chứng mô hình)]] mô tả thực thi như một chuỗi trạng thái và bất biến; [[Chứng minh phân cấp]] là cách trình bày các bước suy luận.
- **Đọc lịch sử ngành:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] kể lại nguồn gốc (lấy cảm hứng từ thuyết tương đối) và vì sao thứ tự nhân quả quan trọng hơn đồng hồ vật lý.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1:** Dùng đồng hồ NTP để suy ra happens-before — đồng hồ vật lý lệch nhau; chỉ dùng đồng hồ **logic**.
- **Lỗi 2:** Cho rằng hai sự kiện không có `a → b` thì chắc chắn độc lập về vật lý — chúng có thể ảnh hưởng gián tiếp qua kênh không được mô hình hoá; happens-before là quan hệ **được biết**.
- **Lỗi 3:** Nhầm bản vector clock: so sánh vector là so **từng thành phần**; `<` theo tổng hay max là sai.
- **Hỏi:** Vì sao happens-before là DAG chứ không có chu trình? Cho một cặp sự kiện cùng Lamport clock nhưng khác quan hệ nhân quả. Nếu thêm kênh thông điệp mới giữa P1 và P3, những cặp "đồng thời" nào biến mất?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Đồng hồ logic]], [[Bakery algorithm]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Đồng thuận phân tán]]
- [[Đồng hồ logic]]
- [[Mô hình nhất quán]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Happened-before>
- **Bài báo gốc:** L. Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System* (CACM, 1978).
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
