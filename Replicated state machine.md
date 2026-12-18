---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180008"
name: "Replicated state machine"
skos:prefLabel: "Replicated state machine"
skos:altLabel:
  - "State machine replication"
  - "Sao chép máy trạng thái"
skos:definition: "Kỹ thuật sao chép một máy trạng thái tất định trên nhiều nút bằng cách thống nhất thứ tự các lệnh đầu vào, nhờ đó mọi nút áp dụng cùng chuỗi lệnh sẽ đi tới cùng trạng thái."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Máy trạng thái hữu hạn]]"
skos:narrower: []
skos:related:
  - "[[Đồng thuận phân tán]]"
  - "[[Máy trạng thái hữu hạn]]"
  - "[[Event Sourcing]]"
  - "[[Raft]]"
  - "[[Paxos]]"
dateCreated: "2026-12-17T18:00:08+07:00"
dateModified: "2026-12-18T09:12:00+07:00"
inLanguage: "vi"
keywords:
  - state-machine-replication
  - replication
  - consensus
tags:
  - state-machine-replication
  - replication
  - consensus
source: "https://en.wikipedia.org/wiki/State_machine_replication"
creativeWorkStatus: "growing"
---

# Replicated state machine

## Định nghĩa cốt lõi (Definition)

**Replicated state machine** (state machine replication — SMR) là kỹ thuật chạy nhiều bản sao của cùng một **máy trạng thái tất định** trên các nút khác nhau: tất cả bắt đầu từ cùng trạng thái đầu, nhận cùng chuỗi lệnh theo cùng thứ tự, nên đi tới cùng trạng thái và trả cùng kết quả. Phần khó nhất là các bản sao phải **thống nhất thứ tự** lệnh đầu vào dù có nút hỏng, mạng trễ hay chia cắt — việc do [[Đồng thuận phân tán]] đảm nhiệm. Tách "thống nhất thứ tự" (log) khỏi "thực thi" (áp lệnh lên trạng thái) là ý tưởng cốt lõi, có gốc từ bài *Time, Clocks, and the Ordering of Events* của Lamport (1978).

## Trực giác & ẩn dụ

Hãy tưởng tượng ba kế toán viên giữ ba cuốn sổ giống hệt nhau, cùng bắt đầu từ số dư `100`. Mỗi giao dịch không tự tính riêng mà chỉ ghi vào **cùng vị trí số thứ tự** trong nhật ký: dòng 1 là `+50`, dòng 2 là `−20`. Vì phép cộng/trừ tất định, ai đọc đúng nhật ký theo đúng thứ tự cũng ra `130`.

Ẩn dụ khớp ở điểm mấu chốt: **cùng trạng thái đầu + cùng chuỗi lệnh + hàm chuyển tất định ⇒ cùng trạng thái**. Nó chưa khớp ở ba chỗ: (1) máy thật có phần không tất định (đồng hồ, số ngẫu nhiên, thứ tự luồng) — nếu không đưa vào lệnh/log, các bản sao sẽ phân kỳ; (2) nhật ký tăng vô hạn, cần snapshot và nén log; (3) nút hỏng quay lại phải được gửi bù các dòng thiếu hoặc chép lại toàn bộ trạng thái từ bạn (state transfer).

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung |
|---|---|
| Lý thuyết | Hàm chuyển `δ(state, command) → (state', output)` tất định; bất biến: hai bản sao cùng `state₀` và cùng log ⇒ cùng trạng thái tại mọi điểm; an toàn tách khỏi tiến triển |
| Cơ chế | Log có chỉ số + giao thức đồng thuận chốt thứ tự (leader đề xuất, quorum `⌊N/2⌋+1` ghi nhận, commit rồi mới áp lên state machine); snapshot; client gửi lại lệnh kèm mã định danh chống trùng |
| Hệ thật | Multi-Paxos (nhiều hệ dùng biến thể), Raft (etcd, Consul, CockroachDB), ZAB (ZooKeeper), Paxos phân mảnh trong Google Spanner; các hệ này chịu lỗi [[Fail-stop]]/crash-recovery |
| Trong vault | Nền tảng nối [[Máy trạng thái hữu hạn]] với [[Đồng thuận phân tán]], [[Paxos]], [[Raft]]; liên hệ [[Event Sourcing]] ở tầng log; đọc [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] |

## Ví dụ dẫn chứng (worked example)

Ví dụ minh hoạ với ba replica `R1`, `R2`, `R3` đều giữ `x = 10` và cùng hàm áp lệnh. Hai client gần như đồng thời gửi `A: x := x × 2` và `B: x := x + 5`.

- Thứ tự `A` rồi `B`: `10 → 20 → 25`.
- Thứ tự `B` rồi `A`: `10 → 15 → 30`.

Nếu mỗi replica tự áp theo thứ tự nó nhận, `R1` có thể ra `25` còn `R2` ra `30` — trạng thái phân kỳ dù cùng tập lệnh. Vì vậy log phải được đồng thuận: giả sử `R1` là leader, nó ghi `A` vào vị trí `7`, `B` vào vị trí `8`, gửi cho `R2`, `R3`. Khi đa số (`R1`, `R2`) ghi nhận, hai entry được commit; cả ba replica áp `[7: A, 8: B]` và đều ra `25`.

Giả sử `R1` chết sau khi `R2`, `R3` đã ghi `7`, `8`: `R2` thắng cử làm leader kỳ hạn (term) mới, giữ nguyên log đã commit và cụm tiếp tục áp lệnh. Nếu `R1` chết trước khi đa số nhận được entry `9`, entry đó chưa commit; client gửi lại và trạng thái không bao giờ áp lệnh chưa chốt. Với cụm `N = 5`, quorum là `3` nên chịu được `2` nút crash.

## So sánh & phân biệt

| Khái niệm | Quan hệ với SMR | Khác ở đâu |
|---|---|---|
| [[Đồng thuận phân tán]] | Là cơ chế bên trong SMR | Đồng thuận chốt một giá trị hoặc một chuỗi log; SMR là kiến trúc dùng log đó để sao chép trạng thái ứng dụng |
| [[Event Sourcing]] | Cùng ý tưởng "log là nguồn sự thật", nhưng chỉ trong một hệ thống cục bộ | Event Sourcing lưu sự kiện bất biến để dựng lại trạng thái và audit; SMR còn cần nhân bản log trên nhiều nút, nên cần đồng thuận |
| Primary-backup replication | Anh em với SMR nhưng thường sao chép trạng thái hoặc lệnh từ một primary | Primary-backup không tự giải quyết split-brain và thứ tự khi primary hỏng; SMR đặt đồng thuận quyết định ai được ghi log |
| CRDT | Hướng tiếp cận "không cần đồng thuận" | CRDT yêu cầu phép cập nhật giao hoán/kết hợp; SMR chốt thứ tự cho mọi máy trạng thái tất định, kể cả phép không giao hoán như `x := x × 2` |

Hiểu lầm thường gặp: (1) "Máy trạng thái tất định nghĩa là trạng thái phải hữu hạn như FSM" — không, trạng thái có thể khổng lồ (cơ sở dữ liệu); "hữu hạn" chỉ là nguồn gốc mô hình, cốt lõi là tính tất định. (2) "Chỉ cần gửi lệnh cho mọi nút" — thiếu thứ tự thì kết quả khác nhau như ví dụ `×2`/`+5`. (3) "SMR chịu Byzantine nếu thêm chữ ký" — không, mô hình mặc định là fail-stop; muốn chịu lỗi tuỳ ý cần giao thức BFT và `3f+1` replica.

## Ứng dụng trong vault & thực tế

- Trong vault: SMR là cầu nối giữa [[Máy trạng thái hữu hạn]] và [[Đồng thuận phân tán]]; xem cùng [[Paxos]], [[Raft]], [[Event Sourcing]], [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] và [[MOC - Cơ sở dữ liệu và Hệ phân tán]].
- Thực tế: mọi hệ cần bản sao dữ liệu nhất quán dù nút chết — etcd (cấu hình Kubernetes), ZooKeeper, Consul, CSDL phân tán SQL (Spanner, CockroachDB, TiDB), dịch vụ khoá phân tán. Blockchain cũng là một replicated state machine khổng lồ với log là chuỗi khối, nhưng dùng cơ chế đồng thuận và mô hình lỗi khác (xem [[Byzantine fault tolerance]]).

## Sai lầm thường gặp & câu hỏi tự kiểm

**Sai lầm thường gặp**
- Cho rằng "replica tất định" là đủ: thứ tự lệnh mới là phần dễ sai; không có log thống nhất thì không có SMR.
- Quên yếu tố không tất định: gọi `random()`, `NOW()` hay tranh chấp luồng trực tiếp làm các replica lệch nhau — phải đưa kết quả đã chốt vào lệnh/log.
- Nghĩ SMR miễn phí về hiệu năng: mỗi lệnh cần ít nhất một vòng quorum (và thường ghi đĩa bền trước khi trả lời).

**Câu hỏi tự kiểm**
1. Vì sao `x := x × 2` rồi `x := x + 5` khác với `x := x + 5` rồi `x := x × 2`, và SMR xử lý khác biệt đó ở đâu?
2. Một cụm 5 replica theo Raft chịu được bao nhiêu lỗi crash, và vì sao cần quorum 3?
3. Event Sourcing cục bộ và replicated state machine khác nhau ở bước nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Máy trạng thái hữu hạn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Đồng thuận phân tán]], [[Máy trạng thái hữu hạn]], [[Event Sourcing]], [[Raft]], [[Paxos]]

## Liên kết trong vault

- [[Đồng thuận phân tán]]
- [[Máy trạng thái hữu hạn]]
- [[Event Sourcing]] — log sự kiện cục bộ, anh em với SMR
- [[Paxos]], [[Raft]] — hai thuật toán đồng thuận hiện thực SMR
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/State_machine_replication>
- **Bài báo nền:** L. Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System* (1978), <https://doi.org/10.1145/359545.359563>; F. B. Schneider, *Implementing Fault-Tolerant Services Using the State Machine Approach: A Tutorial* (1990), <https://doi.org/10.1145/98163.98167>
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
- **Liên kết trong vault:** [[Máy trạng thái hữu hạn]]
