---
created: 2026-11-19 15:33
updated: 2026-11-19 15:33
type: note
domain: inbox
cluster: PM
status: seed
tags:
  - AI
  - software
  - vibecoding
  - programming
aliases: []
related: "[[Welcome]]"
---

# Spec-Driven Development Guide

## Overview
Phương pháp phát triển phần mềm dựa trên đặc tả (Spec-Driven Development). Mục tiêu là đảm bảo mọi thay đổi mã nguồn đều có nguồn gốc rõ ràng từ yêu cầu nghiệp vụ, được phân tích rủi ro trước khi thiết kế, và có bằng chứng kiểm chứng sau khi triển khai.

Quy trình SDD không chỉ là viết tài liệu — đó là **cơ chế kiểm soát chất lượng** để tránh việc AI hay con người tự ý triển khai tính năng mà không hiểu rõ bối cảnh, gây ra lỗi hệ thống sau này.
## Content
## 1. TỔNG QUAN

## 2. CHUỖI QUY TRÌNH SDD (CẬP NHẬT)

Mỗi tính năng hoặc sửa lỗi phải đi qua chuỗi sau, **không được bỏ bước**:

```
┌─────────┐    ┌─────────┐    ┌──────────────────┐    ┌─────────┐
│   REQ   │───▶│  ADR    │───▶│   SFMECA         │───▶│  SPEC   │
│ Yêu cầu │    │ Kiến trúc │    │ Phân tích rủi ro │    │ Đặc tả  │
│         │    │ & SFMECA  │    │ và hiệu ứng      │    │ hành vi │
└─────────┘    └─────────┘    └──────────────────┘    └─────────┘
       │                                         │
       │                                         ▼
       │                               ┌─────────────┐
       │                               │  DESIGN     │
       │                               │ Thiết kế    │
       │                               │ kỹ thuật    │
       │                               └─────────────┘
       │                                         │
       ▼                                         ▼
┌─────────┐                               ┌─────────┐
│  TEST   │◀─────────────────────────────▶│  TASK     │
│(4 nhóm) │                               │ Triển khai│
│         │                               │ và test   │
└─────────┘                               └─────────┘
       │                                         │
       ▼                                         ▼
┌─────────┐                               ┌─────────────┐
│VERIFY   │                               │   COMMIT    │
│Xác minh │                               │ Mã nguồn +  │
│         │                               │ git SHA     │
└─────────┘                               └─────────────┘
       │                                         │
       ▼                                         ▼
┌─────────────────────────────────────────────────────────┐
│  OBSERVE  │  EVALUATE                                 │
│(Giám sát) │ (Đánh giá)                                │
│           │                                           │
│ Structured│ Golden set, Precision@K,                  │
│ logging,  │ Recall@K, MRR, NDCG,                      │
│ Metrics,  │ Feedback vào REQ nếu cần cải tiến         │
│ Trace_id  │                                           │
└─────────────────────────────────────────────────────────┘
```

### Các bước và mô tả

| Bước | Mã | Mô tả | Bắt buộc? |
|------|-----|-------|-----------|
| 1 | REQ | Yêu cầu nghiệp vụ (Business Requirement) | Có |
| 2 | ADR | Quyết định kiến trúc (Architecture Decision) | Có |
| 2.5 | SFMECA | Phân tích rủi ro phần mềm (bắt buộc trong ADR) | **Có (mới)** |
| 3 | SPEC | Đặc tả hành vi chi tiết (Behavioral Specification) | Có |
| 4 | DESIGN | Thiết kế kỹ thuật (Technical Design) | Có |
| 5 | TASK | Nhiệm vụ triển khai (Implementation Task) | Có |
| 6 | TEST | Kiểm thử (4 nhóm: Happy, Related, Edge, Conflict) | Có |
| 7 | VERIFY | Báo cáo xác minh (Verification Report) | Có |
| 8 | COMMIT | Mã nguồn + Git SHA | Có |
| 9 | OBSERVE | Structured logging, Metrics, Trace_id | **Có (mới)** |
| 10 | EVALUATE | Golden dataset, Precision@K, Recall@K, MRR | **Có (mới)** |

---

## 3. NGUYÊN TẮC CỐT LỖI

### 3.1. Mọi thay đổi mã nguồn phải có đặc tả
Không được viết mã mà không có tài liệu đặc tả liên quan. Mỗi thay đổi phải tuân thủ chuỗi REQ → ADR → SFMECA → SPEC → DESIGN → TASK → TEST → VERIFY → COMMIT.

### 3.2. Không tự ý triển khai tính năng chưa được phê duyệt
Tác nhân (AI hoặc con người) **không được** tự quyết định triển khai tính năng mới khi chưa có sự đồng ý của người phê duyệt. Cơ chế phê duyệt phải nằm bên ngoài khả năng tự quyết của tác nhân.

### 3.3. Không tự phê duyệt ADR
Quyết định kiến trúc (ADR) phải được phê duyệt bởi con người hoặc quy trình phê duyệt độc lập, không phải tự phê duyệt bởi tác nhân thực hiện triển khai.

### 3.4. Không sửa đổi đặc tả đã được phê duyệt
Khi đặc tả đã được phê duyệt, không được sửa đổi mà không qua quy trình phê duyệt lại.

### 3.5. Mọi thay đổi phải tham chiếu Requirement ID và ADR ID
Mỗi commit, mỗi task, mỗi thay đổi mã nguồn phải ghi rõ Requirement ID, ADR ID, Spec ID.

### 3.6. SFMECA là bắt buộc trong bước ADR
Trước khi duyệt bất kỳ ADR, phải thực hiện **Software Failure Mode and Effects Analysis (SFMECA)**. Mỗi ADR phải có bảng SFMECA chứa: Failure Mode, Effect, Cause, Severity, Occurrence, Detection, RPN, Mitigation action. ADR chỉ được duyệt khi tất cả các mục có RPN cao đã có mitigation plan.

### 3.7. Observability là specification bắt buộc
Mọi thành phần mới (pipeline, client, API) phải có:
- Structured logging (JSON) với `trace_id`
- Metric Prometheus cho latency và error rate
- Không được bỏ qua xử lý lỗi (silent failure)

### 3.8. Evaluation là specification bắt buộc
- Có golden dataset trong `data/eval/`
- Chạy evaluation sau mỗi lần cập nhật cơ sở dữ liệu lớn
- Lưu báo cáo vào `docs/eval/reports/`
- Các chỉ số: Precision@K, Recall@K, MRR, NDCG

### 3.9. Unit Test và Integration Test phải có 4 nhóm tình huống tối thiểu
Mỗi tính năng kiểm thử phải bao gồm:
- **Happy**: Trường hợp thông thường, đầu vào hợp lệ
- **Related**: Trường hợp liên quan, điều kiện ngoài nhưng ảnh hưởng
- **Edge**: Trường hợp cực trị, giá trị biên
- **Conflict**: Trường hợp xung đột, đầu vào không hợp lệ, lỗi hệ thống

### 3.10. Không được báo Pass nếu không có assertion kiểm chứng kết quả
Test case phải có assertion rõ ràng so sánh Expected và Actual. Không được chỉ dựa vào thông báo "Pass" hoặc "Fail" bề mặt.

### 3.11. Không được đánh dấu hoàn thành khi chưa có báo cáo xác minh
Một task chỉ được coi là hoàn thành khi có:
- Mã nguồn đã commit
- Test case đã chạy và ghi lại kết quả thực tế (Actual)
- Báo cáo xác minh (Verification Report) đã được tạo

---

## 4. CÁC LOẠI TÀI LIỆU ĐỊNH DANH

| Loại tài liệu | Tiền tố | Ví dụ | Mô tả |
|--------------|---------|-------|-------|
| Requirement | REQ | REQ-EMAIL-SEARCH-001 | Yêu cầu nghiệp vụ |
| Architecture Decision | ADR | ADR-EMAIL-SEARCH-001-v1 | Quyết định kiến trúc |
| SFMECA | SFMECA | SFMECA-YYYY-MM-DD-NNN | Phân tích rủi ro phần mềm |
| Specification | SPEC | SPEC-EMAIL-SEARCH-001-v1 | Đặc tả hành vi chi tiết |
| Technical Design | DESIGN | DESIGN-EMAIL-SEARCH-001-v1 | Thiết kế kỹ thuật |
| Unit Test Design | UT-DESIGN | UT-DESIGN-EMAIL-001 | Thiết kế kiểm thử đơn vị |
| Integration Test Design | IT-DESIGN | IT-DESIGN-EMAIL-001 | Thiết kế kiểm thử tích hợp |
| Implementation Task | TASK | TASK-EMAIL-SEARCH-027 | Nhiệm vụ triển khai |
| Verification Report | VERIFY | VERIFY-EMAIL-027-v1 | Báo cáo xác minh |
| Commit | Git SHA | abc123def456 | Mã nguồn commit |
| Evaluation Report | EVAL | EVAL-YYYY-MM-DD-NNN | Báo cáo đánh giá chất lượng |

---

## 5. TEMPLATE TÀI LIỆU

### 5.1. REQ - Yêu cầu nghiệp vụ

```markdown
# REQ-XXXX-XXX - Tên yêu cầu

## 1. Thông tin chung
| Trường | Giá trị |
|--------|---------|
| Requirement ID | REQ-XXXX-XXX |
| Tiêu đề | ... |
| Mô tả | ... |
| Trạng thái | Draft |
| Ngày tạo | ... |
| Người tạo | ... |

## 2. Bối cảnh
...

## 3. Yêu cầu chức năng
### 3.1. RF-001: ...
### 3.2. RF-002: ...

## 4. Yêu cầu phi chức năng
### 4.1. NF-001: ...

## 5. Ràng buộc
...

## 6. Tiêu chí chap nhận (Acceptance Criteria)
- [ ] ...
```

### 5.2. ADR - Quyết định kiến trúc

```markdown
# ADR-XXXXXXX-vX - Tên quyết định

## 1. Thông tin chung
| Trường | Giá trị |
|--------|---------|
| ADR ID | ADR-XXXXXXX |
| Phiên bản | vX |
| Tiêu đề | ... |
| Trạng thái | Proposed / Approved / Rejected |
| Ngày tạo | ... |

## 2. Vấn đề (Problem Statement)
...

## 3. Quyết định (Decision)
...

## 4. Các lựa chọn thay thế đã xem xét
| Lựa chọn | Ưu điểm | Nhược điểm | Lý do không chọn |
|----------|---------|------------|------------------|

## 5. Các hậu quả (Consequences)
### Tích cực
...
### Tiêu cực
...
### Khắc phục
...

## 6. SFMECA (Bắt buộc)
Xem file SFMECA-YYYY-MM-DD-NNN.md đính kèm.

## 7. Phê duyệt
| Vai trò | Tên | Ký tên | Ngày |
|---------|-----|--------|------|
| | | | |
```

### 5.3. SFMECA - Phân tích rủi ro phần mềm (BẮT BUỘC)

```markdown
# SFMECA-YYYY-MM-DD-NNN - Phân tích rủi ro phần mềm

## 1. Thông tin chung
| Trường | Giá trị |
|--------|---------|
| SFMECA ID | SFMECA-YYYY-MM-DD-NNN |
| ADR ID | ADR-XXXXXXX-vX |
| Component | Tên thành phần |
| Ngày thực hiện | DD/MM/YYYY |
| Người thực hiện | Tên |

## 2. Bảng phân tích rủi ro

| # | Failure Mode | Effect | Cause | Severity (1-5) | Occurrence (1-5) | Detection (1-5) | RPN | Mitigation | Status |
|---|--------------|--------|-------|----------------|------------------|-----------------|-----|------------|--------|

**Thang điểm:** 1 (thấp nhất) đến 5 (cao nhất)  
**RPN = Severity × Occurrence × Detection**  
- RPN ≥ 60: Bắt buộc mitigation trước khi ADR duyệt  
- RPN 30-59: Cần mitigation trước khi SPEC finalize  
- RPN < 30: Có thể chấp nhận, theo dõi trong monitoring

## 3. Hành động giảm thiểu (Mitigation Actions)

| SFMECA ID | Mitigation | Owner | Deadline | Status |
|-----------|------------|-------|----------|--------|
| | | | | |

## 4. Kết luận ADR
□ ADR được duyệt (tất cả RPN cao đã có mitigation)  
□ ADR bị từ chối (cần thiết kế lại)  

Ký tên: ____________________  Ngày: _________
```

### 5.4. SPEC - Đặc tả hành vi

```markdown
# SPEC-XXXX-XXX-vX - Tên đặc tả

## 1. Thông tin chung
| Trường | Giá trị |
|--------|---------|
| Spec ID | SPEC-XXXX-XXX |
| Phiên bản | vX |
| Requirement ID | REQ-XXXX-XXX |
| ADR ID | ADR-XXXXXXX-vX |
| Trạng thái | Draft |
| Ngày tạo | ... |

## 2. Mô tả hành vi hệ thống
### 2.1. UC-001: ...
**Actor:** ...
**Mô tả:** ...
**Luồng chính:** ...
**Quy tắc nghiệp vụ:** ...

## 3. Thiết kế dữ liệu
...

## 4. Các trường hợp kiểm thử (Test Scenarios)

### 4.1. Happy Path
| Test ID | Mô tả | Kết quả mong đợi |
|---------|-------|------------------|

### 4.2. Related Path
| Test ID | Mô tả | Kết quả mong đợi |
|---------|-------|------------------|

### 4.3. Edge Path
| Test ID | Mô tả | Kết quả mong đợi |
|---------|-------|------------------|

### 4.4. Conflict Path
| Test ID | Mô tả | Kết quả mong đợi |
|---------|-------|------------------|
```

### 5.5. DESIGN - Thiết kế kỹ thuật

```markdown
# DESIGN-XXXX-XXX-vX - Tên thiết kế

## 1. Thông tin chung
| Trường | Giá trị |
|--------|---------|
| Design ID | DESIGN-XXXX-XXX |
| Phiên bản | vX |
| ADR ID | ADR-XXXXXXX-vX |
| Spec ID | SPEC-XXXX-XXX-vX |
| Trạng thái | Draft |

## 2. Thiết kế chi tiết từng thành phần
### 2.1. Thành phần A
...

### 2.2. Thành phần B
...

## 3. Test Design Reference

| Test ID | Scenario | Target Module | Input | Expected |
|---------|----------|---------------|-------|----------|

## 4. Migration Strategy (nếu cần)
...
```

### 5.6. TASK - Nhiệm vụ triển khai

```markdown
# TASK-XXXX-XXX - Tên nhiệm vụ

## 1. Thông tin chung
| Trường | Giá trị |
|--------|---------|
| Task ID | TASK-XXXX-XXX |
| Implementation ID | IMP-YYYY-NNN |
| Requirement ID | REQ-XXXX-XXX |
| Spec ID | SPEC-XXXX-XXX-vX |
| ADR ID | ADR-XXXXXXX-vX |
| Design ID | DESIGN-XXXX-XXX-vX |
| Trạng thái | In Progress |

## 2. Mô tả nhiệm vụ
...

## 3. Các công việc con (Sub-tasks)
...

## 4. Test Cases phải chạy

| Test ID | Scenario | Trạng thái |
|---------|----------|------------|
| | | Chưa chạy |

## 5. Review và Xác minh

### 5.1. Independent Review (bắt buộc)
...

### 5.2. Verification Report
...

## 6. Definition of Done
- [ ] ...
- [ ] ...
```

### 5.7. VERIFY - Báo cáo xác minh

```markdown
# VERIFY-XXXX-XXX-v1 - Báo cáo xác minh

## 1. Thông tin chung
| Trường | Giá trị |
|--------|---------|
| Verification ID | VERIFY-XXXX-XXX |
| Task ID | TASK-XXXX-XXX |
| Ngày xác minh | ... |
| Người xác minh | ... |
| Trạng thái | Pending / Complete |

## 2. Tóm tắt các lỗi đã sửa
...

## 3. Kết quả chạy Test Case

| Test ID | Scenario | Expected | Actual | Evidence | Status |
|---------|----------|----------|--------|----------|--------|
| | | | | | |

## 4. Pre-existing Test Failures (không liên quan)
...

## 5. Independent Review (chưa thực hiện)
...

## 6. Evidence (Bằng chứng thực thi)
...

## 7. Kết luận xác minh

| Tiêu chí | Trạng thái |
|----------|------------|
| | |

**Tổng kết:** ...
```

---

## 6. AGENTS.md - CHÍNH SÁCH LÀM VIỆC

Tài liệu `AGENTS.md` là bộ khung chính sách làm việc chính. Dưới đây là nội dung tối thiểu phải có:

```markdown
# AGENTS.md - Chính sách làm việc dự án

## 1. NGUYÊN TẮC CỐT LỖI

### 1.1. Mọi thay đổi mã nguồn phải có đặc tả
...

### 1.6. SFMECA là bắt buộc trong bước ADR
...

### 1.7. Observability là specification bắt buộc
Mọi thành phần mới phải có:
- Structured logging (JSON) với trace_id
- Metric Prometheus cho latency và error rate
- Không được bỏ qua xử lý lỗi (silent failure)

### 1.8. Evaluation là specification bắt buộc
- Có golden dataset trong data/eval/
- Chạy evaluation sau mỗi lần cập nhật cơ sở dữ liệu lớn
- Lưu báo cáo vào docs/eval/reports/

### 1.9. Unit Test và Integration Test phải có 4 nhóm tình huống tối thiểu
...

### 1.10. Không được báo Pass nếu không có assertion kiểm chứng kết quả
...

### 1.11. Không được đánh dấu hoàn thành khi chưa có báo cáo xác minh
...
```

---

## 7. HANDOFF.md - Nhật ký bàn giao phiên

Một handoff tốt phải trả lời:
- Đang làm nhiệm vụ gì?
- Cơ sở yêu cầu và quyết định nào?
- Đã thực hiện những gì?
- Đã xác minh những gì?
- Những gì chưa được xác minh?
- Những thay đổi nào đang chờ phê duyệt?
- Những điều gì phiên tiếp theo tuyệt đối không được tự quyết định?

**Phân biệt rõ:** completed ≠ verified ≠ approved

---

## 8. PROJECT_STATE.yaml - Trạng thái dự án

File này phản ánh trạng thái hiện tại, không phải lịch sử đầy đủ. Cập nhật sau mỗi bước hoàn thành.

---

## 9. KHI NÀO NÊN KẾT THÚC PHIÊN?

| Sự kiện | Hành động |
|---------|-----------|
| Hoàn thành một task độc lập | Kết thúc phiên sau khi ghi nhận bằng chứng |
| Đặc tả cần thay đổi | Dừng triển khai, quay lại quy trình phê duyệt |
| ADR cần thay đổi | Dừng công việc bị ảnh hưởng |
| Phát hiện yêu cầu chưa được xác định | Chuyển thành đề xuất mới |
| Không thể xác minh kết quả | Đánh dấu Blocked, không tự tuyên bố hoàn thành |
| Context quá lớn hoặc bắt đầu mất tính nhất quán | Tạo Handoff và khởi tạo phiên mới |
| Chuyển từ Implementation sang Review | Sử dụng tác nhân hoặc phiên độc lập |

---

## 10. CÁC LỖI PHỤC VỤ (BUG FIX POLICY)

Khi phát hiện bug:
1. Tạo Incident Report (docs/incidents/INC-YYYY-MM-DD-NNN.md)
2. Tạo REQ cho việc sửa lỗi
3. Tạo SPEC mô tả hành vi mong đợi sau khi sửa
4. Tạo TASK cho việc triển khai sửa lỗi
5. Viết test case (Happy/Related/Edge/Conflict) cho tình huống bug
6. Review độc lập
7. Tạo Verification Report
8. Commit và cập nhật PROJECT_STATE.yaml

---

## 11. OBSERVABILITY SPECIFICATION (BẮT BUỘC)

```markdown
# Observability Specification

## 1. Structured Logging
| Event | Trace ID field | Log level | Output |
|-------|---------------|-----------|--------|
| Email processed | trace_id | INFO | stdout / file |
| Ollama call | trace_id, model, duration_ms | INFO | stdout / file |
| ChromaDB query | trace_id, filter, result_count | INFO | stdout / file |
| Error | trace_id, error_code, stack_trace | ERROR | stdout / file |

## 2. Metrics (Prometheus)
| Metric name | Type | Labels | Description |
|-------------|------|--------|-------------|
| myrag_emails_processed_total | Counter | status | Tổng email đã xử lý |
| myrag_emails_failed_total | Counter | error_type | Tổng email lỗi |
| myrag_ollama_request_duration_seconds | Histogram | model, endpoint | Thời gian gọi Ollama |
| myrag_chroma_query_duration_seconds | Histogram | operation | Thời gian truy vấn ChromaDB |
| myrag_rag_query_total | Counter | status, query_type | Tổng truy vấn RAG |
| myrag_rag_results_count | Histogram | query_type | Số kết quả mỗi truy vấn |

## 3. Tracing
- Mỗi yêu cầu public API phải tạo trace_id (UUID v4)
- trace_id phải được truyền qua tất cả các thành phần nội bộ
- Tất cả log phải chứa trace_id để liên kết chuỗi sự kiện
```

---

## 12. EVALUATION SPECIFICATION (BẮT BUỘC)

```markdown
# Evaluation Specification

## 1. Golden Dataset
File: data/eval/golden_set.jsonl

Mỗi dòng:
```json
{"question": "...", "expected_doc_ids": ["id1", "id2"], "category": "sender_search|content_search|date_search"}
```

## 2. Các chỉ số evaluation
| Chỉ số | Công thức | Ngưỡng chấp nhận |
|--------|-----------|------------------|
| Precision@K | relevant_results / K | ≥ 0.7 |
| Recall@K | relevant_results_found / total_relevant | ≥ 0.8 |
| MRR | 1 / rank_of_first_relevant | ≥ 0.5 |
| NDCG@K | weighted_dcg / ideal_dcg | ≥ 0.7 |

## 3. Lộ trình chạy
- Hàng tuần: Chạy evaluation trên golden set
- Sau mỗi lần cập nhật DB lớn: Chạy lại toàn bộ evaluation
- Lưu báo cáo: docs/eval/reports/eval-YYYY-MM-DD.md
```

---

## 13. TỔNG KẾT

Quy trình SDD này đảm bảo:
1. **Không có mã nguồn nào được viết mà không có yêu cầu (REQ).**
2. **Không có ADR nào được duyệt mà không có SFMECA phân tích rủi ro.**
3. **Không có SPEC nào được viết mà không có mitigation từ SFMECA.**
4. **Không có task nào được đánh dấu hoàn thành mà không có VERIFY báo cáo bằng chứng.**
5. **Mọi thành phần mới phải có Observability (log, metric, trace).**
6. **Mọi hệ thống phải có Evaluation (golden set, Precision@K, Recall@K, MRR) để biết chất lượng thực sự.**

Đây là nền tảng để xây dựng hệ thống RAG (và các hệ thống phần mềm khác) không chỉ chạy được, mà chạy đúng, chạy ổn định, và có thể được tin cậy trong sản xuất.

--- 

**Kết thúc tài liệu.**

## Related Notes