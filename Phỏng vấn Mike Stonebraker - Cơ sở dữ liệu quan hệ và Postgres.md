---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:TechArticle"
identifier: "20261217172501"
name: "Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres"
alternateName:
  - "Turing Award Winner: Disagreeing with Google, Postgres, Future Problems (Mike Stonebraker)"
  - "Phỏng vấn Mike Stonebraker"
genre: "Computer Science"
about:
  - "Cơ sở dữ liệu quan hệ"
  - "Đồng thuận phân tán"
isPartOf:
  - "[[MOC - Cơ sở dữ liệu và Hệ phân tán]]"
mentions:
  - "[[Cơ sở dữ liệu quan hệ]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Đồ thị tri thức]]"
  - "[[Ontology (tin học)]]"
  - "[[Máy trạng thái hữu hạn]]"
dateCreated: "2026-12-17T17:25:01+07:00"
dateModified: "2026-12-17T17:25:01+07:00"
inLanguage: "vi"
keywords:
  - cs
  - database
  - relational-database
  - postgres
  - ingres
  - query-optimizer
  - mapreduce
  - eventual-consistency
  - dbos
  - text-to-sql
tags:
  - cs
  - database
  - relational-database
  - postgres
  - ingres
  - query-optimizer
  - mapreduce
  - eventual-consistency
  - dbos
  - text-to-sql
creativeWorkStatus: "growing"
---

# Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres

## Overview

Cuộc phỏng vấn Mike Stonebraker — người đoạt Giải Turing, một trong những kiến trúc sư của **Ingres** và **PostgreSQL** — kể lại lịch sử cơ sở dữ liệu quan hệ từ bài báo của E. F. Codd (1970) tới hệ kiểu mở rộng của Postgres, rồi mở rộng sang các tranh luận kỹ thuật: **"one size fits all" không còn đúng**, phản biện **MapReduce/Hadoop** và **eventual consistency**, dự án **DBOS** (đưa trạng thái ứng dụng xuống cơ sở dữ liệu), và thực tế phũ phàng của **text-to-SQL** trên kho dữ liệu doanh nghiệp (benchmark Beaver: 0%). Xuyên suốt là một tinh thần kỹ thuật thẳng thắn: đo bằng workload thật, không tin vào danh tiếng của ông lớn, và chấp nhận rằng "một kích thước cho mọi thứ" thực chất là "một kích thước không vừa ai".

## Content

### Từ Codd tới Ingres (1970–1976)

- Năm 1971, Stonebraker vừa nhận việc giảng dạy tại Berkeley sau PhD. Giáo sư **Gene Wong** nhận thấy hướng nghiên cứu của ông khó đi xa và rủ làm chung về cơ sở dữ liệu — đúng một năm sau bài báo nền tảng của **E. F. Codd** trên *Communications of the ACM* (1970).
- Bối cảnh lúc đó có hai đối thủ chính:
  - **Codasyl** — mô hình mạng (network) thấp tầng, truy vấn bằng cách lần theo con trỏ; thay đổi schema gần như phải làm lại toàn bộ vì dữ liệu gắn chặt vào tầng vật lý.
  - **IBM IMS** — mô hình phân cấp dạng cây; chính IBM cũng thấy cây không đủ tổng quát nên phải hack thành mạng hạn chế.
- Mô hình quan hệ của Codd tách dữ liệu logic khỏi biểu diễn vật lý nên rõ ràng hơn hẳn. Gene Wong nói: "Hãy thử làm một trong những thứ đó."
- **1972:** Stonebraker và Gene Wong bắt đầu **Ingres** tại Berkeley. Ingres là "tấm vé tenure" của ông (đạt năm 1976). Khác phần lớn prototype nghiên cứu, nhóm làm thêm "90% thứ hai" để hệ thống thực sự chạy được; khoảng **100 trường đại học** dùng Ingres trên Unix.
- **1980:** Ingres Corporation ra đời để đưa Ingres lên các hệ điều hành thương mại và có người hỗ trợ. Ở thị trường này Ingres cạnh tranh với Oracle của **Larry Ellison**. Stonebraker nhận xét thẳng thắn rằng Oracle thời đó bán những thứ chưa hoàn thiện; ví dụ về **referential integrity**, Oracle viết hai trang tài liệu mô tả đúng định nghĩa rồi ghi "not yet implemented" ở cuối.

### Postgres: vì sao Ingres phải viết lại

Điểm khác biệt cốt lõi của Postgres là **hệ kiểu mở rộng** (extensible type system):

- Dự án học thuật Ingres ban đầu muốn hỗ trợ một hệ **GIS** cho giáo sư lân cận: cần các kiểu `point`, `line`, `polygon`, `line group`… nhưng Ingres chỉ có kiểu chuẩn (integer, float, string) và không hỗ trợ hiệu quả các kiểu đó.
- Một khách hàng thương mại gặp vấn đề **"bond time"**: với trái phiếu, mỗi tháng được tính đúng 30 ngày bất kể tháng dài ngắn. Phép trừ `15/3 − 15/2` phải bằng 30 ngày, nhưng lịch Gregorius hardcode trong Ingres không cho overload phép trừ; khách hàng phải lấy ngày ra user code, trừ, rồi đưa lại — mất hiệu năng 2–3 lần.
- Postgres cho phép người dùng **định nghĩa kiểu dữ liệu và toán tử riêng** một cách hiệu quả. Postgres cũng từng thử **inheritance** và **Time Travel** (do nhóm AI thời đó muốn) nhưng cài đặt quá kém nên sau đó bị loại bỏ.

### Query optimizer — phần khó nhất

Khi được hỏi phần khó nhất khi viết Ingres từ đầu, Stonebraker trả lời ngay: **query optimizer**. Lý do là "algorithmically difficult" — và đến nay phần lớn lập trình viên cơ sở dữ liệu kỳ cựu vẫn nói vậy.

- Optimizer quyết định *lấy dữ liệu bằng cách nào*: dùng chỉ mục nào, thứ tự join, thuật toán nào — trong khi người dùng chỉ khai báo *cần gì* bằng SQL. Đây chính là lớp hiện thực hóa **tính độc lập dữ liệu** của [[Cơ sở dữ liệu quan hệ]].
- Về **GPU/SIMD**: Stonebraker hoài nghi lợi ích cho truy vấn có chỉ mục. GPU là SIMD — "khắc tinh" của indexing: tra một B-tree là chuỗi truy cập bộ nhớ phụ thuộc lẫn nhau (root → divider → pointer → …), không song song hóa tốt. GPU chỉ hữu ích khi cần quét khối lượng lớn kiểu tính toán, và phải thiết kế để băng thông từ lưu trữ không thành nút cổ chai.

### "One size fits all" — thực tế "one size fits none"

Trong bài *One Size Fits All* (2004), Stonebraker lập luận không có kiến trúc cơ sở dữ liệu nào tối ưu cho mọi loại tải:

- **Stream processing** (StreamBase) trông không giống cơ sở dữ liệu quan hệ chút nào.
- **Column store** cho kho dữ liệu (Vertica, ClickHouse) khác hẳn row store và nhanh hơn khoảng một bậc độ lớn cho phân tích.
- **Tìm kiếm vector** (Pinecone) nhanh hơn cách dùng kiểu người dùng tự định nghĩa trên dữ liệu text/vector.
- Một hệ thống có thể đặt **parser chung** lên trên nhiều engine chuyên biệt; PostgreSQL chọn không làm vậy nên không cạnh tranh được ở kho dữ liệu lớn (không có column store gốc, không có multi-node).

Tuy nhiên, ở **phân khúc thấp** (ứng dụng vừa, tải vừa), PostgreSQL vẫn là lựa chọn mặc định đúng đắn: miễn phí, cộng đồng lập trình viên khổng lồ, nhiều kiểu dữ liệu, dễ tìm nhân sự. "One size fits all" chỉ đúng ở đáy thị trường, còn ở đỉnh thì sai rõ ràng.

> [!note] Về Amazon
> Stonebraker nói Amazon đang vận hành khoảng **15 hệ cơ sở dữ liệu khác nhau** — "nhiều hơn khoảng 12 hệ quá cần thiết". Ông cho rằng phần lớn có thể rút gọn còn khoảng 3; ví dụ cơ sở dữ liệu đồ thị thường không phải lựa chọn hiệu năng tốt nhất, có thể dựng lớp giao diện node/edge trên một cơ sở dữ liệu quan hệ.

### Phản biện MapReduce và eventual consistency

- **MapReduce/Hadoop:** Stonebraker và cộng sự (Dave DeWitt, bài năm 2011) cho rằng hệ cơ sở dữ liệu phân tán "đánh bại" Hadoop về hiệu năng. Giải thích của ông: nhiều người suy nghĩ "Google thông minh, chắc họ biết mình đang làm gì", rồi tin Hadoop như một tôn giáo thay vì đo thực tế. Hadoop rất kém hiệu quả; các hệ distributed DB có thể vượt trội.
- **Eventual consistency:** Google cổ vũ eventual consistency như cách điều khiển tương tranh. Stonebraker phản biện: nó chỉ giải một lớp vấn đề rất hiếm trong thực tế. Ví dụ hai kho bờ Đông và bờ Tây cùng bán chiếc widget cuối cùng: nếu kho hàng được phép âm một cách "tạm thời", hệ thống **oversell** — điều chỉ chấp nhận được với mô hình "thường giao trong 24 giờ" của Amazon, còn phần lớn doanh nghiệp thì không. **Referential integrity** dạng `stock > 0` sẽ vỡ.
- Điểm quay xe: **Spanner** của Google dùng giao dịch kiểu truyền thống, tức Google từ bỏ cả eventual consistency lẫn MapReduce. Theo Stonebraker, đánh đổi là **tính đúng đắn so với hiệu năng**; nếu không quan tâm dữ liệu thì mới chấp nhận hệ quả sai.
- Liên hệ khái niệm: đồng thuận kiểu Paxos/Raft và giao dịch phân tán là nền của các hệ giữ tính đúng đắn — xem [[Đồng thuận phân tán]].

### DBOS: biến nửa trên của Linux thành cơ sở dữ liệu

- Dự án DBOS bắt đầu khoảng đầu thập niên 2020 giữa Berkeley và Stanford. Ý tưởng nảy sinh từ **Matei Zaharia** (Spark): Databricks có lúc phải điều phối hàng triệu Spark job; các scheduler của hệ điều hành không scale được, còn việc để dữ liệu lập lịch trong PostgreSQL thì chạy ổn.
- Nhận ra rằng phần lớn việc hệ điều hành làm là **quản lý dữ liệu ở quy mô lớn**, nhóm đặt câu hỏi: thay nửa trên của Linux bằng một hệ cơ sở dữ liệu thì sao? Kết quả: file system trên DBMS nhanh hơn file system Linux, scheduling engine cạnh tranh được, failover tự động.
- Thương mại hóa: **DBOS Inc.** (2023). Sản phẩm là lớp extension cho **TypeScript, Java, Go, Python**: chương trình trông như thường nhưng có tính **durable**, **transactional**, workflow **atomic** (xong trọn vẹn hoặc như chưa từng xảy ra), failover sẵn.
- Hơn 2/3 khách hàng của DBOS đang làm **agentic AI**. Stonebraker nhận định phần lớn agentic AI hiện tại là **read-only** (dự đoán, tư vấn), nhưng sắp tới sẽ chuyển sang **read-write** — và khi đó bài toán trở thành bài toán cơ sở dữ liệu phân tán với atomicity/consistency. Ví dụ hai agent chuyển 100 USD phải commit hoặc rollback cùng nhau.

### Text-to-SQL thực tế: benchmark Beaver

Stonebraker và nhóm thử text-to-SQL trên **bốn kho dữ liệu thực tế** của doanh nghiệp (workload thật, người dùng thật, reverse-engineer thành câu lệnh tự nhiên):

| Bối cảnh | Độ chính xác |
|---|---|
| Benchmark học thuật Spider / Bird | 80–85% (mức tốt nhất) |
| Benchmark thực tế **Beaver** của nhóm | **0%** |
| Beaver + RAG và các thủ thuật | **10%** |
| Beaver + cho trước `FROM` và các `JOIN` | **35%** |
| Chuyên gia SQL có schema (sau khi làm rõ câu hỏi) | ~90% |

Lý do:
1. **Dữ liệu kho doanh nghiệp không nằm trong tập huấn luyện** của LLM; chưa từng thấy dữ liệu thì gần như không thể "regurgitate".
2. **Độ phức tạp truy vấn:** Spider/Bird dài 10–20 dòng SQL; kho thực tế dài khoảng 100 dòng.
3. **Schema hỗn loạn:** nhiều materialized view gây trùng lặp, tên cột kiểu `underscore_suffix` không dễ nhớ.
4. **Dữ liệu đặc thù** (ví dụ "IAP" — học kỳ tháng 1 của MIT) không có trong training data.

Beaver được công bố như benchmark ẩn danh hóa từ bốn kho dữ liệu thật để ai nghĩ mình giỏi text-to-SQL có thể tự kiểm chứng. Về hướng đi, Stonebraker cho rằng thay vì để LLM tự join dữ liệu có cấu trúc từ nhiều nguồn, hãy **đưa mọi thứ về bảng** rồi join bằng SQL/query optimizer. Ví dụ nhóm làm với sở giao thông thành phố Munich: lịch xe điện (SQL), chu kỳ đèn (SQL), bản vẽ nút giao (CAD), văn bản luật (text) — đều biến thành bảng rồi join. Một ý khác: agentic AI khi chuyển sang read-write sẽ cần đúng các tính chất giao dịch của DBOS.

### Con đường sự nghiệp và lời khuyên

- Vì sao ở academia/làm startup thay vì làm kỹ sư tại AWS/Google? Stonebraker nói môi trường công ty lớn có sếp, quy định, giới hạn công bố và hội nghị; ông thích startup và không hợp với chính trị nội bộ. Thời làm ở Informix (công ty 2.000 người) ông thấy khó tạo tác động.
- **Cách nhận biết người giỏi kỹ thuật:** hỏi câu hỏi kỹ thuật sâu về luận văn, xử lý lỗi, tiến trình, thread… "khá dễ nhận ra".
- **Lời khuyên cho người vừa tốt nghiệp:** đừng sợ làm điều "điên rồ" — chính ông đã bắt đầu viết cơ sở dữ liệu khi chưa biết gì về cài đặt — hãy **think outside the box**; chọn hướng không thuận dòng (như nhóm "Rubicon"), tìm mentor giỏi, và làm điều mình thật sự thấy hứng thú.
- **Về máy tính:** Stonebraker nói ngành khoa học máy tính "có thể không còn là ngành tăng trưởng" nữa; nếu được chọn lại cho tuổi 18, ông cho rằng y tế và các nghề xây dựng là lựa chọn an toàn hơn. Ông cũng thẳng thắn: "follow your passion, rồi tiền sẽ tự đến" là câu mọi người nói với con mình chứ ông không tin hoàn toàn — nhưng làm việc mình thích vẫn đáng hơn làm một công việc chỉ để sống.

### Trích dẫn đáng nhớ

> "One size fits all... one size fits none." — về kiến trúc hệ quản trị cơ sở dữ liệu.

> "Think outside the box. Think crazy thoughts and try and do them."

> "If you haven't seen the data a couple times before, you have no chance of regurgitating it." — về LLM và dữ liệu doanh nghiệp.

## Related Notes & Concepts

* **Khái niệm nền:** [[Cơ sở dữ liệu quan hệ]], [[Đồng thuận phân tán]]
* **Nhân vật liên quan:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] — góc nhìn từ đồng thuận phân tán, sao chép máy trạng thái và chứng minh hình thức.
* **Cụm nội dung:** [[MOC - Cơ sở dữ liệu và Hệ phân tán]]
* **Liên hệ kỹ thuật:** [[Máy trạng thái hữu hạn]] (mô hình trạng thái và tính nguyên tử), [[Clippings/Why Agentic Systems Need Ontologies]] (guardrail cho agent dùng LLM)
* **Công cụ đồ thị:** [[Đồ thị tri thức]] — Stonebraker cho rằng giao diện node/edge nên là lớp trên cơ sở dữ liệu quan hệ hơn là một hệ graph riêng.

## Ghi nguồn

- **Transcript gốc:** `_support/Turing Award Winner_ Disagreeing with Google, Postgres, Future Problems _ Mike Stonebraker-en.srt` — phỏng vấn Mike Stonebraker, Giải Turing.
- **Nhân vật:** Michael Stonebraker (Berkeley, MIT; Ingres, PostgreSQL, StreamBase, Vertica, VoltDB, DBOS).
- **Bài báo nhắc tới:** E. F. Codd, *A Relational Model of Data for Large Shared Data Banks* (1970); Stonebraker & DeWitt, *One Size Fits All* (2004/2005); *MapReduce and Parallel DBMSs: Friends or Foes?* (2011).
- **Wikipedia:** [Michael Stonebraker](https://en.wikipedia.org/wiki/Michael_Stonebraker), [Ingres](https://en.wikipedia.org/wiki/Ingres_(database)), [PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL).
