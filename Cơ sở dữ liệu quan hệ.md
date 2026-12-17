---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217172001"
name: "Cơ sở dữ liệu quan hệ"
skos:prefLabel: "Cơ sở dữ liệu quan hệ"
skos:altLabel:
  - "Relational Database"
  - "RDBMS"
  - "Relational Database Management System"
skos:definition: "Hệ quản trị dữ liệu tổ chức thông tin thành các quan hệ (bảng) gồm bộ và thuộc tính, truy vấn khai báo bằng SQL dựa trên mô hình quan hệ của E. F. Codd; tách biểu diễn logic khỏi lưu trữ vật lý và bảo đảm toàn vẹn bằng ràng buộc cùng giao dịch ACID."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower:
  - "[[ACID]]"
  - "[[Chỉ mục (index, B-tree)]]"
  - "[[Giao dịch phân tán]]"
  - "[[Mô hình nhất quán]]"
  - "[[One size fits all]]"
  - "[[Query optimizer]]"
skos:related:
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T17:20:01+07:00"
dateModified: "2026-12-17T19:00:00+07:00"
inLanguage: "vi"
keywords:
  - cs
  - database
  - relational-database
  - sql
  - acid
tags:
  - cs
  - database
  - relational-database
  - sql
  - acid
creativeWorkStatus: "growing"
---

# Cơ sở dữ liệu quan hệ

## Định nghĩa cốt lõi (Definition)

**Cơ sở dữ liệu quan hệ** (relational database) tổ chức dữ liệu thành các **quan hệ** (bảng): mỗi quan hệ là một tập các **bộ** (hàng) trên một lược đồ gồm các **thuộc tính** (cột) với miền giá trị xác định. Mô hình do **E. F. Codd** đề xuất năm 1970 trong bài *A Relational Model of Data for Large Shared Data Banks* (CACM), tách biểu diễn logic khỏi lưu trữ vật lý và cho phép truy vấn khai báo bằng **SQL**.

Ba đặc trưng kỹ thuật:

1. **Tính độc lập dữ liệu** — người dùng hỏi *cần dữ liệu gì*; **query optimizer** quyết định *lấy bằng cách nào* (chọn chỉ mục B-tree, thứ tự join, thuật toán).
2. **Ràng buộc toàn vẹn** — khóa chính, khóa ngoại, miền giá trị, `CHECK`; ví dụ điển hình là *referential integrity* (không để bản ghi tham chiếu mồ côi).
3. **Giao dịch ACID** — nguyên tử (Atomic), nhất quán (Consistent), cô lập (Isolated), bền vững (Durable). Đây cũng là nền của giao dịch phân tán, nơi tính chất nguyên tử phải được bảo đảm qua [[Đồng thuận phân tán]].

## Một chút lịch sử: Ingres và Postgres

- **1970:** Codd công bố mô hình quan hệ tại IBM. Khi đó các hệ thương mại dùng mô hình mạng Codasyl (đi theo con trỏ, ràng buộc chặt vào vật lý) hoặc phân cấp IBM IMS (dữ liệu dạng cây, phải hack thành mạng giới hạn).
- **1972:** tại Berkeley, Gene Wong và Michael Stonebraker bắt đầu **Ingres** — hệ quản trị CSDL quan hệ chạy trên Unix, được khoảng 100 trường đại học dùng. Ingres cũng là vé tenure (1976) của Stonebraker.
- **1980:** Ingres Corporation ra đời để thương mại hoá sản phẩm; cạnh tranh với Oracle thời Larry Ellison.
- **1986–:** **PostgreSQL** nối tiếp Ingres với điểm khác biệt cốt lõi là **hệ kiểu mở rộng** (extensible type system): người dùng định nghĩa kiểu và toán tử riêng (ví dụ point/line/polygon cho GIS, hoặc "bond time" cho trái phiếu — nơi mỗi tháng được tính đúng 30 ngày). Postgres cũng từng thử inheritance và time travel, nhưng bản cài đặt kém nên bị bỏ.

## "One size fits all" không còn đúng

Trong bài *One Size Fits All* (2005), Stonebraker cùng cộng sự lập luận không có một kiến trúc CSDL tối ưu cho mọi loại tải:

- **Column store** (Vertica, ClickHouse) nhanh hơn hàng chục lần cho data warehouse.
- **Stream processing** (StreamBase), **tìm kiếm vector** (Pinecone), **CSDL đồ thị**… đều là những kiến trúc chuyên biệt.
- **PostgreSQL** vẫn là lựa chọn mặc định tuyệt vời ở phân khúc nhỏ: miễn phí, cộng đồng lớn, hệ kiểu phong phú, dễ tìm nhân lực. Nhưng nó không có column store gốc, không hỗ trợ đa nút cho data warehouse lớn, và một CSDL đồ thị thường bị đánh bại nếu chỉ dùng lớp mô hình graph phía trên một CSDL quan hệ.

> [!note] Hệ quả thiết kế
> Mô hình quan hệ không chỉ là "bảng"; nó là **hợp đồng giao diện** giữa dữ liệu logic và engine vật lý. Mọi cải tiến vật lý (column store, chỉ mục đặc biệt, GPU) đều có thể nằm sau cùng một giao diện khai báo SQL.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** [[ACID]], [[Chỉ mục (index, B-tree)]], [[Giao dịch phân tán]], [[Mô hình nhất quán]], [[One size fits all]], [[Query optimizer]]
* **Khái niệm liên quan ngang hàng (Related):** [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]] — lịch sử Ingres/Postgres, query optimizer, phản biện MapReduce và eventual consistency, DBOS, benchmark text-to-SQL.
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]] — bản đồ cụm kiến thức.
- [[Máy trạng thái hữu hạn]] — mô hình nền của sao chép trạng thái và [[Đồng thuận phân tán]].

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc lý thuyết:** E. F. Codd (1970), *A Relational Model of Data for Large Shared Data Banks*, Communications of the ACM.
- **Nguồn trong vault:** [[Phỏng vấn Mike Stonebraker - Cơ sở dữ liệu quan hệ và Postgres]]; transcript gốc `_support/Turing Award Winner_ Disagreeing with Google, Postgres, Future Problems _ Mike Stonebraker-en.srt`.
- **Wikipedia:** [Relational database](https://en.wikipedia.org/wiki/Relational_database), [Relational model](https://en.wikipedia.org/wiki/Relational_model).
