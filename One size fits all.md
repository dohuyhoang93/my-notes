---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180021"
name: "One size fits all"
skos:prefLabel: "One size fits all"
skos:altLabel:
  - "One Size Fits All"
  - "Một kiến trúc cho mọi nhu cầu"
skos:definition: "Luận điểm của Stonebraker và DeWitt (2004–2005) rằng không có một kiến trúc cơ sở dữ liệu duy nhất tối ưu cho mọi loại tải; hệ chuyên biệt (column store, stream, graph, vector) sẽ thắng ở từng phân khúc."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[Column store]]"
  - "[[NoSQL]]"
dateCreated: "2026-12-17T18:00:21+07:00"
dateModified: "2026-12-19T08:41:00+07:00"
inLanguage: "vi"
keywords:
  - one-size-fits-all
  - database-architecture
  - polyglot-persistence
tags:
  - one-size-fits-all
  - database-architecture
  - polyglot-persistence
source: "https://en.wikipedia.org/wiki/Database"
creativeWorkStatus: "growing"
---

# One size fits all

## Định nghĩa cốt lõi (Definition)

**"One size fits all"** là luận điểm của Michael Stonebraker và David DeWitt (2004–2005) rằng **không tồn tại một kiến trúc CSDL duy nhất tối ưu cho mọi loại tải**. Hệ thống được thiết kế cho một dạng truy cập sẽ thắng hệ đa dụng ở chính phân khúc đó: [[Column store]] cho phân tích quét lớn, [[Stream processing]] cho độ trễ thấp, graph store cho duyệt quan hệ, vector store cho tìm kiếm tương tự.

Đây là phản đề với thời kỳ "một RDBMS làm mọi thứ" của thập niên 1990. Hệ quả kiến trúc là **polyglot persistence**: dùng nhiều engine chuyên biệt cho các phần việc khác nhau, đồng bộ qua log/ETL. Nhưng luận điểm không phải khẩu hiệu "cứ chọn nhiều hệ": nó là một bài toán **chi phí theo hỗn hợp tải** — có trường hợp một hệ đa dụng tốt vẫn thắng vì chi phí tích hợp, vận hành và đồng bộ của việc tách hệ rất lớn.

## Trực giác & ẩn dụ

Hãy nghĩ tới **xe cộ trong một công ty logistics**. Xe tải nặng tối ưu chở pallet đường dài, xe máy tối ưu giao tài liệu trong phố, xe nâng tối ưu trong kho. Một chiếc xe "làm được cả ba" sẽ phải thỏa hiệp: không nhanh trong phố, không chở nặng được, không luồn lách trong kho chật. Nhưng nếu công ty chỉ có vài chuyến mỗi tuần, mua ba xe chuyên dụng là lãng phí — chi phí bãi, bảo trì, tài xế có thể lớn hơn lợi ích.

Ẩn dụ khớp ở chỗ **chuyên biệt đổi lấy hiệu năng trong miền hẹp**, và chi phí sở hữu nhiều phương tiện là thật. Nó lệch ở chỗ: phần mềm không hao mòn như xe, nhưng lại phát sinh **chi phí đồng bộ dữ liệu** — hai "xe" phải chở cùng một hàng hoá tới đúng nơi, đúng lúc, không mâu thuẫn; đây là phần khó nhất của polyglot persistence.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Chi phí là hàm của hỗn hợp thao tác, không phải của "hệ nhanh/chậm" trừu tượng | "Tải của tôi gồm những thao tác nào, tần suất ra sao?" |
| **Kiến trúc** | Layout và cơ chế quyết định chi phí từng thao tác: row/column, B-tree/LSM, cửa sổ stream, danh sách kề | "Thao tác nào chiếm phần lớn chi phí?" |
| **Hỗn hợp hệ thống** | Polyglot persistence: engine chuyên biệt + đồng bộ log/ETL | "Đồng bộ chậm bao lâu, mâu thuẫn xử lý thế nào?" |
| **Tổ chức/vận hành** | Số hệ phải vận hành, chuyên môn, giám sát, sao lưu | "Chi phí tích hợp có nhỏ hơn lợi ích chuyên biệt không?" |
| **Trong vault này** | Broader: [[Cơ sở dữ liệu quan hệ]]; related: [[Column store]], [[NoSQL]] | Xem [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] |

## Giải trừu tượng: từ khẩu hiệu xuống hàm chi phí của hỗn hợp tải

**Tầng mô hình toán.** Viết một tải `W` như tập các thao tác với tần suất: `W = {(op_i, f_i)}`, trong đó `f_i` là số lần thực hiện `op_i` trong một đơn vị thời gian. Với kiến trúc `A`, mỗi thao tác có chi phí `c_A(op_i)` (thời gian, I/O, CPU). Chi phí tổng:

```
Cost_A(W) = Σ_i f_i · c_A(op_i)
```

Không có khái niệm "A nhanh" tuyệt đối: chỉ có `Cost_A(W)` so với `Cost_B(W)` trên **cùng** `W`. Chuyên biệt thắng khi tồn tại thao tác trội `op*` sao cho `c_A(op*) ≫ c_B(op*)` và `f_op*` đủ lớn để chi phối tổng.

**Tầng con số minh hoạ.** Giả sử một hệ phải xử lý hai thao tác: ghi đơn (`write`, 10 000 lần/ngày) và báo cáo quét toàn bảng (`scan`, 10 lần/ngày). So sánh hai kiến trúc với chi phí tường minh (đơn vị tuỳ ý):

| Kiến trúc | `c(write)` | `c(scan)` | `Cost` |
|---|---:|---:|---:|
| Row store | 1 | 10 000 | `10 000·1 + 10·10 000 = 110 000` |
| Column store | 100 | 50 | `10 000·100 + 10·50 = 1 000 500` |

Row store thắng vì ghi trội. Nếu tải đảo lại — `write` 10 lần/ngày, `scan` 1 000 lần/ngày:

- Row store: `10·1 + 1 000·10 000 = 10 000 010`
- Column store: `10·100 + 1 000·50 = 51 000`

Column store thắng gần 200 lần. Cùng hai hệ, kết luận đảo chiều chỉ vì **hỗn hợp tần suất đổi** — đây là toàn bộ nội dung toán học của "one size fits all".

**Tầng chi phí tách hệ.** Giả sử tách thành hai engine chuyên biệt cho hai thao tác trên. Chi phí thật là:

```
Cost_tách = Cost_ghi(row) + Cost_quét(column) + Cost_đồng_bộ + Cost_vận_hành_thêm
```

`Cost_đồng_bộ` gồm ETL/CDC, độ trễ dữ liệu (OLAP thấy dữ liệu cũ hơn OLTP), xử lý mâu thuẫn khi hai hệ ghi khác nhau; `Cost_vận_hành_thêm` gồm giám sát, backup, chuyên môn. Chỉ tách khi **phần tiết kiệm từ chuyên biệt lớn hơn hai khoản này**. Nếu `scan` chỉ chạy vài lần mỗi tuần, thêm một column store có thể không bao giờ hoàn vốn dù mỗi lần quét nhanh hơn 200 lần.

**Tầng cấu trúc tạo chênh lệch.** Vì sao `c_A(op)` khác nhau nhiều đến thế? Vì các kiến trúc thay **phép toán cơ bản**: row store đọc hàng liên tiếp, column store chỉ đọc mảng cột (xem công thức `N·S` vs `N·s_k` trong [[Column store]]); B-tree tra `O(log_fanout N)` page, LSM ghi append tuần tự và trả bằng compaction ([[NoSQL]]); stream duy trì trạng thái theo cửa sổ thay vì quét lại lịch sử ([[Stream processing]]). Chênh lệch **bậc** chi phí, không phải vài phần trăm tối ưu nhỏ — đó là lý do chuyên biệt thắng được hệ đa dụng.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế.)* Một nền tảng bán hàng có ba tải: đặt đơn (OLTP), dashboard tổng hợp (OLAP), và cảnh báo tồn kho theo phút (stream).

1. **Viết tải:** OLTP 5 000 ghi/phút; dashboard 50 truy vấn quét/giờ; cảnh báo cần kết quả trong vài giây.
2. **Chọn theo chi phí trội:** row store cho OLTP (ghi điểm, giao dịch), [[Column store]] cho dashboard (quét ít cột), [[Stream processing]] cho cảnh báo (cửa sổ + watermark).
3. **Đồng bộ:** CDC từ OLTP sang column store theo lô 5 phút; stream đọc trực tiếp log sự kiện. Nếu dashboard yêu cầu "số liệu tới giây hiện tại", độ trễ 5 phút là vi phạm nghiệp vụ — khi đó chi phí đồng bộ phải được thiết kế lại, không phải cố tăng tốc truy vấn.
4. **Phản ví dụ:** nếu dashboard chỉ 2 báo cáo mỗi tuần và dữ liệu vài trăm nghìn hàng, thêm column store + pipeline CDC có thể đắt hơn lợi ích; giữ một hệ và thêm chỉ mục/materialized view rẻ hơn.

Bài học: "one size fits all" không bảo bạn **phải** tách; nó bảo bạn **đừng mặc định một hệ là tối ưu cho mọi thứ**, và hãy chứng minh bằng hàm chi phí trước khi chọn.

## So sánh & phân biệt

| Tiêu chí | **Một hệ đa dụng** | **Polyglot persistence** | Một hệ đa dụng có mở rộng chuyên biệt |
|---|---|---|---|
| Chi phí tải trội | Có thể cao nếu thao tác trội không hợp kiến trúc | Thấp ở từng phân khúc | Trung bình, tuỳ extension |
| Đồng bộ dữ liệu | Không cần | Cần CDC/ETL, có độ trễ | Trong cùng hệ, ít hơn |
| Vận hành | Ít hệ, đơn giản | Nhiều hệ, nhiều chuyên môn | Vừa phải |
| Khi hợp | Tải cân bằng hoặc nhỏ | Thao tác trội chênh bậc lớn | Muốn giữ mô hình chung nhưng cần tải mới |

Đây cũng là cách đọc lịch sử PostgreSQL: thay vì bị thay thế, nó bổ sung JSONB, columnar/vector extension để giữ vai trò mặc định — một chiến lược "đa dụng + chuyên biệt hoá dần" thay vì chọn một cực.

## Ứng dụng trong vault & thực tế

- **Quy trình chọn hệ:** viết 3–5 thao tác trội, ước lượng `f_i` và `c_A(op_i)`, rồi mới so sánh engine; tránh chọn theo danh tiếng.
- **Khi tách hệ:** thiết kế đồng bộ trước (độ trễ chấp nhận, nguồn sự thật, xử lý mâu thuẫn), rồi mới đo hiệu năng từng engine.
- **Liên hệ:** [[Column store]], [[NoSQL]], [[Stream processing]], [[Lakehouse]], [[Query optimizer]] (tối ưu trong một hệ vẫn cần thiết dù đa dụng).
- **Nguồn ngữ cảnh:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] — Stonebraker nói về các thế hệ kiến trúc và lý do chuyên biệt.
- **Trong vault:** [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Chuyên biệt luôn thắng."** Chỉ thắng khi thao tác trội chênh bậc chi phí và chi phí tách hệ nhỏ hơn lợi ích.
- **"Polyglot persistence là hiện đại nên phải làm."** Mỗi hệ thêm là một nguồn lỗi đồng bộ và gánh vận hành; tách vì số liệu, không vì trào lưu.
- **"Hệ X nhanh hơn hệ Y."** Phải nói rõ trên tải nào, với hỗn hợp thao tác nào; nếu không thì câu so sánh vô nghĩa.
- **"Đồng bộ là chi tiết kỹ thuật nhỏ."** Độ trễ và mâu thuẫn đồng bộ có thể làm sai nghiệp vụ dù từng engine rất nhanh.

Câu hỏi tự kiểm: (1) Ba thao tác chiếm nhiều chi phí nhất của bạn là gì, tần suất bao nhiêu? (2) Kiến trúc hiện tại trả chi phí lớn nhất ở thao tác nào, vì sao? (3) Nếu tách hệ, tổng chi phí sau khi cộng đồng bộ và vận hành có thật sự nhỏ hơn không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Cơ sở dữ liệu quan hệ]], [[Column store]], [[NoSQL]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Column store]]
- [[NoSQL]]
- [[Stream processing]]
- [[Lakehouse]]
- [[Query optimizer]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Database>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
