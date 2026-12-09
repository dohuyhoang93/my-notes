---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209000000"
name: "Spec-Driven Development Guide v3"
skos:prefLabel: "Spec-Driven Development Guide v3"
skos:definition: "Spec-Driven Development Guide v3 - tài liệu về quy trình phát triển phần mềm dựa trên speficiations}"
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


> [!success] BẢN CHUẨN HIỆN HÀNH (canonical)
> SDD v3 là phiên bản duy nhất còn hiệu lực. Nó hợp nhất nội dung của **[[Spec-Driven Development]]** (v1), **[[Spec-Driven Development Guide v2]]** và **[[Spec-Driven Development RFC]]**; cả ba bản trước đã chuyển sang `status: archived`. Mọi thay đổi quy trình mới phải sửa tại đây, không sửa ở bản cũ.

# Spec-Driven Development Guide v3

> **Quy chuẩn quản trị và vận hành quy trình phát triển phần mềm dựa trên process, đặc tả, review độc lập và bằng chứng có thể truy nguyên.**
>
> Phiên bản: **3.0.0**  
> Cơ sở hợp nhất: SDD Guide v2, triển khai thực tế trong `THEMA Vault — AGENTS.md (SDD v2.1)` và `Spec-Driven Development RFC.md`.  
> Phạm vi: developer, AI agent, reviewer, architect và người phê duyệt tham gia phát triển, bảo trì, sửa lỗi hoặc tái cấu trúc phần mềm.

---

## 0. Kiểm soát tài liệu và quy ước diễn giải

### 0.1. Mục tiêu của phiên bản 3

SDD v3 chuyển trọng tâm từ **quy trình tạo tài liệu** sang **quy trình thực thi có kiểm soát (Process-Driven SDD)**. Tài liệu vẫn là đầu ra bắt buộc và là nguồn căn cứ, nhưng bản thân việc tạo đủ tài liệu không chứng minh rằng một công đoạn đã được thực hiện đúng.

Mỗi công đoạn phải có:

1. Một process được định danh và có người/tác nhân chịu trách nhiệm.
2. Một tiêu chuẩn process mô tả đầu vào, đầu ra, phạm vi, giới hạn và điều kiện chuyển bước.
3. Một tác nhân thực thi duy nhất cho lần chạy process đó.
4. Một bước review độc lập trước khi process được công nhận hoàn thành.
5. Một Gate do con người có thẩm quyền quyết định khi process nằm trước cổng phê duyệt.
6. Bằng chứng, trạng thái và bản bàn giao để process tiếp theo sử dụng.

### 0.2. Thứ tự ưu tiên khi tài liệu mâu thuẫn

Trong một dự án áp dụng SDD v3, thứ tự ưu tiên là:

1. Quy định pháp lý, an toàn, bảo mật và chính sách tổ chức có thẩm quyền cao hơn.
2. Approval Record (APR) hợp lệ cho phạm vi đang thực hiện.
3. REQ/SPEC/ADR baseline đã được phê duyệt và các quyết định được ghi nhận hợp lệ.
4. SDD Guide phiên bản được dự án tuyên bố áp dụng.
5. `AGENTS.md` và các `PROCESS_STANDARD.md` của dự án.
6. `PROJECT_STATE.yaml`, `HANDOFF.md` và các báo cáo trạng thái.
7. Chỉ dẫn hội thoại hiện tại.

Chỉ dẫn hội thoại không tự động sửa đổi baseline hay mở rộng phạm vi đã được phê duyệt. Nếu có mâu thuẫn giữa nguồn có thẩm quyền, agent phải dừng phần việc bị ảnh hưởng và yêu cầu con người giải quyết.

### 0.3. Quy ước từ ngữ bắt buộc

| Từ khóa | Ý nghĩa |
|---|---|
| **MUST / BẮT BUỘC** | Điều kiện không được bỏ qua. Vi phạm làm process/gate không hợp lệ hoặc phải xử lý theo OCAP. |
| **MUST NOT / CẤM** | Hành động không được thực hiện trong phạm vi quy định. |
| **SHOULD / NÊN** | Khuyến nghị mặc định; ngoại lệ phải có lý do và được ghi nhận. |
| **MAY / CÓ THỂ** | Lựa chọn tùy theo bối cảnh, risk tier hoặc quyết định của dự án. |
| **Process** | Một công đoạn có đầu vào, hoạt động, tham số kiểm soát, đầu ra, người chịu trách nhiệm và điều kiện kết thúc. |
| **Process Run** | Một lần thực thi cụ thể của một process. |
| **Gate** | Điểm quyết định cho phép hoặc không cho phép chuyển sang giai đoạn tiếp theo. |
| **Independent Review** | Hoạt động thẩm định bởi tác nhân/người không tạo ra đầu ra đang được review. |
| **Baseline** | Phiên bản tài liệu đã được duyệt, cố định và làm căn cứ cho các bước sau. |
| **Artifact** | Tài liệu, mã nguồn, test, báo cáo, cấu hình hoặc bằng chứng được tạo ra trong process. |
| **Parameter** | Điều kiện kiểm soát process thuộc một trong bốn nhóm: phải đạt, không được làm, không được vi phạm, không được vượt qua. |

### 0.4. Phạm vi áp dụng và tỷ lệ kiểm soát

SDD v3 áp dụng cho:

- Tính năng mới, thay đổi hành vi và mở rộng hệ thống.
- Sửa lỗi, bảo trì, nâng cấp và tái cấu trúc.
- Thay đổi kiến trúc, API, schema dữ liệu, quyền truy cập, lưu trữ hoặc vòng đời dữ liệu.
- Công việc do developer, một AI agent hoặc nhiều AI agent luân phiên thực hiện.

Mọi thay đổi mã nguồn phải có căn cứ truy nguyên. Với thay đổi tài liệu thuần túy, có thể dùng quy trình rút gọn nếu dự án quy định rõ; không được dùng quy trình rút gọn để né review, phê duyệt hoặc kiểm soát rủi ro có liên quan.

---

## 1. Triết lý và nguyên tắc nền tảng

### 1.1. Process là đơn vị tổ chức công việc

SDD v1/v2 mô tả chủ yếu các loại tài liệu và trình tự tạo tài liệu. SDD v3 coi **process** là đơn vị tổ chức và kiểm soát công việc. Tài liệu là đầu ra hoặc đầu vào của process, không phải mục tiêu tự thân.

Ví dụ: process `REQ` không được coi là hoàn thành chỉ vì đã tạo một file `REQ-*.md`. Nó chỉ hoàn thành khi:

- Nội dung đạt tiêu chuẩn REQ.
- Các tham số kiểm soát của process được đáp ứng.
- Reviewer độc lập đã kiểm tra và đưa ra kết luận.
- Gate tương ứng đã được người có thẩm quyền ký.
- PROJECT_STATE và HANDOFF đã được cập nhật.

### 1.2. Không được xác nhận dây chuyền theo kiểu thiên kiến xác nhận

Process sau sử dụng đầu ra process trước làm nguyên liệu, nhưng không có nghĩa phải mặc nhiên đồng ý với process trước.

- Reviewer phải đánh giá tính đúng đắn, không chỉ kiểm tra tài liệu có khớp nhau hay không.
- Process sau được quyền nêu finding và challenge giả định, yêu cầu hoặc quyết định ở process trước.
- Khi phát hiện sai sót nguồn, không được sửa lén tài liệu upstream để làm cho tài liệu downstream khớp nhau.
- Phải dùng FEEDBACK để quay lại process bị ảnh hưởng, đánh giá lại các đầu ra phụ thuộc và chạy lại các review/gate cần thiết.

### 1.3. Không tự mở rộng phạm vi

Developer/agent chỉ được thực hiện nội dung thuộc phạm vi APR hiện hành. Không tự thêm tính năng, thay đổi hành vi, public API, kiến trúc, schema hoặc cơ chế bảo vệ dữ liệu chỉ vì cho rằng đó là cải tiến hợp lý.

Khi phát hiện yêu cầu mới:

1. Dừng phần việc nằm ngoài phạm vi.
2. Ghi nhận đề xuất và lý do.
3. Xác định đó là thay đổi trong chu kỳ hiện tại hay một REQ mới.
4. Chờ người có thẩm quyền quyết định và phê duyệt.

### 1.4. Không tự phê duyệt

Tác nhân tạo REQ, ADR, SFMECA, SPEC, DESIGN, Test Design, TASK, mã nguồn hoặc VERIFY không được tự cấp phê duyệt cho chính đầu ra của mình.

- Process Review phải do reviewer độc lập thực hiện.
- QA đưa ra verdict, không ký Gate.
- Gate chỉ có hiệu lực khi Human Architect / Authorized Approver ký APR hoặc Gate Record hợp lệ.
- Người phê duyệt phải có thẩm quyền được dự án xác định.

### 1.5. Baseline đã duyệt là bất biến

Tài liệu `Approved` được xem là baseline bất biến. Khi thay đổi nội dung:

- Tạo phiên bản/revision mới, không ghi đè baseline cũ.
- Giữ lại bản cũ và lịch sử thay đổi.
- Tính lại SHA256 cho artifact mới.
- Đánh giá các tài liệu, test, APR và process downstream bị ảnh hưởng.
- Thu hồi hoặc đánh dấu hết hiệu lực các approval/review không còn khớp.

### 1.6. Completed ≠ Verified ≠ Approved

| Trạng thái | Ý nghĩa |
|---|---|
| `Completed` | Tác nhân đã hoàn thành hoạt động được giao và tạo đầu ra. |
| `Reviewed` | Reviewer độc lập đã thẩm định đầu ra và ghi kết luận. |
| `Verified` | Hành vi/kết quả đã được kiểm chứng bằng tiêu chí và bằng chứng thực thi. |
| `Approved` | Người có thẩm quyền đã ký cho phép baseline/phạm vi/gate. |
| `Released` | Thay đổi đã được đưa vào nhánh hoặc môi trường phát hành theo quy trình tổ chức. |

Một trạng thái không tự động suy ra trạng thái khác. Ví dụ, `Completed` không đồng nghĩa `Verified`, và `Verified` không tự cấp quyền `Released`.

### 1.7. Fail-fast và bằng chứng thực tế

- Cấm nuốt lỗi hoặc chuyển lỗi thành trạng thái thành công giả.
- Cấm khai báo `Pass` khi test chưa chạy, bị skip, không có assertion hoặc không có bằng chứng.
- Không suy diễn kết quả chưa đo được.
- Khi thiếu dữ liệu, môi trường, quyền truy cập hoặc điều kiện xác minh, phải ghi `Blocked` / `Not Verified`.
- Báo cáo phải phân biệt dữ kiện, giả định, suy luận và điều chưa biết.

### 1.8. AGENTS.md là policy, không phải enforcement

`AGENTS.md` hướng dẫn tác nhân nhưng không phải cơ chế bảo mật. Phải triển khai lớp enforcement tương ứng khi cần ngăn chặn hành vi:

- Branch protection và quyền ghi/merge.
- CI kiểm tra test, lint, manifest và gate state.
- Quy trình human approval.
- Bảo vệ secret và credential.
- Quyền truy cập môi trường, database và storage.

Không được tuyên bố một hành động bị ngăn chặn về mặt kỹ thuật chỉ vì `AGENTS.md` cấm hành động đó.

---

## 2. Mô hình tổ chức SDD v3

### 2.1. Các thành phần

| Thành phần | Vai trò |
|---|---|
| SDD Cycle | Chu kỳ thay đổi có phạm vi xác định, từ proposal đến G8 và hậu kiểm. |
| Process | Công đoạn độc lập trong chu kỳ. |
| Process Standard | Chuẩn quy định cách thực thi và tiêu chuẩn đầu ra của một process. |
| Process Executor | Agent duy nhất chịu trách nhiệm thực thi Process Run. |
| Process Reviewer | Tác nhân độc lập thẩm định đầu ra; không phải tác nhân đã tạo đầu ra. |
| QGP | Giao thức QA độc lập áp dụng tại từng Gate. |
| Gate | Điểm con người phê duyệt hoặc từ chối chuyển bước. |
| APR / Gate Record | Bằng chứng chính thức của quyết định phê duyệt. |
| PROJECT_STATE | Trạng thái hiện tại duy nhất của dự án/chu kỳ đang hoạt động. |
| HANDOFF | Hướng dẫn chuyển giao đầu ra và trách nhiệm sang process/agent tiếp theo. |
| OCAP | Cơ chế dừng process cục bộ khi tham số bị vi phạm lặp lại. |
| FEEDBACK | Cơ chế khóa chu kỳ ở cấp dự án và quay lại process trước đó để sửa nguồn sai. |
| INCIDENT | Quy trình xử lý sự cố sau khi chu kỳ SDD đã kết thúc. |

### 2.2. Một process đang hoạt động tại một thời điểm

Trong cùng một SDD Cycle, mặc định chỉ có **một process ở trạng thái `in_progress`** tại một thời điểm.

- Không chạy đồng thời hai process trong cùng chu kỳ.
- Mỗi process run có đúng một Process Executor được chỉ định.
- Một process không được chia cho nhiều agent cùng chỉnh sửa đầu ra trong cùng một run.
- Reviewer là tác nhân khác với executor và thực hiện ở process Review tương ứng.
- Nếu cần đổi executor khi process đang chạy, phải kết thúc/đóng run hiện tại ở trạng thái `Blocked` hoặc `Superseded`, cập nhật HANDOFF và tạo run tiếp theo có định danh riêng.

Quy tắc tuần tự này nhằm giữ trách nhiệm rõ ràng, giảm xung đột ghi file và tránh nhiều agent đồng thời thay đổi một baseline. Nếu dự án muốn chạy nhiều chu kỳ độc lập song song, phải xác định phạm vi tách biệt, PROJECT_STATE riêng cho từng workflow hoặc cơ chế điều phối tương đương được Human Architect phê duyệt; không được tự ý phá vỡ quy tắc trên.

### 2.3. Một tác nhân duy nhất cho mỗi process

Mỗi Process Run phải lưu:

- `process_id` và `process_run_id`.
- Agent/provider/model/session ID (nếu có).
- Thời điểm bắt đầu và kết thúc.
- Input artifact và hash.
- Output artifact và hash.
- Reviewer ID và QA Report ID.

**Mỗi process khác nhau trong cùng một SDD Cycle phải được giao cho một agent identity riêng biệt.** Không tái sử dụng cùng một agent để thực thi hai process khác nhau trong chu kỳ nếu chưa có ngoại lệ được Human Architect phê duyệt và ghi rõ lý do. Process Review luôn phải do agent khác với executor của process được review. Với Gate process, agent có thể chuẩn bị hồ sơ và kiểm tra tính đầy đủ; quyết định ký Gate vẫn thuộc Human Approver.

Process Executor không được tự review đầu ra của mình. Reviewer phải là một tác nhân khác, có quyền chỉ đọc đối với output đang review. Khác biệt giữa reviewer và executor phải có thể kiểm tra được qua định danh agent/session và lịch sử thao tác.

Sử dụng model/provider khác nhau là cách tăng tính độc lập, nhưng không thay thế các yêu cầu tối thiểu: khác tác nhân thực thi, không tự review, quyền đọc-only và căn cứ review trực tiếp trên artifact/bằng chứng.

### 2.4. Process Standard là hợp đồng thực thi

Mỗi process phải có `PROCESS_STANDARD.md` riêng. Đây là hợp đồng xác định:

- Mục tiêu và phạm vi process.
- Đầu vào bắt buộc, trạng thái và phiên bản đầu vào.
- Những gì process phải đạt được.
- Những gì process không được làm.
- Những gì process không được vi phạm.
- Những giới hạn process không được vượt qua.
- Phương pháp tạo output và bằng chứng.
- Acceptance Criteria và điều kiện chuyển bước.
- Các parameter ID và quy tắc OCAP.
- Cách bàn giao cho process tiếp theo.

Agent không được bắt đầu process nếu thiếu Standard, thiếu đầu vào bắt buộc hoặc không hiểu rõ parameter có liên quan.

### 2.5. Bốn nhóm Parameter bắt buộc

Mỗi `PROCESS_STANDARD.md` phải mô tả ít nhất bốn nhóm:

| Nhóm | Tên | Câu hỏi kiểm soát | Ví dụ |
|---|---|---|---|
| P1 | Must Achieve | Process bắt buộc phải đạt kết quả nào? | REQ phải có vấn đề, mục tiêu, phạm vi và acceptance criteria có thể kiểm chứng. |
| P2 | Must Not Do | Process bị cấm thực hiện hành động nào? | REQ process không được tự quyết định framework hoặc database khi chưa có ADR. |
| P3 | Must Not Violate | Bất biến/quy tắc nào tuyệt đối không được vi phạm? | Không làm lộ dữ liệu bí mật; không thay đổi baseline đã duyệt. |
| P4 | Must Not Exceed | Không được vượt quá giới hạn nào? | Không vượt scope, ngân sách, latency, payload, thời hạn hoặc mức rủi ro được phê duyệt. |

Mỗi parameter phải có tối thiểu `parameter_id`, mô tả, nguồn căn cứ, cách đo/kiểm tra, bằng chứng cần có và mức độ nghiêm trọng. Các tham số định lượng phải có đơn vị, ngưỡng, điều kiện đo và nguồn dữ liệu.

---

## 3. Vòng đời 23 Process và 8 Gate

### 3.1. Sơ đồ tổng thể

```text
PROPOSAL
   |
   v
P01 REQ -> P02 REQ REVIEW -> P03 G1 APPROVE
                                  |
                                  v
P04 ADR -> P05 ADR REVIEW -> P06 G2 APPROVE
                                  |
                                  v
P07 SFMECA -> P08 SFMECA REVIEW -> P09 G3 APPROVE
                                  |
                                  v
P10 SPEC -> P11 SPEC REVIEW -> P12 G4 APPROVE
                                  |
                                  v
P13 UT/IT TEST DESIGN -> P14 TEST DESIGN REVIEW -> P15 G5 APPROVE
                                  |
                                  v
P16 TASK DESIGN -> P17 TASK REVIEW -> P18 G6 APPROVE + APR
                                  |
                                  v
P19 IMPLEMENT -> P20 IMPLEMENTATION REVIEW -> P21 G7 APPROVE
                                  |
                                  v
P22 FINAL QA & REPORT -> P23 G8 APPROVE / RELEASE
                                  |
                                  v
                         OBSERVE + EVALUATE
                                  |
                    +-------------+-------------+
                    |                           |
                 FEEDBACK                     INCIDENT
             (cycle chưa kết thúc)       (cycle đã kết thúc)
```

FEEDBACK là nhánh quay ngược trong chu kỳ hiện tại. INCIDENT là chu kỳ xử lý sự cố mới sau khi chu kỳ trước đã hoàn thành G8.

### 3.2. Danh mục 23 process

| STT | Process ID | Tên process | Đầu ra chính | Review độc lập | Gate |
|---:|---|---|---|---|---|
| 1 | `P01-REQ` | Requirement Definition | `REQ-*.md` | P02 | G1 sau P02 |
| 2 | `P02-REQ-REVIEW` | Requirement Review | `REVIEW-REQ-*.md` / QA report | — | — |
| 3 | `P03-G1` | Requirement Approval | Gate Record G1 | Human ký | G1 |
| 4 | `P04-ADR` | Architecture Decision | `ADR-*.md` | P05 | G2 sau P05 |
| 5 | `P05-ADR-REVIEW` | Architecture Decision Review | `REVIEW-ADR-*.md` / QA report | — | — |
| 6 | `P06-G2` | Architecture Decision Approval | Gate Record G2 | Human ký | G2 |
| 7 | `P07-SFMECA` | Risk Analysis | `SFMECA-*.md` | P08 | G3 sau P08 |
| 8 | `P08-SFMECA-REVIEW` | Risk Analysis Review | `REVIEW-SFMECA-*.md` / QA report | — | — |
| 9 | `P09-G3` | Risk Acceptance / Architecture Ratification | Gate Record G3 | Human ký | G3 |
| 10 | `P10-SPEC` | Behavioral Specification | `SPEC-*.md` | P11 | G4 sau P11 |
| 11 | `P11-SPEC-REVIEW` | Specification Review | `REVIEW-SPEC-*.md` / QA report | — | — |
| 12 | `P12-G4` | Specification Baseline Approval | Gate Record G4 | Human ký | G4 |
| 13 | `P13-TEST-DESIGN` | Unit & Integration Test Design | `UT-DESIGN-*`, `IT-DESIGN-*` | P14 | G5 sau P14 |
| 14 | `P14-TEST-DESIGN-REVIEW` | Test Design Review | `REVIEW-TEST-DESIGN-*.md` / QA report | — | — |
| 15 | `P15-G5` | Test Design Approval | Gate Record G5 | Human ký | G5 |
| 16 | `P16-TASK-DESIGN` | Task Decomposition & Design | `TASK-*.md` / Task Plan | P17 | G6 sau P17 |
| 17 | `P17-TASK-REVIEW` | Task Design Review | `REVIEW-TASK-*.md` / QA report | — | — |
| 18 | `P18-G6` | Execution Scope Approval | APR và Gate Record G6 | Human ký | G6 |
| 19 | `P19-IMPLEMENT` | Implementation | mã nguồn, test implementation, Candidate Commit | P20 | G7 sau P20 |
| 20 | `P20-IMPLEMENT-REVIEW` | Implementation Review | `REVIEW-IMPLEMENTATION-*.md` / QA report | — | — |
| 21 | `P21-G7` | Implementation Candidate Approval | Gate Record G7 | Human ký | G7 |
| 22 | `P22-FINAL-QA` | Final QA & Verification Report | `VERIFY-*.md`, `IMP-*.yaml`, QA report | QA độc lập | G8 sau P22 |
| 23 | `P23-G8` | Final Release Approval | Gate Record G8 / release decision | Human ký | G8 |

### 3.3. Quy tắc diễn giải 8 Gate

| Gate | Đối tượng phê duyệt | Ý nghĩa quyết định | Điều kiện chính |
|---|---|---|---|
| G1 | REQ | Vấn đề, mục tiêu, phạm vi và tiêu chí chấp nhận là đúng và đủ để phân tích kiến trúc. | REQ Review đạt; không còn điểm mơ hồ ảnh hưởng phạm vi. |
| G2 | ADR | Chấp nhận phương án kiến trúc được đề xuất về mặt định hướng. | ADR Review đạt; ADR đã xét 4 nhóm tình huống. G2 chưa cho phép triển khai. |
| G3 | SFMECA + ratification ADR | Chấp nhận hồ sơ rủi ro và xác nhận kiến trúc đủ điều kiện trở thành căn cứ cho SPEC. | RPN và mitigation được xử lý; residual risk được chấp nhận. |
| G4 | SPEC Baseline | Chấp nhận hành vi cần đạt và hành vi bị cấm. | SPEC Review đạt; có acceptance criteria và test scenarios. |
| G5 | UT/IT Test Design | Chấp nhận chiến lược và thiết kế kiểm thử. | Test target, expected, assertion, evidence và coverage rõ. |
| G6 | TASK Design + APR | Cho phép thực thi chính xác phạm vi được nêu trong APR. | TASK Review đạt; input baseline/hash khớp; scope allowed/forbidden rõ. |
| G7 | Implementation Candidate | Chấp nhận ứng viên mã nguồn đủ điều kiện chuyển sang Final QA. | Implementation Review đạt; Candidate SHA cố định; không có thay đổi ngoài scope. |
| G8 | Final QA / Release | Cho phép đóng chu kỳ, merge hoặc release theo phạm vi đã duyệt. | Final QA đạt; VERIFY và Manifest hợp lệ; người có thẩm quyền ký. |

### 3.4. Giải quyết khác biệt giữa 5 Gate v2.1 và 8 Gate v3

| SDD v2.1 | SDD v3 | Thay đổi |
|---|---|---|
| G1 Requirement | G1 Requirement | Giữ nguyên bản chất. |
| G2 ADR + SFMECA | G2 ADR; G3 SFMECA + ratification | Tách phê duyệt kiến trúc định hướng khỏi chấp nhận rủi ro. |
| G3 SPEC Baseline | G4 SPEC Baseline | Dời số thứ tự do có Gate SFMECA riêng. |
| G4 Execution Gate (APR) | G6 Execution Scope Approval (APR) | Thêm Gate Test Design và Task Design trước khi cấp quyền code. |
| G5 Verification & Release | G7 Implementation Candidate; G8 Final QA/Release | Tách review implementation khỏi final QA và quyết định release. |

**Quy tắc chuyển tiếp:** G2 không được hiểu là phê duyệt rủi ro. ADR chỉ trở thành kiến trúc baseline đủ điều kiện dùng tiếp sau G3. Không agent nào được viết mã chỉ dựa trên G2; phải có G6 và APR hợp lệ.

### 3.5. QA tại từng Gate

Mỗi Gate G1–G8 MUST có QA độc lập từ process Review ngay trước Gate. Thiếu QA độc lập làm Gate `INVALID`.

QA verdict:

- `PASS`: không có finding ngăn cản Gate.
- `PASS_WITH_CONDITIONS`: chỉ còn điều kiện không chặn; phải có owner, hạn xử lý và cách theo dõi.
- `BLOCKED`: chưa đủ điều kiện hoặc có finding chặn Gate.

Severity:

- `BLOCKER`: nguy cơ làm vô hiệu căn cứ, gây mất dữ liệu, vi phạm an toàn/bảo mật hoặc làm kết quả không thể tin cậy.
- `HIGH`: sai sót trọng yếu, phải giải quyết trước khi ký Gate.
- `MEDIUM`: rủi ro/thiếu sót có thể quản lý bằng điều kiện được ghi nhận.
- `LOW`: vấn đề nhỏ, không làm thay đổi kết luận chính.

BLOCKER/HIGH mặc định chặn ký Gate. Human có thẩm quyền chỉ được override theo quy định của tổ chức bằng văn bản có lý do, phạm vi, risk acceptance và người chịu trách nhiệm; không được yêu cầu QA đổi verdict để hợp thức hóa quyết định.

### 3.6. Quy tắc hash và chữ ký Gate

Mỗi Gate Record phải tham chiếu:

- Process Run ID và artifact ID/version.
- SHA256 của từng artifact trọng yếu được dùng để ra quyết định.
- QA Report ID, verdict, severity và reviewer identity.
- Human Approver, thời điểm, quyết định và điều kiện.
- Git commit chứa các artifact nếu đã có commit tài liệu.
- Candidate Code Git SHA khi đã tồn tại (bắt buộc từ G7/G8).

Tại G1–G6, chưa nhất thiết có Candidate Code SHA. Khi đó phải lưu SHA256 của artifact và, nếu tài liệu được quản lý bằng Git, Git SHA của commit chứa baseline tài liệu. Không được bịa một Candidate Code SHA cho giai đoạn chưa có mã nguồn.

SHA256 xác nhận tính toàn vẹn theo nội dung byte, không chứng minh danh tính người phê duyệt. Danh tính và thẩm quyền phải được xác nhận bởi APR/Gate Record và cơ chế bảo vệ kho lưu trữ/approval.

---

## 4. Quy chuẩn đầu ra cho từng Process

### 4.1. P01 — Requirement Definition (REQ)

**Mục tiêu:** xác định vấn đề cần giải quyết và kết quả nghiệp vụ mong muốn mà không khóa trước giải pháp kỹ thuật.

REQ MUST có:

- Bối cảnh và vấn đề hiện tại, kèm bằng chứng nếu có.
- Người dùng/bên liên quan và tác động.
- Mục tiêu, kết quả kỳ vọng và tiêu chí thành công.
- Phạm vi `in_scope` và `out_of_scope`.
- Functional Requirements và Non-functional Requirements.
- Ràng buộc, phụ thuộc, giả định và điều chưa biết.
- Acceptance Criteria có thể đo/quan sát.
- Mức ưu tiên, mức tác động và risk tier ban đầu.

REQ MUST NOT:

- Biến giải pháp kỹ thuật chưa được đánh giá thành yêu cầu bắt buộc.
- Dùng từ mơ hồ như "nhanh", "tốt", "dễ dùng" mà không có cách kiểm chứng.
- Gộp nhiều mục tiêu độc lập thành một tiêu chí không thể truy nguyên.

**Đầu ra:** REQ Draft; danh sách câu hỏi mở; liên kết source/evidence.  
**Điều kiện chuyển P02:** đủ thông tin để một reviewer độc lập đánh giá phạm vi và acceptance criteria.

### 4.2. P02 — Requirement Review

Reviewer MUST kiểm tra:

1. Vấn đề có thật, cụ thể và có bằng chứng tương xứng không?
2. REQ có phân biệt vấn đề với giải pháp không?
3. Mục tiêu và acceptance criteria có thể kiểm chứng không?
4. Scope và out-of-scope có đủ để ngăn scope creep không?
5. Có thiếu actor, business identity, data lifecycle hoặc ràng buộc quan trọng không?
6. Có mâu thuẫn, giả định ngầm hoặc phụ thuộc chưa được ghi nhận không?

Reviewer được quyền challenge REQ ngay cả khi nội dung nhất quán về mặt hình thức. Review output phải phân loại finding, severity, vị trí và bằng chứng.

### 4.3. P03 — G1 Requirement Approval

G1 chỉ được ký khi:

- REQ Review có verdict chấp nhận.
- Finding BLOCKER/HIGH đã xử lý hoặc có override hợp lệ theo thẩm quyền.
- Human xác nhận vấn đề, mục tiêu, phạm vi và acceptance criteria.
- Artifact ID/version/hash khớp bản được ký.

Sau G1, REQ trở thành baseline. Mọi thay đổi nội dung quan trọng phải tạo revision và đánh giá lại các đầu ra phụ thuộc.

### 4.4. P04 — Architecture Decision (ADR)

**Mục tiêu:** chọn phương án kỹ thuật có căn cứ, thể hiện phương án thay thế và hệ quả.

ADR MUST có:

- Context/problem statement và các constraint lấy từ REQ.
- Tiêu chí so sánh và trọng số nếu có.
- Ít nhất các phương án thực tế đã được xem xét, bao gồm phương án không thay đổi khi phù hợp.
- Lý do chọn và lý do loại phương án khác.
- Consequences: tích cực, tiêu cực, chi phí chuyển đổi, vận hành và lock-in.
- Compatibility, migration, rollback và failure behavior khi có liên quan.
- Phân tích 4 nhóm tình huống Happy, Related, Edge, Conflict ở cấp kiến trúc.
- Các giả định, unresolved questions và risk candidates chuyển sang SFMECA.

ADR phải suy nghĩ về 4 nhóm tình huống:

| Nhóm | Câu hỏi kiến trúc |
|---|---|
| Happy | Phương án hoạt động thế nào trong luồng chuẩn? |
| Related | Thành phần liên quan, dữ liệu lân cận, API hoặc hệ thống tích hợp bị tác động ra sao? |
| Edge | Điều kiện biên, dữ liệu lớn/rỗng, giới hạn tài nguyên và trạng thái bất thường được xử lý thế nào? |
| Conflict | Xung đột đồng thời, quyền truy cập, lỗi phụ thuộc, race condition hoặc trạng thái không nhất quán được xử lý thế nào? |

ADR MUST NOT:

- Chỉ mô tả giải pháp đã chọn mà không so sánh phương án.
- Dùng giả định chưa xác minh như dữ kiện.
- Tự coi một quyết định chưa đánh giá SFMECA là đã được chấp nhận về rủi ro.

**Đầu ra:** ADR Proposed; các phương án; hệ quả; risk candidates để P07 xử lý.

### 4.5. P05 — Architecture Decision Review

Reviewer MUST:

- Kiểm tra ADR có trả lời đúng vấn đề REQ không.
- Đánh giá tiêu chí so sánh có thiên lệch hay không.
- Xác minh phương án thay thế có thực tế và được đánh giá công bằng không.
- Challenge tính khả thi, compatibility, scalability, operability, security và lock-in khi có liên quan.
- Kiểm tra 4 nhóm Happy/Related/Edge/Conflict đã được phân tích đúng ở cấp kiến trúc chưa.
- Liệt kê rủi ro cần SFMECA, không để ADR tự kết luận rủi ro thấp khi chưa có phân tích.

### 4.6. P06 — G2 Architecture Decision Approval

G2 phê duyệt **định hướng kiến trúc được chọn**, với điều kiện quyết định chưa được coi là baseline triển khai hoàn chỉnh cho tới khi qua G3.

Gate Record phải nói rõ:

- Phương án kiến trúc được chọn.
- Các điều kiện phải được SFMECA xác minh.
- Những rủi ro/giả định chưa được chấp nhận.
- Phần nào bị cấm triển khai trước G3/G6.

G2 không cấp APR triển khai mã nguồn.

### 4.7. P07 — SFMECA Risk Analysis

Mỗi quyết định kiến trúc (ADR) bắt buộc có SFMECA tương ứng.

Mỗi failure mode tối thiểu gồm:

- Failure Mode: dạng lỗi.
- Effect: hậu quả với người dùng, dữ liệu, hệ thống và vận hành.
- Cause: nguyên nhân tiềm tàng.
- Current Controls: kiểm soát hiện có.
- Severity (S), Occurrence (O), Detection (D).
- RPN = S × O × D.
- Mitigation: biện pháp phòng ngừa/phát hiện/giảm thiểu.
- Residual Risk: rủi ro còn lại sau mitigation.
- Owner, due date, status và evidence.

Thang điểm mặc định S/O/D từ 1–5; RPN tối đa 125.

| RPN | Phân loại | Điều kiện |
|---:|---|---|
| `RPN >= 60` | High | Bắt buộc có mitigation plan trước khi G3 chấp nhận rủi ro. |
| `30 <= RPN < 60` | Medium | Phải có biện pháp xử lý trước khi G4 chốt SPEC baseline. |
| `RPN < 30` | Low | Có thể chấp nhận có điều kiện và theo dõi; phải ghi lý do. |

Điểm RPN không thay thế đánh giá chuyên môn. Một failure mode có severity nghiêm trọng, dù RPN thấp do occurrence/detection, vẫn có thể bị xếp mức chặn theo risk profile.

### 4.8. P08 — SFMECA Review

Reviewer độc lập MUST kiểm tra:

- Có bỏ sót failure mode quan trọng so với ADR và domain không.
- S/O/D có logic và căn cứ hay chỉ là điểm tùy ý.
- Detection score có phản ánh khả năng phát hiện trước khi hậu quả xảy ra không.
- Mitigation có tác động trực tiếp đến nguyên nhân/hậu quả không.
- Residual risk và owner có rõ không.
- Rủi ro về identity, referential integrity, data lifecycle, authorization/tenancy, concurrency, threat model, test integrity và audit/governance đã được xét khi áp dụng chưa.

### 4.9. P09 — G3 Risk Acceptance / Architecture Ratification

G3 MUST:

- Kiểm tra SFMECA đã review và các mitigation bắt buộc đã có owner/điều kiện.
- Quyết định chấp nhận, yêu cầu sửa hoặc từ chối residual risk.
- Xác nhận ADR trở thành architecture baseline có thể dùng cho P10.
- Ghi rõ rủi ro được chấp nhận, người chịu trách nhiệm và trigger cần theo dõi.

Không được chuyển sang SPEC baseline nếu còn RPN >= 60 không có mitigation được chấp thuận. RPN 30–59 phải có cách xử lý trước G4.

### 4.10. P10 — Behavioral Specification (SPEC)

SPEC xác định **hệ thống phải làm gì, không được làm gì và phải giữ bất biến nào**, không mô tả đơn thuần cách lập trình.

SPEC MUST có:

- REQ/ADR/SFMECA baseline và phiên bản liên quan.
- Actor, use case, precondition và main flow.
- Luật nghiệp vụ, dữ liệu đầu vào/đầu ra và trạng thái.
- State transition và các điều kiện lỗi.
- Permission, identity, tenancy và data lifecycle khi áp dụng.
- Functional và non-functional acceptance criteria.
- Scenario Happy/Related/Edge/Conflict.
- Must Achieve, Must Not Do, Must Not Violate, Must Not Exceed.
- Các giả định, ngoại lệ, unresolved questions và giới hạn.
- Yêu cầu observability/evaluation phù hợp.

SPEC phải mô tả cả hành vi bị cấm, ví dụ:

- Không được dùng display name hoặc thuộc tính mutable làm định danh bất biến.
- Không được cho phép đọc dữ liệu tenant khác.
- Không được xóa dữ liệu khi đang có retention/legal hold hợp lệ.
- Không được trả trạng thái thành công khi transaction đã rollback.
- Không được làm mất audit trail khi thay đổi quyền hoặc vòng đời dữ liệu.

Các ví dụ trên chỉ áp dụng khi phù hợp với miền nghiệp vụ và được xác nhận trong REQ/SPEC; không được tự động áp lên mọi hệ thống.

### 4.11. P11 — Specification Review

Reviewer MUST challenge:

- SPEC có truy nguyên được từ REQ và ADR không.
- Acceptance criteria có đo được và không mâu thuẫn không.
- Các luồng lỗi và hành vi bị cấm đã đủ chưa.
- Expected behavior có bị phụ thuộc quá mức vào implementation không.
- Các trường hợp Related/Edge/Conflict có bị bỏ qua không.
- Data identity/lifecycle, authorization, tenancy, concurrency và audit đã được xem xét theo domain/risk tier chưa.
- Các điểm chưa xác định có bị che bằng giả định không.

### 4.12. P12 — G4 SPEC Baseline Approval

G4 phê duyệt đúng revision/hash của SPEC. Sau G4:

- SPEC trở thành baseline.
- Test Design và Task Design phải tham chiếu đúng version/hash.
- Thay đổi SPEC phải tạo revision và dùng FEEDBACK nếu chu kỳ đang chạy bị ảnh hưởng.
- Không được dùng bản Draft hoặc bản đã superseded để triển khai.

### 4.13. P13 — Unit & Integration Test Design

P13 chuyển acceptance criteria và rủi ro thành các test case có thể thực thi.

UT-DESIGN phải xác định:

- Đơn vị logic thực sự cần test.
- Target (module/function/file), preconditions và fixture.
- Input cụ thể, Expected đo lường được và Assertion.
- Các dependency được mock và lý do mock.
- Các tình huống lỗi/biên và state transition.

IT-DESIGN phải xác định:

- Ranh giới tích hợp thực sự cần xác minh.
- Thành phần thật nào được kết nối với nhau.
- Môi trường, DB, object storage, API hoặc message broker cần thiết.
- Dữ liệu chuẩn bị và trạng thái sau thực thi.
- Bằng chứng ở ranh giới tích hợp.

Test Design phải xem xét 4 Scenario Classes và các QGP Dimensions phù hợp. Không được tuyên bố Integration Test nếu mock toàn bộ thành phần thuộc ranh giới tích hợp cần xác minh.

### 4.14. P14 — Test Design Review

Reviewer MUST kiểm tra:

- Mỗi acceptance criterion quan trọng có test tương ứng hay có lý do không test.
- Target kiểm thử có thực sự đại diện cho hành vi cần xác minh.
- Input/Expected/Assertion có phân biệt được đúng và sai.
- Related, Edge, Conflict, negative/abuse và regression cases có phù hợp.
- Test design có tránh codify giả định thiết kế sai không.
- IT design có kiểm tra ranh giới tích hợp thật hay chỉ kiểm tra mock.
- Có tiêu chí cho DB, storage và trạng thái thực tế khi cần không.

### 4.15. P15 — G5 Test Design Approval

G5 phê duyệt UT/IT Design, test coverage và các ngoại lệ đã giải thích. Test Design đã duyệt là căn cứ để viết test implementation tại P19.

### 4.16. P16 — Task Decomposition & Design

P16 chia phạm vi SPEC thành các TASK nhỏ, rõ ràng và có thể bàn giao.

Mỗi TASK phải có:

- TASK ID, mục tiêu và mô tả kết quả cần đạt.
- REQ/ADR/SFMECA/SPEC/DESIGN/Test Design IDs và versions.
- Phạm vi file/module dự kiến khi đã biết.
- Subtasks và thứ tự phụ thuộc.
- Test IDs bắt buộc.
- Điều được phép, điều bị cấm và giới hạn triển khai.
- Điều kiện hoàn thành và bằng chứng cần bàn giao.
- Phụ thuộc môi trường, quyền truy cập và dữ liệu.

Task decomposition không được cắt nhỏ theo kiểu làm mất acceptance criteria hoặc bỏ sót một ranh giới tích hợp quan trọng.

### 4.17. P17 — Task Design Review

Reviewer MUST xác nhận:

- Tất cả TASK nằm trong scope được duyệt.
- Không có TASK thiếu đầu vào hoặc không có điều kiện hoàn thành.
- Phụ thuộc và thứ tự thực hiện hợp lý.
- Không có task mơ hồ như "refactor cho sạch" mà không có mục tiêu đo được.
- TASK không tạo ra quyền tự thay đổi kiến trúc, API hoặc dữ liệu ngoài APR.
- Mỗi TASK liên kết được với test, evidence và output dự kiến.

### 4.18. P18 — G6 Execution Scope Approval và APR

G6 là **cổng duy nhất cấp quyền thực thi implementation** trong chu kỳ chuẩn.

APR MUST chỉ rõ:

- APR ID, người phê duyệt, thời điểm, expiry/revocation nếu áp dụng.
- Process/Task IDs được phép thực hiện.
- Baseline IDs, versions và SHA256 của REQ/ADR/SFMECA/SPEC/DESIGN/Test Design.
- `scope.allowed`: hành động, module, file hoặc hành vi được phép.
- `scope.forbidden`: hành vi, interface, migration hoặc tính năng bị cấm.
- Các điều kiện, môi trường và quyền được cấp.
- Test/evidence bắt buộc.
- Candidate/verification expectations.

Không có APR hợp lệ hoặc APR không khớp baseline hash thì P19 MUST NOT bắt đầu.

### 4.19. P19 — Implementation

Executor P19 chỉ được triển khai trong APR.

Bắt buộc:

- Đọc và xác minh baseline/hash, APR và TASK trước khi sửa mã.
- Tuân theo DESIGN và SPEC, không tự tạo hành vi mới.
- Viết test implementation bám Test Design đã duyệt.
- Ghi lại file thêm/sửa/xóa, lệnh chạy, exit code, log và kết quả đo.
- Thực hiện các test sơ bộ; không khai báo `Verified`.
- Tạo Candidate Commit sau khi thay đổi đủ ổn định để review.
- Ghi Candidate Git SHA và Implementation Manifest.

Cấm:

- Sửa trực tiếp baseline đã duyệt.
- Thay đổi ngoài `scope.allowed` hoặc thực hiện mục nằm trong `scope.forbidden`.
- Xóa/disable test để làm suite xanh.
- Sửa assertion chỉ để khớp implementation mà không có căn cứ SPEC.
- Nuốt lỗi hoặc đưa mock vào thay thế logic thật mà Test Design yêu cầu kiểm tra.

### 4.20. P20 — Implementation Review

Reviewer phải độc lập kiểm tra trên Candidate SHA, tối thiểu:

- Diff và danh sách file thay đổi so với baseline.
- Mỗi thay đổi có liên kết TASK/SPEC/ADR/APR.
- Không có scope creep hoặc thay đổi ngoài APR.
- Test code thật, target thật, assertion thật và evidence.
- DB/Storage state khi hành vi yêu cầu kiểm chứng state thực tế.
- Các thay đổi contract/generated/mock/migration bắt buộc theo scope.
- Lỗ hổng identity, authorization/tenancy, data lifecycle, concurrency và audit nếu có liên quan.
- Có lỗi bị che giấu, flaky test hoặc test codify giả định không.

Reviewer không chỉ đọc báo cáo agent. Reviewer phải mở trực tiếp mã test, lần theo target và kiểm tra logic assertion. Review output là read-only finding report.

### 4.21. P21 — G7 Implementation Candidate Approval

G7 xác nhận ứng viên implementation đủ điều kiện chuyển sang Final QA, không phải release approval.

Điều kiện:

- Candidate Git SHA được cố định.
- Implementation Review có verdict hợp lệ.
- Không còn finding BLOCKER/HIGH chưa xử lý hoặc override.
- Diff không vượt APR.
- Test/evidence sơ bộ có thể tái lập.
- Manifest ghi đúng baseline hash, APR, SHA và file thay đổi.

Nếu có sửa mã sau G7, Candidate SHA mới phải tạo và P20/G7 phải chạy lại trong phạm vi bị ảnh hưởng.

### 4.22. P22 — Final QA & Verification Report

P22 thực hiện Final QA trên đúng Candidate SHA được G7 chấp nhận.

Final QA MUST:

- Chạy bộ test bắt buộc trên Candidate SHA.
- Kiểm tra kết quả 4 Scenario Classes và QGP Dimensions áp dụng.
- Đánh giá finding từ P20 và tình trạng regression.
- Kiểm tra test integrity, evidence reproducibility và trạng thái môi trường.
- Xác nhận artifact hash, Candidate SHA và tài liệu baseline.
- Đánh giá observability/evaluation nếu nằm trong scope.
- Phân loại các phần Pass, Fail, Blocked, Invalid và Not Run.
- Ghi rõ giới hạn của kết luận.

Đầu ra: `VERIFY-*.md`, QA report, Implementation Manifest đã cập nhật. P22 không tự ký G8.

### 4.23. P23 — G8 Final Release Approval

G8 quyết định một trong các trạng thái:

- `Approved for Merge`.
- `Approved for Release`.
- `Approved with Conditions`.
- `Rejected`.
- `Blocked`.

G8 MUST tham chiếu VERIFY, QA report, Candidate SHA, artifact hashes, APR và người phê duyệt. Chỉ sau G8 mới được đóng chu kỳ hoặc merge/release theo phạm vi được ký.

### 4.24. Observe & Evaluate sau G8

Observe/Evaluate là giai đoạn hậu kiểm của chu kỳ, không nằm trong danh sách 23 process trước release.

- Theo dõi vận hành và các chỉ số đã nêu trong SPEC/DESIGN.
- Thu thập lỗi, hiệu năng, chất lượng và phản hồi người dùng.
- So sánh kết quả thực tế với acceptance criteria và mục tiêu nghiệp vụ.
- Ghi báo cáo EVAL/Operational Review khi phù hợp.
- Nếu phát hiện vấn đề trước khi chu kỳ hoàn tất G8, dùng FEEDBACK.
- Nếu phát hiện sự cố sau khi chu kỳ đã hoàn tất, dùng INCIDENT và chu kỳ REQ mới.

---

## 5. Process Directory và quản lý Process Run

### 5.1. Cấu trúc thư mục

Mỗi process có một thư mục riêng trong `Process/`. Cấu trúc khuyến nghị:

```text
Process/
├── P01-REQ/
│   ├── PROCESS_STANDARD.md
│   ├── INPUTS.md
│   ├── OUTPUTS/
│   ├── REVIEWS/
│   └── RUNS/
├── P02-REQ-REVIEW/
│   ├── PROCESS_STANDARD.md
│   └── RUNS/
├── P03-G1/
│   ├── PROCESS_STANDARD.md
│   └── RUNS/
├── ...
└── P23-G8/
    ├── PROCESS_STANDARD.md
    └── RUNS/
```

`PROCESS_STANDARD.md` là chuẩn ổn định. `RUNS/` lưu các lần chạy cụ thể. `OUTPUTS/` lưu artifact sinh ra nếu dự án không đặt chúng ở thư mục tài liệu trung tâm.

### 5.2. Định danh Process Run

ID gợi ý:

- Process: `P01-REQ`, `P02-REQ-REVIEW`, ... `P23-G8`.
- Cycle: `SDD-YYYY-NNN`.
- Run: `RUN-SDD-YYYY-NNN-Pxx-NNN`.
- Review: `REV-SDD-YYYY-NNN-Pxx-NNN`.
- Gate: `GATE-SDD-YYYY-NNN-Gx`.

ID không được tái sử dụng cho một run khác. Nếu process chạy lại do finding hoặc FEEDBACK, tạo run mới và liên kết run trước.

### 5.3. Trạng thái process

| Trạng thái | Ý nghĩa |
|---|---|
| `queued` | Đã xác định trong chu kỳ nhưng chưa đủ điều kiện bắt đầu. |
| `ready` | Đầu vào và Standard hợp lệ, có thể bắt đầu. |
| `in_progress` | Đang được một executor thực hiện. |
| `review_pending` | Executor hoàn thành, chờ reviewer độc lập. |
| `review_failed` | Review có finding chặn; phải sửa hoặc tạo FEEDBACK. |
| `completed` | Process và review đạt, điều kiện bàn giao hoàn thành. |
| `blocked` | Không thể tiếp tục do blocker/OCAP/FEEDBACK/phụ thuộc. |
| `invalid` | Run không tuân thủ Standard hoặc bằng chứng không hợp lệ. |
| `superseded` | Run bị thay thế bởi revision/run mới. |
| `skipped` | Chỉ dùng khi Human có thẩm quyền chấp thuận ngoại lệ và ghi lý do. |

### 5.4. Giao thức bắt đầu process

Trước khi bắt đầu, Executor MUST:

1. Đọc `AGENTS.md`, `PROJECT_STATE.yaml` và `HANDOFF.md`.
2. Đọc `PROCESS_STANDARD.md` tương ứng.
3. Xác minh process trước đã `completed` và Gate trước đã `approved` (nếu có).
4. Xác minh input artifact đúng ID/version/hash.
5. Xác minh không có FEEDBACK hoặc OCAP đang block.
6. Ghi `process.current`, `run_id`, `executor`, `started_at` và trạng thái `in_progress` vào PROJECT_STATE.
7. Không bắt đầu nếu thiếu input, APR hoặc quyền cần thiết.

### 5.5. Giao thức kết thúc process

Khi hoàn tất, Executor MUST:

1. Lưu output artifact với ID/version.
2. Tính SHA256 của artifact và lưu kết quả.
3. Ghi Actual/Evidence cho các parameter có thể đo.
4. Chuyển trạng thái sang `review_pending`.
5. Cập nhật PROJECT_STATE.
6. Cập nhật HANDOFF với input, output, hash, findings, việc chưa làm và hành động kế tiếp.
7. Chờ reviewer độc lập; không tự chuyển process tiếp theo.

Chỉ sau khi review đạt và Gate được ký (nếu cần) mới chuyển process tiếp theo sang `ready`.

### 5.6. Bàn giao giữa các agent

HANDOFF phải chỉ rõ:

- Process vừa hoàn tất và Process tiếp theo.
- Process Run ID, executor và reviewer.
- Input artifact/hash đã sử dụng.
- Output artifact/hash được bàn giao.
- Review verdict, QA report và Gate Record.
- Findings đã đóng, findings còn mở.
- Các ràng buộc/parameter cần lưu ý.
- Hành động được phép tiếp theo và hành động bị cấm.

Agent tiếp theo phải xác minh dữ kiện từ artifact được dẫn chiếu; không coi phần tóm tắt hội thoại là nguồn sự thật.

---

## 6. OCAP — xử lý vi phạm tham số process

### 6.1. Mục đích và phạm vi

OCAP (Out of Control Action Plan) là cơ chế kiểm soát khi một process vi phạm parameter đã định nghĩa trong `PROCESS_STANDARD.md`.

OCAP:

- Áp dụng trong phạm vi process hiện hành.
- Độc lập với FEEDBACK và INCIDENT.
- Không tự động yêu cầu tạo REQ mới.
- Có thể block process khi vi phạm tham số lặp lại.
- Chỉ Human có thẩm quyền mới được gỡ trạng thái OCAP.

### 6.2. Ngưỡng kích hoạt

Khi cùng một `parameter_id` bị xác nhận vi phạm đến **lần thứ ba** trong process đang thực hiện:

1. Dừng process ngay.
2. Đặt `PROJECT_STATE.ocap.status = blocked`.
3. Ghi parameter ID, số lần vi phạm, mô tả, thời điểm và evidence.
4. Tạo `OCAP-*.md` độc lập.
5. Cập nhật HANDOFF.
6. Thông báo Human Architect/Authorized Approver.

Không cần chờ đến lần thứ ba nếu một vi phạm đơn lẻ gây nguy cơ nghiêm trọng như mất dữ liệu, lộ bí mật, vượt quyền, phá hủy baseline hoặc làm sai lệch bằng chứng. Những trường hợp này phải block ngay theo Stop Conditions.

### 6.3. Đếm vi phạm

- Chỉ tính vi phạm có evidence hoặc được reviewer xác nhận.
- Mỗi event vi phạm phải có ID, không ghi đè event cũ.
- Một lần retry của cùng một lệnh không tự động được tính thành nhiều vi phạm nếu chỉ là một sự kiện; ngược lại, tái diễn cùng parameter ở các đầu ra/hành động khác nhau được ghi nhận riêng.
- Không tự reset bộ đếm khi đổi agent, đổi phiên hoặc tạo run mới.
- Reset/clear chỉ được thực hiện theo quyết định Human ghi trong OCAP record, sau khi có corrective action và kiểm chứng.

### 6.4. Điều kiện gỡ OCAP

Chỉ Human có thẩm quyền được:

- Chấp nhận corrective action.
- Quyết định process có được tiếp tục hay phải chạy lại.
- Ghi risk acceptance hoặc yêu cầu đổi Standard.
- Gỡ `blocked` và lưu người quyết định, thời điểm, lý do, evidence.

Agent không được tự xóa trường OCAP hoặc tự chuyển trạng thái về `clear`.

---

## 7. FEEDBACK — phản hồi ngược trong chu kỳ

### 7.1. Mục đích

FEEDBACK dùng khi **chu kỳ SDD chưa hoàn tất G8** nhưng phát hiện vấn đề yêu cầu điều tra, sửa đổi hoặc đánh giá lại một hay nhiều process trước đó.

FEEDBACK hoạt động ở cấp chu kỳ/dự án và block việc thực thi process mới cho đến khi đường quay lại được Human chấp thuận.

### 7.2. Khi nào dùng FEEDBACK

Ví dụ:

- P13 phát hiện SPEC không đủ để thiết kế test có thể phân biệt đúng/sai: quay lại P10/P11/P12.
- P19 phát hiện ADR/SPEC bỏ sót một điều kiện kiến trúc quan trọng: quay lại P04–P12 theo phạm vi ảnh hưởng.
- P20 phát hiện Test Design codify một giả định sai về identity hoặc data lifecycle: quay lại P13/P14/P15 và có thể cả P10.
- P22 phát hiện bằng chứng không thể tái lập vì điều kiện kiểm thử ở P13/P19 không đầy đủ: quay lại process xác định.

### 7.3. Quy trình FEEDBACK

1. Ghi nhận finding và bằng chứng.
2. Tạo ID `FBK-YYYY-NNN` và file `FBK-*.md`.
3. Đặt `PROJECT_STATE.feedback.status = blocked`.
4. Chỉ rõ process nguồn, process bị ảnh hưởng, process cần quay lại và các output phụ thuộc.
5. Dừng process kế tiếp, không tiếp tục dây chuyền.
6. Human xác nhận phạm vi feedback và thứ tự xử lý.
7. Thực hiện lại process bị ảnh hưởng bằng Process Run mới.
8. Review độc lập và ký lại những Gate bị ảnh hưởng.
9. Đánh giá lại downstream artifacts; không tự động tái sử dụng approval/hash cũ nếu input đã đổi.
10. Human ký quyết định đóng FEEDBACK; cập nhật PROJECT_STATE và HANDOFF.

### 7.4. FEEDBACK không đồng nghĩa INCIDENT

| Tiêu chí | FEEDBACK | INCIDENT |
|---|---|---|
| Thời điểm | Trước khi chu kỳ hoàn tất G8 | Sau khi chu kỳ đã hoàn tất G8 |
| Phạm vi | Quay lại process trước trong cùng chu kỳ | Tạo chu kỳ khắc phục/thay đổi mới |
| Tác động trạng thái | Block process tiếp theo ở cấp chu kỳ | Ghi nhận sự cố vận hành và kích hoạt quy trình mới |
| REQ mới | Không bắt buộc nếu vẫn là sửa đầu ra trong cùng chu kỳ | Tạo REQ mới cho thay đổi cần triển khai |
| Artifact | `FBK-*.md` | `INC-*.md`, REQ mới và hồ sơ liên quan |
| Quyền gỡ | Human | Human theo quy trình Incident |

### 7.5. Đóng FEEDBACK

FEEDBACK chỉ được đóng khi:

- Process mục tiêu đã được chạy lại và review độc lập.
- Các artifact downstream bị ảnh hưởng đã được cập nhật/review lại.
- Các Gate liên quan đã được ký lại.
- Hash/approval/manifest cũ đã được xác định còn hiệu lực hay bị thu hồi.
- Human chấp thuận đóng và cho phép tiếp tục chu kỳ.

---

## 8. QGP — Independent QA Gate Protocol

### 8.1. Nguyên tắc độc lập

Mỗi Gate G1–G8 MUST có QA độc lập. QA:

- Không phải tác nhân tạo artifact đang thẩm định.
- Không có quyền tự phê duyệt Gate.
- Có quyền đọc artifact và evidence cần thiết.
- Phải challenge cả tính đúng đắn của requirement/decision/spec, không chỉ đối chiếu sự nhất quán.
- Đưa ra verdict và severity rõ ràng.
- Gắn kết luận với artifact ID/version/hash và Git SHA khi có.

Thiếu QA độc lập ⇒ Gate `INVALID`.

### 8.2. Verdict và severity

| Verdict | Ý nghĩa |
|---|---|
| `PASS` | Không phát hiện finding chặn Gate; evidence đủ. |
| `PASS_WITH_CONDITIONS` | Có điều kiện không chặn, được mô tả rõ với owner và hạn xử lý. |
| `BLOCKED` | Có finding chặn, thiếu evidence hoặc input không hợp lệ. |

| Severity | Quy tắc mặc định |
|---|---|
| `BLOCKER` | Chặn Gate. Chỉ Human được override theo cơ chế exception có văn bản và risk owner. |
| `HIGH` | Chặn Gate cho đến khi giải quyết hoặc có override hợp lệ. |
| `MEDIUM` | Có thể đi tiếp nếu Human chấp nhận điều kiện, owner, due date và monitoring. |
| `LOW` | Ghi nhận và theo dõi; không làm mất hiệu lực Gate trừ khi có quy định domain cụ thể. |

### 8.3. Nội dung QA Report

QA Report tối thiểu có:

- QA Report ID.
- SDD Cycle ID, Process ID/Run ID và Gate ID.
- Artifact được review: ID, version, path, SHA256.
- Git SHA chứa artifact nếu có.
- Candidate Code SHA tại G7/G8.
- Reviewer identity, mode read-only và thời điểm.
- Input/criteria được dùng để đánh giá.
- Verdict, severity và rationale.
- Findings: ID, mô tả, vị trí, evidence, severity, owner/action.
- Các mục chưa kiểm tra và giới hạn.
- Kết luận độc lập và khuyến nghị Gate.

### 8.4. QA có quyền challenge

QA được phép challenge artifact dù artifact khớp tài liệu trước đó. "Đúng theo tài liệu" không đủ nếu chính tài liệu nguồn có thể sai hoặc mâu thuẫn với yêu cầu nghiệp vụ, invariant dữ liệu, threat model hay bằng chứng vận hành.

Khi challenge làm thay đổi căn cứ upstream, QA phải đề xuất FEEDBACK thay vì tự sửa artifact nguồn.

### 8.5. QGP Core, Profile và Domain Pack

Dự án nên tổ chức QGP tại `Governance/QGP/`:

- `CORE`: quy tắc QA chung, verdict/severity, độc lập, evidence và gate signature.
- `PROFILE`: risk tier, loại sản phẩm, môi trường, tiêu chuẩn áp dụng và ngoại lệ của dự án.
- `DOMAIN_PACK`: các chiều kiểm tra chuyên biệt theo domain.

Thay đổi QGP Core phải tăng phiên bản theo SemVer, có đánh giá ảnh hưởng, QA và Human approval. Profile phải khai báo risk tier/domain. Không sao chép cứng toàn bộ Domain Pack vào từng test nếu có thể tham chiếu bằng dimension ID. Duy trì `QA/README.md` làm chỉ mục QA Report theo Gate/Cycle/Candidate SHA; `PROJECT_STATE.yaml` lưu `last_qa_report` và `last_qa_verdict` để truy cập nhanh, nhưng không thay thế report gốc.

---

## 9. Kiểm thử và chống gian lận

### 9.1. Bốn Scenario Classes

Mọi tính năng phải được xem xét tối thiểu theo bốn nhóm:

| Nhóm | Mục tiêu | Ví dụ |
|---|---|---|
| Happy Path | Luồng hợp lệ tiêu chuẩn | Dữ liệu đúng, quyền đúng, thứ tự thao tác đúng. |
| Related Path | Ảnh hưởng đến thành phần/dữ liệu liên quan | Audit log, quota, permission, cache, reference hoặc thông báo. |
| Edge Cases | Điều kiện biên/cực trị | Rỗng, 0 byte, cực đại, ký tự đặc biệt, timeout, dữ liệu cũ. |
| Conflict Cases | Xung đột hoặc hành vi không hợp lệ | RBAC, concurrent write, race condition, duplicate request, trạng thái mâu thuẫn. |

Nếu một nhóm không áp dụng, Test Design phải ghi lý do có căn cứ. Không được bỏ qua chỉ vì khó triển khai test.

### 9.2. QGP Dimensions

Ngoài 4 Scenario Classes, test phải bao phủ các chiều QGP áp dụng theo risk tier/domain. Tối thiểu cần xem xét:

| ID | Dimension | Câu hỏi kiểm soát |
|---|---|---|
| D01 | Identity & Referential Integrity | Định danh có bất biến không? Có collision khóa? Có dùng thuộc tính mutable làm identity? |
| D02 | Data Lifecycle & Protection | Write/read/export, at-rest, backup, retention, legacy data và remediation có được bảo vệ? |
| D03 | State & Concurrency | State transition, transaction, locking và concurrent update có đúng? |
| D04 | AuthZ & Tenancy | Quyền, tenant isolation và cross-user/cross-tenant có an toàn? |
| D05 | Contract | API/schema/interface có giữ contract, compatibility và lỗi đúng? |
| D09 | Threat Model | Abuse, injection, privilege escalation và threat liên quan đã được kiểm tra? |
| D12 | Test Integrity | Test có target/assertion/evidence hợp lệ, không giả mạo hoặc codify sai giả định? |
| D14 | Audit & Governance | Audit trail, approval, traceability và quyền phê duyệt có được bảo toàn? |

Các dimension khác trong `Governance/QGP/DIMENSION_CATALOG.yaml` được áp dụng theo Profile. D01/D02 phải được xem xét đặc biệt ở các tính năng có định danh, quan hệ dữ liệu, lưu trữ hoặc vòng đời tài liệu.

Test MUST bao gồm negative/abuse, cross-user/cross-tenant, identity-collision, at-rest, state/concurrency khi dimension tương ứng áp dụng.

### 9.3. Test Case Schema — 14 trường bắt buộc

Mọi Test Case trong `Documents/Tests/` phải có đủ 14 trường:

| # | Trường | Yêu cầu |
|---:|---|---|
| 1 | `Test ID` | Mã duy nhất. |
| 2 | `Requirement ID` | REQ nguồn. |
| 3 | `ADR ID` | ADR liên quan; ghi N/A có lý do nếu không áp dụng. |
| 4 | `Feature ID` | Tính năng/hành vi được kiểm tra. |
| 5 | `Scenario Class` | Happy / Related / Edge / Conflict. |
| 6 | `Preconditions` | Trạng thái và điều kiện trước khi chạy. |
| 7 | `Input` | Input cụ thể, có thể tái lập. |
| 8 | `Target` | Module, function, file, API hoặc integration boundary thực tế. |
| 9 | `Expected` | Kết quả mong đợi có thể đo. |
| 10 | `Actual` | Kết quả thực tế từ lần chạy. |
| 11 | `Assertion` | Điều kiện so sánh Expected và Actual. |
| 12 | `Evidence` | Log, DB/storage state, output, command, exit code hoặc artifact. |
| 13 | `Test Status` | Pass / Fail / Blocked / Invalid / Not Run. |
| 14 | `Implementation File` | `<file_path>:<TestFunctionName>`. |

Dự án có thể thêm trường như `QGP Dimensions`, `Environment`, `Data Set ID`, `Run ID`, nhưng không được bỏ 14 trường nền.

### 9.4. Quy tắc Implementation File

Test Case bị `INVALID` ngay nếu:

- Thiếu Implementation File.
- File hoặc test function không tồn tại trên đĩa.
- Hàm test rỗng, stub luôn pass hoặc không thực thi logic cần kiểm tra.
- Chỉ gọi mock hời hợt mà không kích hoạt target function thực tế.
- Assertion không kiểm tra trạng thái/kết quả thực tế.
- Với hành vi yêu cầu DB/Storage state, test không có assertion định lượng kiểm tra trạng thái thực tế của DB/Storage và không có kiểm soát thay thế được phê duyệt.

Reviewer phải mở trực tiếp implementation file, xác nhận tên hàm và lần theo target.

### 9.5. Anti-Gaming

Cấm:

- Codify một giả định thiết kế sai bằng assertion.
- Sửa test để khớp implementation mà không có thay đổi SPEC được duyệt.
- Chỉ mock toàn bộ logic đang cần kiểm tra.
- Xóa/skip/xfail test để tạo kết quả xanh.
- Dùng retry để che flaky test.
- Báo Pass cho test chưa chạy hoặc thiếu evidence.
- Chỉ kiểm tra HTTP status trong khi acceptance criterion yêu cầu state DB/storage hoặc side effect.

Mỗi finding đã sửa MUST có regression test chứng minh lỗi trước khi sửa và kết quả đạt sau sửa, hoặc evidence tương đương được reviewer chấp thuận.

### 9.6. Independent Test Review

Reviewer MUST:

1. Đọc REQ, SPEC, Test Design và QGP Profile liên quan.
2. Kiểm tra danh sách Test IDs và coverage.
3. Mở Implementation File thực tế.
4. Xác định target được gọi và logic có thực sự chạy.
5. Đọc input/precondition và đánh giá khả năng tái lập.
6. Kiểm tra Expected, Actual và Assertion.
7. Kiểm tra mock boundary và side effect.
8. Chạy test trên Candidate SHA hoặc môi trường xác định.
9. Kiểm tra evidence/log/state thực tế.
10. Ghi verdict và findings.

Reviewer không được chỉ dựa vào lời tự báo cáo của tác nhân tạo test.

### 9.7. Trạng thái test

| Status | Ý nghĩa | Có tính Pass? |
|---|---|---:|
| `Pass` | Assertion đạt trên lần chạy có evidence. | Có |
| `Fail` | Actual không đạt Expected. | Không |
| `Blocked` | Không thể chạy do điều kiện/phụ thuộc. | Không |
| `Invalid` | Test không hợp lệ hoặc không test đúng target. | Không |
| `Not Run` | Chưa thực thi. | Không |
| `Skipped` | Không chạy theo cấu hình; phải giải thích. | Không |

Flaky test phải được điều tra và xử lý. Không dùng retry như biện pháp duy nhất để hợp thức hóa flaky test.

---

## 10. Candidate Commit, Verification và bằng chứng

### 10.1. Candidate Commit trước Verify

Quy trình chuẩn:

1. P19 hoàn tất implementation và kiểm tra sơ bộ.
2. Tạo Candidate Commit để cố định mã nguồn bằng Git SHA.
3. P20 review trên đúng Candidate SHA.
4. P21 ký G7 nếu đủ điều kiện.
5. P22 chạy Final QA/Verify trên đúng Candidate SHA.
6. P23 ký G8.

Nếu mã nguồn thay đổi sau Candidate SHA:

- Tạo SHA mới.
- Đánh giá phạm vi test bị ảnh hưởng.
- Chạy lại review/verify cần thiết.
- QA report và Gate Record cũ không tự động áp dụng cho SHA mới.

Candidate Commit không đồng nghĩa merge/release.

### 10.2. Bằng chứng thực thi

Bằng chứng phải tái lập được khi phù hợp, tối thiểu ghi:

- Lệnh đã chạy.
- Working directory hoặc target môi trường.
- Thời điểm chạy.
- Exit code.
- Input/test data/config liên quan.
- Log/output/metric/state quan sát được.
- Git SHA và artifact hash.
- Các giới hạn hoặc phần không thể tái lập.

Không đưa secret, password, JWT, token, private key hoặc dữ liệu nhạy cảm không cần thiết vào log/manifest.

### 10.3. Kết luận Verification

| Kết luận | Điều kiện |
|---|---|
| `Verified` | Các kiểm tra bắt buộc trong scope đã chạy và đạt trên đúng SHA. |
| `Verified with Limitations` | Phần cốt lõi đạt; giới hạn không chặn đã ghi rõ và được chấp nhận đúng thẩm quyền. |
| `Not Verified` | Thiếu evidence hoặc còn test bắt buộc chưa chạy. |
| `Failed` | Có kiểm tra bắt buộc không đạt. |
| `Blocked` | Không thể xác minh do môi trường, quyền hoặc dependency. |

Không được dùng `Verified with Limitations` để lách một yêu cầu bắt buộc, finding BLOCKER/HIGH hoặc điều kiện APR.

---

## 11. Hash, Approval và Implementation Manifest

### 11.1. Vai trò SHA256

SHA256 dùng để xác định nội dung artifact tại một thời điểm và phát hiện thay đổi byte-level.

- Nội dung file thay đổi ⇒ SHA256 thay đổi với xác suất áp đảo.
- Chỉ đổi tên file mà bytes không đổi ⇒ SHA256 không đổi.
- Copy file giữ nguyên bytes ⇒ SHA256 không đổi.
- SHA256 không xác minh ai tạo/duyệt file.
- SHA256 không thay thế Git history, APR hoặc quyền bảo vệ repository.

### 11.2. Khi nào tính hash

| Thời điểm | Hành động |
|---|---|
| Gửi artifact đi review | Tính SHA256 và ghi vào review input. |
| Ký Gate | Ghi SHA256 của artifact đã duyệt vào Gate Record/APR. |
| Agent nhận bàn giao | Tính lại hoặc kiểm tra hash được lưu để xác nhận input không đổi. |
| Trước khi triển khai | Đối chiếu hash đầu vào với APR. |
| Candidate Commit | Ghi Git SHA của mã nguồn; lưu artifact hash liên quan. |
| Final QA | Đối chiếu baseline hashes, Candidate SHA, test/evidence và report. |
| Artifact thay đổi | Tính hash mới, tạo revision và đánh giá lại approval/review phụ thuộc. |

Hash có thể được tính tự động bằng Git Hook hoặc CI; không bắt buộc chạy thủ công mỗi lần. Cơ chế tự động phải tránh ghi đè hash đã được phê duyệt bằng hash mới mà không tạo revision/approval mới.

### 11.3. Lệnh tính SHA256

Windows PowerShell:

```powershell
Get-FileHash ".\SPEC-XXX.md" -Algorithm SHA256
```

Ubuntu/WSL:

```bash
sha256sum "SPEC-XXX.md"
```

Python:

```python
from hashlib import sha256
from pathlib import Path


def file_sha256(path: str | Path) -> str:
    digest = sha256()
    with Path(path).open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
```

### 11.4. Approval Record

APR/Gate Record phải có tối thiểu:

- `approval_id`, `cycle_id`, `gate_id`.
- Artifact IDs, versions, paths, SHA256.
- QA Report ID, verdict, severity.
- Git SHA chứa artifact nếu có.
- Candidate Code SHA tại G7/G8.
- `scope.allowed`, `scope.forbidden` đối với G6.
- Approver identity, authority/role, timestamp.
- Decision, conditions, expiry/revocation nếu áp dụng.
- Rationale và risk acceptance khi có override.

Phê duyệt một hash không tự động áp dụng cho hash khác.

### 11.5. Implementation Manifest

Manifest ghi lại một lần triển khai, không thay thế REQ/SPEC/TASK/VERIFY.

Tối thiểu:

- Implementation ID và Cycle/Task IDs.
- Process Run IDs của P19/P20/P22.
- Agent/provider/model/session ID nếu có.
- Baseline artifact IDs, versions và SHA256.
- APR/Gate Record IDs và hashes.
- Candidate Git SHA và các commit liên quan.
- Danh sách file thêm/sửa/xóa.
- Test Suite/Test IDs, kết quả và evidence references.
- QA Report, VERIFY ID và trạng thái độc lập.
- Thời điểm completed/verified/approved.

---

## 12. Observability và Evaluation

### 12.1. Observability theo loại hệ thống

Observability phải được xác định trong SPEC/DESIGN. Không áp dụng máy móc cùng một bộ metric cho mọi dự án.

| Loại thành phần | Logging | Trace/Correlation | Metrics |
|---|---|---|---|
| Public API/service | Sự kiện chính, lỗi và kết quả | Bắt buộc khi request đi qua nhiều thành phần | Request count, error rate, latency |
| Background worker/pipeline | Job/step, retry, lỗi | Job/correlation ID nếu liên quan | Throughput, queue depth, duration, failures |
| Client app | Lỗi và sự kiện chẩn đoán cần thiết | Khi cần nối client-request-backend | Theo mục tiêu sản phẩm |
| Library | Error/result rõ, tránh log tràn lan | Nhận context từ caller khi có | Không mặc định |
| CLI/công cụ cục bộ | Output chẩn đoán và exit code | Không bắt buộc | Không mặc định |

### 12.2. Structured Logging

Với backend/service cần log có cấu trúc, các trường tham chiếu:

- `timestamp`
- `level`
- `event`
- `trace_id` / `correlation_id`
- `component`
- `operation`
- `duration_ms`
- `status`
- `error_code`

Đối với THEMA, AGENTS v2.1 đã quy định backend dùng `log/slog` và JSON qua `pkg/logger`; trace ID được tạo ở HTTP Middleware và truyền qua `context.Context` đến UseCase, Repository, Storage Adapter. Đây là profile cụ thể của THEMA, không phải bắt buộc phổ quát cho mọi dự án.

Cấm log secret hoặc nội dung tài liệu nhạy cảm không cần thiết.

### 12.3. Metrics

Với service cần Prometheus hoặc công cụ tương đương, cân nhắc:

- Tổng số request/operation.
- Số lỗi và tỷ lệ lỗi.
- Histogram latency.
- Storage operations.
- Queue depth/throughput nếu có.

Profile THEMA v2.1 có các metric tham chiếu: `thema_requests_total`, `thema_requests_failed_total`, `thema_request_duration_seconds`, `thema_storage_operations_total`.

### 12.4. Evaluation

Evaluation đo chất lượng tổng thể trên bộ dữ liệu/tình huống chuẩn, khác với unit/integration test.

Đối với semantic search, vector embedding và RAG:

- Duy trì Golden Dataset, ví dụ `data/eval/golden_set.jsonl`.
- Ghi version dataset, model embedding, index/config và Git SHA.
- Báo cáo Precision@K, Recall@K, MRR, NDCG@K khi phù hợp.
- Ngưỡng tham chiếu từng được THEMA v2.1 nêu: Precision@K >= 0.7; Recall@K >= 0.8; MRR >= 0.5; NDCG@K >= 0.7. Các ngưỡng này phải được xác nhận lại bằng baseline và mục tiêu nghiệp vụ trước khi coi là chuẩn bắt buộc cho một lần phát hành.

Không áp dụng các metric retrieval/ranking cho loại hệ thống không có bài toán retrieval/ranking. Dự án phải chọn metric phù hợp với đầu ra thực tế.

---

## 13. AGENTS.md — Project Operating Policy

### 13.1. Vai trò

`AGENTS.md` là entry point cho agent, nêu:

- Phiên bản Guide được áp dụng.
- Process/Gate hiện hành.
- Quyền hạn và giới hạn.
- Thứ tự đọc tài liệu.
- Stop Conditions.
- Quy tắc cập nhật PROJECT_STATE/HANDOFF.
- Liên kết đến Process Standards, QGP và artifact hiện hành.

AGENTS.md không thay thế Process Standard, APR, QA Report hoặc source documents.

### 13.2. Nội dung tối thiểu

AGENTS.md của dự án MUST quy định:

- Mandatory SDD và process flow đang áp dụng.
- Không triển khai nếu thiếu G6/APR hợp lệ.
- Không tự mở rộng scope, không tự phê duyệt và không sửa baseline tại chỗ.
- Mỗi process run có một executor; process review phải độc lập.
- Chỉ một process active trong một SDD Cycle.
- Mỗi process phải tuân thủ PROCESS_STANDARD.
- Test theo 4 Scenario Classes và QGP Dimensions áp dụng.
- Test Case phải có 14 trường, Implementation File và evidence.
- Candidate Commit trước verify; reviewer chạy đúng SHA.
- OCAP/FEEDBACK/INCIDENT và quyền gỡ.
- Cập nhật PROJECT_STATE/HANDOFF khi bắt đầu, hoàn tất hoặc bàn giao process.
- Lớp enforcement thực tế của repository/CI/approval.

### 13.3. Mẫu AGENTS.md rút gọn

```markdown
# AGENTS.md — Project Operating Policy

## Governance
- Follow Spec-Driven Development Guide v3.
- Follow the project's Process Standards and QGP Profile.
- AGENTS.md is policy, not a security boundary.

## Process Control
- Only one process may be active in the current SDD Cycle.
- One designated agent executes one Process Run.
- Review must be performed by an independent agent with read-only access.
- Update PROJECT_STATE when a process starts and ends.
- Update HANDOFF before transferring to the next process/agent.

## Approval and Scope
- Do not start implementation before G6 and a valid APR.
- Implement only `scope.allowed`; never perform `scope.forbidden` actions.
- Do not self-approve or modify approved baselines in place.

## Quality
- Apply Happy, Related, Edge and Conflict scenarios.
- Apply QGP dimensions required by the project Profile.
- Every Test Case must contain the 14 required fields, including Implementation File.
- Candidate Commit is required before independent verification.

## Stop Conditions
- Missing or mismatched approval/hash.
- Unresolved conflict between source artifacts.
- Scope exceeds APR.
- Invalid test target/assertion/evidence.
- Required test cannot run on the required environment.
- OCAP or FEEDBACK is blocked.
- No independent reviewer or no authorized human approver.
```

### 13.4. Thứ tự nạp context đầu phiên

Agent MUST nạp theo thứ tự:

1. `AGENTS.md`.
2. `PROJECT_STATE.yaml`.
3. `HANDOFF.md` mới nhất.
4. OCAP/FEEDBACK đang active nếu có.
5. APR/Gate Record liên quan.
6. `PROCESS_STANDARD.md` của process được giao.
7. Input artifacts đúng ID/version/hash.
8. QGP Core + Profile + Domain Pack áp dụng.
9. Bằng chứng/test/report liên quan trực tiếp.

Không nạp lịch sử chat thừa thay cho tài liệu nguồn. Nếu PROJECT_STATE/HANDOFF mâu thuẫn với artifact hoặc APR, dừng và yêu cầu xác minh.

---

## 14. PROJECT_STATE.yaml — trạng thái duy nhất

### 14.1. Mục đích

PROJECT_STATE phản ánh trạng thái hiện tại của dự án/SDD Cycle, không phải lịch sử đầy đủ. Lịch sử chi tiết được lưu trong Process Run, QA Report, APR, OCAP, FEEDBACK, INCIDENT và Manifest.

### 14.2. Trường bắt buộc

- Project/Cycle ID.
- Guide version và QGP Profile.
- Process hiện tại, trạng thái, executor, run ID.
- Process tiếp theo.
- Gate gần nhất và quyết định.
- Artifact references và hashes cần thiết.
- APR hiện hành.
- OCAP state.
- FEEDBACK state.
- Candidate SHA / Verified SHA nếu có.
- QA Report/VERIFY cuối.
- Timestamp cập nhật.

### 14.3. Mẫu PROJECT_STATE.yaml

```yaml
project:
  id: THEMA
  name: THEMA Vault
  guide_version: "3.0.0"
  qgp_profile: "Governance/QGP/PROFILE.yaml"

cycle:
  id: SDD-2026-001
  status: in_progress
  current_process: P19-IMPLEMENT
  current_run_id: RUN-SDD-2026-001-P19-001
  current_executor: agent-implementation-01
  process_status: in_progress
  next_process: P20-IMPLEMENT-REVIEW
  started_at: "2026-12-02T09:00:00+07:00"

last_gate:
  id: G6
  status: approved
  record: "Documents/Approvals/APR-2026-001.yaml"
  qa_report: "QA/Reports/QA-G6-001.md"

last_qa_report: "QA/Reports/QA-G6-001.md"
last_qa_verdict: PASS

approval:
  status: approved
  apr_id: APR-2026-001
  scope_hash: "sha256:..."

ocap:
  status: clear
  active_id: null

feedback:
  status: clear
  active_id: null

implementation:
  candidate_git_sha: null
  verified_git_sha: null
  implementation_manifest: null
  verify_report: null

updated_at: "2026-12-02T09:00:00+07:00"
```

### 14.4. Quy tắc cập nhật

- Chỉ một file PROJECT_STATE duy nhất làm trạng thái chuẩn của dự án theo quy ước RFC.
- Mỗi process cập nhật khi bắt đầu và hoàn thành/bị block.
- Không ghi `verified_git_sha` trước khi Final QA đạt.
- Lưu `last_qa_report` và `last_qa_verdict` để định vị QA gần nhất; không thay thế lịch sử QA trong report riêng.
- Không ghi `approved` khi chỉ có QA PASS mà chưa có Human Gate signature.
- Không tự xóa OCAP/FEEDBACK.
- Không lưu toàn bộ lịch sử vào state; dùng ID tham chiếu.
- Thời điểm phải có timezone khi cần đối chiếu.

---

## 15. HANDOFF.md — bàn giao process

### 15.1. Mục tiêu

HANDOFF là hợp đồng chuyển giao giữa Process Executor hiện tại và Process Executor tiếp theo. Nó không phải bản tóm tắt hội thoại.

### 15.2. Nội dung tối thiểu

- Cycle ID, Process vừa xong và Process kế tiếp.
- Process Run ID, executor và reviewer.
- Input/output artifact ID/version/path/hash.
- Review verdict và QA Report ID.
- Gate Record/APR nếu có.
- Parameter nào đạt/không đạt.
- Findings đã đóng/chưa đóng.
- OCAP/FEEDBACK/INCIDENT đang active.
- Điều được phép và bị cấm ở process tiếp theo.
- Hành động đầu tiên cần thực hiện.

### 15.3. Mẫu HANDOFF.md

```markdown
# HANDOFF

## 1. Cycle and Process
- Cycle ID: SDD-YYYY-NNN
- Completed Process: Pxx-...
- Process Run ID: RUN-...
- Next Process: Pxx-...
- Status: review_passed / gate_approved / blocked

## 2. Executors and Review
- Executor: <agent-id/session-id>
- Reviewer: <independent-agent-id/session-id>
- QA Report: <QA-ID>
- Verdict / Severity: <verdict> / <severity>

## 3. Input Baseline
- <artifact-id>: <version>, <sha256>

## 4. Outputs
- <artifact-id>: <version>, <path>, <sha256>

## 5. Gate / Approval
- Gate: <Gx>
- Gate Record / APR: <id or N/A>
- Decision: <decision>

## 6. Completed and Evidence
- <completed item + evidence reference>

## 7. Findings and Limitations
- Open findings: <list or None>
- Blockers: <list or None>
- Unverified items: <list or None>

## 8. OCAP / FEEDBACK
- OCAP: <clear or ID/status>
- FEEDBACK: <clear or ID/status>

## 9. Restrictions for Next Process
- Must do: <...>
- Must not do: <...>
- Must not exceed: <...>

## 10. Next Allowed Action
- <one clearly defined action>
```

---

## 16. Incident và Bug Fix Policy

### 16.1. Định nghĩa

INCIDENT áp dụng khi chu kỳ SDD trước đã kết thúc G8 nhưng sau đó phát hiện lỗi vận hành, lỗi sản phẩm, sự cố bảo mật, mất dữ liệu hoặc hành vi không đạt kỳ vọng.

INCIDENT tạo một hồ sơ mới và, khi cần thay đổi phần mềm, phải mở REQ mới để chạy chu kỳ SDD mới. Không chỉnh sửa ngược hồ sơ/approval của chu kỳ đã kết thúc để che lấp lịch sử.

### 16.2. Luồng xử lý

1. Ghi `INC-YYYY-NNN` và mức độ ảnh hưởng.
2. Bảo toàn log/evidence và thời điểm phát hiện.
3. Đánh giá tác động tới người dùng, dữ liệu, bảo mật và vận hành.
4. Thực hiện containment/mitigation theo quyền được cấp.
5. Tạo REQ mới cho thay đổi phần mềm cần triển khai.
6. Chạy chu kỳ SDD mới; link Incident ID với REQ mới.
7. Verify và G8 theo quy trình.
8. Cập nhật Incident Report và hậu kiểm.

Hotfix chỉ được phép nếu tổ chức đã định nghĩa quy trình khẩn cấp và có người phê duyệt. Khẩn cấp không có nghĩa bỏ truy nguyên, evidence hoặc xác minh.

### 16.3. Mẫu Incident

```markdown
# INC-YYYY-NNN — Incident Report

## Summary
- Incident ID:
- Detected at:
- Reporter:
- Severity:
- Status:
- Related completed cycle:

## Impact
- Affected users/components/data:
- Business/technical impact:
- Time window:

## Evidence and Reproduction
- Symptoms:
- Reproduction:
- Logs/trace IDs:
- Expected / Actual:

## Cause Analysis
- Confirmed cause:
- Suspected causes:
- Unknowns:

## Mitigation
- Immediate containment:
- Authorized by:
- Residual risk:

## New SDD Cycle
- New REQ ID:
- New Cycle ID:
- Related ADR/SFMECA/SPEC/TASK:

## Verification and Closure
- Candidate SHA:
- Test IDs:
- VERIFY ID:
- QA/G8 Record:
- Closure approval:
```

---

## 17. Definition of Done và điều kiện đóng chu kỳ

Một chu kỳ chỉ được coi là hoàn tất khi:

- [ ] 23 process đã hoàn thành theo phạm vi áp dụng hoặc ngoại lệ được Human duyệt.
- [ ] Tất cả 8 Gate bắt buộc đã có QA độc lập và Human signature.
- [ ] Không có OCAP/FEEDBACK đang active.
- [ ] APR khớp đúng input artifact versions/hashes.
- [ ] Test Design đã được duyệt tại G5.
- [ ] Implementation nằm trong scope G6/APR.
- [ ] Candidate SHA đã cố định và Implementation Review đạt.
- [ ] Final QA đã chạy trên đúng Candidate SHA.
- [ ] 4 Scenario Classes và QGP Dimensions áp dụng đã được cover hoặc có ngoại lệ có lý do.
- [ ] Mọi Test Case có đủ 14 trường, bao gồm Implementation File.
- [ ] Không còn finding BLOCKER/HIGH chưa giải quyết hoặc override hợp lệ.
- [ ] VERIFY và QA Report có evidence tái lập, limitations được công bố.
- [ ] Implementation Manifest ghi đầy đủ input/output/approval/test/SHA.
- [ ] Gate G8 đã được Human có thẩm quyền ký.
- [ ] PROJECT_STATE và HANDOFF được cập nhật.
- [ ] Merge/release chỉ thực hiện theo quyền đã được phê duyệt.

Sau G8, chu kỳ chuyển `completed`; Observe/Evaluate tiếp tục theo yêu cầu vận hành. Nếu có vấn đề mới trước khi chu kỳ đóng G8, dùng FEEDBACK; sau G8, dùng INCIDENT.

---

## 18. Stop Conditions — điều kiện dừng bắt buộc

Agent MUST dừng phần việc bị ảnh hưởng và báo cáo khi:

1. Không có APR hợp lệ hoặc APR không khớp baseline/version/hash.
2. Process Standard hoặc input bắt buộc bị thiếu/không rõ.
3. Có xung đột giữa REQ/ADR/SFMECA/SPEC/DESIGN/Test Design chưa được giải quyết.
4. Scope được yêu cầu vượt `scope.allowed` hoặc chạm `scope.forbidden`.
5. Baseline đã duyệt bị thay đổi tại chỗ.
6. Không có reviewer độc lập hoặc reviewer trùng executor.
7. Không thể chạy test trên môi trường bắt buộc (ví dụ THEMA `thema_test`, S3 bucket) và không có kiểm soát thay thế được duyệt.
8. Test vi phạm Implementation File, target sai, stub luôn pass hoặc assertion giả.
9. Evidence không tái lập hoặc không khớp Candidate SHA.
10. Thiếu/không rõ business identity, dùng thuộc tính mutable làm identity hoặc unique key có thể collision.
11. Data protection chỉ có read/export nhưng thiếu at-rest/backup/retention khi các yêu cầu đó áp dụng.
12. Control như trigger/RLS cản remediation hoặc migration hợp lệ mà chưa có quyết định xử lý.
13. Scope G6 thiếu file contract/generated/mock/migration bắt buộc.
14. Phát hiện rủi ro mất dữ liệu, lộ secret, vượt quyền, phá audit hoặc thay đổi ngoài APR.
15. OCAP hoặc FEEDBACK ở trạng thái blocked.
16. QA kết luận BLOCKED hoặc có finding BLOCKER/HIGH chưa được giải quyết/override.
17. Agent không xác định được process hiện tại, approver hoặc trạng thái nguồn đáng tin cậy.

Đối với THEMA, các điều kiện D01/D02 phải được xem xét đặc biệt: thiếu/không rõ business identity; sử dụng thuộc tính mutable làm định danh; unique key có khả năng collision giữa loại đối tượng; bảo vệ dữ liệu chỉ ở read/export mà thiếu at-rest/backup/retention; hoặc control như trigger/RLS cản remediation. Các điều kiện này phải được xử lý tại G1/G2 hoặc đúng process nguồn trước khi đi tiếp.

Không được tiếp tục với giả định "tạm làm rồi bổ sung tài liệu sau" nếu điều kiện dừng đã xảy ra.

---

## 19. Cấu trúc thư mục dự án khuyến nghị

```text
project/
├── AGENTS.md
├── PROJECT_STATE.yaml
├── HANDOFF.md
├── Process/
│   ├── P01-REQ/PROCESS_STANDARD.md
│   ├── P02-REQ-REVIEW/PROCESS_STANDARD.md
│   ├── P03-G1/PROCESS_STANDARD.md
│   ├── ...
│   └── P23-G8/PROCESS_STANDARD.md
├── Governance/
│   └── QGP/
│       ├── CORE/
│       ├── PROFILE.yaml
│       ├── DIMENSION_CATALOG.yaml
│       └── DOMAIN_PACK/
├── Documents/
│   ├── Requirements/REQ-*.md
│   ├── ADR/ADR-*.md
│   ├── Risk/SFMECA-*.md
│   ├── Specifications/SPEC-*.md
│   ├── Designs/DESIGN-*.md
│   ├── TestDesign/UT-DESIGN-*.md
│   ├── TestDesign/IT-DESIGN-*.md
│   ├── Tests/TEST_SPEC_*.yaml
│   ├── Approvals/APR-*.yaml
│   ├── QA/README.md
│   ├── QA/Reports/QA-*.md
│   ├── Tasks/TASK-*.md
│   ├── Implementations/IMP-*.yaml
│   ├── Verification/VERIFY-*.md
│   ├── QA/Reports/QA-*.md
│   ├── OCAP/OCAP-*.md
│   ├── Feedback/FBK-*.md
│   ├── Incidents/INC-*.md
│   └── Eval/Reports/EVAL-*.md
├── data/
│   └── eval/
│       └── golden_set.jsonl
├── src/
└── tests/
```

Đây là cấu trúc tham chiếu. Không tạo thư mục rỗng chỉ để làm đẹp cây thư mục. Dự án có thể đổi tên đường dẫn nhưng phải giữ nguyên định danh và khả năng truy nguyên.

---

## 20. Checklist vận hành theo giai đoạn

### 20.1. Khởi tạo chu kỳ

- [ ] Có Cycle ID và mô tả scope.
- [ ] Đã chọn Guide version và QGP Profile.
- [ ] Có PROJECT_STATE và HANDOFF hiện hành.
- [ ] Process Standard cần thiết đã tồn tại.
- [ ] Không có OCAP/FEEDBACK block chưa được gỡ.

### 20.2. Trước mỗi process

- [ ] Process trước đã completed và Gate trước đã approved.
- [ ] Đúng Process Standard.
- [ ] Input IDs/versions/hashes hợp lệ.
- [ ] Có một executor được định danh.
- [ ] Chỉ một process active.
- [ ] Parameter và Stop Conditions đã được hiểu.

### 20.3. Cuối mỗi process

- [ ] Output artifact đã lưu và định danh.
- [ ] Parameter Actual/Evidence đã ghi.
- [ ] SHA256 được tính.
- [ ] Process state đã cập nhật.
- [ ] HANDOFF đã cập nhật.
- [ ] Review độc lập đã hoàn tất hoặc được đặt trạng thái pending rõ.

### 20.4. Trước mỗi Gate

- [ ] QA Report do reviewer độc lập tạo.
- [ ] Verdict/severity và findings rõ.
- [ ] Artifact ID/version/hash khớp.
- [ ] QA không phải approver và không phải executor.
- [ ] Human approver đúng thẩm quyền.
- [ ] Gate Record ghi decision, điều kiện và risk acceptance.

### 20.5. Trước G8

- [ ] Candidate SHA đúng.
- [ ] Test chạy trên đúng SHA.
- [ ] P20 review đạt.
- [ ] P22 Final QA/VERIFY đạt.
- [ ] Manifest đủ thông tin.
- [ ] Không có OCAP/FEEDBACK active.
- [ ] Không có finding chặn chưa xử lý.

---

## 21. Anti-patterns

| Anti-pattern | Rủi ro | Cách kiểm soát |
|---|---|---|
| Tạo đủ file rồi coi như hoàn thành process | Đánh đồng tài liệu với chất lượng thực | Dùng Process Standard, review và Gate. |
| Process sau chỉ xác nhận process trước | Thiên kiến xác nhận và lỗi dây chuyền | Independent Review và quyền challenge. |
| Một agent viết và tự review | Không có độc lập | Tách Process Executor và Reviewer. |
| Nhiều agent cùng sửa một process | Xung đột trách nhiệm và file | Một executor/process run. |
| Chạy nhiều process song song trong cùng cycle | Mất thứ tự và state | Một process active; ngoại lệ phải được duyệt. |
| Gate chỉ là dòng trạng thái trong file | Không có phê duyệt thật | Human Gate Record + enforcement. |
| G2 được hiểu là cho phép code | Bỏ qua SFMECA/G6 | Chỉ APR tại G6 mới cấp quyền implementation. |
| SPEC chỉ nói điều cần làm | Không giới hạn hành vi sai | Bổ sung Must Not Do/Violate/Exceed. |
| Test có tên đúng nhưng target sai | Tạo cảm giác an toàn giả | Review file/hàm/test logic trực tiếp. |
| Mock toàn bộ thành phần cần kiểm chứng | Test không chạm hệ thống thực | Xác định rõ mock boundary trong Test Design. |
| Chỉ kiểm tra HTTP 200 | Bỏ sót side effect/data state | Assert DB/Storage/audit/permission khi yêu cầu. |
| Hash mới ghi đè hash đã duyệt | Mất khả năng phát hiện sửa đổi | Giữ approval hash bất biến, tạo revision mới. |
| QA report không gắn hash/SHA | Không biết chính xác artifact đã review | Gate signature tham chiếu hash và SHA. |
| Dùng AGENTS.md như security boundary | Không ngăn được hành động trái phép | CI, branch protection, quyền truy cập. |
| Dùng FEEDBACK thay INCIDENT sau G8 | Làm sai lịch sử chu kỳ | Phân biệt theo thời điểm G8. |
| Dùng OCAP cho mọi lỗi dự án | Trộn process-local với project-wide | OCAP process-local; FEEDBACK project-cycle; INCIDENT hậu chu kỳ. |
| Tiếp tục làm khi thiếu môi trường test | Kết luận không có căn cứ | Blocked/Not Verified và yêu cầu điều kiện. |

---

# Phụ lục A — Mẫu PROCESS_STANDARD.md

```markdown
# PROCESS_STANDARD — Pxx-<PROCESS-NAME>

## 1. Control
- Process ID:
- Standard Version:
- Owner:
- Applicable SDD Guide Version:
- Risk Tier / Domain:
- Approved By:

## 2. Purpose
- Process objective:
- Expected outcome:

## 3. Preconditions and Inputs
- Required previous process status:
- Required Gate:
- Input artifact IDs/versions:
- Required hashes:
- Required environment/permissions:

## 4. Scope
- In scope:
- Out of scope:
- Allowed actions:
- Forbidden actions:

## 5. Parameters
### P1 — Must Achieve
| Parameter ID | Rule | Measurement / Acceptance | Evidence | Severity |
|---|---|---|---|---|

### P2 — Must Not Do
| Parameter ID | Forbidden action | Detection method | Evidence | Severity |
|---|---|---|---|---|

### P3 — Must Not Violate
| Parameter ID | Invariant | Verification method | Evidence | Severity |
|---|---|---|---|---|

### P4 — Must Not Exceed
| Parameter ID | Limit + unit | Measurement method | Evidence | Severity |
|---|---|---|---|---|

## 6. Required Activities
1.
2.
3.

## 7. Required Outputs
- Artifact IDs/types:
- Required sections/fields:
- Required hash:

## 8. Acceptance Criteria
- [ ]

## 9. Review Requirements
- Independent reviewer:
- Read-only requirement:
- Review checklist:
- Required QA verdict/severity:

## 10. OCAP
- Violation counter key:
- Third-violation action:
- Immediate-block conditions:
- Human clearance authority:

## 11. Stop Conditions
- 

## 12. Handoff
- Next Process ID:
- Required input for next process:
- Restrictions:
```

---

# Phụ lục B — Mẫu Process Review Report

```markdown
# REVIEW-<ARTIFACT-ID> — Independent Process Review

## 1. Review Control
- Review ID:
- Cycle ID:
- Process ID / Run ID:
- Artifact ID / Version:
- Artifact SHA256:
- Reviewer ID / Session:
- Executor ID / Session:
- Review mode: read-only

## 2. Review Basis
- Process Standard version:
- Source artifacts:
- Acceptance criteria:
- QGP Profile / Dimensions:

## 3. Parameter Review
| Parameter ID | Expected | Actual | Evidence | Status |
|---|---|---|---|---|

## 4. Findings
| Finding ID | Severity | Location | Description | Evidence | Required Action |
|---|---|---|---|---|---|

## 5. QA Verdict
- Verdict: PASS / PASS_WITH_CONDITIONS / BLOCKED
- Highest Severity:
- Rationale:
- Conditions / Owners / Due dates:

## 6. Recommendation
- Ready for Gate: Yes / No
- FEEDBACK required: Yes / No
- Unverified limitations:
```

---

# Phụ lục C — Mẫu Gate Record / APR

```yaml
approval_id: APR-YYYY-NNN
cycle_id: SDD-YYYY-NNN
gate_id: G6
process_id: P18-G6
status: approved

approved_scope:
  allowed:
    - "TASK-XXX-001"
  forbidden:
    - "No public API changes"
    - "No schema migration outside the approved design"

artifacts:
  - id: REQ-XXX-001
    version: 1
    sha256: "..."
  - id: SPEC-XXX-001
    version: 2
    sha256: "..."
  - id: DESIGN-XXX-001
    version: 1
    sha256: "..."

qa:
  report_id: QA-G6-001
  verdict: PASS
  severity: LOW
  reviewer_id: independent-reviewer-02

source_control:
  documentation_git_sha: "..."
  candidate_code_git_sha: null

approval:
  approver_id: human-architect-01
  authority: authorized_approver
  decision: approved
  approved_at: "2026-12-02T10:00:00+07:00"
  conditions: []
  rationale: ""
```

---

# Phụ lục D — Mẫu OCAP Record

```markdown
# OCAP-YYYY-NNN — Process Out-of-Control Record

## 1. Control
- OCAP ID:
- Cycle ID:
- Process ID / Run ID:
- Parameter ID:
- Status: blocked / under_review / cleared

## 2. Violation Events
| Event ID | Time | Description | Evidence | Count |
|---|---|---|---|---:|

## 3. Impact
- Affected output:
- Risk/severity:
- Why the process is out of control:

## 4. Immediate Action
- Process stopped at:
- PROJECT_STATE updated:
- HANDOFF updated:
- User/Human notified:

## 5. Corrective Action
- Root cause:
- Corrective action:
- Verification evidence:

## 6. Human Decision
- Decision: continue / rerun / revise standard / terminate
- Approved by:
- Decision time:
- Rationale and risk acceptance:
- Counter reset authorization:
```

---

# Phụ lục E — Mẫu FEEDBACK Record

```markdown
# FBK-YYYY-NNN — SDD Cycle Feedback

## 1. Control
- Feedback ID:
- Cycle ID:
- Status: blocked / investigating / rework / re-review / closed
- Detected at Process ID / Run ID:

## 2. Finding
- Description:
- Evidence:
- Severity:
- Why current downstream output is unreliable:

## 3. Impacted Process Chain
- Origin process:
- Process(es) to revisit:
- Downstream artifacts affected:
- Gate(s) to revoke/re-run:

## 4. Rework Plan
| Order | Process ID | Required action | New Run ID | Reviewer | Gate |
|---:|---|---|---|---|---|

## 5. Approval
- Human decision:
- Approved by:
- Decision time:
- Conditions:

## 6. Closure
- All impacted processes reviewed: Yes / No
- Gate records renewed: Yes / No
- Artifact hashes reconciled: Yes / No
- PROJECT_STATE unblocked by:
- Closure evidence:
```

---

# Phụ lục F — Mẫu Test Case

```yaml
test_id: IT-XXX-001
requirement_id: REQ-XXX-001
adr_id: ADR-XXX-001
feature_id: FEAT-XXX-001
scenario_class: Conflict
preconditions:
  - "User A owns document D1"
  - "User B belongs to another tenant"
input:
  actor: user_b
  resource_id: D1
target:
  module: internal/document
  function: GetDocument
  file: internal/document/service.go
expected:
  status: forbidden
  database_state: unchanged
actual: null
assertion:
  - "response.status == 403"
  - "document access state remains unchanged"
evidence: []
test_status: NotRun
implementation_file: "internal/document/service_test.go:TestGetDocument_CrossTenantDenied"
qgp_dimensions:
  - D01
  - D04
```

`actual`, `evidence` và `test_status` phải được cập nhật từ lần chạy thực tế; không điền trước kết quả giả định.

---

# Phụ lục G — Mẫu Implementation Manifest

```yaml
implementation_id: IMP-YYYY-NNN
cycle_id: SDD-YYYY-NNN
task_id: TASK-XXX-001
status: completed

process_runs:
  implementation: RUN-SDD-YYYY-NNN-P19-001
  implementation_review: RUN-SDD-YYYY-NNN-P20-001
  final_qa: RUN-SDD-YYYY-NNN-P22-001

agent:
  provider: ""
  model: ""
  session_id: ""

inputs:
  - id: SPEC-XXX-001
    version: 2
    sha256: "..."
  - id: ADR-XXX-001
    version: 1
    sha256: "..."
  - id: APR-YYYY-NNN
    sha256: "..."

outputs:
  candidate_git_sha: "..."
  modified_files:
    - path: src/example.go
      change: modified
    - path: src/example_test.go
      change: added

tests:
  test_design_id: UT-DESIGN-XXX-001
  executed:
    - test_id: UT-XXX-001
      status: Pass
      evidence: "Documents/Tests/Evidence/UT-XXX-001.log"

verification:
  implementation_review_id: REVIEW-IMP-XXX-001
  qa_report_id: QA-G8-001
  verify_report_id: VERIFY-XXX-001
  candidate_sha_verified: "..."

approval:
  apr_id: APR-YYYY-NNN
  g7_record: GATE-YYYY-NNN-G7
  g8_record: GATE-YYYY-NNN-G8
```

---

# Phụ lục H — Mapping artifact và traceability

Chuỗi truy nguyên tối thiểu:

```text
SDD Cycle
  └── REQ
      └── REQ Review
          └── G1 Record
              └── ADR
                  └── ADR Review
                      └── G2 Record
                          └── SFMECA
                              └── SFMECA Review
                                  └── G3 Record / ADR Ratification
                                      └── SPEC Baseline
                                          └── SPEC Review
                                              └── G4 Record
                                                  └── UT/IT Test Design
                                                      └── Test Design Review
                                                          └── G5 Record
                                                              └── TASK Design
                                                                  └── Task Review
                                                                      └── G6 APR
                                                                          └── Implementation
                                                                              └── Candidate Git SHA
                                                                                  └── Implementation Review
                                                                                      └── G7 Record
                                                                                          └── Final QA / VERIFY / Manifest
                                                                                              └── G8 Record
```

Từ bất kỳ Test ID, file mã nguồn hoặc commit nào cũng phải truy ngược được TASK, APR, SPEC/ADR baseline và QA/VERIFY tương ứng. Nếu traceability đứt đoạn, task chưa đủ điều kiện đóng.

---

## 22. Quy tắc nâng cấp dự án từ SDD v2.1 lên v3

### 22.1. Không di trú bằng cách đổi số Gate đơn thuần

Dự án đang dùng SDD v2.1 không được chỉ đổi tên G1–G5 thành G1–G8. Phải ánh xạ lại artifact, approval, process ownership và trạng thái hiện tại.

### 22.2. Migration checklist

- [ ] Chọn thời điểm bắt đầu áp dụng v3 cho chu kỳ mới.
- [ ] Giữ nguyên artifact và Gate Record cũ; không viết lại lịch sử.
- [ ] Map REQ hiện có sang P01/G1 tương ứng nếu còn phù hợp.
- [ ] Map ADR hiện có sang P04/P05/G2.
- [ ] Tạo/đánh giá lại SFMECA để hoàn thành P07/P08/G3.
- [ ] Xác nhận SPEC baseline và mapping sang P10–P12/G4.
- [ ] Tạo UT/IT Test Design và review để đạt P13–P15/G5.
- [ ] Tạo Task Design/Review và APR mới tại G6 nếu chưa có APR đáp ứng yêu cầu v3.
- [ ] Xác định trạng thái implementation/review/Candidate SHA cho P19–P21/G7.
- [ ] Chạy Final QA trên đúng SHA và ký G8.
- [ ] Tạo Process Standards cho 23 process.
- [ ] Bổ sung PROCESS state, OCAP và FEEDBACK vào PROJECT_STATE.
- [ ] Bổ sung QGP Profile/Domain Pack và QA index.
- [ ] Cập nhật AGENTS.md và thứ tự nạp context.
- [ ] Cấu hình enforcement tương ứng trong repository/CI.

### 22.3. Chu kỳ đang chạy khi chuyển phiên bản

Nếu chu kỳ đang chạy giữa chừng:

- Human Architect phải quyết định tiếp tục theo v2.1 hay chuyển sang v3.
- Không áp dụng nửa v2.1/nửa v3 mà không có migration record.
- Nếu chuyển sang v3, phải xác định lại Gate tương ứng, process đã hoàn thành, review còn hiệu lực và artifact hash.
- Không tự động coi review/approval v2.1 là review/approval v3 nếu tiêu chí process mới chưa được đáp ứng.

---

## 23. Những quyết định thiết kế của SDD v3 và các điểm cần quản trị

### 23.1. Tách G2 và G3

RFC đặt ADR approval trước SFMECA. AGENTS v2.1 yêu cầu rủi ro được đánh giá trước khi ADR/SPEC baseline có hiệu lực. SDD v3 xử lý bằng cách:

- G2 chấp nhận phương án kiến trúc về mặt định hướng, có điều kiện.
- G3 chấp nhận SFMECA và ratify ADR thành baseline kiến trúc.
- Không được triển khai dựa trên G2.

### 23.2. Tách G7 và G8

G7 chốt Candidate Implementation sau Independent Review; G8 chốt Final QA và release. Việc này làm rõ ba câu hỏi khác nhau:

1. Mã nguồn có nằm trong scope và đủ cấu trúc để kiểm tra không?
2. Candidate SHA đã được review độc lập chưa?
3. Final QA có đủ bằng chứng để cho phép hoàn tất/merge/release không?

### 23.3. QA độc lập nhưng Human ký Gate

Reviewer/QA có quyền challenge và veto theo quy trình. Tuy nhiên QA không thay thế người chịu trách nhiệm quản trị. Human ký Gate, ghi risk acceptance và chịu trách nhiệm với quyết định override.

### 23.4. Process tuần tự là lựa chọn quản trị có chi phí

Một process active và một executor duy nhất giúp trách nhiệm rõ, giảm xung đột và dễ truy nguyên, nhưng làm giảm mức song song. Khi dự án mở rộng, có thể cần nhiều SDD Cycle độc lập. Việc này phải được thiết kế ở cấp điều phối, không phá vỡ nguyên tắc một process active trong cùng một cycle.

### 23.5. OCAP threshold không thay thế Stop Conditions

Ngưỡng lần thứ ba là trigger cho vi phạm parameter lặp lại. Các sự kiện nghiêm trọng phải block ngay, không chờ vi phạm lần ba.

### 23.6. Process Standard phải có khả năng kiểm chứng

Nếu một parameter không có cách đo, bằng chứng hoặc reviewer có thể xác nhận, nó chỉ là câu khẩu hiệu. Parameter định tính phải có rubric và mô tả mức đạt/không đạt; parameter định lượng phải có đơn vị/ngưỡng/cách đo.

---

## 24. Tuyên bố vận hành

SDD v3 không coi số lượng tài liệu, số lượng Gate hay số lượng test là bằng chứng chất lượng tự thân.

Chất lượng của chu kỳ được xác định bởi:

- Process có mục tiêu và giới hạn rõ.
- Đầu ra đáp ứng Process Standard.
- Reviewer độc lập có khả năng challenge.
- Gate được người có thẩm quyền ký trên artifact đúng hash.
- Implementation nằm trong scope.
- Test kiểm tra đúng target bằng assertion có ý nghĩa.
- Verification được thực hiện trên đúng Candidate SHA.
- Bằng chứng tái lập và traceability xuyên suốt.
- Feedback được đưa ngược về đúng process nguồn khi phát hiện lỗi.

**Không có process review độc lập thì process chưa hoàn tất. Không có Human Gate approval thì chưa được chuyển Gate. Không có bằng chứng thì không được tuyên bố Verified.**
