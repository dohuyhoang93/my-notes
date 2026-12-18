---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180009"
name: "Fail-stop"
skos:prefLabel: "Fail-stop"
skos:altLabel:
  - "Crash failure"
  - "Fail-stop failure"
skos:definition: "Mô hình lỗi trong đó nút hỏng thì dừng hẳn và im lặng, không gửi thông điệp sai; đơn giản hơn lỗi Byzantine và là giả định của Paxos, Raft cùng hầu hết hệ CSDL phân tán."
skos:inScheme: "Computer Science"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Byzantine fault tolerance]]"
  - "[[Đồng thuận phân tán]]"
  - "[[FLP impossibility]]"
dateCreated: "2026-12-17T18:00:09+07:00"
dateModified: "2026-12-18T09:13:00+07:00"
inLanguage: "vi"
keywords:
  - fail-stop
  - failure-model
  - crash-failure
tags:
  - fail-stop
  - failure-model
  - crash-failure
source: "https://en.wikipedia.org/wiki/Fail-stop"
creativeWorkStatus: "seed"
---

# Fail-stop

## Định nghĩa cốt lõi (Definition)

**Fail-stop** là mô hình lỗi trong đó một nút khi hỏng thì **dừng hẳn** và ngừng gửi thông điệp — không gửi dữ liệu sai, không giả mạo, không "nói dối" các nút khác. Nói chặt hơn, fail-stop còn ngụ ý lỗi *phát hiện được*: các nút còn sống biết nút kia đã chết (nhờ mạng đồng bộ hoặc bộ phát hiện lỗi hoàn hảo); khi chỉ phát hiện được bằng timeout trong mạng bất đồng bộ, người ta thường gọi chính xác hơn là **crash-stop**. Đây là mô hình lỗi đơn giản nhất và là giả định của [[Paxos]], [[Raft]] cùng hầu hết hệ cơ sở dữ liệu phân tán.

## Trực giác & ẩn dụ

Ẩn dụ: một nhân viên nhận việc rồi **nghỉ việc hẳn** — không bàn giao, không đến văn phòng, đồng nghiệp gọi mãi không ai nghe. Việc cần làm: xác nhận người đó vắng mặt và chia lại việc. So với đồng nghiệp "Byzantine" vẫn đến làm nhưng gửi nội dung sai cho từng người — đó là [[Byzantine fault tolerance]].

Ẩn dụ khớp ở chỗ: không có hành vi xấu, chỉ có sự vắng mặt; nhờ vậy các nút còn lại chỉ cần bỏ phiếu đa số. Nó **chưa khớp** ở hai điểm: (1) trong mạng thật, nút chậm do GC pause hay nghẽn mạng trông giống hệt nút chết — timeout có thể báo nhầm (false positive); (2) máy hỏng có thể bật lại với đĩa còn dữ liệu cũ — mô hình **crash-recovery**, phức tạp hơn vì nút phải khôi phục log bền vững và không được hành xử như hai bản sao cùng lúc.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung |
|---|---|
| Lý thuyết | Thang mô hình lỗi: fail-stop/crash-stop → omission (mất thông điệp) → timing (trễ) → crash-recovery → Byzantine (tuỳ ý). Với đồng thuận crash trong mạng bất đồng bộ, [[FLP impossibility]] nói không thể vừa an toàn vừa chắc chắn tiến triển khi có 1 lỗi; thực tế dùng bán đồng bộ (partial synchrony) + timeout |
| Cơ chế | Heartbeat/timeout phát hiện chết; log ghi trước (WAL, fsync) trước khi trả lời; bầu leader theo nhiệm kỳ (term); quorum đa số `⌊N/2⌋+1`; fencing token chặn leader cũ còn tưởng mình sống |
| Hệ thật | Raft/Paxos trong etcd, Consul, ZooKeeper, CockroachDB; replication đồng bộ của PostgreSQL; cụm 3 nút chịu 1 lỗi, cụm 5 nút chịu 2 lỗi |
| Trong vault | Nối [[Đồng thuận phân tán]], [[Byzantine fault tolerance]], [[FLP impossibility]], [[Paxos]], [[Raft]], [[Mô hình nhất quán]] |

## Ví dụ dẫn chứng (worked example)

Ví dụ minh hoạ: cụm 5 nút `N1…N5` chạy Raft, chịu `f = 2` lỗi crash vì quorum là `3` (2 nút còn lại không thể tự quyết).

1. `N1` là leader `term 1`. Client gửi lệnh, `N1` ghi log, gửi `AppendEntries` cho `N2…N5`; khi `N1,N2,N3` ghi xong, entry được commit và áp lên state machine.
2. `N1` chết đột ngột. `N2…N5` hết timeout heartbeat, tăng lên `term 2`; `N2` được 3 phiếu (`N2,N3,N4`) và thành leader mới.
3. `N1` khởi động lại với đĩa còn log cũ: thấy nhiệm kỳ đã lớn hơn, từ chối vai leader cũ và chép bù entry còn thiếu từ leader mới. Nhờ log bền vững và luật bầu cử (chỉ nút có log cập nhật nhất thắng), không entry đã commit nào bị mất.

Tình huống khó: `N1` chỉ **chậm** 2 giây vì GC, không chết. `N2,N3,N4` đã bầu `N2` ở `term 2` và commit lệnh mới; `N1` tỉnh dậy vẫn tưởng mình là leader `term 1`, gửi `AppendEntries` và bị follower từ chối vì `term` cũ. Nếu nhận request client, `N1` chỉ trả lời sau khi kiểm tra lại quorum. Đây là lý do **không** cần "phát hiện chết hoàn hảo": an toàn không phụ thuộc việc phát hiện đúng, chỉ phụ thuộc quorum và term; đổi lại, timeout báo nhầm gây bầu cử thừa và tăng độ trễ.

## So sánh & phân biệt

| Tiêu chí | Fail-stop / crash-stop | Crash-recovery | Byzantine |
|---|---|---|---|
| Hành vi nút lỗi | Dừng hẳn, im lặng | Dừng rồi trở lại với trạng thái bền hoặc cũ | Làm bất cứ gì, kể cả nói dối |
| Có cần chữ ký/kiểm chứng không | Không | Không | Thường cần chữ ký/MAC hoặc quorum đặc biệt |
| Ngưỡng đồng thuận (`f` lỗi) | `2f+1` nút, ví dụ 3 nút chịu 1, 5 nút chịu 2 | Cùng `2f+1` nhưng cộng thêm yêu cầu log bền vững | `3f+1` nút, ví dụ 4 nút chịu 1, 7 nút chịu 2 |
| Ứng dụng | etcd, Consul, Raft, Paxos | Hầu hết cơ sở dữ liệu thực tế (đĩa ghi trước) | Blockchain BFT, hàng không, hệ chống lỗi phần cứng tuỳ ý |

Hiểu lầm thường gặp: (1) "Fail-stop nghĩa là hệ không bao giờ hỏng" — đây là *giả định* về cách hỏng, không phải cam kết sống mãi. (2) "Timeout hết nghĩa là nút chết" — trong mạng bất đồng bộ không phân biệt được chậm với chết (liên hệ [[FLP impossibility]]); timeout chỉ là phỏng đoán, hệ phải an toàn ngay cả khi đoán sai. (3) "Thêm chữ ký là Raft chịu Byzantine" — không; Raft thiếu vòng/quorum chống nút giả mạo, cần giao thức BFT riêng. (4) Omission là **mất thông điệp** trên kênh truyền, không hẳn nút chết.

## Ứng dụng trong vault & thực tế

- Trong vault: [[Đồng thuận phân tán]] dùng fail-stop làm mô hình mặc định; [[Paxos]], [[Raft]] thiết kế cho lỗi này; [[Byzantine fault tolerance]] là bước mở rộng khi bỏ giả định ngoan; [[FLP impossibility]] giải thích giới hạn khi mạng bất đồng bộ; [[Mô hình nhất quán]] cho biết hệ quả về dữ liệu người dùng thấy.
- Thực tế: cụm 3 nút đủ cho 1 lỗi crash; muốn chịu 1 lỗi Byzantine phải lên 4 nút và dùng giao thức đắt hơn (`O(N²)` thông điệp). Vì phần lớn sự cố trung tâm dữ liệu là crash, mất kết nối hoặc lỗi vận hành chứ không phải nút ác ý, fail-stop là mặc định đúng cho phần lớn hệ nội bộ — miễn nhận thức được rủi ro từ lỗi phần mềm/hạ tầng không theo mô hình.

## Sai lầm thường gặp & câu hỏi tự kiểm

**Sai lầm thường gặp**
- Tin rằng timeout phát hiện chính xác nút chết trong mọi mạng — sai trong mạng bất đồng bộ; timeout chỉ hữu hạn thực dụng.
- Bỏ qua crash-recovery: nút sống lại với đĩa cũ có thể gửi dữ liệu cũ; phải dùng log bền vững, term và fencing.
- Dùng `3f+1` cho hệ fail-stop gây lãng phí, hoặc `2f+1` cho hệ Byzantine gây mất an toàn.

**Câu hỏi tự kiểm**
1. Vì sao cụm 5 nút theo Raft chịu được 2 lỗi crash nhưng không thể chịu nổi 1 lỗi Byzantine?
2. Khi leader chậm (GC pause) bị nhầm là chết, điều gì bảo đảm hệ không có hai leader cùng commit ở hai nhiệm kỳ?
3. FLP impossibility có mâu thuẫn với việc Raft/Paxos vẫn hoạt động trong thực tế không? Vì sao?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Computer Science`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Byzantine fault tolerance]], [[Đồng thuận phân tán]], [[FLP impossibility]]

## Liên kết trong vault

- [[Đồng thuận phân tán]]
- [[Byzantine fault tolerance]] — mô hình lỗi đối lập
- [[FLP impossibility]] — giới hạn khi mạng bất đồng bộ
- [[Paxos]], [[Raft]] — thuật toán đồng thuận giả định fail-stop
- [[MOC - Cơ sở dữ liệu và Hệ phân tán]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://en.wikipedia.org/wiki/Fail-stop>
- **Nguồn bổ trợ:** [Byzantine fault](https://en.wikipedia.org/wiki/Byzantine_fault), [Consensus (computer science)](https://en.wikipedia.org/wiki/Consensus_(computer_science))
- **Liên kết trong vault:** [[Đồng thuận phân tán]]
