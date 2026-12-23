# Từ Hồ Sơ Kỹ Thuật Đến Triết Lý Kiến Trúc Phần Mềm: Hành Trình Tư Duy Của Đỗ Huy Hoàng & Di Sản Của Alan Kay

*Ngày tổng hợp: 22/12/2026*  
*Nguồn ngữ cảnh: Chuỗi trao đổi xoay quanh hồ sơ GitHub `dohuyhoang93` (Do Huy Hoang) và các mô hình tư duy điện toán.*

---

## Lời dẫn

Chuỗi trao đổi này bắt đầu từ một câu hỏi tưởng chừng rất thực dụng — liệt kê kỹ năng chuyên môn từ trang GitHub của **Đỗ Huy Hoàng (`dohuyhoang93`)** — rồi nhanh chóng mở rộng thành một cuộc đối thoại kiến trúc và triết học điện toán. Điểm neo của toàn bộ cuộc trò chuyện là câu nói nổi tiếng của **Alan Kay** được bôi đen trên trang hồ sơ: *"The best way to predict the future is to invent it."*

Từ dấu mốc ấy, mạch tư duy đi qua bốn tầng rõ rệt:
1. **Chân dung kỹ thuật** của người làm hệ thống (Python, Rust, tự động hóa, công cụ Windows SMB và kiến trúc hướng quy trình).
2. **Nghịch lý thời gian của công nghệ** qua lăng kính châm biếm của Alan Kay.
3. **Di sản tư tưởng của Alan Kay**, đặc biệt là OOP nguyên bản dựa trên thông điệp (Smalltalk).
4. **Phép so sánh đối chiếu** giữa OOP nguyên bản (Smalltalk), OOP hiện đại (Java/C++/Python), Actor model (Erlang/Akka) và Goroutine/CSP (Go).

---

## 1. Chân dung kỹ thuật trên hồ sơ GitHub `dohuyhoang93`

Dựa trên dữ liệu từ hồ sơ GitHub của **Do Huy Hoang**, bức tranh năng lực chuyên môn mang đậm màu sắc kết hợp giữa **hiệu năng tầng thấp** và **tính thực dụng trong tự động hóa / nghiên cứu**:

- **Ngôn ngữ lập trình:**
  - **Python** (~68.74% tỷ lệ sử dụng ngôn ngữ trên GitHub): đóng vai trò lớp điều phối, ứng dụng và hệ sinh thái nghiên cứu.
  - **Rust** (~23.85%): tập trung vào lập trình đồng thời hiệu năng cao và kiến trúc vi nhân (*micro-kernel*).
  - **Ngôn ngữ phụ trợ:** HTML (5.78%), JavaScript (1.07%), TypeScript (0.37%), VBA (0.19%).
- **Lĩnh vực phát triển & nghiên cứu:**
  - **Tự động hóa (Automation):** Kinh nghiệm kỹ sư tự động hóa với UiPath.
  - **Ứng dụng PC & Framework:** Xây dựng công cụ tìm kiếm **DeepSearch** cho môi trường Windows SMB (tận dụng concurrency của Rust) và thiết kế framework lập trình hướng quy trình (*Process-Oriented Programming*) với **Theus** (kết hợp Python và Rust micro-kernel nhằm giảm chi phí bảo trì và an toàn hơn cho quy trình phát triển có AI hỗ trợ).
  - **Nghiên cứu AI:** Quan tâm đến Machine Learning và hướng tiếp cận AGI.
- **Công cụ & quy trình:** Git, VS Code.

---

## 2. Nghịch lý "công nghệ" và cặp triết lý của Alan Kay

Khi mở rộng sang câu nói: *"Công nghệ là bất cứ thứ gì được phát minh sau khi bạn ra đời"*, cuộc trao đổi chỉ ra một độ lệch nhận thức mang tính cấu trúc:

- **Sự vô hình của cái đã quen thuộc:** Hạ tầng ra đời trước thế hệ của ta (điện lưới, động cơ đốt trong, hay internet với người trẻ) nhanh chóng hòa vào "tự nhiên" và không còn được gọi là công nghệ.
- **Sự bỡ ngỡ trước cái mới:** Những gì xuất hiện sau mốc thời gian đó — buộc con người phải tái cấu trúc thói quen — mới bị gán nhãn "công nghệ" (thường kèm tâm lý dè dặt).

Đặt cạnh *"Cách tốt nhất để dự đoán tương lai là phát minh ra nó"*, hai mệnh đề tạo thành một thế cân bằng: người kiến tạo không chờ định nghĩa chính thức về "công nghệ mới", mà chủ động tạo ra những chuẩn mực mà thế hệ sau sẽ xem là hiển nhiên.

---

## 3. Tư tưởng và đóng góp cốt lõi của Alan Kay

Alan Kay (sinh năm 1940, Turing Award 2003) tiếp cận điện toán qua lăng kính **sinh học phân tử** và **âm nhạc jazz**, nhìn phần mềm như hệ sinh thái sống hơn là cỗ máy cơ khí tĩnh:

- **OOP nguyên bản & Smalltalk (Xerox PARC, thập niên 1970):** Khai sinh thuật ngữ *Object-Oriented Programming* và môi trường lập trình sống động (*live image*), nơi lập trình gắn với quan sát và biến đổi trực tiếp trên đồ thị đối tượng.
- **GUI (mô hình WIMP):** Đặt nền móng cho tư duy cửa sổ, biểu tượng, menu và con trỏ trên máy tính cá nhân.
- **Dynabook (1968):** Tiền thân khái niệm của tablet và laptop hiện đại.
- **Trọng tâm "Thông điệp" thay vì "Lớp":** Lấy cảm hứng từ tế bào cô lập trạng thái và giao tiếp qua tín hiệu, Kay nhấn mạnh *messaging*, *encapsulation* và *late binding* — đồng thời phê bình việc nhiều ngôn ngữ sau này thu hẹp OOP thành hệ thống phân cấp kế thừa tĩnh.
- **Siêu phương tiện (Metamedium) & tối giản bản chất:** Máy tính là môi trường mô phỏng các phương tiện biểu đạt và tư duy, dựa trên hạt nhân tối giản.

---

## 4. Đối chiếu các mô hình: Smalltalk, OOP hiện đại, Actor Model và Goroutine (CSP)

### 4.1. OOP nguyên bản (Smalltalk) vs. OOP hiện đại (Java / C++ / Python)

| Tiêu chí | Smalltalk (Alan Kay) | OOP hiện đại (Java / C++ / Python) |
| :--- | :--- | :--- |
| Đơn vị cốt lõi | Tế bào/thực thể giao tiếp qua thông điệp | `class` / `struct` / `interface` / `trait` |
| Cơ chế gọi hành vi | Gửi message (selector + đối số), người nhận tự xử lý | Lời gọi tĩnh/ảo (`vtable`, MRO); Python dùng protocol/dunder |
| Kiểu & liên kết | Dynamic + late binding mặc định | Java/C++ thiên static; Python dynamic + `typing` |

- **Khác biệt bản chất:** Smalltalk ưu tiên tính tự chủ của bên nhận (có thể ủy quyền, chuyển tiếp, xử lý `doesNotUnderstand:`); Java/C++ thiên về hợp đồng kiểu/bố cục bộ nhớ; Python cân bằng giữa tính động và quy ước kiến trúc.

### 4.2. OOP thông điệp (Smalltalk) vs. Actor Model (Erlang / Akka)

| Tiêu chí | Smalltalk | Actor Model (Erlang / Akka) |
| :--- | :--- | :--- |
| Chủ thể giao tiếp | Object trong live image/runtime | Actor (tiến trình nhẹ / `PID` / `ActorRef`) |
| Mặc định gửi/nhận | Đồng bộ (send-and-wait), có giá trị trả về | Bất đồng bộ qua mailbox/queue |
| Chia sẻ trạng thái | Có thể chia sẻ tham chiếu object trực tiếp | Không chia sẻ bộ nhớ (share-nothing / immutable) |

- **Điểm chung:** Tách biệt giao diện giao tiếp khỏi cấu trúc nội bộ; hỗ trợ proxy, router, ủy quyền.
- **Điểm khác biệt:** Actor model giải quyết bài toán đồng thời quy mô lớn và phân tán (địa chỉ bất biến, sao chép/bất biến thông điệp, supervision tree *let it crash*, backpressure), trong khi đổi lại phải xử lý tính phi tất định của thứ tự thông điệp và thiếu giá trị trả về nguyên thủy ở tầng gửi.

### 4.3. OOP nguyên bản (Smalltalk) vs. Goroutine + Channel (Go / CSP)

| Tiêu chí | Smalltalk | Goroutine (Go + CSP) |
| :--- | :--- | :--- |
| Đơn vị thực thi | Object gửi/nhận message | Goroutine (luồng nhẹ do Go runtime điều phối) |
| Giao tiếp & điều phối | Message send trực tiếp tới object đích | Channel (`chan`), `select`, mutex/atomic |
| Trạng thái & bộ nhớ | State nội bộ gắn trong object, late binding | State ở heap/stack; truyền value/pointer qua channel |

- **Độ lệch tầng trừu tượng:** Smalltalk định nghĩa *cấu trúc đối tượng và giao tiếp*, còn Goroutine định nghĩa *cơ chế lập lịch đồng thời*. Go không cấm chia sẻ bộ nhớ qua con trỏ và không có supervision tree mặc định, nên kỷ luật sở hữu trạng thái, `context.Context` và kiểm soát rò rỉ goroutine giữ vai trò quyết định.

---

## 5. Kết luận & hàm ý kiến trúc

Điểm hội tụ của toàn bộ chuỗi trao đổi là: **không có một mô hình đơn lẻ nào giải quyết trọn vẹn mọi tầng của hệ thống**.

- Tư duy của Alan Kay nhắc ta giữ **ranh giới giao tiếp rõ ràng** và tránh biến kế thừa/cấu trúc nội bộ thành sợi dây ràng buộc cứng.
- Actor model và CSP cung cấp **cơ chế vận chuyển và chịu tải** cho đồng thời/phân tán.
- Trong các hệ thống đòi hỏi khả năng kiểm toán, tính nhất quán trạng thái và an toàn khi phối hợp với AI/tự động hóa, việc tách bạch **ranh giới trạng thái/quy trình** khỏi **tầng thực thi đồng thời** chính là hướng tiếp cận thực dụng nhất.
