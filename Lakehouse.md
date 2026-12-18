---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180020"
name: "Lakehouse"
skos:prefLabel: "Lakehouse"
skos:altLabel:
  - "Data lakehouse"
  - "Hồ dữ liệu hợp nhất"
skos:definition: "Kiến trúc dữ liệu kết hợp hồ dữ liệu (data lake) với khả năng quản trị và giao dịch của kho dữ liệu (data warehouse), dựa trên định dạng bảng mở như Delta Lake, Apache Iceberg hoặc Hudi."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Column store]]"
  - "[[NoSQL]]"
  - "[[Stream processing]]"
  - "[[ACID]]"
dateCreated: "2026-12-17T18:00:20+07:00"
dateModified: "2026-12-19T08:40:00+07:00"
inLanguage: "vi"
keywords:
  - lakehouse
  - data-lake
  - iceberg
  - delta-lake
tags:
  - lakehouse
  - data-lake
  - iceberg
  - delta-lake
source: "https://en.wikipedia.org/wiki/Data_lake"
creativeWorkStatus: "growing"
---

# Lakehouse

## Định nghĩa cốt lõi (Definition)

**Lakehouse** là kiến trúc dữ liệu giữ **lưu trữ rẻ của data lake** (object storage như S3/ADLS, định dạng mở) nhưng bổ sung **lớp quản trị bảng của data warehouse**: giao dịch ACID trên bảng, schema và schema evolution, time travel, kiểm soát phiên bản và tối ưu truy vấn. Nền tảng là các **định dạng bảng mở** như Delta Lake, Apache Iceberg hoặc Hudi, với dữ liệu thường ở dạng cột (Parquet/ORC).

Về bản chất, lakehouse giải quyết một vấn đề cụ thể: data lake thuần chỉ là "đống file", nên không có cam kết giao dịch — ghi dở có thể làm người đọc thấy dữ liệu nửa vời, cập nhật khó, xoá theo quyền riêng tư khó. Lớp định dạng bảng biến tập file thành **bảng có lịch sử phiên bản**, nhờ đó cùng một dữ liệu phục vụ batch/BI, [[Stream processing]] và machine learning mà không phải sao chép qua lại giữa lake và warehouse.

## Trực giác & ẩn dụ

Hãy nghĩ tới **kho sách của thư viện**. Data lake thuần là kho chứa sách theo hộp: ai cũng có thể bỏ hộp vào, rẻ và chứa được nhiều, nhưng không ai biết chắc bản nào mới nhất, và khi một người đang xếp lại hộp thì người khác có thể cầm nhầm. Warehouse là phòng đọc có thủ thư: mọi sách có mã, mượn trả có sổ, nhưng xây phòng đắt và sách phải theo chuẩn.

Lakehouse là **kho rẻ tiền nhưng có sổ biên bản của thủ thư**: mỗi lần thêm/bớt hộp đều ghi một dòng vào sổ. Người đọc chỉ cần nhìn sổ để biết "kho ở phiên bản này gồm những hộp nào"; muốn xem kho tuần trước thì lật sổ về trang cũ. Ẩn dụ lệch ở chỗ: sổ biên bản cũng là file trên object storage, và việc hai người cùng ghi một dòng phải được dàn xếp bằng cơ chế đồng thuận của nền tảng lưu trữ — nếu nền không hỗ trợ điều kiện ghi an toàn, lớp bảng phải có cách xử lý riêng.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Bảng = tập file + log hành động; snapshot là hàm của tiền tố log, tương tự [[Event Sourcing]] | "Trạng thái bảng có dựng lại được từ log không?" |
| **Định dạng dữ liệu** | Parquet/ORC theo [[Column store]]: row-group, zone map, nén cột | "File nào phải đọc, block nào bị prune?" |
| **Giao dịch** | Optimistic concurrency: ghi file mới + bản ghi log, commit nếu phiên bản không đổi | "Hai writer cùng lúc thì ai thắng, người đọc thấy gì?" |
| **Vận hành** | Compaction file nhỏ, partition theo cột, vacuum bản cũ, time travel | "Số file và kích thước có làm chậm truy vấn không?" |
| **Trong vault này** | Related: [[Column store]], [[NoSQL]], [[Stream processing]], [[ACID]] | Xem [[MOC - Cơ sở dữ liệu và Hệ phân tán]] |

## Giải trừu tượng: từ "bảng trên data lake" xuống file và dòng log

**Tầng cấu trúc cơ bản.** Một bảng lakehouse gồm hai phần: **các file dữ liệu** (Parquet) và **transaction log**. Log là chuỗi bản ghi hành động theo phiên bản:

```
v0: { add: [A.parquet, B.parquet], schema: (id, country, amount) }
v1: { add: [C.parquet], remove: [A.parquet] }
v2: { add: [D.parquet] }
```

Snapshot tại phiên bản `k` là tập file xác định bởi phép gập: bắt đầu từ rỗng, duyệt log tới `k`, thêm các `add`, bỏ các `remove`. Đây chính là cùng mô hình fold với [[Event Sourcing]]: **log là nguồn sự thật, tập file hiện tại là hình chiếu**. Time travel chỉ là tính snapshot ở một `k` khác, không cần sao chép dữ liệu.

**Tầng giao dịch.** Khi ghi, writer tạo file mới rồi thêm một bản ghi log. Với optimistic concurrency: writer đọc phiên bản hiện tại `v`, chuẩn bị thay đổi, và chỉ commit nếu phiên bản vẫn là `v`; nếu người khác đã ghi `v+1` trước, writer phải đọc lại và thử lại. Người đọc luôn đọc một snapshot nguyên vẹn — không thấy trạng thái "đang ghi dở". Atomicity của một lần ghi nằm ở chỗ **một bản ghi log duy nhất quyết định tập file được thấy**, chứ không phải ghi đè file cũ.

**Tầng cắt tỉa I/O.** Truy vấn được tối ưu ở hai lớp:

1. **File pruning:** metadata log/partition cho biết mỗi file thuộc partition nào và thống kê min/max theo cột. Truy vấn `country = 'VN'` có thể loại toàn bộ file không chứa 'VN' trước khi mở.
2. **Block pruning:** bên trong file Parquet, zone map min/max của row-group loại tiếp các block, rồi mới giải nén cột cần thiết — đúng cơ chế [[Column store]].

**Tầng chi phí vận hành.** Vì mỗi lần ghi tạo file mới, ghi nhỏ lẻ sinh **nhiều file nhỏ**. Chi phí truy vấn không chỉ là byte đọc mà còn là số lần mở file, list object và metadata: `cost ≈ bytes + c·(số file)` với `c` là chi phí cố định mỗi file. Compaction gộp nhiều file nhỏ thành file lớn; vacuum xoá file không còn được snapshot nào tham chiếu sau thời hạn giữ. Nếu bỏ hai việc này, "bảng có ACID" vẫn chậm dần theo thời gian.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế.)* Bảng bán hàng có 3 phiên bản như log ở trên.

- **Đọc tại v0:** tập file `{A, B}`. Truy vấn tổng amount chỉ mở hai file.
- **Đọc tại v1:** `{B, C}` — A bị remove, C được thêm. Người đọc đang giữ snapshot v0 vẫn đọc `{A, B}` bình thường, không bị ảnh hưởng bởi writer.
- **Đọc tại v2:** `{B, C, D}`.
- **Hai writer cùng lúc:** W1 và W2 đều đọc `v1`. W1 commit trước thành `v2`; W2 khi commit thấy phiên bản đã là `v2` nên phải đọc lại tập file hiện tại rồi mới quyết định ghi `v3`. Không có trường hợp người đọc thấy nửa W1 nửa W2.
- **File nhỏ:** nếu mỗi phút [[Stream processing]] ghi một file 1 MB, sau một ngày có 1 440 file; truy vấn phải mở hàng nghìn file dù tổng dữ liệu chỉ ~1,4 GB. Compaction gộp thành vài file lớn hàng trăm MB, giảm số lần mở và chi phí metadata.

Về **xoá dữ liệu cá nhân**: vì snapshot cũ vẫn tham chiếu file cũ, "xoá" logic bằng remove khỏi log chưa đủ nếu yêu cầu xoá vật lý — cần viết lại file không chứa bản ghi đó, rồi vacuum theo chính sách giữ. Đây là điểm người mới hay bỏ sót khi nói "lake có time travel".

## So sánh & phân biệt

| Tiêu chí | **Lakehouse** | Data lake thuần | Data warehouse |
|---|---|---|---|
| Lưu trữ | Object storage rẻ, định dạng mở | Object storage, tập file | Lưu trữ của hệ kho, thường đóng |
| Giao dịch/schema | Có, qua transaction log | Hầu như không | Rất mạnh, tích hợp sẵn |
| Đa dạng tải | BI + ML + streaming trên cùng dữ liệu | Tốt cho lưu thô, khó quản trị | Mạnh BI, yếu dữ liệu phi cấu trúc |
| Chi phí vận hành | Compaction/vacuum/metadata | Thấp lúc đầu, nợ dữ liệu sau | Cao về hạ tầng/licence |
| Time travel | Theo phiên bản log | Phải tự giữ bản sao | Tuỳ hệ, thường giới hạn |

Lakehouse không phải "warehouse mới": nó là **lớp quản trị bảng trên lưu trữ mở**. Và nó không thay [[NoSQL]] cho tải giao dịch điểm; lakehouse chủ yếu phục vụ phân tích và dữ liệu lớn.

## Ứng dụng trong vault & thực tế

- **Một nguồn cho nhiều tải:** BI đọc snapshot ổn định, ML đọc cùng file, streaming ghi thêm — tránh sao chép lake ↔ warehouse.
- **Thiết kế partition:** chọn cột partition theo truy vấn (ngày, vùng), tránh quá nhiều partition nhỏ; kết hợp zone map để pruning hiệu quả.
- **Vận hành bắt buộc:** compaction định kỳ, vacuum theo chính sách giữ, kiểm soát schema evolution để reader cũ không gãy.
- **Liên hệ:** [[ACID]] (nguyên tử và độ bền ở tầng bảng), [[Event Sourcing]] (log → snapshot), [[Stream processing]] (nguồn ghi liên tục), [[Column store]] (định dạng file).
- **Trong vault:** [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Có Parquet là có lakehouse."** Parquet chỉ là định dạng file; bảng có transaction log và quản trị phiên bản mới tạo nên lakehouse.
- **"Ghi vào object storage là tự ACID."** Cần log + cơ chế commit; ghi file rồi hy vọng người đọc không thấy dở là không đủ.
- **"Time travel giải quyết xoá dữ liệu cá nhân."** Snapshot cũ giữ file cũ; xoá thật cần viết lại và vacuum.
- **"Càng nhiều file nhỏ càng linh hoạt."** Chi phí mở file và metadata sẽ áp đảo lợi ích; compaction là việc bắt buộc.
- **"Lakehouse thay mọi CSDL."** Tải giao dịch điểm vẫn cần row store/OLTP; lakehouse tối ưu phân tích.

Câu hỏi tự kiểm: (1) Snapshot của bảng được xác định bằng cách nào từ log? (2) Hai writer cùng commit thì điều gì ngăn dữ liệu lẫn nhau? (3) Hôm nay bảng có bao nhiêu file, trung bình bao lớn, và truy vấn mở bao nhiêu file?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Column store]], [[NoSQL]], [[Stream processing]], [[ACID]]

## Liên kết trong vault

- [[Column store]]
- [[Stream processing]]
- [[ACID]]
- [[Event Sourcing]]
- [[NoSQL]]
- [[Cơ sở dữ liệu quan hệ]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Data_lake>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
