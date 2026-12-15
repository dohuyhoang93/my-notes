---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:TechArticle"
identifier: "20261209160100"
name: "Triển khai guardrail ontology cho agent - từ slide tới code"
alternateName:
  - "Deterministic Ontology Guardrails for Agents"
genre: "Artificial Intelligence & LLM"
about:
  - "Ontology (tin học)"
  - "Đồ thị tri thức"
  - "Neurosymbolic AI"
  - "AI Agent"
  - "SHACL"
  - "OWL"
  - "RDFS"
  - "RDF"
isPartOf:
  - "[[MOC - AI và Bản thể học]]"
mentions:
  - "[[Ontology (tin học)]]"
  - "[[Đồ thị tri thức]]"
  - "[[Neurosymbolic-AI]]"
  - "[[AI-Agent]]"
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[SHACL]]"
  - "[[OWL]]"
  - "[[RDFS]]"
  - "[[RDF]]"
  - "[[Giả định thế giới đóng]]"
  - "[[Máy trạng thái hữu hạn]]"
  - "[[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]]"
dateCreated: "2026-12-09T16:10:00+07:00"
dateModified: "2026-12-15T16:00:11+07:00"
inLanguage: "vi"
keywords:
  - guardrail
  - ontology-validation
  - shacl
  - owl
  - agent-loop
  - deterministic-validation
tags:
  - guardrail
  - ontology-validation
  - shacl
  - owl
  - agent-loop
  - deterministic-validation
source: "https://ai.engineer/talks/Sir59K8ZDPU-ontologies-for-agentic-systems?view=notes#slide-chapters"
creativeWorkStatus: "growing"
---

# Triển khai guardrail ontology cho agent - từ slide tới code

## Overview

Bài nói của Frank Coyle dừng ở mức kiến trúc: *"agent đề xuất, ontology cho phép"*, hai cổng kiểm tra, vài tiên đề OWL mẫu. Nhưng để chạy được trong production cần trả lời những câu mà slide không trả lời: nạp ontology ở đâu, kiểm tra cái gì, kiểm tra bao nhiêu, xử lý trạng thái thế nào, và khi vi phạm thì làm gì.

Note này chuyển kiến trúc đó thành **một lớp mã tất định ba tầng**: cú pháp → trạng thái → ngữ nghĩa, với nguyên tắc trung tâm: **nạp ontology một lần, kiểm tra delta mỗi vòng lặp, không quét toàn đồ thị**.

> [!info] Vị trí trong vault
> Đây là phần triển khai của lập luận trong [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]]. Đọc trước để nắm vấn đề; đọc note này để biết cách làm.

## 1. Ba tầng kiểm tra, không phải hai

Bài nói nhấn mạnh hai cổng: Pydantic (input) và ontology (output). Thực tế cần **ba tầng**, vì giữa "đúng kiểu" và "đúng ngữ nghĩa" còn một khoảng trống: **đúng thứ tự thời gian**.

| Tầng | Câu hỏi | Công cụ | Ví dụ bắt lỗi |
|---|---|---|---|
| 1. Cú pháp | Tham số có đúng shape/type? | Pydantic, JSON Schema | `refund(amount="abc")` |
| 2. Trạng thái | Hành động có hợp lệ ở trạng thái hiện tại? | [[Máy trạng thái hữu hạn]] + event log | Refund khi order còn `created` |
| 3. Ngữ nghĩa | Dữ liệu có khớp ràng buộc miền? | [[SHACL]] (closed-world), [[OWL]] (nhất quán) | Refund lần hai, trạng thái bịa |

Thiếu tầng 2, một lệnh refund "đúng kiểu, đúng ràng buộc" vẫn có thể xảy ra sai thời điểm. Thiếu tầng 3, một lệnh refund đúng thời điểm vẫn có thể trả tiền cho sai người.

## 2. Nguyên tắc: bounded, không brute-force

Đây là chỗ dễ hiểu sai nhất. **Không quét toàn bộ schema mỗi lần sinh token.** Cách đúng:

```
compile-time:  nạp TBox (classes, properties, axioms, shapes) → index theo target class
runtime:       mỗi vòng lặp chỉ sinh ra một delta ABox nhỏ
               → tra shape/axiom liên quan tới các class trong delta
               → validate delta + dữ liệu trạng thái liên quan
               → commit hoặc reject
```

| Cách sai | Cách đúng |
|---|---|
| Duyệt mọi triple trong graph mỗi lần | Chỉ kiểm tra **delta** (triple mới) |
| Kiểm tra từng token sinh ra | Kiểm tra **hành động đã parse** thành triple/JSON |
| Nạp lại ontology mỗi request | Nạp một lần, cache theo phiên bản |
| Chạy OWL DL đầy đủ trong loop | Dùng OWL RL hoặc SHACL cho phần nóng |

Bài gốc cũng nói rõ: guardrail là **bounded set of rules**, không cần scale cho toàn thế giới ([[Clippings/Why Agentic Systems Need Ontologies#^blk-guardrail]], [[Clippings/Why Agentic Systems Need Ontologies#^blk-loop-breaks]]). "Bounded" ở đây là bounded **phạm vi miền**, không phải bounded **số lần quét**.

## 3. Kiến trúc tham chiếu

```
┌─────────────────────────────────────────────────────┐
│ LLM (xác suất)                                      │
│   sinh tool call / JSON / triple ứng viên           │
└──────────────────────┬──────────────────────────────┘
                       ▼
┌─────────────────────────────────────────────────────┐
│ TẦNG 1 — Cú pháp: Pydantic / JSON Schema            │
│   sai → trả lỗi cho LLM tự sửa                      │
└──────────────────────┬──────────────────────────────┘
                       ▼
┌─────────────────────────────────────────────────────┐
│ TẦNG 2 — Trạng thái: FSM + event log                │
│   sai thứ tự → reject                               │
└──────────────────────┬──────────────────────────────┘
                       ▼
┌─────────────────────────────────────────────────────┐
│ TẦNG 3 — Ngữ nghĩa: SHACL validator (+ OWL reasoner)│
│   staging graph = delta + trạng thái liên quan      │
│   vi phạm → reject / repair / escalate              │
└──────────────────────┬──────────────────────────────┘
                       ▼
              commit (side effect) hoặc human review
```

Điểm mấu chốt: **agent không ghi trực tiếp**. Nó chỉ tạo *đề xuất*; mọi thay đổi bền vững đi qua cổng. Đây là điều kiện để "reject" luôn an toàn ([[Clippings/Why Agentic Systems Need Ontologies#^blk-two-gates]], [[Clippings/Why Agentic Systems Need Ontologies#^blk-side-effect-free]]).

## 4. Mã giả: vòng lặp có ba cổng

```python
from pydantic import BaseModel, ValidationError
from rdflib import Graph
from pyshacl import validate

class RefundCall(BaseModel):
    order_id: str
    amount: float
    reason: str

def run_agent_turn(call, state, shapes_graph, ontology_graph):
    # ── Tầng 1: cú pháp ─────────────────────────────
    try:
        req = RefundCall(**call.args)
    except ValidationError as e:
        return {"verdict": "repair", "errors": e.errors()}

    # ── Tầng 2: trạng thái ──────────────────────────
    if not state.can_transition(req.order_id, "refund"):
        return {"verdict": "reject", "reason": "invalid_state_transition"}

    # ── Tầng 3: ngữ nghĩa ───────────────────────────
    delta = build_delta(req, state)          # chỉ triple mới
    staging = state.snapshot() + delta       # đủ ngữ cảnh liên quan
    conforms, report, _ = validate(
        staging,
        shacl_graph=shapes_graph,            # nạp một lần, cache
        ont_graph=ontology_graph,            # TBox, nạp một lần
        inference="rdfs",                    # suy diễn nhẹ
    )
    if not conforms:
        return {"verdict": "repair", "report": report}

    return {"verdict": "commit", "delta": delta}
```

Ba điểm cần chú ý trong code:

1. `state.snapshot()` chỉ lấy **dữ liệu liên quan** (order, refund cũ), không phải toàn graph.
2. `inference="rdfs"` đủ cho hầu hết kiểm tra typing; OWL DL đầy đủ quá chậm cho mỗi vòng lặp.
3. `verdict` có ba giá trị, không phải hai: `commit` / `repair` / `reject`. `repair` đưa báo cáo vi phạm lại cho LLM; `reject` leo thang lên người.

## 5. Shape SHACL cho Order/Refund

```turtle
@prefix sh:  <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix :    <https://example.org/shop#> .

:OrderShape a sh:NodeShape ;
  sh:targetClass :Order ;
  sh:property [
    sh:path :status ;
    sh:in ( :paid :shipped :refunded ) ;
    sh:minCount 1 ;
    sh:maxCount 1 ;
  ] ;
  sh:property [
    sh:path :refunded ;
    sh:maxCount 1 ;
    sh:class :Refund ;
  ] .

:RefundShape a sh:NodeShape ;
  sh:targetClass :Refund ;
  sh:property [
    sh:path :refundedOrder ;
    sh:minCount 1 ;
    sh:maxCount 1 ;
    sh:class :Order ;
  ] ;
  sh:property [
    sh:path :amount ;
    sh:datatype xsd:decimal ;
    sh:minExclusive 0 ;
  ] .

:CustomerShape a sh:NodeShape ;
  sh:targetClass :Customer ;
  sh:not [ sh:class :SupportRep ] .   # buyer không thể là support rep
```

Shape này bắt đúng ba lỗi trong bài: refund hai lần, trạng thái bịa, và trả tiền sai đối tượng ([[Clippings/Why Agentic Systems Need Ontologies#^blk-owl-rules]], [[Clippings/Why Agentic Systems Need Ontologies#^blk-concrete-errors]]).

## 6. Vì sao SHACL, không chỉ OWL

| | [[OWL]] | [[SHACL]] |
|---|---|---|
| Giả định | Open-world | [[Giả định thế giới đóng]] |
| Thiếu field | "Chưa biết" | Vi phạm ngay |
| Kết quả | Nhất quán / mâu thuẫn | Báo cáo vi phạm cụ thể |
| Chi phí | Cao, tùy profile | Thấp, chạy mỗi vòng |

OWL trả lời *"đồ thị có mâu thuẫn logic không"*; SHACL trả lời *"dữ liệu này có đúng shape không"*. Guardrail cần câu trả lời thứ hai. Dùng OWL cho TBox và các ràng buộc suy diễn, dùng SHACL cho cổng chặn.

## 7. Xử lý trạng thái: FSM + event sourcing

[[Máy trạng thái hữu hạn]] quyết định **hành động nào hợp lệ ở trạng thái nào**. Event log quyết định **đã từng xảy ra gì**.

```python
TRANSITIONS = {
    ("created",   "pay"):    "paid",
    ("paid",      "ship"):   "shipped",
    ("shipped",   "refund"): "refunded",
    ("paid",      "refund"): "refunded",
    ("created",   "cancel"): "cancelled",
}

def can_transition(current, action):
    return (current, action) in TRANSITIONS
```

Khi cần kiểm tra "order đã refund chưa", không đọc cờ `refunded = true` (có thể bị ghi đè), mà **replay event log** hoặc truy vấn số lượng event `Refunded` cho order đó. Đây là phần bài nói chưa triển khai, và cũng là nơi nhiều hệ thống agent thất bại: ontology đúng nhưng trạng thái sai.

## 8. Vòng phản hồi: flag → reject → repair

| Kết quả | Khi nào | Hành động |
|---|---|---|
| `accept` | Không vi phạm | Commit delta |
| `repair` | Vi phạm sửa được | Trả báo cáo cho LLM, giới hạn số lần thử |
| `reject` | Vi phạm nghiêm trọng / lặp lại | Chặn, ghi log, escalate |
| `escalate` | Không chắc chắn / rủi ro cao | Human-in-the-loop |

Giới hạn số vòng `repair` (ví dụ 3) để tránh đúng lỗi mà bài nói cảnh báo: agent gọi tool hỏng 400 lần trong 5 phút ([[Clippings/Why Agentic Systems Need Ontologies#^blk-loop-breaks]]). Không có giới hạn thì guardrail trở thành máy khuếch đại chi phí token.

## 9. Năm sai lầm thường gặp

1. **Kiểm tra token thay vì kiểm tra hành động.** Token hợp lệ không có nghĩa là hành động hợp lệ.
2. **Quét toàn schema mỗi lần.** Chậm, tốn kém, không cần thiết — chỉ kiểm tra delta.
3. **Dùng schema.org/SKOS làm hàng rào logic.** Chúng là từ vựng, không có cardinality/disjointness. Phải thêm SHACL/OWL.
4. **Bỏ qua trạng thái.** Ontology tĩnh không biết order đã refund chưa; cần FSM + event log.
5. **Không test chính ontology.** Ontology sai tạo ra "tất định nhưng sai". Cần bộ anti-pattern test: mỗi lỗi đã biết phải có một shape bắt được.

## 10. Checklist triển khai

- [ ] Xác định miền bounded: thực thể nào, hành động nào, trạng thái nào.
- [ ] Viết TBox tối thiểu bằng [[RDFS]]/[[OWL]] (class, property, domain/range).
- [ ] Viết shape [[SHACL]] cho từng hành động có side effect.
- [ ] Viết [[Máy trạng thái hữu hạn]] cho vòng đời thực thể.
- [ ] Cài event log để replay trạng thái.
- [ ] Đặt ba cổng trong vòng lặp, agent không ghi trực tiếp.
- [ ] Giới hạn số vòng repair, có escalate.
- [ ] Bộ test anti-pattern: mỗi lỗi lịch sử → một test case.

## Related Notes & Concepts

- [[Phân tích bài trình bày Why Agentic Systems Need Ontologies theo khung Paul-Elder]] — lập luận gốc và các block-ID trích dẫn.
- [[Neurosymbolic-AI]] — khung "agent đề xuất, ontology cho phép".
- [[AI-Agent]] — đối tượng được kiểm soát.
- [[Ontology (tin học)]] → [[Đồ thị tri thức]] → [[RDF]] → [[RDFS]] → [[OWL]] → [[SHACL]] — chuỗi công cụ.
- [[Giả định thế giới đóng]] — nền lý thuyết của validation.
- [[Máy trạng thái hữu hạn]] — tầng kiểm tra thứ tự.
- [[Sử dụng LangGraph để điều phối các tác nhân]] — FSM ở tầng orchestration.

> [!info]- Đặc tả JSON-LD của tài liệu này
> ```json-ld
> {
>   "@context": {
>     "schema": "https://schema.org",
>     "skos": "http://w3.org"
>   },
>   "@type": "schema:TechArticle",
>   "@id": "urn:obsidian:note:20261209160100",
>   "name": "Triển khai guardrail ontology cho agent - từ slide tới code",
>   "genre": "Artificial Intelligence & LLM",
>   "about": ["Ontology (tin học)", "Đồ thị tri thức", "Neurosymbolic AI", "AI Agent", "SHACL", "OWL", "RDFS", "RDF"]
> }
> ```

## Ghi nguồn

- **W3C – SHACL:** <https://www.w3.org/TR/shacl/> — đặc tả shape và validation report.
- **W3C – OWL 2 Profiles:** <https://www.w3.org/TR/owl2-profiles/> — chọn profile cho production.
- **W3C – RDF Schema:** <https://www.w3.org/TR/rdf-schema/> — tầng typing.
- **Wikipedia:** [Semantic Web](https://en.wikipedia.org/wiki/Semantic_Web), [Closed-world assumption](https://en.wikipedia.org/wiki/Closed-world_assumption).
- **Nguồn trong vault:** [[Clippings/Why Agentic Systems Need Ontologies]] — bài nói gốc, có block-ID (`^blk-two-gates`, `^blk-guardrail`, `^blk-reasoner-layer`).
