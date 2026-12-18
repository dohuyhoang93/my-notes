---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180014"
name: "Query optimizer"
skos:prefLabel: "Query optimizer"
skos:altLabel:
  - "Query planner"
  - "Bộ tối ưu truy vấn"
skos:definition: "Thành phần của hệ quản trị cơ sở dữ liệu chọn kế hoạch thực thi cho một truy vấn khai báo: thứ tự join, cách truy cập bảng, dùng chỉ mục nào, thuật toán join nào — dựa trên thống kê và mô hình chi phí."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Chỉ mục (index, B-tree)]]"
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[One size fits all]]"
dateCreated: "2026-12-17T18:00:14+07:00"
dateModified: "2026-12-19T08:14:00+07:00"
inLanguage: "vi"
keywords:
  - query-optimizer
  - cost-based
  - query-plan
  - database
tags:
  - query-optimizer
  - cost-based
  - query-plan
  - database
source: "https://en.wikipedia.org/wiki/Query_optimization"
creativeWorkStatus: "growing"
---

# Query optimizer

## Định nghĩa cốt lõi (Definition)

**Query optimizer** là thành phần của hệ quản trị CSDL biến một truy vấn khai báo (SQL) thành **kế hoạch thực thi vật lý**: thứ tự join, cách truy cập từng bảng (quét tuần tự hay dùng chỉ mục), thuật toán join (nested loop, hash, merge), và vị trí đẩy các phép lọc/tính toán. Mục tiêu là chọn kế hoạch **rẻ nhất theo mô hình chi phí**, chứ không phải kế hoạch "đúng" — mọi kế hoạch hợp lệ đều cho cùng kết quả.

Đây là lý do mô hình quan hệ thắng trong thực tế: người dùng khai báo *cái gì cần*, máy quyết định *làm thế nào*. Optimizer hiện đại chủ yếu là **cost-based** (CBO): ước lượng số bộ (cardinality) qua thống kê và selectivity, gán chi phí cho từng phép toán, rồi tìm trong không gian kế hoạch bằng quy hoạch động, tham lam hoặc heuristic.

## Trực giác & ẩn dụ

Hãy nghĩ optimizer như **người lập lịch trình giao hàng**. Có nhiều cách đi: ghé kho trước hay ghé khách trước, đi đường tắt có phí cầu hay đường vòng, gom chuyến hay chạy lẻ. Người lập không chạy thử tất cả — họ **ước lượng** quãng đường, số kiện, giờ cao điểm rồi chọn phương án rẻ nhất. Nếu ước lượng sai (tưởng 10 kiện, thật 10 000 kiện), phương án "tối ưu" trở thành thảm hoạ.

Ẩn dụ khớp ở chỗ tối ưu dựa trên **mô hình**, không phải chạy thật. Nó lệch ở chỗ: optimizer phải quyết định trong mili giây, nên không thể thử mọi kế hoạch; và dữ liệu thay đổi liên tục khiến "bản đồ" (thống kê) cũ nhanh hơn ta tưởng. Bài học: kế hoạch xấu thường không phải vì optimizer "ngu", mà vì **đầu vào ước lượng đã sai**.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Đại số quan hệ: `σ` (chọn), `π` (chiếu), `⋈` (join); các phép biến đổi tương đương | "Hai kế hoạch này có cho cùng kết quả không?" |
| **Ước lượng** | Selectivity, histogram, số giá trị phân biệt (NDV), giả định độc lập | "Ước lượng bao nhiêu bộ sống sót sau mỗi phép lọc?" |
| **Không gian kế hoạch** | Thứ tự join `n!`, các thuật toán join, access path; quy hoạch động kiểu Selinger | "Cắt tỉa thế nào mà vẫn gần tối ưu?" |
| **Chi phí vật lý** | Page I/O, CPU trên mỗi bộ, sắp xếp ngoài, bộ nhớ hash, song song | "Chi phí theo page và bộ là bao nhiêu?" |
| **Trong vault này** | Broader: [[Cơ sở dữ liệu quan hệ]]; related: [[Chỉ mục (index, B-tree)]], [[One size fits all]] | Xem [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] |

## Giải trừu tượng: từ SQL xuống đại số quan hệ và phép cộng chi phí

**Tầng phép toán cơ bản.** SQL được dịch thành cây đại số quan hệ. Ví dụ `SELECT name FROM orders JOIN customers USING (cid) WHERE country = 'VN'` thành:

```
π_name( σ_country='VN'( orders ⋈_{orders.cid = customers.cid} customers ) )
```

Các **luật tương đương** cho phép đổi hình dạng cây mà không đổi kết quả: đẩy `σ` xuống dưới `⋈` khi điều kiện chỉ đụng một bảng (`σ( R ⋈ S ) ≡ σ(R) ⋈ S`), gộp các `π`, đổi chỗ join (tính giao hoán/kết hợp). Đẩy lọc xuống sớm hầu như luôn tốt vì làm **ít bộ hơn ở tầng dưới**.

**Tầng selectivity.** Selectivity của một vị từ là tỉ lệ bộ thoả điều kiện. Nếu bảng có `N` bộ và cột có `NDV` giá trị phân biệt, giả định phân bố đều: `sel(country = c) ≈ 1/NDV`. Số bộ sau lọc: `N' = N · sel`. Với join trên khoá ngoại, ước lượng thường gặp là `|R ⋈ S| ≈ |R|·|S| / max(NDV_R, NDV_S)` — tức chia cho số giá trị phân biệt lớn hơn của cột join.

**Tầng chi phí join.** Cho hai đầu vào `R` (ngoài) và `S` (trong):

- **Nested loop:** với mỗi bộ của `R`, duyệt tìm bộ khớp trong `S`. Không có chỉ mục: chi phí ~ `|R| × |S|` — cấp nhân, rất đắt khi cả hai lớn. Có chỉ mục trên `S`: chi phí ~ `|R| × (chi phí tra B-tree)`, thường chỉ vài page mỗi bộ — rất rẻ khi `R` nhỏ.
- **Hash join:** dựng bảng băm trên `S` (`O(|S|)`), rồi duyệt `R` và probe (`O(|R|)`): tổng ~ `|R| + |S|`, cộng chi phí spill nếu không vừa RAM.
- **Merge join:** nếu hai đầu đã có thứ tự theo khoá join, trộn hai đầu như merge sort: `O(|R| + |S|)` sau khi sắp xếp; nếu chưa sắp, cộng chi phí sort `O(n log n)` và I/O ngoài.

**Tầng tìm kế hoạch.** Với `n` bảng có `n!` thứ tự join tuyến tính và nhiều cây bushy hơn nữa, không thể liệt kê hết. Cách kinh điển (Selinger): quy hoạch động theo tập con — tính kế hoạch tốt cho mọi tập `{R_i}`, rồi mở rộng thêm một bảng, giữ lại kế hoạch rẻ nhất cho mỗi tập (và cho mỗi thứ tự có ích, "interesting order"). Chi phí tìm kiếm tăng theo cấp số nhưng vẫn khả thi với cắt tỉa và heuristic.

**Điểm gãy của mô hình.** Giả định **độc lập** giữa các cột và **phân bố đều** là hai nơi sai nhiều nhất: `country = 'VN' AND city = 'HN'` không độc lập (mọi 'HN' đều thuộc 'VN'), nên nhân hai selectivity sẽ ước lượng quá nhỏ; dữ liệu lệch (skew) khiến `1/NDV` sai nặng. Ước lượng sai ở tầng lá bị **nhân dồn** qua mỗi join — sai 2 lần ở hai tầng liên tiếp có thể thành sai 4 lần, và optimizer chọn nhầm thuật toán.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số đơn giản hoá.)* Bảng `orders` có `N = 1 000 000` bộ, `customers` có `10 000` bộ. Lọc `country = 'VN'` với `NDV(country) = 100`.

1. **Ước lượng sau lọc:** `sel = 1/100`, `orders' ≈ 10 000` bộ.
2. **Nested loop không chỉ mục:** `10 000 × 10 000 = 10^8` lần so khớp — loại ngay.
3. **Hash join:** dựng hash trên `customers` (10 000 bộ, vừa RAM), duyệt 10 000 đơn hàng: tổng cỡ 20 000 thao tác — rẻ.
4. **Nested loop có chỉ mục trên `customers(cid)`:** mỗi đơn hàng tra B-tree khoảng 3 page: `10 000 × 3 = 30 000` page đọc — có thể chậm hơn hash join nếu page không cache.

Nếu thống kê cũ khiến optimizer tưởng `orders' = 10` bộ (thay vì 10 000), nó có thể chọn nested loop vì "chỉ 10 lần tra" — và thực tế trả giá 30 000 page. Cách chữa: làm mới thống kê, dùng histogram cho cột lệch, xem `EXPLAIN ANALYZE` để so **ước lượng vs thực tế** trên từng nút, và nếu cần thì thêm chỉ mục đúng hoặc extended statistics cho cột tương quan.

## So sánh & phân biệt

| Tiêu chí | **Cost-based (CBO)** | Rule-based (RBO) | Adaptive / re-optimization |
|---|---|---|---|
| Căn cứ chọn | Chi phí ước lượng từ thống kê | Luật cố định (vd. luôn ưu tiên chỉ mục) | Số liệu đo trong lúc chạy |
| Điểm mạnh | Linh hoạt theo dữ liệu | Đơn giản, dự đoán được | Tự sửa khi ước lượng sai |
| Điểm yếu | Sai khi thống kê sai | Dễ chọn kế hoạch tồi trên dữ liệu mới | Phức tạp, chi phí giám sát |
| Khi hợp | Hầu hết hệ hiện đại | Hệ cũ, truy vấn đơn giản | Truy vấn lặp lại, dữ liệu biến động |

Optimizer cũng khác [[Chỉ mục (index, B-tree)]]: chỉ mục là **công cụ truy cập**, optimizer là **người quyết định có dùng công cụ đó không**. Và nó khác executor: optimizer chọn kế hoạch, executor chạy kế hoạch.

## Ứng dụng trong vault & thực tế

- **Đọc `EXPLAIN`:** so sánh số bộ ước lượng với thực tế từng nút là cách nhanh nhất tìm chỗ ước lượng sai.
- **Thiết kế chỉ mục:** xem [[Chỉ mục (index, B-tree)]]; thống kê tốt + chỉ mục đúng thường quan trọng hơn viết lại SQL.
- **Dữ liệu lệch/tương quan:** histogram, extended statistics, hoặc viết lại truy vấn để tránh giả định độc lập sai.
- **Kiến trúc hệ thống:** [[One size fits all]] — tranh luận của Stonebraker về việc một engine tối ưu chung có thắng các hệ chuyên biệt không; [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] đi sâu lịch sử này.
- **Trong vault:** [[Cơ sở dữ liệu quan hệ]], [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Optimizer chọn kế hoạch tối ưu tuyệt đối."** Nó chọn kế hoạch rẻ nhất *theo mô hình và không gian tìm được*, không phải tối ưu toàn cục chứng minh được.
- **"Cứ có chỉ mục là tốt."** Khi selectivity kém hoặc bảng nhỏ, seq scan có thể rẻ hơn; quyết định thuộc về chi phí.
- **"Viết lại SQL sẽ thay đổi kết quả tối ưu theo trực giác."** Optimizer làm việc trên đại số quan hệ; hai cách viết tương đương thường cho cùng kế hoạch.
- **"Lỗi chậm là do engine."** Phần lớn ca khó là ước lượng cardinality sai do thống kê cũ, skew hoặc cột tương quan.
- **"EXPLAIN đủ để kết luận."** Cần `EXPLAIN ANALYZE` hoặc số liệu chạy thật để so ước lượng với thực tế.

Câu hỏi tự kiểm: (1) Selectivity của từng vị từ trong truy vấn của bạn là bao nhiêu, dựa trên giả định gì? (2) Ước lượng và thực tế khác nhau ở nút nào đầu tiên? (3) Nếu ước lượng tăng 10 lần, kế hoạch có đổi thuật toán join không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Chỉ mục (index, B-tree)]], [[Cơ sở dữ liệu quan hệ]], [[One size fits all]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Chỉ mục (index, B-tree)]]
- [[One size fits all]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Query_optimization>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
