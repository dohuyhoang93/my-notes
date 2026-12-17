---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261215113743"
name: "CFG (Control Flow Graph)"
skos:prefLabel: "CFG (Control Flow Graph)"
skos:altLabel:
  - "Control Flow Graph"
  - "Đồ thị luồng điều khiển"
  - "CFG"
skos:definition: "Đồ thị có hướng biểu diễn mọi đường thi hành có thể của một chương trình: nút là basic block (đoạn lệnh tuần tự không rẽ nhánh), cạnh là bước chuyển điều khiển; là đầu vào chuẩn của phân tích tĩnh, tối ưu hoá biên dịch và kiểm tra an toàn bộ nhớ."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Lý thuyết đồ thị]]"
skos:narrower: []
skos:related:
  - "[[Polonius của Rust Borrow checker]]"
  - "[[Datalog]]"
  - "[[Máy trạng thái hữu hạn]]"
  - "[[Lý thuyết phạm trù]]"
dateCreated: "2026-12-15T11:37:43+07:00"
dateModified: "2026-12-17T19:00:00+07:00"
inLanguage: "vi"
keywords:
  - cs
  - control-flow-graph
  - cfg
  - static-analysis
  - compiler
  - dataflow-analysis
tags:
  - cs
  - control-flow-graph
  - cfg
  - static-analysis
  - compiler
  - dataflow-analysis
source: "https://en.wikipedia.org/wiki/Control-flow_graph"
creativeWorkStatus: "growing"
---

# CFG (Control Flow Graph)

## Định nghĩa cốt lõi (Definition)

CFG là đồ thị có hướng G = (B, E, entry, exit): nút thuộc B là **basic block** — dãy lệnh tuần tự, một lối vào, một lối ra, không rẽ nhánh ở giữa; cạnh thuộc E là **chuyển điều khiển** (fall-through, nhảy có điều kiện/không điều kiện, call/return). CFG trả lời câu hỏi "sau lệnh này có thể chạy tới đâu?", **không** trả lời "dữ liệu chảy từ đâu tới đâu" (đó là DFG/PDG).

> [!warning] Viết tắt trùng
> **CFG** còn là *context-free grammar* (văn phạm phi ngữ cảnh). Trong ngữ cảnh biên dịch, phân tích tĩnh và kiểm chứng chương trình, CFG gần như luôn là *control flow graph*. Khi viết tài liệu, luôn ghi rõ một lần.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Lý thuyết đồ thị]] — chương trình là một đường đi qua đồ thị các khối lệnh.
* **Khái niệm hẹp hơn (Narrower):** (chưa tách: dominator tree, SSA form, call graph)
* **Khái niệm liên quan ngang hàng (Related):** [[Polonius của Rust Borrow checker]], [[Datalog]], [[Máy trạng thái hữu hạn]], [[Lý thuyết phạm trù]]

## Diễn giải & Ví dụ thực tế

### Cấu trúc và các khái niệm dẫn xuất

* **Terminator** ở cuối mỗi block là nơi quyết định cạnh ra. Chính mô hình MIR của rustc dùng đúng cấu trúc này: `BasicBlockData` + `TerminatorKind`.
* **Cạnh ngược (back edge)** tạo **vòng lặp tự nhiên** — đơn vị để phân tích và tối ưu vòng lặp.
* **Dominator:** d chi phối n nếu mọi đường từ entry tới n đều qua d. **Dominator tree** là đầu vào của dựng SSA (đặt phi-node) và của Loop-Invariant Code Motion.
* **Reducible vs irreducible:** luồng điều khiển nhảy vào giữa vòng lặp làm nhiều thuật toán mất tính chất đẹp; ngôn ngữ bậc cao hiếm khi sinh ra, `goto` thì có.
* **So sánh họ hàng:** call graph (ai gọi ai) ≠ CFG (thứ tự thi hành trong một hàm) ≠ DFG (dữ liệu tới đâu) ≠ PDG (kết hợp cả hai, dùng cho slicing).

### Ví dụ tối thiểu

```rust
fn f(x: u32) -> u32 {
    if x > 10 { x - 1 } else { x + 1 }
}
```

CFG: `entry` → block điều kiện (`x > 10`, terminator rẽ hai nhánh) → block `x - 1` và block `x + 1` → block **join** (exit). Block join là nơi hai đường gặp lại: mọi tính chất phải đúng trên *cả hai* nhánh mới được coi là đúng sau join. Đây cũng chính là chỗ mà phân tích kiểu "một biến, một vùng sống" thất bại — xem [[Polonius của Rust Borrow checker]].

### Dùng CFG để làm gì

1. **Phân tích luồng dữ liệu.** Mỗi phân tích là bộ ba (hướng, lượng từ, dàn giá trị):

   | Phân tích | Hướng | Lượng từ | Câu hỏi |
   |---|---|---|---|
   | Reaching definitions | Forward | May | Định nghĩa nào có thể tới đây? |
   | Liveness | Backward | May | Biến nào còn được dùng sau điểm này? |
   | Available expressions | Forward | Must | Biểu thức nào chắc chắn đã tính? |
   | Constant propagation | Forward | Must | Biến này có giá trị hằng không? |

   Cài đặt = lặp điểm bất động trên dàn hữu hạn với hàm chuyển đơn điệu ⇒ hội tụ. Cùng cơ chế điểm bất động như [[Datalog]], khác ở chỗ dàn giá trị là tuỳ ý thay vì tập sự kiện.

2. **Kiểm tra an toàn bộ nhớ.** Rust dịch hàm ra MIR (có CFG), rồi hỏi "loan này còn sống tại point p không?" với p là **nút CFG**; sự kiện `cfg_edge(p1, p2)` là đầu vào của bộ luật. Không có CFG thì không có khái niệm "điểm" để nói về thời gian sống — xem [[Polonius của Rust Borrow checker]].

3. **Tối ưu hoá.** Dọn block không tiếp cận được (dead code), xếp lệnh, inline, kiểm tra "hàm luôn trả về", chuyển sang SSA.

4. **Kiểm chứng hình thức.** Symbolic execution đi theo từng đường trong CFG; model checking giới hạn theo độ sâu đường; fuzzing có định hướng dùng khoảng cách trên CFG để tới nhánh mới.

### Cầu nối: CFG sinh ra một phạm trù

Đồ thị G sinh **phạm trù tự do** F(G): vật = đỉnh, cấu xạ = đường đi hữu hạn, hợp thành = nối đường, id = đường rỗng. Vì thế "phân tích theo đường" chính là **hàm tử** từ phạm trù đường đi sang phạm trù giá trị trừu tượng — cách phát biểu hình thức cho việc cùng một khung phân tích dùng lại cho nhiều bài toán khác nhau. Xem [[Lý thuyết phạm trù]].

### Quan hệ với máy trạng thái hữu hạn

Cả hai đều là mô hình "trạng thái + chuyển tiếp", nhưng mục đích khác nhau: [[Máy trạng thái hữu hạn]] mô tả **tập hành vi được phép** của một hệ (dùng để chặn hành động sai thứ tự trong vòng đời nghiệp vụ), còn CFG mô tả **tập đường thi hành thực tế** của một chương trình (dùng để chứng minh tính chất trên mọi đường). Một FSM kiểm soát agent có thể được xem là "CFG của quy trình", nhưng FSM không có khái niệm basic block hay điểm giữa hai lệnh.

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn tham khảo

- [Control-flow graph](https://en.wikipedia.org/wiki/Control-flow_graph)
- [Data-flow analysis](https://en.wikipedia.org/wiki/Data-flow_analysis)
- [Dominator (graph theory)](https://en.wikipedia.org/wiki/Dominator_(graph_theory))
- rustc dev guide — [MIR](https://rustc-dev-guide.rust-lang.org/mir/index.html)
