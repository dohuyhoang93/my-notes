---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180002"
name: "Giao dịch phân tán"
skos:prefLabel: "Giao dịch phân tán"
skos:altLabel:
  - "Distributed Transaction"
  - "Two-phase commit"
  - "2PC"
skos:definition: "Giao dịch trải trên nhiều nút hoặc nhiều kho dữ liệu, phải bảo đảm tính nguyên tử toàn cục: hoặc mọi phần cam kết, hoặc mọi phần huỷ — thường hiện thực bằng two-phase commit (2PC) hoặc bằng đồng thuận."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[ACID]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Mô hình nhất quán]]"
dateCreated: "2026-12-17T18:00:02+07:00"
dateModified: "2026-12-18T09:15:00+07:00"
inLanguage: "vi"
keywords:
  - distributed-transaction
  - two-phase-commit
  - atomic-commit
tags:
  - distributed-transaction
  - two-phase-commit
  - atomic-commit
source: "https://en.wikipedia.org/wiki/Distributed_transaction"
creativeWorkStatus: "growing"
---

# Giao dịch phân tán

## Định nghĩa cốt lõi (Definition)

**Giao dịch phân tán** (distributed transaction) là một giao dịch trải trên nhiều nút, nhiều kho dữ liệu hoặc nhiều dịch vụ độc lập, phải bảo đảm **tính nguyên tử toàn cục**: hoặc mọi phần đều cam kết (commit), hoặc mọi phần đều huỷ (abort), kể cả khi một nút hoặc kênh mạng hỏng giữa chừng. Nói cách khác, nó mở rộng tính chất **A** (và thường cả I, D) của [[ACID]] từ một cơ sở dữ liệu ra nhiều tài nguyên không chia sẻ bộ nhớ hay ổ khoá chung. Cơ chế kinh điển là **two-phase commit (2PC)** với một coordinator điều phối; muốn chịu lỗi coordinator cần thay bằng **đồng thuận phân tán** ([[Paxos]], [[Raft]]) hoặc chấp nhận các mô hình thay thế như saga.

## Trực giác & ẩn dụ

Hãy tưởng tượng hai bên mua bán ký hợp đồng qua một công chứng viên: bên bán và bên mua đều ký sẵn vào bản nháp, khoá tài sản của mình và chờ công chứng viên tuyên bố "hợp đồng có hiệu lực" hoặc "huỷ". Ẩn dụ khớp ở cấu trúc hai pha: **prepare** là bước mỗi bên xác nhận "tôi sẵn sàng và giữ chỗ", **commit** là lúc cả hai chính thức thực hiện; nếu một bên không chuẩn bị được thì huỷ cả hợp đồng. Nó cũng khớp ở điểm yếu chí mạng: nếu công chứng viên đột tử sau khi cả hai đã ký sẵn, hai bên vẫn giữ tài sản bị khoá và không biết nên ký hay huỷ — đó là hiện tượng **blocking** của 2PC.

Ẩn dụ **chưa khớp**: hợp đồng thật có thể có điều khoản hết hạn hay toà án xử; trong cơ sở dữ liệu, người tham gia không thể tự ý huỷ sau khi đã trả lời "sẵn sàng" vì sợ người kia đã nhận lệnh commit. Ngoài ra ẩn dụ chỉ nói về **atomic commit**, trong khi giao dịch phân tán thật còn phải cô lập với giao dịch đồng thời (lock, MVCC, serializable) — 2PC một mình không bảo đảm isolation.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung |
|---|---|
| Lý thuyết | Bài toán atomic commit gồm tính nhất trí (không nút nào commit nếu nút khác abort) và tính hợp lệ (chỉ commit khi tất cả đồng ý); 2PC không chịu được lỗi coordinator; 3PC giảm blocking dưới giả định đồng bộ; đồng thuận phân tán cung cấp tính bền vững qua nhiều nhiệm kỳ |
| Cơ chế | Coordinator ghi log bền vững (start, prepare, commit/abort); participant khoá dữ liệu, ghi undo/redo log, trả `yes`/`no`; pha 2 gửi quyết định; thất bại phục hồi nhờ log; fencing và timeout |
| Hệ thật | XA/JTA, Microsoft DTC, Spanner (Paxos + TrueTime cho giao dịch phân tán toàn cầu), CockroachDB/TiDB (Raft), saga/outbox trong microservices |
| Trong vault | Con của [[Cơ sở dữ liệu quan hệ]]; liên hệ [[ACID]], [[Đồng thuận phân tán]], [[Mô hình nhất quán]], [[Paxos]], [[Raft]] |

## Ví dụ dẫn chứng (worked example)

Ví dụ minh hoạ: chuyển `100` từ tài khoản `A` ở kho dữ liệu `DB1` (số dư `500`) sang tài khoản `B` ở `DB2` (số dư `200`). Tổng phải luôn là `700`.

**Pha 1 — prepare/vote.**
1. Coordinator `C` ghi `BEGIN` vào log bền vững và gửi `prepare` tới `DB1`, `DB2`.
2. `DB1` khoá dòng `A`, kiểm tra `A ≥ 100` (đúng: `500`), ghi log `prepare` kèm ảnh cũ, trả `YES`.
3. `DB2` khoá dòng `B`, ghi log `prepare`, trả `YES`.

**Pha 2 — commit.**
4. `C` ghi `COMMIT` vào log bền vững (đây là điểm quyết định), rồi gửi `commit` cho cả hai.
5. `DB1` cập nhật `A = 400`, giải khoá, ghi `commit`; `DB2` cập nhật `B = 300`, giải khoá, ghi `commit`. Tổng `400 + 300 = 700`.

Các kịch bản lỗi cho thấy vì sao khó:
- `DB2` không trả lời hoặc trả `NO` trước bước 4: `C` ghi `ABORT`, gửi `abort`; `DB1` hoàn nguyên (không đổi gì), giải khoá. Không mất tính nguyên tử.
- `C` chết **sau khi** cả hai đã trả `YES` nhưng trước khi ghi quyết định: `DB1`, `DB2` đang ở trạng thái **in-doubt**, giữ khoá trên `A`, `B`. Các giao dịch khác chạm `A` phải xếp hàng chờ đến khi `C` sống lại (nếu không có cơ chế kết thúc hợp tác). Đây là blocking kinh điển.
- `DB1` chết sau khi trả `YES`, `C` ghi `COMMIT` rồi chết: khi `DB1` trở lại, nó đọc log cục bộ thấy `YES` nhưng chưa có quyết định, phải hỏi `C` hoặc nút dự phòng; vì có thể `DB2` đã commit, `DB1` không được tự ý abort.

Muốn bỏ điểm chết đơn của `C`, ta nhân bản log quyết định của coordinator bằng [[Raft]] trên 3 nút: nếu nút coordinator chính chết, nút khác có cùng log quyết định và tiếp tục gửi commit. Đổi lại có thêm vòng ghi quorum và độ trễ.

## So sánh & phân biệt

| Tiêu chí | 2PC | 3PC | Commit bằng đồng thuận | Saga |
|---|---|---|---|---|
| Chịu lỗi coordinator | Không (blocking) | Giảm blocking nếu mạng đồng bộ, không bền với chia cắt | Có, chịu `f` nút chết với quorum | Không cần coordinator toàn cục |
| Nguyên tử | Có (commit hoặc abort) | Có | Có | Không: trạng thái trung gian lộ ra, bù trừ khi lỗi |
| Chi phí | 2 pha, thường 2 RTT | 3 pha | 2 RTT + đồng thuận log, thường chậm hơn | Thấp, nhưng cần thiết kế giao dịch bù |
| Khi nào dùng | Giao dịch tương đối ngắn, tài nguyên tin cậy | Ít dùng thực tế | CSDL phân tán đúng đắn, yêu cầu cao | Quy trình dài, dịch vụ microservices |

Hiểu lầm thường gặp: (1) "2PC là một thuật toán đồng thuận" — không; 2PC giả định coordinator hoạt động đúng và một khi coordinator chết là kẹt, còn đồng thuận chịu lỗi thiểu số. (2) "3PC giải quyết hẳn blocking" — chỉ dưới giả định đồng bộ và không chia cắt; trong thực tế hầu như không được dùng rộng rãi. (3) "Giao dịch phân tán là tự động nhất quán tuyến tính" — 2PC không tự bảo đảm isolation; [[Mô hình nhất quán]] và cấp cô lập phải được thiết kế riêng. (4) "Saga thay thế 2PC mà không đánh đổi gì" — saga không nguyên tử trước mắt; người dùng có thể thấy trạng thái `A` đã trừ tiền mà `B` chưa nhận.

## Ứng dụng trong vault & thực tế

- Trong vault: đọc cùng [[ACID]] (tính chất gốc), [[Đồng thuận phân tán]] (nền cho commit chịu lỗi), [[Mô hình nhất quán]] (hệ quả người dùng thấy), [[Cơ sở dữ liệu quan hệ]], [[Paxos]], [[Raft]] và [[MOC - Cơ sở dữ liệu và Hệ phân tán]].
- Thực tế: hệ tài chính, đặt vé, quản lý tồn kho nhiều kho dùng 2PC/XA khi yêu cầu nguyên tử chặt; hệ microservices quy mô lớn thường dùng saga/outbox thay cho 2PC để tránh khoá lâu; CSDL phân tán đời mới dùng đồng thuận ở tầng log để vừa sao chép vừa giữ giao dịch. [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] bổ sung góc nhìn phê phán eventual consistency — đánh đổi giữa nhất quán tức thời và sẵn sàng.

## Sai lầm thường gặp & câu hỏi tự kiểm

**Sai lầm thường gặp**
- Nghĩ 2PC chỉ có một pha ghi: coordinator phải ghi log quyết định **trước khi** gửi commit; nếu gửi commit rồi mới ghi, crash giữa chừng làm không rõ quyết định.
- Dùng 2PC cho tài nguyên chậm hoặc bị phân mảnh mạng mà không có chiến lược kết thúc/leader dự phòng → khoá kéo dài.
- Coi "giao dịch phân tán" và "microservices" là chuyện hiệu suất thuần tuý, bỏ qua rủi ro trạng thái trung gian lộ người dùng.

**Câu hỏi tự kiểm**
1. Vì sao trạng thái in-doubt sau prepare lại nguy hiểm hơn crash trước prepare?
2. Commit bằng Raft khắc phục điểm yếu nào của 2PC, và trả giá bằng gì?
3. Phân biệt atomicity và isolation trong giao dịch phân tán bằng một ví dụ cụ thể.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[ACID]], [[Đồng thuận phân tán]], [[Mô hình nhất quán]]

## Liên kết trong vault

- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[Đồng thuận phân tán]]
- [[ACID]] — tính chất giao dịch cục bộ mà giao dịch phân tán mở rộng ra nhiều nút
- [[Mô hình nhất quán]]
- [[Paxos]], [[Raft]] — nền cho commit chịu lỗi coordinator
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Distributed_transaction>
- **Nguồn bổ trợ:** [Two-phase commit protocol](https://en.wikipedia.org/wiki/Two-phase_commit_protocol), [Three-phase commit protocol](https://en.wikipedia.org/wiki/Three-phase_commit_protocol)
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
