---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209000002"
name: "Spec-Driven Development RFC"
skos:prefLabel: "Spec-Driven Development RFC"
skos:definition: "Spec-Driven Development RFC - tài liệu về quy trình phát triển phần mềm dựa trên speficiations}"
skos:inScheme: "Artificial Intelligence & LLM"
canonical: true
status: "evergreen"
dateCreated: "2026-11-09T00:00:00+07:00"
dateModified: "2026-12-09T14:00:00+07:00"
tags:
  - AI
  - LLM
  - programming
  - software
  - SDD
aliases:
  - Spec-Driven Development v3
related:
  - "[[Spec-Driven Development]]"
  - "[[Spec-Driven Development Guide v2]]"
  - "[[Spec-Driven Development RFC]]"
---


> [!warning] RFC — đã được hợp nhất
> Đây là bản đề xuất cải tiến SDD v2 theo hướng **công đoạn hóa thành process** (lấy cảm hứng từ dây chuyền sản xuất): process → review độc lập → gate. Toàn bộ nội dung đã được hợp nhất vào **[[Spec-Driven Development Guide v3]]** (xem mục 0–2 của v3). Giữ file để truy vết nguồn gốc đề xuất; **không cập nhật thêm**.

# Spec-Driven Development RFC

## Overview
Bản comment đề xuất để cải tiến quy trình SDDv2 sau khi áp dụng vào phát triển dự án Thema Vault. Đề xuất bổ sung các cơ chế tổ chức, liên lạc và điều phối giữa các giai đoạn của 1 chu kỳ phát triển/bảo trì/nâng cấp/tái cấu trúc dự án. Lấy ý tưởng từ cách tổ chức và điều phối giữa các công đoạn trong nhà máy công nghiệp.

## Content
### 1.Process thay cho tạo tài liệu.
Nếu như ở phiên bản v1 và v2, SDD chủ yếu quy định quy trình phát triển lấy tài liệu là trung tâm. Cụ thể là quy trình mô tả các giai đoạn phat triển từ REQ đến Implement, sau đó là Test và Xác nhận.  Trong đó có các điểm chốt chặn là các Gate do dev/user con người approve. Cách tiếp cận này còn đơn giản và thiếu chuyên biệt dẫn đến:
1. Tác nhân có xu hướng tạo bộ tài liệu với thiên kiến xác nhận. Bước sau xác nhận cho bước trước thay vì lấy bước trước làm nguyên liệu cho bước sau.
2. Giữa mỗi bước chưa có bước kiểm tra review độc lập riêng, dẫn đến lỗi dây truyền. Không có vòng kiểm tra review độc lập trước khi hoàn thành một bước, dẫn tới thiếu khả năng chất vấn và thách thức các đề xuất và đầu ra của tác nhân thực thi bước đó.
3. Mỗi bước chưa có tiêu chuẩn cụ thể để định hình chất lượng đầu ra của bước đó. Ví dụ cụ thể: REQ có thể đóng vai trò là mô tả tiêu chuẩn cần đạt sau khi Implement, SFMECA là tiêu chuẩn mà implement cần tránh. Tuy nhiên bản thân REQ lại chưa có tiêu chuẩn để xác định thế nào là 1 REQ đúng đắn với dự án đó, với lần tái cấu trúc đó. Điều tương tự cũng xảy ra với SFMECA, ADR. Bước SPEC có thể tạm coi là tiêu chuẩn cho Implement Task. Nhưng nó chủ yếu thiên về những gì cần làm. Nghĩa là cụ thể hóa ADR. Chứ chưa thu hẹp khả năng mắc sai lầm bằng cách nêu rõ ***những gì không được làm***.
4.  Không  có vòng lặp phản hồi khi bước hiện tại gặp vấn đề, mà cần review lại các bước trong các giai đoạn trước để thay đổi, chỉnh sửa các bước/giai đoạn đó.

Vì vậy tôi đề xuất thay đổi mô hình SDDv2 hiện tại theo hướng: Công đoạn hóa các bước tạo lập tài liệu nói trên thành các ***process*** độc lập như trong dây chuyền sản xuất. Cụ thể như sau:

1. Process 1: REQ
2. Process 2: REQ Review
3. Process 3: Gate 1 approve
4. Process 4: ADR (ADR đã phải tính toán đến 4 case: Happy, Related, Edge, Conflict)
5. Process 5: ADR Review
6. Process 6: Gate 2 approve
7. Process 7: SFMECA
8. Process 8: SFMECA Review
9. Process 9: Gate 3 approve
10. Process 10: SPEC (nhấn mạnh: bao gồm các tiêu chuẩn cần đạt và cả các điều không được làm.
11. Process 11: SPEC Review
12. Process 12: Gate 4 approve
13. Process 13: Unit & Intergrated Test Design
14. Process 14: Unit & Intergrated Test Design Review
15. Process 15: Gate 5 approve
16. Process 16: Task Design
17. Process 17: Task Design Review
18. Process 18: Gate 6 approve
19. Process 19: Implement task
20. Process 20: Implement task review
21. Process 21: Gate 7 approve
22. Process 22: Final QA and report
23. Process 23: Gate 8 approve

### 2. Tổ chức và điều phối process
#### 2.1 Tổ chức
Tất cả các process đều lưu trong thư mục Process. Mỗi process một thư mục riêng. Mỗi khi tiến hành một process, tác nhân phải xây dựng trước bản đặc tả chi tiết mô tả các phần:
- phải đạt được
- không được làm
- không được vi phạm
- không được vượt qua.

Gọi chung là các parameter.
#### 2.2 OCAP
Các parameter này tuân thủ quy trình OCAP được quy định trong AGENTS.md. Quy trình này yêu cầu trong từng bản đặc tả STANDARD của từng process:
Liệt kê chi tiết từng parameter.
Khi một parameter bị vi phạm đến lần thứ 3 thì phải dừng lại, block process, phản ánh vào trường OCAP trong PROJECT_STATE , tạo bản ghi .md cho sự kiện OCAP và thông báo cho user. Chỉ có user con người mới có quyền gỡ bỏ trạng thái OCAP và đưa ra các quyết định tiếp theo để đưa dự án ra khỏi trạng thái OCAP.

Cơ chế OCAP là độc lập với quy trình INCIDENT. Nó chỉ áp dụng trong phạm vi tại process đang thực thi hiện hành. Không yêu cầu phát hành 1 REQ mới như INCIDENT.
#### 2.3 Điều phối process
Tại một thời điểm chỉ có 1 process được tiến hành. Mỗi process phải được thực hiện bởi 1 tác nhân trí tuệ nhân tạo duy nhất, độc lập với tác nhân thực hiện process khác.

Mỗi tác nhân của 1 process sẽ cập nhật vào PROJECT_STATE.yaml duy nhất của dự án trạng thái của process khi:
- bắt đầu thực hiện process.
- hoàn thành process.

Ví dụ nhưng không giới hạn:
- tên process hiện tại đang tiến hành
- trạng thái process (đang làm, đã hoàn thành)
- tên process tiếp theo

Ngoài ra, khi hoàn thành process. Tác nhân cũng cần cập nhật HANDOFF.md để chi tiết các hạng mục cần bàn giao cho tác nhân độc lập ở process tiếp theo. Hoặc khi được user chỉ định, tác nhân cũng phải update HANDOFF.md.

#### 2.4 FEED BACK
Một cơ chế nữa cần bổ sung trong PROJECT_STATE là trường FEED_BACK: đánh dấu cấp độ toàn dự án rằng có vấn đề xảy ra và ***block***  việc thực thi các process. FEED_BACK này trỏ rõ đến từng process cần tiến hành điều tra, thay đổi,  kiểm chứng, đánh giá lại. Đi kèm với đó là 1 bản ghi .md có mã tài liệu độc lập cho lần FEED BACK này. Giải thích chi tiết toàn bộ nội dung diễn biến của FEED BACK để làm bằng chứng.

Cơ chế FEED_BACK là độc lập với INCIDENT.
- FEEB_BACK sử dụng khi toàn bộ chu kỳ process chưa kết thúc đến process cuối cùng. Nó yêu cầu update/sửa đổi các process trước đó.
- INCIDENT sử dụng khi các process đã hoàn thành toàn bộ. Nó yêu cầu phải có 1 REQ mới.
## Related Note