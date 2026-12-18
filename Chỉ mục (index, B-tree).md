---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180015"
name: "Chỉ mục (index, B-tree)"
skos:prefLabel: "Chỉ mục (index, B-tree)"
skos:altLabel:
  - "Index"
  - "B-tree"
  - "B+tree"
  - "Chỉ mục"
skos:definition: "Cấu trúc dữ liệu phụ giúp tìm bộ theo khoá mà không quét toàn bảng; B-tree/B+tree là dạng phổ biến vì giữ dữ liệu có thứ tự và hỗ trợ tìm kiếm khoảng, chèn, xoá trong O(log n)."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Cơ sở dữ liệu quan hệ]]"
skos:narrower: []
skos:related:
  - "[[Query optimizer]]"
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[Column store]]"
dateCreated: "2026-12-17T18:00:15+07:00"
dateModified: "2026-12-19T08:12:00+07:00"
inLanguage: "vi"
keywords:
  - index
  - b-tree
  - database
  - query-performance
tags:
  - index
  - b-tree
  - database
  - query-performance
source: "https://en.wikipedia.org/wiki/Database_index"
creativeWorkStatus: "growing"
---

# Chỉ mục (index, B-tree)

## Định nghĩa cốt lõi (Definition)

**Chỉ mục** là cấu trúc dữ liệu phụ, được duy trì song song với bảng, giúp tìm bộ theo khoá mà không phải quét toàn bộ bảng. **B-tree** — và biến thể phổ biến nhất **B+tree** — giữ các khoá có thứ tự trong một cây cân bằng nhiều nhánh, nên hỗ trợ cả tìm điểm (`=`) lẫn tìm khoảng (`BETWEEN`, `>`, `<`) với chi phí `O(log n)`, đồng thời chèn/xoá vẫn giữ cây cân bằng bằng tách/gộp nút.

Điểm mấu chốt không nằm ở chữ "cây" mà nằm ở **fan-out lớn**: mỗi nút chứa hàng trăm khoá, nên cây rất nông. B+tree đẩy toàn bộ dữ liệu (hoặc con trỏ tới dữ liệu) xuống **nút lá**, nối các lá thành danh sách liên kết; nút trong chỉ giữ khoá dẫn đường. Vì vậy quét khoảng chỉ cần đi xuống một lá rồi đi ngang, không phải leo lên xuống cây.

## Trực giác & ẩn dụ

Hãy nghĩ tới **mục lục và chỉ mục của một cuốn sách dày**. Muốn tìm "B-tree", bạn không đọc từ trang 1: bạn mở phần chỉ mục cuối sách (đã xếp alphabet), nhìn vài chữ cái đầu để thu hẹp, rồi nhảy tới trang. Chỉ mục tốn thêm giấy (dung lượng), và mỗi lần sửa nội dung sách bạn phải cập nhật lại chỉ mục (chi phí ghi).

B+tree còn giống **hệ thống bảng chỉ đường nhiều tầng**: biển quốc gia chỉ vài hướng lớn, biển tỉnh thu hẹp hơn, biển phường thu hẹp nữa; mỗi tầng loại bỏ phần lớn không gian tìm kiếm. Ẩn dụ lệch ở chỗ: trên đĩa, mỗi "tấm biển" là một **trang (page)** có kích thước cố định, và chi phí thật là **số trang phải đọc từ đĩa lên RAM**, không phải số phép so sánh. Đó là lý do cây nông thắng cây nhị phân cao.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Cây tìm kiếm cân bằng, bất biến thứ tự, độ cao `O(log n)` | "Vì sao cây luôn cân bằng sau chèn/xoá?" |
| **Cấu trúc dữ liệu** | Nút trong: khoá dẫn đường + con trỏ con; lá: khoá + dữ liệu/rowid, nối nhau | "Nút chứa tối đa bao nhiêu khoá, khi nào tách?" |
| **Trang đĩa & bộ nhớ** | Nút = page 4–16 KB; buffer pool cache page nóng trong RAM; chi phí đo bằng số lần đọc page | "Cần bao nhiêu lần I/O cho một tra cứu?" |
| **Hệ quản trị CSDL** | Heap table/clustered, covering index, composite index, thống kê cho [[Query optimizer]] | "Truy vấn này có dùng được chỉ mục không, có phải đọc lại bảng không?" |
| **Trong vault này** | Broader: [[Cơ sở dữ liệu quan hệ]]; related: [[Query optimizer]], [[Column store]] | Xem [[MOC - Cơ sở dữ liệu và Hệ phân tán]] |

## Giải trừu tượng: từ "O(log n)" xuống trang đĩa và phép so sánh

**Tầng phép toán cơ bản.** Một nút B-tree bậc *m* có từ `⌈m/2⌉ − 1` tới `m − 1` khoá (trừ gốc) và `k + 1` con trỏ con nếu có `k` khoá. Bất biến: trong nút, các khoá xếp tăng; với khoá `K_1 < K_2 < … < K_k`, cây con bên trái `K_i` chứa khoá `< K_i`, bên phải chứa khoá `> K_i`. Tìm một khoá là lặp hai bước: **tìm nhị phân trong nút** (`O(log k)` phép so sánh), rồi **đi theo con trỏ** xuống nút con. Chiều cao cây với `N` khoá là khoảng `log_{fanout}(N)` — fan-out chính là số con trỏ con mỗi nút.

**Tầng con số.** Giả sử mỗi nút là một page 8 KB; khoá 8 byte + con trỏ 8 byte, mỗi cặp 16 byte, một nút chứa cỡ `8 KB / 16 B = 512` cặp. Lấy fan-out ≈ 500. Với `N = 10^9` khoá:

- Tầng lá: khoảng `10^9 / 500 = 2·10^6` nút;
- Tầng trên: `2·10^6 / 500 = 4 000` nút;
- Tầng tiếp: `4 000 / 500 = 8` nút;
- Gốc: 1 nút.

Vậy cây chỉ cao khoảng **4 tầng**: tra cứu một khoá cần tối đa ~4 lần đọc page, thay vì quét hàng triệu page. Nếu gốc và tầng gần gốc nằm sẵn trong buffer pool, số lần I/O thật còn ít hơn. Đây là lý do "O(log n)" của B-tree khác hẳn cây nhị phân trong RAM: cùng là log, nhưng cơ số log là 500 chứ không phải 2, và đơn vị chi phí là **page đọc**, không phải phép so sánh.

**Tầng bộ nhớ vật lý.** Khi một page được đọc lên RAM, tìm nhị phân trong nút là duyệt mảng khoá liên tiếp: CPU nạp theo **cache line** (thường 64 byte), nên vài trăm khoá liền nhau được hưởng locality tốt hơn duyệt danh sách liên kết rải rác. Page nằm trong buffer pool do DBMS quản lý, không phải vùng heap của ứng dụng; con trỏ trong nút là **địa chỉ trang** (page id/file offset), không phải con trỏ RAM. Đây là khác biệt bản chất giữa "cây trong sách giáo trình" và "cây trong DBMS": cấu trúc được thiết kế quanh **đơn vị I/O** và **địa chỉ đĩa**, không quanh con trỏ bộ nhớ.

**Tầng cập nhật.** Khi nút đầy, tách nút: chia khoá thành hai nửa, đẩy khoá giữa lên nút cha; nếu cha cũng đầy thì tách tiếp lên gốc. Vì tách lan theo chiều cao cây, mọi lá luôn cùng độ sâu — cây cân bằng là hệ quả trực tiếp của thao tác tách, không phải phép "cân lại" như AVL. Xoá làm ngược lại: mượn khoá từ anh em hoặc gộp nút khi dưới ngưỡng tối thiểu.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, B-tree với tối đa 3 khoá mỗi nút.)* Chèn lần lượt `10, 20, 30, 40, 50`.

1. Chèn 10, 20, 30: nút gốc-lá chứa `[10, 20, 30]` — đầy.
2. Chèn 40: nút tràn, tách thành `[10, 20]` và `[40]`, đẩy khoá giữa `30` lên làm gốc: gốc `[30]`, con trái `[10, 20]`, con phải `[40]`.
3. Chèn 50: vào con phải, thành `[40, 50]`.

Tìm `k = 45`: ở gốc, `45 > 30` → đi phải; trong nút `[40, 50]`, tìm nhị phân thấy `45` không có → kết luận vắng mặt sau **2 lần đọc nút**. Tìm khoảng `[15, 45]`: xuống lá chứa 15 (nút `[10, 20]`), lấy 20, đi ngang sang lá kế `[40, 50]` (trong B+tree lá nối nhau), lấy 40, dừng trước 50. Không cần quay lại gốc giữa chừng — đó là lý do B+tree thắng B-tree thuần ở range scan.

Với composite index `(country, city)`, thứ tự khoá là từ điển: cây hỗ trợ `country = 'VN'` và `country = 'VN' AND city = 'HN'`, nhưng **không** hỗ trợ tốt truy vấn chỉ theo `city` — vì khoá bắt đầu bằng `country`, đây là quy tắc leftmost prefix.

## So sánh & phân biệt

| Tiêu chí | **B+tree** | Hash index | LSM-tree | Quét bảng (seq scan) |
|---|---|---|---|---|
| Tìm điểm | `O(log n)` theo page | Trung bình `O(1)` | `O(log n)` qua nhiều tầng + bloom filter | `O(n)` |
| Range query | Rất tốt, lá có thứ tự | Không hỗ trợ | Kém hơn B+tree | Luôn được nhưng chậm |
| Ghi | Tách/gộp nút, random I/O | Rẻ khi đủ bộ nhớ | Ghi tuần tự, nén dần | Không liên quan |
| Dung lượng phụ | Cao nếu nhiều chỉ mục | Vừa | Có thể nén tốt | Không tốn thêm |
| Phù hợp | Đọc/ghi cân bằng, OLTP | Tra cứu chính xác | Ghi nhiều | Bảng nhỏ, phân tích toàn bảng |

Chỉ mục không phải "thuốc tăng tốc" tự động: mỗi chỉ mục làm chậm `INSERT/UPDATE/DELETE`, tốn dung lượng, và có thể không được chọn nếu [[Query optimizer]] ước lượng quét bảng rẻ hơn. Covering index giúp tránh đọc lại bảng khi chỉ mục đã chứa đủ cột cần trả về.

## Ứng dụng trong vault & thực tế

- **Chọn chỉ mục:** bắt đầu từ truy vấn thật (WHERE/JOIN/ORDER BY), không tạo chỉ mục theo cảm tính; kiểm bằng `EXPLAIN`.
- **Composite index:** đặt cột theo leftmost prefix và độ chọn lọc; xem [[Query optimizer]] để hiểu vì sao thống kê quyết định việc dùng chỉ mục.
- **OLAP vs OLTP:** [[Column store]] tối ưu quét nhiều cột hẹp theo cách khác; không phải bài toán nào cũng cần B-tree.
- **Nhìn từ phỏng vấn Stonebraker:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] — mô hình quan hệ sống được nhờ lớp tối ưu truy cập dữ liệu, trong đó chỉ mục là nền.
- **Trong vault:** [[Cơ sở dữ liệu quan hệ]], [[MOC - Cơ sở dữ liệu và Hệ phân tán]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Có chỉ mục là truy vấn dùng chỉ mục."** Optimizer có thể chọn seq scan nếu bảng nhỏ hoặc selectivity kém; cần đọc kế hoạch thực thi.
- **"O(log n) nghĩa là nhanh như cây nhị phân."** Cơ số log và đơn vị chi phí khác nhau: B-tree tối ưu số page I/O, không phải số phép so sánh.
- **"Càng nhiều chỉ mục càng tốt."** Mỗi chỉ mục tăng chi phí ghi và dung lượng; chỉ mục ít dùng là nợ vận hành.
- **"Composite index dùng được cho mọi tổ hợp cột."** Quy tắc leftmost prefix: thiếu cột đầu thì thường không dùng được.
- **"Chỉ mục không cần bảo trì."** Phân mảnh, thống kê cũ và page rỗng sau xoá làm hiệu năng trôi dần.

Câu hỏi tự kiểm: (1) Với fan-out 500 và 1 tỷ khoá, cây cao mấy tầng, tương ứng bao nhiêu page đọc? (2) Vì sao B+tree quét khoảng tốt hơn hash index? (3) Một truy vấn của bạn có đang dùng chỉ mục không — bằng chứng từ `EXPLAIN` là gì?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Cơ sở dữ liệu quan hệ]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Query optimizer]], [[Cơ sở dữ liệu quan hệ]], [[Column store]]

## Liên kết trong vault

- [[Cơ sở dữ liệu quan hệ]]
- [[Query optimizer]]
- [[Column store]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Database_index>
- **Liên kết trong vault:** [[Cơ sở dữ liệu quan hệ]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
