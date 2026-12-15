---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209160003"
name: "OWL"
skos:prefLabel: "OWL"
skos:altLabel:
  - "Web Ontology Language"
  - "Ngôn ngữ bản thể học web"
skos:definition: "Ngôn ngữ bản thể học hình thức của W3C xây trên RDF, dựa trên logic mô tả (Description Logic), cho phép khai báo tiên đề ràng buộc như functional, cardinality, disjointness, oneOf và suy luận tính nhất quán."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[RDF]]"
skos:narrower: []
skos:related:
  - "[[RDFS]]"
  - "[[SHACL]]"
  - "[[Hệ tiên đề hình thức]]"
  - "[[Logic toán học]]"
  - "[[Ontology (tin học)]]"
  - "[[RDF]]"
dateCreated: "2026-12-09T16:02:00+07:00"
dateModified: "2026-12-15T16:00:17+07:00"
inLanguage: "vi"
keywords:
  - owl
  - ontology
  - description-logic
  - reasoner
tags:
  - owl
  - ontology
  - description-logic
  - reasoner
source: "https://www.w3.org/TR/owl2-overview/"
creativeWorkStatus: "growing"
---

# OWL

## Định nghĩa cốt lõi (Definition)

OWL (Web Ontology Language) là ngôn ngữ **tiên đề** cho bản thể học, chạy trên nền [[RDF]]. Khác với [[RDFS]] chỉ suy diễn kiểu, OWL diễn đạt được các ràng buộc hình thức và cho phép reasoner phát hiện **mâu thuẫn logic** trong đồ thị.

Nói ngắn: RDFS nói *"cái gì liên quan tới cái gì"*; OWL nói *"cái gì bị cấm"*.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[RDF]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[RDFS]], [[SHACL]], [[Hệ tiên đề hình thức]], [[Logic toán học]], [[Ontology (tin học)]]

## Nội dung chính

### Các tiên đề hay dùng trong guardrail nghiệp vụ

| Tiên đề OWL | Diễn đạt | Bắt lỗi gì |
|---|---|---|
| `owl:FunctionalProperty` | Quan hệ chỉ có tối đa một giá trị | Refund lần thứ hai trên cùng order |
| `owl:disjointWith` | Hai lớp không thể giao nhau | Trả tiền cho nhân viên hỗ trợ thay vì người mua |
| `owl:oneOf` | Giá trị thuộc một tập hữu hạn | Trạng thái bịa: `"probably shipped"` |
| `owl:TransitiveProperty` | Quan hệ bắc cầu | Chuỗi `ancestorOf`/`partOf` không đóng |
| `owl:inverseOf` | Quan hệ nghịch đảo | Một chiều đúng, chiều kia thiếu |
| `owl:propertyDisjointWith` | Hai quan hệ loại trừ nhau | Cùng một cặp vừa `parentOf` vừa `siblingOf` |
| `owl:cardinality` / `owl:minCardinality` | Số lượng chính xác/tối thiểu | Đơn hàng thiếu hoặc thừa bản ghi |

### Open-world: điểm phải hiểu đúng

OWL mặc định là **open-world**: thiếu một sự kiện không có nghĩa sự kiện đó sai, mà là *chưa biết*. Vì vậy OWL mạnh ở **kiểm tra nhất quán** (consistency), yếu ở **kiểm tra dữ liệu thiếu**. Muốn chặn "thiếu field" phải dùng [[SHACL]] hoặc [[Giả định thế giới đóng]].

### Profile và chi phí suy luận

OWL 2 có các profile nhẹ hơn để chạy được trong production:

- **OWL 2 EL** — ontology lớn, suy luận đa thức.
- **OWL 2 QL** — truy vấn trên cơ sở dữ liệu quan hệ.
- **OWL 2 RL** — cài đặt bằng rule engine (phù hợp pipeline agent).

Chọn profile là đánh đổi giữa **khả năng biểu đạt** và **độ trễ**. Trong vòng lặp agent, thường chỉ dùng RL hoặc một tập axiom nhỏ thay vì OWL DL đầy đủ.

### OWL không thay thế validation

Một reasoner OWL trả lời "đồ thị có nhất quán không", không trả lời "hành động này có được phép xảy ra ở trạng thái hiện tại không". Câu hỏi thứ hai cần thêm [[Máy trạng thái hữu hạn]] và shape kiểm tra.

## Ghi nguồn

- **W3C – OWL 2 Overview:** <https://www.w3.org/TR/owl2-overview/> — đặc tả và các profile.
- **Wikipedia:** [Web Ontology Language](https://en.wikipedia.org/wiki/Web_Ontology_Language) — tổng quan, lịch sử.
- **Bài giảng tham khảo:** [OWL 2 Web Ontology Language Profiles](https://www.w3.org/TR/owl2-profiles/).
- **Kết nối trong vault:** [[RDFS]] (tầng dưới), [[SHACL]] (validation thực dụng), [[Hệ tiên đề hình thức]] (nền logic).

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
