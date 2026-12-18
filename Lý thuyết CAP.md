---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180013"
name: "Lý thuyết CAP"
skos:prefLabel: "Lý thuyết CAP"
skos:altLabel:
  - "CAP theorem"
  - "Định lý CAP"
  - "Brewer's theorem"
skos:definition: "Định lý Brewer (2000), được Gilbert và Lynch chứng minh (2002): một hệ phân tán không thể đồng thời bảo đảm Consistency, Availability và Partition tolerance; khi có chia cắt mạng phải chọn giữa nhất quán và sẵn sàng."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Mô hình nhất quán]]"
  - "[[FLP impossibility]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:13+07:00"
dateModified: "2026-12-18T09:13:00+07:00"
inLanguage: "vi"
keywords:
  - cap-theorem
  - consistency
  - availability
  - partition-tolerance
tags:
  - cap-theorem
  - consistency
  - availability
  - partition-tolerance
source: "https://en.wikipedia.org/wiki/CAP_theorem"
creativeWorkStatus: "growing"
---

# Lý thuyết CAP

## Định nghĩa cốt lõi (Definition)

**Định lý CAP** (Brewer, 2000; Gilbert–Lynch chứng minh 2002): hệ phân tán chỉ bảo đảm được **hai trong ba** — **C**onsistency (đọc thấy giá trị mới nhất, theo nghĩa **linearizability**), **A**vailability (mọi yêu cầu tới nút không hỏng đều có phản hồi), **P**artition tolerance (chịu được chia cắt mạng). Điểm tinh: với mạng diện rộng, **P là điều kiện sống còn**, chia cắt sẽ xảy ra; lựa chọn thật chỉ là khi partition, **giữ nhất quán (CP)** hay **giữ sẵn sàng (AP)**.

## Trực giác & ẩn dụ

Hãy hình dung **hai người bán vé** ở hai quầy dùng chung danh sách ghế, điện thoại nối hai quầy bị đứt. Khách hỏi mua ghế số 5:
- **CP:** người bán từ chối bán cho tới khi liên lạc lại — không bán trùng, nhưng quầy "không sẵn sàng".
- **AP:** mỗi người cứ bán theo danh sách mình — cả hai đều phục vụ, nhưng **có thể bán trùng**; nối lại phải hoà giải (huỷ một vé).

Ẩn dụ khớp: cho thấy **chia cắt là nguyên nhân**, đánh đổi là **an toàn dữ liệu vs. liên tục phục vụ**. Chỗ **chưa khớp**: CAP không bắt hệ chọn một lần mãi mãi; availability trong CAP là mạnh (mọi nút không hỏng đều trả lời), không phải "99,9% uptime"; và CAP bỏ qua **độ trễ** — khi không partition vẫn đánh đổi độ trễ vs. nhất quán (PACELC).

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ý nghĩa thực dụng |
|---|---|---|
| **Định lý** | Bất đồng bộ: không hệ nào đồng thời linearizable + trả lời mọi yêu cầu + chịu mất thông điệp | Hệ quả của việc phải chờ thông tin qua mạng; khác trục [[FLP impossibility]] |
| **Cơ chế nền** | Quorum ([[Paxos]], [[Raft]]) để giữ C; hệ [[NoSQL]] chọn AP với replication + hoà giải | Bao nhiêu bản sao phải đồng ý trước khi trả lời |
| **Hệ thống thật** | CP: Spanner, etcd, ZooKeeper. AP: Cassandra, DynamoDB (mặc định), Riak | Cấu hình mức nhất quán là quyết định thiết kế, không phải nhãn dán |
| **Bổ sung PACELC** | *Partition → A vs C; Else → Latency vs Consistency* (Abadi, 2012) | Lúc mạng tốt, đánh đổi là **độ trễ vs. nhất quán** |
| **Trong vault này** | [[Mô hình nhất quán]], [[Đồng thuận phân tán]], [[Giao dịch phân tán]], [[Cơ sở dữ liệu quan hệ]] | Nhất quán là phổ, không phải nhị phân |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế: tài khoản có số dư 100, ba bản sao R1, R2, R3; partition tách R1 | R2,R3.)*

1. **Trước partition:** giao dịch "rút 30" được ghi nhất quán trên cả 3; số dư 70.
2. **Partition xảy ra.** Client gửi "rút 30" tới R1; một client khác gửi "rút 30" tới R2 (cùng lúc).
3. **Chế độ CP:** R1 nằm phía thiểu số (1/3) **từ chối** yêu cầu hoặc chờ vô hạn; R2,R3 (2/3) tạo quorum, ghi số dư 40 rồi trả lời. Không có rút quá số dư. Đổi lại: client của R1 mất sẵn sàng cho tới khi mạng lành.
4. **Chế độ AP:** cả R1 và R3 đều chấp nhận yêu cầu: R1 ghi 70 → 40; R2,R3 ghi 70 → 40. Hai nhánh phân kỳ. Khi nối lại, phải chọn luật hoà giải:
   - *Last-write-wins* theo đồng hồ: dễ mất một giao dịch, và rủi ro **rút 60 trong khi chỉ có 70** nếu đồng hồ lệch.
   - *CRDT/counter có trọng số*: cộng dồn phép trừ, kết quả 70 − 30 − 30 = 10 đúng nếu đếm được, nhưng vẫn cần ràng buộc không âm — điều AP không bảo đảm.
5. **Kiểm chứng ngược:** với quorum 2/3, nếu R1 vẫn trả lời đọc từ trạng thái cũ (70) trong lúc R2 đã ghi 40, ta vi phạm **linearizability**. Đây chính là định nghĩa C trong CAP — không phải "có dữ liệu" mà là "đọc thấy giá trị mới nhất".

## So sánh & phân biệt

| Tiêu chí | **CAP** | **[[FLP impossibility]]** | **[[Mô hình nhất quán]]** (linearizable, causal, eventual) | **ACID / [[Giao dịch phân tán]]** |
|---|---|---|---|---|
| Câu hỏi | Khi partition chọn C hay A? | Khi bất đồng bộ + 1 crash, có quyết định chắc không? | Hệ chấp nhận mức nhất quán nào? | Giao dịch nguyên tử, cô lập ra sao? |
| "C" nghĩa là gì | Linearizability (một điểm, đơn đối tượng) | Không định nghĩa C | Thang từ yếu tới mạnh | **Consistency** = không vi phạm ràng buộc (khác hẳn C của CAP!) |
| Khi nào dùng | Chọn kiến trúc dữ liệu, giải thích trade-off | Chọn giả định thời gian cho giao thức | Chọn mức đọc cho ứng dụng | Chọn mô hình giao dịch |

**Hiểu lầm thường gặp:** (a) **"Chọn 2 trong 3"** như ghế ăn — thực tế P bắt buộc nên chỉ còn CP/AP *khi partition*; không được "bỏ P" trong hệ thực. (b) **Nhầm C của CAP với C của ACID** — ACID C là tính toàn vẹn ràng buộc; CAP C là linearizability. Hệ AP vẫn có thể giữ ACID C cục bộ. (c) **"AP là kém nhất quán"** — AP chỉ nói vẫn nhận ghi/đọc khi partition; *eventual consistency* là một mô hình nhất quán riêng, và nhiều hệ AP có thể cấu hình mức đọc mạnh hơn (quorum reads/writes). (d) **"Không có partition thì CAP không quan tâm"** — đúng phần đó nằm ở **PACELC**.

## Ứng dụng trong vault & thực tế

- **Thiết kế CSDL phân tán:** chọn CP (Spanner, etcd, hệ [[Cơ sở dữ liệu quan hệ]] phân tán dùng [[Giao dịch phân tán]]) hay AP ([[NoSQL]] như Cassandra/DynamoDB). Xác định trước chuẩn nào cần cho nghiệp vụ: khoá tài khoản, tồn kho, đặt chỗ (cần CP) vs nhật ký, feed, giỏ hàng (có thể AP).
- **Phê phán thực nghiệm:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] phản biện việc "bán quá tay" eventual consistency vì người dùng cuối có thể thấy dữ liệu sai — ví dụ tồn kho âm. Liên hệ [[Mô hình nhất quán]].
- **Cơ chế đồng thuận:** [[Paxos]] và [[Raft]] là cách hiện thực phía CP; [[Fail-stop]] là mô hình lỗi đi kèm. So sánh với [[FLP impossibility]] để thấy CAP không nói về thời gian/hệ bất đồng bộ mà nói về partition.
- **Kiểm chứng & học thuật:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]], [[MOC - Cơ sở dữ liệu và Hệ phân tán]], [[Event Sourcing]] cho mô hình log trước, trạng thái sau.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1:** Lặp lại "CAP = chọn 2/3" trong thiết kế mà không hỏi: *khi nào có partition*, *hệ chọn gì lúc đó*, *lúc không partition có giữ linearizable không*.
- **Lỗi 2:** Nghĩ một hệ chỉ có thể CP hoặc AP cố định — nhiều hệ cho phép cấu hình theo vùng hoặc theo loại dữ liệu (keyspace consistency), thậm chí đổi hành vi theo tình huống.
- **Lỗi 3:** Bỏ qua chi phí của CP: quorum đa số đồng nghĩa nếu mất quá nửa nút, hệ **ngừng phục vụ** (đây là đánh đổi, không phải bug); và CP vẫn cần thêm PACELC để nói về độ trễ thường ngày.
- **Hỏi:** Vì sao P được coi là bắt buộc? Phân biệt C-CAP và C-ACID bằng một ví dụ ngân hàng. Một hệ chạy AP khi partition nhưng đọc-quorum-mạnh khi bình thường là CP hay AP theo CAP? PACELC bổ sung gì?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Mô hình nhất quán]], [[FLP impossibility]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Đồng thuận phân tán]]
- [[Mô hình nhất quán]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/CAP_theorem>
- **Bài báo gốc:** S. Gilbert, N. Lynch, *Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services* (2002); E. Brewer, *Towards Robust Distributed Systems* (PODC 2000); D. Abadi, *Consistency Tradeoffs in Modern Distributed Database System Design* (PACELC, 2012).
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
