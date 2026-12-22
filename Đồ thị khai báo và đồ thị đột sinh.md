---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:TechArticle"
identifier: "20261222143001"
name: "Đồ thị khai báo và đồ thị đột sinh"
alternateName:
  - "Vì sao CI/CD và SKOS không nhận ra liên hệ ngữ nghĩa"
  - "Declared graph vs emergent graph"
genre: "Data Analytics & Thinking Tools"
about:
  - "Đồ thị tri thức"
  - "Tư duy phản biện Paul-Elder"
  - "Động lực học hệ thống"
  - "Abstract interpretation"
isPartOf:
  - "[[MOC - Tư duy hệ thống và Công cụ tư duy]]"
mentions:
  - "[[Abstraction]]"
  - "[[Abstract interpretation]]"
  - "[[Thang trùu tính Hayakawa]]"
  - "[[Problem Solving]]"
  - "[[Hiện đại]]"
  - "[[Tìm kiếm vector]]"
  - "[[12 điểm đòn bẩy của Donella Meadows]]"
  - "[[Vòng phản hồi]]"
  - "[[Archetype hệ thống]]"
  - "[[Giới hạn nhận thức]]"
  - "[[Cầu Kandinsky-Cousot]]"
dateCreated: "2026-12-22T14:30:00+07:00"
dateModified: "2026-12-22T16:10:00+07:00"
inLanguage: "vi"
keywords:
  - declared-graph
  - emergent-graph
  - semantics
  - skos
  - ci-cd
  - system-dynamics
  - paul-elder
tags:
  - declared-graph
  - emergent-graph
  - semantics
  - skos
  - ci-cd
  - system-dynamics
  - paul-elder
creativeWorkStatus: "growing"
---

# Đồ thị khai báo và đồ thị đột sinh

## 1. Tóm tắt: hiện tượng cần giải thích

Ngày 2026-12-22, một câu hỏi đơn giản — *"trong vault còn note nào chứa "abstract", có nối được với Problem Solving không?"* — làm lộ ra một khoảng trống mà toàn bộ pipeline kiểm tra đã bỏ qua. Trước câu hỏi đó: `gate` **PASS**, audit **0 errors**, **0 wikilink gãy**, spellcheck **OK**. Nhưng mạng lưới ngữ nghĩa giữa `Abstraction`, `Thang trùu tính Hayakawa`, `Abstract interpretation`, `Hiện đại` (nghệ thuật trừu tượng) và `Problem Solving` **không tồn tại dưới dạng một cạnh nào** trong frontmatter.

Cùng một chuỗi ký tự "abstract" xuất hiện ở **bốn nghĩa khác nhau** trong cùng một vault. Và liên hệ thật nhất — giữa Kandinsky và Cousot — chạy qua **cấu trúc chung** (bỏ chi tiết để xấp xỉ hoặc diễn giải, sao cho tính chất cần giữ vẫn được giữ), chứ không qua từ ngữ chung.

Note này trả lời câu hỏi *vì sao*. Câu trả lời không phải "pipeline còn thiếu luật", mà là "pipeline đang bị yêu cầu làm một việc khác loại với việc nó được thiết kế để làm".

## 2. Định nghĩa cốt lõi (Definition)

**Đồ thị khai báo (declared graph)** là tập các cạnh tồn tại *vì có người viết chúng ra*: `skos:broader`, `skos:narrower`, `skos:related`, `mentions`, `about`, `hasPart`. Nó hữu hạn, đếm được, kiểm được bằng máy, có chủ sở hữu (owner phê duyệt theo `_system/policy/policy.yaml`).

**Đồ thị đột sinh (emergent graph)** là tập các quan hệ tồn tại *vì nội dung chia sẻ cấu trúc, cơ chế hoặc mục đích* — bất kể có ai viết chúng ra hay không. Nó vô hạn tiềm năng, không đếm được, không có chủ, và chỉ hiện ra khi có người (hoặc agent) đọc xuyên nhiều cụm rồi trừu tượng hóa.

**Luận đề:** CI/CD và SKOS/Schema.org là **bộ bảo trì đồ thị khai báo**, không phải **bộ phát hiện đồ thị đột sinh**. Nhầm hai thứ này là **lỗi phạm trù** (category error), không phải lỗi kỹ thuật — và không có lượng luật nào sửa được một lỗi phạm trù.

## 3. Trực giác & ẩn dụ

**Bản kiểm kê kho** và **bản đồ tri thức**. Bản kiểm kê nói: mỗi thùng có nhãn đúng, nằm đúng kệ, không thùng nào mồ côi. Nó không nói hai thùng nào chứa cùng một công thức. Muốn biết điều đó phải mở thùng ra nếm — và "nếm" không có trong quy trình kiểm kê.

**Danh bạ điện thoại**: đúng chính tả từng dòng, sắp xếp đúng thứ tự, không số nào trùng — nhưng không dòng nào nói ai là bạn của ai.

Chỗ ẩn dụ **lệch**: bản đồ sai thì sửa bằng cách đo đạc lại, và phép đo độc lập với người vẽ. Ở đây, "đo" chính là **diễn giải** — không có thiết bị đo nào độc lập với người đọc. Đó là lý do khoảng trống này không thể lấp bằng cách thêm cảm biến, thêm luật hay thêm trường frontmatter.

## 4. Các tầng trừu tượng

### Tầng 0 — Ký tự

Vấn đề tầng trên đặt ra: không được sai chính tả, không được có ký tự rác. Cơ chế: `codespell` so từng token với từ điển tiếng Anh + ignore-list; không có từ điển tiếng Việt nên phần tiếng Việt chỉ được bảo vệ bằng danh sách ngoại lệ. Đổi được: bắt lỗi gõ, bắt tên biến sai. Trả giá: **mọi từ đúng chính tả đều đi qua** — kể cả khi nó mang nghĩa hoàn toàn khác. "Abstract" viết đúng ở cả bốn nghĩa; codespell không có gì để báo.

### Tầng 1 — Cú pháp frontmatter

Vấn đề: frontmatter lai tạp thì máy không đọc được, Dataview trả kết quả sai. Cơ chế: parse YAML, kiểm `@type` hợp lệ, `identifier` duy nhất, `keywords == tags`, `dateModified` đúng ISO 8601. Đổi được: frontmatter nhất quán, truy vấn ổn định. Trả giá: một note có frontmatter hoàn hảo vẫn có thể **không liên hệ gì** với note nằm cạnh nó — vì cú pháp đúng không hàm ý nội dung đúng.

### Tầng 2 — Cấu trúc đồ thị

Vấn đề: đồ thị khai báo có thể mâu thuẫn (A nói B là cha, B không nhận A là con) hoặc có nút mồ côi. Cơ chế: duyệt cạnh, kiểm tính đóng — luật `A-08` (đối xứng `broader`/`narrower`), kiểm wikilink tồn tại, kiểm note thuộc ít nhất một MOC. Đổi được: đồ thị khai báo nhất quán **toàn cục**, không chỉ cục bộ từng file. Trả giá: **tính nhất quán được định nghĩa trên các cạnh đã có**. Cạnh không tồn tại thì không có gì để kiểm. Đây là điểm mù cấu trúc: audit chỉ có thể nói *"các cạnh bạn viết không mâu thuẫn"*, không thể nói *"bạn thiếu cạnh"*.

### Tầng 3 — Từ vựng có kiểm soát (SKOS)

Vấn đề: cùng một khái niệm bị gọi bằng nhiều tên, tìm kiếm thất bại. Cơ chế: `prefLabel` (một nhãn ưu tiên), `altLabel` (biến thể), `inScheme` (lĩnh vực), `broader/narrower` (phân cấp). Đổi được: chuẩn hóa **nhãn** — tìm theo tên, không trùng tên, phân cấp rõ. Trả giá: nhãn là **xấp xỉ một chiều** của khái niệm; nó không chứa điều kiện áp dụng. "Abstraction" (khái niệm nhận thức) và "trừu tượng" (tính từ trong "tranh trừu tượng") chia sẻ chuỗi ở tầng nhãn nhưng khác khái niệm ở tầng dùng. SKOS có `skos:scopeNote` để ghi chú phạm vi, nhưng đó là **văn bản tự do** — không kiểm được, không truy vấn được.

### Tầng 4 — Ngữ nghĩa nội tại

Vấn đề: tri thức thật nằm trong lập luận, ví dụ, cơ chế — không nằm trong nhãn. Cơ chế: văn xuôi có cấu trúc (định nghĩa → ẩn dụ → tầng → ví dụ → so sánh → sai lầm). Đổi được: chứa được tri thức mà không mất mát. Trả giá: **không truy vấn được** ngoài full-text. `grep` tìm được từ, không tìm được ý; đọc được một note, không thấy được mẫu xuyên hai mươi note.

### Tầng 5 — Ngữ nghĩa quan hệ (đột sinh)

Vấn đề: hai note có thể cùng hiện thực một mẫu mà không chia sẻ từ nào. Cơ chế: trừu tượng hóa **cả hai** về một mô tả chung rồi so sánh — ví dụ "chiếu từ không gian giàu xuống không gian thô, bảo toàn tính chất cần thiết". Đổi được: phát hiện cầu xuyên ngành (Kandinsky ↔ Cousot), thứ có giá trị tri thức cao nhất. Trả giá: cần một **mô tả chung** — mà mô tả chung ấy chính là một abstraction mới, do người tạo ra, **không suy ra được từ dữ liệu**.

### Tầng 6 — Mục đích và câu hỏi

Vấn đề: hai note có thể trả lời cùng một câu hỏi bằng hai ngôn ngữ khác nhau. Cơ chế: đọc, phát biểu lại câu hỏi mà note trả lời ("làm sao bỏ chi tiết mà không mất tính đúng?"), rồi so câu hỏi. Đổi được: nối được cả khi giao token bằng rỗng. Trả giá: hoàn toàn thủ công, không tất định, không tái lập — **đúng loại thứ mà CI/CD sinh ra để loại bỏ**. Đây là nghịch lý trung tâm: thứ có giá trị nhất lại là thứ khó tự động nhất.

**Kết luận tầng:** pipeline sống ở tầng 0–2, chạm tầng 3, và **không có kênh nào** xuống tầng 4–6. Theo ngôn ngữ của [[Thang trùu tính Hayakawa]], nó mắc chứng **dead-level abstracting** — làm việc vĩnh viễn ở một bậc, dù bậc đó rất chính xác.

## 5. Giải trừu tượng: vì sao mọi bộ dò từ vựng đều thất bại

**Định nghĩa hình thức.** Một bộ dò từ vựng là hàm `f(T_A, T_B) → [0,1]`, đơn điệu theo `|T_A ∩ T_B|` (tăng khi giao token tăng). Mọi thứ từ `grep`, TF-IDF, BM25 đến "related notes" của Obsidian đều thuộc họ này.

Ba cặp dữ liệu thật trong vault:

| Cặp | Giao token | Quan hệ ngữ nghĩa thật |
|---|---|---|
| `Hiện đại` ↔ `Giải quyết vấn đề bằng sự trừu tượng - phần 2` | "trừu tượng", "Picasso", "Jorn" | **Có** — cùng cơ chế: bỏ chi tiết để người đọc tự điền |
| `Cách ghi chú bằng Obsidian` ↔ `Abstraction` | "abstract" (tên mục/callout) | **Không** — chỉ trùng nhãn cú pháp |
| `Abstract interpretation` ↔ `Hiện đại` | ≈ ∅ | **Có** — cùng mẫu: chiếu bảo toàn tính chất |

Hai cặp đầu có `f` cao nhưng nhãn quan hệ **khác nhau**; cặp thứ ba có `f ≈ 0` nhưng nhãn quan hệ **giống** cặp đầu. Không tồn tại ngưỡng `θ` sao cho `f > θ ⇔ có quan hệ`. **Vậy `f` không thể là bộ dò ngữ nghĩa — không phải vì chưa tinh chỉnh đủ, mà vì nó đo sai đại lượng.** Đây là lập luận loại trừ (impossibility sketch), không phải định lý chặt, nhưng đủ để loại cả họ phương pháp.

**Số liệu.** `grep` cho `abstract(ion)?` và cho `trừu tượng` trên toàn vault đều chạm ngưỡng hiển thị (≥100 dòng khớp mỗi mẫu). Phân loại tay: **5 note** thuộc mạng Problem Solving, **~35 note** dùng "tầng trừu tượng" như **khuôn trình bày** (mục `## Các tầng trừu tượng: từ lý thuyết tới thực hành`), **4 nghĩa khác nhau** của từ, **9 MOC + dashboard** dùng `[!abstract]` như cú pháp callout. Precision của phép khớp chuỗi ở đây dưới 10% — nghĩa là 9/10 kết quả phải loại bằng tay.

**Vì sao embedding không cứu được.** Vector hóa giải được **đồng nghĩa** (hai cách nói một ý), nhưng: (a) một token đa nghĩa vẫn bị gộp về một vùng — "abstract" nghệ thuật và "abstract" toán nằm gần nhau vì cùng phân bố ngữ cảnh học thuật; (b) embedding đo **tương tự phân bố ngữ cảnh**, không đo **tương tự cấu trúc lập luận** — mà cầu Kandinsky ↔ Cousot chính là tương tự cấu trúc. Nó là một bộ dò **tốt hơn**, không phải một bộ dò **khác loại**.

## 6. Sơ đồ: hai vòng, một chỗ nối bị thiếu

```
 TRẠNG THÁI KHAI BÁO (hữu hạn, kiểm được)      TRẠNG THÁI NGỮ NGHĨA (vô hạn tiềm năng)
 ────────────────────────────────────────      ──────────────────────────────────────
 frontmatter YAML                               nội dung: cơ chế, lập luận, ví dụ
   │ parse                                      │ đọc xuyên cụm
   ▼                                            ▼
 đồ thị khai báo ──audit A-01..A-10──► lỗi      đồ thị đột sinh (chưa có cạnh nào)
   │                     │                       │
   │ 0 errors            │ sửa frontmatter       │ trừu tượng hóa mẫu chung
   ▼                     ▼                       ▼
 "vault sạch"      (vòng cân bằng B1)       đề xuất cạnh mới
                                                 │ owner duyệt (P-02)
                                                 ▼
                                           ghi vào frontmatter ──┐
                                                 ▲                │
                                                 └────────────────┘
                                           (vòng tăng cường R1 — chỉ chạy khi có người hỏi)
```

Vòng **B1** chạy tự động mỗi lần lưu file, độ trễ thấp, luôn thành công. Vòng **R1** chạy **chỉ khi có một câu hỏi của con người** — và đó là toàn bộ vấn đề: hệ có cơ chế tự sửa, không có cơ chế tự học.

## 7. Ví dụ dẫn chứng: bốn nghĩa của "abstract"

| Nghĩa | Note | Chia sẻ từ với mạng PS? | Liên hệ thật |
|---|---|---|---|
| Khái niệm nhận thức/lập trình | `Abstraction`, `Abstract interpretation` | Có | **Mạnh** |
| Trường phái nghệ thuật | `Hiện đại`, `Dòng chảy lịch sử nghệ thuật thế giới` | Có ("trừu tượng biểu cảm") | **Mạnh** — qua cơ chế, không qua từ |
| Tóm tắt học thuật | `Cách ghi chú bằng Obsidian` | Có | Yếu |
| Cú pháp callout | 9 MOC + dashboard | Có | Không |

Bốn dòng, cùng một chuỗi, bốn quan hệ khác nhau — và pipeline chỉ thấy **một chuỗi**.

## 8. So sánh & phân biệt

| Tiêu chí | Đồ thị khai báo | Đồ thị đột sinh |
|---|---|---|
| Nguồn gốc cạnh | Có người **viết** | Có người **nhận ra** |
| Kích thước | Hữu hạn, đếm được | Vô hạn tiềm năng |
| Ai sở hữu | Owner phê duyệt (P-02) | Không ai; chỉ có người phát hiện |
| Kiểm bằng máy | Được (A-01..A-10) | Không (chỉ đề xuất + duyệt) |
| Tất định | Có | Không |
| Tái lập | Có | Không (phụ thuộc người đọc, thời điểm, cụm đã đọc) |
| Công cụ | `vault_ops.py`, codespell, Dataview | Đọc, so sánh, trừu tượng hóa, tranh luận |
| Thất bại điển hình | Lệch đối xứng, link gãy, frontmatter lai | "0 errors nhưng vault ngừng học" |
| Chi phí | Rẻ, chạy mỗi lần lưu | Đắt, cần tập trung và bối cảnh rộng |

## 9. Ứng dụng trong vault & thực tế

Bốn hướng, xếp theo chi phí tăng dần:

1. **Khai báo bậc hai (`themes:` / `patterns:`).** Biến một phần quan hệ đột sinh thành khai báo được: `patterns: [safe-approximation, levels-of-abstraction]`. Đổi được: audit có thứ để kiểm — hai note cùng pattern thì *nên* có cạnh. Trả giá: phải duy trì một từ vựng pattern, tức là tạo thêm một tầng chuẩn hóa nữa, và tầng đó cũng sẽ lệch.
2. **Gate "đề xuất liên hệ" do LLM, owner duyệt.** Dùng đúng khả năng đa góc nhìn của LLM và đặt nó đúng chỗ: **sinh ứng viên**, không phải **phán quyết**. Đây là cùng cấu trúc với `Independent Review` trong SDD: tách người đề xuất khỏi người duyệt.
3. **Chỉ mục vector** ([[Tìm kiếm vector]]). Giảm chi phí tìm ứng viên theo nghĩa, chấp nhận rằng nó không bắt được tương tự cấu trúc.
4. **Nhịp bảo trì "rà soát xuyên cụm"** trong §13 của `AGENTS.md`. Thể chế hóa vòng R1 thay vì để nó phụ thuộc vào việc owner tình cờ đặt câu hỏi. Nhịp đều quan trọng hơn cường độ: nối 5 cạnh mỗi tuần tốt hơn nối 50 cạnh mỗi quý.

Trong ngành, đây chính là khoảng cách giữa **ontology engineering** (khai báo, có *ontological commitment*) và **semantic search** (xác suất, không cam kết). Không hệ nào thay được hệ kia; hệ tốt là hệ **biết mình đang ở đâu**.

## 10. Bóc tách theo 8 thành tố tư duy Paul–Elder

Coi pipeline như một chủ thể lập luận:

| Thành tố | Nội dung |
|---|---|
| **Mục đích** | Giữ đồ thị khai báo nhất quán để tri thức còn truy được. Hẹp hơn mục đích của vault: *hiểu và tái dùng* tri thức. |
| **Câu hỏi trọng tâm** | "Frontmatter này có hợp lệ và nhất quán không?" — không phải "hai note này có liên hệ không?" |
| **Thông tin** | Dữ liệu cú pháp: token, YAML, cạnh đã khai báo. Thiếu hẳn dữ liệu ngữ nghĩa: note trả lời câu hỏi nào, dùng cơ chế gì. |
| **Khái niệm** | "Liên hệ = cạnh được khai báo"; "nhãn = khái niệm". Cả hai là **quy ước**, không phải sự thật. |
| **Giả định** | (a) Không khai báo ⇒ không liên hệ. (b) Chia sẻ từ ⇒ chia sẻ nghĩa. Case "abstract" bác bỏ cả hai. |
| **Suy luận** | Cơ học: đối xứng, membership, tồn tại file. Không có suy luận dạng "A và B cùng hiện thực mẫu P". |
| **Góc nhìn** | POV người kiểm dữ liệu. Thiếu POV người đọc ("note này giúp tôi nghĩ gì?") và POV người dạy ("hai note này dạy cùng một bài?"). |
| **Hàm ý** | Nếu tin "0 errors = đủ": vault ngừng học, và sự ngừng học **không phát ra tín hiệu nào**. Nếu biết giới hạn: cần vòng R1 có chủ. |

## 11. Đánh giá theo 9 tiêu chuẩn trí tuệ Paul–Elder

| Chuẩn | Điểm | Lý do |
|---|---|---|
| Rõ ràng | Đạt (tầng ký hiệu) | Thông báo lỗi chính xác đến file và dòng |
| Chính xác | Đạt | "0 broken link" là sự thật tuyệt đối trong miền của nó |
| Chính xác cao (precision) | Đạt quá mức | Chính xác ở tầng thấp, nơi câu hỏi không nằm |
| Liên quan | Không đánh giá được | Không có khái niệm "liên quan" trong mô hình |
| Độ sâu | Proxy | `Q-01` đếm số từ; số từ không đo chất lập luận |
| Độ rộng | Không | Mỗi luật nhìn một file; không nhìn xuyên cụm |
| Logic | Đạt cục bộ | Suy luận đúng trong phạm vi tiền đề |
| Ý nghĩa (significance) | Không | Không phân biệt cạnh quan trọng với cạnh hình thức |
| Công bằng | Không | Không cân nhắc nhiều nghĩa của cùng một từ |

## 12. Nhận xét về 8 phẩm chất trí tuệ Paul–Elder

| Phẩm chất | Có? | Ghi chú |
|---|---|---|
| Khiêm nhường trí tuệ | ✗ | Không có khái niệm "điều tôi không đo" |
| Tự chủ | ✗ | Chạy theo luật, không tự đặt lại câu hỏi |
| Chính trực | ✓ | Không tuyên bố quá phạm vi — "0 errors" đúng nghĩa đen |
| Can đảm | ✗ | Không chất vấn bộ tiêu chuẩn của chính nó |
| Kiên trì | ✓ | Chạy lặp, không bỏ qua file |
| Tin vào lý trí | ✓ | Luật minh bạch, tái lập được |
| Đồng cảm trí tuệ | ✗ | Một góc nhìn duy nhất |
| Công bằng | ✗ | Không đại diện cho nghĩa bị bỏ |

**3/8** — và ba cái đạt đều là phẩm chất của **người thực thi luật**, không phải của **người đặt vấn đề**. Đó là chẩn đoán chính xác nhất: pipeline là một **công cụ liêm chính**, không phải một **người tư duy**.

## 13. Góc nhìn System Dynamics

**Tồn lượng và dòng.** Stock duy nhất được mô hình hóa là "số cạnh đã khai báo". Dòng vào: người viết. Dòng ra: gần như không (chỉ sửa). Không có stock nào cho "mẫu đã nhận ra" — nên không có gì để tích lũy năng lực phát hiện.

**Vòng cân bằng B1 (có).** Khoảng cách giữa frontmatter và luật → sửa → khoảng cách giảm. Chạy nhanh, độ trễ thấp, luôn thành công — đây là lý do "0 errors" ổn định.

**Vòng tăng cường R1 (không có).** Đọc → nhận mẫu → khai báo cạnh → đồ thị giàu → đọc dễ hơn → đọc nhiều hơn. Thiếu R1, hệ chỉ có thể **giữ** chất lượng, không thể **tăng** chất lượng. Mọi lần tăng đều đến từ ngoài hệ: một câu hỏi của owner.

**Archetype "Shifting the Burden".** Triệu chứng "vault trông không ổn" được chữa bằng audit — giải pháp triệu chứng, nhanh, đo được — thay vì vòng diễn giải: giải pháp nền, chậm, không đo được. Hệ quả kinh điển: **năng lực nền teo dần vì không được dùng**. Càng nhiều luật, càng ít thời gian đọc, càng ít phát hiện ngữ nghĩa, càng cần luật hơn.

**Archetype "Fixes that Fail".** Thêm luật → chi phí tuân thủ tăng → thời gian đọc giảm → chất lượng ngữ nghĩa giảm → thêm luật. Độ trễ giữa "thêm luật" và "giảm chất lượng" đủ dài để không ai thấy quan hệ nhân quả.

**Độ trễ.** Mẫu "abstract" tồn tại từ khi các note được viết (nhiều tuần), chỉ được nhận ra khi có câu hỏi. Trễ dài ⇒ khi phát hiện thì chi phí nối lại cao (phải đọc lại 5 note) ⇒ dễ dao động: nối ồ ạt một lần rồi bỏ, thay vì nhịp đều.

**Lý luận bị giới hạn (bounded rationality).** Mỗi phiên chỉ thấy một cụm; quyết định cục bộ tối ưu (viết note đúng chuẩn) nhưng toàn cục kém (không nối). Không phải thiếu năng lực — thiếu **tầm nhìn đồng thời nhiều cụm**.

**Đa dạng cần thiết (Ashby).** Bộ điều khiển phải có đa dạng ≥ hệ bị điều khiển. Pipeline có vài chục luật; không gian nghĩa là vô hạn ⇒ thiếu đa dạng là **tất yếu**, không phải sơ suất. Hệ quả: không thể bù bằng thêm luật; phải bù bằng **một bộ điều khiển khác loại** (người + agent đọc hiểu) chạy song song.

**Điểm đòn bẩy.** Theo [[12 điểm đòn bẩy của Donella Meadows]], pipeline can thiệp ở tầng 12–10 (tham số, buffer, cấu trúc thông tin). Khoảng trống nằm ở tầng 6 (luồng thông tin: pipeline không đọc nghĩa), tầng 5 (luật), tầng 3 (mục tiêu: giữ sạch vs hiểu sâu), tầng 2 (mô hình tư duy: "liên hệ là cái được khai báo"). Sửa ở tầng 10 sẽ không bao giờ chạm tầng 2.

## 14. Sai lầm thường gặp & câu hỏi tự kiểm

- **"0 errors ⇒ vault đầy đủ."** Đây là khái quát hóa vượt phạm vi mô hình — đúng loại lỗi mà [[Abstract interpretation]] gọi là **unsound**: mở rộng kết luận ra ngoài miền đã chứng minh.
- **Thêm luật để bắt lỗi ngữ nghĩa.** Luật chỉ kiểm được cái **đã** khai báo; lỗi ngữ nghĩa là cái **chưa** khai báo. Thêm luật chỉ tăng chi phí tuân thủ.
- **Tin keyword search/embedding là giải pháp.** Chúng giảm chi phí tìm ứng viên, không thay được bước phán quyết.
- **Nối ồ ạt sau khi phát hiện.** Không có nhịp thì lần sau lại phát hiện muộn hơn, và chi phí mỗi lần lại cao hơn.
- **Câu hỏi tự kiểm:** (1) Câu hỏi tôi đang trả lời có nằm trong miền mô hình không? (2) Cạnh này tồn tại vì có người **viết**, hay vì có người **nhận ra**? (3) Nếu mai có người hỏi câu tương tự, hệ có tự trả lời được không — hay lại phải có người?

## 15. Liên kết trong vault

- [[Abstraction]] — case gốc: khái niệm được dùng ở bốn nghĩa mà nhãn không phân biệt
- [[Abstract interpretation]] — phiên bản hình thức hóa của "bỏ chi tiết an toàn"; cũng là nguồn của khái niệm **unsound**
- [[Thang trùu tính Hayakawa]] — dead-level abstracting: chẩn đoán chính xác cho pipeline
- [[Problem Solving]] — nơi cầu ngữ nghĩa được phát hiện bằng tay
- [[Hiện đại]] — nghệ thuật trừu tượng: cùng cơ chế, khác từ vựng
- [[Đồ thị tri thức]] — nơi đồ thị khai báo được dùng để suy luận
- [[Tư duy phản biện Paul-Elder]] — khung chấm điểm ở mục 10–12
- [[Động lực học hệ thống]], [[Vòng phản hồi]], [[Archetype hệ thống]] — khung ở mục 13
- [[12 điểm đòn bẩy của Donella Meadows]] — vì sao thêm luật là can thiệp tầng thấp
- [[Tìm kiếm vector]] — giải pháp một phần, không phải giải pháp loại trừ
- [[Giới hạn nhận thức]] — nền triết học của "không biết cái mình không đo"

## 16. Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## 17. Ghi nguồn

- **Chất liệu:** phiên làm việc 2026-12-22 — quét `grep` cho `abstract(ion)?` và `trừu tượng`, phân loại tay 4 nghĩa, rồi nối 4 cầu ngữ nghĩa vào đồ thị khai báo (commit `09606b8`).
- **Khung lý thuyết:** Paul & Elder — *Critical Thinking: Tools for Taking Charge of Your Learning and Your Life* (8 thành tố, 9 chuẩn, 8 phẩm chất); Donella Meadows — *Thinking in Systems* (tồn lượng/dòng, archetype, độ trễ) và *Leverage Points* (thang 12 tầng).
- **Kỹ thuật:** Cousot & Cousot (1977) — abstract interpretation (soundness, imprecision); SKOS Reference (W3C) — `prefLabel`/`altLabel`/`scopeNote`.
- **Nguồn trong vault:** `_system/scripts/vault_ops.py` (luật A-01..A-10, `Q-01`, `P-03`); `_system/policy/policy.yaml` (P-02 phê duyệt); `AGENTS.md` §3.5, §11, §13.
