---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180022"
name: "TLA+ (kiểm chứng mô hình)"
skos:prefLabel: "TLA+ (kiểm chứng mô hình)"
skos:altLabel:
  - "TLA+"
  - "Temporal Logic of Actions"
  - "TLC"
skos:definition: "Ngôn ngữ đặc tả hình thức của Leslie Lamport dựa trên Temporal Logic of Actions, dùng để mô tả hệ đồng thời/phân tán và kiểm tra các tính chất an toàn, tiến triển bằng model checker TLC."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Hệ thống hình thức]]"
skos:narrower: []
skos:related:
  - "[[Chứng minh phân cấp]]"
  - "[[Đồng thuận phân tán]]"
  - "[[Hệ thống hình thức]]"
dateCreated: "2026-12-17T18:00:22+07:00"
dateModified: "2026-12-18T09:14:00+07:00"
inLanguage: "vi"
keywords:
  - tla+
  - model-checking
  - formal-specification
  - tlc
tags:
  - tla+
  - model-checking
  - formal-specification
  - tlc
source: "https://en.wikipedia.org/wiki/TLA%2B"
creativeWorkStatus: "growing"
---

# TLA+ (kiểm chứng mô hình)

## Định nghĩa cốt lõi (Definition)

**TLA+** là ngôn ngữ đặc tả hình thức do Leslie Lamport phát triển, dựa trên **Temporal Logic of Actions** (TLA, bài báo 1994; ngôn ngữ TLA+ ra đời 1999 và sách *Specifying Systems* 2002). Một đặc tả TLA+ mô tả hệ như một **máy trạng thái toán học**: trạng thái là phép gán giá trị cho các biến; một bước là quan hệ giữa trạng thái cũ và mới; một hành vi (behavior) là chuỗi trạng thái vô hạn. Công cụ **TLC** kiểm chứng mô hình bằng cách duyệt vét cạn không gian trạng thái hữu hạn để tìm vi phạm bất biến (an toàn) hoặc deadlock và in ra vệt trạng thái (trace) dẫn tới lỗi; **PlusCal** là cú pháp giống mã giả dịch sang TLA+; **TLAPS** là hệ chứng minh cho các tính chất vượt quá phạm vi hữu hạn.

## Trực giác & ẩn dụ

TLA+ giống **bản vẽ kiến trúc cho phần mềm tương tranh** thay vì bản nháp thi công: kiến trúc sư vẽ mọi lối đi và ống nước trước khi xây, còn TLA+ mô tả mọi trạng thái và mọi bước chuyển có thể xảy ra trước khi viết code. Với TLC, ẩn dụ gần hơn là **duyệt toàn bộ cây trò chơi** thay vì chơi thử vài ván: nếu bàn cờ hữu hạn, máy đi hết mọi thế cờ và chỉ ra nước đi dẫn tới thua.

Ẩn dụ khớp ở tính **vét cạn**: các lỗi tương tranh hiếm (race chỉ xảy ra với một thứ tự chen ngang cụ thể) vẫn bị bắt vì TLC duyệt mọi thứ tự có thể. Nó **chưa khớp** ở hai điểm: (1) bản vẽ kiến trúc không chứng minh công trình không sập, còn TLA+ chỉ đúng khi mô hình hoá đúng và khi giả định môi trường đúng; (2) TLC chỉ kiểm tra **mô hình hữu hạn** (vài tiến trình, vài giá trị), không chứng minh cho mọi `N` — muốn thế cần chứng minh bằng TLAPS hoặc lập luận toán học; (3) bùng nổ không gian trạng thái (state explosion) khiến mô hình lớn không duyệt nổi.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung |
|---|---|
| Lý thuyết | Logic thời gian: `□P` (luôn luôn), `◇P` (cuối cùng), công bằng yếu/mạnh `WF`/`SF`; an toàn (bad thing không xảy ra) và tiến triển (good thing cuối cùng xảy ra); dựa trên lý thuyết tập hợp |
| Cơ chế | Mô-đun gồm `Init`, hành động `Next` (quan hệ trạng thái kế tiếp, biến không nháy `x` và `x'`), đặc tả `Init ∧ [][Next]_vars`; TLC duyệt BFS và kiểm tra `INVARIANT`; PlusCal cho thuật toán tuần tự; TLAPS cho chứng minh phân cấp |
| Hệ thật | AWS dùng TLA+ từ 2011, từng phát hiện lỗi trong DynamoDB, S3, EBS với vệt lỗi dài tới 35 bước; Microsoft dùng cho Xbox 360 và Azure Cosmos DB |
| Trong vault | Nối [[Hệ thống hình thức]], [[Logic toán học]], [[Chứng minh phân cấp]], [[Máy trạng thái hữu hạn]] và [[Đồng thuận phân tán]] qua [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] |

## Ví dụ dẫn chứng (worked example)

Mô hình hoá lỗi "lost update" với hai tiến trình cùng tăng biến `x` theo kiểu đọc rồi ghi (ví dụ minh hoạ, viết rút gọn):

```tla
---- MODULE LostUpdate ----
EXTENDS Naturals
VARIABLES x, r1, r2, pc1, pc2

Init == x = 0 /\ r1 = 0 /\ r2 = 0 /\ pc1 = "read" /\ pc2 = "read"

P1 == \/ pc1 = "read"  /\ r1' = x /\ pc1' = "write" /\ UNCHANGED <<x, r2, pc2>>
      \/ pc1 = "write" /\ x' = r1 + 1 /\ pc1' = "done" /\ UNCHANGED <<r1, r2, pc2>>

P2 == \/ pc2 = "read"  /\ r2' = x /\ pc2' = "write" /\ UNCHANGED <<x, r1, pc1>>
      \/ pc2 = "write" /\ x' = r2 + 1 /\ pc2' = "done" /\ UNCHANGED <<r2, r1, pc1>>

Next == P1 \/ P2
Spec == Init /\ [][Next]_<<x, r1, r2, pc1, pc2>>

NoLostUpdate == (pc1 = "done" /\ pc2 = "done") => x = 2
====
```

TLC bắt đầu từ trạng thái `x=0`, duyệt mọi bước xen kẽ. Nó tìm thấy vệt phản ví dụ chỉ 4 bước: `P1` đọc `r1=0` → `P2` đọc `r2=0` → `P1` ghi `x=1` và xong → `P2` ghi `x=1` và xong. Lúc này `pc1 = pc2 = "done"` nhưng `x = 1`, vi phạm `NoLostUpdate`. Trong các thứ tự tuần tự (`P1` đọc, ghi rồi `P2` đọc, ghi), `x = 2` nên bất biến đúng — nhưng TLC không dừng ở đó, nó chỉ ra thứ tự chen ngang làm hỏng. Muốn kiểm tra tiến triển, ta viết tính chất thời gian như `◇(pc1 = "done" /\ pc2 = "done")` và khai báo công bằng `WF_...`; với TLC, cần cấu hình các hằng số hữu hạn và tùy chọn kiểm tra `PROPERTY`.

## So sánh & phân biệt

| Công cụ / cách tiếp cận | Điểm giống | Khác biệt chính |
|---|---|---|
| TLA+ / TLC | Đặc tả toán học hệ trạng thái | Duyệt hữu hạn để tìm phản ví dụ; hợp cho hệ tương tranh/phân tán; có TLAPS cho chứng minh |
| Alloy | Cũng là mô hình hoá + tìm phản ví dụ | Dựa trên quan hệ và logic bậc nhất, phạm vi hữu hạn; thiên về cấu trúc dữ liệu hơn chuỗi thời gian |
| Coq / Lean / Isabelle | Chứng minh hình thức | Là trợ lý chứng minh tương tác, chứng minh cho mọi `N`; viết chứng minh nặng hơn, không có model checker vét cạn miễn phí |
| Kiểm thử/chaos testing | Tìm lỗi thực tế | Chỉ chạy một số mẫu thực thi; không vét cạn không gian thiết kế, nhưng kiểm tra được code thật thay vì mô hình |

Hiểu lầm thường gặp: (1) "TLC chứng minh hệ đúng với mọi số nút" — không, chỉ với cấu hình hữu hạn đã chọn; muốn mọi `N` phải có chứng minh. (2) "TLA+ là ngôn ngữ lập trình" — nó là ngôn ngữ toán học để đặc tả; PlusCal chỉ là cú pháp tiện viết thuật toán, không chạy trực tiếp. (3) "Đặc tả đúng thì code chắc chắn đúng" — còn khoảng cách hiện thực hoá (refinement); phải chứng minh hoặc kiểm chứng code khớp đặc tả. (4) "TLA+ chỉ để tìm bug, không tạo giá trị tài liệu" — kinh nghiệm AWS cho thấy đặc tả TLA+ còn là tài liệu thiết kế chính xác và công cụ thảo luận.

## Ứng dụng trong vault & thực tế

- Trong vault: TLA+ là con của [[Hệ thống hình thức]] trong cây SKOS và liên quan trực tiếp [[Chứng minh phân cấp]] (cùng triết lý "viết ra mới biết mình hiểu" của Lamport), [[Máy trạng thái hữu hạn]] (mô hình trạng thái) và [[Đồng thuận phân tán]] (Paxos/Raft là đối tượng được đặc tả và kiểm chứng). Xem thêm [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]].
- Thực tế: trước khi viết code cho giao thức phân tán, khoá phân tán, sao chép máy trạng thái hay giao dịch, kỹ sư viết đặc tả TLA+ nhỏ rồi cho TLC chạy; lỗi thiết kế bị bắt với chi phí thấp hơn nhiều so với lỗi ngoài production. Khi hệ có tham số vô hạn, người ta kết hợp TLC (bắt lỗi nhỏ nhanh) với TLAPS (chứng minh tổng quát).

## Sai lầm thường gặp & câu hỏi tự kiểm

**Sai lầm thường gặp**
- Đặc tả quá lớn ngay từ đầu khiến TLC bùng nổ trạng thái; nên bắt đầu mô hình nhỏ, trừu tượng đúng chỗ.
- Quên rằng một đặc tả chỉ đúng với **giả định** đã ghi (fairness, lỗi, thời gian); bug nằm ngoài giả định vẫn lọt.
- Nhầm "model checker không tìm thấy lỗi" với "đã chứng minh đúng".

**Câu hỏi tự kiểm**
1. Vì sao `Spec == Init /\ [][Next]_vars` là an toàn nhưng chưa nói gì về tiến triển? Cần thêm gì để nói liveness?
2. TLC có bắt được lỗi trong vệt `P1` đọc, `P2` đọc, `P1` ghi, `P2` ghi không? Vì sao đó là phản ví dụ cho `NoLostUpdate`?
3. Khi nào cần dùng TLAPS thay vì (hoặc bên cạnh) TLC?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Hệ thống hình thức]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Chứng minh phân cấp]], [[Đồng thuận phân tán]], [[Hệ thống hình thức]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Hệ thống hình thức]]
- [[Chứng minh phân cấp]] — chứng minh có cấu trúc nhiều tầng của Lamport
- [[Máy trạng thái hữu hạn]] — mô hình trạng thái nền
- [[Đồng thuận phân tán]] — đối tượng thường được đặc tả bằng TLA+
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/TLA%2B>
- **Trang chính thức:** [TLA+ — Leslie Lamport](https://lamport.azurewebsites.net/tla/tla.html)
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Hệ thống hình thức]]
