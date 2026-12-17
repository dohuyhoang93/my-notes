---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:CollectionPage"
identifier: "20261217173501"
name: "MOC - Cơ sở dữ liệu và Hệ phân tán"
description: "Bản đồ nội dung cho cụm cơ sở dữ liệu quan hệ và hệ phân tán: từ mô hình quan hệ của Codd và Ingres/PostgreSQL tới sao chép máy trạng thái, đồng thuận phân tán (Bakery, Byzantine, Paxos, Raft) và chứng minh hình thức."
about:
  - "Cơ sở dữ liệu quan hệ"
  - "Đồng thuận phân tán"
  - "Máy trạng thái hữu hạn"
  - "Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres"
  - "Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra"
hasPart:
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Máy trạng thái hữu hạn]]"
  - "[[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]"
  - "[[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]"
dateCreated: "2026-12-17T17:35:01+07:00"
dateModified: "2026-12-17T17:35:01+07:00"
inLanguage: "vi"
keywords:
  - moc
  - cs
  - database
  - distributed-systems
  - consensus
tags:
  - moc
  - cs
  - database
  - distributed-systems
  - consensus
creativeWorkStatus: "growing"
---

# MOC - Cơ sở dữ liệu và Hệ phân tán

> [!abstract] Vì sao có MOC này
> Hai cụm tri thức có chung một gốc: **dữ liệu được tổ chức và giao dịch đúng cách** (cơ sở dữ liệu quan hệ, ACID, query optimizer) và **các nút thống nhất được với nhau dù có hỏng hóc** (sao chép máy trạng thái, đồng thuận phân tán, chứng minh hình thức). Trước 2026-12-17, vault chỉ có các mảnh rời trong MOC nền tảng hình thức và MOC AI; hai cuộc phỏng vấn Turing Award (Stonebraker, Lamport) cung cấp nguồn sơ cấp để nối chúng lại.

## 1. Khái niệm nền (Lớp 1)

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Cơ sở dữ liệu quan hệ]] | Mô hình quan hệ của Codd: bảng, SQL, ràng buộc toàn vẹn, giao dịch ACID; nền của Ingres/PostgreSQL | growing |
| [[Đồng thuận phân tán]] | Thống nhất giá trị/chuỗi lệnh giữa các nút dù có lỗi: Bakery, Byzantine generals, Paxos, Raft | growing |
| [[Máy trạng thái hữu hạn]] | Mô hình trạng thái và hàm chuyển; nền của sao chép máy trạng thái (replication state machine) | growing |

## 2. Tài liệu nguồn sơ cấp (Lớp 2)

| Note | Nội dung cốt lõi | Trạng thái |
|---|---|---|
| [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] | Lịch sử Codd → Ingres → PostgreSQL; query optimizer; "one size fits all" không còn đúng; phản biện MapReduce và eventual consistency; DBOS; benchmark text-to-SQL Beaver (0%) | growing |
| [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] | Bakery algorithm; happens-before và đồng hồ logic; Byzantine generals (4n không chữ ký, 3n có chữ ký); Paxos; so sánh Raft; LaTeX; triết lý viết ra mới hiểu | growing |

## 3. Đường đọc gợi ý

1. **Hiểu dữ liệu quan hệ trước:** [[Cơ sở dữ liệu quan hệ]] → [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] — nắm vì sao mô hình quan hệ thắng mô hình mạng/phân cấp, và vì sao "one size fits none".
2. **Hiểu nền trạng thái:** [[Máy trạng thái hữu hạn]] — đặc biệt phần sao chép máy trạng thái tất định.
3. **Bước sang phân tán:** [[Đồng thuận phân tán]] → [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] — Bakery → happens-before → Byzantine → Paxos → Raft.
4. **Nối lại với giao dịch:** bài phỏng vấn Stonebraker về eventual consistency, Spanner và giao dịch phân tán; và DBOS/agentic AI read-write.
5. **Đào sâu hình thức:** [[MOC - Nền tảng hình thức và Phân tích chương trình]] — logic, hệ hình thức, chứng minh phân cấp.

## 4. Khoảng trống cần lấp

- [ ] Thiếu khái niệm Lớp 1 cho **Giao dịch phân tán (two-phase commit / distributed transactions)** và **mô hình nhất quán (consistency models)** — hiện chỉ nằm trong thân bài [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] và [[Đồng thuận phân tán]].
- [ ] Thiếu khái niệm **FLP impossibility** và **lý thuyết CAP** — các giới hạn lý thuyết mà mọi thiết kế đồng thuận phải đối mặt.
- [ ] Thiếu khái niệm Lớp 1 cho **Query optimizer**, **Chỉ mục (index / B-tree)** và **ACID** — đang là thuật ngữ trong thân bài.
- [ ] Thiếu note về **NoSQL / column store / lakehouse** và bài *One Size Fits All* (Stonebraker & DeWitt, 2004/2005) — nguồn chưa có trong vault.
- [ ] Thiếu note về **TLA+ và kiểm chứng mô hình (model checking)** trong công nghiệp — Lamport chỉ nhắc TLA+ trong phỏng vấn; vault mới có [[Hệ thống hình thức]].
- [ ] Chưa có bản dịch/tóm tắt các bài báo kinh điển (Codd 1970; Lamport 1978; *The Part-Time Parliament* 1998; *The Byzantine Generals Problem* 1982).

## Ghi nguồn tham khảo

- **Transcript trong vault (chỉ đọc):**
  - `_support/Turing Award Winner_ Disagreeing with Google, Postgres, Future Problems _ Mike Stonebraker-en.srt`
  - `_support/Turing Award Winner_ Thinking Clearly, Paxos vs Raft, Working With Dijkstra _ Leslie Lamport-en.txt`
- **Bài báo nền:**
  - E. F. Codd — *A Relational Model of Data for Large Shared Data Banks* (1970)
  - L. Lamport — *Time, Clocks, and the Ordering of Events in a Distributed System* (1978)
  - Lamport, Shostak, Pease — *The Byzantine Generals Problem* (1982)
  - L. Lamport — *The Part-Time Parliament* (1998)
  - Stonebraker & DeWitt — *One Size Fits All* (2004/2005)
- **Wikipedia:** [Relational database](https://en.wikipedia.org/wiki/Relational_database), [Distributed consensus](https://en.wikipedia.org/wiki/Consensus_(computer_science)), [Paxos](https://en.wikipedia.org/wiki/Paxos_(computer_science)), [Raft](https://en.wikipedia.org/wiki/Raft_(algorithm)), [State machine replication](https://en.wikipedia.org/wiki/State_machine_replication).

## Related

* [[MOC - Nền tảng hình thức và Phân tích chương trình]] — nền logic, hệ hình thức và [[Máy trạng thái hữu hạn]]; nơi chứng minh phân cấp của Lamport gắn vào.
* [[MOC - AI và Bản thể học]] — AI Agent, guardrail ontology và LLM; nơi DBOS/agentic AI read-write trở thành bài toán giao dịch.
* [[MOC - Tự động hóa và Lean]] — dây chuyền sản xuất và dữ liệu vận hành.
* [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
