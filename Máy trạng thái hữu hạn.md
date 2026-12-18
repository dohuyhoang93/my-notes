---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209160006"
name: "Máy trạng thái hữu hạn"
skos:prefLabel: "Máy trạng thái hữu hạn"
skos:altLabel:
  - "Finite-State Machine"
  - "FSM"
  - "Finite Automaton"
skos:definition: "Mô hình tính toán gồm tập trạng thái hữu hạn, tập sự kiện đầu vào và hàm chuyển trạng thái; dùng để mô hình hóa vòng đời nghiệp vụ và chặn hành động sai thứ tự."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Hệ thống hình thức]]"
skos:narrower:
  - "[[Đồng thuận phân tán]]"
  - "[[Event Sourcing]]"
  - "[[Replicated state machine]]"
skos:related:
  - "[[AI-Agent]]"
  - "[[Logic toán học]]"
  - "[[Sử dụng LangGraph để điều phối các tác nhân]]"
dateCreated: "2026-12-09T16:05:00+07:00"
dateModified: "2026-12-18T09:50:00+07:00"
inLanguage: "vi"
keywords:
  - fsm
  - state-machine
  - workflow
  - agent-loop
tags:
  - fsm
  - state-machine
  - workflow
  - agent-loop
source: "https://en.wikipedia.org/wiki/Finite-state_machine"
creativeWorkStatus: "growing"
---

# Máy trạng thái hữu hạn

## Định nghĩa cốt lõi (Definition)

Máy trạng thái hữu hạn (finite-state machine, FSM) là bộ năm `(Q, Σ, δ, q₀, F)`: `Q` tập trạng thái hữu hạn, `Σ` tập sự kiện đầu vào, `δ: Q × Σ → Q` hàm chuyển (có thể là hàm bộ phận — cặp không hợp lệ đi vào từ chối), `q₀ ∈ Q` trạng thái khởi đầu, `F ⊆ Q` trạng thái chấp nhận. Trực giác: FSM là **bảng luật nhỏ** nói "đang ở trạng thái nào, gặp sự kiện nào thì sang đâu"; trạng thái hiện tại cộng sự kiện kế tiếp xác định duy nhất bước đi, không cần nhớ lịch sử. Vì `Q` hữu hạn, ta kiểm được mọi chuỗi hành động — đó là lý do FSM vừa thuộc lý thuyết tự động vừa là công cụ chặn hành động sai thứ tự trong phần mềm.

## Trực giác & ẩn dụ

Hình dung **bản đồ ga tàu điện ngầm**: ga là trạng thái, loại tàu đến là sự kiện trong `Σ`, bảng "ga này, tàu này thì ga kế tiếp" là `δ`. Muốn biết đang ở đâu, nhìn ga hiện tại là đủ; muốn kiểm hành khách đi lạc tuyến không, đối chiếu từng chặng với bảng. Ẩn dụ khớp ở chỗ **hữu hạn ga và mỗi chặng xác định ga kế tiếp** — chính là `Q` hữu hạn và `δ` tất định.

Ẩn dụ lệch ở ba điểm. Ga thật có ký ức tách khỏi vị trí (vé, giờ tàu); FSM phẳng chỉ có `Q`, muốn nhớ lịch sử phải mã hoá vào trạng thái hoặc ghép event log ([[Event Sourcing]]). Bản đồ không có khái niệm "từ chối": với FSM hàm bộ phận, cặp `(q, a)` không có trong bảng nghĩa là hành vi không được phép; muốn mô hình tổng thì thêm sink `⊥`. Cuối cùng, hệ thật cần biến dữ liệu (số tiền, số dư) mà FSM thuần không lưu được — khi đó dùng *extended FSM* hoặc statechart.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ví dụ cụ thể |
|---|---|---|
| 1. Lý thuyết tự động | DFA/NFA, ngôn ngữ chính quy, Myhill–Nerode, tối thiểu hoá Hopcroft | FSM nhận chuỗi nhị phân có số `1` chẵn: 2 trạng thái |
| 2. Mô hình chuyển trạng thái | Bảng `δ`, đồ thị có hướng nhãn, trạng thái đạt được, bất biến | Bảng 5 trạng thái × 4 sự kiện ở dưới |
| 3. Mở rộng phần mềm | Mealy/Moore, statechart (phân cấp, song song, lịch sử), guard | Typestate của Rust; workflow XState/LangGraph |
| 4. Hệ thống thật | Giao thức, parser, engine nghiệp vụ, nhân bản trạng thái | TCP state machine; vòng đời đơn hàng; log Raft |
| 5. Trong vault | Kiểm soát hành vi agent và dữ liệu | [[Triển khai guardrail ontology cho agent - từ slide tới code]], [[Replicated state machine]], [[Sử dụng LangGraph để điều phối các tác nhân]] |

Đi từ tầng 1 xuống tầng 4 là đi từ **ngôn ngữ được nhận** sang **hệ thống được kiểm soát**: tầng 1 nói chuỗi nào hợp lệ, tầng 2 nói kiểm thế nào, tầng 3 thêm dữ liệu và phân cấp, tầng 4 là nơi FSM sống chung với lỗi mạng và nhiều bản sao. Đi ngược lên là hỏi hành vi rối của hệ thật có **thu gọn** được thành bảng `δ` nhỏ không; nếu không, phải mở rộng mô hình thay vì thêm hàng trăm `if`.

## Ví dụ dẫn chứng (worked example)

Xét vòng đời đơn hàng (ví dụ tự chế) với `Q = {created, paid, shipped, refunded, cancelled}`, `Σ = {pay, ship, refund, cancel}`, `q₀ = created`, `F = {refunded, cancelled}`. Bảng chuyển (ô trống = từ chối):

| Trạng thái | `pay` | `ship` | `refund` | `cancel` |
|---|---|---|---|---|
| `created` | `paid` | — | — | `cancelled` |
| `paid` | — | `shipped` | `refunded` | `cancelled` |
| `shipped` | — | — | `refunded` | — |
| `refunded` | — | — | — | — |
| `cancelled` | — | — | — | — |

Bảng có 5 × 4 = 20 cặp: 6 cặp hợp lệ, 14 cặp bị từ chối. Chạy tay hai chuỗi:

1. `pay → ship → refund`: `created → paid → shipped → refunded`; trạng thái cuối thuộc `F` ⇒ được nhận.
2. `refund`: tại `created`, ô `refund` trống ⇒ **từ chối ngay bước 1**, dù dữ liệu refund hợp lệ về kiểu và shape. Đây là lớp bảo vệ [[OWL]]/[[SHACL]] không cho: chúng kiểm tính nhất quán dữ liệu *tĩnh*, không biết order đang ở trạng thái nào.

Giới hạn: muốn luật "chỉ refund tối đa số tiền đã trả", `Q` phải mang số tiền — hoặc thêm biến (extended FSM) với guard, hoặc đẩy ràng buộc sang tầng [[SHACL]]. FSM quyết định **thứ tự**, validation quyết định **giá trị**. FSM cũng không lưu chuỗi đã đi: muốn biết "order này từng refund chưa", phải ghép với event log ([[Event Sourcing]]).

## So sánh & phân biệt

| Tiêu chí | [[Máy trạng thái hữu hạn]] | [[CFG (Control Flow Graph)]] | [[Event Sourcing]] | Statechart (mở rộng FSM) |
|---|---|---|---|---|
| Mô tả cái gì | Tập chuỗi sự kiện **được phép** | Tập đường **thi hành** của chương trình | Chuỗi sự kiện **đã xảy ra**, bất biến | FSM phân cấp, song song, có lịch sử |
| Thành phần | `Q, Σ, δ, q₀, F` | Nút = basic block, cạnh = chuyển điều khiển | Event log append-only + projection | Trạng thái lồng nhau, vùng song song, history |
| Khi nào dùng | Chặn sai thứ tự (nghiệp vụ, giao thức) | Phân tích tĩnh, tối ưu hoá, kiểm chứng | Audit, time travel, tái hiện lỗi | Giao diện, giao thức phức tạp, agent nhiều pha |

Ba hiểu lầm thường gặp:

- **"FSM không có bộ nhớ nên không dùng được cho hệ thật."** FSM *có* bộ nhớ là `Q`, chỉ hữu hạn và phải khai báo tường minh; vấn đề là chi phí mã hoá lịch sử (bùng nổ trạng thái), không phải "không nhớ".
- **"FSM là workflow engine."** Workflow engine thêm dữ liệu, timer, song song, retry, lưu bền; FSM là lõi kiểm tra thứ tự bên trong.
- **"Cứ thêm trạng thái để vá lỗi."** Ghép hai FSM độc lập cho `|Q₁| × |Q₂|` trạng thái; đó là lý do statechart và composition theo guard ra đời.

## Ứng dụng trong vault & thực tế

- **Guardrail cho agent:** ba tầng kiểm tra — cú pháp (Pydantic), trạng thái (FSM + event log), ngữ nghĩa ([[SHACL]]/[[OWL]]) — ở [[Triển khai guardrail ontology cho agent - từ slide tới code]]. FSM là tầng chặn một refund "đúng kiểu, đúng ràng buộc" nhưng sai thời điểm.
- **Điều phối đa tác nhân:** [[Sử dụng LangGraph để điều phối các tác nhân]] dùng đồ thị có trạng thái, nút, cạnh có điều kiện và checkpoint sau mỗi bước — cùng họ "trạng thái + chuyển tiếp".
- **Hệ phân tán:** [[Replicated state machine]] áp FSM tất định lên nhiều bản sao, dùng [[Đồng thuận phân tán]] chốt thứ tự đầu vào; [[Raft]] và [[Paxos]] là cơ chế chốt log. [[Đồng hồ logic]] và [[Happens-before]] cung cấp ngôn ngữ cho thứ tự phân tán.
- **Lý thuyết nền:** FSM là một [[Hệ thống hình thức]] đơn giản — bảng chuyển chính là ngữ nghĩa; [[TLA+ (kiểm chứng mô hình)]] mở rộng cùng ý tưởng với biến dữ liệu và model checker.
- **Agent:** [[AI-Agent]] và [[Vòng lặp Perceive–Decide–Act]] thường là một FSM nhỏ (lập kế hoạch → gọi tool → quan sát → trả lời), có trạng thái chờ [[Human-in-the-loop]] trước hành động nguy hiểm.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Bỏ sự kiện không xác định.** Ô trống phải định nghĩa rõ là từ chối hay "không đổi trạng thái"; để mặc định im lặng thường tạo lỗ hổng.
- **Nhầm trạng thái với dữ liệu.** Thuộc tính thay đổi tuỳ ý (số dư, số lần retry) đừng nhồi vào `Q`; dùng biến/guard hoặc tầng validation riêng.
- **Quên FSM tất định chỉ có một trạng thái kế tiếp.** "Cùng sự kiện, nhiều khả năng" là NFA hoặc mô hình phân nhánh cần kiểm chứng.
- **Chỉ kiểm trạng thái cuối.** Tính an toàn nằm ở cạnh trung gian: bảng chuyển phải từ chối ngay tại bước sai.

Câu hỏi tự kiểm: (1) `Q` có thực sự hữu hạn và tách bạch, hay đang ngầm chứa biến số? (2) Mọi cặp `(q, a)` đã có quyết định (chuyển/im lặng/từ chối) chưa? (3) Nếu cần trả lời câu hỏi về lịch sử, tôi dựng lại từ event log thế nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Hệ thống hình thức]]
* **Khái niệm hẹp hơn (Narrower):** [[Đồng thuận phân tán]], [[Event Sourcing]], [[Replicated state machine]]
* **Khái niệm liên quan ngang hàng (Related):** [[AI-Agent]], [[Logic toán học]], [[Sử dụng LangGraph để điều phối các tác nhân]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Wikipedia:** [Finite-state machine](https://en.wikipedia.org/wiki/Finite-state_machine) — định nghĩa, phân loại.
- **Bài giảng:** [Automata theory](https://en.wikipedia.org/wiki/Automata_theory).
- [Deterministic finite automaton](https://en.wikipedia.org/wiki/Deterministic_finite_automaton) — DFA, tối thiểu hoá.
- [State diagram](https://en.wikipedia.org/wiki/State_diagram) — ký hiệu đồ thị chuyển trạng thái.
- [UML state machine](https://en.wikipedia.org/wiki/UML_state_machine) — statechart, trạng thái phân cấp.
- **Kết nối trong vault:** [[Hệ thống hình thức]] (nền), [[Sử dụng LangGraph để điều phối các tác nhân]] (ứng dụng), [[AI-Agent]] (đối tượng kiểm soát), [[Triển khai guardrail ontology cho agent - từ slide tới code]] (ba tầng guardrail), [[Event Sourcing]], [[Replicated state machine]].
