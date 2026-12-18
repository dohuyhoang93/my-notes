---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209150004"
name: "Spec-Driven Development"
skos:prefLabel: "Spec-Driven Development"
skos:altLabel:
  - "SDD"
skos:definition: "Phương pháp phát triển phần mềm lấy đặc tả (specification) làm nguồn sự thật: yêu cầu, quyết định kiến trúc và tiêu chí kiểm thử được viết trước, dùng để điều khiển cả người và tác nhân AI trong suốt vòng đời phát triển."
skos:inScheme: "Programming & Software Engineering"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Hệ tiên đề hình thức]]"
  - "[[Lean]]"
  - "[[Spec-Driven Development Guide v3]]"
  - "[[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]]"
dateCreated: "2026-12-09T14:52:37+07:00"
dateModified: "2026-12-18T23:16:00+07:00"
inLanguage: "vi"
keywords:
  - sdd
  - spec-driven
  - software-process
  - methodology
tags:
  - sdd
  - spec-driven
  - software-process
  - methodology
source: "https://en.wikipedia.org/wiki/Spec-driven_development"
creativeWorkStatus: "evergreen"
---

# Spec-Driven Development

## Định nghĩa cốt lõi (Definition)

**Spec-Driven Development (SDD)** là phương pháp phát triển phần mềm lấy **đặc tả (specification)** làm nguồn sự thật: yêu cầu, quyết định kiến trúc, tiêu chí kiểm thử và giới hạn hành vi được viết rõ trước, có thể kiểm chứng và truy vết, rồi dùng để điều khiển cả con người lẫn tác nhân AI trong suốt vòng đời phát triển. Thay vì để mã nguồn hay trí nhớ hội thoại quyết định "ý định thật sự là gì", SDD buộc mọi thay đổi phải chỉ ra căn cứ và bằng chứng của nó.

Trong vault, định nghĩa phương pháp nằm ở khái niệm này (`creativeWorkStatus: evergreen`); bản chuẩn hiện hành là **[[Spec-Driven Development Guide v3]]** (Process-Driven SDD: 23 process, 8 Gate, review độc lập, Implementation Manifest). Các bản [[Spec-Driven Development]] (v1), [[Spec-Driven Development Guide v2]] và [[Spec-Driven Development RFC]] đã `archived`, chỉ đọc để truy vết lịch sử.

## Trực giác & ẩn dụ

Hãy hình dung việc xây một công trình có **bản vẽ kỹ thuật, biên bản nghiệm thu và chủ đầu tư ký duyệt**. Người thi công không tự nghiệm thu phần việc của mình; kiểm tra viên độc lập đối chiếu hiện trường với bản vẽ và bằng chứng; chủ đầu tư chỉ ký cho chuyển giai đoạn khi hồ sơ đạt. Trong SDD: đặc tả là bản vẽ, executor là người thi công (có thể là người hoặc AI agent), reviewer độc lập là kiểm tra viên, Gate/Approval là chữ ký chủ đầu tư, Implementation Manifest là hồ sơ nghiệm thu kèm hash và test đã chạy.

Ẩn dụ khớp ở chỗ: làm đúng mà không có bằng chứng thì không được công nhận; thay đổi ngoài bản vẽ phải dừng và xin duyệt lại. Chỗ **chưa khớp**: phần mềm mềm dẻo hơn công trình, bản vẽ cũng là artefact có phiên bản và hash, và đổi đặc tả là chuyện bình thường — nhưng phải đổi qua revision hợp lệ, kèm đánh giá lại các đầu ra phụ thuộc, chứ không sửa lén tài liệu gốc. Vì vậy SDD v3 nhấn **process có kiểm soát** hơn là chỉ tạo ra nhiều tài liệu.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Cụ thể trong SDD |
|---|---|---|
| **Triết lý** | Đặc tả là nguồn sự thật; `Completed ≠ Verified ≠ Approved` | Có nguồn và tiêu chí trước khi làm; không tự duyệt đầu ra của mình |
| **Quy trình** | Chu kỳ thay đổi gồm các process độc lập | 23 process P01–P23, 8 Gate G1–G8, FEEDBACK, OCAP, INCIDENT |
| **Artifact** | Đầu vào/ra kiểm chứng được | REQ, ADR, SFMECA, SPEC, UT/IT Design, TASK, APR, REVIEW, VERIFY, IMP manifest |
| **Thực thi & kiểm soát** | Một executor cho mỗi run; reviewer khác executor; người có thẩm quyền ký Gate | APR giới hạn phạm vi; SHA256 và Candidate Commit; guardrail tự động bổ trợ |
| **Trong vault** | Các note nối khái niệm với tài liệu | [[MOC - SDD và Điều phối tác nhân]], [[Independent Review]], [[Gate và Approval]], [[Implementation Manifest]], [[Human-in-the-loop]] |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế: tính năng "giới hạn số lần thử đăng nhập" cho một dịch vụ nội bộ; không phải số liệu thật.)*

1. **P01-REQ:** nhóm ghi vấn đề, mục tiêu, phạm vi và tiêu chí chấp nhận cho chính sách khoá tạm sau nhiều lần đăng nhập sai.
2. **P02-REQ-REVIEW:** reviewer độc lập chỉ ra thiếu tiêu chí phân biệt tài khoản bị khoá với mật khẩu sai, để lộ tài khoản có tồn tại hay không. Tác giả sửa; **G1** được người có thẩm quyền ký.
3. **P04-ADR, P07-SFMECA:** so sánh vài phương án lưu bộ đếm (bộ nhớ trong so với cơ sở dữ liệu); ghi rủi ro khoá nhầm người dùng và cách giảm thiểu. **G2/G3** xác nhận hướng kiến trúc và chấp nhận rủi ro còn lại.
4. **P10-SPEC, P13-TEST-DESIGN:** SPEC viết rõ cả hành vi phải làm và hành vi bị cấm; Test Design gắn từng tiêu chí với test case. **G4/G5** chốt baseline.
5. **P16-TASK → P18-G6 (APR) → P19-IMPLEMENT:** executor chỉ được sửa các file trong phạm vi APR, tạo Candidate Commit và ghi Implementation Manifest.
6. **P20-IMPLEMENT-REVIEW:** reviewer mở trực tiếp mã và test, phát hiện một test bị bỏ qua nhưng manifest ghi "đạt"; verdict chặn Gate. Executor sửa và chạy lại. **P22 Final QA → P23-G8** mới là điểm quyết định merge/release.

Điều cốt lõi: ở bước 6, review bắt được một tuyên bố "xanh" thiếu bằng chứng. Không có bước review độc lập và bằng chứng, "spec đã duyệt" vẫn không bảo đảm code đúng.

## So sánh & phân biệt

| Tiêu chí | **SDD** | **TDD** | **Big Design Up Front / Waterfall** | **Prompt tự phát (vibe coding)** |
|---|---|---|---|---|
| Nguồn sự thật | Đặc tả có version, kèm bằng chứng | Ca kiểm thử viết trước | Thiết kế chi tiết ban đầu | Hội thoại và trí nhớ phiên |
| Trọng tâm | Process có kiểm soát + đặc tả | Thiết kế test dẫn dắt code | Tài liệu hoành tráng một lần | Sinh code nhanh, sửa theo phản xạ |
| Review/phê duyệt | Bắt buộc độc lập, có Gate | Thường qua test tự động | Thường theo tài liệu | Không có cấu trúc |
| Điểm mạnh | Truy nguyên, kiểm chứng, phù hợp người–agent | Hồi quy hành vi | Cố định phạm vi | Tốc độ khám phá |
| Rủi ro chính | Quan liêu nếu lạm dụng Gate | Test đúng nhưng code sai thiết kế | Cứng nhắc khi yêu cầu đổi | Ảo giác, trôi phạm vi, thiếu bằng chứng |

Cần phân biệt thêm: SDD **không đồng nghĩa** "viết tài liệu cho đủ". Điểm nhấn của v3 là một công đoạn chỉ hoàn thành khi process, review độc lập, Gate (nếu có) và bàn giao đều đạt — chứ không phải khi đã có file tài liệu. SDD cũng gần [[Lean]] ở chỗ coi trọng chuẩn công việc và luồng giá trị, nhưng đối tượng ở đây là artefact phần mềm và trách nhiệm giữa người với tác nhân AI.

## Ứng dụng trong vault & thực tế

- **Quản trị wiki này:** vault dùng mô hình registry + policy + script để kiểm chứng: registry lĩnh vực, luật P-01..P-04, lệnh `audit`/`gate` và output sinh tự động trong `_system/generated/` thay cho tuyên bố bằng lời. Đây là cùng tinh thần "bằng chứng có thể tái lập".
- **Điều phối tác nhân AI:** [[Sử dụng LangGraph để điều phối các tác nhân]] cho thấy cách ghép executor/reviewer/state machine; [[Triển khai guardrail ontology cho agent - từ slide tới code]] bổ sung lớp kiểm tra tất định trước hành động có hệ quả.
- **Vì sao cần review độc lập:** [[Rủi ro ảo giác AI]] — báo cáo của tác nhân không tự chứng minh kết quả; phải test thật và bằng chứng thật.
- **Liên kết sản xuất:** [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]] như ví dụ áp dụng tư duy chuẩn hoá – kiểm chứng vào dây chuyền vật lý.
- **Nguồn lý luận:** [[Hệ tiên đề hình thức]] gợi liên hệ giữa đặc tả chặt và hệ tiên đề; một đặc tả tốt cần rõ ràng, nhất quán và đủ để kiểm tra.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Nhầm SDD với waterfall:** v3 cho phép lặp qua FEEDBACK trong chu kỳ; điều bắt buộc là thay đổi phải có căn cứ và được duyệt lại, không phải làm một lần cho xong.
- **Tin rằng có spec là đủ:** [[AGENTS.md]] hay prompt chỉ là policy, không phải cơ chế cưỡng chế; cần test, review và quyền hạn rõ ràng.
- **Đánh tráo trạng thái:** `Completed` (đã làm) không bằng `Verified` (chứng minh bằng bằng chứng), và cả hai không tự cấp quyền `Released`.
- **Tự review hoặc tự ký Gate:** phá vỡ chính mục tiêu độc lập; reviewer phải khác executor và không tự duyệt.
- **Đọc nhầm phiên bản:** chỉ [[Spec-Driven Development Guide v3]] còn hiệu lực; các bản archived chỉ để hiểu lịch sử.

Câu hỏi tự kiểm: (1) Artifact nào là nguồn sự thật cho thay đổi này, phiên bản/hash nào? (2) Reviewer có thật sự độc lập và căn cứ trực tiếp vào bằng chứng không? (3) Mỗi tuyên bố "đạt" có output từ lệnh/test có thể chạy lại không? (4) Thay đổi có vượt APR hoặc tự mở rộng phạm vi không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept của lĩnh vực `Programming & Software Engineering`)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Hệ tiên đề hình thức]], [[Lean]], [[Spec-Driven Development Guide v3]], [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa]]

## Liên kết trong vault

- [[Spec-Driven Development Guide v3]]
- [[Spec-Driven Development Guide v2]]
- [[Spec-Driven Development RFC]]
- [[Spec-Driven Development]]
- [[Independent Review]]
- [[Gate và Approval]]
- [[Implementation Manifest]]
- [[Human-in-the-loop]]
- [[MOC - SDD và Điều phối tác nhân]]
- [[Sử dụng LangGraph để điều phối các tác nhân]]
- [[Triển khai guardrail ontology cho agent - từ slide tới code]]
- [[Rủi ro ảo giác AI]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Wikipedia:** [Spec-driven development](https://en.wikipedia.org/wiki/Spec-driven_development) – Định nghĩa tổng quan và lịch sử.
- **Article chính:** Martin Fowler – [Spec-Driven Development](https://martinfowler.com/articles/spec-driven.html) – Phân tích so sánh với Test-Driven Development.
- **Kết nối trong vault:** [[Hệ tiên đề hình thức]] (cơ sở lý luận), [[Spec-Driven Development Guide v3]] (bản chuẩn hiện hành), [[Quy trình tối ưu hóa dây chuyền sản xuất bằng Lean và Tự động hóa|quy trình tối ưu hóa dây chuyền]] (áp dụng cho manufacturing).
