---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209140002"
name: "Logic toán học"
skos:prefLabel: "Logic toán học"
skos:altLabel:
  - "Mathematical Logic"
  - "Logic hình thức"
skos:definition: "Nhánh nghiên cứu hệ thống hình thức của suy luận hợp lệ: cú pháp ngôn ngữ hình thức, ngữ nghĩa (mô hình), hệ tiên đề và quan hệ chứng minh – hệ quả logic."
skos:inScheme: "Mathematics"
skos:broader: []
skos:narrower:
  - "[[Hệ tiên đề hình thức]]"
  - "[[Định lý bất toàn - Godel]]"
  - "[[Giả định thế giới đóng]]"
  - "[[Chứng minh phân cấp]]"
  - "[[Lý thuyết kiểu (type theory)]]"
  - "[[Nhất quán và đầy đủ]]"
skos:related:
  - "[[Triết học]]"
  - "[[Hệ thống hình thức]]"
dateCreated: "2026-12-09T14:00:02+07:00"
dateModified: "2026-12-18T10:00:00+07:00"
inLanguage: "vi"
keywords:
  - math
  - logic
tags:
  - math
  - logic
creativeWorkStatus: "growing"
---

# Logic toán học

## Định nghĩa cốt lõi (Definition)

Logic toán học không phải là việc "nghĩ cho chặt chẽ", mà là việc biến *khái niệm chặt chẽ* thành đối tượng kỹ thuật. Nó tách ba câu hỏi thường bị gộp làm một: **công thức nào được viết ra cho đúng cú pháp?** (cú pháp), **công thức đó đúng trong những tình huống nào?** (ngữ nghĩa), và **bằng những bước máy kiểm được nào ta suy ra nó?** (lý thuyết chứng minh). Một hệ logic tốt nối hai đầu: mọi điều suy ra được đều đúng (sound) và — khi lý tưởng — mọi điều luôn đúng đều suy ra được (complete). Phần lớn sự nghiệp của logic thế kỷ XX là đo xem mối nối đó đứt ở đâu.

## Trực giác & ẩn dụ

Hãy hình dung **một toà án với ba cuốn sổ khác nhau**. Cuốn thứ nhất là *sổ từ điển*: nó quy định câu nào được coi là câu hợp lệ về mặt hình thức (cú pháp) — không cần biết câu đó nói về điều gì. Cuốn thứ hai là *sổ chân lý*: nó ghi câu nào đúng trong từng tình huống thực tế (ngữ nghĩa/mô hình). Cuốn thứ ba là *sổ biên bản xử án*: mỗi bản án phải được biện minh bằng các bước ghi trong biên bản, bắt đầu từ luật và tiền đề (chứng minh).

Ẩn dụ này khớp ở chỗ nó tách bạch ba hoạt động mà ta hay lẫn: viết đúng câu, đánh giá câu đúng, và giải trình bước suy diễn. Nó chưa khớp ở chỗ toà án thật có thể xử theo lẽ công bằng ngoài văn bản, còn logic hình thức cố tình **không cho phép** yếu tố ngoài hệ đã khai báo. Chính sự "không cho phép" đó vừa là sức mạnh (máy kiểm được, không phụ thuộc người phán) vừa là giới hạn (không biết gì ngoài điều đã mã hoá — xem [[Giả định thế giới đóng]]).

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Ý nghĩa | Ví dụ |
|---|---|---|
| 1. Ký hiệu trừu tượng | Ngôn ngữ chỉ gồm ký hiệu, không mang nội dung | mệnh đề `P`, `Q`, liên từ `¬`, `→` |
| 2. Lý thuyết mô hình | Gán giá trị chân lý cho mọi tổ hợp để định nghĩa "hệ quả logic" | bảng chân lý của `P → Q`; mô hình của nhóm |
| 3. Lý thuyết chứng minh | Liệt kê tiên đề/ luật suy diễn; chứng minh là dãy công thức hữu hạn | modus ponens: từ `P` và `P → Q` suy ra `Q` |
| 4. Siêu lý thuyết | Chứng minh *về* hệ logic: sound, complete, compact, bất toàn | [[Định lý bất toàn - Godel]], [[Nhất quán và đầy đủ]] |
| 5. Ứng dụng kỹ thuật | Cùng khung cho CSDL, phân tích chương trình, kiểm chứng mô hình | [[Datalog]], [[TLA+ (kiểm chứng mô hình)]], [[Lý thuyết kiểu (type theory)]] |

Đi từ tầng 5 xuống tầng 1 luôn là câu hỏi "tôi đang mã hoá tri thức thành ngôn ngữ hình thức nào, và mất gì khi mã hoá?"; đi từ tầng 1 lên tầng 5 là câu hỏi "kết quả tiện ích nào là hệ quả của cấu trúc, không phải của cài đặt?".

## Ví dụ dẫn chứng (worked example)

**Khẳng định.** Từ hai tiền đề "Nếu trời mưa thì đường ướt" (`R → W`) và "Trời mưa" (`R`), suy ra "Đường ướt" (`W`).

- **Cú pháp:** cả ba câu đều là công thức hợp lệ; luật modus ponens cho phép viết dãy `R → W`, `R`, `W`.
- **Ngữ nghĩa:** lập bảng chân lý cho `R`, `W`: chỉ một hàng làm `R → W` đúng và `R` đúng là `R = T, W = T`; ở hàng đó `W` đúng. Vậy `W` là hệ quả logic của hai tiền đề trên *trong mọi mô hình*.
- **Kiểm chứng thứ ba:** thay tiền đề thành "Nếu trời mưa thì đường ướt" và "Đường ướt" — người ta dễ ngộ nhận ra `R`, nhưng bảng chân lý cho thấy `R = F, W = T` vẫn thoả. Đây là lỗi *khẳng định hậu kiện*; lỗi này lặp lại y hệt trong mọi ngôn ngữ lập trình khi đọc `if (P) Q` như câu "nếu Q thì P".

Một ví dụ định lượng hơn: hệ tự động phanh trên xe dùng công thức `(tốc_độ > 80) ∧ (mưa)`; mỗi mô hình là một cặp giá trị. Người kỹ sư không cần "hiểu" mệnh đề — chỉ cần bảng chân lý đúng và bộ kiểm tra đúng. Đó là lý do logic số hoá được thành mạch điện, sat solver và bộ kiểm kiểu.

## So sánh & phân biệt

| | [[Logic toán học]] | [[Hệ thống hình thức]] | [[Hệ tiên đề hình thức]] |
|---|---|---|---|
| Là gì | Ngành nghiên cứu các hệ logic | Một hệ gồm ngôn ngữ + tiên đề + luật | Tập tiên đề của một hệ cụ thể |
| Mức trừu tượng | Siêu lý thuyết (nghiên cứu về hệ) | Đối tượng hình thức dùng được | Thành phần của một hệ |
| Ví dụ | Định lý completeness của logic bậc một | Logic mệnh đề với modus ponens | 5 tiên đề của [[Số học Peano]] |
| Sai lầm thường gặp | Đồng nhất "đúng" với "chứng minh được" | Cho rằng hệ hình thức cần có tính nhất quán đã được chứng minh *bên trong* nó | Tưởng tiên đề phải "hiển nhiên" — tiên đề là *lựa chọn*, chỉ cần nhất quán |

[[Nhất quán và đầy đủ]] là hai đại lượng đo chất lượng của một hệ logic; [[Lý thuyết kiểu (type theory)]] là cách thoát khỏi mô hình "tập tiên đề phẳng" bằng ngôn ngữ và chứng cứ. Còn [[Lý thuyết phạm trù]] tổng quát hoá logic bằng cấu xạ — xem phần so sánh tại đó.

## Ứng dụng trong vault & thực tế

- **Miền nghiên cứu nền của vault:** các note [[Hệ tiên đề hình thức]], [[Hệ thống hình thức]], [[Số học Peano]], [[Định lý bất toàn - Godel]], [[Nhất quán và đầy đủ]], [[Chứng minh phân cấp]] đều là các mảnh của logic toán học.
- **Kiểm chứng chương trình:** [[TLA+ (kiểm chứng mô hình)]] đặc tả hệ đồng thời bằng logic thời gian; [[Datalog]] biểu diễn luật suy diễn trên dữ liệu; [[Abstract interpretation]] xấp xỉ ngữ nghĩa chương trình.
- **Dữ liệu và ontology:** [[SHACL]], [[OWL]], [[Giả định thế giới đóng]] là nơi "logic của thế giới đóng" va vào dữ liệu thật: nếu dữ liệu không khai báo, hệ mặc định điều gì?
- **Phần mềm thực:** câu `if (isAdmin || isOwner)` trong code là một mệnh đề; kiểm thử biên là tìm mô hình phản ví dụ; kiểu trong TypeScript/Haskell là logic và chương trình là chứng minh — mối nối xem ở [[Lý thuyết kiểu (type theory)]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Đồng nhất "hợp lệ" với "đúng".** `P → P` hợp lệ trong mọi mô hình; `1 + 1 = 2` đúng trong mô hình số tự nhiên chuẩn nhưng phụ thuộc tiên đề bạn chọn.
- **Dùng "complete" quá tải.** Đầy đủ cú pháp (mọi câu đúng đều chứng minh được), đầy đủ ngữ nghĩa (logic hình thức thoả mọi mô hình), đầy đủ như tập cơ sở dữ liệu (mọi khẳng định đều được khai báo) là ba việc khác nhau.
- **Tư duy phản ví dụ:** trước khi tin một luật logic, tìm một mô hình nhỏ làm nó sai. Cách kiểm này thường hiệu quả hơn thuộc lòng hàng chục luật.
- **Nghĩ mâu thuẫn là vô hại:** nếu hệ chứng minh được mâu thuẫn một lần, theo nguyên lý bùng nổ nó chứng minh được mọi câu — xem [[Nhất quán và đầy đủ]].

Câu hỏi tự kiểm: (1) Vì sao `P → Q` không nói gì về quan hệ nhân quả? (2) Trong ví dụ "trời mưa – đường ướt", đâu là mô hình phản ví dụ cho khẳng định hậu kiện? (3) Hệ logic của bạn có nhất quán không, và nhất quán đó được chứng minh bằng công cụ nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** (gốc của hệ thống Mathematics)
* **Khái niệm hẹp hơn (Narrower):** [[Hệ tiên đề hình thức]], [[Định lý bất toàn - Godel]], [[Giả định thế giới đóng]], [[Chứng minh phân cấp]], [[Lý thuyết kiểu (type theory)]], [[Nhất quán và đầy đủ]]
* **Khái niệm liên quan ngang hàng (Related):** [[Triết học]], [[Hệ thống hình thức]]

## Các tài liệu nhắc đến khái niệm này
```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- [Mathematical logic](https://en.wikipedia.org/wiki/Mathematical_logic)
- [First-order logic](https://en.wikipedia.org/wiki/First-order_logic)
- [Propositional calculus](https://en.wikipedia.org/wiki/Propositional_calculus)
- [Modus ponens](https://en.wikipedia.org/wiki/Modus_ponens)
