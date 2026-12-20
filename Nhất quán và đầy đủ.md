---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180047"
name: "Nhất quán và đầy đủ"
skos:prefLabel: "Nhất quán và đầy đủ"
skos:altLabel:
  - "Consistency and completeness"
  - "Nhất quán"
  - "Đầy đủ"
skos:definition: "Hai tính chất nền của hệ hình thức: nhất quán (không chứng minh được cả P lẫn ¬P) và đầy đủ (mọi câu đúng trong mô hình đều chứng minh được); Gödel chỉ ra không hệ nào đủ mạnh lại vừa nhất quán vừa đầy đủ."
skos:inScheme: "Mathematics"
skos:broader:
  - "[[Logic toán học]]"
skos:narrower: []
skos:related:
  - "[[Định lý bất toàn - Godel]]"
  - "[[Hệ tiên đề hình thức]]"
  - "[[Logic toán học]]"
dateCreated: "2026-12-17T18:00:47+07:00"
dateModified: "2026-12-18T10:04:00+07:00"
inLanguage: "vi"
keywords:
  - consistency
  - completeness
  - logic
  - metalogic
tags:
  - consistency
  - completeness
  - logic
  - metalogic
source: "https://en.wikipedia.org/wiki/Consistency"
creativeWorkStatus: "growing"
---

# Nhất quán và đầy đủ

## Định nghĩa cốt lõi (Definition)

Hai tính chất nền của một hệ hình thức:

- **Nhất quán (consistency):** từ hệ không dẫn ra được mâu thuẫn — không có công thức `P` nào mà cả `P` lẫn `¬P` đều chứng minh được (hoặc tương đương: không chứng minh được câu hằng sai).
- **Đầy đủ (completeness):** mọi câu *đúng* (theo nghĩa đã chọn) đều *chứng minh được* trong hệ. Có hai nghĩa cần phân biệt: **đầy đủ cú pháp** (mọi công thức đúng trong mọi mô hình đều có chứng minh — định lý completeness của Gödel 1929 cho logic bậc một) và **đầy đủ lý thuyết** (với mọi câu `P`, hệ chứng minh được `P` hoặc `¬P`).

[[Định lý bất toàn - Godel]] (1931) phát biểu: hệ đủ mạnh để biểu diễn số học, **nếu nhất quán thì không đầy đủ** — tồn tại câu "Gödel" đúng nhưng không chứng minh được trong hệ.

## Trực giác & ẩn dụ

Hãy hình dung **một tấm bản đồ lãnh thổ**. *Nhất quán* là tấm bản đồ không tự mâu thuẫn: không có chỗ nào ghi "đường này đi về phía bắc" mà lại cũng ghi "cùng đoạn đó đi về phía nam". *Đầy đủ* là tấm bản đồ **không bỏ sót chỗ nào**: mọi vị trí trên lãnh thổ đều có ít nhất một ký hiệu tương ứng.

Ẩn dụ này khớp ở chỗ nó tách hai lỗi rất khác nhau: bản đồ mâu thuẫn (dùng được nhưng có lỗi chết người) và bản đồ thiếu (không sai, nhưng có vùng trắng). Nó lệch ở chỗ: bản đồ thật luôn có thể vẽ thêm; còn với hệ đủ mạnh, Gödel chỉ ra **không thể đồng thời không mâu thuẫn và không có vùng trắng** — nếu bạn đảm bảo không mâu thuẫn, sẽ có ít nhất một "vùng trắng" (câu đúng mà không chứng minh được). Ngược lại, nếu bạn cố lấp mọi vùng trắng bằng cách thêm tiên đề, bạn hoặc làm hệ mâu thuẫn, hoặc phải dùng một hệ mạnh hơn — lại có vùng trắng mới.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Khái niệm | Câu hỏi kiểm | Ví dụ |
|---|---|---|---|
| 1. Cú pháp | Chứng minh là dãy công thức hữu hạn khớp luật | "Dãy này hợp lệ không?" | modus ponens lặp lại |
| 2. Nhất quán | Không có cả `⊢ P` và `⊢ ¬P` | "Tôi có dẫn ra `⊥` không?" | PA nhất quán *giả sử* |
| 3. Đầy đủ | Mọi câu đúng/mọi câu hoặc `⊢P` hoặc `⊢¬P` | "Còn câu nào đúng mà chưa chứng minh?" | Câu Gödel `G`: đúng, không ⊢ |
| 4. Siêu lý thuyết | Chứng minh tính chất của hệ bằng hệ mạnh hơn | "AI chứng minh PA nhất quán?" | ZFC chứng minh nhất quán của PA (nếu ZFC nhất quán) |
| 5. Ứng dụng | "Nhất quán" trong dữ liệu, "đầy đủ" trong yêu cầu | "Có vi phạm ràng buộc không?" | [[SHACL]], [[OWL]], đặc tả [[TLA+ (kiểm chứng mô hình)]] |

## Ví dụ dẫn chứng (worked example)

**Ví dụ 1 — nhất quán và bùng nổ.** Giả sử hệ có cả `P` và `¬P`. Từ `P` và luật `P → (Q → P)`... đơn giản hơn: trong logic cổ điển, từ `P` và `¬P` ta suy ra `P ∨ Q` (vì `P` đúng thì `P ∨ Q` đúng), rồi từ `P ∨ Q` và `¬P` suy ra `Q` (tam đoạn luận tuyển). `Q` là bất kỳ câu nào. Vậy **một mâu thuẫn làm hệ chứng minh mọi câu** — gọi là *nguyên lý bùng nổ (ex false quodlibet)*. Đó là lý do "nhất quán" không phải tính chất làm đẹp lý thuyết, mà là điều kiện để lý thuyết có nội dung.

**Ví dụ 2 — câu Gödel.** PA mã hoá được phát biểu `Con(PA)` = "không có chứng minh nào của `0 = 1` trong PA" (nhờ mã hoá Gödel). Câu này tương đương với một câu `G` nói "tôi không chứng minh được trong PA". Nếu PA nhất quán: `G` đúng nhưng `¬G` không thể chứng minh (vì `¬G` nói "G chứng minh được" — mâu thuẫn với việc PA nhất quán). Vậy PA không chứng minh được `G` và cũng không chứng minh được `¬G`: **không đầy đủ** theo nghĩa lý thuyết. Và định lý thứ hai: PA không chứng minh được `Con(PA)`.

**Ví dụ 3 — ứng dụng dữ liệu.** Một bộ ba RDF nói `:An a :Person` và ontology nói `:Person owl:disjointWith :Organization`, cùng với `:An a :Organization`: hệ OWL có mâu thuẫn ⇒ mọi câu đều suy ra được (hoặc reasoner báo inconsistent). SHACL thì khác: vi phạm shape là *báo lỗi validation*, không làm dữ liệu "chứng minh mọi thứ" — cùng từ "nhất quán" nhưng nghĩa hẹp hơn. Xem [[SHACL]], [[OWL]], [[Giả định thế giới đóng]].

## So sánh & phân biệt

| | Nhất quán | Đầy đủ | Sound (đúng đắn) |
|---|---|---|---|
| Nói về | Có dẫn ra mâu thuẫn không? | Có chứng minh được mọi câu đúng không? | Mọi câu chứng minh được có đúng trong mô hình không? |
| Hướng | Cú pháp → không bùng nổ | Ngữ nghĩa → cú pháp (mọi câu đúng đều ⊢) | Cú pháp → ngữ nghĩa (mọi ⊢ đều đúng) |
| Quan hệ | Điều kiện cần để dùng được | Có thể mất khi hệ đủ mạnh | Điều kiện để không chứng minh điều sai |
| Ví dụ | PA (giả sử) | PA **không** đầy đủ; logic bậc một thì đầy đủ cú pháp | Một hệ tiên đề có tiên đề sai so với mô hình thì không sound |

Cẩn thận nhất: **"complete" trong "NP-complete"**, **"complete" trong logic bậc một** và **"complete" trong yêu cầu phần mềm** là ba khái niệm khác nhau. Trong vault, khi gặp "đầy đủ", luôn hỏi: *đầy đủ theo nghĩa nào, so với cái gì?*

## Ứng dụng trong vault & thực tế

- **Logic & nền toán:** [[Hệ thống hình thức]] cần nhất quán để có nội dung; [[Hệ tiên đề hình thức]] quyết định câu nào được bắt đầu; [[Số học Peano]] là nạn nhân nổi tiếng nhất của định lý bất toàn; [[Lý thuyết tập hợp]] (ZFC) là hệ mạnh hơn dùng để chứng minh nhất quán của PA (tương đối).
- **Kiểm chứng chương trình:** một spec [[TLA+ (kiểm chứng mô hình)]] cần nhất quán (không mô tả trạng thái vô lý) và nên đủ đặc tả (mọi hành vi quan trọng đều được ràng buộc); model checker kiểm "spec có mô hình không", không chứng minh đầy đủ tính đúng của code.
- **Dữ liệu & ontology:** [[SHACL]] kiểm "dữ liệu có tuân shape không" (nhất quán theo nghĩa hẹp); [[OWL]] reasoner kiểm nhất quán logic và suy diễn hệ quả; [[Giả định thế giới đóng]] là một lựa chọn ngữ nghĩa ảnh hưởng trực tiếp tới completeness.
- **Thực hành kỹ thuật:** một bộ kiểm thử "đầy đủ" theo nghĩa thực dụng không bao giờ đầy đủ theo nghĩa hình thức — Dijkstra: "testing shows the presence, not the absence of bugs". Hiểu Gödel giúp tránh ảo tưởng "sẽ có hệ chứng minh vạn năng" (xem [[AI Hallucination]], [[Rủi ro ảo giác AI]]).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nghĩ "nhất quán" = "đúng".** Hệ nhất quán vẫn có thể nói điều sai trong mô hình dự định; nhất quán chỉ đảm bảo không sinh mọi câu.
- **Nghĩ thêm tiên đề là lấp được mọi lỗ hổng.** Thêm tiên đề có thể lấp một câu nhưng hệ mới lại có câu Gödel mới; và nếu thêm quá tay có thể làm mất nhất quán.
- **Lẫn đầy đủ cú pháp với đầy đủ lý thuyết.** Logic bậc một có định lý completeness (Gödel 1929) nhưng PA — một lý thuyết của logic bậc một — vẫn không đầy đủ lý thuyết (Gödel 1931). Hai định lý khác nhau, không mâu thuẫn nhau.
- **Kết luận quá mức từ "không chứng minh được".** "Không ⊢ P trong PA" không có nghĩa "P sai" — nó có thể đúng và chỉ thiếu tiên đề; cũng không có nghĩa "không bao giờ chứng minh được trong hệ mạnh hơn".

Câu hỏi tự kiểm: (1) Khi nói một hệ "đầy đủ", bạn đang nói đủ cú pháp, đủ lý thuyết hay đủ theo yêu cầu? (2) Vì sao một mâu thuẫn duy nhất phá tan mọi nội dung của hệ? (3) Khi kiểm dữ liệu bằng SHACL, bạn đang kiểm nhất quán theo nghĩa nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Logic toán học]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Định lý bất toàn - Godel]], [[Hệ tiên đề hình thức]], [[Logic toán học]]

## Liên kết trong vault

- [[Định lý bất toàn - Godel]]
- [[Logic toán học]]
- [[SHACL]]
- [[OWL]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- [Consistency](https://en.wikipedia.org/wiki/Consistency)
- [Completeness (logic)](https://en.wikipedia.org/wiki/Completeness_(logic))
- [Gödel's incompleteness theorems](https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems)
- [Principle of explosion](https://en.wikipedia.org/wiki/Principle_of_explosion)
