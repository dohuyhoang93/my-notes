---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180004"
name: "Paxos"
skos:prefLabel: "Paxos"
skos:altLabel:
  - "The Part-Time Parliament"
skos:definition: "Họ giao thức đồng thuận của Leslie Lamport (1998) đưa các acceptor về một giá trị thống nhất qua hai pha prepare/accept với đa số (quorum), chịu được lỗi fail-stop và mất thông điệp."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Đồng thuận phân tán]]"
skos:narrower: []
skos:related:
  - "[[Raft]]"
  - "[[Replicated state machine]]"
  - "[[FLP impossibility]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:04+07:00"
dateModified: "2026-12-18T09:10:00+07:00"
inLanguage: "vi"
keywords:
  - paxos
  - consensus
  - quorum
  - distributed-systems
tags:
  - paxos
  - consensus
  - quorum
  - distributed-systems
source: "https://en.wikipedia.org/wiki/Paxos_(computer_science)"
creativeWorkStatus: "growing"
---

# Paxos

## Định nghĩa cốt lõi (Definition)

**Paxos** là họ giao thức đồng thuận của Leslie Lamport công bố năm 1998 (*The Part-Time Parliament*): các nút **acceptor** cùng chốt (chosen) đúng **một** giá trị dù có nút hỏng kiểu fail-stop và thông điệp trễ/mất. Hai pha là **prepare** (xin lời hứa từ đa số) và **accept** (đa số nhận giá trị). Điểm khéo nằm ở **luật kế nhiệm**: người đề xuất sau phải nhặt lại giá trị mà người trước có thể đã chốt. Nhờ vậy Paxos bảo đảm **an toàn tuyệt đối** — không bao giờ hai nút chốt hai giá trị — còn **tiến triển** chỉ có khi mạng đủ ổn định và có leader làm việc (vì [[FLP impossibility]]).

## Trực giác & ẩn dụ

Hãy hình dung hội đồng 3 ủy viên (A, B, C), quyết định cần **ít nhất 2 phiếu**, giống một **nghị viện ghi biên bản**: mỗi đề xuất mang **số hiệu tăng dần** như số kỳ họp. Khi được hỏi về kỳ họp `n`, ủy viên hứa *không bỏ phiếu cho kỳ nhỏ hơn n*, đồng thời **báo lại kỳ lớn nhất mình từng bỏ phiếu** cùng nội dung. Người đề xuất phải nhặt nội dung đã có phiếu cao nhất đó rồi mới xin đủ 2 phiếu.

Ẩn dụ khớp ở chỗ: (1) **mọi đa số trong 3 người đều giao nhau ít nhất 1 người**, nên người đề xuất mới kiểu gì cũng gặp lại biên bản cũ; (2) số hiệu dùng để **đè** đề xuất cũ, không để đo thời gian. Chỗ **chưa khớp**: Paxos không có "kỳ họp xong là hết" — nó chạy lặp cho từng vị trí log; và ẩn dụ không cho thấy **tính tiến triển**: hai đề xuất số hiệu đua nhau có thể đẩy nhau chết vòng.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Đi xuống tầng dưới bắt gì |
|---|---|---|
| **Lý thuyết nền** | [[Đồng thuận phân tán]] trong mô hình [[Fail-stop]] | [[FLP impossibility]]: bất đồng bộ không thể vừa an toàn vừa tiến triển |
| **Giao thức** | Hai pha, số hiệu đề xuất, quorum; bất biến: hai giá trị được chốt phải bằng nhau | An toàn nhờ quorum giao nhau + luật nhặt giá trị đã nhận |
| **Biến thể dùng được** | **Multi-Paxos**: bầu leader một lần, bỏ pha 1 cho chuỗi vị trí log; leader hỏng mới bầu lại | Đánh đổi bằng vai trò leader để có liveness thực tế |
| **Hệ thống thật** | Chubby (Google), Spanner; etcd dùng [[Raft]] cùng họ ý tưởng | Log + heartbeat + timeout |
| **Trong vault này** | [[Replicated state machine]], [[TLA+ (kiểm chứng mô hình)]] | Nguồn chính: [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, 3 acceptor A, B, C, quorum = 2.)*

1. Ban đầu A, B, C chưa nhận gì. Proposer P1 gửi `Prepare(n=1)` đến cả ba.
2. A và B trả `Promise(1, trống)`; C phản hồi muộn (bị trễ), chưa cần.
3. P1 có 2 lời hứa, gửi `Accept(1, "X")`. A và B nhận → **"X" đã được chốt** (2/3 accept).
4. P2 tại số hiệu 2 (chưa biết P1 thành công) gửi `Prepare(2)` đến cả ba.
5. A và B trả `Promise(2, đã nhận (1,"X"))`; C trả `Promise(2, trống)`.
6. P2 **không được** đề xuất "Y": nó phải lấy giá trị của lần accept cao nhất trong phản hồi — "X" tại số hiệu 1 — và gửi `Accept(2, "X")`.
7. Nếu P2 chỉ chờ C và một nút bất kỳ: tập quorum luôn giao tập quorum cũ (A,B) ít nhất một nút, nên P2 kiểu gì cũng thấy "X".

Thử thay "Y" vào bước 6: muốn vậy phải có một quorum prepare của P2 không giao quorum đã accept "X"; với 3 nút điều đó bất khả thi vì 2 + 2 > 3. Tổng quát: N nút cần quorum lớn hơn N/2 (5 nút cần 3 phiếu, 7 nút cần 4).

## So sánh & phân biệt

| Tiêu chí | **Paxos** | **[[Raft]]** | **[[Byzantine fault tolerance]]** |
|---|---|---|---|
| Mô hình lỗi | Fail-stop | Fail-stop | Lỗi tuỳ ý (nói dối, giả mạo) |
| Vai trò | Proposer / Acceptor / Learner | Leader / Follower / Candidate, term | Nhiều pha bầu chọn |
| Luật chính | Nhặt lại giá trị đã nhận qua prepare | Đồng nhất log, term, commit index | N ≥ 3f+1 (không chữ ký) |
| Khi nào dùng | Đồng thuận một giá trị; nền của log replication | Cần chuỗi log dễ hiểu, dễ hiện thực | Khi nút có thể hành xử xấu |

**Hiểu lầm thường gặp:** (a) "Paxos chỉ cần một pha" — chỉ Multi-Paxos với leader ổn định mới gần như vậy; mỗi leader hỏng lại trả phí prepare. (b) "Paxos chọn theo đa số phiếu" — không phải *bình chọn* mà là **cam kết nhặt lại**: thiểu số đã accept vẫn có thể quyết định giá trị được bảo toàn. (c) "Paxos chịu được Byzantine" — không, nó giả định nút hỏng chỉ im lặng.

## Ứng dụng trong vault & thực tế

- **Sao chép máy trạng thái:** Paxos chốt *thứ tự lệnh* cho [[Replicated state machine]] — mọi nút áp cùng log thì ra cùng trạng thái; liên hệ [[Máy trạng thái hữu hạn]] và [[Event Sourcing]].
- **CSDL phân tán:** dùng Paxos/Raft cho [[Giao dịch phân tán]] để tránh điểm chết của 2PC; xem [[Cơ sở dữ liệu quan hệ]] và [[Mô hình nhất quán]].
- **Khoá và cấu hình:** Chubby/ZooKeeper hiện thực ý tưởng này ở tầng hạ tầng; hiểu nó giúp đọc [[Lý thuyết CAP|CAP]] và chọn [[Mô hình nhất quán]] đúng.
- **Kiểm chứng:** [[TLA+ (kiểm chứng mô hình)]] thường dùng đặc tả giao thức đồng thuận; [[Chứng minh phân cấp]] là cách Lamport trình bày chứng minh.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1:** Nhầm "accept" với "chosen" — một acceptor nhận giá trị không có nghĩa giá trị đã chốt; cần đủ quorum.
- **Lỗi 2:** Cho rằng số hiệu đề xuất phải khớp thời gian thực — Paxos không dùng đồng hồ, chỉ dùng quan hệ lớn–nhỏ.
- **Lỗi 3:** Nghĩ leader chỉ là chuyện hiệu năng — không có leader ổn định, các proposer đẩy nhau vô hạn dù an toàn vẫn giữ.
- **Hỏi:** Vì sao hai quorum bất kỳ phải giao nhau? Nếu bỏ luật nhặt giá trị ở prepare, cho một phản ví dụ 3 nút.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Đồng thuận phân tán]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Raft]], [[Replicated state machine]], [[FLP impossibility]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Đồng thuận phân tán]]
- [[Replicated state machine]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Paxos_(computer_science)>
- **Bài báo gốc:** L. Lamport, *The Part-Time Parliament* (1998).
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
