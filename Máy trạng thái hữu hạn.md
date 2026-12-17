---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261209160006"
name: "Máy trạng thái hữu hạn"
skos:prefLabel: "Máy trạng thái hữu hạn"
skos:altLabel:
  - "Finite-State Machine"
  - "FSM"
  - "Finite Automaton"
skos:definition: "Mô hình tính toán gồm tập trạng thái hữu hạn, tập sự kiện đầu vào và hàm chuyển trạng thái; dùng để mô hình hóa vòng đời nghiệp vụ và chặn hành động sai thứ tự."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Hệ thống hình thức]]"
skos:narrower:
  - "[[Đồng thuận phân tán]]"
  - "[[Event Sourcing]]"
  - "[[Replicated state machine]]"
skos:related:
  - "[[AI-Agent]]"
  - "[[Logic toán học]]"
  - "[[Sử dụng LangGraph để điều phối các tác nhân]]"
dateCreated: "2026-12-09T16:05:00+07:00"
dateModified: "2026-12-17T19:00:00+07:00"
inLanguage: "vi"
keywords:
  - fsm
  - state-machine
  - workflow
  - agent-loop
tags:
  - fsm
  - state-machine
  - workflow
  - agent-loop
source: "https://en.wikipedia.org/wiki/Finite-state_machine"
creativeWorkStatus: "growing"
---

# Máy trạng thái hữu hạn

## Định nghĩa cốt lõi (Definition)

Máy trạng thái hữu hạn (FSM) là bộ năm `(Q, Σ, δ, q₀, F)`:

- `Q` — tập trạng thái hữu hạn,
- `Σ` — tập sự kiện đầu vào,
- `δ: Q × Σ → Q` — hàm chuyển trạng thái,
- `q₀` — trạng thái khởi đầu,
- `F` — tập trạng thái kết thúc.

Với agent, FSM là cách **hợp pháp hóa hành động theo thứ tự**: không phải hành động nào đúng cú pháp cũng đúng ở trạng thái hiện tại.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Hệ thống hình thức]]
* **Khái niệm hẹp hơn (Narrower):** [[Đồng thuận phân tán]], [[Event Sourcing]], [[Replicated state machine]]
* **Khái niệm liên quan ngang hàng (Related):** [[AI-Agent]], [[Logic toán học]], [[Sử dụng LangGraph để điều phối các tác nhân]]

## Nội dung chính

### Vòng đời đơn hàng như một FSM

```
[created] --pay--> [paid] --ship--> [shipped] --refund--> [refunded]
     |                 |                 |
     +---cancel------> [cancelled] <-----+
```

Nếu agent gọi `refund` khi order đang `created`, FSM từ chối — **trước cả khi** ontology kiểm tra kiểu. Đây là lớp bảo vệ mà [[OWL]]/[[SHACL]] không làm được, vì chúng kiểm tra *tính nhất quán tĩnh*, không kiểm tra *tính hợp lệ của chuyển trạng thái*.

### Quan hệ với ontology guardrail

| Lớp | Câu hỏi trả lời | Công cụ |
|---|---|---|
| Cú pháp | Tham số có đúng kiểu? | Pydantic / JSON Schema |
| Trạng thái | Hành động có hợp lệ ở trạng thái này? | **FSM** |
| Ngữ nghĩa tĩnh | Dữ liệu có khớp ràng buộc miền? | [[SHACL]] / [[OWL]] |

Ba lớp bổ sung nhau; thiếu FSM thì một refund "hợp lệ về kiểu và ngữ nghĩa" vẫn có thể xảy ra sai thời điểm.

### FSM và event sourcing

FSM chỉ mô tả **trạng thái hiện tại**. Để trả lời "order này đã từng refund chưa", cần thêm **event log** (event sourcing): mỗi hành động là một event bất biến, trạng thái được dựng lại bằng cách replay. Kết hợp FSM + event log cho phép kiểm tra cả *thứ tự* lẫn *lịch sử*.

### Trong điều phối đa tác nhân

[[Sử dụng LangGraph để điều phối các tác nhân]] dùng state machine làm cơ chế điều phối: mỗi node là một trạng thái, mỗi cạnh là một chuyển tiếp có điều kiện. Đây là ứng dụng FSM ở tầng orchestration, không chỉ tầng dữ liệu.

## Ghi nguồn

- **Wikipedia:** [Finite-state machine](https://en.wikipedia.org/wiki/Finite-state_machine) — định nghĩa, phân loại.
- **Bài giảng:** [Automata theory](https://en.wikipedia.org/wiki/Automata_theory).
- **Kết nối trong vault:** [[Hệ thống hình thức]] (nền), [[Sử dụng LangGraph để điều phối các tác nhân]] (ứng dụng), [[AI-Agent]] (đối tượng kiểm soát).

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
