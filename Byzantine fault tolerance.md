---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180007"
name: "Byzantine fault tolerance"
skos:prefLabel: "Byzantine fault tolerance"
skos:altLabel:
  - "BFT"
  - "Byzantine generals"
  - "Byzantine fault-tolerant"
skos:definition: "Khả năng của hệ phân tán tiếp tục hoạt động đúng khi một số nút hỏng tuỳ ý (gửi thông điệp sai, giả mạo, im lặng có chủ đích), xuất phát từ bài toán Byzantine generals của Lamport, Shostak và Peace (1982)."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Fail-stop]]"
  - "[[Paxos]]"
  - "[[Đồng thuận phân tán]]"
dateCreated: "2026-12-17T18:00:07+07:00"
dateModified: "2026-12-18T09:11:00+07:00"
inLanguage: "vi"
keywords:
  - byzantine
  - fault-tolerance
  - bft
  - byzantine-generals
tags:
  - byzantine
  - fault-tolerance
  - bft
  - byzantine-generals
source: "https://en.wikipedia.org/wiki/Byzantine_fault"
creativeWorkStatus: "growing"
---

# Byzantine fault tolerance

## Định nghĩa cốt lõi (Definition)

**Byzantine fault tolerance (BFT)** là năng lực của hệ phân tán chịu được lỗi **tuỳ ý** (Byzantine): nút hỏng có thể im lặng, gửi thông điệp sai, gửi thông điệp mâu thuẫn cho các nút khác nhau hoặc giả mạo nguồn gửi, thay vì chỉ dừng hẳn như [[Fail-stop]]. Giao thức BFT phải giữ được ba tính chất: **thoả thuận** (mọi nút trung thực chốt cùng một quyết định), **hợp lệ** (nếu chỉ huy trung thực thì quyết định đúng là lệnh của chỉ huy) và **kết thúc** (các nút trung thực cuối cùng ra quyết định). Khái niệm xuất phát từ bài toán *Byzantine Generals* của Lamport, Shostak và Peace (1982), và ngày nay là nền của PBFT, Tendermint/HotStuff, blockchain BFT và các hệ điều khiển chịu lỗi phần cứng.

## Trực giác & ẩn dụ

Bài toán *tướng Byzantine*: nhiều đạo quân vây thành, chỉ huy gửi lệnh "tấn công" hay "rút lui" qua sứ giả; một số tướng là phản bội và có thể nói dối tuỳ ý. Ẩn dụ khớp ở chỗ: không có trọng tài đáng tin, khoảng cách địa lý tương đương mạng không đồng bộ, và kẻ phản bội có thể **equivocate** — gửi "tấn công" cho người này, "rút lui" cho người khác. Nó cũng cho thấy giới hạn thông tin: một tướng trung thực chỉ nghe hai câu mâu thuẫn không thể biết ai nói dối.

Ẩn dụ **chưa khớp** ở ba điểm: (1) lỗi Byzantine trong máy tính thường không phải người xấu — một lỗi bit, firmware lỗi hay lỗi phần cứng cũng tạo ra thông điệp tuỳ ý; (2) nếu có chữ ký số không thể giả mạo thì luật chơi thay đổi (sứ giả không thể giả mạo lệnh của tướng khác); (3) bài toán gốc giả định mạng đồng bộ có giới hạn thời gian, còn hệ thực tế bất đồng bộ phải thêm giả định thời gian hoặc dùng giao thức xác suất.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung |
|---|---|
| Lý thuyết | Mô hình lỗi tuỳ ý; các ngưỡng bất khả thi/khả thi: thông điệp "miệng" (oral) cần `N ≥ 3f+1`; có chữ ký không giả mạo được cần ít nút hơn nhiều (`N ≥ f+2`, thường phát biểu bảo thủ là `2f+1`) |
| Cơ chế | Thông điệp miệng: thuật toán đệ quy `OM(f)` đa số hoá từng vòng; có chữ ký: `SM(f)` chuyển tiếp lệnh đã ký; thực tế dùng quorum `2f+1` trên `3f+1` replica để hai quorum luôn giao nhau ở ít nhất một nút trung thực |
| Hệ thật | PBFT (Castro–Liskov, 1999), Tendermint, HotStuff, hệ điều khiển máy bay (ví dụ mạng SAFEbus trên Boeing 777/787 theo tài liệu công khai), mạng blockchain có tập validator xác định |
| Trong vault | [[Đồng thuận phân tán]] khi mở rộng sang lỗi tuỳ ý; đối lập với [[Fail-stop]]; nền của [[Replicated state machine]] phiên bản BFT; giới hạn với [[FLP impossibility]] |

## Ví dụ dẫn chứng (worked example)

Xét `f = 1` nút phản bội (ví dụ minh hoạ, theo đúng lập luận của bài báo gốc).

**Ba tướng, không chữ ký — bất khả thi.** Chỉ huy `C` phản bội gửi "tấn công" cho `L1` và "rút lui" cho `L2`. `L1`, `L2` trao đổi với nhau: `L1` nghe `L2` nói "rút lui". `L1` không thể phân biệt `C` phản bội hay `L2` phản bội (vì thông điệp miệng có thể bị bịa). Mọi quyết định của `L1` đều có thể bị `L2` làm ngược lại. Với `f = 1` cần `3f+1 = 4` nút.

**Bốn tướng, không chữ ký — giải được.** `C` + `L1`, `L2`, `L3`. Nếu `C` trung thực, người trung thực nhận trực tiếp lệnh đúng; kẻ phản bội chỉ là 1 phiếu sai trong 3 phiếu khi các tướng trao đổi lại, đa số thắng. Nếu `C` phản bội: giả sử `C` gửi `L1`: "tấn công", `L2`: "rút lui", `L3`: "tấn công". Mỗi tướng trung thực chuyển tiếp lệnh nhận được cho hai người kia; cả ba đều thấy tập `{tấn công, rút lui, tấn công}` và bỏ phiếu đa số → "tấn công". Quyết định thống nhất dù chỉ huy nói dối.

**Ba nút khi có chữ ký — giải được.** `C` phản bội gửi lệnh đã ký "tấn công" cho `L1`, "rút lui" cho `L2`. `L1` và `L2` chuyển tiếp chứng chỉ đã ký cho nhau. Cả hai thấy cùng tập hai lệnh mâu thuẫn, biết chắc `C` phản bội (không ai giả được chữ ký), và áp dụng cùng một luật chọn (ví dụ mặc định "rút lui"). Với `f = 2`: thông điệp miệng cần `3·2+1 = 7` nút; thực tế một cụm BFT điển hình vẫn dùng `3f+1` vì cần quorum giao nhau.

## So sánh & phân biệt

| Tiêu chí | [[Fail-stop]] | Byzantine fault tolerance | Omission |
|---|---|---|---|
| Nút lỗi làm gì | Dừng hẳn, im lặng | Làm bất cứ gì: sai, mâu thuẫn, giả mạo | Mất một số thông điệp |
| Chi phí tối thiểu cho đồng thuận (`f` lỗi) | `2f+1` nút (đa số), ví dụ 3 nút chịu 1 lỗi | `3f+1` nút, ví dụ 4 nút chịu 1 lỗi, 7 nút chịu 2 lỗi | Phụ thuộc mô hình mạng và giao thức |
| Ví dụ | Raft, Paxos, etcd | PBFT, Tendermint/HotStuff | Mạng gửi thư có thể rơi thông điệp |
| Khi nào dùng | Hệ tin cậy nội bộ, lỗi chủ yếu là crash | Có thành phần không tin cậy, blockchain, hàng không, hệ chịu lỗi phần cứng tuỳ ý | Khi kênh truyền không đáng tin nhưng nút không nói dối |

Cần phân biệt **Byzantine fault** (hiện tượng) với **BFT** (khả năng chịu đựng). Một hiểu lầm phổ biến là "có chữ ký số thì chỉ cần 2 nút" hay "BFT luôn rẻ hơn nhờ chữ ký": chữ ký giúp bài toán tướng chỉ huy/chuyển tiếp thông điệp, nhưng đồng thuận trạng thái phân tán thực tế (PBFT) vẫn cần `3f+1` replica vì quorum phải giao nhau vượt quá `f` nút. Hiểu lầm khác: "Byzantine chỉ xảy ra khi bị hacker tấn công" — lỗi phần cứng và phần mềm cũng tạo hành vi tuỳ ý. Cuối cùng, proof-of-work của Bitcoin **không** phải BFT cổ điển: nó đạt đồng thuận xác suất nhờ khuyến khích kinh tế, không có ngưỡng `3f+1` trên tập validator đã biết.

## Ứng dụng trong vault & thực tế

- Trong vault: đọc cùng [[Đồng thuận phân tán]] (bài toán nền), [[Fail-stop]] (đối chiếu), [[FLP impossibility]] (vì sao bất đồng bộ cộng thêm một lỗi đã chặn tiến triển) và [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] (Lamport kể con số 4 máy cho 1 lỗi không chữ ký, 3 máy khi có chữ ký, và câu hỏi từ Boeing).
- Thực tế: BFT được dùng khi không thể giả định mọi nút đều trung thực — chuỗi khối với tập validator hạn chế, hệ thống hàng không và điều khiển công nghiệp, hoặc khi một nút bị chiếm quyền kiểm soát. Cái giá là thông điệp nhiều vòng (`O(N²)` theo số nút trong nhiều giao thức) và ngưỡng chịu lỗi thấp hơn fail-stop: mất một nút trong cụm 4 nút BFT, so với cụm 3 nút crash-tolerant.

## Sai lầm thường gặp & câu hỏi tự kiểm

**Sai lầm thường gặp**
- Nghĩ `N = 3f` là đủ: điều kiện đúng là `N ≥ 3f+1` khi không có chữ ký; tam giác 3 tướng với 1 kẻ phản bội là phản ví dụ kinh điển.
- Đồng nhất "có chữ ký" với "không cần BFT đầy đủ": chữ ký chỉ chặn giả mạo, không chặn equivocation của người ký (nó vẫn ký hai lệnh mâu thuẫn) — phải có lập luận/quorum để xử lý.
- Bỏ qua giả định mạng: các ngưỡng `3f+1` cổ điển dựa trên đồng bộ; trong hệ bất đồng bộ hoàn toàn, [[FLP impossibility]] cho thấy ngay cả lỗi crash cũng chặn tiến triển chắc chắn.

**Câu hỏi tự kiểm**
1. Vì sao 3 tướng với 1 kẻ phản bội không thể giải khi chỉ dùng thông điệp miệng, còn 4 tướng thì giải được?
2. Nếu có chữ ký số, vì sao hệ BFT thực tế vẫn thường dùng `3f+1` replica thay vì `2f+1`?
3. Một cụm 7 máy chịu lỗi Byzantine tối đa bao nhiêu máy và khác gì với cụm 7 máy chỉ chịu fail-stop?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Fail-stop]], [[Paxos]], [[Đồng thuận phân tán]]

## Liên kết trong vault

- [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]] — lịch sử bài toán tướng Byzantine và con số 4 máy / 3 máy
- [[Đồng thuận phân tán]] — bài toán nền khi mở rộng mô hình lỗi
- [[Fail-stop]] — mô hình lỗi đối lập (đơn giản hơn)
- [[Replicated state machine]] — kiến trúc được BFT bảo vệ
- [[FLP impossibility]] — giới hạn trong mạng bất đồng bộ
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Byzantine_fault>
- **Bài báo gốc:** L. Lamport, R. Shostak, M. Peace, *The Byzantine Generals Problem*, ACM TOPLAS 4(3), 1982 — <https://doi.org/10.1145/357172.357176>
- **Liên kết trong vault:** [[Phỏng vấn Leslie Lamport - Tư duy rõ ràng, Paxos, Raft và Dijkstra]]
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
