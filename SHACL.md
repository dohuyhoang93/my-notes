---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209160004"
name: "SHACL"
skos:prefLabel: "SHACL"
skos:altLabel:
  - "Shapes Constraint Language"
  - "Ngôn ngữ ràng buộc hình dạng"
skos:definition: "Ngôn ngữ đặc tả của W3C dùng để khai báo shape và kiểm tra ràng buộc trên dữ liệu RDF theo giả định thế giới đóng; trả về báo cáo vi phạm thay vì suy diễn thêm sự kiện."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[RDF]]"
skos:narrower: []
skos:related:
  - "[[OWL]]"
  - "[[RDFS]]"
  - "[[Giả định thế giới đóng]]"
  - "[[Ontology (tin học)]]"
dateCreated: "2026-12-09T16:03:00+07:00"
dateModified: "2026-12-15T16:00:06+07:00"
inLanguage: "vi"
keywords:
  - shacl
  - validation
  - constraint
  - closed-world
tags:
  - shacl
  - validation
  - constraint
  - closed-world
source: "https://www.w3.org/TR/shacl/"
creativeWorkStatus: "growing"
---

# SHACL

## Định nghĩa cốt lõi (Definition)

SHACL (Shapes Constraint Language) là ngôn ngữ **kiểm tra** dữ liệu [[RDF]]: khai báo các *shape* (hình dạng hợp lệ của một nút hoặc thuộc tính), chạy validator, và nhận **báo cáo vi phạm** (`sh:ValidationReport`).

SHACL là công cụ thực dụng nhất để làm **guardrail tất định**: nó không suy diễn, không đoán, chỉ trả lời *"dữ liệu này có khớp shape không"*.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[RDF]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[OWL]], [[RDFS]], [[Giả định thế giới đóng]], [[Ontology (tin học)]]

## Nội dung chính

### Cấu trúc một shape

| Thành phần | Ý nghĩa |
|---|---|
| `sh:targetClass` / `sh:targetNode` | Đối tượng được kiểm tra |
| `sh:property` + `sh:path` | Thuộc tính cần ràng buộc |
| `sh:datatype` | Kiểu dữ liệu bắt buộc |
| `sh:minCount` / `sh:maxCount` | Số lượng tối thiểu/tối đa |
| `sh:in` | Tập giá trị đóng |
| `sh:class` | Lớp của giá trị |
| `sh:node` | Ràng buộc lồng (nested shape) |
| `sh:severity` | `sh:Violation` / `sh:Warning` / `sh:Info` |

### Ví dụ: Order và Refund

```turtle
:OrderShape a sh:NodeShape ;
  sh:targetClass :Order ;
  sh:property [
    sh:path :status ;
    sh:in ( :paid :shipped :refunded ) ;
    sh:minCount 1 ;
    sh:maxCount 1 ;
  ] ;
  sh:property [
    sh:path :refunded ;
    sh:maxCount 1 ;          # một order chỉ refund một lần
    sh:class :Refund ;
  ] .

:RefundShape a sh:NodeShape ;
  sh:targetClass :Refund ;
  sh:property [
    sh:path :refundedOrder ;
    sh:minCount 1 ;
    sh:maxCount 1 ;
    sh:class :Order ;
  ] ;
  sh:property [
    sh:path :amount ;
    sh:datatype xsd:decimal ;
    sh:minExclusive 0 ;
  ] .
```

Shape trên bắt được đúng ba lỗi mà bài nói của Frank Coyle nêu: refund lần hai (`maxCount 1`), trạng thái bịa (`sh:in`), và refund gắn sai loại thực thể (`sh:class`).

### SHACL so với OWL

| Tiêu chí | [[OWL]] | SHACL |
|---|---|---|
| Mục đích | Suy diễn & kiểm tra nhất quán | Kiểm tra dữ liệu theo shape |
| Giả định | Open-world | [[Giả định thế giới đóng]] |
| Kết quả | Kết luận mới / mâu thuẫn | Báo cáo vi phạm |
| Dữ liệu thiếu | "Chưa biết" | Vi phạm (`minCount`) |
| Chi phí | Cao (tùy profile) | Thấp, chạy được mỗi vòng lặp |

Thực tế production: **RDFS/OWL để khai báo ngữ nghĩa, SHACL để chặn dữ liệu**. Hai thứ bổ sung, không thay thế.

### Chạy trong pipeline agent

1. Parse output của LLM thành triple/JSON có cấu trúc.
2. Nạp graph tạm (staging graph) chứa **delta** — chỉ các triple mới.
3. Chạy SHACL validator trên delta + dữ liệu trạng thái liên quan.
4. Nếu vi phạm → `reject` hoặc `repair`; nếu sạch → commit vào graph chính.

Đây là lý do SHACL hợp với kiến trúc *side-effect-free agent*: kiểm tra trước khi ghi, nên luôn có thể từ chối an toàn.

## Ghi nguồn

- **W3C – Shapes Constraint Language (SHACL):** <https://www.w3.org/TR/shacl/> — đặc tả chính thức.
- **Wikipedia:** [SHACL](https://en.wikipedia.org/wiki/SHACL) — tổng quan.
- **Bài thực hành:** [SHACL Playground](https://shacl.org/playground/) — thử shape trực tuyến.
- **Kết nối trong vault:** [[Giả định thế giới đóng]] (nền lý thuyết), [[OWL]] (bổ sung), [[RDF]] (định dạng dữ liệu).

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
