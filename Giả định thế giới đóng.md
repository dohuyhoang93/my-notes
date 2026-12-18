---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209160005"
name: "Giả định thế giới đóng"
skos:prefLabel: "Giả định thế giới đóng"
skos:altLabel:
  - "Closed-World Assumption"
  - "CWA"
skos:definition: "Giả định ngữ nghĩa rằng mọi mệnh đề không được khai báo là đúng thì được coi là sai hoặc không tồn tại; đối lập với giả định thế giới mở của RDF/OWL, là nền tảng cho việc kiểm tra dữ liệu thiếu."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Logic toán học]]"
skos:narrower: []
skos:related:
  - "[[SHACL]]"
  - "[[OWL]]"
  - "[[RDF]]"
  - "[[Hệ thống hình thức]]"
dateCreated: "2026-12-09T16:04:00+07:00"
dateModified: "2026-12-18T09:53:00+07:00"
inLanguage: "vi"
keywords:
  - closed-world
  - open-world
  - cwa
  - validation
tags:
  - closed-world
  - open-world
  - cwa
  - validation
source: "https://en.wikipedia.org/wiki/Closed-world_assumption"
creativeWorkStatus: "growing"
---

# Giả định thế giới đóng

## Định nghĩa cốt lõi (Definition)

**Giả định thế giới đóng** (Closed-World Assumption, CWA) là quy ước ngữ nghĩa: nếu một sự kiện (ground atom) **không được suy ra** hoặc không có trong cơ sở tri thức thì nó được coi là **sai**. Đối lập là **giả định thế giới mở** (Open-World Assumption, OWA): vắng mặt chỉ có nghĩa **chưa biết**, sự kiện có thể đúng trong một mô hình khác hoặc dữ liệu chưa về. Reiter (1978) hình thức hoá CWA cho cơ sở dữ liệu logic: thêm vào lý thuyết `T` phủ định của mọi ground atom dương không chứng minh được từ `T` — thao tác này **không đơn điệu** (thêm dữ kiện có thể rút lại kết luận cũ) và có thể gây **không nhất quán** nếu `T` không phải Horn hoặc không đóng đúng cách. Trong thực tế, CWA là nền của kiểm tra dữ liệu thiếu, ràng buộc toàn vẹn, truy vấn `NOT EXISTS` và phủ định trong Datalog; OWA là mặc định của [[RDF]], [[RDFS]], [[OWL]] và suy luận mô tả.

## Trực giác & ẩn dụ

Ẩn dụ **danh sách khách mời ở cửa phòng sự kiện**: bảo vệ cầm danh sách; ai không có tên thì **không được vào** — đây là CWA: vắng mặt trong danh sách được đọc thành "không được phép". Ẩn dụ khớp ở chỗ danh sách được **tuyên bố là đầy đủ** cho phạm vi đó (khách của bữa tiệc này), nên "không thấy tên" thực sự mang thông tin phủ định. Nó lệch ở chỗ: trong logic mở, cùng câu hỏi "có tên không?" chỉ trả lời "chưa biết" — người đó có thể được mời qua kênh khác, danh sách đang đồng bộ. Một hệ "danh sách khách" định nghĩa rõ phạm vi đóng (chỉ khách của tiệc này) và có quy trình đảm bảo danh sách đầy đủ; nếu thiếu đồng bộ, CWA sẽ kết luận sai — chính là rủi ro "phạm vi dữ liệu chưa đóng".

Một ẩn dụ thứ hai: **sổ nợ**. Nếu sổ ghi "không có khoản nợ nào của An" thì kế toán hiểu là An hết nợ (CWA, khi sổ được xem là đầy đủ); nhưng nếu sổ mới chép một phần, "không thấy khoản nợ" chỉ là chưa biết (OWA). Ẩn dụ này làm lộ điểm cốt lõi: CWA **không phải tính chất của thế giới** mà là **quyết định về mô hình dữ liệu** — bạn đang tuyên bố "tập dữ liệu này đóng với phạm vi X".

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| 1. Logic hình thức | Mô hình, hệ quả, ground atom; Reiter 1978 | `T ⊨ P(a)`? Không ⇒ thêm `¬P(a)` |
| 2. Ngữ nghĩa phi đơn điệu | CWA, phủ định như thất bại (NAF), mô hình ổn định | Datalog `not p(X)`; Prolog |
| 3. Ngôn ngữ tri thức | RDFS/OWL mặc định OWA; SHACL kiểm tra dữ liệu; SPARQL `NOT EXISTS` | Hai đơn hàng `A91`, `A92` trong ví dụ dưới |
| 4. Cơ sở dữ liệu | Bảng đóng, `NOT NULL`, `UNIQUE`, `FOREIGN KEY`, logic ba giá trị với `NULL` | SQL: thiếu hàng ≠ `false` nếu có `NULL` |
| 5. Trong vault | Suy luận mở + kiểm tra đóng trong guardrail agent | [[SHACL]], [[OWL]], [[Triển khai guardrail ontology cho agent - từ slide tới code]] |

Đi từ tầng 1 xuống tầng 4: cùng một phép "vắng mặt ⇒ không", nhưng tầng 2 thêm rủi ro không nhất quán, tầng 3 tách **suy luận** khỏi **kiểm tra**, tầng 4 thêm sắc thái `NULL` (không biết) nằm giữa đúng và sai. Đi lên từ một cảnh báo `sh:minCount` tới tầng 1: câu hỏi đúng không phải "dữ liệu thiếu chưa?" mà là "**phạm vi dữ liệu này có được tuyên bố đóng không?**" — nếu graph staging chỉ có delta, CWA sẽ báo vi phạm oan cho field vốn nằm ở graph khác.

## Ví dụ dẫn chứng (worked example)

Cho graph RDF (ví dụ tự chế):

```turtle
:A91 a :Order ; :status :paid ; :refunded :refund1 .
:A92 a :Order .
```

Shape SHACL yêu cầu mọi `:Order` có đúng một `:status` thuộc tập đóng `{:created, :paid, :shipped, :refunded}`, và tối đa một `:refunded`:

```turtle
:OrderShape a sh:NodeShape ;
  sh:targetClass :Order ;
  sh:property [ sh:path :status ; sh:minCount 1 ; sh:maxCount 1 ;
                sh:in ( :created :paid :shipped :refunded ) ] ;
  sh:property [ sh:path :refunded ; sh:maxCount 1 ] .
```

Chạy validator (CWA): `:A91` đạt (có 1 `:status`, 1 `:refunded`); `:A92` **vi phạm** `sh:minCount 1` tại `:status` vì graph không có triple nào cho đường `:status` của nó. Nếu thêm `:A92 :status :shipped`, vi phạm biến mất — CWA nhạy với việc thêm dữ liệu. Nếu thêm `:A91 :refunded :refund2` (khác `:refund1`), SHACL báo vi phạm `maxCount 1`; trong khi đó reasoner [[OWL]] với `:refunded a owl:FunctionalProperty` sẽ **suy ra** `:refund1 owl:sameAs :refund2` thay vì báo lỗi (trừ khi hai cá thể được tuyên bố khác nhau). Với dữ liệu thiếu, reasoner OWL **không kết luận** `:A92` không có status — nó chỉ nói "chưa biết". Hai công cụ trả lời hai câu hỏi khác nhau trên cùng một graph.

Ví dụ thứ hai — phủ định như thất bại trong [[Datalog]] (ví dụ tự chế, rút gọn):

```
eligible(X) :- applicant(X), not has_degree(X).
applicant(an). applicant(binh). has_degree(binh).
```

Với CWA trên quan hệ `has_degree`, `not has_degree(an)` đúng vì không có sự kiện nào của `an`; `eligible(an)` được suy ra, còn `binh` không. Thêm `has_degree(an).` vào chương trình thì `eligible(an)` **biến mất** — minh hoạ tính phi đơn điệu. Đây là lý do trong hệ thống thực tế, CWA phải đi kèm **phạm vi đóng tường minh** (active domain / collection đã nạp đủ) và thứ tự nạp dữ liệu rõ ràng.

## So sánh & phân biệt

| Tiêu chí | CWA | OWA | NAF (Datalog/Prolog) | UNA (unique name assumption) |
|---|---|---|---|---|
| Câu hỏi | Không chứng minh được `P(a)` ⇒ `¬P(a)` | Không chứng minh được ⇒ chưa biết | Không chứng minh được `P(a)` ⇒ `not P(a)` trong thân luật | `a` và `b` khác tên ⇒ khác cá thể |
| Ngữ cảnh | CSDL, SHACL, ràng buộc toàn vẹn | OWL, RDF, suy luận mở | Chương trình logic, luật | SQL vs OWL (OWL mặc định **không** UNA) |
| Vai trò | Kiểm tra dữ liệu thiếu, validation | Suy diễn dưới thông tin không đầy đủ | Cài đặt phép "vắng mặt ⇒ sai" | Quyết định khi nào hai tên chỉ cùng một thực thể |
| Rủi ro | Báo lỗi oan khi dữ liệu chưa đủ; không nhất quán nếu áp bừa | Bỏ sót lỗi "thiếu field"; khó kiểm tra đóng | Phi đơn điệu, phụ thuộc thứ tự/ngữ cảnh | Nhầm cá thể khác nhau thành một hoặc ngược lại |

Hai hiểu lầm hay gặp. **"OWL cũng coi thiếu là sai"** — không; OWL mạnh ở kiểm tra nhất quán, yếu ở kiểm tra dữ liệu thiếu. **"SHACL chỉ là OWL + CWA"** — không hẳn; SHACL là ngôn ngữ kiểm tra shape trên một graph cụ thể, trả báo cáo vi phạm, không phải logic mô tả với mô hình và hệ quả. Ngoài ra, CWA và UNA là hai trục độc lập: CWA nói về *vị từ* (vắng mặt ⇒ sai), UNA nói về *cá thể* (khác tên ⇒ khác nhau); một hệ có thể có cái này mà không có cái kia. Trong SQL, bảng đóng nhưng `NULL` là "không biết" theo logic ba giá trị — nên `WHERE status <> 'paid'` không trả về hàng có `status IS NULL`. Đó là chi tiết rất dễ bỏ sót khi nói "SQL là closed-world".

## Ứng dụng trong vault & thực tế

- **Guardrail agent:** bài [[Triển khai guardrail ontology cho agent - từ slide tới code]] tách ba tầng: cú pháp (Pydantic), trạng thái ([[Máy trạng thái hữu hạn]] + event log), ngữ nghĩa ([[SHACL]] đóng + [[OWL]] mở). Nguyên tắc thực dụng: **suy luận bằng RDFS/OWL, kiểm tra bằng SHACL**. Với CWA, field thiếu (ví dụ `order_id`, `status`) bị chặn ngay trước khi ghi; với OWA, nó sẽ "hợp lệ nhưng chưa biết" và lọt qua.
- **Đồ thị tri thức & ontology:** [[RDF]] không có CWA; [[RDFS]]/[[OWL]] suy luận đơn điệu, nên thêm triple không làm mất kết luận cũ. [[TBox và ABox]] tách schema khỏi dữ liệu; [[SHACL]] kiểm ABox theo shape. [[Đồ thị tri thức]] thực tế thường ghép cả hai: ontology mở cho ngữ nghĩa, shape đóng cho chất lượng dữ liệu.
- **Datalog & luật:** [[Datalog]] không có phủ định là đơn điệu; bản có phủ định như thất bại (stratified Datalog) cần CWA trên từng quan hệ. [[Polonius của Rust Borrow checker]] dựa vào Datalog thuần (không NAF) nên giữ tính đơn điệu và dừng được.
- **Cơ sở dữ liệu quan hệ:** ràng buộc `NOT NULL`, `UNIQUE`, khóa ngoại là CWA hiện thân trong schema; [[Cơ sở dữ liệu quan hệ]] và SQL xử lý "không biết" bằng `NULL`/logic ba giá trị chứ không trộn với false.
- **Liên quan nhận thức:** [[Rủi ro ảo giác AI]] và [[Giới hạn nhận thức]] nhắc rằng "không có dữ liệu" ≠ "không tồn tại"; CWA là công cụ kỹ thuật nhưng cũng là một lựa chọn nhận thức luận cần khai báo.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Áp CWA lên graph chưa đầy đủ.** Nếu mới nạp delta hoặc graph staging thiếu dữ liệu nền, CWA biến "chưa nạp" thành "vi phạm". Cần tuyên bố phạm vi đóng và nạp đủ dữ liệu liên quan trước khi validate.
- **Nghĩ CWA tạo ra tri thức mới.** CWA chỉ thêm phủ định theo mặc định; nó không suy diễn thông tin ẩn như lý thuyết mở, và có thể mâu thuẫn với những gì sẽ xuất hiện sau đó (phi đơn điệu).
- **Nhầm CWA với UNA và với logic ba giá trị.** Ba khái niệm trả lời ba câu hỏi khác nhau; SQL "đóng" nhưng `NULL` là ngoại lệ quan trọng.
- **Dùng OWL để kiểm tra field bắt buộc.** Với OWA, thiếu `:status` chưa phải mâu thuẫn; muốn chặn phải dùng SHACL `minCount` hoặc ràng buộc CSDL.

Câu hỏi tự kiểm: (1) Tập dữ liệu này đóng với phạm vi nào, và ai đảm bảo đã nạp đủ? (2) Câu hỏi tôi cần là "dữ liệu có khớp shape/ràng buộc không" (CWA) hay "lý thuyết có nhất quán/suy ra được gì" (OWA)? (3) Nếu thêm dữ liệu sau này, kết luận hiện tại có thể bị rút lại không — tôi đã xử lý phi đơn điệu chưa?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Logic toán học]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[SHACL]], [[OWL]], [[RDF]], [[Hệ thống hình thức]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Wikipedia:** [Closed-world assumption](https://en.wikipedia.org/wiki/Closed-world_assumption) — định nghĩa, so sánh với OWA.
- **Bài giảng:** [Open-world assumption](https://en.wikipedia.org/wiki/Open-world_assumption).
- **Đặc tả liên quan:** [SHACL – W3C](https://www.w3.org/TR/shacl/).
- **Reiter (1978):** [On Closed World Data Bases](https://link.springer.com/chapter/10.1007/978-1-4684-3384-5_3) — trong *Logic and Data Bases*, tr. 55–76.
- [Negation as failure](https://en.wikipedia.org/wiki/Negation_as_failure)
- [Unique name assumption](https://en.wikipedia.org/wiki/Unique_name_assumption)
- [Three-valued logic](https://en.wikipedia.org/wiki/Three-valued_logic)
- [OWL 2 Overview – W3C](https://www.w3.org/TR/owl2-overview/)
- **Kết nối trong vault:** [[SHACL]] (áp dụng CWA), [[OWL]] (OWA), [[Logic toán học]] (nền), [[RDF]], [[TBox và ABox]], [[Datalog]], [[Triển khai guardrail ontology cho agent - từ slide tới code]].
