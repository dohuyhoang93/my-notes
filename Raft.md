---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180005"
name: "Raft"
skos:prefLabel: "Raft"
skos:altLabel:
  - "Raft consensus algorithm"
skos:definition: "Thuật toán đồng thuận của Diego Ongaro và John Ousterhout (2014), chia bài toán thành bầu leader, sao chép log và bảo đảm an toàn, được thiết kế để dễ hiểu hơn Paxos."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Đồng thuận phân tán]]"
skos:narrower: []
skos:related:
  - "[[Paxos]]"
  - "[[Replicated state machine]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:05+07:00"
dateModified: "2026-12-18T09:11:00+07:00"
inLanguage: "vi"
keywords:
  - raft
  - consensus
  - leader-election
  - log-replication
tags:
  - raft
  - consensus
  - leader-election
  - log-replication
source: "https://en.wikipedia.org/wiki/Raft_(algorithm)"
creativeWorkStatus: "growing"
---

# Raft

## Định nghĩa cốt lõi (Definition)

**Raft** là thuật toán đồng thuận phân tán của Diego Ongaro và John Ousterhout công bố năm 2014, hiện thực hóa [[Replicated state machine]] qua ba mảnh: **bầu leader**, **sao chép log** và **bảo đảm an toàn**. Mỗi nút ở một trong ba vai trò — follower, candidate, leader — theo **nhiệm kỳ** (term) tăng đơn điệu. Mục tiêu không phải thuật toán mới lạ hơn [[Paxos]] mà là **dễ hiểu và dễ hiện thực đúng**: đặt leader ở trung tâm và mô tả mọi thứ như một bản nhật ký có thứ tự.

## Trực giác & ẩn dụ

Hãy tưởng tượng **nhóm ghi chép biên bản** 5 người, mỗi người một sổ tay. Luôn có **một trưởng nhóm** trong một **nhiệm kỳ**: mọi yêu cầu ghi gửi cho trưởng; trưởng đánh số dòng, ghi vào sổ mình rồi gửi sang người khác (AppendEntries). Khi **ít nhất 3/5** đã chép dòng đó, dòng được **chốt** (committed) và áp vào bảng kết quả.

Ai làm trưởng? Người không nghe tin trưởng trong **election timeout** tự ứng cử, tăng nhiệm kỳ và xin phiếu. Để tránh cả nhóm ứng cử cùng lúc, timeout được **chọn ngẫu nhiên**.

Ẩn dụ khớp ở chỗ: sổ có **số dòng và số nhiệm kỳ** để nối mạch, nguyên tắc "đa số ghi xong mới tính" khớp quorum, và timeout giải thích vì sao cần ngẫu nhiên. Chỗ **chưa khớp**: Raft ép **luật khớp mạch** (Log Matching) — chỉ nhận dòng mới khi mạch log trước khớp — và ẩn dụ giấu mất **luật bầu cử khắt khe** (chỉ nút có log "cập nhật nhất" mới được làm leader), thứ bảo đảm an toàn khi leader cũ quay lại.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Xuống tầng dưới còn gì |
|---|---|---|
| **Lý thuyết nền** | [[Đồng thuận phân tán]] trong mô hình [[Fail-stop]]; giới hạn [[FLP impossibility]] | Cần timeout/ngẫu nhiên để tiến triển |
| **Mô hình** | Mỗi nút là một [[Máy trạng thái hữu hạn]] nhận cùng chuỗi lệnh | Đồng thuận chỉ chốt *thứ tự*, không chốt trạng thái |
| **Giao thức** | Term, ba vai trò, bầu cử đa số, AppendEntries khớp log, commit index | Bất biến: hai leader khác nhiệm kỳ không chốt lệch log |
| **Công nghiệp** | etcd (Kubernetes), Consul, CockroachDB, TiKV | Snapshot, cấu hình động, membership change, batch |
| **Trong vault này** | [[Replicated state machine]], [[Mô hình nhất quán]], [[MOC - Cơ sở dữ liệu và Hệ phân tán]] | Nhánh "dễ hiểu" của đồng thuận thực dụng |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế: 5 nút A–E; quorum = 3.)*

1. **Nhiệm kỳ 1:** A được 3 phiếu → leader. Client gửi lệnh `x = 1`.
2. A ghi `[index 1, term 1, "x=1"]` rồi gửi `AppendEntries` tới B, C, D, E.
3. B và C ghi log, trả ACK. A có **3 bản sao** (A, B, C) → `commitIndex = 1`, áp dụng `x=1`, rồi báo cho follower.
4. A mất kết nối (fail-stop). D, E không nhận index 1 (log rỗng).
5. C hết election timeout → candidate nhiệm kỳ 2. Quy tắc: chỉ bỏ phiếu cho candidate có log **cập nhật ít nhất bằng** mình. C có log mạnh hơn D, E nên thắng (3 phiếu: C, D, E).
6. A quay lại với log `[term 1]`; C gửi `AppendEntries(term 2, prevIndex=1, prevTerm=1)`. A thấy mạch khớp, ghi tiếp; A **không thể** đè `x=1` đã commit.

**An toàn:** nếu nút thắng cử thiếu index 1, nó không thể lấy đủ phiếu từ nhóm có B/C vì log kém cập nhật hơn — nên chuỗi đã commit luôn có mặt ở mọi leader tương lai. Nếu hai candidate hoà phiếu 2–2, timeout ngẫu nhiên khiến một bên ứng cử lại ở term mới và thường thắng; **term tăng** buộc leader cũ từ chức.

## So sánh & phân biệt

| Tiêu chí | **Raft** | **[[Paxos]] (Multi-Paxos)** | **[[Đồng hồ logic]] / [[Happens-before]]** |
|---|---|---|---|
| Bản chất | Giao thức đồng thuận + log | Họ giao thức đồng thuận theo giá trị/lệnh | Công cụ lý thuyết thứ tự, **không** giải đồng thuận |
| Cấu trúc | Leader mạnh, term, log liên tiếp | Proposer/acceptor, số hiệu ballot | Quan hệ bộ phận giữa sự kiện |
| Tính dễ hiểu | Mục tiêu thiết kế tường minh | Chứng minh đẹp nhưng khó hiện thực đúng | Khái niệm nền, dùng trong chứng minh |
| Khi nào dùng | Cần cụm replicated log thực dụng | Cần đồng thuận 1 giá trị hoặc nền lý thuyết | Cần sắp thứ tự nhân quả, phát hiện đồng thời |

**Hiểu lầm thường gặp:** (a) "Raft khác Paxos ở thuật toán hoàn toàn" — về bản chất Raft là một biến thể dạng Multi-Paxos có leader, kỷ luật log và ràng buộc bầu cử chặt hơn. (b) "Chỉ cần đa số ghi là xong" — còn phải kiểm tra **mạch log** và **term**; một follower nhiều log nhưng term thấp vẫn phải bị ghi đè phần chưa commit. (c) "Timeout càng ngắn hệ càng nhanh" — timeout quá ngắn gây bầu cử liên miên, mất tiến triển.

## Ứng dụng trong vault & thực tế

- **Hạ tầng Kubernetes:** etcd giữ trạng thái cluster bằng Raft — nguồn lỗi thực tế khi mất đủ nút hoặc mất đồng bộ đồng hồ giữa các node.
- **CSDL phân tán:** CockroachDB dùng Raft cho từng range; kết nối với [[Giao dịch phân tán]], [[Mô hình nhất quán]] và [[Cơ sở dữ liệu quan hệ]].
- **Ghi log sự kiện:** quan hệ với [[Replicated state machine]] và [[Event Sourcing]] — Raft quyết định *thứ tự* sự kiện, event sourcing quyết định *cách* dựng lại trạng thái.
- **Lịch sử & kiểm chứng:** xem [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] về tranh luận "dễ hiểu"; [[TLA+ (kiểm chứng mô hình)]] để kiểm tra mô hình Raft (có tài liệu về lỗi từng được sửa).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1:** Nghĩ Raft bảo đảm tính đúng của *ứng dụng* — nó chỉ bảo đảm thứ tự log; máy trạng thái vẫn phải tất định.
- **Lỗi 2:** Bỏ qua luật "log up-to-date" khi bầu cử → leader yếu log có thể ghi đè dữ liệu đã commit (vi phạm safety).
- **Lỗi 3:** Quên rằng một entry committed phải được bầu leader tương lai giữ lại, dù nút đó chưa từng nhận entry.
- **Hỏi:** Vì sao quorum phải > N/2? Nếu 5 nút có 3 nút chết, hệ mất cả nhất quán lẫn sẵn sàng thế nào? Tại sao commitIndex không được tăng chỉ vì leader đã ghi log của chính mình?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Đồng thuận phân tán]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Paxos]], [[Replicated state machine]], [[Đồng thuận phân tán]]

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

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Raft_(algorithm)>
- **Bài báo gốc:** D. Ongaro, J. Ousterhout, *In Search of an Understandable Consensus Algorithm* (USENIX ATC 2014).
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
