---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:TechArticle"
identifier: "20261221000003"
name: "Giải quyết vấn đề bằng sự trừu tượng - phần 3"
alternateName:
  - "Problem Solving with Abstraction - part 3"
genre: "Programming & Software Engineering"
about:
  - "Abstraction"
  - "Problem Solving"
  - "Programming"
  - "Single Level of Abstraction"
isPartOf: []
mentions:
  - "[[Abstraction]]"
  - "[[Problem Solving]]"
  - "[[Programming]]"
  - "[[Giải quyết vấn đề bằng sự trừu tượng]]"
  - "[[Giải quyết vấn đề bằng sự trừu tượng - phần 2]]"
dateCreated: "2026-12-22T00:00:00+07:00"
dateModified: "2026-12-22T09:20:00+07:00"
inLanguage: "vi"
keywords:
  - abstraction
  - problem-solving
  - refactoring
  - programming
  - paul-elder
  - single-level-of-abstraction
tags:
  - abstraction
  - problem-solving
  - refactoring
  - programming
  - paul-elder
  - single-level-of-abstraction
source: "problem_solving_abstract_003.txt"
creativeWorkStatus: "growing"
---

# Giải quyết vấn đề bằng sự trừu tượng - phần 3

## 1. Tóm tắt nội dung tài liệu gốc

Tài liệu gốc là transcript video **"Problem Solving with Abstraction - part 3"** — phần cuối của chuỗi ba video. Nội dung chính:

- **Mục tiêu:** Kết hợp bài học phần 1 (dùng sự trừu tượng để giải quyết vấn đề) và phần 2 (Single Level of Abstraction) để cuối cùng hoàn thành tính năng "bắn asteroid".
- **Tái cấu trúc (refactoring):** Dùng công cụ "extract to function" của trình soạn thảo để tách từng phần của `tick()` thành các hàm mang tên Problem Domain: `calculateDelta`, `checkCollisions`, `displaySpaceship`, `displayAsteroids`, `displayScore`, `displayHealth`; di chuyển các hàm trừu tượng ra khỏi thân `tick()` để khỏi "che mắt".
- **Phát hiện bug nhờ SLA:** Sau khi dọn dẹp, `tick()` đọc như một câu chuyện người dùng hiểu được ("di chuyển tàu, rồi asteroid, rồi shots; kiểm tra va chạm; hiển thị..."). Chính lúc đó lộ ra sự thiếu sót: có `displayAsteroids` nhưng **thiếu `displayShots`** — nguyên nhân shots không hiện trên màn hình ở phần trước.
- **Triển khai `removeShot`:** Không có abstraction nào sẵn để copy. Giải pháp: nhận ra **remove là đối ngẫu của create** — `fireShot` làm hai việc (thêm hình ảnh lên màn hình + thêm đối tượng vào danh sách) qua `addShotToScreen` và `addShotToList`; vậy `removeShot` phải làm ngược lại qua `removeShotFromScreen` và `removeShotFromList`. Tách `fireShot` thành hai hàm con để làm rõ điều này.
- **Tìm lời giải ở tầng platform:** Khi chạm đáy, không cần phát minh lại — tìm kiếm trên mạng ("remove div" → phương thức `.remove()`; "JavaScript remove item from list" → `indexOf` + `splice` theo Stack Overflow).
- **Triết lý 90%:** Câu đùa "90% code đầu mất 90% thời gian, 10% còn lại mất thêm 90% nữa" — lập trình viên lạc quan vì khi đã biết lời giải, họ thấy cả đại dương; khi chưa biết, chỉ thấy mặt nước trừu tượng và quên mất đại dương chưa khám phá bên dưới. Giảng giả đối chiếu với ẩn dụ **sơn phòng**: công việc chuẩn bị (che kín cửa, panel) tốn thời gian và phiền, nhưng làm đúng thì việc sơn thật sự nhanh và dễ. Toàn bộ công việc trừu tượng hóa và áp dụng SLA chính là "công tác chuẩn bị".
- **Hoàn thành tính năng:** Trong `checkCollisions`, thêm vòng lặp qua danh sách shots bên trong vòng lặp asteroids; khi trúng thì gọi `removeShot` (đạn đã dùng) và `removeAsteroid` (asteroid bị phá hủy). `removeAsteroid` được tạo bằng cách copy `removeShot` và các hàm con, đổi `shot` thành `asteroid` (dùng multi-cursor của trình soạn thảo). Kết quả chạy ngay — "took like no time at all": công tác chuẩn bị đã trả lời.
- **Cẩm nang (guideline) tổng kết:** (1) Bắt đầu ở mặt nước, hiểu vấn đề từ góc độ người dùng, chưa lặn. (2) Khi lặn, chưa đi sâu — tạo hàm/biến theo ngôn ngữ người dùng, thân hàm "Not implemented!". (3) Lặn sâu dần, triển khai cho tới platform; chạm đáy thì tìm kiếm giải pháp có sẵn. (4) Kẹt thì tìm abstraction cùng tầng đã giải bài tương tự: giống nhau thì copy, ngược nhau thì đảo ngược. (5) Còn gì "lạc lõng" thì tách thành hàm. (6) Hiếm khi là đường thẳng — phải bơi lên xuống nhiều lần, và đó là một phần của niềm vui.
- **Phát hiện về lập trình viên kỳ cựu:** Ông đã trừu tượng hóa spaceship/asteroid thành **đường tròn (circle)** — một khái niệm thuần toán học, không tồn tại vật lý — nhưng **không viết điều đó vào code**. Ông "suy nghĩ bằng trừu tượng" mà không "dùng trừu tượng" hiển thị. Giảng giả khuyên: hãy như Picasso thời lập thể — bộc lộ quá trình diễn giải trong tác phẩm; **"Let the code show your abstractions"**.
- **Chủ đề tương lai nhắc đến:** Generalization (khái quát hóa), Separation of Concerns (tách biệt mối quan tâm), Object-Oriented Programming, Layers (lớp) khác Levels (cấp độ) trừu tượng, và cảnh báo về lạm dụng trừu tượng ("problem creation with abstractions").

---

## 2. Định nghĩa cốt lõi (Definition)

**Giải quyết vấn đề bằng sự trừu tượng (hoàn chỉnh)** là quy trình ba giai đoạn: (1) **Chuẩn bị** — tái cấu trúc code sao cho mỗi hàm chỉ chứa một tầng trừu tượng, tạo các "viên gạch" (hàm nhỏ mang tên Problem Domain) tái sử dụng được; (2) **Đối xứng** — khi cần hành động mới, tìm abstraction cùng tầng đã tồn tại: giống thì copy, ngược thì đảo chiều (create ↔ remove); chạm platform thì tìm lời giải có sẵn thay vì phát minh; (3) **Bộc lộ** — như Picasso với hội họa lập thể, hãy để code thể hiện các abstraction mà ta đang suy nghĩ ("Let the code show your abstractions"), thay vì trừu tượng hóa trong đầu mà viết code ở tầng thấp nhất.

---

## 3. Bóc tách theo 8 thành tố tư duy Paul–Elder

| Thành tố | Nội dung trong bài giảng |
|---|---|
| **1. Mục đích** | Hoàn thành tính năng "bắn asteroid" bằng cách kết hợp hai bài học trước: trừu tượng hóa để copy code, và SLA để tổ chức code; đồng thời đúc kết thành cẩm nang có thể tái sử dụng. |
| **2. Câu hỏi trọng tâm** | Làm sao hoàn thành phần còn lại của tính năng khi chỉ còn bài toán "xóa shot" chưa có abstraction để copy? Và làm sao biến cả quá trình thành cẩm nang cho lần sau? |
| **3. Thông tin** | Transcript phần 3; các bước refactor (extract to function, rename); phát hiện thiếu `displayShots`; cấu trúc `fireShot`; kết quả tìm kiếm platform (`.remove()`, `indexOf`/`splice`); câu đùa 90%; ẩn dụ sơn phòng; phát hiện về "circle" của lập trình viên kỳ cựu. |
| **4. Khái niệm** | Refactoring, extract to function, đối xứng create/remove, platform search, chuẩn bị vs thực thi (sơn phòng), multi-cursor, Generalization, Separation of Concerns, Levels vs Layers, Picasso và diễn giải kép. |
| **5. Giả định** | (a) Code tuân thủ SLA sẽ dễ copy hơn code trộn tầng. (b) Hầu hết thao tác ở tầng platform đã có lời giải sẵn trên mạng. (c) Việc trừu tượng hóa là "công tác chuẩn bị" sẽ được hoàn vốn. (d) Một abstraction có thể ẩn trong đầu lập trình viên mà không hiện trong code. |
| **6. Suy luận** | `fireShot` = add to screen + add to list → `removeShot` = remove from screen + remove from list (đối ngẫu). SLA làm lộ ra thiếu `displayShots` → việc tổ chức code đúng không chỉ đẹp mà còn là công cụ phát hiện lỗi. Chuẩn bị tốt → phần "gian nan nhất" chạy ngay ("took like no time at all"). |
| **7. Góc nhìn** | Giảng viên lập trình nhìn code như hệ hang động cần dọn dẹp; góc nhìn nhà văn/người kể (Picasso); góc nhìn của lập trình viên kỳ cựu (trừu tượng trong đầu, code ở tầng thấp nhất). |
| **8. Hàm ý** | Áp dụng đúng sẽ khiến phần khó nhất trở nên gần như tức thì; bỏ qua chuẩn bị khiến mọi việc chậm và dễ lỗi. Cũng cần cảnh báo: quá nhiều abstraction (OOP, inheritance, quá nhiều hàm) ngược lại làm code khó hiểu. |

---

## 4. Đánh giá theo 9 tiêu chí trí tuệ Paul–Elder

| Tiêu chí | Đánh giá |
|---|---|
| **1. Rõ ràng** | Rất cao. Mỗi bước refactor được nêu tên công cụ (extract to function, rename, multi-cursor) và kết quả quan sát được ngay. |
| **2. Chính xác** | Chính xác. Không khẳng định quá: thừa nhận video đã cắt bớt vài sai sót; thừa nhận SLA "không phải khoa học chính xác". |
| **3. Tinh xác** | Rất cao. Chỉ rõ từng hàm được tạo/rename (`calculateDelta`, `checkCollisions`, `displayScore`...), từng lời gọi API platform (`.remove()`, `indexOf` + `splice`), từng thao tác chỉnh sửa (multi-cursor). |
| **4. Liên quan** | Rất cao. Mọi ví dụ đều phục vụ trực tiếp việc hoàn thành tính năng hoặc đúc kết cẩm nang. |
| **5. Sâu** | Sâu. Phân tích vì sao lập trình viên lạc quan (nhìn thấy đại dương khi biết lời giải, chỉ thấy mặt nước khi chưa), và vì sao abstraction của kỳ cựu không hiện trong code. |
| **6. Rộng** | Rộng. Kết nối refactor với hội họa (Picasso), toán học (circle), quản lý dự án (90%), và mở rộng sang Generalization, SoC, OOP, Layers. |
| **7. Mạch lạc** | Mạch lạc. Chuỗi: refactor → phát hiện bug → removeShot bằng đối ngẫu → tìm lời giải platform → 90% và sơn phòng → hoàn thành checkCollisions → cẩm nang → closing remarks. |
| **8. Quan trọng** | Quan trọng. Đúc kết thành cẩm nang từng bước tái sử dụng được; trả lời câu hỏi "vì sao chuẩn bị tưởng như dài dòng lại rút ngắn tổng thể". |
| **9. Công bằng** | Công bằng. Thừa nhận video đã cắt vài lỗi; cảnh báo mặt trái của abstraction (OOP, inheritance, quá nhiều hàm); không tuyệt đối hóa SLA. |

---

## 5. Nhận xét về 8 phẩm chất trí tuệ Paul–Elder

| Phẩm chất | Biểu hiện |
|---|---|
| **1. Sự khiêm nhường trí tuệ** | Thừa nhận đã cắt vài sai sót khỏi video; thừa nhận bản thân "not too sure" về delta ở phần trước; thừa nhận mình cũng "làm giống" kỳ cựu khi trừu tượng hóa trong đầu mà không viết ra. |
| **2. Sự can đảm trí tuệ** | Dám thừa nhận đã mất hơn một giờ mà chưa chạm tới bài toán chính; dám tạo thêm hai hàm "Not implemented" dù điều đó nghe như "lùi xa hơn hai bước". |
| **3. Sự đồng cảm trí tuệ** | Nhắc tới cảm giác thất vọng của người mới học khi gặp điều bất ngờ; nhấn mạnh "it might be your own future self" khi nói về người đọc code. |
| **4. Sự tự chủ trí tuệ** | Khuyến khích người xem tự sửa các chi tiết còn lại (shot chậm, lệch vị trí, va chạm lỏng) vì "bạn đã biết cách dùng sự trừu tượng". |
| **5. Sự chính trực trí tuệ** | Không tự nhận công trạng: chỉ ra rằng chính lập trình viên kỳ cựu đã viết code có sẵn các abstraction tốt; phân minh giữa "được cắt khỏi video" và "chạy mượt thật sự". |
| **6. Sự kiên trì trí tuệ** | Kiên trì đi hết chuỗi ba video; khuyên người học chấp nhận việc phải bơi lên xuống, quay lại nhiều lần, và các vấn đề chồng lên nhau. |
| **7. Niềm tin vào lý trí** | Tin rằng chuẩn bị trừu tượng tốt sẽ làm phần giải quyết dễ dàng — và được kiểm chứng ("it works... took like no time at all"). |
| **8. Sự công bằng trí tuệ** | Trân trọng đóng góp của lập trình viên kỳ cựu dù ông không viết abstraction ra code; công bằng nhắc cả mặt trái của OOP/inheritance và lạm dụng SLA. |

---

## 6. Minh họa trực quan

### Sơ đồ 1 — Refactoring `tick()`: mỗi hàm một tầng

```
 TRƯỚC (trộn tầng)                    SAU (mỗi hàm một tầng)
 ┌────────────────────────────┐      ┌────────────────────────────┐
 │ function tick() {          │      │ function tick() {          │
 │   delta = ...              │  →   │   calculateDelta();        │
 │   moveSpaceship();         │      │   moveSpaceship();         │
 │   moveAsteroids();         │      │   moveAsteroids();         │
 │   moveShots();             │      │   moveShots();             │
 │   for (...) { if ... }     │      │   checkCollisions();       │
 │   translate(...);          │      │   displaySpaceship();      │
 │   for (...) {...}          │      │   displayAsteroids();      │
 │   // điểm, máu             │      │   displayShots();   ← THIẾU│
 │ }                          │      │   displayScore();          │
 └────────────────────────────┘      │   displayHealth();         │
                                     └────────────────────────────┘
                                     ★ Thiếu displayShots — bug lộ ra
                                       nhờ SLA, không cần debugger!
```

### Sơ đồ 2 — Đối ngẫu create ↔ remove

```
      fireShot (TẠO)                removeShot (HỦY)
 ┌──────────────────────┐       ┌────────────────────────────┐
 │ addShotToScreen      │  ◄──► │ removeShotFromScreen       │
 │ (tạo div, hiển thị)  │ đối   │ (shot.visual.remove())     │
 ├──────────────────────┤ xứng  ├────────────────────────────┤
 │ addShotToList        │  ◄──► │ removeShotFromList         │
 │ (push vào shots)     │ đối   │ (indexOf + splice)         │
 └──────────────────────┘       └────────────────────────────┘
 Cùng cấu trúc áp dụng cho asteroid: copy + đổi tên
 (multi-cursor: shot → asteroid)
```

### Sơ đồ 3 — Cẩm nang giải quyết vấn đề bằng sự trừu tượng

```
 [1] MẶT NƯỚC — hiểu vấn đề từ góc độ người dùng
      │   dùng ngôn ngữ của user, CHƯA lặn
      ▼
 [2] LẶN NÔNG — tạo hàm/biến theo ngôn ngữ vấn đề
      │   thân hàm = "Not implemented!"
      ▼
 [3] LẶN SÂU DẦN — triển khai từng hàm
      │   hạ dần cho tới PLATFORM
      │   chạm đáy → tìm lời giải có sẵn (search/ask)
      ▼
 [4] KẸT? — tìm abstraction CÙNG TẦNG đã giải bài tương tự
      │   • giống nhau  → COPY
      │   • ngược nhau  → ĐẢO NGƯỢC (create ↔ remove)
      ▼
 [5] Còn gì "LẠC LÕNG"? → extract thành hàm riêng (SLA)
      │
      ▼
 [6] LẶP LẠI — hiếm khi là đường thẳng; phải bơi lên xuống,
     quay lại nhiều lần; các vấn đề chồng lên nhau
```

### Mã minh họa 1 — `removeShot` qua đối ngẫu và tìm kiếm platform

```javascript
// Đối ngẫu của fireShot: hai hàm con, hai tầng riêng biệt
function removeShot(shot) {
    removeShotFromScreen(shot);
    removeShotFromList(shot);
}

// Tầng platform — tìm "remove div": có sẵn .remove()
function removeShotFromScreen(shot) {
    shot.visual.remove();
}

// Tầng platform — tìm "JavaScript remove item from list":
// Stack Overflow khuyên indexOf + splice
function removeShotFromList(shot) {
    const i = shots.indexOf(shot);
    if (i >= 0) shots.splice(i, 1);
}
```

### Mã minh họa 2 — Hoàn thành tính năng trong `checkCollisions`

```javascript
function checkCollisions() {
    for (const asteroid of asteroids) {
        if (isColliding(asteroid, spaceship)) {
            // ... xử lý tàu trúng đạn
        }
        for (const shot of shots) {              // vòng lặp mới
            if (isColliding(asteroid, shot)) {
                removeShot(shot);                // đạn đã dùng
                removeAsteroid(asteroid);        // asteroid bị phá hủy
            }
        }
    }
}

// removeAsteroid: copy removeShot, đổi shot → asteroid
// (dùng multi-cursor của trình soạn thảo)
function removeAsteroid(asteroid) {
    removeAsteroidFromScreen(asteroid);
    removeAsteroidFromList(asteroid);
}
```

### Sơ đồ 4 — Abstraction ẩn của lập trình viên kỳ cựu

```
 spaceship ──┐
 asteroid  ──┼── trừu tượng hóa (TRONG ĐẦU, ──►  CIRCLE (đường tròn)
 shot      ──┘     không viết vào code)          mô hình thuần toán học,
                                                  không tồn tại vật lý)
 Va chạm hai đường tròn = so khoảng cách tâm
 với tổng bán kính → dùng Pythagoras

 Bài học Picasso: mọi nghệ thuật là diễn giải HAI LẦN
 (nghệ sĩ diễn giải thế giới → tranh; người xem diễn giải tranh).
 "Let the code show your abstractions" — đừng chỉ trừu tượng
 trong đầu; hãy để code kể ra bạn đang nghĩ gì.
```

---

## 7. Liên kết trong vault

- [[Abstraction]]
- [[Problem Solving]]
- [[Programming]]
- [[Giải quyết vấn đề bằng sự trừu tượng]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]]

## 8. Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## 9. Ghi nguồn

- **Nguồn gốc:** `problem_solving_abstract_003.txt` — transcript video "Problem Solving with Abstraction - part 3".
- **Liên kết trong vault:** [[Abstraction]], [[Problem Solving]], [[Programming]], [[Giải quyết vấn đề bằng sự trừu tượng]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 2]].
