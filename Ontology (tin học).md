---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261215160001"
name: "Ontology (tin học)"
skos:prefLabel: "Ontology (tin học)"
skos:altLabel:
  - "Ontology (computer science)"
  - "Computational ontology"
  - "Bản thể học máy tính"
skos:definition: "Đặc tả hình thức, máy đọc được của một miền tri thức — gồm lớp, thuộc tính, quan hệ và ràng buộc — để hệ thống suy luận và kiểm tra tính nhất quán. Khác bản thể học triết học ở chỗ đây là một artifact kỹ thuật: có thể viết, kiểm tra, phiên bản hoá và triển khai."
skos:inScheme: "Ontology"
skos:broader: []
skos:narrower:
  - "[[Đồ thị tri thức]]"
  - "[[TBox và ABox]]"
skos:related:
  - "[[Bản thể học]]"
  - "[[RDF]]"
  - "[[RDFS]]"
  - "[[OWL]]"
  - "[[SHACL]]"
  - "[[AI-Agent]]"
  - "[[Neurosymbolic-AI]]"
  - "[[GraphRAG]]"
dateCreated: "2026-12-15T16:00:01+07:00"
dateModified: "2026-12-17T19:00:00+07:00"
inLanguage: "vi"
keywords:
  - ontology
  - ontology-engineering
  - tbox-abox
  - owl
  - schema
tags:
  - ontology
  - ontology-engineering
  - tbox-abox
  - owl
  - schema
source: "https://www.w3.org/TR/owl2-overview/"
creativeWorkStatus: "growing"
---

# Ontology (tin học)

## Định nghĩa cốt lõi (Definition)

Một **ontology** trong tin học là một *đặc tả hình thức của một miền tri thức*: nó khai báo **có những loại thực thể nào**, **chúng có thuộc tính gì**, **quan hệ giữa chúng ra sao**, và **ràng buộc nào phải luôn đúng**. Đặc tả đó được viết bằng ngôn ngữ máy đọc được (RDF/OWL/SHACL, hoặc bộ từ vựng như Schema.org), nên có thể nạp vào máy để suy luận, không chỉ để người đọc.

> [!important] Đây là nghĩa kỹ thuật, không phải nghĩa triết học
> Câu hỏi triết học "cái gì tồn tại?" thuộc [[Bản thể học]]. Câu hỏi kỹ thuật ở đây là "mô tả miền này bằng những lớp và ràng buộc nào để máy kiểm tra được?". Cùng một từ gốc Hy Lạp, hai nghề khác nhau. Xem bảng phân biệt bên dưới.

## Phân biệt với Bản thể học (triết học)

| | [[Bản thể học]] | Ontology (tin học) |
|---|---|---|
| Bản chất | lập luận triết học | artifact kỹ thuật |
| Câu hỏi | Cái gì tồn tại? Có mấy phạm trù tồn tại? | Làm sao mô tả miền này để máy suy luận? |
| Sản phẩm | phạm trù, lập luận | file `.owl`, `.ttl`, `.jsonld`, bộ từ vựng |
| Tiêu chí đúng | nhất quán lập luận | nhất quán hình thức + khả năng suy luận + độ phủ |
| Kiểm tra được bằng máy? | không | có (reasoner, SHACL validator) |
| Ví dụ | Aristotle, Heidegger, "ontological commitment" | Schema.org, CIDOC-CRM, Gene Ontology, SNOMED CT |

Quan hệ giữa hai thứ **không phải** cha–con trong cây phân loại: ontology tin học *chịu ảnh hưởng* của bản thể học triết học (nó buộc phải chọn một cam kết bản thể luận: thực thể là gì, sự kiện là gì), nhưng nó không phải "một loại bản thể học triết học". Đây là lý do hai note tách nhau thay vì lồng nhau.

## Một ontology chứa gì

| Thành phần | Ý nghĩa | Ví dụ |
|---|---|---|
| **Class** (lớp) | loại thực thể trong miền | `Order`, `Customer`, `Refund` |
| **Property** (thuộc tính) | dữ liệu gắn vào lớp | `orderDate`, `amount` |
| **Relation** (quan hệ) | liên kết giữa hai lớp | `Order → placedBy → Customer` |
| **Constraint** (ràng buộc) | điều kiện luôn đúng | "mọi `Refund` phải trỏ tới một `Order` đã tồn tại" |
| **Individual** (cá thể) | dữ liệu cụ thể | `Order/A91` |

Hai tầng cần phân biệt khi thiết kế:

- **TBox (terminological):** phần lược đồ — lớp, thuộc tính, tiên đề. Thay đổi chậm, cần review.
- **ABox (assertional):** phần dữ liệu — các sự kiện cụ thể. Thay đổi liên tục.

Cùng một cặp khái niệm này xuất hiện lại trong [[RDF]] dưới dạng "RDF tự nó không có ràng buộc, ràng buộc đến từ tầng trên".

## Công cụ và các tầng ngôn ngữ

Chuỗi công cụ chuẩn của vault (đọc theo thứ tự tăng dần sức mạnh):

[[RDF]] → [[RDFS]] → [[OWL]] → [[SHACL]]

- **RDF** — mô hình bộ ba (subject–predicate–object), chưa có ràng buộc.
- **RDFS** — thêm phân cấp lớp và suy diễn kiểu (domain/range).
- **OWL** — tiên đề hình thức (disjoint, cardinality, inverse), kiểm tra nhất quán bằng reasoner.
- **SHACL** — kiểm tra dữ liệu theo shape, theo [[Giả định thế giới đóng]]: không khai báo thì coi là thiếu.

Công cụ soạn và kiểm: Protégé (dựng ontology), reasoner HermiT/ELK (OWL), pySHACL (kiểm dữ liệu), và các bộ từ vựng công khai như Schema.org để tái dùng thay vì tự định nghĩa lại.

## Vì sao tác nhân AI cần

LLM sinh ra hành động dưới dạng văn bản hoặc JSON — không có gì bảo đảm các trường đó khớp với mô hình miền. Ontology biến "niềm tin" của mô hình thành thứ **kiểm tra được**: hành động được chiếu vào ABox, đối chiếu với TBox, và bị chặn nếu vi phạm ràng buộc. Đây chính là lập luận của [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] và phần triển khai trong [[Triển khai guardrail ontology cho agent - từ slide tới code]].

> [!warning] Ontology không thay được LLM
> Nó chỉ trả lời được câu hỏi *nhất quán*, không trả lời được câu hỏi *đúng với thực tế*. Một ontology sai (thiếu lớp, đặt sai ràng buộc) sẽ chặn nhầm hành động hợp lệ — và tệ hơn một LLM ảo giác, vì nó chặn một cách tự tin.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** (không có — đây là **top concept** của lĩnh vực `Ontology`)
* **Khái niệm hẹp hơn (Narrower):** [[Đồ thị tri thức]], [[TBox và ABox]]
* **Khái niệm liên quan ngang hàng (Related):** [[Bản thể học]], [[RDF]], [[RDFS]], [[OWL]], [[SHACL]], [[AI-Agent]], [[Neurosymbolic-AI]], [[GraphRAG]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **OWL 2 Overview (W3C):** <https://www.w3.org/TR/owl2-overview/> — đặc tả và ví dụ tiên đề.
- **Wikipedia:** [Ontology (information science)](https://en.wikipedia.org/wiki/Ontology_(information_science)) — tổng quan nghĩa kỹ thuật.
- **Wikipedia:** [Ontology engineering](https://en.wikipedia.org/wiki/Ontology_engineering) — quy trình xây và bảo trì.
- **Nguồn trong vault:** [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] (kiến trúc hai lớp), `_support/why AI need ontology.txt` (transcript gốc).
