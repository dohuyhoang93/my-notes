---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180012"
name: "FLP impossibility"
skos:prefLabel: "FLP impossibility"
skos:altLabel:
  - "FLP theorem"
  - "Định lý FLP"
  - "Fischer-Lynch-Paterson"
skos:definition: "Định lý Fischer–Lynch–Paterson (1985): trong hệ bất đồng bộ hoàn toàn, không có thuật toán đồng thuận tất định nào vừa bảo đảm an toàn vừa bảo đảm tiến triển khi có dù chỉ một nút hỏng kiểu crash."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Paxos]]"
  - "[[Raft]]"
  - "[[Lý thuyết CAP]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:12+07:00"
dateModified: "2026-12-18T09:12:00+07:00"
inLanguage: "vi"
keywords:
  - flp
  - impossibility
  - asynchrony
  - consensus
tags:
  - flp
  - impossibility
  - asynchrony
  - consensus
source: "https://en.wikipedia.org/wiki/Consensus_(computer_science)#Impossibility_results"
creativeWorkStatus: "growing"
---

# FLP impossibility

## Định nghĩa cốt lõi (Definition)

**Định lý FLP** (Fischer–Lynch–Paterson, 1985): trong hệ thông điệp **bất đồng bộ hoàn toàn** — không có giới hạn trên cho độ trễ — **không tồn tại** thuật toán đồng thuận **tất định** nào vừa bảo đảm **an toàn** (mọi tiến trình quyết định cùng giá trị) vừa bảo đảm **tiến triển** (mọi tiến trình lành cuối cùng quyết định) khi có **dù chỉ một** tiến trình hỏng kiểu crash. Nói gọn: không thể đồng thời có bất đồng bộ, chịu một lỗi crash, và quyết định chắc chắn trong thời gian hữu hạn. [[Paxos]]/[[Raft]] sống bằng cách **nhượng bộ tiến triển** — giữ an toàn tuyệt đối, chỉ hoàn tất khi mạng đủ ổn định hoặc nhờ ngẫu nhiên.

## Trực giác & ẩn dụ

Ẩn dụ: **hai người hẹn qua thư**. A hỏi "9 giờ nhé?", B đáp "được". Nhưng thư có thể đến chậm vô hạn; A không phân biệt được **"B đang chậm"** với **"B đã chết"**. A đợi mãi thì treo; A quyết định một mình sau vài giây thì B (còn sống, chỉ chậm) có thể quyết định việc khác — hai người lệch nhau. Đó là mầm chứng minh: **không phân biệt được chậm với chết**.

Ẩn dụ khớp ở chỗ: nó bắt đúng ba giả định (không biết trần trễ; một nút có thể im lặng; thuật toán phải quyết định trong mọi lịch trình hợp lệ). Chỗ **chưa khớp**: câu chuyện hai người dễ khiến ta nghĩ "thêm người là xong"; FLP đúng cho **mọi số nút**, vì kẻ địch là **lịch trình bất đồng bộ**, không phải thiếu phiếu. Ngoài ra thông điệp có thể bị hoãn **vô hạn** dù mỗi thời điểm vẫn "sắp tới".

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Ý nghĩa thực dụng |
|---|---|---|
| **Định lý** | Bất đồng bộ + 1 crash + tất định ⇒ không có thuật toán đồng thuận *wait-free* | Giới hạn toán học, không phải lỗi hiện thực |
| **Cơ chế chứng minh** | Tồn tại cấu hình **bivalent**; kẻ địch chọn bước hợp lệ giữ hệ bivalent mãi | An toàn buộc chờ thêm thông tin trước khi quyết định |
| **Ngoại lệ thoát** | Ngẫu nhiên (Ben-Or, Rabin); **bán đồng bộ** (Dwork–Lynch–Stockmeyer 1988); đồng hồ/failure detector | Giải thích giả định của giao thức thực tế |
| **Hệ thống thật** | [[Paxos]], [[Raft]]: safety không phụ thuộc thời gian; liveness nhờ timeout/leader ổn định | Timeout là *giả định*, không phải sự thật |
| **Trong vault này** | [[Đồng thuận phân tán]], [[Fail-stop]], [[Lý thuyết CAP]], [[Chứng minh phân cấp]] | Nhánh "giới hạn hình thức" cạnh [[Định lý bất toàn - Godel]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải chứng minh đầy đủ.)*

**Bước 1 — cấu hình bivalent.** Ba nút A, B, C, mỗi nút đề xuất 0 hoặc 1; luật hợp lệ: quyết định phải là giá trị được đề xuất. Cấu hình toàn 0 buộc quyết định 0; toàn 1 buộc quyết định 1. Đổi input từng nút một từ toàn 0 sang toàn 1: ở đâu đó phải có cấu hình mà **cả 0 lẫn 1 còn khả thi** (bivalent) — vì nếu không, chỉ một nút đổi input đã buộc kết quả đổi, điều không thể xảy ra mà không có ai phát hiện (nút hỏng không bị lộ).

**Bước 2 — kẻ lên lịch giữ bivalence.** Từ cấu hình bivalent, xét bước kế tiếp (chuyển tin nhắn tới một nút). FLP chứng minh luôn **tồn tại** một bước (hoặc cách hoãn bước) vẫn dẫn tới cấu hình bivalent. Kẻ lên lịch cứ chọn các bước đó:
- Hệ không bao giờ tới cấu hình **univalent** (quyết định đã bị ép), nên không ai được phép quyết định.
- Trong lúc đó, hoãn mãi tin nhắn của một nút — hệ trông y như nút đó đã crash.

**Kết luận thao tác được:** an toàn của Paxos/Raft **không** dùng timeout; timeout chỉ để *đổi leader* (tiến triển). Nếu timeout cấu hình sai, hệ có thể chậm hoặc bầu cử liên tục nhưng **không bao giờ** chốt hai giá trị trái nhau.

## So sánh & phân biệt

| Tiêu chí | **FLP impossibility** | **[[Lý thuyết CAP]]** | **[[Đồng thuận phân tán]] (các thuật toán cụ thể)** |
|---|---|---|---|
| Đối tượng | Hệ bất đồng bộ + 1 crash, tất định | Hệ phân tán khi có **chia cắt mạng** (dù mạng đồng bộ hay không) | Thuật toán cụ thể (Paxos, Raft, BFT) |
| Đánh đổi cốt lõi | An toàn vs. tiến triển **trong thời gian hữu hạn** | Nhất quán vs. sẵn sàng khi partition | Chọn mô hình lỗi, quorum, giả định thời gian |
| Cách "thoát" | Bán đồng bộ / ngẫu nhiên / giới hạn nghiêm ngặt | Chọn CP hoặc AP theo tình huống (PACELC bổ sung độ trễ) | Timeout, leader, quorum, random backoff |
| Dùng khi nào | Giải thích vì sao cần timeout & vì sao safety tách khỏi liveness | Chọn mô hình nhất quán cho dịch vụ | Thiết kế hệ thống thật |

**Hiểu lầm thường gặp:** (a) "FLP nói đồng thuận là không thể" — sai; nó nói **ba điều kiện cùng lúc** là không thể. (b) "Thêm nút là tránh được FLP" — sai. (c) "Vì FLP nên timeout là vô nghĩa" — ngược lại: timeout *chính là* cách đưa giả định thời gian vào để lấy lại liveness.

## Ứng dụng trong vault & thực tế

- **Đọc Paxos/Raft đúng:** [[Paxos]]/[[Raft]] bảo đảm **safety** bất chấp thời gian; **liveness** cần leader ổn định (bán đồng bộ) — câu trả lời cho "vì sao cần election timeout?".
- **Mô hình lỗi:** FLP áp dụng cho [[Fail-stop]]; với lỗi tuỳ ý, [[Byzantine fault tolerance]] cần N ≥ 3f+1.
- **Liên hệ nhận thức luận:** cùng họ với [[Giả định thế giới đóng]] và [[Định lý bất toàn - Godel]] — **giới hạn do cấu trúc vấn đề**. [[Chứng minh phân cấp]] là cách diễn đạt các chứng minh này.
- **Kiểm chứng:** [[TLA+ (kiểm chứng mô hình)]] tách bất biến an toàn khỏi tính tiến triển.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1:** Đồng nhất "bất đồng bộ" với "mạng chậm" — bất đồng bộ là **không có trần** độ trễ.
- **Lỗi 2:** Cho rằng ngẫu nhiên "đánh lừa" định lý — ngẫu nhiên làm điều kiện tất định không còn áp dụng, đổi lại kết thúc chỉ với xác suất 1.
- **Lỗi 3:** Nói FLP phủ định CAP — hai định lý khác trục: thời gian/lịch trình vs chia cắt mạng.
- **Hỏi:** Vì sao chứng minh cần **ít nhất hai giá trị**? Giả định nào giúp Paxos tiến triển ở mô hình bán đồng bộ? Thuật toán ngẫu nhiên trả giá gì?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Paxos]], [[Raft]], [[Lý thuyết CAP]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Đồng thuận phân tán]]
- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Fail-stop]]
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Consensus_(computer_science)#Impossibility_results>
- **Bài báo gốc:** M. J. Fischer, N. A. Lynch, M. S. Paterson, *Impossibility of Distributed Consensus with One Faulty Process* (JACM, 1985).
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
