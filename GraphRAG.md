---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209150002"
name: "GraphRAG"
skos:prefLabel: "GraphRAG"
skos:altLabel:
  - "Graph Retrieval-Augmented Generation"
skos:definition: "Biến thể của Retrieval-Augmented Generation dùng đồ thị tri thức thay cho (hoặc bổ sung cho) chỉ mục vector: truy xuất theo thực thể và quan hệ, rồi suy luận nhiều bước trên đồ thị — khắc phục điểm yếu của Vector RAG khi câu hỏi cần nối nhiều mẩu bằng chứng rời rạc."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Đồ thị tri thức]]"
skos:related:
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[Ontology (tin học)]]"
  - "[[Prompt-Engineering|Prompt Engineering]]"
dateCreated: "2026-12-09T14:52:35+07:00"
dateModified: "2026-12-18T23:13:00+07:00"
inLanguage: "vi"
keywords:
  - graph-rag
  - vector-rag
  - knowledge-graph
  - retrieval-augmented
tags:
  - graph-rag
  - vector-rag
  - knowledge-graph
  - retrieval-augmented
source: "https://vi.wikipedia.org/wiki/Graph_RAG"
creativeWorkStatus: "growing"
---

# GraphRAG

## Định nghĩa cốt lõi (Definition)

**GraphRAG (Graph Retrieval-Augmented Generation)** là biến thể của [[RAG]] dùng [[Đồ thị tri thức]] làm cấu trúc truy xuất chính, hoặc bổ trợ cho chỉ mục vector: thay vì chỉ tìm các đoạn văn giống câu hỏi, hệ thống tổ chức tri thức thành **thực thể – quan hệ** (và thường cả các **cộng đồng chủ đề** có tóm tắt), rồi truy xuất theo cấu trúc đó để mô hình ngôn ngữ suy luận nhiều bước.

GraphRAG giải quyết điểm yếu của **Vector RAG** khi câu hỏi cần nối nhiều mẩu bằng chứng rời rạc hoặc hỏi ở tầng tổng hợp ("xu hướng chung của toàn bộ tài liệu là gì?", "những quyết định nào dẫn tới hệ quả này?"). Tìm kiếm tương đồng top-k nhìn thấy từng đoạn giống câu hỏi nhưng bỏ sót quan hệ giữa chúng; đồ thị biến quan hệ đó thành đối tượng truy vấn được.

## Trực giác & ẩn dụ

Ẩn dụ: **bản đồ tư duy so với chồng thẻ ghi chú rời**. Vector RAG xé hồ sơ thành nhiều thẻ rồi tra những thẻ giống câu hỏi nhất. GraphRAG buộc các thẻ lại bằng sợi chỉ "ai liên quan tới ai, cái nào thuộc nhóm nào", rồi đọc theo sợi chỉ thay vì chỉ nhặt từng thẻ.

Ẩn dụ khớp ở chỗ: (1) câu hỏi "vì sao" cần lần theo chuỗi quan hệ; (2) tổng hợp chủ đề cần biết cái gì thuộc cùng một cụm; (3) tên thực thể là mốc neo ổn định hơn "độ giống văn bản".

Chỗ **chưa khớp**: bản đồ không tự đúng. Trích xuất thực thể và quan hệ bằng mô hình ngôn ngữ có thể bỏ sót cạnh hoặc tạo cạnh sai, và chi phí dựng đồ thị không miễn phí — lập chỉ mục có thể tốn kém hơn nhiều so với chỉ nhúng vector. Vì vậy GraphRAG chỉ đáng dùng khi dạng câu hỏi đủ nhiều bước hoặc đủ tổng hợp để hoàn vốn chi phí đó.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ý nghĩa thực dụng |
|---|---|---|
| **Lý thuyết nền** | [[Đồ thị tri thức]] = thực thể + quan hệ theo lược đồ; [[Ontology (tin học)]] khai báo lớp/quan hệ (TBox), dữ liệu sự kiện là ABox | Lược đồ càng rõ, trích xuất càng ít mơ hồ |
| **Trích xuất & chỉ mục** | Đọc tài liệu → nhận diện thực thể, quan hệ → dựng đồ thị; phân cụm cộng đồng và tóm tắt cụm bằng LLM | Khâu tốn chi phí nhất; cũng là nơi các thế hệ sau tập trung tối ưu |
| **Truy vấn** | Tìm kiếm cục bộ (lân cận thực thể) và tìm kiếm toàn cục (tóm tắt cộng đồng); hoặc đồ thị dựng trên embedding | Chọn đúng chế độ theo câu hỏi cục bộ hay toàn cục |
| **Hệ thống thật** | Trợ lý phân tích kho văn bản lớn; [[GraphRAG Zero]] (nhánh giảm chi phí và độ trễ); nền tảng tìm kiếm doanh nghiệp | Luôn phải cân đối chất lượng – chi phí – độ trễ |
| **Trong vault này** | [[GraphRAG Zero]], [[Đồ thị tri thức]], [[RAG]], [[Tìm kiếm vector]], [[MOC - AI và Bản thể học]] | Vault có sẵn frontmatter và wikilink như một đồ thị ngữ nghĩa cỡ nhỏ |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải kết quả thử nghiệm thật.)*

Giả sử có kho 500 biên bản họp của một công ty và câu hỏi: "Những quyết định nào từng làm chậm dự án X, và chúng thuộc nhóm nguyên nhân nào?"

- **Vector RAG:** câu hỏi không giống câu văn nào trong biên bản; top-k trả về vài biên bản nhắc tên "dự án X" và các đoạn bàn chung về tiến độ. Mô hình có bằng chứng rời rạc, dễ bỏ sót quyết định nằm ở biên bản khác với từ ngữ khác ("hoãn phê duyệt ngân sách").
- **GraphRAG:** đồ thị có thực thể `Dự án X`, `Ngân sách`, các quyết định và người liên quan; truy vấn lân cận `Dự án X` kết hợp tóm tắt cộng đồng "rủi ro ngân sách" gom các biên bản liên quan; mô hình tổng hợp thành nhóm nguyên nhân kèm dẫn chứng từng biên bản.
- **Kiểm chứng:** cạnh "quyết định → làm chậm" do mô hình trích có thể sai; cần kiểm tra mẫu, giữ liên kết về đoạn nguồn và so sánh công bằng với Vector RAG trên cùng tập câu hỏi. Nếu phần lớn câu hỏi chỉ tra một sự kiện đơn lẻ, đồ thị thường không đáng chi phí.

## So sánh & phân biệt

| Tiêu chí | **Vector RAG** | **GraphRAG** | **GraphRAG Zero** | **Neurosymbolic** |
|---|---|---|---|---|
| Đơn vị tri thức | Đoạn văn + vector | Thực thể, quan hệ, cộng đồng | Đồ thị theo cấu trúc embedding, vẫn dùng tương đồng | Kết hợp mạng nơ-ron với suy luận hình thức |
| Câu hỏi hợp | Tra cứu cục bộ | Tổng hợp, nhiều bước, câu hỏi "vì sao" | Cân bằng tốc độ/chi phí với câu hỏi phức hợp | Cần ràng buộc logic chặt |
| Chi phí lập chỉ mục | Thấp | Cao (LLM trích xuất và tóm tắt) | Thấp hơn nhờ trì hoãn hoặc giảm việc LLM | Tuỳ hệ, thường cần biểu diễn hình thức |
| Điểm yếu | Thiếu quan hệ, mù bức tranh tổng thể | Tốn kém, độ trễ, lỗi trích xuất | Kết quả phụ thuộc cấu hình và bài toán | Khó xây dựng, khó bảo trì |

**Phân biệt:** GraphRAG khác [[Đồ thị tri thức]] — đồ thị là cấu trúc lưu trữ, GraphRAG là kiến trúc truy hồi dùng nó. GraphRAG cũng khác [[GraphRAG Zero]] — một thế hệ/biến thể nhằm giảm chi phí và độ trễ. Và "dùng đồ thị" không đồng nghĩa "có ontology": đồ thị rút tự động bằng LLM vẫn có thể thiếu lược đồ và thiếu ràng buộc kiểm chứng như [[SHACL]].

## Ứng dụng trong vault & thực tế

- **Nguồn gốc vấn đề:** Vector RAG phẳng không nắm quan hệ giữa các đoạn; GraphRAG bổ sung [[Đồ thị tri thức]] — xem thêm [[RAG]] và [[Tìm kiếm vector]].
- **Đọc kết quả GraphRAG Zero có kỷ luật:** trong phân tích của vault về tài liệu Microsoft Research (xem [[GraphRAG Zero]]), các con số về độ bao phủ bằng chứng hay thời gian chuẩn bị ngữ cảnh đều gắn với một điều kiện thử nghiệm cụ thể; không nên khái quát thành "GraphRAG luôn thắng Vector RAG". Vector RAG vẫn có thể có độ chính xác cấp đoạn cao hơn.
- **Thiết kế kho tri thức cá nhân:** wikilink và các quan hệ frontmatter (`skos:broader`, `about`, `mentions`) tạo đồ thị nền; [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] là bản thiết kế tham chiếu.
- **Liên kết với hình thức:** [[Ontology (tin học)]], [[TBox và ABox]], [[RDF]], [[RDFS]], [[OWL]], [[SHACL]] cho cách biểu diễn kiểm chứng được; [[Datalog]] cho truy vấn suy diễn.
- **Thực tế triển khai:** chọn GraphRAG khi câu hỏi mang tính tổng hợp toàn cục, nhiều thực thể và cần dẫn chứng theo chuỗi; ngược lại ưu tiên tìm kiếm lai rẻ hơn.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — "Cứ có đồ thị là suy luận đúng":** đồ thị rút tự động có cạnh sai; ngữ nghĩa không được kiểm chứng thì chỉ là mạng liên kết.
- **Lỗi 2 — Bỏ mất Vector RAG làm đường cơ sở:** phải so sánh công bằng trên cùng câu hỏi và cùng ngân sách bằng chứng.
- **Lỗi 3 — Đánh đồng chi phí lập chỉ mục với chi phí toàn hệ:** chi phí truy vấn, độ trễ và thời gian sinh câu trả lời cũng đáng kể.
- **Lỗi 4 — Dùng cho câu hỏi cần một sự kiện:** chi phí nhiều hơn lợi ích.
- **Hỏi tự kiểm:** Loại câu hỏi nào chiếm phần lớn lưu lượng? Cạnh nào do LLM bịa? Nếu bỏ phần tóm tắt cộng đồng, chất lượng giảm bao nhiêu? Có truy vết được từ câu trả lời về đoạn gốc không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Đồ thị tri thức]]
* **Khái niệm hẹp hơn (Narrower):** (chưa tách)
* **Khái niệm liên quan ngang hàng (Related):** [[Mô hình ngôn ngữ lớn]], [[Ontology (tin học)]], [[Prompt-Engineering|Prompt Engineering]]

## Liên kết trong vault

- [[RAG]]
- [[GraphRAG Zero]]
- [[Đồ thị tri thức]]
- [[Tìm kiếm vector]]
- [[Ontology (tin học)]]
- [[Mô hình ngôn ngữ lớn]]
- [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Wikipedia:** [Graph RAG](https://vi.wikipedia.org/wiki/Graph_RAG) – Concept overview and difference to Vector RAG.
- **Article chính:** "Graph RAG vs Vector RAG" – Medium datastax (2024) – So sánh hai phương pháp Retrieval-Augmented Generation.
- **Kết nối trong vault:** [[Mô hình ngôn ngữ lớn]] (triển khai), [[Ontology (tin học)]] (cấu trúc dữ liệu), [[Prompt-Engineering|Prompt Engineering]] (cách đặt câu hỏi).
