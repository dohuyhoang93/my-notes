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
dateModified: "2026-12-13T01:27:33+07:00"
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

**Giả định thế giới đóng** (Closed-World Assumption – CWA) nói rằng: nếu một sự kiện **không có** trong cơ sở tri thức thì nó được coi là **sai**. Ngược lại, **giả định thế giới mở** (Open-World Assumption – OWA) coi sự kiện vắng mặt là *chưa biết*, không phải sai.

Đây là khác biệt quyết định giữa **suy luận** và **kiểm tra dữ liệu**.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Logic toán học]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[SHACL]], [[OWL]], [[RDF]], [[Hệ thống hình thức]]

## Nội dung chính

### CWA và OWA trong một bảng

| Câu hỏi | Open-world ([[OWL]], [[RDFS]]) | Closed-world ([[SHACL]], SQL) |
|---|---|---|
| Order A91 có `:status` không? | Chưa biết — có thể có ở nơi khác | **Không** — vi phạm `sh:minCount 1` |
| Có refund thứ hai không? | Không suy ra được nếu thiếu dữ liệu | Kiểm tra trực tiếp, báo vi phạm |
| Dữ liệu ngoài lược đồ | Chấp nhận | Bị chặn hoặc cảnh báo |

### Vì sao guardrail agent cần CWA

Agent thường **thiếu field** hoặc **bịa giá trị**. Với open-world, một object thiếu `order_id` vẫn "hợp lệ" vì reasoner cho rằng thông tin đó có thể nằm ở nơi khác. Với CWA, thiếu là **sai ngay**, nên chặn được trước khi ghi.

Đây chính là lý do [[SHACL]] được chọn làm lớp validation thay vì chỉ dùng reasoner [[OWL]]: SHACL áp CWA lên shape, còn OWL giữ OWA cho suy luận.

### Cái giá của CWA

- **Không suy diễn được thông tin ẩn** — CWA không tạo ra kết luận mới.
- **Phụ thuộc phạm vi dữ liệu**: "đóng" với graph nào? Nếu graph staging thiếu dữ liệu nền, CWA sẽ báo vi phạm giả.
- **Cần đồng bộ trạng thái**: phải nạp đủ dữ liệu liên quan (order hiện tại, refund cũ) trước khi kiểm tra.

> [!tip] Nguyên tắc thực dụng
> **Suy luận bằng OWL/RDFS (mở), kiểm tra bằng SHACL (đóng).** Đừng ép một ngôn ngữ làm cả hai việc.

## Ghi nguồn

- **Wikipedia:** [Closed-world assumption](https://en.wikipedia.org/wiki/Closed-world_assumption) — định nghĩa, so sánh với OWA.
- **Bài giảng:** [Open-world assumption](https://en.wikipedia.org/wiki/Open-world_assumption).
- **Đặc tả liên quan:** [SHACL – W3C](https://www.w3.org/TR/shacl/).
- **Kết nối trong vault:** [[SHACL]] (áp dụng CWA), [[OWL]] (OWA), [[Logic toán học]] (nền).

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
