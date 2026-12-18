---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180006"
name: "Bakery algorithm"
skos:prefLabel: "Bakery algorithm"
skos:altLabel:
  - "Thuật toán tiệm bánh"
  - "Lamport's bakery algorithm"
skos:definition: "Thuật toán loại trừ tương hỗ của Lamport (1974): mỗi tiến trình lấy một số thứ tự như khách lấy số ở quầy, tiến trình có số nhỏ hơn (hoặc bằng nhưng ID nhỏ hơn) được vào vùng găng."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Happens-before]]"
  - "[[Đồng hồ logic]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:06+07:00"
dateModified: "2026-12-18T09:10:00+07:00"
inLanguage: "vi"
keywords:
  - bakery-algorithm
  - mutual-exclusion
  - lamport
tags:
  - bakery-algorithm
  - mutual-exclusion
  - lamport
source: "https://en.wikipedia.org/wiki/Lamport%27s_bakery_algorithm"
creativeWorkStatus: "seed"
---

# Bakery algorithm

## Định nghĩa cốt lõi (Definition)

**Bakery algorithm** (thuật toán tiệm bánh của Leslie Lamport, 1974) là thuật toán loại trừ tương hỗ cho `N` tiến trình trong bộ nhớ dùng chung: muốn vào vùng găng (critical section), mỗi tiến trình tự rút một **số thứ tự** tăng dần, rồi chỉ được vào khi cặp `(số thứ tự, ID tiến trình)` của nó nhỏ nhất trong các tiến trình đang chờ. Thuật toán không cần phép nguyên tử read-modify-write như test-and-set hay compare-and-swap: mỗi tiến trình chỉ ghi thanh ghi của riêng mình, và thuật toán vẫn đúng khi phép đọc chạy đua với phép ghi. Kết quả là hàng đợi công bằng theo thứ tự đến trước, phục vụ trước (first-come, first-served) — điều nhiều thuật toán khoá đơn giản hơn không bảo đảm.

## Trực giác & ẩn dụ

Hãy hình dung quầy bánh mì: mỗi khách lấy một tờ số, ai có số nhỏ hơn được phục vụ trước. Điểm khớp: thứ tự được mã hoá bằng con số mọi người đều thấy, và khi hai người trùng số thì có luật phá hoà bằng ID. Điểm **không khớp**: ở quầy thật, máy phát số là thiết bị nguyên tử nên không bao giờ có hai tờ trùng số; ở đây mỗi tiến trình tự tính `1 + max(...)` nên hai tiến trình có thể chọn cùng số, và lúc đang ghi số thì người khác có thể đọc phải giá trị dở dang. Thuật toán bù bằng biến `choosing[i]`: ai đang rút số thì giơ biển, người khác phải đợi đọc xong mới xét. Ẩn dụ cũng không cho thấy chi phí thật: số thứ tự trong lý thuyết không bị chặn trên.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Vai trò |
|---|---|---|
| Lý thuyết | Bài toán loại trừ tương hỗ: mutual exclusion, progress, bounded waiting; quan hệ happens-before | Ba điều kiện đúng cần chứng minh; Bakery đạt first-come, first-served |
| Cơ chế | `choosing[i]`, `number[i]`, điều kiện chờ `(number[j], j) < (number[i], i)` | Tạo thứ tự toàn phần trên các tiến trình đang chờ mà không cần thao tác nguyên tử |
| Hệ thật | Thanh ghi single-writer, bộ nhớ tuần tự (sequential consistency), hàng rào bộ nhớ | Dùng khi không có CAS hoặc trong hệ chia sẻ đĩa SCSI; cần fence vì CPU/tối ưu hoá có thể đảo thứ tự |
| Trong vault | [[Happens-before]], [[Đồng hồ logic]], [[Đồng thuận phân tán]] | Ví dụ nền cho tư duy thứ tự từng phần và sự kiện đồng thời của Lamport |

## Ví dụ dẫn chứng (worked example)

Ví dụ minh hoạ với ba tiến trình `P1`, `P2`, `P3`, ban đầu `number = [0,0,0]` và `choosing = [false,false,false]`.

1. `P1` giơ cờ `choosing[1] = true`, tính `1 + max(0,0,0) = 1`, ghi `number[1] = 1`, hạ cờ.
2. `P2` cũng giơ cờ và đọc bảng số **trước khi** `P1` ghi, nên cũng tính được `max = 0` và ghi `number[2] = 1` — hai tiến trình trùng số.
3. `P3` rút số sau, thấy `max = 1`, nhận `number[3] = 2`.

Cặp xét ưu tiên là `(số, ID)`: `P1 = (1,1)`, `P2 = (1,2)`, `P3 = (2,3)`. Theo thứ tự từ điển, `P1` nhỏ nhất nên vào vùng găng trước; `P2` chờ `P1` và thắng `P3` nhờ số nhỏ hơn. Khi `P1` xong, nó gán `number[1] = 0`; `P2` vào, rồi `P3`. Kết quả đúng thứ tự `P1 → P2 → P3` dù `P1`, `P2` cùng số.

Nếu không có `choosing`, `P2` có thể đọc `number[1] = 0` trong lúc `P1` chưa ghi xong, tưởng `P1` không có nhu cầu và cùng vào vùng găng. Với `choosing`, `P2` phải đợi `choosing[1] = false`, khi đó `number[1]` đã ổn định. Ngay cả khi phép đọc rơi đúng lúc đang ghi và trả giá trị bất kỳ, `choosing` vẫn bảo vệ: giá trị rác chỉ được xét sau khi cờ đã hạ.

## So sánh & phân biệt

| Tiêu chí | Bakery algorithm | Peterson | Ticket lock |
|---|---|---|---|
| Số tiến trình | `N` tuỳ ý | 2 | `N` tuỳ ý |
| Nguyên thuỷ cần có | Thanh ghi đơn ghi, đọc/ghi thường (cần nhất quán tuần tự) | Ghi/đọc nguyên tử hai biến | Phép `fetch-and-add` nguyên tử |
| Công bằng | First-come, first-served | Không đối xứng, chỉ đảm bảo tiến triển | First-come, first-served |
| Nhược điểm | Số thứ tự không chặn, chờ bận `O(N)` mỗi lần xét | Chỉ hai tiến trình | Phụ thuộc phần cứng hỗ trợ |

Hiểu lầm thường gặp: (1) Bakery là thuật toán đồng thuận phân tán — không, bản gốc dùng bộ nhớ dùng chung; muốn chạy qua mạng phải mô phỏng thanh ghi dùng chung bằng thông điệp. (2) "Không cần nguyên tử" tức chạy được trên mọi kiến trúc — thuật toán giả định nhất quán tuần tự; compiler/CPU hiện đại cần hàng rào bộ nhớ. (3) Trùng số là lỗi — trùng số được thiết kế sẵn và phá hoà bằng ID.

## Ứng dụng trong vault & thực tế

- Trong vault, Bakery nối bài toán đồng thời với tư duy thời gian logic: cặp `(number, ID)` là tiền thân tinh thần của [[Đồng hồ logic]] và [[Happens-before]]. Đọc thêm [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] về bối cảnh 1972–1974 và vì sao chứng minh bất biến quan trọng hơn "cảm giác đúng".
- Thực tế: dùng khi phần cứng không có CAS, trong hệ chia sẻ đĩa, hoặc làm bài học thiết kế cơ chế cấp số: định danh duy nhất cộng luật phá hoà tạo thứ tự toàn phần mà không cần đồng hồ vật lý. Đây là tiền đề lịch sử dẫn tới [[Đồng thuận phân tán]], [[Paxos]], [[Raft]].

## Sai lầm thường gặp & câu hỏi tự kiểm

**Sai lầm thường gặp**
- "Cần số vô hạn nên không thực dụng": lý thuyết dùng số không chặn; bản cài đặt có thể dùng số giới hạn kèm luật tái sử dụng an toàn, đổi lại phức tạp hơn.
- "Chỉ so `number`, khỏi so ID": trùng số sẽ không có thứ tự toàn phần và có thể cùng vào vùng găng.
- "Bỏ `choosing` cho gọn": đó chính là chỗ sinh race condition giữa lúc tính số và đọc số.

**Câu hỏi tự kiểm**
1. Vì sao `number[j] = 0` không thể dùng để xét ưu tiên mà phải kèm điều kiện `number[j] != 0`?
2. Nếu `P1` và `P2` cùng nhận số `5`, điều gì quyết định ai vào trước?
3. Bỏ `choosing[i]` thì chuỗi xen kẽ nào khiến hai tiến trình cùng vào vùng găng?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Happens-before]], [[Đồng hồ logic]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- [[Happens-before]] — quan hệ nhân quả mà Bakery giúp minh hoạ
- [[Đồng hồ logic]] — cấp số thứ tự như một dạng đồng hồ logic
- [[Đồng thuận phân tán]] — bước phát triển phân tán sau này
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]] — bản đồ cụm kiến thức

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Lamport%27s_bakery_algorithm>
- **Bài báo gốc:** L. Lamport, *A New Solution of Dijkstra's Concurrent Programming Problem*, Communications of the ACM 17(8), 1974 — [danh mục công trình của Lamport](https://lamport.azurewebsites.net/pubs/pubs.html)
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
