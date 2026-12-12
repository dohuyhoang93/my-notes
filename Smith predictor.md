---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000001"
name: "Smith predictor"
skos:prefLabel: "Smith predictor"
skos:altLabel:
  - "Bộ dự báo Smith"
skos:definition: "Cấu trúc bộ đệm dự báo dùng để bù trễ chết (dead time) lớn trong hệ điều khiển: ước lượng output trễ rồi dịch nhánh phản hồi về thời điểm hiện tại, tránh làm dao động hệ."
skos:inScheme: "Industrial Automation & Lean"
skos:broader:
  - "[[Lý thuyết điều khiển cổ điển]]"
skos:narrower: []
skos:related:
  - "[[Hàm truyền]]"
  - "[[Điều khiển phản hồi]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-13T01:27:33+07:00"
inLanguage: "vi"
keywords:
  - smith-predictor
  - dead-time
  - control
tags:
  - smith-predictor
  - dead-time
  - control
source: "https://en.wikipedia.org/wiki/Smith_predictor"
creativeWorkStatus: "seed"
---

# Smith predictor

> [!info] Stub khái niệm
> Note này được tạo để neo liên kết từ [[PID_controller]] và [[Lý thuyết điều khiển cổ điển]]; mở rộng khi có nhu cầu.

## Định nghĩa cốt lõi (Definition)

Smith predictor là cấu trúc kiểm soát vòng kín dùng để bù trễ chết lớn: đặt một mô hình dự báo (model of process + delay) song song với đối tượng thật, dùng output dự báo không trễ để đóng vòng, trong khi output thật dùng để cập nhật mô hình. Đây là cách khắc phụcSmith predictor trong hệ có trễ lớn.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết điều khiển cổ điển]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan (Related):** [[Hàm truyền]], [[Điều khiển phản hồi]]

## Ghi nguồn

- **Wikipedia:** [Smith predictor](https://en.wikipedia.org/wiki/Smith_predictor)
- **Ứng dụng trong vault:** [[PID_controller]] — mục "Hạn chế" trỏ đến đây cho đối tượng có trễ chết lớn.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
