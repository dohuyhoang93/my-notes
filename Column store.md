---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180016"
name: "Column store"
skos:prefLabel: "Column store"
skos:altLabel:
  - "Columnar store"
  - "Column-oriented database"
  - "CSDL cột"
skos:definition: "Cách lưu dữ liệu theo cột thay vì theo hàng, cho phép nén tốt và chỉ đọc những cột cần thiết — phù hợp truy vấn phân tích (OLAP) quét nhiều bản ghi nhưng ít cột."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[One size fits all]]"
  - "[[Lakehouse]]"
  - "[[Stream processing]]"
dateCreated: "2026-12-17T18:00:16+07:00"
dateModified: "2026-12-19T08:30:00+07:00"
inLanguage: "vi"
keywords:
  - column-store
  - olap
  - columnar
  - data-warehouse
tags:
  - column-store
  - olap
  - columnar
  - data-warehouse
source: "https://en.wikipedia.org/wiki/Column-oriented_DBMS"
creativeWorkStatus: "growing"
---

# Column store

## Định nghĩa cốt lõi (Definition)

**Column store** là cách tổ chức dữ liệu trong đó các giá trị của **cùng một cột được lưu liên tiếp nhau**, thay vì mỗi bản ghi (hàng) nằm liên tiếp như row store. Với bảng `(id, country, amount, …)`, row store giữ `id₁,country₁,amount₁, id₂,country₂,amount₂, …`; column store giữ riêng mảng `id[]`, mảng `country[]`, mảng `amount[]`, và khôi phục hàng *i* bằng cách lấy phần tử thứ *i* của mỗi cột.

Hai lợi ích cấu thành: (1) **đọc ít hơn** — truy vấn chỉ chạm vài cột thì chỉ phải nạp những cột đó; (2) **nén tốt hơn** — giá trị cùng miền, cùng kiểu, thường lặp hoặc tăng dần nằm cạnh nhau nên các phương pháp dictionary, run-length, delta rất hiệu quả. Đánh đổi: ghi/cập nhật từng hàng lẻ đắt hơn vì phải chạm nhiều vùng lưu trữ; các hệ thường dùng batch insert, delta store hoặc LSM để giải quyết. Đây là minh chứng trung tâm cho [[One size fits all]]: không kiến trúc nào tối ưu cho mọi tải.

## Trực giác & ẩn dụ

Hãy nghĩ tới **sổ điểm danh của một trường học**. Row store là mỗi tờ ghi đầy đủ một học sinh: tên, lớp, điểm toán, điểm văn, địa chỉ. Nếu hiệu trưởng chỉ muốn tính điểm toán trung bình cả trường, bạn vẫn phải lật từng tờ và nhìn thấy mọi thông tin. Column store là **tách sổ thành nhiều cuốn theo môn**: cuốn điểm toán chỉ có danh sách điểm toán — lật một cuốn mỏng là xong, và vì toàn điểm từ 0–10 nên ghi nén rất gọn.

Ẩn dụ lệch ở chỗ: trên máy tính, chi phí không chỉ là "số trang lật" mà là **byte phải đọc từ đĩa lên RAM và từ RAM vào cache CPU**. Và khi cần ghép lại đầy đủ một học sinh (SELECT *), việc tách sổ trở thành bất lợi: phải đi nhiều cuốn cùng lúc.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Mô hình quan hệ vẫn nguyên; chỉ thay **layout vật lý** của cùng dữ liệu | "Kết quả truy vấn có đổi không? Chi phí I/O thay đổi thế nào?" |
| **Cấu trúc lưu trữ** | Mảng theo cột, row-group, zone map min/max, dictionary/RLE/delta | "Một block có bao nhiêu giá trị, nén còn bao nhiêu?" |
| **CPU & bộ nhớ** | Vectorised execution: lô giá trị vừa cache, vòng lặp đơn giản, SIMD; ít pointer chasing hơn row store | "Vòng lặp tổng hợp chạy trên mảng liên tiếp hay nhảy con trỏ?" |
| **Hệ thống** | OLAP/warehouse, lakehouse bảng cột (Parquet/ORC), delta store + merge cho ghi | "Tải là quét lớn ít cột hay đọc/ghi điểm?" |
| **Trong vault này** | Related: [[Cơ sở dữ liệu quan hệ]], [[One size fits all]], [[Lakehouse]], [[Stream processing]] | Xem [[MOC - Cơ sở dữ liệu và Hệ phân tán]] |

## Giải trừu tượng: từ "ít I/O hơn" xuống byte, trang và vòng lặp CPU

**Tầng phép toán cơ bản.** Cho bảng `N` hàng, `C` cột, kích thước hàng `S` byte (tổng mọi cột), và truy vấn chỉ dùng `k` cột có tổng kích thước `s_k` byte/hàng:

- **Row store:** phải đọc trọn hàng ⇒ `N · S` byte (bỏ qua chỉ mục đặc biệt).
- **Column store:** chỉ đọc `k` mảng cột ⇒ `N · s_k` byte, chưa nén.

Ví dụ: `N = 10^9`, `S = 1 000` byte, truy vấn cần 3 cột tổng `s_k = 48` byte. Row store đọc khoảng **1 TB**, column store khoảng **48 GB** — chênh hơn 20 lần trước khi nói tới nén. Đây là toàn bộ "phép màu" của column store: một phép đổi layout làm tử số của phép tính I/O nhỏ đi.

**Tầng nén.** Các thuật toán đều lợi dụng tính đồng nhất theo cột:

- **Dictionary encoding:** cột `country` có `NDV = 200` giá trị thì mỗi hàng chỉ cần mã `⌈log₂ 200⌉ = 8` bit thay vì chuỗi ký tự. Bảng tra `1 → 'VN'`, `2 → 'US'` lưu một lần.
- **Run-length encoding (RLE):** chuỗi `VN,VN,VN,US,US` thành `(VN,3),(US,2)` — càng nhiều đoạn lặp dài càng nén mạnh; sắp xếp theo cột ít biến thiên trước làm RLE hiệu quả hơn.
- **Delta encoding:** cột tăng dần như `timestamp` lưu giá trị đầu và các hiệu `t_{i+1} − t_i`, thường rất nhỏ nên đóng gói được nhiều giá trị hơn vào một từ máy.

Nén không chỉ giảm dung lượng: nó giảm **byte đi qua mọi tầng** — đĩa → RAM → cache → thanh ghi — nên vừa tiết kiệm I/O vừa tăng tốc vòng lặp.

**Tầng CPU.** Sau khi một block cột được giải nén vào mảng liên tiếp `v[0..m)`, phép tổng là:

```
sum = 0
for i in 0..m-1:
    if pred(v[i]): sum += v[i]
```

Mảng liên tiếp được nạp theo **cache line** 64 byte, prefetcher đoán được địa chỉ kế tiếp, và trình biên dịch có thể vector hoá bằng SIMD (cộng nhiều giá trị trong một thanh ghi). Row store với hàng nằm rải rác và con trỏ tới từng trường làm vòng lặp này thành chuỗi truy cập nhảy cóc — CPU chờ bộ nhớ nhiều hơn tính toán. **Vectorised execution** xử lý theo lô vài nghìn giá trị thay vì từng hàng một, giảm cả chi phí gọi hàm lẫn cache miss.

**Tầng cắt tỉa dữ liệu.** Mỗi row-group/block thường kèm **zone map** `(min, max)` cho cột. Khi truy vấn `amount > 1000`, block có `max(amount) = 800` bị bỏ qua hoàn toàn mà không cần đọc — đây là lý do dữ liệu được sắp xếp/cluster theo cột lọc càng tăng hiệu quả.

**Tầng ghi.** Cập nhật một hàng nghĩa là sửa `k` vị trí ở `k` mảng khác nhau, có thể phải viết lại block đã nén. Vì vậy nhiều hệ dùng **delta store**: bản ghi mới đi vào vùng row-oriented nhỏ, định kỳ merge vào vùng cột nén lớn. Ghi nhiều lẻ tải OLTP vẫn là điểm yếu cấu trúc, không phải chi tiết triển khai.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế.)* Bảng bán hàng 6 hàng: `country = [VN, VN, VN, US, US, VN]`, `amount = [100, 200, 150, 400, 250, 300]`, còn 97 cột khác.

1. **Dictionary:** `VN → 0`, `US → 1`; cột country chỉ còn mảng bit `[0,0,0,1,1,0]` — 6 bit thay vì 6 chuỗi.
2. **Zone map theo amount:** block này `min = 100`, `max = 400`. Truy vấn `amount > 500` loại block ngay, không đọc mảng amount.
3. **Truy vấn `SUM(amount) WHERE country = 'VN'`:** chỉ nạp 2 cột. Quét mảng country, lấy vị trí `{0,1,2,5}`, cộng `100 + 200 + 150 + 300 = 750`. Vòng lặp chạy trên hai mảng liên tiếp, không đụng 97 cột kia.
4. **Cập nhật một hàng:** sửa `amount` của hàng 1 từ 200 thành 250 nghĩa là sửa mảng amount và zone map nếu cần; nếu block đã nén RLE/delta, phải giải nén–sửa–nén lại. Với hàng triệu cập nhật lẻ mỗi ngày, delta store gom chúng lại và merge theo lô để tránh viết lại block liên tục.

## So sánh & phân biệt

| Tiêu chí | **Column store** | Row store (OLTP) | Document store | Wide-column (LSM) |
|---|---|---|---|---|
| Layout | Mảng theo cột | Hàng liên tiếp | JSON/BSON theo tài liệu | Hàng thưa, SSTable theo khoá |
| Truy vấn mạnh | Quét lớn ít cột, aggregate | Đọc/ghi theo khoá, giao dịch | Đọc cả tài liệu | Ghi nhiều, đọc theo khoá |
| Nén | Rất tốt (dictionary/RLE/delta) | Thường kém hơn | Theo tài liệu | Theo block |
| Ghi/cập nhật lẻ | Yếu, cần delta/batch | Mạnh | Trung bình | Mạnh nhờ LSM |
| Ví dụ tải | Báo cáo, phân tích | Đơn hàng, tài khoản | Hồ sơ linh hoạt | Time-series, log lớn |

Column store không thay [[Chỉ mục (index, B-tree)]]: B-tree tối ưu **tìm điểm**, column store tối ưu **quét tập lớn**. Trong lakehouse, định dạng cột như Parquet/ORC cộng thêm metadata thống kê chính là cách đưa tư tưởng này xuống file — xem [[Lakehouse]].

## Ứng dụng trong vault & thực tế

- **Chọn theo tải:** dashboard/báo cáo quét nhiều hàng ít cột → column store; giao dịch điểm → row store; hỗn hợp thì cân nhắc hai vùng hoặc HTAP.
- **Thiết kế bảng cột:** sắp xếp/cluster theo cột lọc thường dùng để zone map phát huy; chọn kiểu dữ liệu nhỏ, tránh chuỗi dài khi dictionary hoá được.
- **Đo đúng chỗ:** so byte đọc được, số block bị prune và thời gian vòng lặp tổng hợp, không chỉ "cảm giác nhanh".
- **Liên hệ:** [[One size fits all]] (Stonebraker: hệ chuyên biệt thắng ở tải của nó), [[Stream processing]] (đưa dữ liệu liên tục vào vùng cột theo lô), [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]].
- **Trong vault:** [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Column store luôn nhanh hơn."** Với `SELECT *` theo khoá hoặc ghi điểm, nó thường thua row store.
- **"Nén chỉ để tiết kiệm đĩa."** Nén còn giảm I/O và cache miss, đôi khi cho phép tính trực tiếp trên dữ liệu nén.
- **"Không cần quan tâm thứ tự dữ liệu."** Zone map chỉ phát huy khi min/max của block loại được truy vấn; dữ liệu ngẫu nhiên làm pruning kém hiệu quả.
- **"Cập nhật như row store là được."** Sửa lẻ trên block nén rất đắt; cần delta/batch và chiến lược merge.
- **"Cứ chuyển bảng sang Parquet là xong."** Layout chỉ là một phần; cách partition, sắp xếp và kích thước file quyết định phần lớn hiệu quả.

Câu hỏi tự kiểm: (1) Truy vấn của bạn đọc bao nhiêu byte nếu đổi layout, tính từ `N`, `S`, `s_k`? (2) Block nào bị zone map loại? (3) Tải ghi của bạn là lẻ từng hàng hay theo lô — có cần delta store không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Cơ sở dữ liệu quan hệ]], [[One size fits all]], [[Lakehouse]], [[Stream processing]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[One size fits all]]
- [[Lakehouse]]
- [[Stream processing]]
- [[Chỉ mục (index, B-tree)]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Column-oriented_DBMS>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
