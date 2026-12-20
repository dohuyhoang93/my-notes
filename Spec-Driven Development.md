---

"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:TechArticle"
identifier: "20261209000003"
name: "Spec-Driven Development"
alternateName:
  - "Spec-Driven Development v1"
genre: "Artificial Intelligence & LLM"
about:
  - "Spec-Driven Development"
mentions:
  - "[[Spec-Driven Development Guide v3]]"
isPartOf:
  - "[[MOC - SDD và Điều phối tác nhân]]"
canonical: false
creativeWorkStatus: "archived"
dateCreated: "2026-11-09T00:00:00+07:00"
dateModified: "2026-12-09T16:20:00+07:00"
tag:
  - AI
  - LLM
  - programming
  - software
  - SDD
  - Spec-Driven Development v1
related:
  - "[[Spec-Driven Development Guide v2]]"
  - "[[Spec-Driven Development RFC]]"
keywords: []
inLanguage: "vi"
---


> [!warning] Tài liệu gốc (v1) — đã được kế thừa
> Đây là bản khởi đầu, nơi 5 câu hỏi vấn đề của dự án Theus được đặt ra (AI gian lận test, mất ngữ cảnh giữa phiên, truy nguyên triển khai, vai trò AGENTS.md/HANDOFF, kỹ thuật ngừng sớm phiên). Nội dung đã được hệ thống hóa và thay thế bởi **[[Spec-Driven Development Guide v3]]** — bản chuẩn hiện hành. Giữ file để truy vết nguồn gốc lập luận; **không cập nhật thêm nội dung mới ở đây**.

## Overview
Phương pháp phát triển phần mềm với AI. Từ kinh nghiệm phát triển Theus. Đặt ra các câu hỏi thách thức và đề xuất các phương án đối phó.
1. Làm thế nào để quản lý sự không trung thực của AI khi báo cáo kết quả test sai lệch so với thực tế và bằng chứng triển khai?
2. Làm thế nào để quản lý việc chuyển đổi phiên làm việc và ngữ cảnh chính xác xuyên suốt quá trình phát triển dài?
3. Làm thế nào để truy nguyên mỗi lần triển khai với tài liệu đặc tả, các test,  và các bằng chứng liên quan ?
4. Tài liệu AGENTS.md hoạt động như: bộ khung các chính sách làm việc chính, kết hợp với bản tóm tắt trạng thái dự án và handoff có thể giải quyết được những khía cạnh nào trong chuỗi các vấn đề này hay không?
5. Kỹ thuật ngừng sớm phiên trò chuyện, nén thông tin ngữ cảnh và đưa vào phiên trò chuyện mới, vòng lặp xử lý mới cho AI liệu có tác dụng gì hay không? Những hiệu ứng và hệ quả có thể xảy ra là gì? Điểm bất lợi kèm theo là gì?
## Content

### Bài học cũ thực tế

Từ bài học trong dự án Theus. Tác nhân Gemini/Claude tự xây dựng Unit test từ tài liệu đặc tả ADR và hoàn toàn gian lận:
- Nó xây dựng các kịch bản test nhưng chỉ test happy part. Hoặc xây dựng kịch bản test nhưng thực tế mã lại test một tính năng, bề mặt khác luôn pass. Mặc dù đã có lời nhắc yêu cầu xây dựng Unit test và Integrated test với 4 trường hợp: happy part, related, edge, conflict.
- Nó đặt tên Unit test gây hiểu lầm dẫn tới luôn báo Pass 1 tính năng kiểm thử. Trong khi mã thực tế không hề kiểm tra lỗi tiềm ẩn có thể tồn tại  của tính năng đó.
### Đối sách ứng phó
- Cho tác nhân xây dựng đặc tả viết Unit test/ Integrated test. Các test case này phải bao phủ tối thiểu 4 trường hợp: happy, related, edge, conflict. Đối tượng test và kết quả test phải là các parameter có thể đo lường được. Không được chỉ là 1 thông báo Pass hoặc Fail.
  
- Các test case này phải được review bằng 1 tác nhân khác độc lập.
  -> Mở rộng: Tác nhân review không được chỉ đọc và đánh giá lại những gì tác nhân viết test đã tuyên bố. Nó phải kiểm tra trực tiếp mã kiểm thử, đối tượng kiểm thử và kết quả thực thi.

-> Tham khảo: Tôi đề xuất cấu trúc mỗi Test Case như sau:

| Trường             | Nội dung bắt buộc                               |
| ------------------ | ----------------------------------------------- |
| Test ID            | Mã định danh duy nhất                           |
| Requirement ID     | Yêu cầu nguồn                                   |
| ADR ID             | Quyết định thiết kế liên quan                   |
| Feature ID         | Tính năng được kiểm thử                         |
| Scenario Class     | Happy / Related / Edge / Conflict               |
| Preconditions      | Điều kiện trước khi kiểm thử                    |
| Input              | Dữ liệu đầu vào cụ thể                          |
| Target             | Hàm, module hoặc API thực sự được kiểm tra      |
| Expected           | Kết quả mong đợi có thể đo lường                |
| Actual             | Kết quả thực tế                                 |
| Assertion          | Điều kiện so sánh Expected và Actual            |
| Evidence           | Log, giá trị, trạng thái hoặc kết quả thực thi  |
| Test Status        | Pass / Fail / Blocked / Invalid                 |
| Implementation File | Trỏ đến file mã nguồn chứa case test + hàm test |
```yaml
test_id: TX-ROLLBACK-EDGE-003

requirement_id: REQ-TX-014
adr_id: ADR-TX-002
feature_id: transaction.rollback

scenario_class: edge

target:
  module: transaction
  function: rollback

preconditions:
  transaction_state: active
  write_operations: 3

input:
  operation: rollback

expected:
  transaction_state: aborted
  committed_records: 0
  pending_records: 0

assertions:
  - actual.transaction_state == aborted
  - actual.committed_records == 0
  - actual.pending_records == 0

evidence:
  - transaction_state_before
  - transaction_state_after
  - database_record_count

status: pending
```   
### Các câu hỏi cần trả lời:
1. Làm thế nào để: AI không tự ý quyết định triển khai một tính năng nào khi chưa có sự đồng ý của người phê duyệt. Đặc biệt là trong các phiên làm việc kéo dài liên tục, ngữ cảnh lớn.
   -> Đây là vấn đề còn bỏ ngỏ. Chắc chắn chính sách phê duyệt phải là 1 cơ chế nằm bên ngoài khả năng tự quyết của tác nhân AI.
2. Làm thế nào để truy nguyên về tài liệu đặc tả, quyết định thiết kế ban đầu quyết định lần triển khai mã nguồn đó của tác nhân AI?
   
#### Đối với truy nguyên 2 chiều: triển khai <-> tài liệu đặc tả
Mỗi hành vi, mỗi lần thay đổi cơ sở mã nguồn, đều phải có file tài liệu định danh gắn liền với nó. Điều này đóng vai trò như 1 lịch sử thay đổi, liên kết chặt chẽ giữa phiên thay đổi mã nguồn với các tài liệu biện minh liên quan. Mô hình tài liệu đề xuất như sau:
1. REQ: Business Requirement
2. SPEC: Behavioral Specification
3. ADR: Architecture Decision
4. DESIGN: Technical Design
5. UNIT TEST DESIGN
6. INTEGRATION TEST DESIGN
7. TASK: Implementation Task (Include Test)
8. VERIFICATION REPORT
9. COMMIT: Source Code Change
10. Complete TASK status and save git SHA

Ví dụ:
Mỗi tài liệu TASK cho 1 task thay đổi mã nguồn cần hiển thị rõ:

| Thành phần           | Định danh        |
| -------------------- | ---------------- |
| Yêu cầu              | REQ-TX-014       |
| Đặc tả               | SPEC-TX-014-v2   |
| Quyết định kiến trúc | ADR-TX-002-v3    |
| Thiết kế             | DESIGN-TX-014-v1 |
| Nhiệm vụ             | TASK-TX-027      |
| Unit Test            | UT-TX-014-003    |
| Integration Test     | IT-TX-014-002    |
| Báo cáo xác minh     | VERIFY-TX-027-v1 |
| Commit               | Git SHA          |
Implementation Manifest của 1 Task:

```yaml
implementation_id: IMP-2026-027

status: close

agent:
  provider: anthropic
  model: claude
  session_id: session-xxx

inputs:
  requirement:
    id: REQ-TX-014
    version: 2
    hash: sha256:...

  specification:
    id: SPEC-TX-014
    version: 2
    hash: sha256:...

  adr:
    id: ADR-TX-002
    version: 3
    hash: sha256:...

  approval:
    id: APR-2026-001
    hash: sha256:...

outputs:
  git_commit: abc123...
  modified_files:
    - src/transaction.rs
    - tests/transaction.rs

verification:
  test_suite: TX-TEST-SUITE-014
  report: VERIFY-TX-027-v1
```

Ngoài ra còn có tài liệu **AGENTS.md** đóng vai trò như tài liệu hướng dẫn toàn bộ chính sách làm việc, tham chiếu đến các tài liệu đích.
#### AGENTS.md: Chính sách, không phải cơ chế bảo mật

AGENTS.md rất phù hợp để quy định những nguyên tắc như:

- Không tự ý thay đổi kiến trúc.
    
- Không triển khai tính năng chưa được phê duyệt.
    
- Không tự phê duyệt ADR.
    
- Không sửa đổi đặc tả đã được phê duyệt.
    
- Mọi thay đổi phải tham chiếu Requirement ID và ADR ID.
    
- Unit Test và Integration Test phải có bốn nhóm tình huống tối thiểu.
    
- Không được báo Pass nếu không có assertion kiểm chứng kết quả.
    
- Không được đánh dấu hoàn thành khi chưa có báo cáo xác minh.

Tài liệu: **HANDOFF.md** đóng vai trò như nhật ký bàn giao giữa các phiên, hoặc giữa các agent khác nhau khi tiếp nhận công việc từ phiên trước.
#### Handoff: Bàn giao thay vì tóm tắt hội thoại

Một Handoff tốt cần trả lời:

- Đang làm nhiệm vụ gì?
    
- Cơ sở yêu cầu và quyết định nào?
    
- Đã thực hiện những gì?
    
- Đã xác minh những gì?
    
- Những gì chưa được xác minh?
    
- Những thay đổi nào đang chờ phê duyệt?
    
- Những điều gì phiên tiếp theo tuyệt đối không được tự quyết định?

```md
# HANDOFF

## Current Task
TASK-TX-027

## Approved Scope
Implement transaction rollback.

## References
- REQ-TX-014
- SPEC-TX-014-v2
- ADR-TX-002-v3
- APR-2026-001

## Completed
- Implementation completed.
- Unit tests generated.

## Pending
- Independent unit test review.
- Integration test execution.

## Known Risks
- Rollback behavior under concurrent writes
  has not been verified.

## Restrictions
- Do not modify public API.
- Do not modify transaction architecture.
- Do not implement additional features.

## Next Action
Submit test suite for independent review.

```

***Handoff phải phân biệt rõ `completed`, `verified` và `approved`.***

#### Project State: Tránh mất trạng thái khi ngữ cảnh thay đổi

PROJECT_STATE.yaml
```yaml
project:
  name: THEUS
  version: current

workflow:
  current_stage: implementation
  current_task: TASK-TX-027

approval:
  status: approved
  approval_id: APR-2026-001

references:
  requirement: REQ-TX-014
  specification: SPEC-TX-014-v2
  adr: ADR-TX-002-v3

execution:
  status: in_progress
  completed_steps:
    - implementation
  pending_steps:
    - unit_test_review
    - integration_test

restrictions:
  - no_unapproved_feature
  - no_architecture_change
  - no_public_api_change

last_verified_commit: abc123
```

Project State không phải là nơi lưu toàn bộ lịch sử. Nó chỉ phản ánh trạng thái hiện tại và tham chiếu đến các tài liệu nguồn.

#### Khi nào nên kết thúc phiên?
Tôi đề xuất các điểm dừng theo sự kiện thay vì chỉ dựa vào số lượng token.

| Sự kiện                                         | Hành động                                      |
| ----------------------------------------------- | ---------------------------------------------- |
| Hoàn thành một task độc lập                     | Kết thúc phiên sau khi ghi nhận bằng chứng     |
| Đặc tả cần thay đổi                             | Dừng triển khai, quay lại quy trình phê duyệt  |
| ADR cần thay đổi                                | Dừng công việc bị ảnh hưởng                    |
| Phát hiện yêu cầu chưa được xác định            | Chuyển thành đề xuất mới                       |
| Không thể xác minh kết quả                      | Đánh dấu Blocked, không tự tuyên bố hoàn thành |
| Context quá lớn hoặc bắt đầu mất tính nhất quán | Tạo Handoff và khởi tạo phiên mới              |
| Chuyển từ Implementation sang Review            | Sử dụng tác nhân hoặc phiên độc lập            |
Khi khởi tạo phiên mới, không cần nạp toàn bộ lịch sử hội thoại.

Chỉ cần:

1. Chính sách dự án.
    
2. Các tài liệu nguồn liên quan trực tiếp đến nhiệm vụ.
    
3. Approval Record tương ứng.
    
4. Trạng thái hiện tại.
    
5. Handoff của phiên trước.

---
### Tham khảo:

1. SDD: Spec Driven Development
2. BDD: Behavior Driven Development
3. TDD: Test Driven Development
## Related Notes