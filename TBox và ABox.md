---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180032"
name: "TBox và ABox"
skos:prefLabel: "TBox và ABox"
skos:altLabel:
  - "TBox"
  - "ABox"
  - "Terminological box"
  - "Assertional box"
skos:definition: "Hai thành phần của một ontology trong logic mô tả: TBox (terminological box) chứa tri thức về khái niệm, lớp và quan hệ; ABox (assertional box) chứa các khẳng định về cá thể cụ thể."
skos:inScheme: "Ontology"
skos:broader:
  - "[[Ontology (tin học)]]"
skos:narrower: []
skos:related:
  - "[[OWL]]"
  - "[[SHACL]]"
  - "[[Đồ thị tri thức]]"
  - "[[Ontology (tin học)]]"
dateCreated: "2026-12-17T18:00:32+07:00"
dateModified: "2026-12-19T08:42:00+07:00"
inLanguage: "vi"
keywords:
  - tbox
  - abox
  - description-logic
  - ontology
tags:
  - tbox
  - abox
  - description-logic
  - ontology
source: "https://en.wikipedia.org/wiki/Description_logic"
creativeWorkStatus: "growing"
---

# TBox và ABox

## Định nghĩa cốt lõi (Definition)

Trong **logic mô tả** (description logic — nền của [[OWL]]), một ontology được tách thành hai phần:

- **TBox (terminological box):** các tiên đề về **khái niệm và quan hệ** — lớp nào là con lớp nào, một lớp được định nghĩa bằng điều kiện gì. Ví dụ `Parent ≡ Person ⊓ ∃hasChild.Person` (cha mẹ là người có ít nhất một con), `Person ⊑ Agent`.
- **ABox (assertional box):** các khẳng định về **cá thể cụ thể** — `alice : Person`, `hasChild(alice, bob)`. Đây là dữ liệu, thay đổi thường xuyên hơn TBox.

Tách hai tầng cho phép **lập luận trên schema** (TBox có nhất quán không, lớp nào nằm dưới lớp nào) và **lập luận trên dữ liệu** (cá thể này thuộc lớp nào, có mâu thuẫn với tiên đề không) trong cùng một hệ hình thức. Nó cũng cho phép version hoá schema mà không phải viết lại dữ liệu: đổi TBox thì ABox được diễn giải lại theo tiên đề mới.

## Trực giác & ẩn dụ

Hãy nghĩ tới **luật chơi và ván chơi**. TBox là cuốn luật: "người có con thì là cha mẹ", "cha mẹ của cha mẹ là ông bà". ABox là diễn biến một ván cụ thể: "Alice có con Bob, Bob có con Carol". Người trọng tài không cần sửa luật khi có ván mới, và có thể kiểm tra một ván có phạm luật không bằng cách đối chiếu hai thứ.

Ẩn dụ lệch ở hai điểm quan trọng. Thứ nhất, logic mô tả dùng **giả định thế giới mở**: không ghi "Alice không có con" thì **không** kết luận Alice không có con — chỉ là chưa biết. Trong ván chơi thông thường ta hay mặc định "không nói là không có", nên phải rất cẩn thận khi chuyển trực giác. Thứ hai, TBox không chỉ là danh sách luật tĩnh: nó có **ngữ nghĩa hình thức**, nên reasoner có thể tự suy ra điều chưa ai viết, ví dụ Alice là ông/bà dù không ai khai báo trực tiếp.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Logic mô tả là mảnh của logic vị từ, có ngữ nghĩa mô hình (interpretation) | "Một khẳng định đúng *trong mọi mô hình* của ontology nghĩa là gì?" |
| **TBox** | Tiên đề `C ⊑ D`, `C ≡ D`, role hierarchy, domain/range | "Schema có mâu thuẫn không, lớp nào rỗng trong mọi mô hình?" |
| **ABox** | `a : C`, `(a,b) : r`, sameAs/different | "Cá thể này thuộc lớp nào, dữ liệu có vi phạm tiên đề không?" |
| **Suy diễn & kiểm tra** | Reasoner (tableau) vs validator [[SHACL]] theo [[Giả định thế giới đóng]] | "Cần suy ra tri thức mới hay kiểm dữ liệu đủ chuẩn?" |
| **Trong vault này** | Broader: [[Ontology (tin học)]]; related: [[OWL]], [[SHACL]], [[Đồ thị tri thức]] | Xem [[Triển khai guardrail ontology cho agent - từ slide tới code]] |

## Giải trừu tượng: từ "lớp và cá thể" xuống tập hợp, quan hệ và mô hình

**Tầng ngữ nghĩa.** Một **interpretation** là cặp `I = (Δ^I, ·^I)`: `Δ^I` là miền các đối tượng, và hàm diễn giải gán:

- Mỗi khái niệm `C` một **tập con** `C^I ⊆ Δ^I`;
- Mỗi vai trò `r` một **quan hệ nhị phân** `r^I ⊆ Δ^I × Δ^I`;
- Mỗi cá thể `a` một phần tử `a^I ∈ Δ^I`.

Khi đó các tiên đề là **điều kiện trên tập hợp**:

- `C ⊑ D` đúng trong `I` nếu `C^I ⊆ D^I`;
- `C ≡ D` nếu `C^I = D^I`;
- `a : C` nếu `a^I ∈ C^I`;
- `(a,b) : r` nếu `(a^I, b^I) ∈ r^I`.

Một ontology **có mô hình** nếu tồn tại `I` thoả mọi tiên đề và khẳng định. Suy diễn `O ⊨ φ` (phi là hệ quả) nghĩa là `φ` đúng trong **mọi** mô hình của `O` — đây là lý do suy diễn là chắc chắn hình thức, không phải "thường đúng".

**Tầng phép toán khái niệm.** Các constructor cơ bản cũng là phép toán tập hợp/quan hệ:

- `C ⊓ D`: `(C ⊓ D)^I = C^I ∩ D^I`;
- `C ⊔ D`: hợp hai tập;
- `¬C`: phần bù `Δ^I \ C^I`;
- `∃r.C = { x ∈ Δ^I | ∃y : (x,y) ∈ r^I ∧ y ∈ C^I }` — có ít nhất một liên hệ tới phần tử của `C`;
- `∀r.C = { x | ∀y : (x,y) ∈ r^I ⇒ y ∈ C^I }` — mọi liên hệ đều dẫn vào `C` (và đúng hiển nhiên nếu không có liên hệ nào).

Vì vậy `Parent ≡ Person ⊓ ∃hasChild.Person` nghĩa là: tập Parent **bằng** tập những người có ít nhất một cạnh `hasChild` tới một người. Đây là phép giao + phép tồn tại, không huyền bí.

**Tầng suy diễn bằng tableau.** Reasoner kiểm tra **khả thoả** bằng cách cố dựng mô hình: áp luật mở rộng — `x : C ⊓ D` thêm `x : C` và `x : D`; `x : C ⊔ D` tạo hai nhánh chọn; `x : ∃r.C` sinh một cá thể mới `y` với `(x,y) : r` và `y : C`; `x : ∀r.C` và `(x,y) : r` thì thêm `y : C`. Nếu mọi nhánh đều gặp mâu thuẫn (`y : C` và `y : ¬C`), khẳng định là không khả thoả. Kiểm tra `O ⊨ φ` thường được quy về kiểm tra `O ∪ {¬φ}` **không khả thoả**.

**Thế giới mở vs đóng.** Trong [[Giả định thế giới đóng]] (CWA), thiếu khẳng định = sai; trong OWA của logic mô tả, thiếu khẳng định = chưa biết. Vì vậy reasoner không kết luận "Alice không có con" khi ABox không nói gì. Ngược lại, [[SHACL]] thường được dùng như **kiểm tra dữ liệu theo shape** trên đồ thị đã cho: thiếu trường bắt buộc là lỗi — hành vi gần CWA hơn, và không nhằm suy ra tri thức mới.

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế.)*

**TBox:**
```
Parent       ≡ Person ⊓ ∃hasChild.Person
GrandParent  ≡ Person ⊓ ∃hasChild.Parent
```

**ABox:**
```
hasChild(alice, bob)
hasChild(bob, carol)
bob : Person
```

Suy diễn từng bước:

1. `bob : Person` và `hasChild(bob, carol)` ⇒ `bob : ∃hasChild.Person` (chọn `y = carol` cho điều kiện tồn tại, carol không cần khai báo lớp vì vai trò chỉ yêu cầu tồn tại).
2. Vậy `bob : Parent`.
3. `hasChild(alice, bob)` và `bob : Parent` ⇒ `alice : ∃hasChild.Parent`.
4. Cần `alice : Person`: nếu TBox có `Parent ⊑ Person` hoặc `hasChild` có domain `Person` thì suy ra; nếu **không** khai báo, không được phép tự gán — đây là lỗi thiết kế schema thường gặp. Giả sử domain là `Person`, thì `alice : Person`.
5. Kết luận `alice : GrandParent` — dù không ai viết dòng đó vào ABox.

Nếu thêm `alice : ¬Parent` vào ABox, ontology trở nên **không nhất quán**: từ TBox + ABox suy ra `alice : Parent`, mâu thuẫn trực tiếp. Reasoner báo inconsistent; nó **không** tự chọn bỏ một bên — con người phải quyết định sửa tiên đề hay dữ liệu.

Cuối cùng, nếu hỏi "carol có con không?": ABox không nói, nên câu trả lời đúng là **không biết**, không phải "không có". Nếu nghiệp vụ cần chặn dữ liệu thiếu, đó là việc của shape/constraint kiểu [[SHACL]], không phải suy diễn OWA.

## So sánh & phân biệt

| Tiêu chí | **TBox + ABox (DL/OWL)** | Schema + dữ liệu quan hệ | [[SHACL]] |
|---|---|---|---|
| Đối tượng | Khái niệm/vai trò + cá thể | Bảng/cột + dòng | Shape + node trong đồ thị |
| Việc chính | Suy diễn lớp, kiểm nhất quán | Truy vấn + ràng buộc toàn vẹn | Kiểm dữ liệu đúng shape |
| Thế giới | Mở (thiếu = chưa biết) | Đóng trong thực tế truy vấn | Thường theo hướng đóng |
| Tri thức mới | Suy ra được | Không suy diễn ngoài truy vấn | Không nhằm suy diễn |
| Kết quả mâu thuẫn | Inconsistent | Vi phạm constraint | Vi phạm shape, có report |

TBox/ABox khác **TBox = "code", ABox = "data"** ở chỗ: cả hai đều là khẳng định logic trong cùng hệ, và reasoner dùng **cả hai cùng lúc** để suy diễn. Tách chúng là tách vai trò tri thức, không phải tách hai hệ thống.

## Ứng dụng trong vault & thực tế

- **Phân loại tự động:** cá thể được gán lớp dựa trên điều kiện, giảm gán nhãn tay và phát hiện dữ liệu mâu thuẫn.
- **Guardrail cho agent:** [[Triển khai guardrail ontology cho agent - từ slide tới code]] — dùng TBox để định nghĩa ràng buộc khái niệm, ABox cho sự kiện/hành động cụ thể; [[SHACL]] cho kiểm tra shape dữ liệu vào.
- **Thiết kế schema:** khai domain/range rõ để tránh tình trạng không suy ra được `alice : Person` như ví dụ trên.
- **Liên hệ:** [[Ontology (tin học)]], [[OWL]], [[RDF]], [[RDFS]], [[Đồ thị tri thức]], [[Giả định thế giới đóng]], [[Bản thể học]] (nghĩa triết học của ontology).
- **Trong vault:** [[MOC - AI và Bản thể học]], [[MOC - Nền tảng hình thức và Phân tích chương trình]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Không có khẳng định nghĩa là sai."** Trong OWA, thiếu khẳng định chỉ là chưa biết; cần CWA/shape nếu muốn chặn.
- **"Reasoner sẽ tự hiểu dữ liệu."** Nó chỉ suy diễn trên tiên đề đã khai; thiếu domain/range hoặc lớp thì không suy ra được gì thêm.
- **"SHACL và OWL làm cùng việc."** Một bên kiểm tra dữ liệu theo shape, một bên suy diễn trên mô hình; mục tiêu khác nhau, có thể phối hợp.
- **"TBox là tài liệu tĩnh không cần kiểm."** TBox mâu thuẫn làm mọi ABox vô nghĩa; kiểm nhất quán schema là bước bắt buộc.
- **"ABox lớn thì sửa TBox tự do."** Đổi tiên đề thay đổi toàn bộ hệ quả trên dữ liệu hiện có; cần version và chạy lại reasoner.

Câu hỏi tự kiểm: (1) Khẳng định này thuộc TBox hay ABox? (2) Hệ quả này đúng trong mọi mô hình hay chỉ đúng trong dữ liệu đang thấy? (3) Chỗ này cần suy diễn OWA hay kiểm tra thiếu dữ liệu theo CWA?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Ontology (tin học)]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[OWL]], [[SHACL]], [[Đồ thị tri thức]], [[Ontology (tin học)]]

## Liên kết trong vault

- [[Ontology (tin học)]]
- [[OWL]]
- [[RDFS]]
- [[SHACL]]
- [[Đồ thị tri thức]]
- [[Giả định thế giới đóng]]
- [[Bản thể học]]
- [[Triển khai guardrail ontology cho agent - từ slide tới code]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Description_logic>
- **Liên kết trong vault:** [[Ontology (tin học)]]
- **Liên kết trong vault:** [[Triển khai guardrail ontology cho agent - từ slide tới code]]
