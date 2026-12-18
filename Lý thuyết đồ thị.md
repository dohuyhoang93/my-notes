---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180049"
name: "Lý thuyết đồ thị"
skos:prefLabel: "Lý thuyết đồ thị"
skos:altLabel:
  - "Graph theory"
  - "Đồ thị học"
skos:definition: "Nhánh toán học nghiên cứu đồ thị — tập đỉnh và tập cạnh nối chúng — cùng các khái niệm đường đi, chu trình, liên thông, cây và sắc số."
skos:inScheme: "Mathematics"
skos:broader: []
skos:narrower:
  - "[[CFG (Control Flow Graph)]]"
skos:related:
  - "[[Lý thuyết tập hợp]]"
  - "[[CFG (Control Flow Graph)]]"
  - "[[Đồ thị tri thức]]"
dateCreated: "2026-12-17T18:00:49+07:00"
dateModified: "2026-12-18T10:06:00+07:00"
inLanguage: "vi"
keywords:
  - graph-theory
  - graphs
  - trees
  - combinatorics
tags:
  - graph-theory
  - graphs
  - trees
  - combinatorics
source: "https://en.wikipedia.org/wiki/Graph_theory"
creativeWorkStatus: "growing"
---

# Lý thuyết đồ thị

## Định nghĩa cốt lõi (Definition)

Đồ thị `G = (V, E)` gồm một tập **đỉnh** `V` và một tập **cạnh** `E` nối các đỉnh (có hướng hoặc vô hướng, có trọng số hoặc không). Lý thuyết đồ thị nghiên cứu các khái niệm bất biến qua cách vẽ: bậc của đỉnh, đường đi, chu trình, tính liên thông, cây, đồ thị con, sắc số, và các bài toán như đường đi ngắn nhất, tô màu, luồng cực đại. Điểm mạnh của nó là **cùng một đối tượng toán học được dùng lại khắp nơi**: mạng xã hội, bản đồ đường, mạng phân tán, luồng điều khiển chương trình, đồ thị tri thức — mỗi lĩnh vực chỉ là một cách gán nghĩa cho đỉnh và cạnh.

## Trực giác & ẩn dụ

Hãy nghĩ tới **bản đồ tàu điện ngầm**. Nhà ga là đỉnh; đường ray nối hai ga là cạnh. Những thứ như "đường đi" (tuyến), "chu trình" (tuyến vòng), "bậc" (số tuyến dừng ở ga), "liên thông" (có đi tới mọi ga không) đều là khái niệm đồ thị. Muốn biết có ít nhất mấy màu để tô các ga sao cho ga kề nhau khác màu — đó là **sắc số**; muốn tìm tuyến ngắn nhất (đếm số ga hoặc tổng thời gian) — đó là **shortest path**.

Ẩn dụ này khớp ở hầu hết tính chất trực quan, nhưng lệch ở một chỗ: bản đồ tàu điện thật có vị trí địa lý, còn đồ thị trừu tượng **không có hình học**. Điều này quan trọng: nhiều bài toán đồ thị khó (NP-hard) chính vì không được dùng vị trí; nhưng nhiều kết quả đẹp lại nhờ bỏ hình học đi (ví dụ bất biến chỉ phụ thuộc cấu trúc liên kết). Cầu Königsberg năm 1736 của Euler là ví dụ lịch sử: chỉ cần đếm bậc ba đỉnh, không cần vẽ đúng khoảng cách giữa các cầu.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Ý nghĩa | Ví dụ |
|---|---|---|
| 1. Cấu trúc | `G = (V, E)`: đỉnh, cạnh, hướng, trọng số | đồ thị 4 đỉnh, 5 cạnh |
| 2. Bất biến & tính chất | bậc, liên thông, chu trình, cây, sắc số, đồng cấu | `sum(deg) = 2|E|` (handshaking) |
| 3. Thuật toán | duyệt, shortest path, topo sort, max-flow, matching | BFS, DFS, Dijkstra, Kahn, Bellman-Ford |
| 4. Phức tạp tính toán | bài toán đồ thị thuộc P, NP-complete, hay NP-hard | shortest path đa thức; Hamilton NP-complete; clique NP-hard |
| 5. Ứng dụng trong vault | mô hình hoá hệ thực | [[CFG (Control Flow Graph)]], [[Đồ thị tri thức]], đồ thị phụ thuộc gói, mạng xã hội |

## Ví dụ dẫn chứng (worked example)

**Bài toán 1 — bảy cầu Königsberg (1736).** Thành phố có 4 vùng đất, 7 cây cầu; hỏi có thể đi qua mỗi cầu đúng một lần và quay về không? Mô hình: đỉnh = vùng đất; mỗi cầu là cạnh. Bậc của bốn đỉnh là 3, 3, 3, 5 — **cả bốn đỉnh đều bậc lẻ**. Một chu trình Euler cần mọi đỉnh có bậc chẵn (trừ trường hợp đi không quay về thì chỉ đúng hai đỉnh lẻ). Vậy câu trả lời là **không** — chứng minh chỉ dùng một bất biến bậc, không cần thử mọi tuyến. Đây là khuôn mẫu của lý thuyết đồ thị: *đổi bài toán về bất biến cấu trúc*.

**Bài toán 2 — lịch học / phụ thuộc gói.** Giả sử 4 gói có phụ thuộc: `A` cần `B`; `B` cần `C`; `C` không cần gì; `D` cần `B`. Dựng đồ thị có hướng: `A → B`, `B → C`, `D → B`. Bậc vào: `A` 0, `D` 0, `B` 2, `C` 1. Thuật toán Kahn: chọn đỉnh bậc vào 0 (A hoặc D), xoá cạnh ra, lặp lại. Một thứ tự cài đặt hợp lệ: `C, B, A, D` (C trước B, B trước A và D). Nếu có chu trình `C → A → B → C`, Kahn dừng khi chưa xử lý hết — đó là **phát hiện phụ thuộc vòng**, chính là lý do `npm`/`pip`/`cargo` cần topo sort và báo circular dependency.

Kiểm bất biến handshaking trên đồ thị thứ hai: với đồ thị có hướng, tổng (bậc vào + bậc ra) bằng `2|E|`. Ở đây `A` có 1 cạnh ra, `B` có 2 cạnh vào (`A → B`, `D → B`) và 1 cạnh ra (`B → C`) = 3, `C` có 1 cạnh vào, `D` có 1 cạnh ra. Tổng = `1 + 3 + 1 + 1 = 6 = 2 × 3`. ∎ Khớp.

## So sánh & phân biệt

| | [[Lý thuyết đồ thị]] | [[Lý thuyết tập hợp]] | [[Lý thuyết phạm trù]] |
|---|---|---|---|
| Đối tượng | Đỉnh + cạnh | Phần tử + thuộc | Vật + cấu xạ + hợp thành |
| Bài toán điển hình | Đường đi, cây, tô màu, luồng | Quan hệ, hàm, lực lượng | hàm tử, đối phổ dụng, monad |
| Quan hệ | Cạnh là quan hệ hai ngôi trên `V` (tập con của `V × V`) | Nền định nghĩa quan hệ | Đồ thị có hướng sinh ra phạm trù tự do |
| Khi nào dùng | Cấu trúc nối/quan hệ, đường đi | Nền tảng, tập giá trị | Trừu tượng hoá cấu trúc, hợp thành |

**Ba hiểu lầm thường gặp:** (1) "đồ thị" không phải "đồ thị hàm số" (plot) dù tiếng Việt trùng chữ — graph là mạng đỉnh-cạnh; (2) cây không phải "cây thư mục" bắt buộc có hướng — cây là đồ thị vô hướng liên thông không chu trình, có thể có hướng khi nói về arborescence; (3) DAG không đồng nghĩa "không có vòng" kiểu vật lý — nó là đồ thị có hướng không chu trình, cho phép topo sort.

## Ứng dụng trong vault & thực tế

- **Trình biên dịch:** [[CFG (Control Flow Graph)]] là đồ thị có hướng: đỉnh = basic block, cạnh = luồng điều khiển. Phân tích tiếp cận, dominator, vòng lặp tự nhiên đều là bài toán đồ thị. [[Abstract interpretation]] và [[Phân tích tĩnh (static analysis)]] chạy trên đồ thị này.
- **Tri thức & dữ liệu:** [[Đồ thị tri thức]] có đỉnh là thực thể, cạnh có nhãn là quan hệ (mô hình RDF); [[Tìm kiếm vector]] + đồ thị là nền của [[GraphRAG]] và [[RAG]] nâng cao — truy xuất theo quan hệ, không chỉ theo độ giống.
- **Hệ phân tán:** đồ thị phụ thuộc/tác nhân và [[Happens-before]] là quan hệ tiền định trên sự kiện, thường được biểu diễn như đồ thị có hướng; thuật toán bầu chọn và đồng thuận dùng vòng/bậc đỉnh để lập luận an toàn.
- **Thực tế hằng ngày:** bản đồ chỉ đường (Dijkstra), lịch trình phụ thuộc, mạng xã hội (gợi ý bạn chung), gom nhóm khách hàng, phân tích link (PageRank).

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Tưởng "đồ thị" là biểu đồ hàm số.** Trong vault này graph = mạng đỉnh–cạnh; ghi chú/phân tích số liệu mới dùng "biểu đồ".
- **Bỏ qua hướng và trọng số.** Cùng một bộ cạnh, đổi vô hướng ↔ có hướng hoặc thêm trọng số làm bài toán đổi bản chất (ví dụ chu trình âm trong Bellman-Ford).
- **Nghĩ bài toán đồ thị nào cũng giải được nhanh.** Nhiều bài NP-hard; điều quan trọng là nhận dạng cấu trúc đặc biệt (cây, DAG, đồ thị phẳng, băng thông nhỏ) để chọn thuật toán.
- **Lẫn "thăm mọi đỉnh" với "tìm đường ngắn nhất".** BFS tìm đường ngắn nhất theo số cạnh trên đồ thị không trọng số; Dijkstra cho trọng số không âm; Bellman-Ford cho trọng số âm.

Câu hỏi tự kiểm: (1) Bài toán của tôi là đỉnh–cạnh gì, hướng/trọng số có ý nghĩa không? (2) Có bất biến nào (bậc, liên thông, chu trình) giải được bài toán mà không cần duyệt toàn bộ? (3) Cấu trúc đặc biệt nào của đồ thị tôi đang bỏ qua?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Mathematics`)
* **Khái niệm hẹp hơn (Narrower):** [[CFG (Control Flow Graph)]]
* **Khái niệm liên quan ngang hàng (Related):** [[Lý thuyết tập hợp]], [[CFG (Control Flow Graph)]], [[Đồ thị tri thức]]

## Liên kết trong vault

- [[CFG (Control Flow Graph)]]
- [[Đồ thị tri thức]]
- [[Lý thuyết tập hợp]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Graph_theory>
- [Seven Bridges of Königsberg](https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg)
- [Directed acyclic graph](https://en.wikipedia.org/wiki/Directed_acyclic_graph)
- [Topological sorting](https://en.wikipedia.org/wiki/Topological_sorting)
- **Liên kết trong vault:** [[CFG (Control Flow Graph)]]
- **Liên kết trong vault:** [[Đồ thị tri thức]]
- **Liên kết trong vault:** [[Lý thuyết tập hợp]]
