---
title: I replaced my entire stack with Postgres
source:
author:
published: 2026-04-20
created: 2026-04-20
description: "Thay vì phải chắp vá hàng tá các dịch vụ đám mây đắt đỏ (Redis, Kafka, ElasticSearch, MongoDB...), lập trình viên hoàn toàn có thể sử dụng duy nhất một công cụ mã nguồn mở đã 30 năm tuổi nhưng cực kỳ mạnh mẽ: **PostgreSQL**. Bằng cách tận dụng các tính năng và tiện ích mở rộng (extensions) của PostgreSQL, nó có thể nuốt trọn (cannibalize) toàn bộ tech stack của một ứng dụng."
tags:
  - PostgreSQL
  - software
  - programming
type: source
domain: programming
cluster: Database
---

### **1. Tóm tắt nội dung chính (Executive Summary)**
Tác giả đưa ra một quan điểm mạnh mẽ nhằm "thức tỉnh" giới lập trình viên: **Kiến trúc phần mềm hiện đại đang bị phức tạp hóa quá mức**. Thay vì phải chắp vá hàng tá các dịch vụ đám mây đắt đỏ (Redis, Kafka, ElasticSearch, MongoDB...), lập trình viên hoàn toàn có thể sử dụng duy nhất một công cụ mã nguồn mở đã 30 năm tuổi nhưng cực kỳ mạnh mẽ: **PostgreSQL**. Bằng cách tận dụng các tính năng và tiện ích mở rộng (extensions) của PostgreSQL, nó có thể "nuốt trọn" (cannibalize) toàn bộ tech stack của một ứng dụng.

---

### **2. Phân tích Vấn đề: Sự phức tạp của "Modern Tech Stack"**
*   **Thực trạng:** Tác giả ví von việc phát triển phần mềm hiện nay giống như một "trình giả lập quản lý gói đăng ký" (subscription management simulator). Các công ty cloud đã "thao túng tâm lý" (gaslit) lập trình viên tin rằng họ cần hệ thống microservices phức tạp cho cả những ứng dụng cơ bản.
*   **Hệ lụy:** Đội chi phí (trả tiền cho hàng tá SaaS startups), hệ thống mong manh (fragile), và over-engineered (thiết kế quá đà) trong khi lượng người dùng thực tế lại rất ít.

---

### **3. Phân tích Giải pháp: PostgreSQL thay thế "mọi thứ" như thế nào?**
Tác giả chứng minh sức mạnh của PostgreSQL (được ví như "tựa game Skyrim của giới database" vì khả năng mod/mở rộng vô tận) qua các trường hợp sử dụng cụ thể:

*   **1. Thay thế NoSQL (MongoDB):**
    *   *Cách làm:* Dùng kiểu dữ liệu **JSONB** (binary JSON) và **chỉ mục GIN** (Generalized Inverted Index).
    *   *Lợi ích:* Lưu trữ dữ liệu phi cấu trúc, truy vấn các trường JSON lồng nhau ngay lập tức, và có thể join (kết nối) với các bảng quan hệ truyền thống mà vẫn đảm bảo tính toàn vẹn dữ liệu (ACID).
*   **2. Thay thế Message Queue (RabbitMQ, Kafka, Redis):**
    *   *Cách làm:* Dùng cú pháp **`FOR UPDATE SKIP LOCKED`**.
    *   *Lợi ích:* Giải quyết bài toán concurrency (đồng thời) khi làm background jobs (hàng đợi). Các worker có thể lấy job mà không bị khóa lẫn nhau (deadlocks), xử lý hàng ngàn job/giây mà không cần setup Redis hay Kafka.
*   **3. Thay thế Full-text Search (ElasticSearch):**
    *   *Cách làm:* Dùng **`tsvector`** và **`tsquery`** (loại bỏ từ vô nghĩa, đưa từ về gốc - stemming), kết hợp với extension **`pg_trgm`** (fuzzy matching - đối sánh mờ).
    *   *Lợi ích:* Tạo thanh tìm kiếm cực nhanh, chịu được lỗi sai chính tả của người dùng mà không cần tốn tiền duy trì một cluster ElasticSearch riêng biệt.
*   **4. Thay thế Vector Database (Pinecone, Milvus cho AI):**
    *   *Cách làm:* Dùng extension **`pgvector`** và thuật toán **HNSW index** (Hierarchical Navigable Small World).
    *   *Lợi ích:* Tránh được "ác mộng" Hybrid Search (phải query từ 2 DB khác nhau). Lưu trữ trực tiếp vector bên cạnh dữ liệu truyền thống, cho phép tìm kiếm ngữ nghĩa (semantic search) siêu tốc kết hợp với các bộ lọc quan hệ.
*   **5. Thay thế Hệ thống Bản đồ/Không gian (GIS):**
    *   *Cách làm:* Dùng extension **PostGIS** và **GiST index** (Generalized Search Tree).
    *   *Lợi ích:* PostGIS vốn là tiêu chuẩn vàng của ngành. Nó dùng các hộp giới hạn (bounding boxes) để loại bỏ ngay lập tức hàng triệu điểm tọa độ không liên quan trước khi tính toán khoảng cách, vượt trội so với các hệ thống GIS độc lập.
*   **6. Thay thế Time-series DB / Log Analysis:**
    *   *Cách làm:* Dùng **Declarative Partitioning** (phân mảnh dữ liệu theo ngày/tháng) và **BRIN index** (Block Range Index).
    *   *Lợi ích:* Thay vì index từng dòng một (tốn bộ nhớ), BRIN chỉ lưu timestamp nhỏ nhất và lớn nhất của một khối ổ đĩa. Khi query log, nó bỏ qua hàng triệu block không liên quan, giúp scan data khổng lồ cực nhanh.
*   **7. Thay thế Data Warehouse/Analytics (Snowflake):**
    *   *Cách làm:* Dùng **Materialized Views** (View cụ thể hóa) kết hợp lệnh `REFRESH MATERIALIZED VIEW CONCURRENTLY`.
    *   *Lợi ích:* Tính toán trước các bảng điều khiển (dashboard) nặng nề và lưu kết quả vào ổ đĩa. Nó tự động cập nhật ngầm mà không làm khóa (lock) người dùng, giảm tải hoàn toàn cho database chính.
*   **8. Thay thế Backend API Boilerplate (Node.js/Python middleware):**
    *   *Cách làm:* Dùng **PostgREST** hoặc **pg_graphql**, kết hợp **Row-Level Security (RLS)**.
    *   *Lợi ích:* Tự động sinh ra API REST/GraphQL từ schema của database. RLS đảm bảo bảo mật cấp độ hàng (user nào chỉ được thấy dữ liệu của user đó). Gần như loại bỏ nhu cầu viết code backend rườm rà.

---

### **4. Thông điệp Nhà tài trợ (Neon DB)**
Tác giả khéo léo lồng ghép nhà tài trợ **Neon**, một nền tảng Serverless Postgres. Neon giải quyết điểm yếu của Postgres là "khó thiết lập và quản lý":
*   Tách biệt Compute (Tính toán) và Storage (Lưu trữ).
*   Tính năng **Database Branching**: Cho phép rẽ nhánh database (như Git) để test không sợ hỏng môi trường Production.
*   Auto-scale và Scale-to-zero (Tự động mở rộng và thu hẹp về 0 khi không dùng để tiết kiệm chi phí).

---

### **5. Đánh giá tính Thực tế (Caveats)**
Tác giả không "tôn thờ" mù quáng mà có sự đánh giá khách quan ở cuối bài:
*   **Postgres không phải là "viên đạn bạc" (Silver Bullet).**
*   Nếu hệ thống thực sự chạm đến mức **Enterprise Scale** cực lớn (hàng triệu event/giây, cần cache trên RAM tốc độ dưới 1 phần nghìn giây cho hàng triệu websocket đồng thời, hoặc cần Sharding ngang khổng lồ), thì lúc đó *mới* cần các công cụ phân tán chuyên dụng (Redis, Kafka...).
*   **Kết luận:** Đối với 99% các dự án, ứng dụng thông thường và startups, việc dùng Postgres cho mọi thứ là quyết định kỹ thuật thông minh và tiết kiệm chi phí nhất.

### **Tổng kết**
Bài viết là một đòn giáng mạnh vào xu hướng "Over-engineering" (thiết kế quá mức) trong giới lập trình hiện nay. Lập luận chặt chẽ, đưa ra giải pháp thay thế cụ thể ở mức độ kỹ thuật sâu sắc, bài viết truyền cảm hứng cho các lập trình viên quay trở lại với những nguyên lý cơ bản: **Sử dụng tối đa sức mạnh của một công cụ đáng tin cậy trước khi vẽ thêm sự phức tạp vào hệ thống.**

## Phản Biện

Để áp dụng chính xác mô hình này, chúng ta sẽ quy chuẩn 3 phần bạn yêu cầu theo thuật ngữ chuẩn của Paul-Elder như sau:
*   **Phần 1: 8 Cấu trúc của Tư duy (Elements of Thought)** - Dùng để *tháo dỡ và phân tích* cách tác giả xây dựng lập luận.
*   **Phần 2: 8 Tiêu chuẩn Trí tuệ (Intellectual Standards)** - Dùng để *đánh giá* chất lượng và lỗ hổng trong lập luận của tác giả.
*   **Phần 3: 8 Phẩm chất Trí tuệ (Intellectual Traits)** - Dùng để *nhìn nhận tâm thế* của tác giả và tâm thế mà người đọc cần có khi tiếp nhận bài viết.

Dưới đây là bài phản biện chi tiết:

---

### PHẦN 1: 8 CẤU TRÚC CỦA TƯ DUY (ELEMENTS OF THOUGHT)
*Nhằm bóc tách thông điệp và ý đồ cấu trúc nên bài viết.*

1. **Mục đích (Purpose):** Tác giả muốn thuyết phục các lập trình viên ngừng sử dụng các dịch vụ đám mây/microservices phức tạp đắt đỏ, và chuyển sang dùng duy nhất PostgreSQL cho toàn bộ hệ thống. Mục đích phụ (nhưng rất quan trọng) là **quảng cáo cho Neon** - một nền tảng PostgreSQL Serverless.
2. **Câu hỏi trọng tâm (Question at Issue):** Liệu một cơ sở dữ liệu quan hệ nguyên khối (PostgreSQL) có thể thay thế hiệu quả toàn bộ các công cụ chuyên biệt (Redis, Kafka, ElasticSearch, MongoDB...) trong kiến trúc phần mềm hiện đại không?
3. **Thông tin/Dữ kiện (Information):** Tác giả đưa ra các tính năng kỹ thuật có thật và rất chính xác của PostgreSQL: JSONB (thay MongoDB), `SKIP LOCKED` (thay Message Queue), `tsvector` (thay ElasticSearch), `pgvector` (thay Vector DB), PostGIS, BRIN index.
4. **Khái niệm (Concepts):** Bài viết dựa trên các khái niệm về kiến trúc hệ thống (Monolith vs Microservices), cấu trúc dữ liệu (Index, Vector, JSON), và các khái niệm về kinh doanh phần mềm (SaaS, Vendor Lock-in - bị trói buộc vào nhà cung cấp).
5. **Góc nhìn (Point of View):** Góc nhìn của một kỹ sư thực dụng, theo chủ nghĩa tối giản (minimalism), chán ngán sự thổi phồng (hype) của giới công nghệ và sự bào mòn tài chính từ các công ty Cloud/SaaS.
6. **Giả định (Assumptions):**
    *   Tác giả giả định rằng hầu hết các ứng dụng của người đọc không bao giờ đạt đến mức "Enterprise scale" (quy mô doanh nghiệp khổng lồ).
    *   Giả định rằng việc cài đặt/duy trì hàng loạt extensions trên Postgres dễ dàng và rẻ hơn việc dùng các SaaS chuyên biệt.
7. **Suy luận/Kết luận (Inferences/Conclusions):** Vì PostgreSQL có các tiện ích mở rộng có thể thực hiện (ở mức đủ tốt) chức năng của các công cụ chuyên biệt, nên lập trình viên hãy "đốt sạch" các công cụ kia và chỉ dùng Postgres để tiết kiệm chi phí và giảm độ phức tạp.
8. **Hệ quả và Ý nghĩa (Implications/Consequences):** 
    *   *Ý nghĩa tích cực:* Giúp các startup/dự án nhỏ tiết kiệm hàng ngàn đô la và tránh "over-engineering" (thiết kế quá đà).
    *   *Hệ quả tiêu cực (Tác giả giấu đi):* Tạo ra một **"God Database" (Cơ sở dữ liệu chúa)** - nơi trở thành nút thắt cổ chai (Single Point of Failure). Nếu Postgres sập, toàn bộ hệ thống (từ search, queue, log đến data) sẽ chết toàn tập.

---

### PHẦN 2: 8 TIÊU CHUẨN TRÍ TUYỆT (INTELLECTUAL STANDARDS)
*Lăng kính phản biện: Đánh giá chất lượng của lập luận.*

1. **Sự rõ ràng (Clarity) - Rất tốt:** Tác giả giải thích các khái niệm kỹ thuật phức tạp (như cách GIN index hay GiST hoạt động) một cách vô cùng trực quan, dễ hiểu. 
2. **Sự chính xác (Accuracy) - Đúng nhưng chưa đủ:** Các tính năng kỹ thuật tác giả nêu là chính xác. Tuy nhiên, *phản biện:* Việc nói PostgREST tự động sinh ra API "an toàn và hiệu suất cao" thay thế hoàn toàn backend Node.js/Python là không chính xác trong thực tế. Backend còn xử lý logic nghiệp vụ (business logic), gọi API bên thứ 3 (như cổng thanh toán), không chỉ đơn thuần là đẩy JSON ra ngoài.
3. **Sự cụ thể (Precision) - Kém:** Tác giả nói "chỉ khi bạn đạt đến enterprise scale mới cần công cụ khác". Nhưng bao nhiêu là enterprise scale? 1,000 request/giây hay 100,000 request/giây? Việc thiếu số liệu cụ thể khiến lời khuyên trở nên mơ hồ về mặt kiến trúc.
4. **Sự liên quan (Relevance) - Rất tốt:** Bài viết đánh trúng tâm lý "fatigue" (mệt mỏi) của giới lập trình viên hiện tại đối với sự phức tạp của Kubernetes, Cloud native và Microservices.
5. **Chiều sâu (Depth) - Hời hợt có chủ ý:** Tác giả hoàn toàn bỏ qua các "vùng tối" của Postgres. *Phản biện:* Việc dùng Postgres làm Message Queue (background jobs) sẽ sinh ra rất nhiều "dead tuples" (dữ liệu rác) do tính chất MVCC của Postgres, đòi hỏi hệ thống phải chạy `VACUUM` liên tục, gây hao tổn tài nguyên CPU/IO cực lớn.
6. **Chiều rộng (Breadth) - Phiến diện:** Tác giả nhìn bài toán dưới góc độ "tính năng". *Phản biện:* Tại sao người ta tách Redis, ElasticSearch ra riêng? Là để **phân mảnh tài nguyên (Resource isolation)**. Nếu bạn bắt Postgres vừa chạy tìm kiếm vector nặng nề, vừa ghi log liên tục, vừa đóng vai trò CSDL giao dịch chính, CPU và RAM của máy chủ đó sẽ cạn kiệt, các tác vụ sẽ "tranh giành" tài nguyên của nhau.
7. **Tính logic (Logic) - Ngụy biện "Con dao Thụy Sĩ":** Tác giả lập luận: "Postgres có tính năng X, nên đừng dùng công cụ X chuyên biệt". *Phản biện:* Một con dao đa năng Thụy Sĩ có cưa, không có nghĩa là bạn nên dùng nó để đốn một cái cây cổ thụ. Các công cụ như ElasticSearch được tối ưu hóa ở tầng lõi cho tìm kiếm phân tán, điều mà extensions của Postgres chỉ là "mô phỏng" lại.
8. **Tính công bằng (Fairness) - Hoàn toàn không công bằng (Thiếu khách quan):** Tác giả chỉ trích người dùng bị "thao túng" để trả tiền cho các công ty Cloud/SaaS, nhưng ngay giữa bài viết lại quảng cáo cho **Neon** - cũng chính là một công ty Cloud/SaaS. Đây là sự mâu thuẫn về lợi ích (Conflict of Interest).

---

### PHẦN 3: 8 PHẨM CHẤT TRÍ TUỆ (INTELLECTUAL TRAITS)
*Nhìn nhận thái độ của tác giả và người đọc.*

1. **Khiêm tốn trí tuệ (Intellectual Humility):** Tác giả **thiếu** phẩm chất này. Cách dùng từ cường điệu, cực đoan ("ném vào lò thiêu", "bọn thao túng tâm lý", "nuốt trọn") cho thấy sự tự tin thái quá, coi nhẹ công sức của toàn bộ nền công nghiệp phần mềm đang xây dựng các công cụ chuyên biệt. Dù có rào trước ở cuối bài, nhưng âm hưởng chung vẫn rất ngạo mạn.
2. **Can đảm trí tuệ (Intellectual Courage):** Tác giả **có** phẩm chất này. Dám đi ngược lại xu hướng đám đông (microservices, multi-database) để bảo vệ giá trị của kiến trúc Monolith (nguyên khối) truyền thống.
3. **Đồng cảm trí tuệ (Intellectual Empathy):** Tác giả **thiếu** sự đồng cảm với các Kỹ sư Hệ thống. Việc bảo trì một cụm Postgres gánh 8 vai trò khác nhau khó khăn và áp lực hơn rất nhiều so với việc bảo trì 8 dịch vụ nhỏ được tách biệt rạch ròi.
4. **Tự chủ trí tuệ (Intellectual Autonomy):** Tác giả **có** sự tự chủ rất cao. Không hùa theo các tutorial cơ bản, tự mình tìm hiểu sâu về bản chất vật lý (Disk page, Indexing) của cơ sở dữ liệu.
5. **Chính trực trí tuệ (Intellectual Integrity):** Bị **tổn hại** nặng nề bởi yếu tố thương mại. Bạn không thể chê bai "các startup SaaS được Y-Combinator hậu thuẫn là cái bẫy đắt đỏ" trong khi đang nhận tiền tài trợ từ một startup SaaS khác.
6. **Kiên trì trí tuệ (Intellectual Perseverance):** (Dành cho người đọc). Để làm được như tác giả nói (tự setup RLS, tinh chỉnh BRIN index, viết trigger cho Queue), đòi hỏi lập trình viên phải có sự kiên trì và hiểu biết cực sâu về DBA (Database Administration), thứ mà đa số các Web/App Developer hiện nay không có.
7. **Niềm tin vào lý tính (Confidence in Reason):** Rất tốt. Thay vì chỉ nói suông, tác giả dùng cơ chế hoạt động nội tại của máy tính và cấu trúc dữ liệu (như cách B-Tree khác với GiST) để chứng minh cho luận điểm của mình.
8. **Công bằng vô tư (Fair-mindedness):** Tác giả cố tình vi phạm nguyên tắc này để tạo ra một nội dung hấp dẫn (clickbait/viral). Tác giả so sánh phần *tốt nhất* của Postgres với phần *rườm rà nhất* của các hệ thống phân tán, mà không làm bài toán ngược lại.

### KẾT LUẬN TỔNG QUAN DƯỚI LĂNG KÍNH PAUL-ELDER
Bài viết là một đoạn video/blog xuất sắc về mặt **marketing và truyền đạt kiến thức kỹ thuật**, giúp mở mang tầm mắt cho nhiều lập trình viên về sức mạnh tiềm ẩn của PostgreSQL. 

Tuy nhiên, dưới góc độ **tư duy phản biện kiến trúc phần mềm**, đây là một lập luận **phiến diện, chứa đầy ngụy biện logic (thái quá hóa) và có xung đột lợi ích**. Mặc dù lời khuyên "Just use Postgres" (Cứ dùng Postgres đi) là một lời khuyên cực tốt cho 80% các dự án vừa và nhỏ, nhưng việc khuyên "ném mọi thứ vào lò thiêu" là một tư duy rủi ro, đẩy hệ thống vào nguy cơ thắt nút cổ chai (Single Point of Failure) và cạn kiệt tài nguyên cục bộ khi dự án bắt đầu phát triển lớn hơn.
