---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261208134403"
name: "Đồ thị tri thức"
skos:prefLabel: "Đồ thị tri thức"
skos:altLabel:
  - "Knowledge Graph"
  - "KG"
skos:definition: "Cơ sở tri thức sử dụng mô hình dữ liệu dạng đồ thị để tích hợp, liên kết các thực thể và biểu diễn ngữ nghĩa."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Ontology (tin học)]]"
skos:narrower:
  - "[[RDF]]"
  - "[[GraphRAG]]"
skos:related:
  - "[[Bản thể học]]"
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[SHACL]]"
  - "[[Đồ thị khai báo và đồ thị đột sinh]]"
dateCreated: "2026-12-08T13:44:03+07:00"
dateModified: "2026-12-22T14:47:00+07:00"
inLanguage: "vi"
keywords:
  - cs
  - ontology
tags:
  - cs
  - ontology
creativeWorkStatus: "evergreen"
---

# Đồ thị tri thức

## Định nghĩa cốt lõi (Definition)

**Đồ thị tri thức (knowledge graph, KG)** là mạng lưới gồm các **nút** (thực thể, khái niệm, sự kiện) và các **cạnh** (quan hệ ngữ nghĩa có nhãn), được biểu diễn theo một lược đồ nhất định để máy tính lưu trữ, liên kết, truy vấn và suy luận tri thức. Các thực thể thường có định danh ổn định (IRI/URI), mỗi cạnh là một phát biểu như `Bơm-01 thuộcVề DâyChuyền-A`.

Đồ thị tri thức là **dạng triển khai** của [[Ontology (tin học)]]: ontology khai báo lớp, quan hệ và ràng buộc (TBox), còn đồ thị chứa các sự kiện cụ thể (ABox). Nhờ tách hai lớp này, nút và cạnh không chỉ là dữ liệu liên kết mà còn **tính được ngữ nghĩa** — truy vấn được theo quan hệ, suy ra kiểu mới bằng luật, và kiểm tra dữ liệu bằng ràng buộc như [[SHACL]]. Không có ontology làm xương sống, đồ thị chỉ là mạng liên kết khó kiểm chứng.

Điểm cần phân biệt: "đồ thị tri thức" không đồng nghĩa với "cơ sở dữ liệu đồ thị" (đồ thị lưu nút–cạnh tuỳ ý) hay "mạng liên kết tự do". Điều làm nó thành *tri thức* là ngữ nghĩa được khai báo, dùng chung và có thể kiểm chứng.

## Trực giác & ẩn dụ

Ẩn dụ: **bản đồ đường đi có ký hiệu loại đường** so với **túi giấy ghi chú rời**. Trong túi, mỗi mẩu giấy ghi một sự thật; trên bản đồ, "A là bạn của B" và "B làm ở C" được nối bằng con đường có tên, đi theo đường nối để trả lời "A quen ai ở C". Ký hiệu loại đường (quốc lộ, sông, đường sắt) tương ứng lớp và quan hệ của ontology; nếu ký hiệu tuỳ tiện, câu trả lời không kiểm chứng được.

Ẩn dụ khớp ở chỗ: nút là cột mốc, cạnh là đường có nhãn, truy vấn là duyệt đường. Chỗ **chưa khớp**: bản đồ giấy không tự suy ra con đường mới, còn ở đây luật ontology (lớp con, quan hệ bắc cầu, quan hệ ngược) cho phép suy diễn — và cũng chính là chỗ có thể sai nếu dữ liệu hoặc luật sai. Ngoài ra bản đồ không bao giờ "đầy đủ": thiếu dữ liệu không có nghĩa là phủ định, liên hệ [[Giả định thế giới đóng]].

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ý nghĩa thực dụng |
|---|---|---|
| **Lý thuyết nền** | Mô hình dữ liệu đồ thị; ngữ nghĩa hình thức; họ chuẩn [[RDF]], [[RDFS]], [[OWL]] | Cho phép xiết các phát biểu thành dạng kiểm chứng được |
| **Lược đồ & ràng buộc** | [[TBox và ABox]]: lớp, quan hệ, tiên đề; [[SHACL]] kiểm tra dữ liệu; [[Datalog]] cho truy vấn và định nghĩa đệ quy | Tách tri thức phổ quát khỏi sự kiện cụ thể |
| **Dữ liệu & truy vấn** | Bộ ba (triple) hoặc đồ thị có nhãn; SPARQL/Cypher; làm sạch và đồng nhất thực thể | Chất lượng thực thể quyết định chất lượng suy luận |
| **Hệ thống thật** | Wikidata, Google Knowledge Graph; đồ thị tri thức trong y tế, tài chính, tuân thủ; nền tảng cho [[GraphRAG]] | Đồ thị không chỉ để lưu mà để nối tri thức và truy hồi |
| **Trong vault này** | Frontmatter Schema.org/SKOS và wikilink; [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]; [[MOC - AI và Bản thể học]] | Vault là đồ thị ngữ nghĩa cỡ nhỏ: nút là note, cạnh là `broader`/`about`/`mentions` |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải dữ liệu nhà máy thật.)*

Một đồ thị nhỏ về thiết bị của một dây chuyền:

- **TBox:** `Máy bơm` là lớp con của `Thiết bị`; `lắpỞ` và `chứa` là hai quan hệ ngược nhau; `Thiết bị` và `Con người` rời nhau (disjoint).
- **ABox:** `Bơm-01` thuộc lớp `Máy bơm`; `Bơm-01` có bộ phận `Van-01`; `Van-01` lắp ở `DâyChuyền-A`; `DâyChuyền-A` sản xuất `SảnPhẩm-X`.
- **Suy luận:** vì `Máy bơm` là `Thiết bị`, `Bơm-01` cũng là `Thiết bị`; từ `Van-01 lắpỞ DâyChuyền-A` suy ra `DâyChuyền-A chứa Van-01`; câu hỏi "thiết bị nào có bộ phận nằm trên Dây chuyền A?" được trả lời bằng cách lần theo các cạnh thay vì đoán theo từ khoá.
- **Kiểm chứng:** ràng buộc [[SHACL]] bắt lỗi một thiết bị thiếu quan hệ `thuộcVề`; bước đồng nhất thực thể phát hiện `P-01` và `Bơm 01` thực ra cùng một máy. Bài học: sai ở lược đồ, ở đồng nhất thực thể hay ở suy luận đều lan ra toàn bộ câu trả lời, nên phải kiểm tra trên tập nhỏ trước khi mở rộng.

## So sánh & phân biệt

| Tiêu chí | **Đồ thị tri thức** | **Cơ sở dữ liệu đồ thị** | **Bảng quan hệ** | **Vector embedding** |
|---|---|---|---|---|
| Đơn vị | Thực thể + quan hệ có ngữ nghĩa (RDF/OWL) | Nút và cạnh theo lược đồ tuỳ chọn | Hàng và cột dạng bảng | Vector ngữ nghĩa ([[Embedding]]) |
| Ngữ nghĩa | Khai báo, suy diễn được | Phụ thuộc ứng dụng | Ràng buộc SQL | Ngầm trong trọng số mô hình |
| Suy luận | Có (RDFS/OWL, [[Datalog]]) | Qua truy vấn đồ thị | JOIN và truy vấn | Tương đồng ngữ nghĩa, không suy diễn logic |
| Điểm yếu | Khó xây dựng, khó làm sạch | Không tự suy diễn | Quan hệ nhiều bậc kém linh hoạt | Không nối quan hệ tường minh ([[GraphRAG]] bổ sung) |

**Phân biệt:** đồ thị tri thức rộng hơn đồ thị thực thể rút tự động bằng LLM trong một hệ [[GraphRAG]] — đồ thị đó có thể chưa được kiểm chứng bằng ontology. [[Bản thể học]] (nhánh triết học) khác [[Ontology (tin học)]] (lược đồ hình thức); note này thuộc nhánh tin học. [[GraphRAG]] là kiến trúc truy hồi dùng đồ thị, không phải bản thân kho tri thức. [[RDF]] và [[GraphRAG]] là hai khái niệm hẹp hơn theo phân cấp hiện có: một chuẩn biểu diễn và một kiến trúc ứng dụng.

## Ứng dụng trong vault & thực tế

- **Vault như đồ thị:** mỗi note là một nút; frontmatter khai báo lĩnh vực, lớp, quan hệ `skos:broader`/`skos:narrower`, `about`, `mentions`; MOC là trang điều hướng; công cụ kiểm tra của vault rà liên kết gãy và tính đối xứng của phân cấp.
- **Truy hồi có cấu trúc:** [[GraphRAG]] dùng đồ thị để trả lời câu hỏi đa bước mà [[RAG]] vector dễ hụt; [[Mô hình ngôn ngữ lớn]] nhận đồ thị làm ngữ cảnh có cấu trúc.
- **Chuẩn hoá tri thức:** [[RDF]], [[RDFS]], [[OWL]], [[SHACL]] cùng Schema.org và SKOS; liên hệ [[TBox và ABox]], [[Datalog]], [[Giả định thế giới đóng]].
- **Truy vết sự kiện:** [[Event Sourcing]] lưu chuỗi sự kiện; đồ thị là trạng thái rút ra từ sự kiện nên có thể kiểm chứng lại — một cách xây niềm tin vào dữ liệu tri thức.
- **Thực tế doanh nghiệp:** dùng cho quản lý tài sản, tri thức sản phẩm, tuân thủ. Thất bại thường do không ai chịu trách nhiệm về lược đồ và chất lượng dữ liệu chứ không phải do công nghệ.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — Nhầm với cơ sở dữ liệu đồ thị hoặc mạng liên kết tự do:** thiếu lược đồ thì khó kiểm chứng.
- **Lỗi 2 — Trộn TBox và ABox:** không phân biệt tri thức phổ quát với sự kiện cụ thể.
- **Lỗi 3 — Xem suy luận là chân lý:** dữ liệu sai hoặc luật sai cho kết luận sai.
- **Lỗi 4 — Bỏ qua đồng nhất thực thể:** một người hay một thiết bị bị tách thành nhiều mã.
- **Lỗi 5 — Cho rằng đồ thị "đầy đủ":** thiếu dữ liệu không có nghĩa là phủ định ([[Giả định thế giới đóng]]).
- **Hỏi tự kiểm:** Ai duy trì lược đồ? Câu hỏi nào cần duyệt đường, câu nào chỉ cần tra nút? Có cơ chế kiểm định dữ liệu nhập không? Có truy vết từ kết luận suy luận về phát biểu gốc không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Ontology (tin học)]]
* **Khái niệm hẹp hơn (Narrower):** [[RDF]], [[GraphRAG]]
* **Khái niệm liên quan ngang hàng (Related):** [[Bản thể học]], [[Mô hình ngôn ngữ lớn]], [[SHACL]]

## Liên kết trong vault

- [[Ontology (tin học)]]
- [[RDF]]
- [[RDFS]]
- [[OWL]]
- [[SHACL]]
- [[TBox và ABox]]
- [[Datalog]]
- [[GraphRAG]]
- [[GraphRAG Zero]]
- [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
- [[Bản thể học]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Ghi chú:** frontmatter hiện không khai báo trường `source` ngoài; nội dung đối chiếu với các note nội bộ [[Ontology (tin học)]], [[RDF]], [[SHACL]], [[GraphRAG]] và [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]].
