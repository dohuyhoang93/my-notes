---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222120002"
name: "Thang trùu tính Hayakawa"
skos:prefLabel: "Thang trùu tính Hayakawa"
skos:altLabel:
  - "Ladder of Abstraction"
  - "Abstraction ladder"
  - "Thang trừu tượng"
skos:definition: "Mô hình của S.I. Hayakawa (Language in Thought and Action) diễn tả cách mọi từ ngữ nằm ở các tầng trừu tượng khác nhau — từ cá thể cụ thể ở đáy ('Bessie') lên khái niệm ngày càng bao quát ở đỉnh ('cow' → 'livestock' → 'tài sản' → 'của cải'); mỗi bậc leo lên là loại bỏ chi tiết để tập trung vào đặc điểm bao quát hơn."
skos:inScheme: "Linguistics"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Abstraction]]"
  - "[[Problem Solving]]"
  - "[[Programming]]"
  - "[[Đồ thị khai báo và đồ thị đột sinh]]"
  - "[[Cầu Kandinsky-Cousot]]"
dateCreated: "2026-12-22T12:10:00+07:00"
dateModified: "2026-12-22T16:00:00+07:00"
inLanguage: "vi"
keywords:
  - hayakawa
  - ladder-of-abstraction
  - general-semantics
  - abstraction
tags:
  - hayakawa
  - ladder-of-abstraction
  - general-semantics
  - abstraction
source: "_source/problem_solving_abstract_001.txt"
creativeWorkStatus: "growing"
---

# Thang trùu tính Hayakawa

## Định nghĩa cốt lõi (Definition)

**Thang trùu tính (Ladder of Abstraction)** của S.I. Hayakawa diễn tả cách ngôn ngữ xếp các đối tượng vào các tầng trừu tượng khác nhau: ở **đáy** là quá trình vật lý cụ thể không ai cảm nhận trọn vẹn (Process Bessie — con bò thật với tế bào, sinh hóa); lên trên là trải nghiệm cảm nhận và **tên riêng** ("Bessie"); tiếp tục lên là **loài** ("cow" — bao gồm Bessie, Daisy, Rosie...); tiếp là **nhóm loài** ("livestock" — vật nuôi); rồi **tài sản** (asset); và ở đỉnh là **của cải/wealth** — một từ trừu tượng đến mức không trỏ vào bất kỳ vật thể nào cảm nhận được. Mỗi bậc leo lên là **bỏ chi tiết, giữ bao quát**; mỗi bậc bước xuống là **thêm chi tiết, mất bao quát**.

Khẩu quyết của Hayakawa về người giao tiếp giỏi: *"Operate on all levels of the abstraction ladder, moving quickly and gracefully and **in orderly fashion** from higher to lower, from lower to higher, with minds as lithe and deft and beautiful as monkeys in a tree."* — di chuyển nhanh, khéo léo **và có trật tự**; khỉ không rơi tự do từ ngọn xuống gốc, và không teleport trở lên.

## Trực giác & ẩn dụ

Thang này giống **ống kính camera zoom**: zoom ra hết — chỉ thấy "cái gì đó màu trắng di chuyển" (của cải); zoom vào vừa — thấy "một con bò" (cow); zoom sát — thấy "Bessie đang nhai cỏ, tai vẩy đuổi ruồi" (cá thể). Người nói giỏi biết **khi nào zoom ra để cho khung cảnh** (nói "tài sản" để nối với vấn đề ngân hàng) và **khi nào zoom vào để cho chi tiết** (nói "Bessie ốm" để tạo cảm xúc). Ai đứng nguyên một khoảng zoom — nói mãi trừu tượng hoặc mãi chi tiết — đều làm người nghe mệt.

## Giải trừu tượng: mỗi bậc là một phép toán tập hợp

Leo lên thang = **mở rộng tập hợp** (bỏ điều kiện thành viên):

```
 Process Bessie  ⊃  Bessie (cá thể)  ⊃  cow (loài)  ⊃  livestock  ⊃  wealth
 {mọi quá trình sinh-hóa}   {Bessie,   {Bessie,     {bò, lợn,     {vật nuôi +
                             Daisy,...}  Daisy,...}    gà, ngựa...}   đất, máy móc...}
```

Mỗi bậc là một **tập hợp cấp cao hơn**: "cow" là tập chứa Bessie và mọi con bò khác; "livestock" là tập chứa mọi tập "cow", "pig"...; "wealth" là tập chứa cả livestock lẫn đất đai. **Đi xuống thang = thêm điều kiện thành viên** (từ "animal" xuống "cow" là thêm điều kiện "loài bò + sống trên cạn +..." — đó là cách thú y chọn đúng chuyên gia: từ "Bessie ốm" trừu tượng hóa lên "animal ốm" → biết gọi "animal doctor"). Đỉnh thang ("wealth") trừu tượng đến mức **không vẽ được** — chỉ tồn tại như khái niệm; đây chính là chỗ Hayakawa cảnh báo: ở đỉnh, từ "không chỉ vào gì cả".

## Ví dụ dẫn chứng (worked example)

**Ở quán rượu (từ phần 2 chuỗi Problem Solving):** nông dân nói *"một số bạch cầu đã xâm nhập tuyến vú và ông Johnson có thể lấy mất trang trại"* — leo từ "máu nhiễm trùng" (tầng thấp kỹ thuật) lên "mất trang trại" (tầng cao) mà **không qua các bậc trung gian** ("con bò Bessie bị ốm" → "mất con bò sữa" → "mất thu nhập" → "mất tài sản") → người nghe completely lạc. Sửa: đi theo trật tự — "thời thế khó khăn" (cao) → "ngân hàng siết tài sản" (cao) → "Bessie — con bò yêu thích — bị ốm" (xuống thấp tạo cảm xúc) → "tiền thú y không rẻ" (lên lại) → người nghe theo được cả chuyến tàu lượn.

**Trong lập trình (chuỗi Problem Solving):** cùng nguyên tắc áp vào đặt tên — `fireShot`, `moveShots` ở tầng mặt nước (người dùng hiểu); `sqrt`, `pow` ở đáy (platform); người đọc code cần được dẫn dắt giữa các tầng "in orderly fashion" thay vì bị ném từ "leukocytes" xuống "Bessie" không báo trước.

## So sánh & phân biệt

| Tiêu chí | **Leo thang có trật tự** | Đứng nguyên một tầng (Dead Level Abstracting) | Nhảy loạn không trật tự |
|---|---|---|---|
| Hiệu quả giao tiếp | Người nghe theo được, cảm xúc + khung cảnh đều có | "Cấp thấp frustrate vì không chỉ dẫn; cấp cao frustrate vì không nói rõ nói về gì" (Wendell Johnson) | Người nghe hỏi liên tục, mất thông điệp |
| Ví dụ | Nông dân ở quán rượu (bản sửa) | Báo cáo toàn số liệu không kết luận | Bản gốc ở quán rượu |
| Trong code | Tên hàm theo Problem Domain, đi xuống dần | Toàn magic number không tên | Trộn platform và vấn đề trong một hàm |

## Ứng dụng trong vault & thực tế

- **Chuỗi Problem Solving:** thang này là **công cụ nền** của cả 3 note [[Giải quyết vấn đề bằng sự trừu tượng]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]] — Problem Domain là đỉnh thang, Platform là đáy.
- **Kết nối [[Abstraction]]:** thang Hayakawa là phiên bản ngôn ngữ học của khái niệm trừu tượng hóa — cùng cơ chế "bỏ chi tiết, giữ bao quát".
- **Kết nối [[Problem Solving]]:** đi lên thang để tìm khái niệm chung ("animal") khi kẹt; đi xuống để triển khai.
- **Trong vault:** [[MOC - Nền tảng hình thức và Phân tích chương trình]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm trừu tượng với mơ hồ:** mỗi bậc thang phải **giữ đúng một đặc điểm bao quát** — "wealth" bao quát nhưng vẫn xác định; mơ hồ là nói không rõ ở BẤT KỲ tầng nào.
- **Nhảy bậc không báo trước:** người nghe/code đọc bị bỏ lại không dây dẫn — cần "in orderly fashion".
- **Đứng nguyên một tầng:** toàn trừu tượng (không hành động được) hoặc toàn chi tiết (không thấy bức tranh).
- **Quên rằng đỉnh thang không tồn tại vật lý:** "animal", "wealth" là khái niệm — dùng được để suy luận, không vẽ được.
- Câu hỏi tự kiểm: (1) Tôi đang đứng ở bậc nào và cần đi lên hay xuống? (2) Bậc trung gian nào bị bỏ qua khiến người nghe/code đọc bị ngắt? (3) Từ tôi dùng có còn trỏ vào gì cảm nhận được không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Abstraction]], [[Problem Solving]], [[Programming]]

## Liên kết trong vault

- [[Abstraction]]
- [[Problem Solving]]
- [[Programming]]
- [[Giải quyết vấn đề bằng sự trừu tượng]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/problem_solving_abstract_001.txt` và `_source/problem_solving_abstract_002.txt` (trích dẫn Hayakawa).
- **Liên kết trong vault:** [[Abstraction]] — khái niệm cha về trừu tượng; chuỗi Problem Solving — ứng dụng chính.
