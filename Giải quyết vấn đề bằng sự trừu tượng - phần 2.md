---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:TechArticle"
identifier: "20261221000002"
name: "Giải quyết vấn đề bằng sự trừu tượng - phần 2"
alternateName:
  - "Problem Solving with Abstraction - part 2"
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
  - "[[Hiện đại]]"
  - "[[Thang trùu tính Hayakawa]]"
dateCreated: "2026-12-21T00:00:00+07:00"
dateModified: "2026-12-22T14:15:00+07:00"
inLanguage: "vi"
keywords:
  - abstraction
  - problem-solving
  - hayakawa
  - programming
  - paul-elder
  - single-level-of-abstraction
tags:
  - abstraction
  - problem-solving
  - hayakawa
  - programming
  - paul-elder
  - single-level-of-abstraction
source: "problem_solving_abstract_002.txt"
creativeWorkStatus: "growing"
---

# Giải quyết vấn đề bằng sự trừu tượng - phần 2

## 1. Tóm tắt nội dung tài liệu gốc

Tài liệu gốc là transcript video **"Problem Solving with Abstraction - part 2"** — phần hai trong chuỗi ba video. Nội dung chính:

- **Bối cảnh:** Phần một kết thúc ở chỗ code bị kẹt — không còn sự trừu tượng nào để sao chép nữa. Phần này sẽ trừu tượng hóa chính việc giải quyết vấn đề, tìm hiểu điều gì xảy ra khi di chuyển giữa các tầng trừu tượng.
- **Tổng quan các tầng trong code:** Giảng giả vẽ "đồ thị độ sâu" cho từng dòng code: phép tính delta nằm sát đáy (gần platform, rất kỹ thuật); các hàm `moveSpaceship`/`moveAsteroids` nằm ngay dưới mặt nước; vòng lặp kiểm tra va chạm ở giữa; các hàm trừu tượng được định nghĩa sẵn như "rừng tảo" người lặn phải bơi xuyên qua; phần vẽ trực quan tàu vừa gần platform vừa là thứ người dùng nhìn thấy.
- **Vấn đề phát hiện:** Code nhảy liên tục giữa các tầng trừu tượng — "người lặn như bị ép teleport giữa đáy và mặt nước". Điều này giống người kể chuyện nhảy loạn giữa chi tiết cụ thể và sự mơ hồ: kể chi tiết ai nói gì, ngày nào, rồi suddenly变得 cực kỳ mơ hồ về chuyện gì đã xảy ra, kết luận lại hoàn toàn rời rạc.
- **Ví dụ nông dân ở quán rượu:** Nếu nông dân nói "một số bạch cầu đã xâm nhập tuyến vú" và "ông Johnson có thể lấy mất trang trại", người nghe không hiểu gì. Nhưng nếu ông nói "thời thế khó khăn, ngân hàng siết chặt tài sản, con bò Bessie yêu thích bị ốm, không biết có giữ được không, mà tiền thú y cũng không rẻ" — vẫn lên xuống giữa các tầng, nhưng người nghe được dẫn dắt: nói ngân hàng trước rồi mới "tài sản", nhắc Bessie là bò rồi mới lên "tài sản" lại với chuyện trả tiền thú y. Chuyến tàu lượn cảm xúc nhưng dễ theo dõi.
- **Trích dẫn Hayakawa đầy đủ:** "Operate on all levels of the abstraction ladder, moving quickly and gracefully and **in orderly fashion** from higher to lower, from lower to higher, with minds as lithe and deft and beautiful as monkeys in a tree." — Lưu ý "in orderly fashion" và "đẹp như khỉ trên cây": khỉ không rơi từ ngọn cây xuống gốc, và chắc chắn không teleport trở lên.
- **Vì sao code khác kể chuyện:** Khi kể chuyện, người kể kiểm soát toàn bộ và "ép" người nghe đi theo cả hành trình. Khi viết code, chỉ máy tính bị "ép" đọc từng dòng; người đọc có thể **bỏ qua lời gọi hàm**. Thêm nữa, code không trả lời câu hỏi; tác giả gốc có thể không nhớ (thậm chí là chính ta trong quá khứ).
- **Metaphor thợ lặn hang động (cave diver):** Vào một hàm giống như vào một hang động — từ ngoài không biết trước bên trong có gì; khi vào rồi, bạn muốn điều hướng dễ dàng, không bị ném vào vòng lặp, ngõ cụt hay không gian quá hẹp; mọi lúc đều phải rõ đường thoát. Thợ lặn thực tế kéo **dây chỉ (line)** từ ngoài vào, luôn giữ một đường liên tục về lối vào. Hang phức tạp có các "dây con" cho từng hang nhỏ; khi rời dây chung sang dây con, thợ lặn buộc nối hai dây.
- **Chúng ta thiết kế hang động:** Khi viết hàm, ta đang thiết kế hang động mà lập trình viên tương lai sẽ khám phá. Không có dây chỉ sẵn, hãy làm hang dễ điều hướng: thẳng, không thay đổi độ sâu (tầng trừu tượng) đột ngột, có các "hang con" tùy chọn qua lời gọi hàm mà người đọc chọn bỏ qua hoặc đi vào.
- **Nghệ thuật và tầng trừu tượng:** Một bức tranh đơn lẻ thường nằm trong **một** phong cách nghệ thuật (một tầng trừu tượng). Bức tranh pha trộn hoa realistic với ngọn lửa trừu tượng và hortensias kiểu impressionist buộc người xem liên tục đổi tầng để diễn giải — leo lên xuống thang trở thành phần "công việc" của việc ngắm tranh. Ví dụ có chủ đích: tranh **"The Disquieting Duckling"** của Asger Jorn — vịt con trừu tượng vẽ đè lên tranh realistic khác; sự xung đột phong cách tạo cảm giác bất an (nhan đề chơi chữ từ "The Ugly Duckling" của Andersen). Phim ảnh cũng dùng cách này: *The Wizard of Oz*, *The Matrix* (thế giới sepia/xanh vs màu sắc sống động), *Who Framed Roger Rabbit* (nhân vật hoạt hình + người thật).
- **Truyện tranh và Tintin:** Scott McCloud cho rằng nhân vật càng trừu tượng càng dễ đồng cảm; nền thường vẽ thực tế hơn nhân vật. Công thức: *"One set of lines to see, another set of lines to be"* — hai tầng trừu tượng cùng lúc, nhưng người đọc chỉ đứng ở một tầng và bỏ qua tầng kia; sự khác biệt phong cách giúp ta biết "không cần tập trung vào phần đó".
- **Trong lập trình:** Câu lệnh `print` vừa ở tầng thấp (thuộc platform) vừa ở tầng cao (nội dung in ra là thứ người dùng hiểu). Ta quen đến mức tự động bỏ qua phần trong ngoặc kép khi "code mode", và bỏ qua phần ngoài khi "user mode". Trình soạn thảo giúp bằng màu sắc khác nhau — giống trải nghiệm nền/nhân vật trong Tintin. Template string (như "You have {n} product{s} in your basket") cho phép trộn văn bản và biểu diễn — kể cả toán tử ternary — mà không hại khả năng đọc. Framework UI hiện đại đưa ý tưởng này xa hơn: trộn component cấp cao (search bar, product table) với code cấp thấp.
- **Nguyên tắc Single Level of Abstraction (SLA):** Mọi thứ bên trong một hàm nên ở cùng một tầng trừu tượng — giống mọi thứ trong một bức tranh nằm trong cùng phong cách, hoặc chỉ có một dây chỉ chung trong hang. Người đọc không phải tự trừu tượng hóa hay "bỏ trừu tượng hóa" để hiểu.
- **Khác với "Dead Level Abstracting":** Hayakawa trích Wendell Johnson: "Người nói cấp thấp làm bạn frustrate vì không chỉ dẫn cách dùng giỏ thông tin họ đưa; người nói cấp cao làm bạn frustrate vì không nói rõ họ đang nói về cái gì." Vậy sao không đưa người đọc đi tàu lượn như nông dân ở quán rượu? Có — nhưng thực ra **không**: kể chuyện, ta kiểm soát mọi thứ và ép người nghe theo suốt hành trình; viết code, chỉ máy tính bị ép đọc từng dòng, còn người đọc tự chọn bỏ qua lời gọi hàm. Họ giống thợ lặn trong hệ hang phức tạp: tự chọn khám phá mọi ngóc ngách hay đi theo dây chung.
- **Kết luận:** Nếu bị ép xử lý quá nhiều tầng thay đổi, người đọc kiệt sức và quên mất vấn đề gốc. Cho họ quyền lựa chọn, họ tập trung vào cái quan trọng *với họ* và bỏ qua phần còn lại — như ta bỏ qua nền hay nhân vật khi đọc Tintin. Giờ đây, với kiến thức về các tầng trừu tượng, ta sẵn sàng dọn dẹp code, sửa lỗi và hoàn thiện tính năng mới.

---

## 1b. Minh họa trực quan

### Sơ đồ 1 — Đồ thị độ sâu khi đọc code (phát hiện "teleport")

```
 TẦNG CAO
    ▲
    │   moveSpaceship(); moveAsteroids();   ← gần mặt nước
    │   moveShots();
    │   for (const asteroid of asteroids)   ← giữa (vòng lặp)
    │       if (isColliding(...)) {...}     ← giữa (gọi hàm cao)
    │   function moveSpaceship() {...}      ← "rừng tảo": định nghĩa sẵn,
    │   function moveAsteroids() {...}         bơi xuyên qua, không cần đọc
    │   const delta = ...                   ← ĐÁY: kỹ thuật, gần platform
    │   translate(spaceship.x, ...)         ← MƠ HỒ: gần platform nhưng
    ▼                                          người dùng lại nhìn thấy
 TẦNG THẤP
```

### Sơ đồ 2 — Dây chỉ trong hang động (guide line)

```
 LỐI VÀO ──●══════════════●══════════════●── (dây CHUNG: thân hàm chính)
           │              │              │
        ┌──▼───┐      ┌───▼────┐    ┌────▼──┐
        │hàm A │      │ hàm B  │    │ hàm C │   (dây CON: "hang con")
        │người │      │ người  │    │ người │    đọc TỰ CHỌN vào
        │đọc có│      │ đọc có │    │ đọc có│    hoặc bỏ qua
        │thể vào│     │thể vào │    │thể vào│
        └──────┘      └────────┘    └───────┘
 Quy tắc: mọi lúc phải giữ một đường liên tục về LỐI VÀO.
```

### Mã minh họa 1 — Vi phạm SLA vs tuân thủ SLA

```javascript
// ❌ VI PHẠM SLA: một hàm trộn 3 tầng trừu tượng
function tick() {
    const delta = (Date.now() - lastTime) / 1000;  // tầng PLATFORM
    moveAsteroids();                                // tầng PROBLEM DOMAIN
    for (let i = 0; i < asteroids.length; i++) {   // tầng GIỮA
        if (asteroids[i].x > spaceship.x - 16 &&   // chi tiết cứng
            asteroids[i].x < spaceship.x + 16) {   // (phép so khớp tọa độ)
            // xử lý va chạm...
        }
    }
}

// ✓ TUÂN THỦ SLA: mỗi hàm một tầng; chi tiết cứng được tách ra
function tick() {
    moveSpaceship();
    moveAsteroids();
    moveShots();
    checkCollisions();      // hang con: người đọc tự chọn đi vào
}
```

### Mã minh họa 2 — Trộn hai tầng vô hại nhờ template string

```javascript
// Như Tintin: "One set of lines to see, another set of lines to be"
// NỀN (text — tầng user): đọc được như tiếng người
// NHÂN VẬT (code trong ${}): bỏ qua khi đọc ở tầng user
console.log(
    `You have ${count} ${count === 1 ? "product" : "products"} in your basket.`
);
// Tầng user đọc thành: "You have 3 products in your basket."
// Tầng code lo số ít/số nhiều bằng ternary — người đọc tầng user
// KHÔNG cần leo lên xuống thang trùu tính.
```

### Sơ đồ 3 — Trộn phong cách vs một phong cách (bài học từ hội họa)

```
 MỘT PHONG CÁCH (SLA)              TRỘN PHONG CÁCH (vi phạm SLA)
 ┌──────────────────┐              ┌──────────────────┐
 │ ○ ○ ○ ○ ○ ○ ○ ○ │              │ ○ ○ ○ ▲▲▲ ○ ○ ○ │
 │ ○ ○ ○ ○ ○ ○ ○ ○ │              │ ○ ○ ~~~ ○ ○ ▓▓ │
 │ ○ ○ ○ ○ ○ ○ ○ ○ │              │ ○ ○ ○ ○ ▒▒ ○ ○ │
 │ người đọc đi một  │              │ người đọc bị BUỘC │
 │ tầng, thư thả     │              │ nhảy tầng liên tục│
 └──────────────────┘              └──────────────────┘
   "The Disquieting Duckling": trộn phong cách CÓ CHỦ ĐÍCH
   → tạo cảm giác bất an; trong code, điều đó chỉ gây mệt mỏi.
```

---

## 2. Định nghĩa cốt lõi (Definition)

**Single Level of Abstraction (SLA)** là nguyên tắc tổ chức mã nguồn: mọi câu lệnh bên trong một hàm nên nằm ở **cùng một tầng trừu tượng**, giống như mọi phần tử trong một bức tranh thuộc cùng một phong cách nghệ thuật, hoặc chỉ có một dây chỉ chung dẫn lối trong hang động. Khi cần tầng khác, hãy tách thành hàm riêng — một "hang con" mà người đọc có thể đi vào hoặc bỏ qua. Nguyên tắc này đối nghịch với việc trộn lẫn ngôn ngữ vấn đề (gần mặt nước) và ngôn ngữ platform (gần đáy) trong cùng một hàm, vốn buộc người đọc liên tục đổi "chiều cao" khi đọc và tiêu tốn năng lượng nhận thức vào chính sự chuyển đổi đó thay vì vào vấn đề.

---

## 3. Bóc tách theo 8 thành tố tư duy Paul–Elder

| Thành tố | Nội dung trong bài giảng |
|---|---|
| **1. Mục đích** | Dạy cách tổ chức code để mỗi hàm nằm ở một tầng trừu tượng duy nhất, giúp người đọc (kể cả bản thân tương lai) hiểu nhanh, sửa lỗi dễ, không kiệt sức vì phải liên tục đổi tầng. |
| **2. Câu hỏi trọng tâm** | Làm sao di chuyển giữa các tầng trừu tượng trong code một cách "in orderly fashion" — có trật tự — thay vì teleport loạn xạ? Làm sao để code tự dẫn dắt người đọc như dây chỉ trong hang động? |
| **3. Thông tin** | Transcript phần 2; phân tích từng dòng code (delta, move functions, for-loop, hàm trừu tượng, vẽ tàu); nguyên tắc SLA; ví dụ nghệ thuật (Asger Jorn, Tintin, phim ảnh); trích dẫn Hayakawa và Wendell Johnson. |
| **4. Khái niệm** | Abstraction, Problem/Solution Domain, Platform, Diver, Cave diving và guide line, Single Level of Abstraction, Dead Level Abstracting, foreground/background (Tintin), template string. |
| **5. Giả định** | (a) Người đọc code không tìm sự hồi hộp mà muốn hiểu và sửa lỗi. (b) Người đọc có thể và sẽ bỏ qua lời gọi hàm. (c) Trộn lẫn nhiều tầng trong một hàm gây tốn năng lượng nhận thức. (d) Nghệ thuật, phim ảnh, truyện tranh cung cấp mô hình chuyển giao được cho tổ chức code. |
| **6. Suy luận** | Code nhảy tầng liên tục → người đọc kiệt sức, quên vấn đề gốc → cần SLA. Người đọc có quyền bỏ qua hàm → họ giống thợ lặn tự chọn đường → ta thiết kế "hang" dễ điều hướng thay vì ép đi tàu lượn. |
| **7. Góc nhìn** | Giảng viên lập trình dùng ngôn ngữ học (Hayakawa), nghệ thuật (Jorn, Tintin) và thám hiểm hang động để dạy nguyên tắc tổ chức code; cũng có góc nhìn của người đọc code sau này. |
| **8. Hàm ý** | Áp dụng SLA giúp code dễ bảo trì, dễ handoff; bỏ qua nó khiến người đọc kiệt sức và sai sót. Nhưng khác với kể chuyện: code phải cho người đọc **quyền lựa chọn** chiều sâu khám phá. |

---

## 4. Đánh giá theo 9 tiêu chí trí tuệ Paul–Elder

| Tiêu chí | Đánh giá |
|---|---|
| **1. Rõ ràng** | Rất cao. Metaphor dây chỉ hang động, tranh Jorn và Tintin làm cho khái niệm SLA trở nên trực quan. |
| **2. Chính xác** | Chính xác: phân biệt rõ SLA với Dead Level Abstracting; thừa nhận SLA "không phải quy tắc chặt chẽ" mà là ý tưởng định hướng. |
| **3. Tinh xác** | Rất cao. Chỉ đích danh từng dòng code nằm ở tầng nào (delta sát đáy, move functions dưới mặt nước, for-loop ở giữa, phần vẽ tàu mơ hồ giữa hai tầng). |
| **4. Liên quan** | Rất cao. Mọi ví dụ (hang động, tranh, phim, truyện tranh, template string) đều phục vụ việc giải thích sự chuyển tầng. |
| **5. Sâu** | Sâu. Giải thích cơ chế *tại sao* trộn tầng tốn năng lượng: người xem "chi phần lớn năng lượng vào việc đổi tầng", leo thang trở thành phần việc chính của diễn giải. |
| **6. Rộng** | Rộng. Nối lập trình với ngôn ngữ học, hội họa, điện ảnh, truyện tranh và thám hiểm hang động. |
| **7. Mạch lạc** | Mạch lạc. Chuỗi: vẽ đồ thị tầng của code → phát hiện teleport → ví dụ người kể chuyện loạn → Hayakawa "orderly fashion" → metaphor dây chỉ → nghệ thuật một phong cách → SLA → phân biệt kể chuyện vs viết code. |
| **8. Quan trọng** | Quan trọng. Trả lời câu hỏi: làm sao viết code mà đồng nghiệp (và chính ta sau này) đọc không bị kiệt sức. |
| **9. Công bằng** | Công bằng. Thừa nhận cách tiếp cận Hayakawa có giá trị ở ngữ cảnh kể chuyện, và giải thích tại sao ngữ cảnh code đòi hỏi khác; không tuyệt đối hóa SLA ("không phải quy tắc chặt chẽ"). |

---

## 5. Nhận xét về 8 phẩm chất trí tuệ Paul–Elder

| Phẩm chất | Biểu hiện |
|---|---|
| **1. Sự khiêm nhường trí tuệ** | Thừa nhận code của chính mình trong phần trước có vấn đề trộn tầng và cần dọn dẹp; thừa nhận "honestly, I'm not too sure I do either" về delta. |
| **2. Sự can đảm trí tuệ** | Dám đối chiếu nguyên tắc SLA với lời khuyên nổi tiếng của Hayakawa và chỉ ra sự khác biệt ngữ cảnh — dù điều này có vẻ mâu thuẫn với bài giảng trước. |
| **3. Sự đồng cảm trí tuệ** | Đặt mình vào vị trí người đọc code: "programmers that visit our code aren't there for the excitement — they are probably trying to understand and fix some problem". |
| **4. Sự tự chủ trí tuệ** | Khuyến khích người học tự thiết kế "hang động" dễ điều hướng và tự quyết định khi nào đi vào "hang con". |
| **5. Sự chính trực trí tuệ** | Áp dụng nguyên tắc một phong cách cho chính bài giảng; không giấu sự tương phản giữa Hayakawa và SLA. |
| **6. Sự kiên trì trí tuệ** | Kiên trì theo đuổi câu hỏi "chuyện gì xảy ra khi di chuyển giữa các tầng" qua nhiều lĩnh vực cho đến khi tìm ra nguyên tắc SLA. |
| **7. Niềm tin vào lý trí** | Tin rằng phân tích có hệ thống các tầng trừu tượng sẽ dẫn tới nguyên tắc thiết kế code hữu ích. |
| **8. Sự công bằng trí tuệ** | Cân nhắc cả hai mặt: Hayakawa đúng cho giao tiếp miệng, SLA đúng cho code; thừa nhận có trường hợp trộn phong cách có chủ đích (Jorn, phim ảnh) khác với trộn phong cách do vô ý. |

---

## 6. Liên kết trong vault

- [[Abstraction]]
- [[Problem Solving]]
- [[Programming]]
- [[Giải quyết vấn đề bằng sự trừu tượng]]

## 7. Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## 8. Ghi nguồn

- **Nguồn gốc:** `problem_solving_abstract_002.txt` — transcript video "Problem Solving with Abstraction - part 2".
- **Liên kết trong vault:** [[Abstraction]], [[Problem Solving]], [[Programming]], [[Giải quyết vấn đề bằng sự trừu tượng]].
