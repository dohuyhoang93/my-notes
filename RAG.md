---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180036"
name: "RAG"
skos:prefLabel: "RAG"
skos:altLabel:
  - "Retrieval-Augmented Generation"
  - "Truy hồi tăng cường sinh"
skos:definition: "Retrieval-Augmented Generation — kỹ thuật nối mô hình ngôn ngữ với kho tri thức ngoài: truy hồi đoạn văn liên quan rồi đưa vào ngữ cảnh để mô hình trả lời dựa trên bằng chứng."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Mô hình ngôn ngữ lớn]]"
skos:narrower: []
skos:related:
  - "[[GraphRAG]]"
  - "[[Embedding]]"
  - "[[Tìm kiếm vector]]"
  - "[[Mô hình ngôn ngữ lớn]]"
dateCreated: "2026-12-17T18:00:36+07:00"
dateModified: "2026-12-18T23:12:00+07:00"
inLanguage: "vi"
keywords:
  - rag
  - retrieval-augmented-generation
  - retrieval
  - llm
tags:
  - rag
  - retrieval-augmented-generation
  - retrieval
  - llm
source: "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"
creativeWorkStatus: "growing"
---

# RAG

## Định nghĩa cốt lõi (Definition)

**RAG — Retrieval-Augmented Generation (Truy hồi tăng cường sinh)** là kỹ thuật nối một [[Mô hình ngôn ngữ lớn]] với kho tri thức ngoài theo hai bước: **truy hồi** những đoạn văn liên quan nhất tới câu hỏi, rồi **sinh** câu trả lời với các đoạn đó làm ngữ cảnh. Thay vì chỉ dựa vào tri thức đã đóng băng trong tham số, mô hình được "mở sách" ngay lúc trả lời.

RAG gồm **hai nửa chất lượng độc lập**: truy hồi có tìm đúng bằng chứng không, và mô hình có dùng đúng bằng chứng đó không. Truy hồi đúng vẫn có thể bị bỏ qua hoặc diễn giải sai. Vì vậy RAG làm **giảm** [[AI Hallucination]] nhưng không xoá bỏ: truy hồi sai, ngữ cảnh mâu thuẫn hoặc không bám nguồn vẫn cho đầu ra sai tự tin.

## Trực giác & ẩn dụ

Hãy hình dung một **kỳ thi mở sách**, hay một thư ký được phép tra hồ sơ trước khi trả lời: không cần thuộc hết tài liệu, chỉ cần tra đúng ngăn, lấy đúng tờ giấy và đọc trung thực tờ đó.

Ẩn dụ khớp ở ba chỗ: chất lượng câu trả lời bị chặn bởi hồ sơ tra được; có thể chỉ ra trang làm căn cứ; cập nhật tri thức bằng cách thay hồ sơ.

Chỗ **chưa khớp**: thư ký biết mình không tìm thấy thì nói không biết, còn mô hình vẫn trả lời trôi chảy dù đoạn truy hồi lạc đề. RAG cũng không đọc cả thư viện — nó chỉ thấy top-k đoạn xếp hạng cao theo tương đồng, mà đoạn **giống câu hỏi** không nhất thiết **chứa câu trả lời**.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ý nghĩa thực dụng |
|---|---|---|
| **Lý thuyết nền** | LLM dự đoán token từ ngữ cảnh; tri thức tham số cố định sau huấn luyện; [[Embedding]] ánh xạ nội dung thành vector | Bổ sung tri thức cập nhật được và truy vết được nguồn |
| **Pipeline cơ bản** | Cắt tài liệu thành đoạn → nhúng vector → chỉ mục [[Tìm kiếm vector]] → truy vấn top-k → ghép prompt → sinh | Mỗi khâu là một nguồn lỗi: cắt đoạn, xếp hạng, ghép ngữ cảnh |
| **Kỹ thuật tinh chỉnh** | Viết lại truy vấn, tìm kiếm lai (vector + từ khoá), reranker, nén ngữ cảnh, buộc trích dẫn | Nâng độ chính xác truy hồi trước khi tăng top-k |
| **Hệ thống thật** | Trợ lý tài liệu nội bộ, tìm kiếm doanh nghiệp, trợ lý lập trình, bộ nhớ dài hạn cho [[AI-Agent]] | Cần phân quyền, làm mới chỉ mục, log bằng chứng |
| **Trong vault này** | [[Embedding]], [[Tìm kiếm vector]], [[GraphRAG]], [[GraphRAG Zero]], [[AI Hallucination]] | Vault là kho tri thức ngoài có sẵn frontmatter và wikilink |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải số liệu thật.)*

Một thư viện chính sách nội bộ có tài liệu "Chính sách nghỉ phép" dài 4 trang.

1. Tài liệu dài 4 trang được chia thành các đoạn 300 từ, mang metadata phiên bản và ngày hiệu lực. Câu hỏi "Nhân viên làm 6 tháng có được nghỉ phép năm không?" được nhúng vector; truy hồi top-3 trả về đoạn nguyên tắc chung, một đoạn bảng thâm niên bị cắt ngang và một đoạn của chính sách cũ.
2. Nếu chỉ ghép ba đoạn này vào prompt, mô hình có thể dẫn điều khoản cũ hoặc đoán dòng bị mất. Ba cách sửa thuộc ba tầng: cắt đoạn theo cấu trúc bảng và lọc metadata theo ngày hiệu lực (truy hồi); reranker đẩy đoạn đúng lên đầu (xếp hạng); yêu cầu nói rõ "không đủ căn cứ" khi bằng chứng thiếu (sinh).
3. Bài học: khi câu trả lời sai, đo riêng **recall@k** (đoạn đúng có trong top-k?) và **độ trung thành** (có bám đoạn được cung cấp không?) để biết lỗi nằm ở nửa nào của RAG.

## So sánh & phân biệt

| Tiêu chí | **RAG (vector)** | **Tinh chỉnh (fine-tuning)** | **Ngữ cảnh dài** | **[[GraphRAG]]** |
|---|---|---|---|---|
| Nguồn tri thức | Kho ngoài, tra lúc trả lời | Cập nhật vào tham số | Đưa cả tài liệu dài vào prompt | Đồ thị thực thể–quan hệ và tóm tắt cộng đồng |
| Cập nhật | Sửa chỉ mục, không huấn luyện lại | Cần dữ liệu và huấn luyện lại | Phụ thuộc cửa sổ ngữ cảnh | Phải dựng và cập nhật đồ thị |
| Truy vết | Trích được đoạn nguồn | Khó truy nguồn | Trích được vị trí trong ngữ cảnh | Trích qua thực thể và cạnh |
| Điểm mạnh | Rẻ, đúng thời, nhiều nguồn | Định dạng, giọng văn ổn định | Đọc kỹ một vài tài liệu | Câu hỏi tổng hợp, nhiều bước |
| Điểm yếu | Xếp hạng sai, mảnh ghép rời rạc | Đóng băng, dễ ảo giác khi thiếu | Chi phí tăng, dễ loãng giữa thông tin nhiễu | Chi phí lập chỉ mục, độ trễ |

**Phân biệt nhanh:** RAG không phải "nhồi mọi thứ vào prompt", cũng không phải fine-tuning; "RAG giảm ảo giác" không đồng nghĩa "RAG bảo đảm đúng". Cần theo dõi recall/precision của truy hồi, độ trung thành với bằng chứng và tỉ lệ từ chối đúng khi thiếu căn cứ.

## Ứng dụng trong vault & thực tế

- **Giảm ảo giác có kỷ luật:** [[AI Hallucination]] vẫn xảy ra khi có ngữ cảnh nếu mô hình bỏ qua bằng chứng để trả lời theo "trí nhớ".
- **Tách đo truy hồi và sinh:** [[GraphRAG Zero]] minh hoạ việc đánh giá riêng bằng chứng và câu trả lời — trôi chảy chưa chắc đủ bao phủ.
- **Tri thức có cấu trúc:** [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] mô tả cách frontmatter và wikilink biến vault thành kho cho RAG; [[Đồ thị tri thức]], [[TBox và ABox]] giúp vượt giới hạn phẳng của đoạn rời.
- **Khi xây trợ lý nội bộ:** sửa lỗi theo tầng — dữ liệu và chunk trước, truy hồi sau, prompt và sinh sau cùng; thêm [[Human-in-the-loop]] cho miền rủi ro cao.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — "Có RAG là hết ảo giác":** ngữ cảnh sai, mâu thuẫn hoặc bị bỏ qua vẫn cho đầu ra sai tự tin.
- **Lỗi 2 — Chỉ chấm câu trả lời cuối:** không biết lỗi ở truy hồi hay sinh; phải đo recall@k tách riêng.
- **Lỗi 3 — "Top-k càng lớn càng tốt":** thêm đoạn nhiễu làm loãng tín hiệu; rerank thường hiệu quả hơn.
- **Lỗi 4 — Cắt đoạn theo số ký tự:** làm đứt bảng, điều khoản, định nghĩa; nên cắt theo cấu trúc, giữ tiêu đề và metadata.
- **Hỏi tự kiểm:** Đoạn đúng có trong top-k không? Nếu bỏ đoạn bằng chứng, câu trả lời có đổi không? Khi không tìm thấy, hệ có nói "không đủ căn cứ" không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[GraphRAG]], [[Embedding]], [[Tìm kiếm vector]], [[Mô hình ngôn ngữ lớn]]

## Liên kết trong vault

- [[Mô hình ngôn ngữ lớn]]
- [[Embedding]]
- [[Tìm kiếm vector]]
- [[GraphRAG]]
- [[GraphRAG Zero]]
- [[AI Hallucination]]
- [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Retrieval-augmented_generation>
- **Liên kết trong vault:** [[GraphRAG]]
- **Liên kết trong vault:** [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
