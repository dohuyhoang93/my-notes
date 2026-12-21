---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:TechArticle"
identifier: "20261221000001"
name: "Giải quyết vấn đề bằng sự trừu tượng"
alternateName:
  - "Problem Solving with Abstraction"
genre: "Programming & Software Engineering"
about:
  - "Abstraction"
  - "Problem Solving"
  - "Programming"
isPartOf: []
mentions:
  - "[[Abstraction]]"
  - "[[Problem Solving]]"
  - "[[Programming]]"
dateCreated: "2026-12-21T00:00:00+07:00"
dateModified: "2026-12-22T09:00:00+07:00"
inLanguage: "vi"
keywords:
  - abstraction
  - problem-solving
  - hayakawa
  - programming
  - paul-elder
tags:
  - abstraction
  - problem-solving
  - hayakawa
  - programming
  - paul-elder
source: "problem_solving_abstract_001.txt"
creativeWorkStatus: "growing"
---

# Giải quyết vấn đề bằng sự trừu tượng

## 1. Tóm tắt nội dung tài liệu gốc

Tài liệu gốc là transcript video **"Problem Solving with Abstraction"** — phần thứ nhất trong chuỗi ba video về sự trừu tượng. Nội dung chính:

- **Bối cảnh:** Video trước đã giới thiệu từ "abstract", nghệ thuật trừu tượng, sự trừu tượng trong ngôn ngữ (thang trùu tính Hayakawa với con bò Bessie), và cách làm code dễ hiểu bằng cách trừu tượng hóa.
- **Bài toán thực hành:** Thêm tính năng "bắn asteroid" vào game: khi người dùng nhấn phím, tàu bắn một phát đạn; phát đạn bay lên; nếu trúng asteroid thì cả hai bị phá hủy; tàu bắn được liên tục.
- **Thang trùu tính Hayakawa:** Từ "Process Bessie" (con bò thật ở tầng thấp nhất), nông dân chỉ cảm nhận được một phiên bản đã lọc bớt chi tiết. Khi nói chuyện, ông leo thêm vài bậc lên từ "Bessie", rồi "cow", rồi "animal".
- **Ví dụ Bessie bị bệnh:** Nông dân nhận thấy Bessie có biểu hiện lạ trên tầng cảm nhận của ông; vợ chồng leo lên từ "Bessie" để nói chuyện; gọi bác sĩ thú y (vì "thú y" nghe như "animal doctor" — bác sĩ cho động vật); bác sĩ thú y dùng kinh nghiệm với các con bò khác để chuẩn đoán và điều trị ở tầng "process" mà bà hiểu được.
- **Bài học:** Không ai biết chính xác điều gì xảy ra trong Process Bessie, nhưng nhờ leo lên tầng trừu tượng cao hơn ("animal"), nông dân biết gọi ai giúp. Số tầng trừu tượng không cố định — có thể thêm tầng trên, dưới hoặc giữa.
- **Mô hình người lặn (Diver):** Mặt nước là Problem Domain (thế giới thực, nơi vấn đề tồn tại — cả người thường thấy được). Nước dưới mặt là Solution Domain (code, chỉ lập trình viên thấy). Đáy là Platform (ngôn ngữ, framework — tầng thấp nhất mà ta có thể tới).
- **Gần mặt nước, code dùng ngôn ngữ của thế giới thực:** `Asteroid`, `spaceship`, `isColliding` — người thường cũng hiểu. Lặn sâu hơn, `isColliding` trở thành phép tính khoảng cách (Pythagoras), rồi tới hàm sqrt/power của thư viện toán — nền tảng.
- **Quy trình thực hành:** (1) Viết kế hoạch trước, nhìn từ góc độ người dùng, phát hiện chi tiết bị sót (cần nhiều shot, không phải một). (2) Viết code ở tầng gần mặt nước với tên từ Problem Domain (`fireShot`, `moveShots`), thân hàm để "Not Implemented". (3) Tách phần kiểm tra va chạm thành hàm riêng. (4) Kẹt: không có hàm kiểm tra va chạm sẵn dùng → cần ý tưởng mới.
- **Khoảnh khắc đột phá:** Nếu Problem Domain là mặt nước và Solution Domain là nước, thì những gì phía trên mặt nước là gì? Có thể trừu tượng hóa **lên trên** mặt nước: từ "Bessie" lên "cow" rồi lên "animal" — ngay cả khi "animal" không tồn tại như một vật thể cụ thể. Shots, asteroids và spaceship đều là "cái bay trong không gian và có thể va chạm" — một khái niệm trừu tượng cao.
- **Kết quả:** Nhờ nhận ra shots giống asteroids (chỉ khác hướng bay và hình ảnh), có thể sao chép code của asteroids sang shots, chỉnh sửa nơi khác nhau: đổi `asteroid` thành `shot`, đổi dấu `+` thành `-` (đi ngược hướng), đổi logic khởi động lại thành xóa shot khi ra khỏi màn hình (`removeShot`).

---

## 1b. Minh họa trực quan

### Sơ đồ 1 — Thang trùu tính Hayakawa với Bessie

```
 TẦNG CAO
    ▲
    │   "animal" (động vật)      ← không tồn tại như vật thể cụ thể,
    │                              nhưng giúp gọi đúng "thú bác sĩ"
    │   "cow" (con bò)            ← khái niệm chung cho mọi con bò
    │   "Bessie" (từ ngữ)         ← tên riêng khi nói chuyện
    │   Bessie như nông dân       ← trải nghiệm đã lọc bớt chi tiết
    │   cảm nhận
    │   Process Bessie            ← con bò thật: tế bào, sinh hóa...
    ▼                              không ai cảm nhận trọn vẹn
 TẦNG THẤP
```

### Sơ đồ 2 — Mô hình người lặn (Diver)

```
 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ MẶT NƯỚC ~~~~~
   PROBLEM DOMAIN — thế giới thực, người thường cũng thấy
   Vấn đề: "tàu phải bắn được asteroid"
 ~~~~~~~~~~~~~~~~~~~~~~~~~~~┬~~~~~~~~~~~~~~~~~~~~~~~
                            │  (lặn xuống)
   SOLUTION DOMAIN — code   ▼
   ┌──────────────────────────────────────────────┐
   │ GẦN MẶT NƯỚC:                                │
   │   spaceship, asteroid, isColliding(),        │
   │   fireShot(), moveShots()                    │
   │        ▼                                     │
   │ CODE-LIKE:                                   │
   │   isColliding = khoảng cách 2 điểm           │
   │                < tổng kích thước             │
   │        ▼                                     │
   │   Pythagoras: sqrt(dx² + dy²)                │
   │        ▼                                     │
   │ ĐÁY — PLATFORM:                              │
   │   math.sqrt, math.pow (thư viện ngôn ngữ)    │
   └──────────────────────────────────────────────┘
```

### Sơ đồ 3 — Quy trình giải quyết vấn đề

```
 [Vấn đề trên mặt nước]  "tàu bắn asteroid"
          │
          ▼
 [Viết kế hoạch]  nhìn từ góc độ người dùng
          │       → phát hiện chi tiết sót: cần NHIỀU shot
          ▼
 [Viết code tầng cao]  fireShot(), moveShots()
          │             thân = "Not Implemented"
          ▼
 [BẮT TẮC]  cần kiểm tra va chạm shot↔asteroid
          │  nhưng chưa có hàm nào tương tự để copy
          ▼
 [Trừu tượng hóa LÊN TRÊN]  shots, asteroids, spaceship
          │                   đều "bay và va chạm"
          ▼
 [Copy code asteroid → shot]  chỉnh nơi khác biệt:
          │   • đổi tên asteroid → shot
          │   • đổi dấu + thành - (bay ngược)
          │   • đổi restart → removeShot
          ▼
 [Bơi lên kiểm tra]  shot xuất hiện, bay đúng, tự xóa ✓
```

### Mã minh họa — từ "Not Implemented" đến chạy được

```javascript
// Bước 1: viết ở tầng cao, thân hàm chưa triển khai
function fireShot() {
    console.warn("Not Implemented");
}

// Bước 2: copy logic createAsteroids, chỉnh khác biệt
function fireShot() {
    const shot = { x: spaceship.x, y: spaceship.y, w: 4, h: 4, s: -8 };
    shots.push(shot);               // danh sách riêng cho shots
}

function moveShots() {
    for (const shot of shots) {
        shot.y += shot.s;           // s âm → bay lên (ngược asteroid)
        if (shot.y < 0) {
            removeShot(shot);       // ra khỏi màn hình → biến mất,
        }                           // KHÔNG restart như asteroid
    }
}

function removeShot(shot) {
    const i = shots.indexOf(shot);
    if (i >= 0) shots.splice(i, 1);
}
```

---

## 2. Định nghĩa cốt lõi (Definition)

**Giải quyết vấn đề bằng sự trừu tượng** là kỹ năng di chuyển linh hoạt giữa các tầng trừu tượng khi lập trình: bắt đầu từ mô tả vấn đề trên mặt nước (Problem Domain), lặn xuống Solution Domain để viết code ở tầng cao trùng với ngôn ngữ vấn đề, rồi tiếp tục lặn sâu dần cho đến khi chạm nền tảng. Khi gặp bế tắc, hãy **trừu tượng hóa lên trên mặt nước** — tìm khái niệm chung cao hơn (như "animal" bao trùm "cow") — để mượn giải pháp từ một lĩnh vực sang lĩnh vực khác, hoặc sao chép code giữa các đối tượng có cùng bản chất trừu tượng.

---

## 3. Bóc tách theo 8 thành tố tư duy Paul–Elder

| Thành tố | Nội dung trong bài giảng |
|---|---|
| **1. Mục đích** | Dạy cách dùng sự trừu tượng để giải quyết vấn đề lập trình thực tế (khác với debugging — sửa lỗi trong code). |
| **2. Câu hỏi trọng tâm** | Làm sao dịch một mô tả vấn đề trừu tượng trên Problem Domain thành code chạy được trong Solution Domain? |
| **3. Thông tin** | Transcript video, thang trùu tính Hayakawa, ví dụ Bessie, mô hình người lặn, mã nguồn game asteroid trước và sau khi sửa. |
| **4. Khái niệm** | Abstraction, Ladder of Abstraction, Problem Domain, Solution Domain, Platform, Diver, Constructivist approach, va chạm (collision). |
| **5. Giả định** | (a) Vấn đề thực tế có thể mô tả bằng ngôn ngữ trừu tượng cao. (b) Lập trình viên có thể tách từng tầng để làm việc. (c) Các đối tượng cùng bản chất trừu tượng có thể dùng chung mã. |
| **6. Suy luận** | Shots và asteroids đều "bay và va chạm" → chúng thuộc cùng lớp trừu tượng → copy code asteroid sang shot là hợp lý. Nông dân trừu tượng hóa Bessie thành "animal" → biết gọi thú y. |
| **7. Góc nhìn** | Giảng viên lập trình kết hợp ngôn ngữ học (Hayakawa), nghệ thuật (constructivism) và thực hành code. Cũng có góc nhìn người mới học. |
| **8. Hàm ý** | Cách tiếp cận này giúp code dễ hiểu, dễ tái sử dụng, dễ cộng tác; nếu bỏ qua, người lập trình dễ giải sai vấn đề hoặc viết code khó bảo trì. |

---

## 4. Đánh giá theo 9 tiêu chí trí tuệ Paul–Elder

| Tiêu chí | Đánh giá |
|---|---|
| **1. Rõ ràng (Clarity)** | Rất cao. Dùng hình ảnh người lặn, thang Hayakawa và code cụ thể để minh họa; thuật ngữ được định nghĩa ngay khi xuất hiện. |
| **2. Chính xác (Accuracy)** | Chính xác về mặt khái niệm: phân biệt rõ problem solving với debugging; thừa nhận một số hàm chỉ dừng ở "Not Implemented". |
| **3. Tinh xác (Precision)** | Rất cao. Phân tích từng dòng code: thuộc tính `x`, `y`, `w`, `h`, `s` của shot; đổi dấu `+` thành `-`; đổi điều kiện `>` thành `<`. |
| **4. Liên quan (Relevance)** | Rất cao. Mọi ví dụ (Bessie, thú y, asteroid, shot) đều phục vụ trực tiếp việc giải thích sự trừu tượng. |
| **5. Sâu (Depth)** | Sâu. Đi từ khái niệm cao xuống phép toán nền tảng (Pythagoras, square root) và biến cục bộ trong vòng lặp. |
| **6. Rộng (Breadth)** | Rộng. Kết nối lập trình, ngôn ngữ học, nghệ thuật, và tâm lý học nhận thức. |
| **7. Mạch lạc (Logic)** | Mạch lạc. Chuỗi: vấn đề trên mặt nước → viết code tầng cao → kẹt → trừu tượng hóa lên trên → tìm điểm chung → copy code → kiểm tra. |
| **8. Quan trọng (Significance)** | Quan trọng. Trả lời câu hỏi thường gặp của lập trình viên: bắt đầu viết code từ đâu khi chỉ có mô tả trừu tượng? |
| **9. Công bằng (Fairness)** | Công bằng. Thừa nhận sai sót ("I forgot one small detail"), không ép người xem phải theo một cách duy nhất. |

---

## 5. Nhận xét về 8 phẩm chất trí tuệ Paul–Elder

| Phẩm chất | Biểu hiện |
|---|---|
| **1. Sự khiêm nhường trí tuệ** | Thừa nhận quên chi tiết về số lượng shot; thừa nhận hàm "Not Implemented" chưa hoàn chỉnh. |
| **2. Sự can đảm trí tuệ** | Dám để code chạy sai trong lúc trình bày (shot tạo ra thêm asteroid) và dám thừa nhận mình chưa biết đáp án. |
| **3. Sự đồng cảm trí tuệ** | Thiết kế nội dung cho người mới học: khuyên nghỉ giữa các chương, viết kế hoạch trước khi code, giải thích từ góc nhìn người ngoài nghề. |
| **4. Sự tự chủ trí tuệ** | Khuyến khích người học tự suy luận, tự viết kế hoạch, tự kiểm tra thay vì chép theo. |
| **5. Sự chính trực trí tuệ** | Áp dụng nguyên tắc trừu tượng cho chính bài giảng; không che giấu lỗi khi chạy thử. |
| **6. Sự kiên trì trí tuệ** | Không bỏ cuộc khi shot chưa chạy đúng; lặn sâu vào từng hàm để tìm nguyên nhân. |
| **7. Niềm tin vào lý trí** | Tin rằng nếu tìm được khái niệm trừu tượng chung, sẽ tìm được giải pháp; tin vào quy trình có hệ thống. |
| **8. Sự công bằng trí tuệ** | Thừa nhận có nhiều cách trừu tượng hóa (trên, dưới, giữa các tầng); cân nhắc góc nhìn người dùng trước khi viết code. |

---

## 6. Liên kết trong vault

- [[Abstraction]]
- [[Problem Solving]]
- [[Programming]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]]

## 7. Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## 8. Ghi nguồn

- **Nguồn gốc:** `problem_solving_abstract_001.txt` — transcript video "Problem Solving with Abstraction".
- **Liên kết trong vault:** [[Abstraction]], [[Problem Solving]], [[Programming]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]].
