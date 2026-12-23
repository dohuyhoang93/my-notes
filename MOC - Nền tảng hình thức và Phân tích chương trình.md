---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type': schema:CollectionPage
identifier: '20261215113745'
name: MOC - Nền tảng hình thức và Phân tích chương trình
description: 'Bản đồ nội dung cho cụm toán học nền tảng và phân tích chương trình:
  từ lý thuyết tập hợp, phạm trù, logic hình thức tới CFG, Datalog và trình kiểm tra
  mượn của Rust — đường đi từ tiên đề tới một chương trình được chấp nhận.'
about:
- Lý thuyết tập hợp
- Lý thuyết phạm trù
- Logic toán học
- Hệ thống hình thức
- CFG (Control Flow Graph)
- Datalog
- Polonius của Rust Borrow checker
- Lý thuyết đồ thị
- Lý thuyết dàn (lattice)
- Phân tích tĩnh (static analysis)
- Abstract interpretation
- Lý thuyết kiểu (type theory)
- TLA+ (kiểm chứng mô hình)
- Chứng minh phân cấp
- Nhất quán và đầy đủ
- Abstraction
- Problem Solving
- Programming
hasPart:
- '[[Lý thuyết tập hợp]]'
- '[[Lý thuyết phạm trù]]'
- '[[Logic toán học]]'
- '[[Hệ thống hình thức]]'
- '[[Hệ tiên đề hình thức]]'
- '[[Số học Peano]]'
- '[[Định lý bất toàn - Godel]]'
- '[[Giả định thế giới đóng]]'
- '[[Máy trạng thái hữu hạn]]'
- '[[CFG (Control Flow Graph)]]'
- '[[Datalog]]'
- '[[Polonius của Rust Borrow checker]]'
- '[[Lý thuyết đồ thị]]'
- '[[Lý thuyết dàn (lattice)]]'
- '[[Phân tích tĩnh (static analysis)]]'
- '[[Abstract interpretation]]'
- '[[Lý thuyết kiểu (type theory)]]'
- '[[TLA+ (kiểm chứng mô hình)]]'
- '[[Chứng minh phân cấp]]'
- '[[Nhất quán và đầy đủ]]'
- '[[Abstraction]]'
- '[[Problem Solving]]'
- '[[Programming]]'
- '[[Giải quyết vấn đề bằng sự trừu tượng]]'
- '[[Giải quyết vấn đề bằng sự trừu tượng - phần 2]]'
- '[[Giải quyết vấn đề bằng sự trừu tượng - phần 3]]'
- '[[Data-Oriented Design]]'
- '[[Thang trùu tính Hayakawa]]'
- '[[Problem Domain và Solution Domain]]'
- '[[Refactoring]]'
- '[[Separation of Concerns]]'
- '[[Cellular Automata]]'
- '[[Cầu Kandinsky-Cousot]]'
- '[[Computer Science]]'
dateCreated: '2026-12-15T11:37:45+07:00'
dateModified: '2026-12-23T15:11:00+07:00'
inLanguage: vi
keywords:
- moc
- math
- cs
- logic
- static-analysis
tags:
- moc
- math
- cs
- logic
- static-analysis
creativeWorkStatus: growing
---



# MOC - Nền tảng hình thức và Phân tích chương trình

> [!abstract] Vì sao có MOC này
> Vault có một chuỗi lập luận dài chưa được gom lại: **tiên đề → hệ hình thức → giới hạn → biểu diễn chương trình → kiểm chứng chương trình**. Trước đây các note này nằm rải rác, mỗi note đúng nhưng không ai thấy đường đi giữa chúng. MOC này nối lại, và đặc biệt trả lời câu hỏi thực dụng: *vì sao [[Polonius của Rust Borrow checker]] biên dịch được một chương trình mà trình kiểm tra cũ từ chối?*

## 1. Nền tảng toán học (Lớp 1)

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[Lý thuyết tập hợp]] | Nền của mọi thứ: quan hệ = tập bộ, hàm = tập cặp; ZFC giới hạn tập nào được tồn tại | growing |
| [[Lý thuyết đồ thị]] | Đỉnh–cạnh, đường đi, cây; cha của [[CFG (Control Flow Graph)]] | growing |
| [[Lý thuyết dàn (lattice)]] | Trật tự có join/meet; nền của điểm bất động và phân tích trừu tượng | growing |
| [[Lý thuyết phạm trù]] | Trừu tượng hoá trên tập hợp: vật + cấu xạ; monad, hàm tử, phổ dụng | growing |
| [[Logic toán học]] | Cú pháp – ngữ nghĩa – quan hệ hệ quả logic | growing |
| [[Nhất quán và đầy đủ]] | Hai tính chất nền: không mâu thuẫn và chứng minh đủ mọi câu đúng | growing |
| [[Lý thuyết kiểu (type theory)]] | Kiểu là mệnh đề, chương trình là chứng minh (Curry–Howard); nền của Lean/Coq | growing |
| [[Hệ thống hình thức]] | Ngôn ngữ + tiên đề + luật suy luận, kiểm chứng cơ học được | growing |
| [[TLA+ (kiểm chứng mô hình)]] | Đặc tả hệ đồng thời và kiểm tra bằng model checker TLC | growing |
| [[Chứng minh phân cấp]] | Chứng minh nhiều tầng của Lamport — kiểm tra cục bộ từng bước | seed |
| [[Hệ tiên đề hình thức]] | Bộ tiên đề cụ thể; nơi bắt đầu mọi chứng minh | growing |
| [[Số học Peano]] | Hệ tiên đề nhỏ nhất đủ dựng số tự nhiên — ví dụ mẫu của "đủ mạnh" | growing |
| [[Định lý bất toàn - Godel]] | Giới hạn: hệ đủ mạnh thì có câu đúng mà không chứng minh được | growing |
| [[Computer Science]] | Note hub của lĩnh vực: điểm vào chung; Lĩnh vực khoa học nghiên cứu về tính toán, thông tin, và hệ thống tự động hóa | seed |

## 2. Biểu diễn và phân tích chương trình (Lớp 1)

| Khái niệm | Vai trò trong cụm | Trạng thái |
|---|---|---|
| [[CFG (Control Flow Graph)]] | Không gian "điểm" của chương trình: basic block + cạnh điều khiển; đầu vào của mọi phân tích luồng dữ liệu | growing |
| [[Phân tích tĩnh (static analysis)]] | Suy ra tính chất chương trình mà không thực thi: dataflow, type checking, lint | growing |
| [[Abstract interpretation]] | Khung xấp xỉ an toàn (sound) trên dàn — nền của static analyzer công nghiệp | growing |
| [[Datalog]] | Ngôn ngữ luật khai báo luôn dừng; ngữ nghĩa điểm bất động trên tập sự kiện | growing |
| [[Polonius của Rust Borrow checker]] | Ứng dụng: borrow checker của Rust viết lại thành Datalog trên CFG | growing |
| [[Máy trạng thái hữu hạn]] | Mô hình trạng thái để chặn chuỗi hành động sai thứ tự (dùng cho guardrail agent) | growing |
| [[Giả định thế giới đóng]] | Ngữ nghĩa "không khai báo = sai" — nền của kiểm tra dữ liệu theo shape | growing |

## 3. Đường đọc gợi ý

1. **Hiểu cái nền:** [[Lý thuyết tập hợp]] → [[Logic toán học]] → [[Hệ thống hình thức]].
2. **Hiểu giới hạn:** [[Số học Peano]] → [[Định lý bất toàn - Godel]] — vì sao không thể có hệ vừa đủ mạnh vừa đầy đủ.
3. **Hiểu trừu tượng hoá:** [[Lý thuyết phạm trù]] — đọc sau khi đã quen tập hợp, để thấy nó *tổng quát hoá* chứ không thay thế.
4. **Hiểu chương trình như đối tượng hình thức:** [[CFG (Control Flow Graph)]] — chương trình trở thành đồ thị, câu hỏi trở thành bài toán trên đồ thị.
5. **Hiểu cách hỏi bằng luật:** [[Datalog]] — thay vì viết thuật toán, viết luật; máy tự đạt điểm bất động.
6. **Thấy tất cả cùng chạy:** [[Polonius của Rust Borrow checker]] — CFG (không gian điểm) + Datalog (luật) + tập hợp (ngữ nghĩa) + phạm trù (hàm tử giữa các phân tích).
7. **Áp vào hệ thực:** [[Máy trạng thái hữu hạn]] → [[Triển khai guardrail ontology cho agent - từ slide tới code]] (cổng kiểm tra tất định cho agent).

## 4. Khoảng trống cần lấp

- [x] Đã có khái niệm Lớp 1 cho **Lý thuyết đồ thị** ([[Lý thuyết đồ thị]]) — [[CFG (Control Flow Graph)]] nay có cha trong SKOS — 2026-12-17.
- [x] Đã có **Lý thuyết dàn (lattice)** ([[Lý thuyết dàn (lattice)]]) — 2026-12-17.
- [x] Đã có **Phân tích tĩnh (static analysis)** ([[Phân tích tĩnh (static analysis)]]) và **Abstract interpretation** ([[Abstract interpretation]]) — 2026-12-17.
- [x] Đã có **Lý thuyết kiểu (type theory)** ([[Lý thuyết kiểu (type theory)]]); bổ sung thêm [[TLA+ (kiểm chứng mô hình)]], [[Chứng minh phân cấp]], [[Nhất quán và đầy đủ]] — 2026-12-17.
- [ ] Chưa có note so sánh **Datalog vs OWL reasoner vs SHACL** về độ phức tạp và khả năng giải thích — cần cho quyết định chọn lớp kiểm chứng trong production.
- [ ] Chưa có ví dụ chạy được trong vault: một chương trình Datalog nhỏ (Souffle hoặc `ddlog`) kèm dữ liệu mẫu để đối chiếu với phần lý thuyết.

## Ghi nguồn tham khảo

- **Sách / giáo trình nền:**
  - Enderton — *Elements of Set Theory*
  - Awodey — *Category Theory*; Milewski — *Category Theory for Programmers*
  - Abiteboul, Hull, Vianu — *Foundations of Databases* (Datalog, ngữ nghĩa điểm bất động)
  - Appel — *Modern Compiler Implementation*; Muchnick — *Advanced Compiler Design* (CFG, luồng dữ liệu)

- **Tài liệu trực tuyến:**
  - [Polonius book](https://rust-lang.github.io/polonius/)
  - [RFC 2094 — non-lexical lifetimes](https://rust-lang.github.io/rfcs/2094-nll.html)
  - [rustc dev guide — MIR](https://rustc-dev-guide.rust-lang.org/mir/index.html)
  - [Soufflé](https://souffle-lang.github.io/)

## Related

* [[MOC - AI và Bản thể học]] — Datalog và SHACL xuất hiện ở đó với vai trò lớp kiểm chứng ngữ nghĩa cho agent.
* [[MOC - Triết học và Nhận thức luận]] — giới hạn của hệ hình thức (Gödel) nhìn từ phía triết học.
* [[MOC - SDD và Điều phối tác nhân]] — nơi "cổng kiểm tra tất định" trở thành quy trình phát triển phần mềm.
* [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
