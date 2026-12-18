---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180019"
name: "NoSQL"
skos:prefLabel: "NoSQL"
skos:altLabel:
  - "NoSQL database"
  - "Cơ sở dữ liệu phi quan hệ"
skos:definition: "Nhóm hệ quản trị dữ liệu phi quan hệ (key-value, document, wide-column, graph) được thiết kế cho quy mô ngang, lược đồ linh hoạt và khả dụng cao, thường nới lỏng ACID để đổi lấy hiệu năng."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[Column store]]"
  - "[[Lakehouse]]"
  - "[[Mô hình nhất quán]]"
dateCreated: "2026-12-17T18:00:19+07:00"
dateModified: "2026-12-19T08:32:00+07:00"
inLanguage: "vi"
keywords:
  - nosql
  - key-value
  - document-db
  - wide-column
  - graph-db
tags:
  - nosql
  - key-value
  - document-db
  - wide-column
  - graph-db
source: "https://en.wikipedia.org/wiki/NoSQL"
creativeWorkStatus: "growing"
---

# NoSQL

## Định nghĩa cốt lõi (Definition)

**NoSQL** là tên gọi chung cho các hệ quản trị dữ liệu **không dùng mô hình quan hệ** làm trung tâm, được thiết kế quanh một mô hình dữ liệu và dạng truy vấn riêng: **key-value** (Redis), **document** (MongoDB), **wide-column** (Cassandra), **graph** (Neo4j). Chúng thường ưu tiên mở rộng ngang (sharding), lược đồ linh hoạt và sẵn sàng cao, và nhiều hệ chọn BASE — *Basically Available, Soft state, Eventual consistency* — thay vì bảo đảm ACID đầy đủ.

Điểm cần nhớ: NoSQL **không phải một công nghệ thay thế CSDL quan hệ**, mà là một họ các quyết định thiết kế khác nhau. Mỗi họ tối ưu cho một dạng truy cập: key-value cho tra cứu theo khoá, document cho đọc/ghi một tài liệu lồng nhau, wide-column cho ghi lớn theo khoá và thời gian, graph cho duyệt quan hệ nhiều bước. Đúng tinh thần [[One size fits all]]: chọn theo tải, không theo khẩu hiệu.

## Trực giác & ẩn dụ

Hãy nghĩ tới bốn cách **tổ chức hồ sơ trong văn phòng**:

- **Key-value** là tủ locker: có chìa khoá là lấy đúng ngăn, không cần biết bên trong có gì. Cực nhanh, nhưng không ai giúp bạn tìm "tất cả hồ sơ sinh năm 1990".
- **Document** là hồ sơ gom theo **một người**: mọi giấy tờ của người đó kẹp trong một bìa; lấy bìa là có cả câu chuyện, nhưng muốn thống kê xuyên hàng nghìn bìa thì phải lật nhiều.
- **Wide-column** là bảng chấm công khổng lồ: mỗi người một hàng, nhưng cột nào trống thì không tốn chỗ; ghi thêm cột mới không cần sửa cả bảng.
- **Graph** là bản đồ quan hệ: đi từ một người tới bạn bè của bạn bè bằng cách **lần theo mũi tên**, không phải tra lại toàn bộ danh sách mỗi bước.

Ẩn dụ lệch ở chỗ: trong hệ thật, "tủ" được chia trên nhiều máy, nên câu hỏi khó là dữ liệu nằm ở nút nào, đọc bản sao nào và khi hai bản sao lệch thì ai thắng — đó là vấn đề của [[Mô hình nhất quán]], không phải của mô hình dữ liệu.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Mô hình dữ liệu quyết định phép truy cập tự nhiên; denormalization đổi chỗ join bằng dư thừa | "Truy vấn chính của tôi có nằm trong mô hình này không?" |
| **Cấu trúc lưu trữ** | Hash map bền, JSON/BSON, sparse row + LSM-tree, adjacency list | "Đọc một mục là bao nhiêu bước, có phải quét không?" |
| **Phân tán** | Shard theo khoá, replica, quorum, anti-entropy; [[Mô hình nhất quán]] | "Khi mạng lỗi, hệ trả dữ liệu cũ hay từ chối?" |
| **Hệ thống** | Cache/session, hồ sơ linh hoạt, time-series/log, duyệt quan hệ | "Tải là đọc điểm, ghi nhiều, hay duyệt sâu?" |
| **Trong vault này** | Related: [[Cơ sở dữ liệu quan hệ]], [[Column store]], [[Lakehouse]], [[Mô hình nhất quán]] | Xem [[MOC - Cơ sở dữ liệu và Hệ phân tán]] |

## Giải trừu tượng: từ bốn cái tên xuống cấu trúc dữ liệu thật

**Key-value = ánh xạ bền.** Thao tác cốt lõi là `get(k)` và `put(k, v)` trên bảng băm hoặc cấu trúc log. Với bảng băm: `bucket = hash(k) mod m`; chi phí trung bình `O(1)` vì chỉ cần đi tới bucket và so vài khoá. Không có khái niệm "quét theo điều kiện" trừ khi duyệt toàn bộ — mô hình này trả lời đúng một câu hỏi: *giá trị của khoá này là gì?*

**Document = cây JSON.** Một tài liệu là cấu trúc lồng `{id, name, items: [{sku, qty}], …}`. Đọc một tài liệu là lấy trọn cây theo khoá, nên **denormalization** (nhét `items` vào đơn hàng) giúp một lần đọc có đủ dữ liệu màn hình cần, thay vì join 3 bảng. Đánh đổi là khi `sku` đổi tên, mọi tài liệu chứa nó phải được cập nhật hoặc chấp nhận dữ liệu cũ — dư thừa là giá của việc bỏ join.

**Wide-column = map lồng thưa + LSM.** Có thể xem một hàng là `rowkey → (column → (timestamp → value))`, cột trống không tốn chỗ. Cơ chế ghi nhanh dựa trên **LSM-tree**:

1. Ghi trước vào WAL (bền), rồi vào **memtable** trong RAM (cấu trúc có thứ tự như skiplist) — chỉ là thao tác append + chèn vào RAM nên rất nhanh.
2. Khi memtable đầy, **flush** thành SSTable: file bất biến, đã sắp xếp theo khoá.
3. Đọc một khoá: nhìn memtable, rồi các SSTable từ mới tới cũ; **bloom filter** trên mỗi file giúp bỏ qua file chắc chắn không chứa khoá với xác suất false positive thấp — tiết kiệm phần lớn I/O.
4. Nền **compaction** gộp các SSTable, bỏ bản ghi bị ghi đè/xoá (tombstone), giữ số file nhỏ. Ghi nhiều thì nhanh vì append tuần tự, nhưng đọc có thể phải nhìn nhiều tầng và compaction gây **write amplification**: một byte logic có thể được viết lại nhiều lần khi gộp tầng.

Đây là lý do wide-column hợp time-series/log: ghi khổng lồ theo khoá và thời gian, còn đọc thường theo `rowkey + khoảng timestamp` nằm gọn trong một vùng đã sắp xếp.

**Graph = danh sách kề.** Mỗi nút lưu con trỏ/danh sách cạnh tới hàng xóm. Duyệt "bạn của bạn" là `neighbours(neighbours(u))`: từ một nút đi theo con trỏ tới nút kế, gọi là *index-free adjacency* — chi phí tỉ lệ với **số nút thật sự ghé**, không phải kích thước toàn bảng. Trong CSDL quan hệ, cùng truy vấn là join lặp trên bảng cạnh và phụ thuộc chỉ mục; khi độ sâu và fan-out lớn, số phép tra cứu tăng nhanh. Đổi lại, graph store không tự giỏi aggregate kiểu kho dữ liệu, và mô hình hoá quan hệ sai sẽ làm mọi thứ khó sửa.

**BASE và eventual consistency.** Khi hệ chọn sẵn sàng và mở rộng ngang, nó thường cho phép hai bản sao tạm khác nhau và hội tụ sau — xem [[Mô hình nhất quán]]. Đây là **quyết định về thứ tự quan sát**, không phải hệ quả bắt buộc của NoSQL: nhiều hệ NoSQL vẫn có giao dịch mạnh trên một tài liệu/khoá, và CSDL quan hệ cũng có thể chạy replica trễ.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế.)* Ứng dụng có 10 triệu đơn hàng, mỗi đơn 3–10 dòng hàng.

- **Quan hệ:** `orders JOIN order_items` mỗi lần mở đơn; cần chỉ mục `order_items(order_id)` (xem [[Chỉ mục (index, B-tree)]]).
- **Document:** lưu `items[]` trong tài liệu đơn; một `get(orderId)` trả cả cây. Khi đổi tên sản phẩm, các đơn cũ vẫn giữ tên cũ — nếu nghiệp vụ yêu cầu "hiển thị tên tại thời điểm mua", denormalization lại là **đúng**.
- **Wide-column/LSM:** ghi `rowkey = deviceId`, cột theo timestamp. Một giây có 10 000 điểm đo: mỗi điểm append WAL + chèn memtable, không ghi đè file cũ. Khi đọc `deviceId` trong 1 giờ, các bản ghi đã nằm cạnh nhau theo thứ tự khoá nên quét một vùng liên tiếp; bloom filter loại các SSTable không liên quan.
- **Graph:** truy vấn "ai trong mạng 3 bước của A dùng sản phẩm X" là ba lần mở rộng danh sách kề; nếu mỗi nút trung bình 20 cạnh, tập ghé tối đa cỡ `20 + 20² + 20³` — thấy ngay vì sao fan-out quyết định chi phí, và vì sao cần giới hạn độ sâu/chiến lược cắt tỉa.

## So sánh & phân biệt

| Họ | Câu hỏi tự nhiên | Cấu trúc cốt lõi | Điểm yếu chính |
|---|---|---|---|
| Key-value | Giá trị của khoá này? | Hash map/log bền | Không truy vấn theo thuộc tính |
| Document | Cho tôi cả tài liệu này | Cây JSON/BSON | Join/aggregate xuyên tài liệu khó |
| Wide-column | Ghi/đọc nhiều theo khoá + thời gian | Sparse row + LSM-tree | Đọc nhiều tầng, compaction |
| Graph | Duyệt quan hệ nhiều bước | Danh sách kề | Aggregate kiểu warehouse, mô hình hoá sai thì đắt |
| Quan hệ | Truy vấn khai báo trên nhiều bảng | Bảng + B-tree + optimizer | Join sâu, mở rộng ngang khó hơn |

## Ứng dụng trong vault & thực tế

- **Chọn theo truy vấn chính:** viết 3–5 truy vấn quan trọng nhất trước, rồi chọn họ có đường truy cập tự nhiên; không chọn vì "linh hoạt".
- **Khi cần nhiều mô hình:** polyglot persistence — cache key-value trước CSDL quan hệ, graph cho quan hệ, column store cho phân tích ([[Column store]], [[Lakehouse]]).
- **Vận hành LSM:** theo dõi compaction, tombstone, write amplification và độ trễ đọc khi số SSTable tăng.
- **Đánh giá nhất quán:** [[Mô hình nhất quán]], [[Lý thuyết CAP]], [[ACID]] — quyết định nghiệp vụ chịu được dữ liệu cũ bao lâu.
- **Trong vault:** [[One size fits all]], [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]], [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"NoSQL nhanh hơn SQL."** Nhanh ở truy vấn được thiết kế cho nó; truy vấn ngoài mô hình có thể chậm hơn nhiều.
- **"Schemaless nghĩa là không cần thiết kế."** Schema chỉ chuyển từ CSDL sang ứng dụng; không có quy ước thì dữ liệu cũ/mới khó đọc.
- **"Denormalize hết cho đỡ join."** Dư thừa làm chi phí cập nhật và mâu thuẫn tăng; phải biết bản nào là nguồn sự thật.
- **"Eventual consistency là lỗi."** Đó là lựa chọn đánh đổi; vấn đề là ứng dụng có chịu được và có luật hội tụ rõ không.
- **"Graph tốt cho mọi quan hệ."** Quan hệ đơn giản vẫn nên dùng bảng + chỉ mục; graph chỉ đáng khi duyệt sâu/biến đổi hình dạng truy vấn.

Câu hỏi tự kiểm: (1) Ba truy vấn quan trọng nhất của bạn là gì, mô hình nào phục vụ tự nhiên? (2) Đọc một mục phải chạm bao nhiêu file/nút? (3) Khi hai bản sao khác nhau, ứng dụng chọn giá trị nào và vì sao?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Cơ sở dữ liệu quan hệ]], [[Column store]], [[Lakehouse]], [[Mô hình nhất quán]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Column store]]
- [[Lakehouse]]
- [[Mô hình nhất quán]]
- [[One size fits all]]
- [[ACID]]
- [[Chỉ mục (index, B-tree)]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/NoSQL>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
