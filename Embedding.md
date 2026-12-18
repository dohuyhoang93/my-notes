---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180038"
name: "Embedding"
skos:prefLabel: "Embedding"
skos:altLabel:
  - "Vector embedding"
  - "Nhúng vector"
skos:definition: "Biểu diễn một đối tượng (từ, câu, ảnh) thành vector số trong không gian nhiều chiều sao cho các đối tượng tương tự nằm gần nhau; là đầu vào của tìm kiếm ngữ nghĩa và RAG."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Mô hình ngôn ngữ lớn]]"
skos:narrower: []
skos:related:
  - "[[Tìm kiếm vector]]"
  - "[[RAG]]"
  - "[[Transformer]]"
  - "[[Mô hình ngôn ngữ lớn]]"
dateCreated: "2026-12-17T18:00:38+07:00"
dateModified: "2026-12-18T23:41:00+07:00"
inLanguage: "vi"
keywords:
  - embedding
  - vector-representation
  - semantic-search
tags:
  - embedding
  - vector-representation
  - semantic-search
source: "https://en.wikipedia.org/wiki/Word_embedding"
creativeWorkStatus: "growing"
---

# Embedding

## Định nghĩa cốt lõi (Definition)

**Embedding** là phép ánh xạ một đối tượng — từ, câu, tài liệu, ảnh, sản phẩm — sang một **vector số trong không gian nhiều chiều**, được học sao cho cấu trúc tương quan trong dữ liệu trở thành cấu trúc hình học: đối tượng tương tự nằm gần nhau, đối tượng khác biệt nằm xa nhau. Nó khác với mã hoá one-hot (mỗi mục một trục riêng, không có quan hệ) ở chỗ vector là **dày đặc và học được**, nên phép cộng/trừ/khoảng cách trên vector có thể mang thông tin ngữ nghĩa.

Trong hệ LLM hiện đại, embedding thường do mô hình dựa trên [[Transformer]] sinh ra: token được nhúng trước khi vào mạng, hoặc cả câu/tài liệu được nén thành một vector để truy hồi. Các phép so sánh phổ biến là **cosine similarity**, tích vô hướng và khoảng cách Euclid. Điểm quan trọng: embedding **không phải bản dịch sang ngôn ngữ con người** — mỗi chiều thường không có nhãn nghĩa rõ ràng, và "gần nhau" là một giả định hữu ích chứ không phải bảo chứng sự thật.

## Trực giác & ẩn dụ

Hãy nghĩ embedding như **toạ độ trên một bản đồ khổng lồ**. Mỗi tài liệu được ghim lên bản đồ; bạn không đọc từng tài liệu để tìm nội dung giống câu hỏi, mà chỉ cần nhìn quanh vị trí của câu hỏi. "Chính sách bảo trì máy nén" và "quy trình thay dầu định kỳ" có thể nằm gần nhau dù không trùng từ khoá, trong khi "chính sách nghỉ phép" ở tỉnh khác.

Ẩn dụ khớp ở chỗ **truy xuất theo vùng lân cận** và khả năng vượt qua trùng khớp từ đúng nghĩa đen. Nó lệch ở ba điểm: bản đồ thật có hai trục dễ hiểu, còn embedding có hàng trăm/nghìn trục không đặt tên; khoảng cách đo "tương tự theo dữ liệu huấn luyện", không đo "đúng với câu hỏi của bạn"; và ghim sai vị trí không có tiếng chuông cảnh báo — hệ thống vẫn trả về láng giềng gần nhất một cách tự tin. Vì vậy embedding giúp **tìm ứng viên**, còn kiểm chứng bằng chứng là bước khác.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Biểu diễn phân tán, học không gian tiềm ẩn; hàm mất mát kéo cặp tương tự lại gần, đẩy cặp khác biệt ra xa | "Tương tự được định nghĩa bởi dữ liệu và mục tiêu nào?" |
| **Mô hình** | Word/sentence/document embedding; đầu ra của mô hình Transformer; chuẩn hoá vector, số chiều, ngôn ngữ/miền dữ liệu | "Mô hình này được huấn luyện cho tác vụ gì, có hợp miền của ta không?" |
| **Chỉ mục & truy hồi** | Chuẩn hoá trước khi so cosine; tìm top-k; ANN như HNSW/IVF khi dữ liệu lớn; metadata filter | "Độ chính xác truy hồi và độ trễ đánh đổi thế nào?" |
| **Hệ thống thực** | [[RAG]]: chunk → embedding → [[Tìm kiếm vector]] → ghép ngữ cảnh; clustering, gợi ý, phát hiện trùng lặp | "Đo chất lượng truy hồi bằng tập câu hỏi nào?" |
| **Trong vault này** | Broader: [[Mô hình ngôn ngữ lớn]]; related: [[Transformer]], [[RAG]], [[Tìm kiếm vector]] | Xem [[MOC - AI và Bản thể học]], [[GraphRAG]], [[GraphRAG Zero]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế trong không gian 2 chiều, chỉ để thấy phép tính; embedding thật có nhiều chiều và không dễ diễn giải.)* Giả sử sau khi chuẩn hoá sơ bộ, câu hỏi "thay dầu máy nén khi nào?" có vector `q = (1, 0)`. Hai đoạn tài liệu:

- `d1 = (0.9, 0.1)` — đoạn nói về bảo trì máy nén;
- `d2 = (0, 1)` — đoạn nói về nghỉ phép.

Cosine similarity là `q·d / (|q| |d|)`. Với `d1`: tử số `0.9`, mẫu số `1 × √(0.81 + 0.01) = √0.82 ≈ 0.906`, nên similarity ≈ **0.994**. Với `d2`: tử số `0`, similarity = **0**. Top-1 là `d1`.

Bài học nằm ở ba bước tiếp theo mà người ta hay bỏ qua:

1. **Top-1 không đồng nghĩa đủ bằng chứng.** `d1` có thể chỉ nói "bảo trì định kỳ" mà không ghi chu kỳ thay dầu; truy hồi tốt vẫn cần kiểm nội dung.
2. **Số chiều thấp làm mọi thứ đẹp hơn thực.** Trong không gian thật, nhiều vector khác nhau vẫn có cosine cao; phải đo recall@k trên tập câu hỏi có đáp án.
3. **Đổi mô hình embedding là đổi hệ toạ độ.** Nếu nâng cấp mô hình mà không nhúng lại tài liệu, vector cũ và mới không còn so được — phải re-index và đo lại.

## So sánh & phân biệt

| Tiêu chí | **Embedding** | One-hot / bag-of-words | Tìm kiếm từ khoá (BM25) | [[Đồ thị tri thức]] |
|---|---|---|---|---|
| Biểu diễn | Vector dày, học từ dữ liệu | Vector thưa, trục theo mục/từ | Điểm theo trùng khớp và tần suất | Nút + cạnh có kiểu |
| Tương tự ngữ nghĩa | Có, tuỳ mô hình | Gần như không | Hạn chế, mạnh về từ đúng | Qua quan hệ khai báo/suy diễn |
| Giải thích | Khó, chiều không gắn nhãn | Dễ hiểu thành phần | Dễ giải thích điểm | Rõ quan hệ, truy vết tốt |
| Cập nhật tri thức | Phải nhúng lại khi đổi mô hình | Cập nhật từ vựng | Thêm tài liệu vào chỉ mục | Thêm/sửa bộ ba |
| Điểm yếu | Thiên lệch dữ liệu, khó truy lỗi | Không nắm ngữ nghĩa | Trật khi khác cách diễn đạt | Tốn công mô hình hoá |

Embedding là **cách biểu diễn**, [[Tìm kiếm vector]] là **cách lập chỉ mục và truy hồi trên biểu diễn đó**, còn [[RAG]] là **kiến trúc dùng kết quả truy hồi để cấp ngữ cảnh cho mô hình sinh**. Ba lớp này thường bị gộp nhầm thành một.

## Ứng dụng trong vault & thực tế

- **RAG:** embedding là mắt xích giữa tài liệu và [[Tìm kiếm vector]]; chất lượng chunking, mô hình nhúng và đánh giá truy hồi quyết định phần lớn chất lượng bằng chứng.
- **GraphRAG/GraphRAG Zero:** [[GraphRAG]] bổ sung cấu trúc liên kết lên truy hồi; [[GraphRAG Zero]] trong vault phân tích hướng dùng đồ thị dựa trên embedding — tức hình học vẫn là nền, đồ thị là cách tổ chức thêm.
- **Gom cụm & dọn vault:** phát hiện note gần trùng, gợi ý liên kết, gom tài liệu cùng chủ đề; nhưng quyết định hợp nhất phải đọc nội dung, không chỉ nhìn cosine.
- **Đa ngôn ngữ:** embedding đa ngôn ngữ giúp câu hỏi tiếng Việt tìm tài liệu tiếng Anh, nhưng cần kiểm trên chính cặp ngôn ngữ của vault.
- **Kết hợp symbolic:** [[Đồ thị tri thức]], [[Ontology (tin học)]] và [[Neurosymbolic-AI]] cho thấy hướng bù điểm yếu "không giải thích được" của embedding bằng quan hệ và luật tường minh.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Cosine cao nghĩa là câu trả lời đúng."** Nó chỉ nghĩa là hai vector gần nhau theo mô hình; bằng chứng có đủ/đúng hay không là câu hỏi khác.
- **"Mô hình nhiều chiều hơn luôn tốt hơn."** Số chiều không thay thế chất lượng huấn luyện, độ phù hợp miền và phép đo truy hồi.
- **"Đổi mô hình nhúng mà không cần nhúng lại dữ liệu."** Hai mô hình là hai hệ toạ độ; so lẫn vector là sai cú pháp hình học.
- **"Mỗi chiều có một nghĩa."** Biểu diễn phân tán trải nghĩa trên nhiều chiều; gán nhãn thủ công cho chiều thường là diễn giải quá đà.
- **"Embedding trung lập."** Nó kế thừa thiên lệch dữ liệu; cần kiểm nhóm câu hỏi nhạy cảm và miền ít dữ liệu.
- **"Chỉ cần top-k lớn."** k lớn làm tăng chi phí và nhiễu ngữ cảnh; cần đo recall, precision và chất lượng câu trả lời riêng.

Câu hỏi tự kiểm: (1) "Tương tự" trong mô hình của bạn được học từ mục tiêu nào? (2) Có tập câu hỏi–đáp án để đo recall@k không? (3) Khi đổi mô hình nhúng, quy trình re-index và so sánh trước/sau là gì?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Tìm kiếm vector]], [[RAG]], [[Transformer]], [[Mô hình ngôn ngữ lớn]]

## Liên kết trong vault

- [[Mô hình ngôn ngữ lớn]]
- [[Transformer]]
- [[RAG]]
- [[Tìm kiếm vector]]
- [[GraphRAG]]
- [[GraphRAG Zero]]
- [[Đồ thị tri thức]]
- [[Neurosymbolic-AI]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Word_embedding>
- **Liên kết trong vault:** [[Mô hình ngôn ngữ lớn]]
- **Liên kết trong vault:** [[GraphRAG]]
