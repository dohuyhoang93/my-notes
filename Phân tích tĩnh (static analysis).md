---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180051"
name: "Phân tích tĩnh (static analysis)"
skos:prefLabel: "Phân tích tĩnh (static analysis)"
skos:altLabel:
  - "Static analysis"
  - "Static program analysis"
  - "Phân tích tĩnh"
skos:definition: "Phân tích chương trình mà không thực thi nó, nhằm suy ra tính chất như kiểu, luồng dữ liệu, lỗi tiềm ẩn hoặc ràng buộc bộ nhớ; đối lập với kiểm thử động."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower:
  - "[[Abstract interpretation]]"
skos:related:
  - "[[CFG (Control Flow Graph)]]"
  - "[[Abstract interpretation]]"
  - "[[Polonius của Rust Borrow checker]]"
  - "[[Lý thuyết kiểu (type theory)]]"
dateCreated: "2026-12-17T18:00:51+07:00"
dateModified: "2026-12-18T09:52:00+07:00"
inLanguage: "vi"
keywords:
  - static-analysis
  - dataflow
  - program-analysis
  - verification
tags:
  - static-analysis
  - dataflow
  - program-analysis
  - verification
source: "https://en.wikipedia.org/wiki/Static_program_analysis"
creativeWorkStatus: "growing"
---

# Phân tích tĩnh (static analysis)

## Định nghĩa cốt lõi (Definition)

**Phân tích tĩnh** (static program analysis) là phân tích một chương trình **mà không thực thi nó**, xuất phát từ biểu diễn tĩnh như AST, IR (MIR, LLVM IR), [[CFG (Control Flow Graph)]], để suy ra tính chất đúng cho *mọi* (hoặc hầu hết) lần chạy: kiểu, luồng dữ liệu, biên sống của biến, lỗi tiềm ẩn, ràng buộc bộ nhớ. Trực giác: thay vì lái thử vài vòng rồi hy vọng gặp lỗi, ta đọc **bản đồ đường đi** của chương trình và tìm ngõ cụt bằng lập luận. Hai bảo đảm thường bị nhầm: **sound** (không bỏ sót lỗi — mọi vi phạm thật đều bị báo) và **complete** (không báo nhầm). Định lý Rice nói mọi tính chất không tầm thường của chương trình đều không quyết định được, nên công cụ thực tế buộc phải **xấp xỉ** — chọn hy sinh một trong hai hướng, hoặc cả hai, trong một ngân sách tính toán.

## Trực giác & ẩn dụ

Ẩn dụ **kiến trúc sư đọc bản vẽ thay vì dựng nhà**: muốn biết cầu thang có chắn lối thoát hiểm không, kiến trúc sư theo mọi lối đi trên bản vẽ, không cần đổ bê tông. Điểm khớp: phân tích diễn ra **trước và độc lập** với thực thi, phủ những nhánh chưa từng chạy thử, và kết quả là tính chất *phổ dụng* trên mọi đường. Điểm lệch: bản vẽ nhà hữu hạn và đọc được bằng mắt; chương trình thật có không gian đầu vào khổng lồ, có đường đi không tương hợp (infeasible) không thể xuất hiện khi chạy nhưng vẫn nằm trên CFG, và ngữ nghĩa ngôn ngữ (số học tràn, con trỏ, đa hình) phức tạp hơn bản vẽ. Vì vậy analyzer không đọc "từng đường thật" mà duyệt một **mô hình xấp xỉ** các đường — nên báo nhầm là chuyện thường, không phải lỗi cài đặt. Một ẩn dụ bổ sung: compiler tối ưu như thợ sửa đường dùng bản đồ giao thông để bỏ ngõ không có xe — nếu bản đồ nói "có thể có xe" (may-analysis) thì không được xoá lệnh.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ |
|---|---|---|
| 1. Lý thuyết | Ngữ nghĩa chương trình, bất định (Rice), trật tự dàn, điểm bất động | Tính `may`/`must`; Knaster–Tarski |
| 2. Mô hình chương trình | AST → IR → CFG, DFG, call graph, SSA | MIR của rustc; IR của LLVM; CFG cho từng hàm |
| 3. Kỹ thuật | Kiểm tra kiểu, dataflow, abstract interpretation, symbolic execution, Datalog | Reaching definitions; miền khoảng; [[Polonius của Rust Borrow checker]] |
| 4. Công cụ | Compiler, linter, security scanner, verifier | rustc borrow checker; LLVM; Clippy; Astrée, Polyspace, Frama-C |
| 5. Trong vault | Nền của kiểm chứng phần mềm và ngôn ngữ | [[Lý thuyết kiểu (type theory)]], [[Abstract interpretation]], [[CFG (Control Flow Graph)]] |

Hai chiều đi là hai loại câu hỏi. Đi **xuống** (từ lý thuyết tới công cụ): mỗi analyzer là một chuỗi quyết định về tính chất cần chứng minh, mô hình hoá bỏ gì, miền xấp xỉ nào và ngân sách nào. Đi **lên** (từ lỗi gặp trên CI tới lý thuyết): "vì sao compiler từ chối đoạn code này" thường quy về một bất biến trên dàn — ví dụ Rust từ chối vì hai loan sống chồng lấn ở một điểm CFG. Lý thuyết quyết định **có thể bảo đảm gì**; mô hình quyết định **gần thực tế tới đâu**; công cụ quyết định **có kịp chạy mỗi lần build không**.

## Ví dụ dẫn chứng (worked example)

Cho đoạn mã tự chế (2 biến, 4 khối):

```c
x = 1;            // B1: định nghĩa d1: x=1
if (c) {          // B2
    x = 2;        // B3: định nghĩa d2: x=2
}
y = x + 1;        // B4: dùng x
```

Ta làm **reaching definitions** (phân tích `may`, forward): hỏi "định nghĩa nào của biến có thể tới điểm này?". Dàn là tập con của `{d1, d2}`; join là hợp; hàm chuyển của khối là `OUT = Gen ∪ (IN \ Kill)`.

| Khối | `IN` | `OUT` |
|---|---|---|
| B1 | `∅` | `{d1}` |
| B2 (không định nghĩa `x`) | `{d1}` | `{d1}` |
| B3 (kill `d1`, gen `d2`) | `{d1}` | `{d2}` |
| B4 | `OUT(B2) ∪ OUT(B3) = {d1, d2}` | `{d1, d2}` |

Một vòng lặp là đạt điểm bất động (4 khối, 2 định nghĩa, chiều cao dàn 3). Kết luận: tại `B4`, `x` có thể là `1` hoặc `2`, nên `y = x + 1` chỉ xác định được trong `{2, 3}`; **constant propagation** gán cho `x` giá trị `⊤` (không phải hằng) và không thể gộp biểu thức thành một hằng duy nhất. Nếu muốn biết chắc `c` luôn đúng, ta cần thêm thông tin về `c` (miền điều kiện) hoặc phân tích path-sensitive — chi phí tăng. Đây là *imprecision*, không phải bug của chương trình.

Bảng trên cũng cho thấy **tại sao cần hợp (`∪`) ở điểm gộp**: sau `if`, hai nhánh đến từ hai thế giới khác nhau; nếu lấy giao thay vì hợp, analyzer sẽ khẳng định "x luôn bằng 1" hoặc tìm cách chứng minh một điều không đúng trên nhánh còn lại — mất soundness. Một phân tích `must` (available expressions) thì dùng giao, nhưng đó là câu hỏi khác: "mọi đường đều có tính chất này chưa".

## So sánh & phân biệt

| Tiêu chí | Phân tích tĩnh | Kiểm thử động | Abstract interpretation | Kiểm tra kiểu |
|---|---|---|---|---|
| Thực thi chương trình | Không | Có, trên đầu vào cụ thể | Không | Không |
| Phủ | Xấp xỉ nhiều đường tĩnh | Chỉ các đường đã chạy | Mọi đường qua miền trừu tượng, có bảo đảm sound | Mọi chương trình, theo luật cú pháp |
| Bảo đảm | Tùy công cụ: sound hoặc heuristic | Không đầy đủ | Sound theo định lý nếu `α ⊣ γ` đúng | Sound cho tính chất kiểu |
| Điểm mạnh | Phát hiện lỗi trước khi chạy, cả đường khó | Tìm lỗi thực tế, kiểm hồi quy | Bất biến số học, không bỏ sót | Rẻ, tự động mỗi lần build |
| Điểm yếu | Báo nhầm hoặc bỏ sót tùy lựa chọn | Không phủ hết input | Có thể báo nhầm; chi phí miền | Không bắt lỗi ngoài hệ thống kiểu |

Quan hệ "cây": [[Abstract interpretation]] và kiểm tra kiểu là *các kỹ thuật* bên trong phân tích tĩnh; phân tích tĩnh là **ô dù**, không đồng nghĩa với một thuật toán. Ba hiểu lầm thường gặp:

- **"Static analysis chứng minh chương trình đúng hoàn toàn."** Không: nó chứng minh *tính chất đã chọn* trên *mô hình đã chọn*. Muốn chứng minh đúng đầy đủ cần suy diễn hình thức (deductive verification) hoặc chứng minh phân cấp, không chỉ analyzer.
- **"Công cụ im lặng là chứng nhận không có bug."** Phần lớn linter/security scanner là *unsound* có chủ ý (bỏ qua đường khó, timeout, heuristic) để giảm nhiễu; im lặng chỉ có nghĩa "không phát hiện trong ngân sách".
- **"Phân tích tĩnh chỉ dành cho CI."** Compiler dùng nó mỗi lần build (tối ưu hoá, kiểm tra mượn, cảnh báo) — người viết code đang dựa vào nó liên tục mà không gọi tên.

## Ứng dụng trong vault & thực tế

- **Compiler & an toàn bộ nhớ:** rustc hạ code xuống MIR, dựng [[CFG (Control Flow Graph)]] rồi chạy các phân tích dataflow và kiểm tra mượn; [[Polonius của Rust Borrow checker]] là cách diễn đạt lại trình kiểm tra mượn bằng [[Datalog]] thay cho thuật toán lan truyền viết tay. Đây là ví dụ cụ thể nhất trong vault về việc một phân tích tĩnh quyết định chương trình nào biên dịch được.
- **Ngôn ngữ & kiểu:** [[Lý thuyết kiểu (type theory)]] cung cấp nền cho kiểm tra kiểu — một dạng phân tích tĩnh rẻ và compositional, chứng minh chương trình không "kẹt" vì phép toán sai kiểu. Kiểu phụ thuộc đi xa hơn, tới mức chứng minh cả tính chất.
- **Số học & xấp xỉ:** [[Abstract interpretation]] cho các bất biến như `x ∈ [0, 10]` bằng [[Lý thuyết dàn (lattice)|lý thuyết dàn]]; đây là tầng phân tích mà analyzer công nghiệp (Astrée, Polyspace) dùng để chứng minh không có lỗi runtime trên mã nhúng.
- **Spec & kiểm chứng:** [[TLA+ (kiểm chứng mô hình)]] kiểm đặc tả đồng thời bằng duyệt không gian trạng thái — khác phân tích mã nhưng cùng tinh thần "không chạy hệ thật vẫn tìm được phản ví dụ". Ngược lại, guardrail đầu ra của agent ([[Triển khai guardrail ontology cho agent - từ slide tới code]]) là kiểm tra **dữ liệu lúc chạy**, không phải phân tích tĩnh chương trình.
- **Đọc thêm trong vault:** [[MOC - Nền tảng hình thức và Phân tích chương trình]] gom các mảnh lý thuyết hình thức, CFG, Datalog và phân tích chương trình.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Đánh đồng "không báo lỗi" với "chứng minh an toàn".** Phải biết công cụ có sound không, có bỏ đường nào không, và giả định mô hình là gì (ví dụ bỏ qua số học tràn).
- **Lấy giao thay vì hợp ở điểm gộp cho câu hỏi `may`.** Dùng sai phép toán dàn làm kết quả hẹp hơn sự thật; quy tắc: `may` dùng hợp, `must` dùng giao, và phải nhất quán giữa câu hỏi và miền.
- **Nghĩ "không tối ưu được" là lỗi phân tích.** Phân tích thô (ví dụ `x ∈ {1, 2}`) không tối ưu được là *imprecision*, không phải analyzer sai; muốn tăng độ chính xác phải trả giá bằng miền mạnh hơn hoặc path-sensitivity.
- **Bỏ qua chi phí của phân tích interprocedural.** Pointer analysis, aliasing và đa hình làm không gian trạng thái nổ tung; nhiều công cụ thực tế chọn `context-insensitive` hoặc giới hạn độ sâu để giữ độ trễ thấp.

Câu hỏi tự kiểm: (1) Phân tích tôi đang đọc trả lời câu hỏi `may` hay `must`, và phép join/meet nào được dùng ở điểm gộp? (2) Nó dùng mô hình chương trình gì (CFG, SSA, call graph) và bỏ qua những hành vi nào của ngôn ngữ? (3) Nếu công cụ không sound, bằng chứng bổ sung nào (test, chứng minh) cần cho tính chất đó?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** [[Abstract interpretation]]
* **Khái niệm liên quan ngang hàng (Related):** [[CFG (Control Flow Graph)]], [[Abstract interpretation]], [[Polonius của Rust Borrow checker]], [[Lý thuyết kiểu (type theory)]]

## Liên kết trong vault

- [[CFG (Control Flow Graph)]]
- [[Polonius của Rust Borrow checker]]
- [[Abstract interpretation]]
- [[Lý thuyết kiểu (type theory)]]
- [[Datalog]]
- [[Lý thuyết dàn (lattice)]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Static_program_analysis>
- [Data-flow analysis](https://en.wikipedia.org/wiki/Data-flow_analysis)
- [Rice's theorem](https://en.wikipedia.org/wiki/Rice%27s_theorem)
- [Control-flow graph](https://en.wikipedia.org/wiki/Control-flow_graph)
- [Abstract interpretation](https://en.wikipedia.org/wiki/Abstract_interpretation)
- **Liên kết trong vault:** [[CFG (Control Flow Graph)]], [[Polonius của Rust Borrow checker]], [[Abstract interpretation]], [[Lý thuyết kiểu (type theory)]]
