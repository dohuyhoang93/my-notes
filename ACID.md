---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180001"
name: "ACID"
skos:prefLabel: "ACID"
skos:altLabel:
  - "Atomicity, Consistency, Isolation, Durability"
  - "Tính chất ACID"
skos:definition: "Bốn tính chất bảo đảm một giao dịch cơ sở dữ liệu được xử lý đáng tin: Atomicity (tất cả hoặc không), Consistency (ràng buộc luôn đúng), Isolation (giao dịch đồng thời không thấy trạng thái trung gian) và Durability (đã cam kết thì không mất khi sự cố)."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Giao dịch phân tán]]"
  - "[[Mô hình nhất quán]]"
  - "[[Cơ sở dữ liệu quan hệ]]"
dateCreated: "2026-12-17T18:00:01+07:00"
dateModified: "2026-12-19T08:20:00+07:00"
inLanguage: "vi"
keywords:
  - acid
  - transaction
  - atomicity
  - isolation
  - durability
tags:
  - acid
  - transaction
  - atomicity
  - isolation
  - durability
source: "https://en.wikipedia.org/wiki/ACID"
creativeWorkStatus: "growing"
---

# ACID

## Định nghĩa cốt lõi (Definition)

**ACID** là bốn bảo đảm mà một hệ quản trị CSDL đưa ra cho **giao dịch** — một chuỗi thao tác đọc/ghi được coi là một đơn vị công việc:

- **Atomicity:** giao dịch là *tất cả hoặc không gì cả*; lỗi giữa chừng thì mọi thay đổi phải bị cuộn lại, không để lại nửa trạng thái.
- **Consistency:** nếu trạng thái đầu thoả mọi ràng buộc (khoá ngoại, CHECK, bất biến nghiệp vụ) thì trạng thái sau giao dịch cũng phải thoả — với điều kiện giao dịch được viết đúng; CSDL không tự biết bất biến nếu bạn không khai báo.
- **Isolation:** các giao dịch chạy đồng thời không được thấy trạng thái trung gian của nhau ở mức đã chọn; mức cao nhất (*serializable*) cho cảm giác như chạy tuần tự từng giao dịch một.
- **Durability:** khi giao dịch đã báo *committed*, dữ liệu sống sót qua crash, mất điện — nhờ log và ghi xuống lưu trữ bền.

ACID là bảo đảm **cục bộ trên một hệ CSDL**. Khi dữ liệu nằm trên nhiều nút, cần thêm [[Giao dịch phân tán]] (2PC) để giữ nguyên tử xuyên nút, và [[Mô hình nhất quán]] để nói về hành vi đọc trên bản sao.

## Trực giác & ẩn dụ

Hãy nghĩ tới **chuyển khoản giữa hai sổ cái viết tay**. Atomicity là quy tắc "không được phép chỉ ghi trừ tiền một sổ": nếu trang sổ bên kia chưa ghi xong thì xé bỏ cả hai nháp. Durability là **cuốn nhật ký nháp được đưa vào két trước**: khi đèn tắt, sổ chính có thể chưa kịp chép, nhưng nhật ký trong két còn nguyên nên sáng hôm sau chép lại được. Isolation là mỗi kế toán làm việc trên **bản sao riêng của sổ** cho tới khi ký duyệt, nên người khác không đọc được nét chữ viết dở.

Ẩn dụ lệch ở chỗ: CSDL không có hai cuốn sổ vật lý tách biệt cho mỗi giao dịch, mà dùng log, khoá và phiên bản bản ghi; và "két sắt" thật ra là **fsync** xuống thiết bị lưu trữ, với giới hạn phần cứng (cache của đĩa, pin controller) cần cấu hình đúng.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Lịch thực thi (schedule), xung đột đọc–ghi, khả tuần tự hoá (serializability) | "Lịch này có tương đương một lịch tuần tự không?" |
| **Cơ chế phục hồi** | Write-ahead log, LSN, redo/undo, checkpoint | "Crash giữa giao dịch thì phần nào được redo, phần nào bị undo?" |
| **Cơ chế cô lập** | Khoá hai pha (2PL), MVCC snapshot, mức cô lập và anomaly | "Mức cô lập hiện tại cho phép anomaly nào?" |
| **Độ bền vật lý** | fsync, group commit, cache đĩa/controller, replication | "Commit báo xong khi dữ liệu đã nằm ở đâu?" |
| **Trong vault này** | Broader: [[Cơ sở dữ liệu quan hệ]]; related: [[Giao dịch phân tán]], [[Mô hình nhất quán]] | Xem [[MOC - Cơ sở dữ liệu và Hệ phân tán]] |

## Giải trừu tượng: từ bốn chữ cái xuống log, khoá và đồ thị xung đột

**Tầng mô hình toán.** Coi trạng thái CSDL là một ánh xạ `S: Khoá → Giá trị`. Một giao dịch `T` là chuỗi thao tác `R(x)`, `W(x, v)` kết thúc bằng `commit` hoặc `abort`. Bất biến là vị từ `I(S)` (ví dụ `A + B = const`, `balance ≥ 0`). Consistency nghĩa là: `I(S) ∧ giao dịch đúng ⇒ I(S')`. Atomicity nghĩa là kết quả chỉ có hai khả năng: `S' = S` (abort) hoặc `S'` là áp dụng trọn vẹn mọi `W` của giao dịch (commit).

**Atomicity + Durability = WAL.** Write-ahead log là chuỗi bản ghi `(LSN, txid, page, before-image, after-image)` với **LSN tăng đơn điệu**. Hai quy tắc cơ bản:

1. Trang dữ liệu chỉ được ghi xuống đĩa **sau khi** bản ghi log tương ứng đã nằm trong log bền.
2. `COMMIT` chỉ được báo thành công sau khi **bản ghi commit** đã flush xuống lưu trữ bền (fsync).

Vì vậy khi crash: những giao dịch có commit record được **redo** (viết lại after-image nếu trang còn cũ); những giao dịch chưa commit bị **undo** (viết lại before-image). Đây là lý do WAL cho phép *steal* (ghi trang của giao dịch chưa commit) và *no-force* (không cần flush mọi trang khi commit) — hiệu năng cao mà vẫn ACID. Checkpoint ghi mốc để giới hạn phần log phải đọc lại.

**Isolation = điều kiện trên lịch.** Hai thao tác **xung đột** nếu cùng một dữ liệu và ít nhất một là ghi: `RW` (đọc rồi ghi đè), `WR` (đọc dữ liệu chưa commit), `WW`. Lịch `S` là **conflict-serializable** nếu đổi chỗ các thao tác không xung đột có thể đưa nó về một lịch tuần tự. Cách kiểm cơ bản: dựng **đồ thị ưu tiên** — mỗi giao dịch một đỉnh, có cung `T_i → T_j` nếu một thao tác của `T_i` xung đột và đứng trước thao tác của `T_j`. **Đồ thị không có chu trình ⇔ lịch conflict-serializable.**

Hai cơ chế hiện thực hoá:

- **2PL (two-phase locking):** giai đoạn *growing* chỉ xin khoá, giai đoạn *shrinking* chỉ nhả khoá; không được xin lại sau khi nhả. Định lý: **mọi lịch theo 2PL đều conflict-serializable** — vì thứ tự xung đột luôn đi theo thứ tự điểm khoá, nên đồ thị ưu tiên không thể vòng.
- **MVCC:** mỗi bản ghi có nhiều phiên bản `(x, v, txid, thời điểm)`. Giao dịch đọc trên **snapshot** tại thời điểm bắt đầu: chỉ thấy phiên bản đã commit trước snapshot. Ghi không chặn đọc, đọc không chặn ghi; cần thu dọn phiên bản cũ (vacuum) khi không còn snapshot nào nhìn thấy.

Các anomaly định nghĩa mức cô lập: **dirty read** (đọc dữ liệu chưa commit), **non-repeatable read** (hai lần đọc cùng dòng ra hai giá trị), **phantom** (cùng điều kiện, hai lần đọc ra số dòng khác nhau). Serializable loại cả ba; các mức thấp hơn là đánh đổi để tăng đồng thời.

**Chữ C dễ bị hiểu nhầm.** Consistency trong ACID là bất biến ứng dụng, không phải "các bản sao giống nhau" — chuyện đó thuộc [[Mô hình nhất quán]] và [[Đồng thuận phân tán]].

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế.)* Giao dịch `T`: chuyển 100 từ A sang B, ban đầu `A = 500`, `B = 200`.

1. `W(A, 400)`: ghi log `(LSN=101, T, trangA, before=500, after=400)` rồi mới sửa trang A trong buffer.
2. `W(B, 300)`: ghi log `(LSN=102, T, trangB, before=200, after=300)`.
3. **Crash trước commit.** Trang A có thể đã flush xuống đĩa (steal), trang B chưa. Khi khởi động: không có commit record cho `T` → **undo**: viết lại `A = 500`, `B = 200`. Kết quả như giao dịch chưa từng tồn tại.
4. Nếu có `(LSN=103, T, COMMIT)` đã flush trước crash: recovery **redo** cả hai trang về `A = 400`, `B = 300` — bất biến `A + B = 700` giữ nguyên, và người gọi đã nhận "committed" nên kết quả phải tồn tại.

Về isolation, xét `T1: R(A); W(A, A+100)` và `T2: R(A); W(A, A+50)` cùng đọc `A = 500`. Nếu cả hai chạy lồng nhau không khoá: `T1` ghi 600, `T2` ghi 550 → mất cập nhật của `T1`. Đồ thị ưu tiên có cung hai chiều `T1 ⇄ T2` (xung đột RW và WW) → có chu trình → **không conflict-serializable**. 2PL chặn điều này bằng khoá ghi/đọc; MVCC với kiểm soát ghi đồng thời sẽ báo một giao dịch phải retry.

## So sánh & phân biệt

| Mức cô lập | Dirty read | Non-repeatable read | Phantom | Cơ chế thường gặp |
|---|---|---|---|---|
| Read uncommitted | Có thể | Có thể | Có thể | Ít khoá nhất |
| Read committed | Không | Có thể | Có thể | Snapshot mỗi câu lệnh/khoá ngắn |
| Repeatable read | Không | Không | Có thể (tuỳ hệ) | Snapshot cả giao dịch |
| Serializable | Không | Không | Không | 2PL, SSI, hoặc chạy tuần tự thật |

ACID cũng khác BASE/eventual consistency: BASE chấp nhận cửa sổ không nhất quán để lấy sẵn sàng và hiệu năng; ACID ưu tiên bảo đảm. Và ACID không thay [[Giao dịch phân tán]]: trên nhiều nút, "commit một chỗ" chưa đủ — cần 2PC và chịu đánh đổi với [[Lý thuyết CAP]].

## Ứng dụng trong vault & thực tế

- **Chọn mức cô lập:** mặc định nhiều hệ là read committed; nghiệp vụ tiền/tồn kho nên xem xét serializable hoặc khoá chọn lọc (`SELECT ... FOR UPDATE`).
- **Kiểm độ bền thật:** cấu hình fsync, cache đĩa, group commit, và replication quyết định "committed" nằm ở đâu; benchmark không nói lên độ bền.
- **Giao dịch dài:** làm tăng xung đột và giữ phiên bản MVCC lâu — tách nhỏ khi có thể, tránh gọi mạng trong giao dịch.
- **Liên hệ:** [[Cơ sở dữ liệu quan hệ]], [[Giao dịch phân tán]], [[Mô hình nhất quán]], [[Event Sourcing]] (log cũng là nguồn sự thật, nhưng ở tầng kiến trúc ứng dụng), [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]].
- **Trong vault:** [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"CSDL lo hết consistency."** CSDL chỉ kiểm ràng buộc đã khai báo; bất biến nghiệp vụ không khai báo thì không ai giữ.
- **"Committed là không bao giờ mất."** Commit chỉ bền trong phạm vi cấu hình: fsync tắt, cache đĩa không có pin, hoặc replica chưa nhận thì vẫn có thể mất.
- **"Serializable luôn cần thiết."** Nó đắt; nhiều tác vụ đủ read committed + khoá chọn lọc. Chọn theo anomaly chấp nhận được.
- **"MVCC không cần dọn dẹp."** Phiên bản cũ giữ lại làm phình bảng và chậm truy vấn nếu không vacuum.
- **"ACID giải quyết được phân tán."** ACID là cục bộ; nhiều nút cần 2PC/đồng thuận và chịu đánh đổi khác.

Câu hỏi tự kiểm: (1) Nếu crash ngay trước commit, cơ chế nào đưa dữ liệu về đúng trạng thái? (2) Mức cô lập hiện tại cho phép anomaly nào, có chấp nhận được không? (3) Commit của bạn được báo sau khi dữ liệu nằm ở đâu?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Giao dịch phân tán]], [[Mô hình nhất quán]], [[Cơ sở dữ liệu quan hệ]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Giao dịch phân tán]]
- [[Mô hình nhất quán]]
- [[Event Sourcing]]
- [[Lý thuyết CAP]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/ACID>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
