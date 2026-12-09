---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209000001"
name: "Spec-Driven Development Guide v2"
skos:prefLabel: "Spec-Driven Development Guide v2"
skos:definition: "Spec-Driven Development Guide v2 - tài liệu về quy trình phát triển phần mềm dựa trên speficiations}"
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


> [!warning] Phiên bản 2 — đã được thay thế
> Bản này là quy chuẩn lấy **tài liệu làm trung tâm** (REQ → ADR → SFMECA → SPEC → Implement → Test → Verify, có gate phê duyệt). Nó đã được thay thế bởi **[[Spec-Driven Development Guide v3]]**, bản chuyển trọng tâm sang **process có kiểm soát + review độc lập + bằng chứng truy nguyên**. Giữ file để đối chiếu sự tiến hóa của quy trình; **không cập nhật thêm**.

# Spec-Driven Development Guide

> **Tài liệu quy chuẩn làm việc cho developer và AI agent.**  
> Phiên bản hướng dẫn: 1.0  
> Phạm vi: phát triển phần mềm có con người, AI agent hoặc nhiều agent cùng tham gia.

## Mục lục

- [1. Mục đích và phạm vi](#1-mục-đích-và-phạm-vi)
- [2. Nguyên tắc cốt lõi](#2-nguyên-tắc-cốt-lõi)
- [3. Vai trò, quyền hạn và cơ chế phê duyệt](#3-vai-trò-quyền-hạn-và-cơ-chế-phê-duyệt)
- [4. Vòng đời Spec-Driven Development](#4-vòng-đời-spec-driven-development)
- [5. Hệ thống tài liệu và định danh](#5-hệ-thống-tài-liệu-và-định-danh)
- [6. Quy định cho từng loại tài liệu](#6-quy-định-cho-từng-loại-tài-liệu)
- [7. Kiểm thử và Independent Review](#7-kiểm-thử-và-independent-review)
- [8. Implementation Manifest và truy nguyên](#8-implementation-manifest-và-truy-nguyên)
- [9. Verification và bằng chứng](#9-verification-và-bằng-chứng)
- [10. Observability Specification](#10-observability-specification)
- [11. Evaluation Specification](#11-evaluation-specification)
- [12. AGENTS.md — chính sách làm việc](#12-agentsmd--chính-sách-làm-việc)
- [13. HANDOFF.md — bàn giao phiên](#13-handoffmd--bàn-giao-phiên)
- [14. PROJECT_STATE.yaml — trạng thái dự án](#14-project_stateyaml--trạng-thái-dự-án)
- [15. Incident và Bug Fix Policy](#15-incident-và-bug-fix-policy)
- [16. Quản lý phiên và ngữ cảnh](#16-quản-lý-phiên-và-ngữ-cảnh)
- [17. Definition of Done](#17-definition-of-done)
- [18. Cấu trúc thư mục khuyến nghị](#18-cấu-trúc-thư-mục-khuyến-nghị)
- [19. Checklist vận hành](#19-checklist-vận-hành)
- [20. Các anti-pattern cần tránh](#20-các-anti-pattern-cần-tránh)
- [Phụ lục A — Bộ mẫu tài liệu](#phụ-lục-a--bộ-mẫu-tài-liệu)

---

## 1. Mục đích và phạm vi

### 1.1. Mục đích

**Spec-Driven Development (SDD)** là phương pháp phát triển phần mềm trong đó yêu cầu, quyết định kiến trúc, đặc tả hành vi, thiết kế, kiểm thử và bằng chứng xác minh được quản lý thành một chuỗi tài liệu có định danh và liên kết rõ ràng.

SDD không chỉ là hoạt động viết tài liệu trước khi lập trình. Đây là **cơ chế quản trị và kiểm soát chất lượng** nhằm bảo đảm rằng:

1. Mọi thay đổi mã nguồn đều có căn cứ từ yêu cầu đã xác định.
2. Quyết định kiến trúc có lý do, phương án thay thế và phân tích rủi ro.
3. Phạm vi triển khai được phê duyệt trước khi agent hoặc developer thực hiện.
4. Kiểm thử xác minh đúng hành vi cần kiểm tra, không chỉ tạo ra trạng thái `Pass` bề mặt.
5. Kết quả triển khai có bằng chứng thực tế và truy nguyên được về đúng phiên bản tài liệu, phê duyệt, test suite và Git commit.
6. Việc bàn giao giữa các phiên hoặc agent không làm mất trạng thái, giới hạn phạm vi hay các quyết định đang chờ phê duyệt.

### 1.2. Phạm vi áp dụng

Hướng dẫn áp dụng cho:

- Phát triển tính năng mới.
- Sửa lỗi (bug fix) và xử lý incident.
- Thay đổi kiến trúc, cấu trúc dữ liệu, giao diện lập trình (API), quy trình xử lý hoặc hành vi hệ thống.
- Thay đổi có AI agent tham gia viết mã, tạo test, review hoặc lập báo cáo.
- Dự án có nhiều developer, nhiều agent hoặc nhiều phiên làm việc nối tiếp.

Mức độ tài liệu và kiểm soát có thể được điều chỉnh theo quy mô, rủi ro và loại hệ thống. Tuy nhiên, **không được loại bỏ khả năng truy nguyên, phê duyệt đúng thẩm quyền và xác minh kết quả**. Nếu một bước hoặc một loại bằng chứng không phù hợp với dự án, lý do và cách kiểm soát thay thế phải được ghi rõ trong REQ hoặc ADR.

### 1.3. Đối tượng sử dụng

| Đối tượng | Trách nhiệm chính |
|---|---|
| Product owner / người yêu cầu | Xác định vấn đề, mục tiêu và tiêu chí chấp nhận |
| Người phê duyệt | Phê duyệt phạm vi, quyết định và quyền triển khai theo thẩm quyền |
| Architect / Tech lead | Đánh giá phương án kỹ thuật, ADR, rủi ro và thiết kế |
| Developer | Triển khai đúng phạm vi, viết và chạy kiểm thử, cung cấp bằng chứng |
| AI agent | Hỗ trợ phân tích, soạn tài liệu, viết mã và test trong phạm vi được cấp phép |
| Independent reviewer | Kiểm tra độc lập thiết kế, mã test, mã nguồn và bằng chứng |
| CI/CD hoặc hệ thống quản trị | Thực thi các cổng kiểm soát có thể tự động hóa |

### 1.4. Thuật ngữ

| Thuật ngữ | Ý nghĩa |
|---|---|
| REQ | Business Requirement — yêu cầu nghiệp vụ |
| ADR | Architecture Decision Record — bản ghi quyết định kiến trúc |
| SFMECA | Software Failure Mode, Effects and Criticality Analysis — phân tích dạng lỗi, ảnh hưởng và mức độ rủi ro phần mềm |
| SPEC | Behavioral Specification — đặc tả hành vi |
| DESIGN | Technical Design — thiết kế kỹ thuật |
| UT | Unit Test — kiểm thử đơn vị |
| IT | Integration Test — kiểm thử tích hợp |
| TASK | Implementation Task — nhiệm vụ triển khai |
| VERIFY | Verification Report — báo cáo xác minh |
| APR | Approval Record — bản ghi phê duyệt |
| Implementation Manifest | Bản kê khai liên kết đầu vào, phê duyệt, đầu ra và bằng chứng của một lần triển khai |
| Golden Dataset | Bộ dữ liệu chuẩn dùng để đánh giá chất lượng theo các trường hợp đã xác định |
| Trace ID | Mã liên kết các log/sự kiện thuộc cùng một yêu cầu hoặc luồng xử lý |
| Handoff | Bản bàn giao trạng thái và công việc giữa các phiên hoặc agent |
| Project State | Ảnh chụp trạng thái hiện tại của dự án |

---

## 2. Nguyên tắc cốt lõi

### 2.1. Mọi thay đổi mã nguồn phải có đặc tả liên quan

Không triển khai thay đổi mã nguồn chỉ dựa trên một chỉ dẫn hội thoại rời rạc. Mỗi thay đổi phải tham chiếu tối thiểu đến:

- Requirement ID (REQ ID).
- Specification ID và phiên bản (SPEC ID/version).
- Architecture Decision ID (ADR ID) nếu thay đổi chịu ảnh hưởng của quyết định kiến trúc.
- Task ID (TASK ID).
- Test ID và Verification ID tương ứng.
- Git SHA của phiên bản mã nguồn được xác minh.

Với thay đổi nhỏ, tài liệu có thể ngắn gọn và sử dụng quy trình rút gọn đã được dự án quy định. Việc rút gọn không được làm mất căn cứ yêu cầu, phạm vi được phép, tiêu chí kiểm chứng và dấu vết phiên bản.

### 2.2. Không tự ý triển khai tính năng chưa được phê duyệt

AI agent và developer không được tự mở rộng phạm vi, tự thêm tính năng hoặc thay đổi hành vi ngoài phạm vi được phê duyệt.

Khi phát hiện nhu cầu mới:

1. Dừng phần công việc bị ảnh hưởng.
2. Ghi nhận đề xuất và lý do.
3. Tạo hoặc cập nhật REQ/SPEC ở trạng thái Draft/Proposed.
4. Chờ phê duyệt theo quy trình.
5. Chỉ tiếp tục sau khi có Approval Record hợp lệ.

Không được coi việc người dùng từng đề cập một ý tưởng trong hội thoại là phê duyệt triển khai ý tưởng đó.

### 2.3. Không tự phê duyệt

Tác nhân tạo REQ, ADR, SPEC, test, mã nguồn hoặc báo cáo không được tự phê duyệt đầu ra của chính nó khi quy trình yêu cầu phê duyệt độc lập.

Phê duyệt phải được ghi nhận trong Approval Record và phải xác định rõ đối tượng, phiên bản, hash hoặc phạm vi được duyệt.

### 2.4. Không sửa trực tiếp tài liệu đã được phê duyệt

Tài liệu đã Approved được xem là baseline của lần triển khai.

Khi cần thay đổi:

- Không ghi đè nội dung đã duyệt.
- Tạo phiên bản mới hoặc bản sửa đổi có lịch sử rõ ràng.
- Đánh giá ảnh hưởng đến ADR, SFMECA, DESIGN, test và task đang thực hiện.
- Thực hiện phê duyệt lại đối với các nội dung bị ảnh hưởng.
- Ghi nhận phiên bản/hash mới trong Implementation Manifest.

### 2.5. Mọi kết quả phải có bằng chứng

Không chấp nhận các kết luận như “đã chạy”, “đã sửa”, “test pass” nếu không có bằng chứng có thể kiểm tra.

Bằng chứng có thể bao gồm:

- Lệnh thực thi và mã thoát (exit code).
- Đầu vào, Expected, Actual và assertion.
- Log, trạng thái, số lượng bản ghi hoặc dữ liệu đo được.
- Test report, ảnh chụp hoặc artifact thực thi phù hợp.
- Git SHA và danh sách file đã thay đổi.

Báo cáo của agent là thông tin cần kiểm tra, không tự nó trở thành bằng chứng độc lập.

### 2.6. Completed ≠ Verified ≠ Approved

Ba trạng thái này không thể thay thế cho nhau:

- **Approved:** phạm vi hoặc tài liệu đã được người có thẩm quyền cho phép.
- **Completed:** công việc triển khai đã được thực hiện.
- **Verified:** kết quả đã được kiểm tra bằng tiêu chí và bằng chứng xác định.

Một task chỉ được đóng khi đáp ứng các điều kiện hoàn thành đã quy định, bao gồm xác minh và phê duyệt cần thiết.

### 2.7. Fail-fast và không che giấu lỗi

Không bỏ qua lỗi, không biến lỗi thành kết quả thành công giả, không dùng giá trị mặc định để che giấu trạng thái thất bại nếu hành vi đó không được SPEC cho phép.

Nếu không đủ điều kiện xác minh, phải ghi `Blocked` hoặc `Not Verified`; không được tự suy diễn rằng kết quả đúng.

### 2.8. Tính tương xứng của kiểm soát

Mức độ chi tiết của tài liệu, phân tích rủi ro, observability và evaluation cần tương xứng với tác động của thay đổi.

Mọi ngoại lệ phải:

- Có lý do rõ ràng.
- Có người chấp thuận nếu ảnh hưởng đến yêu cầu bắt buộc.
- Ghi lại kiểm soát thay thế hoặc rủi ro được chấp nhận.

---

## 3. Vai trò, quyền hạn và cơ chế phê duyệt

### 3.1. Phân tách trách nhiệm

| Hoạt động | Người yêu cầu / PO | Người phê duyệt | Developer / Agent | Independent reviewer |
|---|---:|---:|---:|---:|
| Đề xuất REQ | R | A | C | I |
| Soạn ADR/SFMECA | C | A | R/C | C |
| Phê duyệt ADR/SPEC | I/C | A | Không tự duyệt | C |
| Triển khai TASK | I | A theo cổng triển khai | R | I |
| Tạo test | C | I | R | C |
| Review test độc lập | I | I | Không tự duyệt | R/A theo phân công |
| Xác minh kết quả | I | A theo quy trình | C | R |
| Cho phép merge/release | I | A | Không tự cấp quyền | C |

Quy ước: `R` = thực hiện; `A` = chịu trách nhiệm/phê duyệt cuối; `C` = tham vấn; `I` = được thông báo. Một dự án nhỏ có thể kiêm nhiệm vai trò, nhưng không được để một agent vừa tạo vừa tự phê duyệt nội dung mà chính nó tạo ra khi cần độc lập.

### 3.2. Approval Record

Mỗi cổng phê duyệt quan trọng phải có bản ghi riêng, tối thiểu gồm:

- Approval ID.
- Đối tượng được duyệt: REQ, ADR, SPEC baseline, phạm vi TASK hoặc release.
- Phiên bản và hash của tài liệu được duyệt.
- Người/nhóm phê duyệt và vai trò.
- Kết quả: Approved / Rejected / Revoked.
- Thời điểm và ghi chú/điều kiện phê duyệt.

Phê duyệt một phiên bản không mặc nhiên phê duyệt phiên bản tiếp theo.

### 3.3. AGENTS.md không phải cơ chế bảo mật

`AGENTS.md` là chính sách và hướng dẫn cho agent. Nó giúp agent hiểu quy trình, giới hạn và cách báo cáo, nhưng bản thân tệp này **không ngăn được agent vi phạm**.

Cần tách hai lớp:

| Lớp | Vai trò | Ví dụ |
|---|---|---|
| Policy layer | Nêu quy tắc agent phải tuân thủ | AGENTS.md, quy trình SDD, HANDOFF.md |
| Enforcement layer | Thực sự chặn hành động không được phép | Branch protection, quyền ghi, CI approval check, quy trình cấp quyền, merge gate |

Các hành động quan trọng như merge, phát hành, thay đổi nhánh bảo vệ hoặc cấp quyền phải được kiểm soát bằng cơ chế bên ngoài khả năng tự quyết của agent.

### 3.4. Cổng phê duyệt tối thiểu

| Gate | Đối tượng | Điều kiện để đi tiếp |
|---|---|---|
| G1 — Requirement | REQ và phạm vi | Người có thẩm quyền xác nhận vấn đề, mục tiêu và tiêu chí chấp nhận |
| G2 — Architecture/Risk | ADR và SFMECA | Phương án được chọn; rủi ro cao có kế hoạch giảm thiểu; ADR được duyệt |
| G3 — Specification | SPEC Baseline | Hành vi, trường hợp lỗi và tiêu chí kiểm chứng được duyệt |
| G4 — Execution | TASK/phạm vi triển khai | Có APR hợp lệ tham chiếu đúng baseline tài liệu |
| G5 — Verification/Release | VERIFY, Git SHA và artifact | Bằng chứng đạt; các review bắt buộc hoàn tất; người có thẩm quyền cho phép merge/release |

Dự án có thể gộp một số cổng nếu người có thẩm quyền đồng ý và vẫn giữ được dấu vết riêng cho từng đối tượng được duyệt.

### 3.5. Điều kiện dừng bắt buộc

Agent/developer phải dừng phần việc bị ảnh hưởng khi:

- Approval Record không tồn tại, bị thu hồi hoặc không khớp phiên bản/hash.
- REQ, ADR hoặc SPEC có xung đột chưa được giải quyết.
- Phát hiện yêu cầu mới ngoài phạm vi.
- Cần thay đổi kiến trúc hoặc public API chưa được duyệt.
- Không thể thực hiện kiểm thử hoặc xác minh theo tiêu chí đã duyệt.
- Có dấu hiệu test không kiểm tra đúng đối tượng hoặc bằng chứng không phản ánh lần chạy thực tế.

---

## 4. Vòng đời Spec-Driven Development

### 4.1. Chuỗi quy trình chuẩn

```text
PROPOSAL
   |
   v
REQ (Draft) ------------------------------+
   |                                      |
   v                                      |
SPEC (Draft / phạm vi hành vi sơ bộ)       |
   |                                      |
   v                                      |
ADR + SFMECA                              |
   |                                      |
   v                                      |
SPEC BASELINE (Approved)                  |
   |                                      |
   v                                      |
DESIGN                                    |
   |                                      |
   +----> UT-DESIGN / IT-DESIGN            |
   |                                      |
   v                                      |
APPROVAL / EXECUTION GATE                 |
   |                                      |
   v                                      |
TASK                                     |
   |                                      |
   v                                      |
IMPLEMENTATION + TEST EXECUTION           |
   |                                      |
   v                                      |
CANDIDATE COMMIT (Git SHA)                |
   |                                      |
   v                                      |
INDEPENDENT REVIEW + VERIFY               |
   |                                      |
   +---- Fail/Blocked --> sửa đổi có kiểm soát
   |
   v
TASK COMPLETED / MERGE / RELEASE APPROVAL
   |
   v
OBSERVE + EVALUATE (theo phạm vi áp dụng)
   |
   +---- Feedback / Incident / yêu cầu mới --> REQ mới
```

**Lưu ý về thứ tự SPEC và ADR:** có thể tạo SPEC Draft trước ADR để làm rõ vấn đề và hành vi mong muốn. Tuy nhiên, SPEC chỉ trở thành baseline triển khai sau khi các quyết định kiến trúc và biện pháp giảm thiểu rủi ro liên quan đã được xem xét, phản ánh và phê duyệt. Không dùng SPEC Draft làm căn cứ cho triển khai nếu chưa qua cổng phê duyệt tương ứng.

### 4.2. Các bước và đầu ra bắt buộc

| Bước | Mã | Hoạt động | Đầu ra / điều kiện chuyển bước |
|---:|---|---|---|
| 1 | REQ | Ghi nhận vấn đề, mục tiêu, phạm vi, ràng buộc và tiêu chí chấp nhận | REQ được xác nhận/phê duyệt |
| 2 | SPEC Draft | Mô tả hành vi dự kiến, use case và tình huống cần xử lý | Bản nháp để phân tích kiến trúc; chưa cho phép triển khai |
| 3 | ADR | So sánh phương án và ghi quyết định kiến trúc | ADR Proposed/Approved |
| 3.5 | SFMECA | Phân tích dạng lỗi, ảnh hưởng, nguyên nhân và biện pháp giảm thiểu | SFMECA liên kết với ADR; rủi ro cao có kế hoạch xử lý |
| 4 | SPEC Baseline | Hoàn thiện hành vi, dữ liệu, lỗi, acceptance criteria và test scenarios | SPEC phiên bản được duyệt |
| 5 | DESIGN | Thiết kế thành phần, giao diện, luồng dữ liệu và chiến lược migration | DESIGN được review/chấp thuận |
| 6 | UT/IT-DESIGN | Xác định test target, dữ liệu, expected và assertion | Bộ thiết kế test có thể thực thi và review |
| 7 | APR | Phê duyệt phạm vi triển khai và baseline đầu vào | Approval Record hợp lệ |
| 8 | TASK | Chia nhỏ công việc và liên kết tài liệu nguồn | TASK được giao trong phạm vi đã duyệt |
| 9 | IMPLEMENT + TEST | Viết mã và chạy test | Mã nguồn, test result và evidence |
| 10 | COMMIT | Tạo commit ứng viên xác định bằng Git SHA | Mã nguồn bất biến để xác minh |
| 11 | VERIFY | Review độc lập, đối chiếu Expected/Actual và bằng chứng | Verification Report |
| 12 | COMPLETE | Đóng task, cập nhật trạng thái và manifest | Đủ điều kiện hoàn thành; merge/release theo quyền |
| 13 | OBSERVE/EVALUATE | Theo dõi hoạt động và đánh giá chất lượng | Log, metrics, trace và evaluation report phù hợp |

### 4.3. Quy tắc thay đổi trong vòng đời

- Thay đổi yêu cầu: quay lại REQ; đánh giá ảnh hưởng tới SPEC, ADR, DESIGN, test và TASK.
- Thay đổi kiến trúc: tạo/cập nhật ADR và SFMECA; dừng phần triển khai bị ảnh hưởng cho đến khi được duyệt.
- Thay đổi hành vi: cập nhật SPEC phiên bản mới, cập nhật test design và phê duyệt lại.
- Thay đổi thiết kế không ảnh hưởng hành vi: cập nhật DESIGN và đánh giá có cần review/phê duyệt lại hay không.
- Thay đổi mã sau khi VERIFY: Git SHA đã xác minh không còn đại diện cho mã nguồn mới; phải chạy lại các xác minh bị ảnh hưởng và tạo bằng chứng tương ứng.

---

## 5. Hệ thống tài liệu và định danh

### 5.1. Danh mục tài liệu

| Loại tài liệu | Tiền tố | Ví dụ | Mục đích |
|---|---|---|---|
| Requirement | REQ | `REQ-TX-014` | Yêu cầu nghiệp vụ |
| Architecture Decision | ADR | `ADR-TX-002-v3` | Quyết định kiến trúc và hệ quả |
| Risk Analysis | SFMECA | `SFMECA-2026-11-19-001` | Phân tích rủi ro phần mềm |
| Specification | SPEC | `SPEC-TX-014-v2` | Đặc tả hành vi |
| Technical Design | DESIGN | `DESIGN-TX-014-v1` | Thiết kế kỹ thuật |
| Unit Test Design | UT-DESIGN | `UT-DESIGN-TX-014-v1` | Thiết kế kiểm thử đơn vị |
| Integration Test Design | IT-DESIGN | `IT-DESIGN-TX-014-v1` | Thiết kế kiểm thử tích hợp |
| Approval Record | APR | `APR-2026-001` | Bản ghi phê duyệt |
| Implementation Task | TASK | `TASK-TX-027` | Nhiệm vụ triển khai |
| Implementation Manifest | IMP | `IMP-2026-027` | Bản kê khai một lần triển khai |
| Verification Report | VERIFY | `VERIFY-TX-027-v1` | Báo cáo xác minh |
| Evaluation Report | EVAL | `EVAL-2026-11-19-001` | Báo cáo đánh giá |
| Incident Report | INC | `INC-2026-11-19-001` | Báo cáo sự cố |
| Git Commit | SHA | `abc123...` | Định danh phiên bản mã nguồn |
| Test Case | UT/IT | `UT-TX-014-003` | Định danh test case |

### 5.2. Quy tắc ID và phiên bản

1. ID phải duy nhất trong phạm vi dự án.
2. ID không được tái sử dụng cho một nội dung khác.
3. Tài liệu có thay đổi nội dung sau khi phê duyệt phải tăng phiên bản hoặc tạo ID revision theo quy ước dự án.
4. Mọi tham chiếu phải ghi rõ phiên bản khi tài liệu có version.
5. Không dùng tên file hoặc tiêu đề làm định danh thay cho ID.
6. Tên file nên bắt đầu bằng ID để tìm kiếm và liên kết dễ dàng.

Ví dụ tên file:

```text
REQ-TX-014.md
ADR-TX-002-v3.md
SFMECA-2026-11-19-001.md
SPEC-TX-014-v2.md
DESIGN-TX-014-v1.md
UT-DESIGN-TX-014-v1.md
IT-DESIGN-TX-014-v1.md
APR-2026-001.yaml
TASK-TX-027.md
IMP-2026-027.yaml
VERIFY-TX-027-v1.md
```

### 5.3. Liên kết tài liệu hai chiều

Tài liệu cấp dưới phải tham chiếu tài liệu nguồn. Tài liệu nguồn nên có mục `Related implementation` hoặc chỉ mục liên kết ngược để truy tìm task, test, commit và report liên quan.

Ví dụ chuỗi liên kết:

```text
REQ-TX-014
  ├── ADR-TX-002-v3
  │     └── SFMECA-2026-11-19-001
  ├── SPEC-TX-014-v2
  │     ├── DESIGN-TX-014-v1
  │     ├── UT-DESIGN-TX-014-v1
  │     └── IT-DESIGN-TX-014-v1
  └── TASK-TX-027
        ├── APR-2026-001
        ├── IMP-2026-027
        ├── UT-TX-014-003
        ├── IT-TX-014-002
        ├── VERIFY-TX-027-v1
        └── Git SHA
```

### 5.4. Trạng thái tài liệu

Sử dụng một tập trạng thái nhất quán:

| Trạng thái | Ý nghĩa |
|---|---|
| Draft | Đang soạn, chưa gửi duyệt |
| Proposed | Đã gửi xem xét/phê duyệt |
| Approved | Đã được duyệt đúng thẩm quyền |
| Rejected | Bị từ chối; không được dùng làm căn cứ triển khai |
| Superseded | Đã được phiên bản mới thay thế |
| Deprecated | Không còn khuyến nghị sử dụng |

Trạng thái task, phê duyệt và xác minh là các trường riêng, không gộp vào trạng thái tài liệu.

---

## 6. Quy định cho từng loại tài liệu

### 6.1. REQ — Business Requirement

REQ phải mô tả **vấn đề cần giải quyết**, không áp đặt sẵn một giải pháp kỹ thuật khi chưa có căn cứ.

Nội dung tối thiểu:

- Vấn đề và bối cảnh.
- Mục tiêu và kết quả mong muốn.
- Người dùng/đối tượng chịu tác động.
- Phạm vi trong và ngoài phạm vi.
- Yêu cầu chức năng (RF) và phi chức năng (NF).
- Ràng buộc nghiệp vụ/kỹ thuật/vận hành.
- Acceptance Criteria có thể kiểm chứng.
- Các giả định, phụ thuộc và câu hỏi còn bỏ ngỏ.

Không dùng các câu như “chạy tốt”, “nhanh”, “thân thiện” làm tiêu chí chấp nhận nếu không có cách đo hoặc điều kiện quan sát.

### 6.2. ADR — Architecture Decision Record

ADR phải trả lời:

1. Vấn đề kỹ thuật nào cần quyết định?
2. Những phương án nào đã được xem xét?
3. Tiêu chí nào được dùng để so sánh?
4. Vì sao chọn phương án này?
5. Hệ quả tích cực, tiêu cực và rủi ro là gì?
6. Những điều gì sẽ khó thay đổi về sau?
7. SFMECA nào liên quan?

Không ghi ADR theo kiểu chỉ mô tả giải pháp đã chọn mà không có phương án thay thế và lý do.

### 6.3. SFMECA — Software Risk Analysis

SFMECA là thành phần bắt buộc trong bước ADR theo quy trình này.

Mỗi dòng phân tích cần có:

- Failure Mode: dạng lỗi có thể xảy ra.
- Effect: ảnh hưởng đối với người dùng/hệ thống/dữ liệu.
- Cause: nguyên nhân tiềm tàng.
- Severity (S): mức độ nghiêm trọng.
- Occurrence (O): khả năng/tần suất xảy ra.
- Detection (D): khả năng phát hiện trước khi gây hậu quả; điểm cao biểu thị khó phát hiện.
- RPN: Risk Priority Number, tính bằng `S × O × D`.
- Mitigation: biện pháp giảm thiểu.
- Owner/Status: người chịu trách nhiệm và trạng thái xử lý.

Thang điểm mặc định 1–5:

| Điểm | Ý nghĩa khái quát |
|---:|---|
| 1 | Thấp |
| 2 | Thấp đến trung bình |
| 3 | Trung bình |
| 4 | Cao |
| 5 | Rất cao |

Ngưỡng xử lý mặc định của quy trình:

| RPN | Yêu cầu |
|---:|---|
| `RPN ≥ 60` | Phải có kế hoạch giảm thiểu trước khi ADR được duyệt |
| `30 ≤ RPN < 60` | Phải có biện pháp giảm thiểu trước khi SPEC được chốt baseline |
| `RPN < 30` | Có thể chấp nhận có điều kiện; ghi nhận và theo dõi phù hợp |

Các ngưỡng này là mức khởi đầu của quy trình, không phải thang đo phổ quát cho mọi ngành. Dự án có thể hiệu chỉnh thông qua ADR/quy định quản trị rủi ro, nhưng phải công bố rõ ngưỡng đang dùng và không được âm thầm thay đổi giữa một lần đánh giá.

ADR không được phê duyệt khi còn rủi ro thuộc ngưỡng bắt buộc giảm thiểu mà chưa có mitigation plan được chấp nhận.

### 6.4. SPEC — Behavioral Specification

SPEC mô tả **hệ thống phải hành xử như thế nào**, độc lập tương đối với cách hiện thực.

Nội dung tối thiểu:

- REQ ID, ADR ID và phiên bản liên quan.
- Actor/use case và luồng chính.
- Quy tắc nghiệp vụ.
- Đầu vào, đầu ra, trạng thái và điều kiện chuyển trạng thái.
- Điều kiện lỗi, hành vi khi lỗi và cách phục hồi nếu có.
- Ràng buộc dữ liệu và tính hợp lệ.
- Yêu cầu phi chức năng có thể kiểm chứng.
- Acceptance Criteria.
- Test Scenarios: Happy, Related, Edge, Conflict.
- Các điều chưa xác định và giả định.

SPEC Draft được phép thay đổi trong giai đoạn phân tích. SPEC Baseline sau phê duyệt không được sửa trực tiếp.

### 6.5. DESIGN — Technical Design

DESIGN chuyển hành vi đã duyệt thành cấu trúc kỹ thuật có thể triển khai.

Nội dung tối thiểu:

- Thành phần/module và trách nhiệm.
- Interface, API, kiểu dữ liệu và hợp đồng giữa thành phần.
- Luồng dữ liệu và luồng điều khiển.
- Trạng thái, đồng thời, giao dịch và xử lý lỗi nếu có.
- Phụ thuộc nội bộ/ngoại vi.
- Bảo toàn tương thích và migration strategy nếu cần.
- Logging, metrics, tracing hoặc evaluation cần triển khai theo loại hệ thống.
- Mapping từ SPEC/Test ID sang module/hàm/API cần kiểm tra.

DESIGN không được tự mở rộng yêu cầu ngoài SPEC đã duyệt.

### 6.6. UT-DESIGN và IT-DESIGN

- **UT-DESIGN:** xác định đơn vị nhỏ cần kiểm tra, các điều kiện đầu vào, trạng thái, expected, assertion và cách cô lập phụ thuộc.
- **IT-DESIGN:** xác định các thành phần thực sự cần tương tác, ranh giới tích hợp, dữ liệu, cấu hình, lỗi phụ thuộc và expected ở cấp tích hợp.

Không được gọi một test là integration test nếu nó chỉ kiểm tra một hàm độc lập hoặc mock toàn bộ thành phần cần xác minh.

### 6.7. TASK — Implementation Task

TASK phải đủ cụ thể để một developer/agent khác có thể tiếp nhận mà không cần suy đoán phạm vi.

TASK tối thiểu phải ghi:

- REQ, ADR, SPEC và DESIGN ID/version.
- APR ID cho phạm vi được phép triển khai.
- Mục tiêu và phạm vi thực hiện.
- Các thay đổi dự kiến và file/module liên quan nếu đã biết.
- Sub-task.
- Test ID bắt buộc chạy.
- Giới hạn: không được thay đổi gì.
- Điều kiện hoàn thành và yêu cầu báo cáo.

### 6.8. VERIFY — Verification Report

VERIFY là báo cáo bằng chứng, không phải bản tự nhận xét của người triển khai.

VERIFY phải liên kết với:

- TASK ID.
- Git SHA cụ thể.
- Bộ test và từng Test ID đã chạy.
- Expected và Actual.
- Evidence.
- Kết quả Independent Review.
- Lỗi tồn tại trước đó và lỗi phát sinh.
- Các hạng mục chưa xác minh hoặc bị Blocked.
- Kết luận và giới hạn của kết luận.

---

## 7. Kiểm thử và Independent Review

### 7.1. Bốn nhóm tình huống tối thiểu

Mỗi tính năng cần được xem xét qua bốn nhóm tình huống:

| Nhóm | Mục đích | Ví dụ định hướng |
|---|---|---|
| Happy | Luồng thông thường với đầu vào hợp lệ | Dữ liệu hợp lệ, thao tác đúng thứ tự |
| Related | Trường hợp liên quan có thể ảnh hưởng hành vi | Thành phần phụ thuộc thay đổi, cấu hình khác, thao tác liền kề |
| Edge | Giá trị biên hoặc tình huống cực trị | Rỗng, 0, giới hạn trên/dưới, dữ liệu lớn, trạng thái sát biên |
| Conflict | Xung đột, đầu vào sai hoặc lỗi hệ thống | Trạng thái không hợp lệ, cạnh tranh cập nhật, timeout, dữ liệu mâu thuẫn |

Nếu một nhóm thực sự không áp dụng cho tính năng, phải ghi lý do trong UT-DESIGN/IT-DESIGN. Không được bỏ nhóm chỉ vì khó viết test.

### 7.2. Test Case phải kiểm tra đúng đối tượng

Mỗi test case phải nêu rõ:

- Tính năng/Requirement được kiểm tra.
- Target thực sự: module, function, class, API hoặc thành phần tích hợp.
- Input và Preconditions cụ thể.
- Expected có thể đo lường.
- Assertion so sánh Expected với Actual.
- Evidence của lần chạy.

Tên test, comment hoặc báo cáo của agent không chứng minh rằng test đã kiểm tra đúng tính năng. Reviewer phải mở và đọc trực tiếp mã test, lần theo target thực tế và xác định assertion có thể thất bại khi hành vi sai.

### 7.3. Không chấp nhận kiểm thử hình thức

Các trường hợp sau không được coi là bằng chứng hợp lệ:

- Test chỉ gọi hàm nhưng không kiểm tra kết quả.
- Assertion luôn đúng hoặc chỉ kiểm tra một thông báo chung chung.
- Test có tên kiểm tra một tính năng nhưng thực tế kiểm tra bề mặt khác.
- Mock/stub loại bỏ chính logic hoặc ranh giới đang cần kiểm chứng.
- Test chỉ đi qua Happy Path trong khi SPEC yêu cầu các nhóm khác.
- Agent báo Pass nhưng không có lệnh chạy, Actual và evidence.
- Test bị skip/xfail hoặc không thực thi nhưng vẫn được tính là Pass.

Không được báo `Pass` nếu không có assertion rõ ràng so sánh Expected và Actual.

### 7.4. Test Case Schema chuẩn

| Trường | Nội dung bắt buộc |
|---|---|
| Test ID | Mã định danh duy nhất |
| Requirement ID | Yêu cầu nguồn |
| ADR ID | Quyết định kiến trúc liên quan, nếu có |
| Feature ID | Tính năng được kiểm thử |
| Scenario Class | Happy / Related / Edge / Conflict |
| Preconditions | Điều kiện trước khi kiểm thử |
| Input | Dữ liệu đầu vào cụ thể |
| Target | Hàm, module hoặc API thực sự được kiểm tra |
| Expected | Kết quả mong đợi, có thể đo lường |
| Actual | Kết quả thực tế của lần chạy |
| Assertion | Điều kiện so sánh Expected và Actual |
| Evidence | Log, giá trị, trạng thái hoặc kết quả thực thi |
| Test Status | Pass / Fail / Blocked / Invalid / Not Run |
| Implementation File | File mã nguồn chứa test và vị trí test |

`Blocked`, `Invalid` và `Not Run` không được quy đổi thành `Pass`.

### 7.5. Quy trình Independent Test Review

Reviewer độc lập phải:

1. Đọc REQ, ADR, SPEC và test design liên quan.
2. Xác định test case có bao phủ hành vi được yêu cầu hay không.
3. Kiểm tra trực tiếp mã nguồn của test.
4. Xác nhận `Target` đúng hàm/module/API hoặc đúng ranh giới tích hợp.
5. Kiểm tra input, preconditions và expected có phù hợp SPEC không.
6. Kiểm tra assertion có thực sự kiểm tra expected với actual không.
7. Kiểm tra test có vô tình mock/stub bỏ qua logic cần test không.
8. Đọc kết quả thực thi và evidence, không chỉ đọc báo cáo do tác nhân tạo test viết.
9. Ghi nhận Test ID hợp lệ, thiếu, sai đối tượng hoặc không đủ bằng chứng.

Reviewer không được chỉ đánh giá lại những tuyên bố của tác nhân đã tạo test. Review phải dựa trên mã test và kết quả thực thi thực tế.

### 7.6. Kết quả test và xử lý thất bại

| Trạng thái | Ý nghĩa | Hành động |
|---|---|---|
| Pass | Assertion đạt trên lần chạy xác định | Ghi evidence và môi trường chạy |
| Fail | Actual không đáp ứng Expected | Tạo/ghi nhận lỗi, sửa trong phạm vi được duyệt hoặc xin thay đổi |
| Blocked | Không thể thực thi do điều kiện/phụ thuộc | Ghi nguyên nhân, không tuyên bố hoàn thành |
| Invalid | Test không kiểm tra đúng target hoặc assertion không hợp lệ | Sửa test design/test và review lại |
| Not Run | Chưa thực thi | Không được tính vào tỷ lệ Pass |

Lỗi test có sẵn không liên quan phải được liệt kê trong VERIFY với bằng chứng, không được âm thầm bỏ qua hoặc quy thành lỗi mới.

---

## 8. Implementation Manifest và truy nguyên

### 8.1. Mục đích

Implementation Manifest ghi lại một lần triển khai cụ thể: **đầu vào nào đã được sử dụng, ai/agent nào thực hiện, dựa trên phê duyệt nào, tạo ra commit và file nào, và được xác minh bằng bộ test/báo cáo nào**.

Manifest là bản kê khai của một lần thực thi, không thay thế REQ, ADR, SPEC, TASK hay VERIFY.

### 8.2. Trường dữ liệu tối thiểu

- `implementation_id`.
- `task_id` và trạng thái thực thi.
- Agent/provider/model/session nếu có; không lưu bí mật hoặc token truy cập.
- ID, phiên bản và hash của REQ, SPEC, ADR, DESIGN.
- Approval ID và hash/bản ghi phê duyệt.
- Git commit SHA.
- Danh sách file đã sửa/thêm/xóa.
- Test suite, Test ID và kết quả.
- Verification Report ID.
- Người/agent review và trạng thái review.

Hash giúp phát hiện tài liệu đầu vào đã thay đổi so với bản được duyệt. Git SHA gắn kết quả với một phiên bản mã nguồn cụ thể.

### 8.3. Ví dụ Implementation Manifest

```yaml
implementation_id: IMP-2026-027
status: verified

task:
  id: TASK-TX-027

agent:
  provider: anthropic
  model: claude
  session_id: session-xxx

inputs:
  requirement:
    id: REQ-TX-014
    version: 1
    hash: "sha256:..."
  specification:
    id: SPEC-TX-014
    version: 2
    hash: "sha256:..."
  adr:
    id: ADR-TX-002
    version: 3
    hash: "sha256:..."
  design:
    id: DESIGN-TX-014
    version: 1
    hash: "sha256:..."
  approval:
    id: APR-2026-001
    hash: "sha256:..."

outputs:
  git_commit: "abc123def456..."
  modified_files:
    - src/transaction.rs
    - tests/transaction.rs

verification:
  test_suite: TX-TEST-SUITE-014
  unit_tests:
    - UT-TX-014-003
  integration_tests:
    - IT-TX-014-002
  report: VERIFY-TX-027-v1
  independent_review: approved

completion:
  completed_at: "2026-11-19T15:00:00+07:00"
  verified_at: "2026-11-19T15:30:00+07:00"
  approved_by: "<reviewer-or-approver>"
```

> Không ghi thông tin bí mật, API key, password, session token hoặc dữ liệu cá nhân nhạy cảm vào Manifest/log.

### 8.4. Quy tắc truy nguyên

Một task chỉ được coi là truy nguyên đầy đủ khi có thể đi theo cả hai hướng:

- Từ REQ/SPEC: tìm được ADR, DESIGN, TASK, test, VERIFY và commit đã hiện thực yêu cầu.
- Từ commit/file mã nguồn: tìm được TASK, Approval Record, SPEC/ADR phiên bản nguồn và bằng chứng xác minh.

Nếu một commit chứa nhiều task, phải liệt kê rõ từng task liên quan. Nếu một task trải qua nhiều commit, Manifest phải ghi các commit tương ứng và chỉ rõ commit nào đã được xác minh.

---

## 9. Verification và bằng chứng

### 9.1. Nguyên tắc xác minh

- Xác minh trên Git SHA cụ thể, không xác minh chung chung trên working tree không định danh.
- Ghi rõ môi trường, lệnh và phiên bản công cụ quan trọng khi chúng ảnh hưởng kết quả.
- Phân biệt test đã chạy, test chưa chạy và test bị chặn.
- Expected và Actual phải là dữ liệu có thể đối chiếu.
- Mọi kết luận phải nằm trong giới hạn bằng chứng thực tế.
- Independent Review phải ghi rõ phạm vi đã kiểm tra và phần chưa kiểm tra.

### 9.2. Thứ tự COMMIT và VERIFY

Quy trình mặc định:

1. Developer/agent hoàn thành thay đổi và chạy kiểm tra ban đầu.
2. Tạo **candidate commit** để cố định mã nguồn bằng Git SHA.
3. Independent reviewer và người xác minh kiểm tra đúng candidate SHA.
4. Tạo VERIFY gắn với SHA đó.
5. Nếu đạt, cập nhật trạng thái task và cho phép merge/release theo thẩm quyền.
6. Nếu có sửa mã sau bước xác minh, tạo SHA mới và chạy lại các kiểm tra bị ảnh hưởng; VERIFY cũ không tự động áp dụng cho SHA mới.

Việc tạo candidate commit không đồng nghĩa với việc task đã hoàn thành hoặc được phép phát hành.

### 9.3. Tiêu chí kết luận

| Kết luận | Điều kiện |
|---|---|
| Verified | Các kiểm tra bắt buộc trong phạm vi đã chạy và có evidence đạt |
| Verified with limitations | Phần cốt lõi đạt nhưng còn giới hạn đã nêu rõ và được chấp nhận đúng thẩm quyền |
| Not Verified | Chưa đủ bằng chứng hoặc còn kiểm tra bắt buộc chưa chạy |
| Failed | Có kiểm tra bắt buộc không đạt |
| Blocked | Không thể xác minh do phụ thuộc, môi trường hoặc quyền truy cập |

Không dùng `Verified with limitations` để che giấu lỗi nghiêm trọng hoặc bỏ qua một điều kiện phê duyệt bắt buộc.

---

## 10. Observability Specification

### 10.1. Mục tiêu

Observability giúp xác định hệ thống đã làm gì, ở đâu, trong điều kiện nào và thất bại như thế nào. Quy định này đặc biệt quan trọng với API, client-server, pipeline, xử lý bất đồng bộ và hệ thống phân tán.

### 10.2. Structured Logging

Với thành phần có logging, ưu tiên log có cấu trúc (JSON) thay vì thông điệp tự do không thể truy vấn.

Trường khuyến nghị:

| Trường | Ý nghĩa |
|---|---|
| `timestamp` | Thời điểm sự kiện |
| `level` | DEBUG / INFO / WARN / ERROR |
| `event` | Tên sự kiện có ý nghĩa |
| `trace_id` | Mã liên kết chuỗi xử lý |
| `component` | Thành phần phát log |
| `operation` | Thao tác đang thực hiện |
| `duration_ms` | Thời gian xử lý nếu có |
| `status` | Trạng thái kết quả |
| `error_code` | Mã lỗi nếu có |

Không ghi log dữ liệu bí mật hoặc thông tin nhạy cảm không cần thiết. Không được bắt lỗi rồi bỏ qua mà không ghi nhận hoặc xử lý theo SPEC.

### 10.3. Trace ID

Đối với public API hoặc luồng xử lý xuyên nhiều thành phần:

- Tạo `trace_id` ở điểm tiếp nhận yêu cầu nếu chưa có.
- Truyền trace ID qua các thành phần nội bộ.
- Đưa trace ID vào log liên quan để liên kết sự kiện.
- Không tạo trace ID mới ở từng thành phần nếu điều đó làm đứt mạch truy nguyên; trường hợp tạo trace/span con phải giữ liên kết với trace gốc.

### 10.4. Metrics

Đối với service, API hoặc pipeline cần giám sát vận hành, tối thiểu xem xét:

- Tổng số yêu cầu/thao tác.
- Số lượng thành công/thất bại.
- Tỷ lệ lỗi.
- Độ trễ xử lý (latency), thường theo phân vị phù hợp.
- Số lượng công việc tồn đọng hoặc kết quả xử lý nếu có ý nghĩa.

Prometheus là định dạng/công cụ metrics tham chiếu trong hướng dẫn này. Tên metric phải nhất quán, có đơn vị và nhãn có kiểm soát.

Ví dụ:

| Metric name | Type | Labels | Ý nghĩa |
|---|---|---|---|
| `app_requests_total` | Counter | `status`, `operation` | Tổng số yêu cầu |
| `app_requests_failed_total` | Counter | `error_type` | Tổng số yêu cầu lỗi |
| `app_request_duration_seconds` | Histogram | `operation` | Thời gian xử lý |
| `app_queue_items` | Gauge | `queue` | Số phần tử trong hàng đợi |

Không bắt buộc triển khai Prometheus cho mọi thư viện hoặc chương trình CLI đơn giản. Phạm vi metrics phải được xác định trong DESIGN/Observability Specification theo nhu cầu vận hành; nếu không áp dụng, ghi lý do.

### 10.5. Ma trận áp dụng

| Loại thành phần | Logging | Trace ID | Metrics | Ghi chú |
|---|---|---|---|---|
| Public API/service | Bắt buộc theo sự kiện chính | Bắt buộc | Latency và error rate | Có thể dùng Prometheus |
| Pipeline/background worker | Bắt buộc theo job/step | Bắt buộc nếu luồng đi qua nhiều thành phần | Throughput, lỗi, thời gian | Gắn job/correlation ID |
| Client ứng dụng | Ghi lỗi và thao tác cần chẩn đoán | Khi cần liên kết request với backend | Theo khả năng và mục tiêu giám sát | Tránh thu thập dữ liệu không cần thiết |
| Thư viện nội bộ | Không tự ý log tràn lan; cung cấp lỗi rõ | Theo cơ chế truyền từ caller nếu có | Không mặc định | Không áp đặt exporter vào thư viện |
| CLI/công cụ cục bộ | Log hoặc output chẩn đoán đủ dùng | Không bắt buộc nếu không có luồng phân tán | Không mặc định | Exit code và thông báo lỗi rõ ràng |

### 10.6. Yêu cầu trong SPEC/DESIGN

Mỗi thành phần mới phải mô tả:

- Sự kiện nào cần ghi nhận.
- Trường dữ liệu và trace/correlation ID.
- Lỗi nào cần log và mức độ.
- Metric nào cần theo dõi, nếu áp dụng.
- Cách truy tìm một lần xử lý từ đầu đến cuối.
- Các dữ liệu không được ghi log.

---

## 11. Evaluation Specification

### 11.1. Mục tiêu

Evaluation đánh giá chất lượng đầu ra theo một tập dữ liệu và tiêu chí có thể lặp lại. Đây là hoạt động khác với Unit Test và Integration Test:

- Test kiểm tra hành vi/điều kiện cụ thể.
- Evaluation đo chất lượng tổng thể trên một tập trường hợp đại diện.

### 11.2. Golden Dataset

Với hệ thống tìm kiếm, truy xuất thông tin hoặc RAG, lưu bộ dữ liệu chuẩn tại:

```text
data/eval/golden_set.jsonl
```

Ví dụ mỗi dòng:

```json
{"question":"...","expected_doc_ids":["id1","id2"],"category":"sender_search"}
{"question":"...","expected_doc_ids":["id3"],"category":"content_search"}
```

Golden Dataset phải có nguồn gốc và quy tắc cập nhật rõ ràng. Không được thay expected chỉ để làm cho phiên bản mới đạt điểm cao hơn mà không có lý do nghiệp vụ và review.

### 11.3. Chỉ số cho hệ thống retrieval/search

| Chỉ số | Ý nghĩa | Mục tiêu tham chiếu ban đầu |
|---|---|---:|
| Precision@K | Tỷ lệ kết quả liên quan trong K kết quả đầu | ≥ 0.7 |
| Recall@K | Tỷ lệ tài liệu liên quan được tìm thấy trong K kết quả đầu | ≥ 0.8 |
| MRR | Trung bình nghịch đảo thứ hạng của kết quả liên quan đầu tiên trên các truy vấn | ≥ 0.5 |
| NDCG@K | Chất lượng xếp hạng có xét mức độ liên quan và vị trí | ≥ 0.7 |

Các ngưỡng trên là mục tiêu khởi đầu được ghi trong hướng dẫn, không phải tiêu chuẩn phổ quát. Dự án cần kiểm tra tính phù hợp của dữ liệu, cách gán nhãn, K, baseline hiện tại và mục tiêu nghiệp vụ trước khi chốt ngưỡng chính thức.

### 11.4. Evaluation cho loại hệ thống khác

Không áp dụng máy móc Precision@K, Recall@K, MRR hoặc NDCG cho hệ thống không có bài toán retrieval/ranking.

Với hệ thống khác, SPEC/ADR phải xác định:

- Golden Dataset hoặc bộ tình huống chuẩn phù hợp.
- Chỉ số đánh giá có ý nghĩa với đầu ra.
- Cách tính và cách lấy mẫu.
- Ngưỡng chấp nhận hoặc baseline so sánh.
- Sai số và giới hạn của phương pháp đánh giá.

Ví dụ, hệ thống phân loại có thể dùng precision/recall/F1 theo từng lớp; hệ thống dự báo có thể dùng sai số dự báo phù hợp bài toán. Không chọn metric chỉ vì công cụ hỗ trợ sẵn.

### 11.5. Lịch chạy và lưu báo cáo

Đối với hệ thống retrieval/RAG theo quy trình này:

- Chạy evaluation hàng tuần nếu hệ thống đang vận hành và dữ liệu/chỉ mục thay đổi thường xuyên.
- Chạy lại sau cập nhật cơ sở dữ liệu/chỉ mục lớn hoặc thay đổi thuật toán, embedding, ranking hay cấu hình ảnh hưởng kết quả.
- Lưu báo cáo tại `docs/eval/reports/`.
- Ghi phiên bản dữ liệu, cấu hình, mã nguồn và Git SHA dùng để đánh giá.

Đối với hệ thống khác, lịch chạy được quy định trong SPEC/DESIGN theo chu kỳ thay đổi và rủi ro chất lượng.

---

## 12. AGENTS.md — chính sách làm việc

### 12.1. Vai trò

`AGENTS.md` là điểm vào cho AI agent: mô tả quy trình SDD, thứ tự đọc tài liệu, quyền hạn, giới hạn và cách báo cáo. Nó không thay thế tài liệu chi tiết và không phải cơ chế bảo mật.

### 12.2. Nội dung tối thiểu nên có

- Quy tắc mọi thay đổi phải có REQ/SPEC/TASK liên quan.
- Không tự ý mở rộng phạm vi hoặc triển khai tính năng chưa được duyệt.
- Không tự phê duyệt ADR/SPEC/Approval.
- Không sửa trực tiếp tài liệu đã Approved.
- Mọi thay đổi phải liên kết Requirement ID, ADR ID, SPEC ID và TASK ID phù hợp.
- Test phải bao gồm Happy/Related/Edge/Conflict hoặc giải thích ngoại lệ.
- Test phải có Target, Expected, Actual, Assertion và Evidence.
- Independent reviewer phải kiểm tra trực tiếp test code và kết quả thực thi.
- Không báo Pass khi thiếu assertion/evidence.
- Không đánh dấu hoàn thành khi thiếu VERIFY.
- Khi thiếu quyền, thiếu dữ liệu hoặc gặp mâu thuẫn, phải dừng và báo cáo.
- Khi kết thúc phiên, cập nhật HANDOFF và PROJECT_STATE.

### 12.3. Mẫu AGENTS.md

```markdown
# AGENTS.md — Project Working Policy

## 1. Mandatory SDD
- Follow the project's Spec-Driven Development Guide.
- Do not modify source code without a linked REQ, SPEC and TASK.
- Every implementation task must reference the applicable REQ, ADR,
  SPEC, DESIGN and Approval Record.

## 2. Scope and Approval
- Implement only the approved scope.
- Never invent, expand or silently reinterpret requirements.
- Never approve your own ADR, SPEC, test suite or implementation.
- Do not modify an approved document in place.
- If scope or approved inputs change, stop the affected work and request re-approval.

## 3. Testing
- Design Happy, Related, Edge and Conflict scenarios.
- Every test must identify its Requirement ID, Feature ID and actual Target.
- Every test must provide measurable Expected, Actual, Assertion and Evidence.
- Do not report Pass for skipped, invalid, unexecuted or assertion-free tests.
- Independent review must inspect test source code and execution evidence.

## 4. Implementation
- Do not modify unrelated files or public interfaces without approval.
- Do not hide errors or introduce silent failure.
- Record all changed files and the candidate Git SHA.
- Do not claim completion before the required verification is complete.

## 5. Reporting and Handoff
- Report facts separately from assumptions and unverified claims.
- Record commands, results, failures and limitations.
- Update PROJECT_STATE.yaml after each completed workflow stage.
- Create/update HANDOFF.md before ending or transferring a session.

## 6. Stop Conditions
Stop the affected work and report when:
- approval is missing, revoked or does not match the input version/hash;
- requirements or approved documents conflict;
- requested work exceeds approved scope;
- required tests cannot be run or verified;
- test target, assertion or evidence is invalid;
- an architectural/public API change is necessary but not approved.
```

### 12.4. Thứ tự nạp tài liệu khi agent bắt đầu

Agent nên nạp theo thứ tự:

1. `AGENTS.md`.
2. `PROJECT_STATE.yaml`.
3. `HANDOFF.md` của phiên trước nếu có.
4. Approval Record của task hiện tại.
5. Các REQ, ADR/SFMECA, SPEC và DESIGN được TASK tham chiếu.
6. Test Design và tài liệu liên quan trực tiếp.

Không cần nạp toàn bộ lịch sử hội thoại hoặc toàn bộ tài liệu không liên quan đến task.

---

## 13. HANDOFF.md — bàn giao phiên

### 13.1. Mục đích

HANDOFF không phải bản tóm tắt hội thoại. Đây là bản ghi trạng thái có cấu trúc để một phiên hoặc agent khác có thể tiếp tục công việc mà không phải suy đoán.

Một Handoff phải trả lời:

- Đang làm task nào?
- Phạm vi nào đã được phê duyệt?
- Những tài liệu nguồn và approval nào áp dụng?
- Đã thực hiện những gì?
- Đã xác minh những gì, trên Git SHA nào?
- Những gì chưa được xác minh hoặc đang bị Blocked?
- Rủi ro và lỗi đã biết là gì?
- Việc gì còn chờ phê duyệt?
- Phiên tiếp theo tuyệt đối không được tự quyết định điều gì?
- Hành động tiếp theo được phép là gì?

### 13.2. Quy tắc bàn giao

- Ghi dữ kiện, không ghi nhận định không có căn cứ như sự thật.
- Phân biệt `completed`, `verified` và `approved`.
- Nêu rõ commit/hash nếu đã có thay đổi mã nguồn.
- Nêu rõ test đã chạy và test chưa chạy.
- Ghi lại các giới hạn và điều kiện môi trường có thể ảnh hưởng kết quả.
- Liệt kê các thay đổi chưa commit hoặc đang chờ review.

### 13.3. Mẫu HANDOFF.md

```markdown
# HANDOFF

## 1. Current Task
- Task ID: TASK-TX-027
- Status: in_progress
- Current stage: independent_test_review

## 2. Approved Scope
- Implement transaction rollback.
- Approval: APR-2026-001
- Restrictions:
  - Do not modify public API.
  - Do not modify transaction architecture.
  - Do not implement additional features.

## 3. Source References
- REQ-TX-014
- ADR-TX-002-v3
- SFMECA-2026-11-19-001
- SPEC-TX-014-v2
- DESIGN-TX-014-v1
- UT-DESIGN-TX-014-v1
- IT-DESIGN-TX-014-v1

## 4. Completed
- Implementation completed.
- Candidate commit created: <git-sha>

## 5. Verified
- <Test ID>: <result and evidence reference>
- Verification status: not complete

## 6. Pending
- Independent review of unit tests.
- Integration test execution.
- Final verification report.

## 7. Known Risks / Limitations
- Rollback behavior under concurrent writes has not been verified.

## 8. Uncommitted Changes
- <file path and reason, or None>

## 9. Pending Approvals
- <approval required, or None>

## 10. Restrictions for Next Session
- Do not modify public API.
- Do not change approved SPEC or ADR.
- Do not implement additional features.

## 11. Next Allowed Action
- Submit test suite for independent review.
```

---

## 14. PROJECT_STATE.yaml — trạng thái dự án

### 14.1. Mục đích

`PROJECT_STATE.yaml` phản ánh **trạng thái hiện tại**, không phải lịch sử đầy đủ. Tệp này phải được cập nhật sau mỗi giai đoạn quan trọng và tham chiếu đến tài liệu nguồn.

Lịch sử quyết định, phê duyệt, lần triển khai và xác minh vẫn phải nằm trong tài liệu định danh tương ứng.

### 14.2. Mẫu PROJECT_STATE.yaml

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
  design: DESIGN-TX-014-v1

execution:
  status: in_progress
  completed_steps:
    - requirement
    - architecture
    - specification
    - design
    - implementation
  pending_steps:
    - independent_test_review
    - integration_test
    - verification

restrictions:
  - no_unapproved_feature
  - no_architecture_change
  - no_public_api_change

last_candidate_commit: abc123
last_verified_commit: null
last_verification_report: null
updated_at: "2026-11-19T15:30:00+07:00"
```

### 14.3. Quy tắc cập nhật

- Không ghi `last_verified_commit` nếu commit chưa được xác minh.
- Không ghi task `completed` khi mới hoàn thành viết mã.
- Approval status phải phản ánh Approval Record hiện hành.
- Khi chuyển task hoặc phiên, cập nhật `current_task`, `current_stage` và các bước còn lại.
- Không sao chép toàn bộ lịch sử vào file này; dùng ID để tham chiếu.

---

## 15. Incident và Bug Fix Policy

### 15.1. Khi phát hiện bug

Bug được xử lý như một thay đổi có kiểm soát, không phải lý do để sửa mã tùy tiện ngoài quy trình.

Quy trình mặc định:

1. Tạo Incident Report tại `docs/incidents/INC-YYYY-MM-DD-NNN.md` khi sự cố cần được ghi nhận.
2. Ghi nhận tác động, điều kiện tái hiện, phạm vi ảnh hưởng và mức độ khẩn cấp.
3. Tạo REQ cho hành vi cần khôi phục hoặc thay đổi.
4. Tạo/cập nhật SPEC mô tả hành vi đúng sau khi sửa.
5. Đánh giá ADR/SFMECA nếu có ảnh hưởng kiến trúc hoặc rủi ro đáng kể.
6. Tạo TASK trong phạm vi được phê duyệt.
7. Viết test tái hiện lỗi và các tình huống Happy/Related/Edge/Conflict phù hợp.
8. Independent Review test và thay đổi cần thiết.
9. Tạo candidate commit và VERIFY.
10. Cập nhật Incident Report, Manifest và PROJECT_STATE.

### 15.2. Hotfix khẩn cấp

Nếu dự án có quy trình hotfix, quy trình đó phải được định nghĩa trước trong governance của dự án. Hotfix không có nghĩa là bỏ truy nguyên hoặc bỏ xác minh.

Tối thiểu phải ghi:

- Lý do khẩn cấp và người cho phép.
- Phạm vi thay đổi được phép.
- Git SHA.
- Kiểm tra tối thiểu đã chạy và phần chưa thể kiểm tra.
- Rủi ro còn lại và thời hạn hoàn tất review/xác minh bổ sung.

Không tự tạo quyền hotfix chỉ vì agent đánh giá rằng thay đổi là nhỏ hoặc cần thiết.

### 15.3. Mẫu Incident Report

```markdown
# INC-YYYY-MM-DD-NNN — Incident Report

## 1. Summary
- Incident ID:
- Detected at:
- Reporter:
- Severity:
- Status: Open / Investigating / Mitigated / Resolved / Closed

## 2. Impact
- Affected users/components/data:
- Business/technical impact:
- Start/end time if known:

## 3. Evidence and Reproduction
- Symptoms:
- Reproduction steps:
- Logs/trace IDs:
- Expected behavior:
- Actual behavior:

## 4. Cause Analysis
- Confirmed cause:
- Suspected causes:
- Unknowns:

## 5. Mitigation / Fix
- Immediate mitigation:
- Related REQ/SPEC/ADR/TASK:
- Candidate Git SHA:

## 6. Verification
- Test IDs:
- Results and evidence:
- Remaining limitations:

## 7. Follow-up Actions
- Owner:
- Action:
- Due date:
```

---

## 16. Quản lý phiên và ngữ cảnh

### 16.1. Nguyên tắc

Không nên phụ thuộc vào việc một phiên AI duy trì được toàn bộ lịch sử hội thoại. Ngữ cảnh làm việc phải được lưu trong các tài liệu dự án có cấu trúc và có thể kiểm tra.

Khi khởi tạo phiên mới, chỉ nạp:

1. Chính sách dự án (`AGENTS.md`).
2. Trạng thái hiện tại (`PROJECT_STATE.yaml`).
3. Handoff gần nhất (`HANDOFF.md`).
4. Approval Record tương ứng.
5. Các tài liệu nguồn liên quan trực tiếp đến task.
6. Bằng chứng hoặc báo cáo cần thiết để tiếp tục.

Không cần nạp toàn bộ lịch sử hội thoại nếu các thông tin có giá trị đã được chuyển vào tài liệu dự án.

### 16.2. Điểm dừng theo sự kiện

| Sự kiện | Hành động |
|---|---|
| Hoàn thành một task độc lập | Cập nhật Manifest, VERIFY và trạng thái; kết thúc phiên nếu phù hợp |
| SPEC cần thay đổi | Dừng triển khai bị ảnh hưởng; tạo phiên bản mới và xin phê duyệt |
| ADR cần thay đổi | Dừng công việc phụ thuộc quyết định đó; đánh giá rủi ro và phê duyệt lại |
| Phát hiện yêu cầu chưa xác định | Chuyển thành đề xuất/REQ mới; không tự triển khai |
| Không thể xác minh | Đánh dấu Blocked hoặc Not Verified |
| Ngữ cảnh quá lớn hoặc bắt đầu mất tính nhất quán | Tạo Handoff và khởi tạo phiên mới |
| Chuyển từ Implementation sang Review | Dùng reviewer hoặc phiên độc lập, cung cấp tài liệu và evidence thay vì chỉ yêu cầu đọc lời tự báo cáo |
| Agent không chắc về trạng thái/nguồn tài liệu | Dừng và kiểm tra Project State, Manifest, Approval và Handoff |

### 16.3. Nén ngữ cảnh không đồng nghĩa với lược bỏ bằng chứng

Tóm tắt phiên chỉ có giá trị định hướng. Nó không thay thế:

- Nội dung REQ/ADR/SPEC đã duyệt.
- Approval Record.
- Mã nguồn test.
- Log và kết quả thực thi.
- Git SHA.
- Verification Report.

Phiên mới phải kiểm tra lại các tài liệu/bằng chứng nguồn khi cần, không coi một câu tóm tắt của phiên cũ là sự thật đã xác minh.

---

## 17. Definition of Done

Một TASK chỉ được đánh dấu hoàn thành khi đáp ứng các điều kiện áp dụng sau:

- [ ] Có REQ/SPEC/ADR/DESIGN liên quan và đúng phiên bản.
- [ ] Có Approval Record hợp lệ cho phạm vi cần phê duyệt.
- [ ] Không có thay đổi ngoài phạm vi được duyệt.
- [ ] Mã nguồn đã được commit và có Git SHA xác định.
- [ ] Danh sách file thay đổi được ghi nhận.
- [ ] Các test bắt buộc đã được thực thi trên đúng candidate commit.
- [ ] Test có Target, Expected, Actual, Assertion và Evidence.
- [ ] Bốn nhóm Happy/Related/Edge/Conflict đã được xem xét; ngoại lệ có lý do.
- [ ] Independent Review đã kiểm tra trực tiếp mã test và bằng chứng.
- [ ] Lỗi test có sẵn hoặc giới hạn chưa xử lý được ghi rõ.
- [ ] Verification Report đã được tạo và liên kết với Git SHA.
- [ ] Implementation Manifest đã được cập nhật.
- [ ] Observability/Evaluation đã được triển khai nếu thuộc phạm vi áp dụng.
- [ ] PROJECT_STATE.yaml và HANDOFF.md đã được cập nhật khi cần.
- [ ] Merge/release đã được người có thẩm quyền cho phép nếu quy trình yêu cầu.

Không phải mọi checkbox đều phù hợp với mọi loại thay đổi; những mục không áp dụng phải được ghi rõ lý do thay vì đánh dấu đạt một cách hình thức.

---

## 18. Cấu trúc thư mục khuyến nghị

Cấu trúc có thể điều chỉnh theo dự án. Mục tiêu là tìm được tài liệu theo ID và phân biệt tài liệu nguồn với bằng chứng triển khai.

```text
project/
├── AGENTS.md
├── HANDOFF.md
├── PROJECT_STATE.yaml
├── docs/
│   ├── requirements/
│   │   └── REQ-*.md
│   ├── adr/
│   │   └── ADR-*.md
│   ├── risk/
│   │   └── SFMECA-*.md
│   ├── specs/
│   │   └── SPEC-*.md
│   ├── designs/
│   │   └── DESIGN-*.md
│   ├── test-design/
│   │   ├── unit/
│   │   └── integration/
│   ├── approvals/
│   │   └── APR-*.yaml
│   ├── tasks/
│   │   └── TASK-*.md
│   ├── implementations/
│   │   └── IMP-*.yaml
│   ├── verification/
│   │   └── VERIFY-*.md
│   ├── incidents/
│   │   └── INC-*.md
│   └── eval/
│       └── reports/
├── data/
│   └── eval/
│       └── golden_set.jsonl
├── src/
└── tests/
```

Không bắt buộc tạo mọi thư mục ngay từ đầu. Chỉ tạo khi dự án có tài liệu tương ứng; không để thư mục rỗng trở thành mục tiêu hình thức.

---

## 19. Checklist vận hành

### 19.1. Trước khi triển khai

- [ ] Đã xác định REQ và phạm vi.
- [ ] Đã có SPEC Draft/Baseline phù hợp.
- [ ] ADR và SFMECA đã được xử lý nếu có quyết định kiến trúc.
- [ ] Rủi ro cao đã có mitigation được chấp nhận.
- [ ] DESIGN và test design đã đủ rõ.
- [ ] Approval Record khớp đúng phiên bản/hash.
- [ ] Agent/developer hiểu rõ những gì được phép và không được phép thay đổi.

### 19.2. Trong khi triển khai

- [ ] Bám đúng TASK và phạm vi duyệt.
- [ ] Không tự thay đổi REQ/ADR/SPEC đã Approved.
- [ ] Ghi lại thay đổi ngoài dự kiến và xin quyết định khi cần.
- [ ] Test đúng target và có assertion đo lường được.
- [ ] Không che giấu lỗi hoặc kết quả chưa xác minh.

### 19.3. Trước khi đóng task

- [ ] Candidate Git SHA đã được cố định.
- [ ] Test bắt buộc đã chạy trên đúng SHA.
- [ ] Independent Review đã hoàn tất.
- [ ] VERIFY có Expected, Actual và Evidence.
- [ ] Manifest liên kết đầu vào, approval, đầu ra và report.
- [ ] Trạng thái Project State/Handoff được cập nhật.
- [ ] Cổng merge/release đã được đáp ứng.

---

## 20. Các anti-pattern cần tránh

| Anti-pattern | Vì sao không chấp nhận | Cách xử lý |
|---|---|---|
| Viết code trước khi xác định yêu cầu | Không có căn cứ để đánh giá đúng/sai | Tạo REQ/SPEC phù hợp trước khi triển khai |
| AI tự mở rộng tính năng | Vượt phạm vi và tạo thay đổi không được duyệt | Dừng, tạo đề xuất mới và xin approval |
| AI tự duyệt ADR/SPEC | Không có phân tách trách nhiệm | Dùng người hoặc quy trình phê duyệt độc lập |
| Sửa tài liệu Approved tại chỗ | Mất dấu vết baseline | Tạo phiên bản mới và phê duyệt lại |
| Test có tên đúng nhưng target sai | Tạo cảm giác an toàn giả | Review trực tiếp test code và target |
| Chỉ test Happy Path | Bỏ sót lỗi liên quan, biên và xung đột | Bao phủ bốn nhóm tình huống |
| Assertion chỉ kiểm tra “không crash” | Không chứng minh hành vi mong muốn | So sánh Expected/Actual có ý nghĩa |
| Báo Pass khi test chưa chạy | Báo cáo sai trạng thái | Dùng Not Run/Blocked/Invalid |
| Reviewer chỉ đọc báo cáo của agent | Lặp lại tuyên bố chưa được kiểm chứng | Đọc mã test, mã nguồn và evidence |
| Dùng AGENTS.md như cơ chế bảo mật | Agent vẫn có thể không tuân thủ | Bổ sung enforcement bằng quyền và CI/CD |
| Handoff chỉ tóm tắt hội thoại | Mất trạng thái, approval và bằng chứng | Bàn giao bằng ID, status, SHA, pending và restriction |
| VERIFY không gắn Git SHA | Không biết chính xác mã nào đã được kiểm tra | Xác minh candidate commit cụ thể |
| Thay mã sau VERIFY nhưng giữ report cũ | Bằng chứng không còn khớp mã nguồn | Xác minh lại SHA mới |
| Áp dụng cùng metric cho mọi hệ thống | Chỉ số không phản ánh chất lượng thực | Chọn Evaluation theo bài toán |

---

# Phụ lục A — Bộ mẫu tài liệu

Các mẫu dưới đây là điểm khởi đầu. Dự án có thể mở rộng trường dữ liệu nhưng không được bỏ các trường truy nguyên và xác minh cốt lõi.

## A1. REQ — Yêu cầu nghiệp vụ

```markdown
# REQ-XXXX-XXX — Tên yêu cầu

## 1. Thông tin chung
| Trường | Giá trị |
|---|---|
| Requirement ID | REQ-XXXX-XXX |
| Tiêu đề | ... |
| Người yêu cầu | ... |
| Người phụ trách | ... |
| Trạng thái | Draft / Proposed / Approved / Rejected |
| Ngày tạo | YYYY-MM-DD |
| Phiên bản | v1 |

## 2. Bối cảnh và vấn đề
- Bối cảnh:
- Vấn đề hiện tại:
- Bằng chứng/dữ liệu:

## 3. Mục tiêu
- Mục tiêu:
- Kết quả mong muốn:
- Chỉ số hoặc cách xác nhận:

## 4. Phạm vi
### 4.1. In Scope
- ...
### 4.2. Out of Scope
- ...

## 5. Đối tượng và use case
- Actor:
- Use case:

## 6. Yêu cầu chức năng
### RF-001: ...
- Mô tả:
- Điều kiện:
- Kết quả mong đợi:

## 7. Yêu cầu phi chức năng
### NF-001: ...
- Chỉ tiêu:
- Cách đo:

## 8. Ràng buộc và phụ thuộc
- ...

## 9. Giả định và câu hỏi mở
- ...

## 10. Acceptance Criteria
- [ ] AC-001: ...
- [ ] AC-002: ...

## 11. Related Documents
- ADR:
- SPEC:
- TASK:

## 12. Approval
- Approval ID:
- Approved by:
- Date:
```

## A2. ADR — Architecture Decision Record

```markdown
# ADR-XXXXXXX-vX — Tên quyết định

## 1. Thông tin chung
| Trường | Giá trị |
|---|---|
| ADR ID | ADR-XXXXXXX-vX |
| Requirement ID | REQ-XXXX-XXX |
| Tiêu đề | ... |
| Trạng thái | Proposed / Approved / Rejected / Superseded |
| Ngày tạo | YYYY-MM-DD |
| Người đề xuất | ... |

## 2. Problem Statement
- Vấn đề cần quyết định:
- Bối cảnh và ràng buộc:
- Các yêu cầu liên quan:

## 3. Decision Drivers
- Tiêu chí kỹ thuật:
- Tiêu chí vận hành:
- Chi phí/rủi ro:

## 4. Options Considered
| Lựa chọn | Ưu điểm | Nhược điểm | Rủi ro | Lý do chọn/không chọn |
|---|---|---|---|---|
| Option A | | | | |
| Option B | | | | |

## 5. Decision
- Phương án được chọn:
- Phạm vi áp dụng:
- Những điều không được suy diễn từ quyết định này:

## 6. Consequences
### Tích cực
- ...
### Tiêu cực / Trade-offs
- ...
### Mitigation
- ...

## 7. SFMECA
- SFMECA ID:
- Rủi ro cần xử lý trước khi duyệt:
- Mitigation plan:

## 8. Related Documents
- REQ:
- SPEC:
- DESIGN:
- TASK:

## 9. Approval
- Approval ID:
- Người phê duyệt:
- Ngày:
```

## A3. SFMECA — Phân tích rủi ro phần mềm

```markdown
# SFMECA-YYYY-MM-DD-NNN — Software Risk Analysis

## 1. Thông tin chung
| Trường | Giá trị |
|---|---|
| SFMECA ID | SFMECA-YYYY-MM-DD-NNN |
| ADR ID | ADR-XXXXXXX-vX |
| Component | Tên thành phần |
| Ngày thực hiện | YYYY-MM-DD |
| Người thực hiện | ... |
| Thang điểm | 1–5 |

## 2. Bảng phân tích rủi ro
| # | Failure Mode | Effect | Cause | S | O | D | RPN | Mitigation | Owner | Status |
|---|---|---|---|---:|---:|---:|---:|---|---|---|
| 1 | | | | | | | | | | |

RPN = Severity × Occurrence × Detection

- RPN >= 60: mitigation plan trước khi ADR được duyệt.
- RPN 30–59: mitigation trước khi SPEC chốt baseline.
- RPN < 30: ghi nhận và theo dõi phù hợp.

## 3. Mitigation Actions
| SFMECA Item | Action | Owner | Due Date | Evidence | Status |
|---|---|---|---|---|---|
| | | | | | |

## 4. Kết luận
- [ ] Có thể trình duyệt ADR.
- [ ] Chưa thể trình duyệt ADR.
- Rủi ro còn lại được chấp nhận bởi:
- Lý do:
```

## A4. SPEC — Đặc tả hành vi

```markdown
# SPEC-XXXX-XXX-vX — Tên đặc tả

## 1. Thông tin chung
| Trường | Giá trị |
|---|---|
| Spec ID | SPEC-XXXX-XXX-vX |
| Requirement ID | REQ-XXXX-XXX |
| ADR ID | ADR-XXXXXXX-vX |
| Phiên bản | vX |
| Trạng thái | Draft / Proposed / Approved |

## 2. Phạm vi hành vi
- In Scope:
- Out of Scope:

## 3. Actors và Use Cases
### UC-001: ...
- Actor:
- Preconditions:
- Trigger:
- Main Flow:
- Alternative Flow:
- Postconditions:

## 4. Business Rules
- BR-001: ...

## 5. Input / Output / State
| Item | Type/Format | Constraint | Expected behavior |
|---|---|---|---|
| | | | |

## 6. Error Handling
| Error condition | Expected system behavior | Observable evidence |
|---|---|---|
| | | |

## 7. Non-functional Requirements
| ID | Requirement | Measurement / Acceptance |
|---|---|---|
| | | |

## 8. Acceptance Criteria
- [ ] AC-001: ...

## 9. Test Scenarios
### Happy
| Test ID | Scenario | Expected |
|---|---|---|
### Related
| Test ID | Scenario | Expected |
|---|---|---|
### Edge
| Test ID | Scenario | Expected |
|---|---|---|
### Conflict
| Test ID | Scenario | Expected |
|---|---|---|

## 10. Assumptions / Open Questions
- ...

## 11. Related Documents and Approval
- ADR:
- SFMECA:
- DESIGN:
- Approval ID:
```

## A5. DESIGN — Thiết kế kỹ thuật

```markdown
# DESIGN-XXXX-XXX-vX — Tên thiết kế

## 1. Thông tin chung
| Trường | Giá trị |
|---|---|
| Design ID | DESIGN-XXXX-XXX-vX |
| ADR ID | ADR-XXXXXXX-vX |
| SPEC ID | SPEC-XXXX-XXX-vX |
| Trạng thái | Draft / Proposed / Approved |

## 2. Design Overview
- Mục tiêu:
- Phạm vi:
- Các quyết định kế thừa:

## 3. Component Design
### Component A
- Responsibility:
- Interface:
- Dependencies:
- Failure behavior:

## 4. Data Design
- Data structures:
- Validation:
- Persistence/migration:

## 5. Control / Data Flow
- Luồng chính:
- Luồng lỗi:
- Trạng thái và concurrency:

## 6. API / Contract
| Interface | Input | Output | Error | Contract |
|---|---|---|---|---|
| | | | | |

## 7. Test Design Reference
| Test ID | Scenario | Target Module | Input | Expected |
|---|---|---|---|---|
| | | | | |

## 8. Observability / Evaluation
- Logging:
- Trace ID:
- Metrics:
- Evaluation:
- Lý do không áp dụng (nếu có):

## 9. Migration / Rollback Strategy
- ...

## 10. Risks and Open Questions
- ...
```

## A6. UT-DESIGN / IT-DESIGN — Thiết kế kiểm thử

```markdown
# <UT-DESIGN hoặc IT-DESIGN>-XXXX-vX — Test Design

## 1. References
- REQ ID:
- ADR ID:
- SPEC ID:
- DESIGN ID:

## 2. Test Scope
- Feature ID:
- Unit target hoặc Integration boundary:
- In scope:
- Out of scope:

## 3. Test Environment
- Runtime/toolchain:
- Configuration:
- Dependencies:
- Data/fixtures:

## 4. Test Cases
| Test ID | Scenario Class | Preconditions | Input | Target | Expected | Assertion |
|---|---|---|---|---|---|---|
| | Happy/Related/Edge/Conflict | | | | | |

## 5. Coverage Review
- Happy:
- Related:
- Edge:
- Conflict:
- Nhóm không áp dụng và lý do:

## 6. Independent Review
- Reviewer:
- Review date:
- Findings:
- Status:
```

## A7. Test Case — YAML

```yaml
test_id: UT-TX-014-003
requirement_id: REQ-TX-014
adr_id: ADR-TX-002-v3
spec_id: SPEC-TX-014-v2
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

actual: null

assertions:
  - "actual.transaction_state == expected.transaction_state"
  - "actual.committed_records == expected.committed_records"
  - "actual.pending_records == expected.pending_records"

evidence:
  - transaction_state_before
  - transaction_state_after
  - database_record_count

implementation_file: tests/transaction.rs
status: not_run
```

Các giá trị `actual` và `evidence` phải được cập nhật từ lần thực thi. Không điền trước một kết quả giả định rồi báo cáo như bằng chứng thực tế.

## A8. APR — Approval Record

```yaml
approval_id: APR-2026-001
status: approved

subject:
  type: implementation_scope
  task_id: TASK-TX-027

approved_inputs:
  requirement:
    id: REQ-TX-014
    version: 1
    hash: "sha256:..."
  specification:
    id: SPEC-TX-014
    version: 2
    hash: "sha256:..."
  adr:
    id: ADR-TX-002
    version: 3
    hash: "sha256:..."

scope:
  allowed:
    - implement transaction rollback
  forbidden:
    - modify public API
    - change transaction architecture

approval:
  approver: "<name-or-role>"
  role: "<authorized-role>"
  timestamp: "2026-11-19T14:00:00+07:00"
  conditions: []
  reference: "<external-approval-reference-if-any>"
```

## A9. TASK — Implementation Task

```markdown
# TASK-XXXX-XXX — Tên nhiệm vụ

## 1. Thông tin chung
| Trường | Giá trị |
|---|---|
| Task ID | TASK-XXXX-XXX |
| Implementation ID | IMP-YYYY-NNN |
| Requirement ID | REQ-XXXX-XXX |
| ADR ID | ADR-XXXXXXX-vX |
| SPEC ID | SPEC-XXXX-XXX-vX |
| DESIGN ID | DESIGN-XXXX-XXX-vX |
| Approval ID | APR-YYYY-NNN |
| Trạng thái | Todo / In Progress / Blocked / Completed |

## 2. Mục tiêu và phạm vi
- Mục tiêu:
- In Scope:
- Out of Scope:

## 3. Implementation Plan
- ...

## 4. Sub-tasks
- [ ] ...

## 5. Files / Components
- Expected changes:
- Forbidden changes:

## 6. Test Cases bắt buộc
| Test ID | Scenario | Target | Expected | Status |
|---|---|---|---|---|
| | | | | Not Run |

## 7. Review và Verification
- Independent reviewer:
- Verification Report:
- Candidate Git SHA:

## 8. Definition of Done
- [ ] Scope đúng approval.
- [ ] Test bắt buộc đã chạy.
- [ ] Independent review hoàn tất.
- [ ] VERIFY đã tạo.
- [ ] Manifest và Project State đã cập nhật.
```

## A10. VERIFY — Báo cáo xác minh

```markdown
# VERIFY-XXXX-XXX-v1 — Verification Report

## 1. Thông tin chung
| Trường | Giá trị |
|---|---|
| Verification ID | VERIFY-XXXX-XXX-v1 |
| Task ID | TASK-XXXX-XXX |
| Implementation ID | IMP-YYYY-NNN |
| Candidate Git SHA | <full-sha> |
| Ngày xác minh | YYYY-MM-DD |
| Người xác minh | ... |
| Trạng thái | Pending / Verified / Failed / Blocked |

## 2. Tóm tắt thay đổi
- ...

## 3. Môi trường và lệnh thực thi
- Environment:
- Toolchain/version:
- Commands:
- Exit codes:

## 4. Kết quả Test Cases
| Test ID | Scenario | Expected | Actual | Evidence | Status |
|---|---|---|---|---|---|
| | | | | | |

## 5. Independent Review
- Reviewer:
- Test source inspected:
- Target verified:
- Assertion reviewed:
- Execution evidence reviewed:
- Findings:
- Result:

## 6. Pre-existing Failures / Unrelated Issues
- ...

## 7. Unverified / Blocked Items
- ...

## 8. Evidence References
- Log/report/artifact:
- Commit:
- Test output:

## 9. Conclusion
- [ ] Verified
- [ ] Verified with limitations
- [ ] Not Verified
- [ ] Failed
- [ ] Blocked

Limitations and rationale:
...

## 10. Sign-off
- Independent reviewer:
- Authorized approver (if required):
- Date:
```

## A11. Observability Specification

```markdown
# OBS-SPEC-XXXX — Observability Specification

## 1. Scope
- Components:
- Request/job flow:
- Applicable environment:

## 2. Structured Logging
| Event | Required fields | Level | Output |
|---|---|---|---|
| Request received | trace_id, operation | INFO | stdout/file |
| Operation completed | trace_id, duration_ms, status | INFO | stdout/file |
| Dependency call | trace_id, dependency, duration_ms | INFO | stdout/file |
| Error | trace_id, error_code, component | ERROR | stdout/file |

## 3. Metrics
| Metric name | Type | Labels | Description |
|---|---|---|---|
| app_requests_total | Counter | status, operation | Total requests |
| app_request_duration_seconds | Histogram | operation | Request duration |
| app_errors_total | Counter | error_type | Total errors |

## 4. Tracing
- Trace ID creation:
- Propagation rules:
- Correlation with logs:

## 5. Data Restrictions
- Fields that must not be logged:
- Redaction/masking:

## 6. Non-applicable Items
- Item:
- Reason:
- Alternative diagnostic mechanism:
```

## A12. Evaluation Specification

```markdown
# EVAL-SPEC-XXXX — Evaluation Specification

## 1. Evaluation Objective
- Quality dimension:
- Business target:

## 2. Dataset
- Dataset path/version:
- Source and labeling method:
- Inclusion/exclusion rules:
- Update policy:

## 3. Metrics
| Metric | Definition | Target | Rationale |
|---|---|---:|---|
| | | | |

## 4. Evaluation Procedure
- Command/configuration:
- Environment:
- Frequency:
- Comparison baseline:

## 5. Reporting
- Report path:
- Git SHA:
- Dataset version/hash:
- Known limitations:

## 6. Acceptance Decision
- Result:
- Decision owner:
- Follow-up actions:
```

## A13. Implementation Manifest — YAML

```yaml
implementation_id: IMP-YYYY-NNN
status: in_progress

task:
  id: TASK-XXXX-XXX

agent:
  provider: "<provider>"
  model: "<model>"
  session_id: "<session-reference>"

inputs:
  requirement:
    id: REQ-XXXX-XXX
    version: 1
    hash: "sha256:..."
  specification:
    id: SPEC-XXXX-XXX
    version: 1
    hash: "sha256:..."
  adr:
    id: ADR-XXXXXXX
    version: 1
    hash: "sha256:..."
  design:
    id: DESIGN-XXXX-XXX
    version: 1
    hash: "sha256:..."
  approval:
    id: APR-YYYY-NNN
    hash: "sha256:..."

outputs:
  git_commits:
    - "<candidate-full-sha>"
  modified_files:
    - path/to/source_file
    - path/to/test_file

tests:
  suite_id: "<suite-id>"
  executed:
    - test_id: UT-XXXX-001
      status: pass
      evidence: "<evidence-reference>"
    - test_id: IT-XXXX-001
      status: not_run
      reason: "<reason>"

verification:
  report: VERIFY-XXXX-XXX-v1
  independent_review: pending

completion:
  completed_at: null
  verified_at: null
  approved_for_merge_at: null
```

---

## Lịch sử và nguyên tắc cập nhật tài liệu

Tài liệu hướng dẫn này là baseline quy trình ở cấp dự án/nhóm. Khi cập nhật:

1. Ghi rõ lý do và phạm vi thay đổi.
2. Đánh giá ảnh hưởng đến template, AGENTS.md và tài liệu dự án đang sử dụng.
3. Không âm thầm thay đổi ngưỡng rủi ro, cổng phê duyệt hoặc Definition of Done.
4. Thông báo phiên bản mới cho developer và agent.
5. Các task đang chạy phải xác định rõ tiếp tục theo baseline cũ hay chuyển sang baseline mới; không áp dụng lẫn lộn.

**Nguyên tắc cuối cùng:** AI có thể đề xuất, phân tích, thiết kế, viết mã và tự kiểm tra; nhưng quyền cho phép triển khai, quyền chấp nhận rủi ro và kết luận xác minh phải dựa trên thẩm quyền, tiêu chí và bằng chứng độc lập đã được định nghĩa trước.
