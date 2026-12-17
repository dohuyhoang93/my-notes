---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:CollectionPage"
identifier: "20261209140202"
name: "MOC - SDD và Điều phối tác nhân"
description: "Bản đồ nội dung cho cụm Spec-Driven Development (v1 → v3) và điều phối đa tác nhân: bản chuẩn nào còn hiệu lực, bản nào đã lưu trữ, và các khoảng trống kiến trúc."
about:
  - "Spec-Driven Development"
  - "Quy trình phát triển phần mềm"
  - "Điều phối đa tác nhân"
  - "Human-in-the-loop"
  - "Independent Review"
  - "Gate và Approval"
  - "Implementation Manifest"
hasPart:
  - "[[Spec-Driven Development Guide v3]]"
  - "[[Spec-Driven Development Guide v2]]"
  - "[[Spec-Driven Development RFC]]"
  - "[[Spec-Driven Development]]"
  - "[[Spec-Driven-Development]]"
  - "[[Human-in-the-loop]]"
  - "[[Independent Review]]"
  - "[[Gate và Approval]]"
  - "[[Implementation Manifest]]"
  - "[[Sử dụng LangGraph để điều phối các tác nhân]]"
  - "[[Triển khai guardrail ontology cho agent - từ slide tới code]]"
dateCreated: "2026-12-09T14:02:02+07:00"
dateModified: "2026-12-17T19:30:00+07:00"
inLanguage: "vi"
keywords:
  - moc
  - sdd
  - agent-orchestration
  - process-engineering
tags:
  - moc
  - sdd
  - agent-orchestration
  - process-engineering
creativeWorkStatus: "evergreen"
---

# MOC - SDD và Điều phối tác nhân

> [!abstract] Vì sao có MOC này
> Cụm này có **4 phiên bản của cùng một quy trình** cộng thêm một báo cáo kiến trúc điều phối. Không có MOC thì rất dễ đọc sai bản, sửa sai chỗ. Nguyên tắc: **chỉ [[Spec-Driven Development Guide v3]] còn hiệu lực**.

## 1. Trạng thái các phiên bản SDD
| Tài liệu | Vai trò | Trạng thái | Ghi chú |
|---|---|---|---|
| [[Spec-Driven Development Guide v3]] | **Bản chuẩn hiện hành** (canonical) | `evergreen` | Process-driven, review độc lập, bằng chứng truy nguyên |
| [[Spec-Driven Development Guide v2]] | Quy chuẩn lấy tài liệu làm trung tâm | `archived` | Nguồn của REQ/ADR/SFMECA/SPEC/gate |
| [[Spec-Driven Development RFC]] | Đề xuất công đoạn hóa thành process | `archived` | Ý tưởng gốc của v3 |
| [[Spec-Driven Development]] | Bản gốc: 5 câu hỏi vấn đề từ dự án Theus | `archived` | Truy vết nguồn gốc lập luận |

**Quy ước:** sửa quy trình → sửa ở v3. Ba bản cũ chỉ đọc để hiểu *vì sao* v3 có các quy định đó.

> [!note] Khái niệm và tài liệu
> [[Spec-Driven-Development]] là **khái niệm chung** (định nghĩa phương pháp, `evergreen`); [[Spec-Driven Development]] là **bản ghi gốc v1** đã `archived`. Hai tên chỉ khác dấu gạch nối — đây là di sản chuyển đổi, không phải hai phương pháp khác nhau.

### 1b. Khái niệm phương pháp (Lớp 1)

| Khái niệm | Vai trò trong quy trình | Trạng thái |
|---|---|---|
| [[Spec-Driven-Development]] | Định nghĩa chung của phương pháp: spec là nguồn sự thật | evergreen |
| [[Independent Review]] | Người/agent không tạo ra sản phẩm kiểm tra nó theo tiêu chí đã định | growing |
| [[Gate và Approval]] | Cổng chất lượng: chỉ đi tiếp khi đạt tiêu chí và được phê duyệt | growing |
| [[Implementation Manifest]] | Bản kê kiểm chứng: tệp đổi, test chạy, bằng chứng kèm theo | growing |
| [[Human-in-the-loop]] | Con người trong vòng quyết định — điểm chặn trước hành động không thể hoàn tác | growing |

## 2. Điều phối đa tác nhân
* [[Sử dụng LangGraph để điều phối các tác nhân]] — báo cáo đánh giá LangGraph cho kiến trúc **7 reviewer (OpenCode CLI) + 1 user-gate scribe (CommandCode CLI) + 8 executor (Antigravity CLI)**. Kết luận: phù hợp cao nhờ state machine, vòng revise, fan-out, interrupt/checkpoint, resume sau lỗi.
* [[Triển khai guardrail ontology cho agent - từ slide tới code]] — lớp kiểm tra tất định (cú pháp → trạng thái → ngữ nghĩa) để biến "review độc lập" từ quy ước thành cổng máy chặn được.
* Liên kết nghiệp vụ: [[Rủi ro ảo giác AI]] — lý do phải có reviewer độc lập và bằng chứng thay vì tin báo cáo của tác nhân thực thi.

## 3. Các trục lập luận xuyên suốt
1. **AI không tự báo cáo trung thực** → test phải đo lường được, review phải kiểm tra mã thật, không chỉ đọc tuyên bố.
2. **Mất ngữ cảnh giữa phiên** → HANDOFF + PROJECT_STATE thay cho tóm tắt hội thoại.
3. **Truy nguyên** → mỗi thay đổi phải tham chiếu REQ/SPEC/ADR + hash + commit SHA.
4. **Tài liệu không chứng minh công đoạn đã chạy** → phải có process, gate và review độc lập (đây là bước nhảy v2 → v3).

## 4. Đường đọc gợi ý
1. **Hiểu vấn đề gốc:** [[Spec-Driven Development]] (5 câu hỏi) → [[Spec-Driven Development Guide v2]] (quy chuẩn đầu tiên).
2. **Hiểu bước nhảy:** [[Spec-Driven Development RFC]] (vì sao tài liệu là chưa đủ) → [[Spec-Driven Development Guide v3]].
3. **Hiểu hạ tầng thực thi:** [[Sử dụng LangGraph để điều phối các tác nhân]].
4. **Hiểu lớp cưỡng chế:** [[Triển khai guardrail ontology cho agent - từ slide tới code]] (cú pháp → trạng thái → ngữ nghĩa).
5. **Liên hệ với tư duy hệ thống:** [[12 điểm đòn bẩy của Donella Meadows]] (cấp 5–6: quy tắc và luồng thông tin) — SDD thực chất là can thiệp vào cấu trúc thông tin của tổ chức.

## 5. Khoảng trống cần lấp
- [x] Đã có khái niệm Lớp 1: [[Independent Review]], [[Gate và Approval]], [[Implementation Manifest]], [[Human-in-the-loop]] — 2026-12-17.
- [ ] [[Spec-Driven Development Guide v3]] dài ~103 KB — nên tách thành các note con (mỗi phần một note) và biến v3 thành MOC kỹ thuật; khi đó `hasPart` mới phản ánh đúng cấu trúc.
- [ ] Chưa có note ghi lại **kết quả áp dụng thực tế** v3 (incident, bài học) — hiện chỉ có đề xuất, chưa có bằng chứng vận hành.
- [ ] Chưa nối **review độc lập** của SDD với **guardrail tự động** của agent loop — hiện là hai quy ước song song, chưa thành một cổng thống nhất.

## Ghi nguồn tham khảo

- **Wikipedia cơ sở:**
  - [Spec-driven development](https://en.wikipedia.org/wiki/Spec-driven_development)
  - [Process engineering](https://en.wikipedia.org/wiki/Process_engineering)
  - [Lean manufacturing](https://vi.wikipedia.org/wiki/Lean_manufacturing)

- **Nguồn bài nghiên cứu / article:**
  - [Martin Fowler – Spec-Driven Development](https://martinfowler.com/articles/spec-driven.html)
  - [OpenAI – Multi-agent orchestration](https://openai.com/research/tag/multi-agent)
  - [Clippings/Why Agentic Systems Need Ontologies] – Clipping song ngữ có block-ID (^blk-...)

- **Nguồn tài liệu trong vault:**
  - Spec-Driven Development Guide v3.md – Bản chuẩn hiện hành (canonical)
  - Spec-Driven Development Guide v2.md – Quy standard cũ
  - Spec-Driven Development RFC.md – Đề xuất cải tiến
  - _source/ – Bài viết liên quan đến SDD

## Related
* [[MOC - AI và Bản thể học]] — nền khái niệm (LLM, agent, hallucination) mà SDD cố gắng kiểm soát.
* [[MOC - Tự động hóa và Lean]] — cùng tư duy "công đoạn hóa dây chuyền", nhưng áp cho sản xuất vật lý.
* [[00 - Knowledge Dashboard]] — bảng điều khiển toàn vault.
