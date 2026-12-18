---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180037"
name: "Transformer"
skos:prefLabel: "Transformer"
skos:altLabel:
  - "Transformer architecture"
  - "Self-attention network"
skos:definition: "Kiến trúc mạng nơ-ron dựa trên cơ chế self-attention (Vaswani và cộng sự, 2017), xử lý song song toàn bộ chuỗi và học quan hệ giữa các vị trí mà không cần hồi quy tuần tự."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[Mô hình ngôn ngữ lớn]]"
skos:narrower: []
skos:related:
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[Embedding]]"
  - "[[Sinh học thần kinh]]"
dateCreated: "2026-12-17T18:00:37+07:00"
dateModified: "2026-12-19T08:10:00+07:00"
inLanguage: "vi"
keywords:
  - transformer
  - self-attention
  - deep-learning
  - llm
tags:
  - transformer
  - self-attention
  - deep-learning
  - llm
source: "https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture)"
creativeWorkStatus: "growing"
---

# Transformer

## Định nghĩa cốt lõi (Definition)

**Transformer** là kiến trúc mạng nơ-ron do Vaswani và cộng sự giới thiệu năm 2017 (*Attention Is All You Need*), trong đó đơn vị tính toán trung tâm là **self-attention**: mỗi phần tử của chuỗi tự quyết định phải "nhìn" những phần tử nào khác để dựng biểu diễn của mình. Khác với RNN/LSTM đi tuần tự từng bước thời gian, Transformer xử lý **song song toàn bộ chuỗi**, nên huấn luyện được trên cụm GPU/TPU lớn — điều kiện tiên quyết để sinh ra [[Mô hình ngôn ngữ lớn]].

Một khối Transformer điển hình gồm: (1) **multi-head self-attention**, (2) mạng truyền thẳng (feed-forward) cho từng vị trí, (3) kết nối phần dư (residual) và chuẩn hoá lớp (LayerNorm), (4) **positional encoding/embedding** để giữ thông tin thứ tự. Với mô hình sinh, biến thể phổ biến là **decoder-only** dùng **causal mask**: token ở vị trí *i* chỉ được nhìn các token trước nó, vì mục tiêu là dự đoán token kế tiếp.

## Trực giác & ẩn dụ

Hãy tưởng tượng một **phòng họp** thay vì một cuộc trò chuyện truyền miệng. RNN giống trò truyền miệng: người thứ hai chỉ nghe người thứ nhất, thông tin qua nhiều người thì nhạt dần và phải chờ lượt. Transformer giống phòng họp mà mỗi người được phát ba thẻ: **query** — "tôi đang cần gì?", **key** — "tôi có gì để cung cấp?", **value** — "nội dung tôi sẽ đóng góp". Mỗi người chấm độ khớp query của mình với key của mọi người, rồi lấy trung bình trọng số các value. Kết quả: người đang bàn từ "nó" trong câu có thể trực tiếp "nhìn" danh từ ở đầu câu, không phải chờ thông tin truyền qua hàng chục trạm.

Ẩn dụ khớp ở cơ chế **truy xuất theo nội dung**: attention không phải cửa sổ trượt cứng, mà là phép tìm mềm theo độ tương đồng. Nó lệch ở hai chỗ: con người có ý định giao tiếp và mô hình thế giới, còn attention chỉ là phép nhân ma trận đã học; và trong phòng họp mọi người nói chuyện liên tục hai chiều, còn causal mask của decoder chỉ cho "người sau nhìn người trước". Vì vậy **có attention không đồng nghĩa có hiểu biết hay ý thức**.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Câu hỏi kiểm |
|---|---|---|
| **Lý thuyết nền** | Xấp xỉ hàm bằng mạng nơ-ron, tối ưu gradient; biểu diễn ngữ cảnh bằng tương quan giữa các vị trí | "Hàm này học tương quan gì, giới hạn biểu diễn ở đâu?" |
| **Cơ chế** | Q/K/V, softmax trên điểm chú ý, multi-head, residual + LayerNorm, FFN, positional encoding, causal mask | "Token nào được nhìn token nào, chi phí tính ra sao?" |
| **Huấn luyện & suy luận** | Song song khi train; khi sinh vẫn tuần tự từng token, dùng KV cache để không tính lại quá khứ | "Chi phí theo độ dài chuỗi, bộ nhớ cache, độ trễ token đầu/tiếp theo?" |
| **Hệ thống thực** | Encoder (hiểu), encoder–decoder (dịch/tóm tắt), decoder-only (sinh); nền của LLM, mô hình thị giác, mô hình đa phương thức | "Cần kiến trúc nào cho tác vụ, dữ liệu và ngân sách nào?" |
| **Trong vault này** | Broader: [[Mô hình ngôn ngữ lớn]]; related: [[Embedding]], [[Sinh học thần kinh]] | Xem [[MOC - AI và Bản thể học]], [[RAG]], [[Tìm kiếm vector]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, số liệu đơn giản hoá để nhìn thấy cơ chế, không phải trọng số thật.)* Xét câu: **"Con mèo ngồi trên thảm."**

1. **Từ query đến key.** Ở vị trí token `ngồi`, query được học để tìm chủ thể và nơi chốn. Giả sử điểm khớp (trước softmax) với các key là: `mèo = 4`, `thảm = 3`, `con = 0`, `trên = 1`.
2. **Softmax thành trọng số.** Các điểm này được chuẩn hoá thành trọng số dương cộng lại bằng 1; token có điểm cao chiếm phần lớn. Trực giác: biểu diễn của `ngồi` sẽ lấy nhiều thông tin từ `mèo` (ai ngồi?) và `thảm` (ngồi đâu?), ít từ `con`.
3. **Tổng trọng số value.** Vector mới của `ngồi` là tổng các value nhân trọng số, sau đó đi qua FFN và residual. Nhờ nhiều head, một head có thể chú ý quan hệ chủ–vị, head khác chú ý quan hệ vị trí.
4. **Causal mask khi sinh.** Nếu mô hình đang sinh token sau `ngồi`, các token tương lai (`thảm` nếu chưa sinh) bị che, không được vào attention. Đây là điểm khác giữa encoder "nhìn hai chiều" và decoder "chỉ nhìn quá khứ".
5. **Chi phí.** Với chuỗi dài *n*, mỗi token chấm điểm với *n* token nên chi phí attention tăng theo *n²*. Đó là lý do các biến thể sparse/linear attention ra đời và vì sao "cửa sổ dài hơn" không miễn phí.

## Giải trừu tượng: từ attention xuống phép nhân ma trận

Các khái niệm "chú ý", "hiểu ngữ cảnh" ở trên cuối cùng chỉ là **tensor và bốn phép toán**: chiếu tuyến tính, nhân ma trận, softmax, hàm phi tuyến. Xét một chuỗi `n` token, mỗi token một hàng của ma trận `X ∈ ℝ^{n×d_model}` (mỗi hàng là [[Embedding]] của token).

**Bước 1 — Chiếu tuyến tính.** Ba ma trận trọng số học được tạo query/key/value:

```
Q = X·W_Q        K = X·W_K        V = X·W_V
```

với `W_Q, W_K ∈ ℝ^{d_model×d_k}`, `W_V ∈ ℝ^{d_model×d_v}`. Không có phi tuyến ở đây: mỗi hàng `q_i` chỉ là tổ hợp tuyến tính các chiều của embedding token *i*.

**Bước 2 — Điểm tương đồng.** Ma trận điểm `S = Q·Kᵀ ∈ ℝ^{n×n}`, từng phần tử là tích vô hướng:

```
S_ij = q_i · k_j = Σ_{l=1..d_k} q_{i,l} · k_{j,l}
```

Chia cho `√d_k` vì nếu các chiều của q, k độc lập có phương sai ~1 thì `Var(q·k) ≈ d_k`; không chia thì điểm càng lớn theo chiều, softmax càng bão hoà và gradient tiêu biến.

**Bước 3 — Softmax theo hàng.** `A_ij = exp(S_ij/√d_k) / Σ_t exp(S_it/√d_k)`. Đây là cách biến điểm thành **phân phối xác suất trên các vị trí**: mọi `A_ij ≥ 0` và mỗi hàng cộng lại bằng 1. Causal mask chỉ là đặt `S_ij = −∞` khi `j > i`, nên sau softmax các vị trí tương lai có trọng số đúng bằng 0.

**Bước 4 — Trộn value.** `Z = A·V ∈ ℝ^{n×d_v}`, tức `Z_i = Σ_j A_ij · v_j`: biểu diễn mới của token *i* là trung bình có trọng số các value. Toàn bộ "attention" là hai phép nhân ma trận `QKᵀ` và `AV`, kẹp một softmax.

**Bước 5 — Multi-head và các khối còn lại.** Mỗi head *h* dùng bộ `W_Q^h, W_K^h, W_V^h` riêng, rồi `MultiHead = Concat(head_1, …, head_H)·W_O`. FFN là `max(0, xW_1 + b_1)·W_2 + b_2` áp dụng độc lập từng vị trí; residual cộng đầu vào lại; LayerNorm chuẩn hoá theo chiều đặc trưng `(x − μ)/√(σ² + ε) · γ + β`. Positional encoding dạng sin/cos là `PE(pos, 2i) = sin(pos / 10000^{2i/d})`, `PE(pos, 2i+1) = cos(...)`; các biến thể mới dùng vị trí học được hoặc xoay (RoPE).

**Bước 6 — Ví dụ số tối thiểu.** Cho `d_k = 2`, `q = (1, 0)`, hai key `k_1 = (1, 0)`, `k_2 = (0, 1)`. Điểm thô: `q·k_1 = 1`, `q·k_2 = 0`. Chia `√2`: `0.707` và `0`. Softmax: `exp(0.707) ≈ 2.028`, `exp(0) = 1`, tổng `3.028`, nên `A ≈ (0.670, 0.330)`. Kết quả `Z = 0.670·v_1 + 0.330·v_2`. Mọi "token này chú ý token kia" đều quy về phép tính như vậy, chỉ với số chiều và số head lớn hơn.

**Bước 7 — Chi phí ở tầng số học.** `QKᵀ` tốn `O(n²·d_k)`, `AV` tốn `O(n²·d_v)` — đây là nguồn gốc *O(n²)*, không phải do softmax. FFN tốn `O(n·d_model·d_ff)`. Khi sinh từng token, **KV cache** lưu `K, V` của quá khứ: token mới chỉ cần một hàng `q` mới và một phép nhân với ma trận K/V đã cache, thay vì tính lại toàn bộ `X·W_K`, `X·W_V` cho mọi token. Như vậy từ tầng "kiến trúc" xuống tầng "phép toán", các tuyên bố như *song song khi train*, *O(n²)*, *cache khi sinh* đều là hệ quả trực tiếp của hình dạng ma trận.

## So sánh & phân biệt

| Tiêu chí | **Transformer** | RNN/LSTM | CNN 1D | State-space model |
|---|---|---|---|---|
| Duyệt chuỗi | Song song toàn bộ khi train | Tuần tự từng bước | Song song theo cửa sổ | Tuần tự hoặc song song tuỳ dạng |
| Quan hệ xa | Trực tiếp qua attention | Suy giảm qua nhiều bước | Giới hạn bởi kernel/tầng chồng | Qua trạng thái nén |
| Chi phí theo độ dài | Attention thường *O(n²)* | *O(n)* nhưng khó song song | *O(n)* | Thường gần tuyến tính |
| Sinh token | Cần KV cache | Trạng thái ẩn | Cần padding/mask phù hợp | Trạng thái tuần hoàn |
| Điểm mạnh | Biểu diễn ngữ cảnh giàu, dễ mở rộng quy mô | Gọn, trực giác thời gian | Tốt cho đặc trưng cục bộ | Hiệu quả chuỗi rất dài |

Transformer cũng khác [[Embedding]]: embedding là **biểu diễn vector** của đối tượng, còn Transformer là **kiến trúc tính toán** có thể dùng embedding làm đầu vào và sản ra biểu diễn ngữ cảnh. Nó khác LLM ở chỗ: LLM là hệ thống mô hình đã huấn luyện và đóng gói; Transformer là kiến trúc nền, không phải toàn bộ sản phẩm.

## Ứng dụng trong vault & thực tế

- **Nền của LLM:** [[Mô hình ngôn ngữ lớn]] dùng chuỗi khối Transformer; [[Prompt-Engineering]] và [[RAG]] điều khiển *ngữ cảnh đi vào* kiến trúc này chứ không sửa trọng số.
- **Truy hồi:** [[Embedding]] học từ các mô hình Transformer, sau đó được [[Tìm kiếm vector]] lập chỉ mục; chất lượng embedding ảnh hưởng trực tiếp tới chất lượng bằng chứng của RAG.
- **Agent:** [[AI-Agent]] gọi LLM trong [[Vòng lặp Perceive–Decide–Act]]; hiểu causal mask và KV cache giúp giải thích vì sao mỗi bước sinh vẫn tuần tự và tốn độ trễ.
- **Nhìn phê phán:** [[AI Hallucination]] không được giải quyết chỉ bằng "attention tốt hơn"; [[Đồ thị tri thức]], [[Ontology (tin học)]] và guardrail là tầng bổ sung ngoài kiến trúc.
- **Trong vault:** xem [[MOC - AI và Bản thể học]]; [[GraphRAG Zero]] minh hoạ hướng dùng đồ thị dựa trên embedding để cấp ngữ cảnh thay vì chỉ tăng độ dài chuỗi.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Attention là lời giải thích."** Trọng số chú ý cao không chứng minh token đó là nguyên nhân quyết định; attention là cơ chế trộn thông tin, không phải biên bản suy luận.
- **"Transformer xử lý song song nên sinh chữ cũng song song."** Huấn luyện song song, nhưng sinh vẫn từng token một; KV cache chỉ giảm tính lại, không bỏ tuần tự.
- **"Positional encoding khiến mô hình hiểu thứ tự như người."** Nó chỉ cấp tín hiệu vị trí; mô hình vẫn học thứ tự qua dữ liệu, và attention bản thân nó là phép toán trên tập hợp.
- **"Cửa sổ càng dài càng tốt."** Chi phí attention tăng nhanh, nhiễu và chi phí suy luận tăng; cần chọn lọc bằng chứng, không chỉ nhồi thêm token.
- **"Nhiều head là nhiều cách giải thích rõ ràng."** Head là không gian con tính toán; gán nhãn ngữ nghĩa cho từng head thường chỉ là diễn giải hậu nghiệm.

Câu hỏi tự kiểm: (1) Trong mô hình sinh, token hiện tại được nhìn những token nào và vì sao? (2) Chi phí attention thay đổi thế nào khi tăng gấp đôi độ dài chuỗi? (3) Nếu cần giải thích quyết định của mô hình, attention weight có đủ không, cần thêm phép kiểm nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Mô hình ngôn ngữ lớn]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Mô hình ngôn ngữ lớn]], [[Embedding]], [[Sinh học thần kinh]]

## Liên kết trong vault

- [[Mô hình ngôn ngữ lớn]]
- [[Embedding]]
- [[RAG]]
- [[Tìm kiếm vector]]
- [[Prompt-Engineering]]
- [[AI-Agent]]
- [[AI Hallucination]]
- [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
- [[MOC - AI và Bản thể học]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture)>
- **Liên kết trong vault:** [[Mô hình ngôn ngữ lớn]]
- **Liên kết trong vault:** [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
