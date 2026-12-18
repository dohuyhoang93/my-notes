---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180018"
name: "Tìm kiếm vector"
skos:prefLabel: "Tìm kiếm vector"
skos:altLabel:
  - "Vector search"
  - "Similarity search"
  - "Tìm kiếm tương đồng"
skos:definition: "Truy hồi các mục gần nhất theo độ tương đồng trong không gian vector (thường cosine hoặc tích vô hướng), dùng chỉ mục xấp xỉ (ANN) như HNSW, IVF để tránh quét toàn bộ."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Embedding]]"
  - "[[RAG]]"
  - "[[GraphRAG]]"
  - "[[Mô hình ngôn ngữ lớn]]"
dateCreated: "2026-12-17T18:00:18+07:00"
dateModified: "2026-12-18T23:14:00+07:00"
inLanguage: "vi"
keywords:
  - vector-search
  - ann
  - embedding
  - similarity-search
tags:
  - vector-search
  - ann
  - embedding
  - similarity-search
source: "https://en.wikipedia.org/wiki/Nearest_neighbor_search"
creativeWorkStatus: "growing"
---

# Tìm kiếm vector

## Định nghĩa cốt lõi (Definition)

**Tìm kiếm vector** (vector search, similarity search) là bài toán truy hồi các mục **gần nhất theo độ tương đồng** trong một không gian vector nhiều chiều. Văn bản, ảnh, âm thanh hoặc đoạn mã được chuyển thành vector bằng [[Embedding]]; truy vấn cũng được nhúng thành vector cùng không gian, rồi hệ thống so sánh truy vấn với mọi mục theo độ đo như **cosine**, **tích vô hướng** hoặc **khoảng cách Euclid**.

Vì quét toàn bộ (brute-force) tốn kém khi kho lên hàng triệu mục, thực tế dùng **chỉ mục xấp xỉ (ANN — approximate nearest neighbor)** như **HNSW** hay **IVF** để tránh quét hết dữ liệu. ANN đánh đổi một phần độ chính xác (recall) lấy tốc độ và bộ nhớ: kết quả không còn bảo đảm đúng tuyệt đối như tìm kiếm từ khoá hay quét toàn bộ, nên phải đo recall@k và độ trễ trên dữ liệu thật.

## Trực giác & ẩn dụ

Hãy hình dung mỗi tài liệu là một **cột mốc trên một bản đồ nhiều chiều**; những tài liệu cùng ý nghĩa nằm gần nhau dù không dùng chung từ nào. Tìm kiếm vector là tìm những hàng xóm gần nhất quanh cột mốc câu hỏi.

ANN giống như **hỏi dân địa phương chỉ khu phố gần nhất** thay vì đi khắp thành phố: nhanh, nhưng có thể bỏ sót một ngõ nhỏ hẻo lánh chứa địa điểm cần tìm. Càng "khu phố" lớn (tham số quét lớn) thì càng ít sót nhưng càng chậm.

Ẩn dụ khớp ở chỗ: độ gần phản ánh ngữ nghĩa; truy vấn không cần trùng từ khoá. Chỗ **chưa khớp**: "gần" phụ thuộc hoàn toàn vào mô hình nhúng — hai câu có thể bị xếp gần nhau vì cùng văn phong dù nói hai sự kiện khác nhau, hoặc phủ định và khẳng định nằm sát nhau. Thêm nữa, hàng xóm gần nhất chưa chắc chứa câu trả lời: câu hỏi về số liệu, phiên bản, tên riêng hay mã lỗi thường cần khớp chính xác.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ý nghĩa thực dụng |
|---|---|---|
| **Lý thuyết nền** | Không gian vector, độ đo tương đồng (cosine, tích vô hướng, khoảng cách Euclid); bài toán nearest neighbor | Chọn độ đo phải khớp cách mô hình nhúng được huấn luyện |
| **Chỉ mục & thuật toán** | Brute-force; **HNSW** (đồ thị nhiều tầng); **IVF** (phân cụm, quét ít cụm); PQ/lượng tử hoá (nén vector) | Đánh đổi recall – tốc độ – bộ nhớ; tham số ảnh hưởng trực tiếp chất lượng |
| **Hệ truy hồi** | Kết hợp tìm kiếm từ khoá (BM25) thành tìm kiếm lai; lọc metadata; reranker | Vector không thay thế tìm kiếm từ khoá với mã, tên riêng, số hiệu |
| **Hệ thống thật** | [[RAG]], tìm kiếm ngữ nghĩa tài liệu, trợ lý lập trình, gợi ý; chỉ mục vector trong [[NoSQL]] và [[Lakehouse]] | Đây là hạ tầng lưu trữ và truy hồi, không tự nó là "AI" |
| **Trong vault này** | [[Embedding]], [[RAG]], [[GraphRAG]], [[GraphRAG Zero]] | Vault không chạy vector mà dùng đồ thị wikilink/SKOS để truy hồi có cấu trúc |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, với số liệu giả định để minh hoạ cơ chế.)*

Một kho gồm 10.000 đoạn ghi chú, mỗi đoạn được nhúng thành vector 768 chiều.

- **Brute-force:** mỗi truy vấn so sánh với đủ 10.000 vector → chính xác tuyệt đối nhưng chậm khi kho tăng.
- **IVF:** chia thành 100 cụm, mỗi truy vấn chỉ tới 10 cụm gần nhất → quét khoảng 1.000 vector, nhanh hơn; nếu đoạn đúng nằm ngoài 10 cụm đó thì mất (recall dưới 1).
- **HNSW:** đồ thị nhiều tầng, bắt đầu từ tầng thưa rồi đi xuống các láng giềng gần; tăng tham số kết nối và độ rộng tìm kiếm làm recall cao hơn nhưng chậm hơn và tốn bộ nhớ hơn.
- **Kiểm chứng:** lấy 100 câu hỏi có sẵn đoạn đáp án, đo recall@5 và độ trễ trung bình; điều chỉnh tham số để đạt ngưỡng recall chấp nhận được. Bài học minh hoạ: tối ưu tốc độ mà không đo recall có thể kéo độ chính xác của cả [[RAG]] xuống mà không ai biết.

## So sánh & phân biệt

| Tiêu chí | **Tìm kiếm vector** | **Tìm kiếm từ khoá (BM25)** | **Tìm kiếm lai** | **Truy vấn đồ thị** |
|---|---|---|---|---|
| Khớp theo | Tương đồng ngữ nghĩa | Từ trùng khớp và tần suất | Kết hợp hai danh sách | Quan hệ thực thể–cạnh |
| Mạnh ở | Diễn đạt khác từ, đồng nghĩa | Mã lỗi, tên riêng, số hiệu, trích dẫn chính xác | Bao phủ nhiều loại truy vấn | Suy luận nhiều bước, tổng hợp |
| Yếu ở | Phủ định, số liệu chính xác, phiên bản | Từ đồng nghĩa, cách diễn đạt khác | Cần chuẩn hoá điểm số | Chi phí dựng và cập nhật đồ thị |
| Khi nào dùng | Truy vấn ngữ nghĩa mở | Tra cứu chính xác | Mặc định thực tế cho [[RAG]] | Câu hỏi tổng hợp ([[GraphRAG]]) |

**Phân biệt:** tìm kiếm vector không phải "cơ sở dữ liệu vector" (database chỉ là nơi lưu và xây chỉ mục), cũng không phải "embedding" (embedding là bước mã hoá nội dung). Và "gần nhất" không đồng nghĩa "đúng": vector chỉ nói về tương đồng ngữ nghĩa ước lượng, không kiểm chứng sự thật, ngày hiệu lực hay quyền truy cập.

## Ứng dụng trong vault & thực tế

- **Một nửa của RAG:** tìm kiếm vector là khâu truy hồi trong [[RAG]]; [[GraphRAG]] bổ sung quan hệ đồ thị khi câu hỏi cần suy luận nhiều bước.
- **Quan hệ với cơ sở dữ liệu:** chỉ mục vector thường là thành phần bổ sung trong [[NoSQL]] hoặc [[Lakehouse]], không thay thế [[Cơ sở dữ liệu quan hệ]] cho giao dịch; xem thêm [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]].
- **Trong vault:** frontmatter keywords, alias và wikilink đóng vai trò chỉ mục ngữ nghĩa thủ công có thể kiểm chứng; khi xuất sang hệ vector phải giữ metadata để lọc và trích nguồn ([[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]).
- **Thực hành:** cố định mô hình nhúng và tái nhúng toàn bộ khi đổi mô hình; luôn đo recall@k, độ trễ p95 và chi phí trước khi đổi thuật toán hay tham số.
- **Liên hệ GraphRAG Zero:** biến thể này dùng cấu trúc embedding để chuẩn bị ngữ cảnh nhanh, nhưng kết quả phụ thuộc điều kiện thử nghiệm cụ thể (xem [[GraphRAG Zero]]).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — Nhầm "gần nhất" với "đúng":** vector không kiểm chứng sự thật, không phân biệt phiên bản.
- **Lỗi 2 — Quên nhúng lại khi đổi mô hình:** vector từ hai không gian khác nhau so sánh là vô nghĩa.
- **Lỗi 3 — Không lọc metadata/phiên bản:** trả về tài liệu cũ hoặc đoạn người dùng không có quyền xem.
- **Lỗi 4 — Chép tham số ANN từ benchmark khác:** phân bố dữ liệu khác làm recall tụt mà không hay.
- **Lỗi 5 — Bỏ tìm kiếm từ khoá:** tên riêng, mã lỗi và số hiệu thường khớp vector kém hơn BM25.
- **Hỏi tự kiểm:** recall@k hiện tại là bao nhiêu? độ trễ p95? có lọc phiên bản và quyền không? nếu đổi mô hình nhúng, chỉ mục có được xây lại không? vì sao chọn HNSW thay vì IVF?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Artificial Intelligence & LLM`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Embedding]], [[RAG]], [[GraphRAG]], [[Mô hình ngôn ngữ lớn]]

## Liên kết trong vault

- [[Embedding]]
- [[RAG]]
- [[GraphRAG]]
- [[GraphRAG Zero]]
- [[Mô hình ngôn ngữ lớn]]
- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Nearest_neighbor_search>
- **Liên kết trong vault:** [[GraphRAG]]
- **Liên kết trong vault:** [[Mô hình ngôn ngữ lớn]]
- **Liên kết trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]
