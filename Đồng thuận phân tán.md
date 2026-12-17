---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217172002"
name: "Đồng thuận phân tán"
skos:prefLabel: "Đồng thuận phân tán"
skos:altLabel:
  - "Distributed Consensus"
  - "Consensus (computer science)"
  - "Sự đồng thuận phân tán"
skos:definition: "Bài toán buộc nhiều tiến trình trong một hệ phân tán thống nhất về một giá trị hoặc một chuỗi lệnh (log) dù có nút hỏng, thông điệp trễ/mất hoặc chia cắt mạng; nền tảng của sao chép máy trạng thái, khóa phân tán và giao dịch phân tán."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Máy trạng thái hữu hạn]]"
skos:narrower:
  - "[[Paxos]]"
  - "[[Raft]]"
skos:related:
  - "[[Cơ sở dữ liệu quan hệ]]"
dateCreated: "2026-12-17T17:20:02+07:00"
dateModified: "2026-12-17T19:00:00+07:00"
inLanguage: "vi"
keywords:
  - cs
  - distributed-systems
  - consensus
  - paxos
  - raft
  - byzantine-fault
tags:
  - cs
  - distributed-systems
  - consensus
  - paxos
  - raft
  - byzantine-fault
creativeWorkStatus: "growing"
---

# Đồng thuận phân tán

## Định nghĩa cốt lõi (Definition)

**Đồng thuận phân tán** (distributed consensus) là bài toán buộc một tập tiến trình (nút) trong hệ phân tán phải thống nhất về **một giá trị duy nhất** — hoặc mạnh hơn, về **một chuỗi lệnh có thứ tự** — mặc dù có nút hỏng, thông điệp bị trễ/mất hoặc mạng bị chia cắt.

Hai mô hình hỏng thường được phân biệt:

- **Fail-stop (crash):** nút hỏng thì dừng hẳn. Đây là loại lỗi mà các hệ công nghiệp (Paxos, Raft) thường nhắm tới.
- **Byzantine (arbitrary):** nút hỏng có thể làm **bất cứ điều gì** — gửi thông điệp sai, giả mạo, im lặng tùy ý. Bài toán Byzantine generals của Lamport, Shostak và Pease đặt nền cho lớp thuật toán chịu lỗi này.

## Các thuật toán và mốc lịch sử

| Thuật toán / Khái niệm | Vai trò | Ghi chú |
|---|---|---|
| **Bakery algorithm** (Lamport, 1974) | Loại trừ tương hỗ (mutual exclusion) cho tiến trình đồng thời | Lấy số thứ tự như quầy deli; không cần giả định ghi/đọc thanh ghi nguyên tử |
| **Byzantine generals** (Lamport–Shostak–Pease, 1982) | Đồng thuận chịu lỗi tùy ý | Không chữ ký số: cần 4 tiến trình cho 1 lỗi (và 4n cho n lỗi); có chữ ký số: chỉ 3 (và 3n) |
| **Paxos** (Lamport, *The Part-Time Parliament*, 1998) | Đồng thuận fail-stop được công nghiệp dùng rộng rãi | Hai pha (bầu leader + nhân bản giá trị); pha đầu có thể làm một lần cho cả nhiệm kỳ leader |
| **Raft** (2014) | Thuật toán đồng thuận dễ hiểu hơn | Mô tả trực quan quanh leader; có phiên bản từng "dễ hiểu" hơn lại chứa bug phát hiện sau này |

## Nền tảng: sao chép máy trạng thái

Các thuật toán đồng thuận hiện thực hóa ý tưởng **replicated state machine** (máy trạng thái sao chép):

1. Mỗi nút lưu một bản sao của **máy trạng thái tất định** (cùng trạng thái khởi đầu, cùng hàm chuyển trạng thái).
2. Các nút dùng đồng thuận để thống nhất **chuỗi lệnh** sẽ áp dụng.
3. Vì máy trạng thái tất định, mọi nút áp dụng cùng chuỗi lệnh sẽ đi tới cùng trạng thái.

Đây là lý do [[Đồng thuận phân tán]] là một khái niệm con của [[Máy trạng thái hữu hạn]] trong cây SKOS của vault: thuật toán đồng thuận là **lớp thống nhất thứ tự** đặt trên mô hình máy trạng thái. Khi hệ thống cần chịu lỗi tùy ý, bài toán mở rộng thành **Byzantine fault tolerance** (BFT).

## Vì sao quan trọng trong thực tế

- **Cơ sở dữ liệu phân tán:** sao chép dữ liệu giữa nhiều nút (ví dụ Spanner của Google dùng giao dịch truyền thống trên nền đồng thuận) để vừa tránh mất mát vừa giữ tính toàn vẹn.
- **Giao dịch phân tán:** bảo đảm nguyên tử (atomic) trên nhiều nút/kho dữ liệu — mắc xích liên hệ [[Cơ sở dữ liệu quan hệ]].
- **Khóa phân tán, leader election, cấu hình cụm, log phân tán, hệ thống tệp phân tán.**
- **Giới hạn lý thuyết:** định lý FLP chỉ ra trong hệ bất đồng bộ với một nút hỏng fail-stop, không thể vừa bảo đảm an toàn vừa chắc chắn đạt được đồng thuận trong thời gian hữu hạn; do đó các hệ thực tế dùng quorum (đa số) và giả định về đồng hồ/thời gian chờ.
- **Đánh đổi nhất quán vs hiệu năng:** eventual consistency hy sinh tính toàn vẹn tức thời để giảm chi phí cam kết phân tán; Stonebraker phản biện mạnh hướng này vì có thể bán quá tay sản phẩm cuối cùng (số lượng tồn âm) — xem [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]].

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Máy trạng thái hữu hạn]] (lớp sao chép máy trạng thái)
* **Khái niệm hẹp hơn (Narrower):** [[Paxos]], [[Raft]]
* **Khái niệm liên quan ngang hàng (Related):** [[Cơ sở dữ liệu quan hệ]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] — lịch sử Bakery algorithm, happened-before, Byzantine generals, Paxos và so sánh với Raft.
- [[Máy trạng thái hữu hạn]] — mô hình nền mà đồng thuận dùng để sao chép trạng thái.
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]] — bản đồ cụm kiến thức.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]; transcript gốc `_support/Turing Award Winner_ Thinking Clearly, Paxos vs Raft, Working With Dijkstra _ Leslie Lamport-en.txt`.
- **Bài báo nền:** L. Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System* (1978); *The Part-Time Parliament* (1998); Lamport–Shostak–Pease, *The Byzantine Generals Problem* (1982).
- **Wikipedia:** [Consensus (computer science)](https://en.wikipedia.org/wiki/Consensus_(computer_science)), [Paxos](https://en.wikipedia.org/wiki/Paxos_(computer_science)), [Raft](https://en.wikipedia.org/wiki/Raft_(algorithm)).
