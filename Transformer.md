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
dateModified: "2026-12-19T09:00:00+07:00"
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

Mỗi tầng dưới đây trả lời một câu hỏi khác nhau: vì sao cần kiến trúc mới, nó tính gì, tính bằng cách nào, trả giá ra sao, và dùng nó vào việc gì. Không nhảy thẳng từ "attention" tới "LLM thông minh" được — giữa hai đầu đó là cả một chuỗi quyết định kỹ thuật.

### Tầng 1 — Bài toán: làm sao nén được ngữ cảnh mà không mất thông tin

Trước Transformer, cách chủ đạo là mô hình hồi quy: `h_t = f(h_{t−1}, x_t)`, tức toàn bộ lịch sử phải bị nén vào một vector trạng thái `h_t`. Hai vấn đề cấu trúc nảy sinh. Thứ nhất, thông tin ở xa bị pha loãng khi đi qua nhiều bước — đây là lý do câu dài khó giữ được quan hệ phụ thuộc xa. Thứ hai, tính toán **bắt buộc tuần tự**: không thể tính `h_t` trước khi có `h_{t−1}`, nên không tận dụng được GPU vốn mạnh ở phép toán song song trên ma trận lớn.

Câu hỏi mà tầng này đặt ra là: *có cách nào để mỗi vị trí **truy cập trực tiếp** mọi vị trí khác, thay vì nhận thông tin qua chuỗi trạng thái trung gian?* Attention là câu trả lời. Nó đổi được hai thứ cùng lúc: đường đi của thông tin trở nên ngắn (một bước từ token này tới token kia), và toàn bộ chuỗi được tính **đồng thời** dưới dạng phép nhân ma trận. Giá phải trả cũng nằm ở đây: khi mọi vị trí được phép nhìn mọi vị trí, số cặp phải tính là `n²` — vấn đề chỉ bị đẩy từ "mất thông tin" sang "tốn tính toán".

### Tầng 2 — Biểu diễn đầu vào: từ token rời rạc tới không gian vector

Máy tính không "hiểu" chữ; mỗi token được ánh xạ sang một vector trong không gian `d_model` chiều (xem [[Embedding]]). Vì vector là học được, khoảng cách và hướng trong không gian này mang thông tin về cách token xuất hiện cùng nhau trong dữ liệu.

Trên nền đó, ba phép chiếu tạo ra query/key/value. Điểm đáng suy ngẫm là **vì sao cần ba vai trò thay vì một**. Nếu chỉ so trực tiếp hai embedding với nhau, độ tương đồng bị cố định bởi không gian gốc: mọi quan hệ đều phải được đo bằng một thước duy nhất. Ba ma trận `W_Q, W_K, W_V` cho phép mô hình học *ba cách nhìn khác nhau* trên cùng dữ liệu: query mã hoá "tôi cần tìm gì", key mã hoá "tôi có thể bị tìm thấy bằng đặc điểm gì", value mã hoá "nếu bị chọn thì tôi đóng góp nội dung gì". Đây là một **phép tra cứu mềm, khả vi phân**: từ điển thường ánh xạ một khoá tới một giá trị, còn attention ánh xạ một query tới *trung bình có trọng số* của nhiều giá trị.

Ví dụ nhỏ: với token `ngồi`, query có thể học hướng tìm chủ thể; với `mèo`, key tương ứng dễ bị các query kiểu "chủ thể" bắt trúng. Không ai lập trình hai hướng đó — chúng xuất hiện vì hàm mất mát tối ưu cho dự đoán token kế tiếp.

### Tầng 3 — Cơ chế attention: phép toán thật và các tính chất đại số

Ở tầng này phải trả lời chính xác attention *là gì dưới dạng toán học* (chi tiết công thức ở mục giải trừu tượng bên dưới). Ba tính chất quyết định hành vi của nó:

1. **Tổ hợp lồi.** Sau softmax, các trọng số `A_ij` không âm và cộng lại bằng 1, nên `Z_i = Σ_j A_ij v_j` là **tổ hợp lồi** của các value. Biểu diễn mới của một token nằm trong bao lồi của các value đầu vào — attention *trộn* thông tin, không tạo ra thông tin từ hư không. Muốn biến đổi mạnh hơn phải qua FFN ở tầng sau.
2. **Bất biến hoán vị.** Nếu xáo trộn thứ tự các token đầu vào mà giữ nguyên vector, kết quả attention cũng chỉ bị xáo trộn tương ứng: **bản thân attention không biết thứ tự**. Đây là lý do positional encoding/embedding là bắt buộc, không phải phụ kiện. Nó cũng giải thích vì sao causal mask quan trọng: muốn mô hình sinh theo thứ tự thời gian, phải chủ động cấm nhìn tương lai.
3. **Nhiều không gian con (multi-head).** Một bộ Q/K/V chỉ cho một kiểu tương quan. Chia thành `H` head là cho phép `H` phép chiếu khác nhau: một head có thể bắt quan hệ chủ–vị, head khác bắt quan hệ vị trí hay đồng tham chiếu. Sau đó các head được ghép và chiếu lại bằng `W_O`. Multi-head vì thế là cách **tăng số kiểu quan hệ được biểu diễn**, không phải đơn giản "nhân bản để mạnh hơn".

Cuối cùng, residual và LayerNorm giữ cho tín hiệu và gradient chảy được qua hàng chục/hàng trăm khối: `x + Sublayer(x)` tạo đường tắt để gradient không phải đi qua mọi phi tuyến, còn LayerNorm giữ phân phối đầu ra ổn định. Nếu bỏ chúng, việc xếp chồng nhiều khối — thứ làm nên sức mạnh của kiến trúc — sẽ trở nên khó huấn luyện.

### Tầng 4 — Chi phí: từ hình dạng ma trận tới giới hạn phần cứng

Đến đây, các tuyên bố "song song", "O(n²)", "KV cache" phải được chứng minh từ hình dạng ma trận chứ không nhẩm thuộc.

- **Khi huấn luyện:** `X ∈ ℝ^{n×d_model}` đi vào một lần, mọi phép chiếu và attention đều là phép nhân ma trận trên toàn chuỗi → GPU tận dụng tối đa. `QKᵀ` tốn `O(n²·d_k)` và `AV` tốn `O(n²·d_v)`: tăng gấp đôi độ dài chuỗi làm phần attention tốn gấp bốn.
- **Khi sinh:** token mới chỉ có một hàng `q` mới. Nếu không cache, mỗi bước phải tính lại `K, V` cho toàn bộ quá khứ — lãng phí. **KV cache** lưu `K, V` đã tính, nên mỗi bước chỉ cần nhân một hàng query với cache. Cái giá là **bộ nhớ**: cache lớn theo số token, số tầng, số head và kích thước `d_k, d_v`, nên chuỗi dài tốn cả tính toán lẫn dung lượng.
- **Hệ quả thực hành:** có hai loại độ trễ khác nhau — thời gian nạp ngữ cảnh ban đầu (prefill, chịu ảnh hưởng `n²`) và thời gian mỗi token tiếp theo (decode, chịu ảnh hưởng cache/băng thông bộ nhớ). Đánh giá "nhanh/chậm" mà không tách hai phần này là đánh giá sai.

Từ đây cũng thấy vì sao các hướng sparse/linear attention, state-space model hay sliding-window attention tồn tại: chúng là những cách **thay đổi hình dạng phép toán** để tránh `n²`, đánh đổi bằng giảm khả năng nhìn toàn cục hoặc giảm độ chính xác của việc truy xuất theo nội dung.

### Tầng 5 — Hệ thống: khi nào kiến trúc trở thành sản phẩm tri thức

Một khối Transformer đã huấn luyện chỉ là **hàm dự đoán token**. Nó trở thành hệ thống hữu ích khi được đặt trong kiến trúc lớn hơn, và mỗi lớp bổ sung giải quyết một giới hạn của tầng dưới:

- Ngữ cảnh dài tốn `n²` và bị giới hạn bộ nhớ → [[RAG]] chọn một tập nhỏ bằng chứng đưa vào prompt thay vì nhét toàn bộ kho tri thức.
- Trọng số cố định sau huấn luyện và có thể bịa → [[Tìm kiếm vector]] + [[Đồ thị tri thức]] cấp bằng chứng truy vết được; [[GraphRAG]] bổ sung cấu trúc liên kết giữa các đoạn.
- Mô hình chỉ sinh văn bản, không tác động ra ngoài → [[AI-Agent]] đặt nó trong [[Vòng lặp Perceive–Decide–Act]] với công cụ, bộ nhớ và điều kiện dừng; [[MCP (Model Context Protocol)]] chuẩn hoá cách nối công cụ.
- Quyết định rủi ro cao → [[Human-in-the-loop]] và guardrail, vì attention không phải cơ chế chứng minh hay phê duyệt.

Trong vault này, đường đọc tương ứng là: [[Mô hình ngôn ngữ lớn]] → **Transformer** → [[Embedding]] → [[RAG]]/[[Tìm kiếm vector]] → [[GraphRAG]] → [[MOC - AI và Bản thể học]]. Đi xuôi chiều đó là đi từ kiến trúc tới hệ thống tri thức; đi ngược lại là giải trừu tượng từ sản phẩm về phép toán.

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

## Bóc tách theo 8 thành tố Paul–Elder

**1. Mục đích (Purpose).** Transformer ra đời để giải quyết hai nút thắt của mô hình chuỗi: thông tin xa bị pha loãng khi đi qua trạng thái hồi quy, và tính toán tuần tự ngăn tận dụng phần cứng song song. Mục đích *không* phải "tạo trí thông minh" — đó là diễn giải sau này; mục đích kỹ thuật là **nén ngữ cảnh hiệu quả và tính được song song**.

**2. Câu hỏi trọng tâm (Question at issue).** "Làm sao mỗi vị trí trong chuỗi truy cập trực tiếp mọi vị trí khác, bằng một phép toán khả vi phân và song song được?" Mọi chi tiết — Q/K/V, softmax, multi-head, positional encoding — đều là bộ phận của câu trả lời cho câu hỏi này.

**3. Thông tin & bằng chứng (Information).** Phần **chắc chắn** là cơ chế toán học: `Q = X·W_Q`, `S = QKᵀ/√d_k`, softmax, tổ hợp lồi value, bất biến hoán vị nếu không có vị trí, chi phí `O(n²·d)` từ hình dạng ma trận. Phần **ít chắc hơn** là các diễn giải: "head này bắt quan hệ chủ–vị", "attention giải thích quyết định" — đây là quan sát có thể đúng từng trường hợp, không phải bảo đảm của kiến trúc. Ví dụ số trong note này là minh hoạ tự chế, không phải trọng số thật.

**4. Khái niệm nền tảng (Concepts).** Cần nắm riêng từng khái niệm trước khi ghép: *embedding* — ánh xạ token sang vector; *chiếu tuyến tính* — nhân ma trận, không phi tuyến; *softmax* — biến điểm thành phân phối; *tổ hợp lồi* — trung bình có trọng số; *bất biến hoán vị* — phép toán không phân biệt thứ tự; *causal mask* — cấm nhìn tương lai; *tối ưu gradient* — cách các trọng số được học từ hàm mất mát. Nếu một khái niệm trong số này còn mơ hồ, toàn bộ "attention" sẽ bị hiểu nhầm thành một cơ chế thần bí.

**5. Giả định ngầm (Assumptions).** Kiến trúc này đứng trên vài giả định không phải lúc nào cũng đúng: (a) tương quan theo cặp giữa các vị trí là đủ để biểu diễn ngữ cảnh hữu ích; (b) thông tin thứ tự có thể được thêm vào bằng mã hoá vị trí mà không làm hỏng biểu diễn; (c) hàm mất mát dự đoán token kế tiếp sẽ tạo ra biểu diễn hữu dụng cho nhiều tác vụ khác; (d) chi phí `n²` chấp nhận được trong giới hạn phần cứng. Nếu một giả định gãy — ví dụ tác vụ cần quan hệ cấu trúc chặt chẽ hơn là tương quan thống kê — cần cơ chế bổ sung như [[Đồ thị tri thức]] thay vì trông chờ kiến trúc tự giải quyết.

**6. Suy luận (Inferences).** Chuỗi đi từ cơ chế tới hệ quả: vì mọi cặp vị trí được tính → chi phí `n²` → cửa sổ ngữ cảnh đắt → cần chọn lọc bằng chứng thay vì nhét tất cả → [[RAG]] là giải pháp hệ thống hợp lý, không chỉ là trào lưu. Vì sinh là tuần tự → KV cache giúp không tính lại quá khứ → bộ nhớ trở thành nút thắt song song với FLOPs. Vì attention chỉ trộn value → muốn biến đổi phi tuyến mạnh phải có FFN → tham số và chi phí nằm cả ở FFN, không chỉ ở attention. Đây là những kết luận *rút ra được*, khác với việc lặp lại khẩu hiệu "Transformer mạnh".

**7. Góc nhìn (Point of view).** Góc nhìn chính của note này là **kỹ thuật–toán học**: kiến trúc được đánh giá bằng cơ chế, chi phí, giới hạn. Các góc nhìn khác cần giữ khoảng cách: góc nhìn nhận thức ("attention giống chú ý con người") chỉ là ẩn dụ hạn chế, vì [[Sinh học thần kinh]] của chú ý con người không phải phép nhân ma trận; góc nhìn sản phẩm ("LLM hiểu được") phải tách khỏi khả năng sinh văn bản trôi chảy; góc nhìn vận hành nhấn mạnh chi phí và độ trễ thay vì khả năng biểu diễn.

**8. Hàm ý & hệ quả (Implications).** Nên dùng Transformer khi cần biểu diễn ngữ cảnh giàu và có ngân sách tính toán tương xứng. Không nên mặc định nó là câu trả lời cho mọi bài toán: chuỗi cực dài cần cân nhắc biến thể sparse/linear hoặc state-space; tác vụ cần truy vết logic chặt cần thêm lớp tri thức/kiểm chứng; và nếu mục tiêu là *giải thích quyết định*, attention weight không phải bằng chứng đủ — cần phương pháp đánh giá riêng. Áp dụng sai điển hình: tăng cửa sổ ngữ cảnh thay vì cải thiện truy hồi, và kết luận về "hiểu" từ trọng số chú ý.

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
