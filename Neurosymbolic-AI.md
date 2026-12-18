---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209150001"
name: "Neurosymbolic AI"
skos:prefLabel: "Neurosymbolic AI"
skos:altLabel:
  - "Neuro-Symbolic AI"
skos:definition: "Definition of Neurosymbolic AI in the context of knowledge management and Artificial Intelligence & LLM."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Trí tuệ nhân tạo]]"
skos:related:
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[Hệ tiên đề hình thức]]"
  - "[[Logic toán học]]"
  - "[[OWL]]"
  - "[[SHACL]]"
  - "[[Ontology (tin học)]]"
dateCreated: "2026-12-09T14:52:34+07:00"
dateModified: "2026-12-18T23:32:00+07:00"
inLanguage: "vi"
keywords:
  - neurosymbolic
  - symbolic-ai
  - hybrid-ai
  - knowledge-representation
tags:
  - neurosymbolic
  - symbolic-ai
  - hybrid-ai
  - knowledge-representation
source: "https://vi.wikipedia.org/wiki/Trí_tư_Neurosymbolic"
creativeWorkStatus: "growing"
---

# Neurosymbolic AI

## Định nghĩa cốt lõi (Definition)

**Neurosymbolic AI** (AI lai thần kinh–biểu tượng) là hướng nghiên cứu kết hợp hai dòng truyền thống của [[Trí tuệ nhân tạo]]: **mạng nơ-ron/học sâu** giỏi nhận dạng mẫu, xử lý ngôn ngữ và suy luận xác suất từ dữ liệu, với **biểu tượng và logic** giỏi biểu diễn tri thức tường minh, ràng buộc và suy diễn có thể kiểm chứng. Mục tiêu là hệ thống vừa học được từ dữ liệu, vừa lý luận được theo quy tắc, tránh cả sự cứng nhắc của hệ chuyên gia viết tay lẫn tính khó kiểm soát của mô hình xác suất thuần túy. Trong vault, đây là khái niệm con của [[Trí tuệ nhân tạo]], liên kết với [[Mô hình ngôn ngữ lớn]], [[Hệ tiên đề hình thức]], [[Logic toán học]], [[OWL]], [[SHACL]] và [[Ontology (tin học)]].

## Trực giác & ẩn dụ

Hãy hình dung một **kiến trúc sư giỏi phác thảo ý tưởng** và một **kỹ sư kiểm định** có sổ tay quy chuẩn. Kiến trúc sư (phần neural) nhìn bản vẽ, hiểu ngữ cảnh, đề xuất phương án sáng tạo nhưng đôi khi bỏ sót ràng buộc chịu lực. Kỹ sư kiểm định (phần symbolic) không sáng tạo bằng nhưng áp dụng đúng công thức, phát hiện mâu thuẫn và chỉ cho phép phương án hợp lệ. Hệ thống tốt là sự cộng tác: người đề xuất và người cấp phép.

Ẩn dụ khác là **bộ gõ tự động dự đoán từ** kèm **từ điển ngữ pháp**: mô hình xác suất gợi ý câu trôi chảy, từ điển và luật ngữ pháp chặn câu vô nghĩa. Chỗ ẩn dụ **không khớp hoàn toàn**: ngôn ngữ tự nhiên mềm dẻo nên không thể viết luật bao phủ mọi câu; tương tự, biểu tượng không thể mô tả trọn thế giới mở. Vì vậy Neurosymbolic AI không phải "dùng luật thay cho mạng nơ-ron" mà là tìm cách phân vai: phần nào để học từ dữ liệu, phần nào giao cho ràng buộc hình thức kiểm tra được.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Điều kiện để tầng trên đáng tin |
|---|---|---|
| **Lý thuyết nền** | Hai truyền thống neural và symbolic trong [[Trí tuệ nhân tạo]]; logic, biểu diễn tri thức, tính toán xác suất | Hiểu giới hạn của mỗi truyền thống, không cực đoan một phía |
| **Biểu diễn tri thức** | [[Ontology (tin học)]] mô tả lớp, thuộc tính, ràng buộc; [[RDF]], [[RDFS]], [[OWL]] hình thức hóa; [[Hệ tiên đề hình thức]] làm nền | Khái niệm và ràng buộc phải rõ, tránh mơ hồ |
| **Học & diễn giải** | [[Mô hình ngôn ngữ lớn]] / mạng nơ-ron chuyển dữ liệu phi cấu trúc thành đề xuất, phân loại, quan hệ ứng viên; kiểm chứng kiểu | Đầu ra phải được chuẩn hóa để đối chiếu với biểu tượng |
| **Kiểm chứng & ràng buộc** | Lý luận luật Horn (ví dụ [[Datalog]]), OWL reasoner kiểm nhất quán, [[SHACL]] kiểm shape theo [[Giả định thế giới đóng]]; [[Lý thuyết kiểu (type theory)]] cho kiểm tra kiểu | Ràng buộc phải khả thi về chi phí và không chặn nhầm ngoại lệ hợp lệ |
| **Ứng dụng có giám sát** | [[AI-Agent]] đề xuất hành động, cổng ontology cho phép; [[Human-in-the-loop]] khi không chắc chắn | Con người hiểu vì sao bị chặn và có đường leo thang |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải kết quả đo hay hệ thống cụ thể.)*

Một hệ thống tiếp nhận yêu cầu hoàn tiền từ người dùng. Phần neural gồm một mô hình ngôn ngữ đọc tin nhắn khiếu nại và đề xuất một hành động có cấu trúc: loại hành động (`refund`), mã đơn hàng, số tiền, lý do. Phần symbolic gồm một ontology nhỏ về đơn hàng, khách hàng, khoản hoàn tiền và các ràng buộc: mỗi đơn chỉ hoàn tiền một lần; số tiền không vượt quá số đã thanh toán; người nhận tiền phải là khách hàng của đơn, không phải bộ phận hỗ trợ.

Quy trình minh hoạ:

1. **Neural đề xuất:** mô hình đọc khiếu nại và xuất JSON ứng viên. Ở một ca khó, tin nhắn mơ hồ khiến mô hình suy đoán "có lẽ đã giao" dù chưa có dữ kiện.
2. **Kiểm cấu trúc:** bản đề xuất phải đúng lược đồ và kiểu dữ liệu; thiếu trường bắt buộc thì trả lỗi cho mô hình sửa.
3. **Kiểm ngữ nghĩa:** đối chiếu với kho dữ liệu và ontology. Trạng thái "đã giao" là một giá trị trong tập cho phép chứ không thể tự bịa; nếu mâu thuẫn, đề xuất bị từ chối kèm lý do cụ thể.
4. **Sửa hoặc chuyển người:** mô hình nhận thông báo có cấu trúc và thử lại trong giới hạn nhất định; quá số lần hoặc vượt rủi ro thì chuyển [[Human-in-the-loop]].

Điều đáng chú ý: mô hình vẫn là phần "hiểu ngôn ngữ" không thể thay thế, còn logic đảm bảo không có khoản hoàn tiền lần hai hay người nhận sai. Nếu bỏ lớp symbolic, lỗi nghiệp vụ lọt ra thực tế; nếu bỏ lớp neural, hệ thống không đọc nổi yêu cầu tự nhiên và quay lại bế tắc của hệ chuyên gia viết tay.

## So sánh & phân biệt

| Tiêu chí | **Neurosymbolic AI** | **AI thuần neural (học sâu)** | **Hệ chuyên gia / symbolic thuần** | **[[RAG]] / [[GraphRAG]]** |
|---|---|---|---|---|
| Nguồn tri thức | Học từ dữ liệu + ràng buộc biểu tượng | Từ trọng số mô hình | Luật viết tay | Ngữ cảnh truy hồi lúc suy luận |
| Diễn giải được | Một phần: ràng buộc và lý do từ chối rõ | Thấp, khó truy vết | Cao | Trung bình, tùy chất lượng truy hồi |
| Xử lý mơ hồ | Tốt nhờ phần neural | Tốt | Kém, dễ vỡ | Tốt nhưng phụ thuộc truy hồi |
| Kiểm chứng logic | Có, nhờ lý luận/ràng buộc | Không chắc chắn | Có | Không đảm bảo, chỉ cung cấp bằng chứng |
| Đánh đổi chính | Phức tạp tích hợp, chi phí suy luận | [[AI Hallucination]], khó kiểm soát | Khó mở rộng thế giới mở | Không thay thế ràng buộc cứng |

Cần phân biệt **Neurosymbolic AI** với **symbolic AI thuần** (chỉ dựa vào luật và logic, không học biểu diễn từ dữ liệu) và với **các kỹ thuật tăng cường ngữ cảnh** như RAG. RAG đưa bằng chứng vào ngữ cảnh để giảm ảo giác, nhưng bằng chứng đưa vào vẫn có thể bị diễn giải sai; neurosymbolic bổ sung lớp kiểm tra hình thức để xác nhận hoặc bác bỏ hành động đề xuất.

## Ứng dụng trong vault & thực tế

- **Trong vault:** [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] phân tích luận điểm "agent đề xuất, ontology cho phép"; [[Triển khai guardrail ontology cho agent - từ slide tới code]] hiện thực hóa bằng ba tầng kiểm tra cú pháp–trạng thái–ngữ nghĩa với [[SHACL]], [[OWL]] và [[Máy trạng thái hữu hạn]].
- **Đồ thị tri thức và ngữ nghĩa:** [[Đồ thị tri thức]] và [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] cho thấy dữ liệu có cấu trúc giúp suy luận đa bước; [[TBox và ABox]] tách tri thức khái niệm khỏi khẳng định cá thể; [[Bản thể học]] cung cấp nền triết học về phạm trù.
- **Tác nhân và chuẩn kiểm chứng:** [[AI-Agent]] là đối tượng áp dụng; [[SHACL]] phù hợp làm cổng chặn dữ liệu theo thế giới đóng, còn OWL lý luận về nhất quán. [[Datalog]] là lựa chọn suy diễn luật Horn luôn dừng và giải thích được.
- **Thực tế:** ràng buộc giao dịch tài chính, hồ sơ y tế, cấu hình thiết bị công nghiệp, kiểm tra quy tắc trong phần mềm — nơi cần vừa hiểu ngôn ngữ tự nhiên vừa bảo đảm quy tắc cứng. [[Đánh giá rủi ro khi ứng dụng LLM vào quy trình tự động hóa]] đặt câu hỏi về sai số và điểm nghẽn khi đưa LLM vào dây chuyền quyết định; [[Rủi ro ảo giác AI]] và [[AI Hallucination]] là động lực trực tiếp.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — Cứ thêm ontology là đủ an toàn:** ontology sai hoặc thiếu ràng buộc sẽ cho kết quả "tất định nhưng sai"; cần kiểm thử chính bộ ràng buộc bằng các lỗi đã biết.
- **Lỗi 2 — Quét toàn bộ đồ thị mỗi bước:** chậm và tốn kém; nên nạp ontology một lần, kiểm tra phần thay đổi (delta) mỗi vòng.
- **Lỗi 3 — Đòi ontology mô tả toàn bộ thế giới mở:** đó là vết xe đổ của hệ chuyên gia; nên dùng tập luật giới hạn cho miền nghiệp vụ cụ thể.
- **Lỗi 4 — Bỏ qua kiểm tra trạng thái:** ràng buộc tĩnh không biết hành động đã xảy ra chưa; cần bổ sung máy trạng thái và nhật ký sự kiện.
- **Lỗi 5 — Dùng từ vựng như Schema.org/SKOS làm hàng rào logic:** chúng mô tả ngữ nghĩa nhưng thiếu ràng buộc số lượng/phân ly kiểu OWL/SHACL.

**Câu hỏi tự kiểm:** (1) Phần nào trong hệ thống của tôi cần học từ dữ liệu, phần nào phải chắc chắn theo quy tắc? (2) Khi ontology từ chối, người dùng và mô hình có nhận được lý do đủ rõ để sửa không? (3) Chi phí kiểm chứng mỗi vòng có nằm trong giới hạn chấp nhận được không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Trí tuệ nhân tạo]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Mô hình ngôn ngữ lớn]], [[Hệ tiên đề hình thức]], [[Logic toán học]], [[OWL]], [[SHACL]], [[Ontology (tin học)]]

## Liên kết trong vault

- [[Trí tuệ nhân tạo]]
- [[Mô hình ngôn ngữ lớn]]
- [[AI-Agent]]
- [[Prompt-Engineering]]
- [[Ontology (tin học)]]
- [[Đồ thị tri thức]]
- [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]]
- [[Triển khai guardrail ontology cho agent - từ slide tới code]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Wikipedia:** [Trí tuệ nhân tạo Neurosymbolic](https://vi.wikipedia.org/wiki/Trí_tự_Neurosymbolic) – Übersicht und Entwicklungsgeschichte.
- **Article chính:** "Neurosymbolic AI: The Third Wave" – Stanford – Phát triển từ năm 2019.
- **Kết nối trong vault:** [[Ontology (tin học)]] (cơ sở lý luận), [[Mô hình ngôn ngữ lớn]] (triển khai), [[Hệ tiên đề hình thức]] (khung lý luận), [[Logic toán học]] (công cụ chứng minh).
