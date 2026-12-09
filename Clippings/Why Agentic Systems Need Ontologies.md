---
title: "Why Agentic Systems Need Ontologies"
source: "https://ai.engineer/talks/Sir59K8ZDPU-ontologies-for-agentic-systems?view=notes#slide-chapters"
author:
published:
created: 2026-12-09
description: "Frank Coyle explains how formal domain models, graph-based inference, and validation can constrain probabilistic agents before their proposed actions produce costly or…"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=Sir59K8ZDPU)

## Slide chapters Các chương

16 slide and demo groups · Timestamps are approximate.  
16 slide và các nhóm demo. Thời gian hiển thị là gần đúng.

![Title slide introducing agentic systems and ontologies, presented by Frank P. Coyle.](https://assets.ai.engineer/sites/aiecode2025/sha256/d5948415d778c51c6a6bfdaed2f53868123e62b90d2e4104a24e1e6755f3a406.webp)

Why Agentic Systems Need Ontologies  
Tại sao các hệ thống cần các ontology

Frank Coyle introduces how agents and ontologies fit together, pairing **probabilistic reasoning inside** with **logical guardrails outside**.  
Frank Coyle giải thích cách các đại lý và các ontology tương tác với nhau, kết hợp giữa suy luận xác suất bên trong và các ràng buộc logic bên ngoài. ^blk-thesis

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
AI ENGINEER WORLD'S FAIR · GRAPHS & ONTOLOGIES

Why Agentic Systems Need Ontologies

Probabilistic reasoning inside. Logical guardrails outside.

Frank P. Coyle, PhD
University of California, Berkeley

July 2, 2026
```

[0:15](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=15s)

![A quotation attributed to Sister Corita Kent introduces experimenting, building, and iterating.](https://assets.ai.engineer/sites/aiecode2025/sha256/16a4f25cbe6cc403e21074cbfbcd35c32e845fe0e83126692a350e662414a1fe.webp)

My Teaching Philosophy Triết lý giảng dạy của tôi

Coyle uses Sister Corita Kent’s Rule 6 to frame learning as making: experiment with code, **build to understand**, and treat a first attempt as a step toward the next version.  
Coyle sử dụng nguyên tắc số 6 của Sister Corita Kent để định nghĩa việc học là một quá trình thực hành: thử nghiệm với mã, xây dựng để hiểu, và coi mỗi lần thử lần đầu là một bước tiến hướng tới phiên bản tiếp theo. ^blk-teaching-philosophy

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
MY TEACHING PHILOSOPHY

Nothing is a mistake.
There's no win and no fail.
There's only make.

Sister Corita Kent · Rule 6, Some Rules for Students and Teachers (1967)
artist, educator, and nun — popularized by composer John Cage

Experiment freely
Run the code, break it, learn from what happens.

Build to understand
We learn AI by making with it — not just reading about it.

Iterate without fear
No final grade on a first attempt; only the next version.
```

[1:07](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=67s)

![A comparison of the neural lineage of agents with the symbolic lineage of ontology.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2316a0a9eb69c3de1ae9c57f62139b2ce54f8b0cb2dfa5fa09057be9d2f129e.webp)

Two Lineages Hai dòng dõi

Agents perceive, decide and act; ontologies formalize a shared conceptualization. The slide contrasts probabilistic proposals with what symbols and inference permit.  
Các tác nhân nhận biết, đưa ra quyết định và hành động; các ontology (khung khái niệm) tạo ra một sự hiểu biết chung. Hình ảnh so sánh các đề xuất dựa trên xác suất với những gì các biểu tượng và suy luận cho phép. ^blk-two-lineages

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
Two lineages
A probabilistic substrate and a symbolic one.

AGENT
the neural lineage

McCarthy (1956) — coins “artificial intelligence”
Selfridge (1959) — Pandemonium: competing “demons”
Minsky (1986) — Society of Mind

Intelligence as many autonomous entities, not one monolith.

RUSSELL & NORVIG — the rational agent
PERCEIVE → DECIDE → ACT

On a probabilistic neural net — proposes what is likely.

ONTOLOGY
the symbolic lineage

origin: the philosophy of being — what exists, and how it's categorized

Aristotle (~350 BC)
Categories — the kinds of being

Quine (1948)
“to be is to be the value of a bound variable”

Gruber (1993)
a formal spec of a shared conceptualization

Symbols + inference — declares what is permitted.
```

[2:19](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=139s)

![An agent and an ontology combine into a neurosymbolic system with formalized guardrails.](https://assets.ai.engineer/sites/aiecode2025/sha256/f769c15928831c3815712349c5b844cec7ed22d191c035b2f2a7c1bb7f77c80e.webp)

The Convergence: Neurosymbolic AI  
Sự hội nhập: Trí tuệ nhân tạo tượng trưng-tô tượng

The speaker presents neurosymbolic AI as a probabilistic agent operating within an ontology’s formal guardrails: **the agent proposes, and the ontology permits**.  
Người phát biểu trình bày AI dựa trên thần kinh và biểu tượng như một thực thể có tính xác suất, hoạt động trong khuôn khổ chính thức của một ontology (hệ tri thức). Thực thể này đề xuất, và ontology (hệ tri thức) cho phép. ^blk-neurosymbolic

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
The convergence: neurosymbolic AI
Neither lineage is enough alone — the fracture from AI's founding, finally healed.

AGENT
Probabilistic engine. Powerful but uncertain — reasons over a domain it only partly understands.
It proposes.

+

ONTOLOGY
Formalized guardrails. Trustworthy but rigid — symbols and logic over a bounded domain.
It permits.

NEUROSYMBOLIC — the probabilistic agent operating inside formalized guardrails
The agent proposes. The ontology permits. That is the synthesis.

Probabilistic reasoning inside. Logical constraints outside.
```

[4:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=261s)

![A graph connects customer, order, refund, and product entities with labeled relationships.](https://assets.ai.engineer/sites/aiecode2025/sha256/7ff446f224c8004da4e964f24ccaebb762cce1fd657a9dd7dc10f20e102e8a38.webp)

Ontology: Data as Graphs Triết lý: Dữ liệu dưới dạng đồ thị

The example models customers, orders, refunds and products as nodes. Labeled edges connect them: a customer places an order, which contains products and can be refunded.  
Các mô hình ví dụ bao gồm khách hàng, đơn hàng, hoàn tiền và sản phẩm như các nút. Các đường nối được đánh dấu cho biết mối liên hệ: một khách hàng đặt hàng, bao gồm các sản phẩm và có thể được hoàn lại. ^blk-graph-data

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
Ontology → Data as Graphs
Entities become nodes, relationships become edges, properties live inside.

Customer
name, email

Order

Refund
amount, reason

Product
sku, price

PLACED
REFUNDED
CONTAINS

nodes = entities (typed)
edges = relationships
text inside = properties
```

[5:22](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=322s)

![Top-down and bottom-up approaches meet around an example ontology, with suggested existing vocabularies to reuse.](https://assets.ai.engineer/sites/aiecode2025/sha256/63be3f8ddb755b2e8ba0b58239f106893d32cb058a3a1d770ba55a08d49a7167.webp)

How to build an ontology for your organization  
Cách xây dựng một ontology cho tổ chức của bạn

Experts can define an ontology **top down** while entities and relationships are extracted **bottom up** from documents and reviews. Existing general and domain vocabularies can optionally be reused.  
Các chuyên gia có thể xây dựng một ontology từ trên xuống, trong khi các thực thể và mối quan hệ được trích xuất từ các tài liệu và đánh giá từ dưới lên. Các từ vựng chung và chuyên ngành hiện có có thể được sử dụng tùy chọn. ^blk-build-ontology

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
How to build an ontology for your organization

Two approaches — not in conflict. Meet in the middle, and reuse what already exists.

TOP DOWN · experts define entities, properties, relations & constraints
“Expert Systems 2.0”

REUSE — general
Schema.org
Org, Person, Product
FOAF
people & organizations
Dublin Core
documents & metadata
SKOS
concepts & taxonomies

optional

Customer
PLACED
Order
REFUNDED
CONTAINS
Refund
Product

optional

REUSE — broad & domain
Wikidata
curated world entities
DBpedia
extracted from Wikipedia
FIBO
finance
GoodRelations
e-commerce

BOTTOM UP · extract from docs & reviews — NER / LLM mining
```

![Examples illustrate domain and range inference, transitive relationships, and a functional property.](https://assets.ai.engineer/sites/aiecode2025/sha256/0a2da84b5b779aa407a8ba866e9d01c3bba07de0d8049686a586013a4539eb3c.webp)

RDFS infers. OWL constrains.  
RDFS suy luận. OWL giới hạn.

RDFS infers that Bob is a teacher and Scooter a student from teaches. OWL closes an ancestor chain and infers that two values of the same subject's functional property identify one individual.  
RDFS cho rằng Bob là một giáo viên và Scooter là một học sinh, dựa trên thông tin từ teaches. OWL đóng lại một chuỗi quan hệ và suy luận rằng hai giá trị thuộc cùng một thuộc tính của một thực thể, đại diện cho một cá nhân duy nhất. ^blk-rdfs-owl

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
RDFS infers. OWL constrains.
The graph isn't a drawing — it derives facts and enforces rules.

RDFS
Domain & range → inference

teaches rdfs:domain Teacher
teaches rdfs:range  Student

Bob teaches Scooter

↓ the reasoner derives, unasked:

Bob     a Teacher
Scooter a Student

OWL
Transitive + functional

TRANSITIVE — chains close

ancestor a TransitiveProperty
Sue ancestor Mary
Mary ancestor Anne
⇒ Sue ancestor Anne

FUNCTIONAL — at most one

hasFather a FunctionalProperty
Stewie hasFather Peter
Stewie hasFather Peter_G
⇒ Peter owl:sameAs Peter_G

These derivations and constraints don't just sit in the graph — they become the guardrails an agentic loop must obey. Next: the loop, and where it goes wrong.
```

[9:11](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=551s)

![A three-part autonomous loop connects perceive, decide, and act.](https://assets.ai.engineer/sites/aiecode2025/sha256/f608b7ff34a99e3e10cee7613b600f9cb150d1255b0ac27ed061f5f9d51230b4.webp)

What about Agents?Còn về các đại lý?

An agent cycles from perception to decision to action and back. The speaker proposes using ontology derivations and constraints to help agents.  
Một hệ thống hoạt động theo vòng tuần hoàn: từ nhận thức, đến quyết định, và sau đó thực hiện hành động. Người nói đề xuất sử dụng các phép suy diễn và ràng buộc trong định nghĩa (ontology) để hỗ trợ các hệ thống này.

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
What about Agents?

We have the ontology. Now meet the thing it has to keep honest.

PERCEIVE
ACT
DECIDE

an autonomous loop
```

[12:17](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=737s)

![Sequence, conditional, and loop are presented alongside two quotations about designing loops for agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/242186d6f03c7db4391a4a88e04891a512ba005ec22dab2cdb0ba92493978e13.webp)

CS keeps rediscovering the loop  
CS liên tục khám phá và tìm ra các vòng lặp

Böhm and Jacopini’s sequence, conditionals and loop form the speaker’s account of computation. He presents **iteration as the final piece**, then connects it to loops in agent design.  
Dòng chảy của Böhm và Jacopini, bao gồm các điều kiện và vòng lặp, là cơ sở cho cách giải thích về tính toán của người nói. Ông trình bày vòng lặp như là phần cuối, và sau đó liên kết nó với các vòng lặp trong thiết kế của người dùng.

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
CS keeps rediscovering the loop

BÖHM–JACOPINI (1966) — every computation needs three things

SEQUENCE
do this, then that

CONDITIONAL
if / then

LOOP
repeat until done

60 years later ↓

THE NEW PARADIGM IS THE LOOP

“My job is to write loops.”
Boris Cherny · creator of Claude Code, Anthropic

“Design loops that prompt your agents.”
Peter Steinberger · creator of OpenClaw
```

[12:25](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=745s)

![Infinite loops, goal drift, and token costs are presented as risks, with symbolic rules proposed as guardrails.](https://assets.ai.engineer/sites/aiecode2025/sha256/b2e5ac4da2299d81d4b5182c8e95b767683a525d1c66cbe98fb9b1a075158c03.webp)

The loop is where it breaks  
Điểm mà nó bị vỡ

Agent loops can run indefinitely, drift from their goals, and drive up token costs. The slide proposes **bounded symbolic rules** as guardrails around the probabilistic engine.  
Các vòng lặp của agent có thể chạy vô hạn, đi chệch khỏi mục tiêu và làm tăng chi phí của token. Đề xuất này đề xuất các quy tắc biểu tượng có giới hạn để làm "lái" cho động cơ xác suất. ^blk-loop-breaks

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
The loop is where it breaks

Unbounded iteration over a probabilistic engine — power without certainty.

Infinite loops
Goal drift
Token-cost blowups

“An agent called a broken tool 400 times in five minutes.” — documented production incident, 2026

THE OLD LESSON, REREAD

Expert systems — symbolic AI — didn't scale.
Hand-built rules couldn't cover an open world. So we abandoned them for the probabilistic engine.

But we don't need them to scale.
Only to serve as guardrails for the probabilistic engine — a bounded set of rules around an unbounded loop.
```

[13:41](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=821s)

![Pseudocode for an agent tool loop marks input validation before a tool call and ontology-based output validation afterward.](https://assets.ai.engineer/sites/aiecode2025/sha256/ce4cdf12c4fea3fa9674248ed0b95d885482303e80d50a4a7e599c2aa392bc2c.webp)

A Claude agent loop: call a tool, check stop\_reason, repeat  
Một vòng lặp của tác nhân Claude: gọi một công cụ, kiểm tra lý do dừng, lặp lại.

The loop checks whether Claude requested a tool, then runs it and adds the result to the conversation. **Pydantic checks the input** before execution; **an ontology checks the output** before it propagates.  
Vòng lặp này kiểm tra xem Claude có yêu cầu một công cụ hay không, sau đó thực hiện nó và thêm kết quả vào cuộc trò chuyện. Pydantic kiểm tra đầu vào trước khi thực hiện, và một ontology kiểm tra đầu ra trước khi nó được truyền đi. ^blk-claude-loop

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
AGENTIC LOOP ENGINEERING · the loop, and its two gates

A Claude agent loop: call a tool, check stop_reason, repeat

The model drives itself — each turn it asks for a tool or finishes. Two natural gates surround the tool call.

context_list = [user_task]     # the running memory

while True:
    resp = client.messages.create(
        model=MODEL, tools=TOOLS,
        messages=context_list)

    if resp.stop_reason == "tool_use":
        call = get_tool_call(resp)  # refund(A-91)
        # ↳ model PREDICTS tool + args;
        #   our code names the block 'call'

        # ▶ GATE 1 — validate the INPUT here

        result = run_tool(call)      # tool runs

        # ▶ GATE 2 — validate the OUTPUT here

        context_list.append(
            tool_result(call.id, result))

    else: print(resp.text); break

TWO GATES, ONE PURE TOOL

context_list — the conversation so far; the loop grows it each turn.

GATE 1 — INPUT
before the tool runs.
validate the call's shape.
Pydantic

GATE 2 — OUTPUT
after the tool runs.
validate the result's coherence.
Ontology

Same pattern both times: Pydantic guards what goes in, the ontology guards what comes out. We'll fill both gates next.
```

[14:25](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=865s)

![Three panels describe input validation, output validation, and side-effect-free agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/83c20592b53ee311aaf82a0781f09f5b43e960d2bcbb1ac120d2f2673f77b934.webp)

Two gates and a rule that makes them safe  
Hai cánh cổng và một quy tắc để đảm bảo an toàn

Pydantic checks the tool call’s structure before execution; the ontology checks the result against domain rules afterward. A **side-effect-free agent** lets the result be rejected before changes reach the world.  
Pydantic kiểm tra cấu trúc của hàm được gọi trước khi thực hiện, và ontology kiểm tra kết quả đối với các quy tắc miền sau đó. Một tác nhân không gây ra tác dụng phụ cho phép kết quả bị từ chối trước khi thay đổi được áp dụng. ^blk-two-gates

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
Two gates, and a rule that makes them safe

AGENTIC LOOP ENGINEERING · two gates, no side effects

Validate the input on the way in, the result on the way out — and keep the agent itself side-effect free.

Pre-tool check
PYDANTIC AT THE DOOR

Validate the call's INPUT — shape, types, ranges, required fields. Structural correctness, caught before execution.

PreToolUse

Post-tool check
ONTOLOGY AT THE LEDGER

Validate the RESULT against domain rules — cardinality, roles, world-state coherence. Caught before it propagates.

PostToolUse

Functional discipline
PURE AGENT, NO SIDE EFFECTS

The agent computes and returns — it doesn't mutate the world mid-loop. Then post-validation is always safe to reject.

do one thing
```

[18:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1101s)

![Table pairs English rules with OWL axioms and example errors.](https://assets.ai.engineer/sites/aiecode2025/sha256/cb17db4fc5d5b3724bf17b7b5d530f8d1d45af430b4ab59e3b98a97bfc265cf4.webp)

OWL catches what prose can't pin down  
OWL có khả năng nắm bắt những điều mà văn viết không thể diễn tả

The slide pairs owl:oneOf with a fixed list of statuses to catch values such as “probably shipped.” It also presents a functional property as a check against a second refund.  
Cột này sử dụng thuộc tính "owl:oneOf" để liên kết với một danh sách các trạng thái cố định, chẳng hạn như "đã được vận chuyển". Nó cũng hiển thị một thuộc tính chức năng để kiểm tra chống lại việc hoàn tiền lần thứ hai. ^blk-owl-rules

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
OWL catches what prose can't pin down

A sentence in a spec is a hope; an OWL axiom is a rule a machine enforces.

THE RULE, IN ENGLISH | THE OWL AXIOM | THE ERROR IT CATCHES

An order can be refunded at most once.
:refunded a
owl:FunctionalProperty
A second refund on the same order — the double-payout bug.

A buyer and a support-desk employee are never the same account.
:Customer owl:disjointWith
  :SupportRep
A payout sent to the support desk instead of the buyer.

Order status is one of a fixed set — not free text.
:Status owl:oneOf
  (paid shipped refunded)
A made-up value like “probably shipped” no tool can read.

A refund must point back to an order that exists.
:refunded rdfs:domain :Order
A refund attached to the wrong kind of thing — a bad call.
```

[18:48](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1128s)

![A flow from candidate triples through ontology checking to a verdict, followed by OWL property examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/ec2a6a08d08582578d1f5117ad485272a5ba258f3a672bb19645ae6198e009e2.webp)

The reasoner as a validation layer  
"Người suy luận như một lớp kiểm tra"

A reasoner checks LLM-generated triples against an ontology, then flags, rejects or sends violations for repair. The slide illustrates checks using transitivity, inverse relations, asymmetry, disjointness and domain or range.  
Một trình kiểm lý luận sẽ kiểm tra các bộ ba được tạo ra từ mô hình ngôn ngữ lớn (LLM) so với một ontology. Sau đó, nó sẽ đánh dấu, loại bỏ hoặc gửi các trường hợp vi phạm để được sửa chữa. Hình ảnh minh họa các phương pháp kiểm tra sử dụng tính chất tương quan, phản, bất đối xứng, không giao nhau và miền/phạm. ^blk-reasoner-layer

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
The reasoner as a validation layer

The LLM emits candidate triples; a reasoner checks them against the ontology; violations are flagged, rejected, or fed back for repair.

LLM emits
candidate triples

Reasoner checks
against the ontology

Verdict
flag · reject · repair

MORE OWL PROPERTY CHARACTERISTICS — each enables a consistency check

owl:TransitiveProperty
P(a,b) ∧ P(b,c) → P(a,c)
partOf, ancestorOf — validates that chained claims stay consistent.

owl:inverseOf
hasParent ≡ inverse of hasChild
an assertion one way implies the other — cross-checks both directions.

owl:Symmetric / Asymmetric
siblingOf sym; parentOf asym
asymmetry catches contradictions: A parentOf B ∧ B parentOf A.

owl:propertyDisjointWith
parentOf disjoint siblingOf
the same pair can't hold both relations — flags a category error.

Domain / range typing
rdfs:domain · rdfs:range
the endpoints must be the right kinds — catches malformed links.
```

[20:00](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1200s)

![RDFS supplies vocabulary and OWL adds inference for declared constraints.](https://assets.ai.engineer/sites/aiecode2025/sha256/5c99c5e4e078533d7e928b1210fc5d505c9447d9a0c5043db64d9e4ce409a35c.webp)

The guardrail: ontologies, RDFS and OWL  
Hệ thống rào chắn: các ontology, RDFS và OWL

Coyle proposes RDFS vocabulary and OWL inference as a **bounded guardrail** around the probabilistic loop: anti-patterns identify what to forbid, and ontology constraints specify what the thing is not.  
Coyle đề xuất sử dụng từ vựng RDFS và suy luận OWL như một "hàng rào" giới hạn xung quanh vòng lặp xác suất: các mẫu tiêu cực xác định những điều cần cấm, và các ràng buộc về ontology chỉ ra những điều mà đối tượng không phải là. ^blk-guardrail

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
The guardrail: ontologies, RDFS + OWL

The bounded symbolic layer the loop is missing — declares what the engine may NOT do.

RDFS
the vocabulary

Classes, properties, domain & range — what kinds of things connect to what.

OWL
adds inference

Functional properties, cardinality, disjointness — the logic that says this is forbidden.

The anti-pattern tells you what to forbid. The ontology specifies what the thing is NOT.

Bounded, not scaled. A small set of declared constraints around the probabilistic loop — symbolic AI doing the one job it was always good at.
```

[20:17](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1217s)

![Closing slide with a message about making and the presenter's professional contact information.](https://assets.ai.engineer/sites/aiecode2025/sha256/5b089405756c7cbe930783a2d090e6a8d743e70631e82761387500fb6a678924.webp)

Thank you Cảm ơn

Coyle closes with an invitation to keep making. He named his site Code Supreme after John Coltrane’s Love Supreme and says it includes music.  
Coyle kết thúc bằng lời mời gọi tiếp tục sáng tạo. Ông đặt tên cho trang web của mình là "Code Supreme", lấy cảm hứng từ "Love Supreme" của John Coltrane, và cho biết trang web này cũng bao gồm âm nhạc.

Text in image Vui lòng cung cấp văn bản trong hình ảnh để tôi có thể dịch.
```
THANK YOU

Nothing is a mistake.
There is no win, no fail.
Only MAKE.

Frank Coyle · Dr-C · [redacted]

linkedin.com/in/frank-coyle
medium.com/@coyle_41098
@coyle_frankp
codesupreme.ai

MAKE
```

[20:27](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1227s)

Read the talk

## Why Agentic Systems Need Ontologies

[![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 1180 seconds](https://ai.engineer/api/talk-essay-media/2fd60e43d72a13a793dac4c3581bf8fbbc7e604b5cfae0ece4fb5ea4c2c49d40)](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1180s)

Why Agentic Systems Need Ontologies

Frank Coyle explains how formal domain models, graph-based inference, and validation can constrain probabilistic agents before their proposed actions produce costly or incorrect outcomes.

From a talk by [Frank Coyle](https://ai.engineer/speakers/frank-coyle)

At a glance Tổng quan

### Ideas worth remembering Ý tưởng đáng được ghi nhớ

- **Ontologies give agents an explicit domain model** of entities, properties, and relationships instead of relying entirely on probabilistic language generation. [3:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)  
	Ontologies cung cấp cho các tác nhân một mô hình rõ ràng về các thực thể, thuộc tính và mối quan hệ, thay vì chỉ dựa vào việc tạo ngôn ngữ dựa trên xác suất.
- **Top-down and bottom-up modeling are complementary approaches**: experts can define core business concepts, while observed customer interactions can reveal additional entities and relationships. [5:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=323s)  
	Phương pháp mô hình từ trên xuống và từ dưới lên là những phương pháp bổ trợ: các chuyên gia có thể xác định các khái niệm cốt lõi của doanh nghiệp, trong khi các tương tác thực tế với khách hàng có thể tiết lộ các thực thể và mối quan hệ bổ sung. 5:23
- **RDFS and OWL add inference and constraints**, enabling systems to derive classifications, follow transitive relationships, and reason about relationships that permit only one value. [9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)  
	RDFS và OWL bổ sung khả năng suy luận và ràng buộc, cho phép hệ thống suy ra phân loại, xác định mối quan hệ chuyển tiếp và suy luận về các mối quan hệ chỉ cho phép một giá trị.
- **Validate tool results inside the agent loop** before accepting them; inconsistent outcomes can be returned to the model or escalated to a human. [14:39](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=879s)  
	Xác minh kết quả của công cụ bên trong vòng lặp của đại lý, trước khi chấp nhận chúng. Kết quả không nhất quán có thể được trả lại cho mô hình hoặc chuyển cho con người.
- **Type checking and business-rule checking solve different problems**: Pydantic validates parameter structure, while ontologies can identify duplicate refunds, misdirected payouts, and invalid status values. [17:43](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1063s)  
	Kiểm tra kiểu dữ liệu và kiểm tra quy tắc kinh doanh giải quyết các vấn đề khác nhau: Pydantic kiểm tra cấu trúc tham số, trong khi các ontology có thể xác định các khoản hoàn lại trùng lặp, thanh toán bị sai, và giá trị trạng thái không hợp lệ.
- **Delay side effects and control iteration** because agent loops can drift, run indefinitely, increase token costs, or commit incorrect changes before domain validation occurs. [13:13](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s)  
	Tránh các tác dụng phụ và kiểm soát quá trình lặp lại, vì các vòng lặp của người dùng có thể bị lệch, chạy vô hạn, làm tăng chi phí token, hoặc thực hiện các thay đổi không chính xác trước khi xác thực miền.

01 [1:30 ↗ 1:30 tăng](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=90s)

### Two traditions converge in agentic AIHai truyền thống hội nhập trong trí tuệ nhân tạo có tính chủ động

[![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 214 seconds](https://ai.engineer/api/talk-essay-media/6b51f871ade7fbe1e7ce530da24fc4864597dc0f3f125db47782ebd250c9a406)](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=214s)

Two traditions converge in agentic AI  
Hai truyền thống hội nhập trong trí tuệ nhân tạo có tính chủ động

Frank Coyle frames agentic systems as the convergence of two intellectual traditions: agents that perceive, decide, and act, and ontologies that describe the entities, relationships, and categories within a domain. His central argument is that useful autonomy requires more than a model that can generate plausible language; it also requires an explicit account of the world in which the agent operates. [1:30](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=90s)  
Frank Coyle xem các hệ thống chủ động là sự hội tụ của hai truyền thống tri thức: các tác nhân có khả năng nhận thức, đưa ra quyết định và hành động, cũng như các ontology (khung phân loại) mô tả các thực thể, mối quan hệ và danh mục trong một lĩnh vực. Luận điểm chính của ông là, sự tự chủ hữu ích đòi hỏi hơn một mô hình có khả năng tạo ra ngôn ngữ hợp lý; nó cũng đòi hỏi một mô tả rõ ràng về thế giới mà tác nhân đó hoạt động.

An ontology provides a **formal, shared conceptualization** of that operating environment. Rather than leaving an organization’s assumptions implicit in prompts or scattered across application code, it identifies the concepts that matter and specifies how they relate. Coyle describes the combination of probabilistic language models with formal representations as **neurosymbolic AI**, joining neural-network capabilities with symbolic mechanisms such as rules and knowledge graphs. [3:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)  
Một ontology cung cấp một mô hình khái niệm chính thức và chung cho môi trường hoạt động đó. Thay vì để các giả định của một tổ chức nằm ngầm trong các yêu cầu hoặc phân tán trong mã ứng dụng, nó xác định các khái niệm quan trọng và chỉ định cách chúng liên quan đến nhau. Coyle mô tả sự kết hợp giữa các mô hình ngôn ngữ xác suất và các biểu diễn chính thức, tạo ra một loại trí tuệ nhân tạo "neurosymbolic", kết hợp khả năng của mạng nơ-ron với các cơ chế biểu tượng như quy tắc và đồ thị tri thức. 3:49

The objective is not to eliminate the generative character of language models. Coyle treats their probabilistic, imaginative behavior as part of their value, while arguing that the same behavior makes them unreliable as the sole authority over domain-specific decisions. Symbolic structures can therefore serve as guardrails without replacing the model’s ability to interpret context and propose actions. [3:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)  
Mục tiêu không phải là loại bỏ tính tạo sinh của các mô hình ngôn ngữ. Coyle cho rằng hành vi có tính xác suất và sáng tạo của chúng là một phần giá trị, đồng thời lập luận rằng hành vi tương tự khiến chúng không đáng tin như nguồn quyết định duy nhất cho các quyết định chuyên môn. Do đó, các cấu trúc biểu tượng có thể đóng vai trò như một hệ thống kiểm soát, mà không thay thế khả năng của mô hình trong việc hiểu bối cảnh và đề xuất hành động. 3:49 ^blk-generative-value

02 [5:23 ↗ 5:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=323s)

### Build a domain model that can evolveXây dựng một mô hình miền (domain) có khả năng phát triển.

[![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 521 seconds](https://ai.engineer/api/talk-essay-media/e2fba988eac2b0dda06a0302afc2108cf25f6ef158f938f36c857015f9ca8af3)](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=521s)

Build a domain model that can evolve  
Xây dựng một mô hình miền (domain) có khả năng phát triển.

At its simplest, an ontology represents **entities**, their **properties**, and the **relationships** connecting them. Coyle associates this approach with graph-based data structures, where additional properties or relationships can be attached as the domain evolves. He contrasts that flexibility with relational schemas, which he characterizes as more restrictive when new kinds of information require structural changes. [5:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=323s)  
Về cơ bản, một ontology đại diện cho các thực thể, thuộc tính và mối liên hệ giữa chúng. Coyle liên kết phương pháp này với cấu trúc dữ liệu dựa trên đồ thị, trong đó các thuộc tính hoặc mối liên hệ bổ sung có thể được thêm vào khi lĩnh vực phát triển. Ông so sánh sự linh hoạt này với các lược đồ quan hệ, mà ông mô tả là hạn chế hơn khi cần phải thay đổi cấu trúc để xử lý các loại thông tin mới. 5:23

A **top-down** approach begins with domain experts defining the important concepts and relationships. In a business setting, that might include purchase orders, customers, and customer representatives, together with their respective properties and interactions. Coyle connects this method to earlier expert-system work while noting a historical limitation of those systems: they struggled to scale. [5:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=323s)  
Phương pháp tiếp cận từ trên xuống bắt đầu bằng việc các chuyên gia trong lĩnh vực xác định các khái niệm và mối quan hệ quan trọng. Trong một môi trường kinh doanh, điều này có thể bao gồm các đơn hàng, khách hàng và đại diện khách hàng, cùng với các thuộc tính và tương tác tương ứng của chúng. Coyle liên kết phương pháp này với các công trình trước đó về hệ thống chuyên gia, đồng thời lưu ý một hạn chế lịch sử của các hệ thống đó: chúng gặp khó khăn trong việc mở rộng quy mô. 5:23

A **bottom-up** approach instead extends the ontology using information encountered in practice, such as customer interactions and the entities or relationships those interactions reveal. Existing vocabularies can also reduce the need to invent terminology from scratch; Coyle points to schema.org, Dublin Core, social-network modeling, and DBpedia as examples of prior work that can inform a domain model. [6:38](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=398s)  
Thay vào đó, một cách tiếp cận từ dưới lên, sẽ mở rộng ontology bằng cách sử dụng thông tin thu thập được trong thực tế, chẳng hạn như tương tác với khách hàng và các thực thể hoặc mối quan hệ mà những tương tác đó tiết lộ. Các từ vựng hiện có cũng có thể giảm nhu cầu phải tạo ra thuật ngữ mới; Coyle đề cập đến schema.org, Dublin Core, mô hình mạng xã hội và DBpedia như các ví dụ về công việc trước đó có thể cung cấp thông tin cho một mô hình miền. 6:38

03 [9:18 ↗ 9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)

### Turn relationships into inference and constraintsBiến các mối quan hệ thành suy luận và ràng buộc

[![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 666 seconds](https://ai.engineer/api/talk-essay-media/9b6b3aec41c43185ba6ccf69c986d0938b122c2dba2477afd2708e5353305947)](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=666s)

Turn relationships into inference and constraints  
Biến các mối quan hệ thành suy luận và ràng buộc

A graph of named entities is useful, but Coyle emphasizes the additional value of technologies such as **RDFS** and **OWL**, which support inference and control over the graph. These mechanisms describe what relationships imply, allowing the system to derive information that was not explicitly entered as a separate fact. [9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)  
Một biểu đồ các thực thể có ích, nhưng Coyle nhấn mạnh rằng các công nghệ như RDFS và OWL có thêm giá trị, vì chúng hỗ trợ suy luận và kiểm soát đối với biểu đồ. Các cơ chế này mô tả những mối quan hệ có ý nghĩa, cho phép hệ thống suy luận thông tin mà không được nhập một cách rõ ràng.

For example, if a teaching relationship has the domain of teacher, a statement that Bob teaches scooter implies that Bob is a teacher. If all teachers are persons, the system can further infer that Bob is a person. If the same relationship has the range of student, scooter can also be classified as a student, expanding the system’s understanding through structured rules rather than additional model-generated guesses. [9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)  
Ví dụ, nếu một mối quan hệ có chủ đề là "giáo viên", thì câu "Bob dạy đi xe máy" có nghĩa là Bob là một giáo viên. Nếu tất cả giáo viên là người, thì hệ thống có thể suy luận thêm rằng Bob cũng là một người. Nếu cùng một mối quan hệ có chủ đề là "học sinh", thì "xe máy" cũng có thể được phân loại là một học sinh, giúp hệ thống hiểu rõ hơn thông qua các quy tắc được xác định, thay vì các phỏng đoán do mô hình tạo ra. 9:18

OWL-style properties extend this reasoning. A **transitive property** allows an ancestor relationship to carry across multiple generations: if Sue is an ancestor of Mary and Mary is an ancestor of Anne, Sue can be inferred to be an ancestor of Anne. A **functional property** permits only one value for a relationship; in Coyle’s example, two different names supplied for one person’s father imply that those names refer to the same individual. [10:29](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=629s)  
Thuộc tính theo kiểu OWL mở rộng khả năng suy luận này. Một thuộc tính chuyển tiếp cho phép mối quan hệ tổ tiên được truyền qua nhiều thế hệ: nếu Sue là tổ tiên của Mary và Mary là tổ tiên của Anne, thì có thể suy ra rằng Sue cũng là tổ tiên của Anne. Một thuộc tính chức năng chỉ cho phép một giá trị cho một mối quan hệ; trong ví dụ của Coyle, việc cung cấp hai cái tên khác nhau cho cha của một người cho thấy những cái tên đó đề cập đến cùng một người. 10:29

Coyle presents these derivations and constraints as an auxiliary reasoning layer alongside the graph itself. That separation matters for agentic systems because the graph supplies domain facts, while the accompanying rules determine which conclusions or proposed relationships are consistent with the domain model. [9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)  
Coyle trình bày các suy luận và ràng buộc này như một lớp suy luận bổ sung, cùng với chính bản đồ. Sự phân tách này quan trọng đối với các hệ thống có tính chủ động, vì bản đồ cung cấp thông tin về miền, trong khi các quy tắc đi kèm xác định xem các kết luận hoặc mối quan hệ được đề xuất có phù hợp với mô hình miền hay không. 9:18

### Infer classifications from a teaching relationshipSuy luận các loại phân loại dựa trên mối quan hệ giảng dạy

<svg width="460" height="556" aria-hidden="true"><defs><marker id="_R_1nlqjalm_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 310.55555555555554 153 L 345 184 L 345 215" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nlqjalm_)"></path><text x="345" y="188" text-anchor="middle"><tspan x="345" dy="0">Domain inference</tspan></text></g> <g><path d="M 345 341 L 345 372 L 345 403" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nlqjalm_)"></path><text x="345" y="376" text-anchor="middle"><tspan x="345" dy="0">Teacher implies person</tspan></text></g> <g><path d="M 149.44444444444446 153 L 115 184 L 115 215" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nlqjalm_)"></path><text x="115" y="188" text-anchor="middle"><tspan x="115" dy="0">Range inference</tspan></text></g></svg>

**Bob teaches scooter Bob dạy đi xe máy** Asserted teaching relationship  
Mối quan hệ sư phạm được xác định

**Bob is a teacher Bob là một giáo viên.**Teaching domain is teacher  
Lĩnh vực giảng dạy là giáo viên.

**Bob is a person Bob là một người.**Every teacher is a person  
Mỗi người giáo viên là một cá nhân.

**scooter is a student xe máy là của một học sinh** Teaching range is student  
Đối tượng học viên là sinh viên

Domain, subclass, and range rules derive additional facts from one relationship.  
Quy tắc về miền, lớp và phạm vi có thể suy ra thêm thông tin từ một mối quan hệ.

Read the diagram as text  
Đọc biểu đồ như một đoạn văn.
- **Bob teaches scooter.** Asserted teaching relationship
- **Bob is a teacher.** Teaching domain is teacher
- **Bob is a person.** Every teacher is a person
- **scooter is a student.** Teaching range is student
- Bob teaches scooter → Bob is a teacher: Domain inference.
- Bob is a teacher → Bob is a person: Teacher implies person.
- Bob teaches scooter → scooter is a student: Range inference.

04 [3:49 ↗](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)

### Place ontology checks inside the agent loopĐặt các kiểm tra về định nghĩa (ontology) bên trong vòng lặp của tác nhân.

[![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 918 seconds](https://ai.engineer/api/talk-essay-media/4bdd4ba087ef5e27e0e26ef1e02adda6e94d5273f2a21ce7ed143a8dac356eb4)](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=918s)

Place ontology checks inside the agent loop  
Đặt các kiểm tra về định nghĩa (ontology) bên trong vòng lặp của tác nhân.

Agent loops give a system the ability to revisit a task, request tools, and continue iterating. Coyle links this pattern to established programming concepts—sequence, conditionals, and iteration—but stresses that loops introduce operational risks: they can become infinite, drift as agents interact, or accumulate significant token costs. Greater capability therefore also increases the need for explicit controls. [11:53](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=713s)  
Cấu trúc vòng lặp cho phép một hệ thống có khả năng quay lại một nhiệm vụ, yêu cầu công cụ và tiếp tục lặp lại. Coyle liên kết mẫu này với các khái niệm lập trình đã được thiết lập—chuỗi, điều kiện và lặp lại—nhưng nhấn mạnh rằng vòng lặp có thể gây ra rủi ro hoạt động: chúng có thể trở thành vô hạn, bị ảnh hưởng bởi tương tác của các tác nhân, hoặc tích lũy chi phí đáng kể. Do đó, khả năng cao hơn cũng đòi hỏi các biện pháp kiểm soát rõ ràng hơn. 11:53

In his Claude agent example, the language model receives a prompt and information about an available tool. The model does not execute the tool itself; it proposes the call and its input parameters, after which application code inspects the model’s stop reason and executes the tool when the response indicates tool use. This distinction places responsibility for real-world execution in the surrounding system rather than in the model alone. [13:13](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s)  
Trong ví dụ về Claude agent, mô hình ngôn ngữ nhận được một yêu cầu và thông tin về một công cụ có sẵn. Mô hình không thực hiện công cụ đó, mà thay vào đó, nó đề xuất cách gọi và các tham số đầu vào. Sau đó, mã ứng dụng sẽ kiểm tra lý do dừng của mô hình và thực hiện công cụ khi phản hồi cho thấy việc sử dụng công cụ. Sự phân chia này đặt trách nhiệm cho việc thực hiện trong hệ thống xung quanh, thay vì chỉ thuộc về mô hình.

The critical intervention comes **after the tool runs and before its result is accepted**. Coyle proposes translating the returned information into a representation that a domain-aware validator can evaluate against the ontology. If the result is reasonable, the loop can continue; if it is inconsistent, the application can send the problem back to the model or involve a human. [16:15](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=975s)  
Can thi hành quan trọng diễn ra sau khi công cụ đã thực hiện và trước khi kết quả được chấp nhận. Coyle đề xuất dịch thông tin nhận được thành một biểu diễn mà một người kiểm tra có kiến thức về lĩnh vực có thể đánh giá so với định nghĩa. Nếu kết quả hợp lý, vòng lặp có thể tiếp tục; nếu không nhất quán, ứng dụng có thể gửi vấn đề trở lại mô hình hoặc liên hệ với con người. 16:15

This pattern treats ontology validation as part of the agent’s control flow, not merely as background documentation. The model contributes contextual interpretation and candidate actions, tools supply operational results, and the ontology provides a structured basis for deciding whether those results fit the organization’s established concepts and rules. [3:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)  
Phương pháp này xem việc xác thực ontology là một phần của luồng điều khiển của tác nhân, chứ không chỉ là tài liệu tham khảo. Mô hình này cung cấp khả năng diễn giải ngữ cảnh và các hành động tiềm năng, trong khi các công cụ cung cấp kết quả vận hành. Ontology cung cấp một nền tảng có cấu trúc để quyết định xem các kết quả này có phù hợp với các khái niệm và quy tắc đã được thiết lập của tổ chức hay không.

### Validate tool results inside the agent loopXác thực kết quả từ công cụ bên trong vòng lặp của đại lý

<svg width="690" height="818" aria-hidden="true"><defs><marker id="_R_1nmajalm_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 345 153 L 345 184 L 345 215" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmajalm_)"></path><text x="345" y="188" text-anchor="middle"><tspan x="345" dy="0">Execute proposed call</tspan></text></g> <g><path d="M 345 378 L 345 409 L 345 440" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmajalm_)"></path><text x="345" y="413" text-anchor="middle"><tspan x="345" dy="0">Validate tool output</tspan></text></g> <g><path d="M 450 572.8586956521739 L 575 634 L 575 665" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmajalm_)"></path><text x="575" y="638" text-anchor="middle"><tspan x="575" dy="0">Reasonable</tspan></text></g> <g><path d="M 345 603 L 345 634 L 345 665" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmajalm_)"></path><text x="345" y="638" text-anchor="middle"><tspan x="345" dy="0">Unreasonable</tspan></text></g> <g><path d="M 240 572.8586956521739 L 115 634 L 115 665" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmajalm_)"></path><text x="115" y="638" text-anchor="middle"><tspan x="115" dy="0">Escalate</tspan></text></g></svg>

**Model proposal Đề xuất mẫu** Tool call and input parameters  
Gọi công cụ và các tham số đầu vào

**Tool execution Thực hiện công cụ** Application executes requested tool  
Ứng dụng thực hiện công cụ được yêu cầu

**Ontology validation Xác thực về triết lý** Check returned information against the domain model  
So sánh thông tin nhận lại với mô hình miền

**Accept result Chấp nhận kết quả** Continue with a reasonable result  
Tiếp tục và đạt được một kết quả hợp lý.

**Return to model Quay lại mẫu** Explain why the result failed  
Giải thích lý do tại sao kết quả không thành công.

**Human review Đánh giá của con người** Escalate an unreasonable result  
Gia tăng một kết quả không hợp lý

Application code executes proposed tool calls and checks returned information against domain rules.  
Mã ứng dụng thực hiện các lệnh công cụ được đề xuất và kiểm tra thông tin trả về so với các quy tắc của miền.

Read the diagram as text  
Đọc biểu đồ như một đoạn văn.
- **Model proposal.** Tool call and input parameters
- **Tool execution.** Application executes requested tool
- **Ontology validation.** Check returned information against the domain model
- **Accept result.** Continue with a reasonable result
- **Return to model.** Explain why the result failed
- **Human review.** Escalate an unreasonable result
- Model proposal → Tool execution: Execute proposed call.
- Tool execution → Ontology validation: Validate tool output.
- Ontology validation → Accept result: Reasonable.
- Ontology validation → Return to model: Unreasonable.
- Ontology validation → Human review: Escalate.

05 [13:13 ↗](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s)

### Separate type safety from business correctnessPhân biệt giữa an toàn và tính hợp lệ về mặt kinh doanh

[![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 1104 seconds](https://ai.engineer/api/talk-essay-media/d75ae4f9c8f3c9e9d2160f31f53c1fe0dd023fbe891e49f0b01ec46d7527814a)](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1104s)

Separate type safety from business correctness  
Phân biệt giữa an toàn và tính hợp lệ về mặt kinh doanh

Coyle distinguishes **structural validation** from **semantic validation**. He recommends Pydantic for checking that incoming parameters have the expected types, then using the ontology to evaluate whether the resulting action or data makes sense within the domain. Correctly shaped inputs are necessary, but they do not establish that an operation respects business relationships or domain constraints. [17:43](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1063s)  
Coyle phân biệt giữa kiểm tra cấu trúc và kiểm tra ngữ nghĩa. Ông khuyên sử dụng Pydantic để xác minh rằng các tham số đầu vào có kiểu dữ liệu dự kiến, sau đó sử dụng ontology để đánh giá xem hành động hoặc dữ liệu được tạo ra có phù hợp với miền hay không. Nhập liệu có hình dạng chính xác là cần thiết, nhưng điều đó không đảm bảo rằng một thao tác tuân thủ các mối quan hệ kinh doanh hoặc các ràng buộc của miền. ^blk-structural-vs-semantic

He also recommends keeping agents free of consequential side effects until their proposed behavior has passed validation. In practical terms, an agent should not immediately alter a database or otherwise commit a change simply because a model proposed it. Running the proposal through ontology-based checks first makes it possible to reject or escalate a problematic action before it becomes durable. [16:15](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=975s)  
Ông cũng khuyến nghị rằng các tác nhân nên được giữ nguyên trạng, không thay đổi, cho đến khi hành vi được xác minh. Trong thực tế, một tác nhân không nên thay đổi một cơ sở dữ liệu hoặc thực hiện bất kỳ thay đổi nào chỉ vì một mô hình đề xuất điều đó. Việc kiểm tra đề xuất dựa trên kiến thức (ontology) trước giúp loại bỏ hoặc nâng cao các hành động có vấn đề trước khi chúng trở nên phổ biến. ^blk-side-effect-free

The examples are concrete: a second refund on the same order, a payout routed to a support representative instead of the buyer, or an invented order status outside an allowed set such as paid, shipped, and refunded. Coyle argues that functional properties, disjoint categories, and constrained values make these failures more explicit than relying on natural-language instructions alone. [18:59](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1139s)  
Các ví dụ cụ thể bao gồm: hoàn lại tiền cho cùng một đơn hàng, thanh toán được chuyển cho một đại diện hỗ trợ thay vì người mua, hoặc trạng thái đơn hàng được tạo ra mà không nằm trong các lựa chọn được phép (ví dụ: đã thanh toán, đã vận chuyển, và hoàn lại). Coyle cho rằng các thuộc tính chức năng, các danh mục riêng biệt, và các giá trị bị giới hạn làm cho các lỗi này rõ ràng hơn so với việc chỉ dựa vào hướng dẫn bằng ngôn ngữ tự nhiên. 18:59 ^blk-concrete-errors

The proposed architecture is ultimately a layered one: probabilistic models interpret and propose, typed interfaces constrain inputs, tools perform execution, and **ontology-backed reasoning** checks domain consistency before important outcomes are accepted. Coyle presents this as a practical guardrail for agent behavior, while acknowledging that loops still require careful management because drift, runaway iteration, and token costs remain possible. [13:13](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s)  
Kiến trúc được đề xuất là một kiến trúc phân tầng: các mô hình xác suất diễn giải và đề xuất, giao diện kiểu dữ liệu giới hạn đầu vào, công cụ thực hiện, và suy luận dựa trên ontology kiểm tra tính nhất quán của miền trước khi chấp nhận các kết quả quan trọng. Coyle trình bày điều này như một biện pháp bảo vệ thực tế đối với hành vi của các tác nhân, đồng thời thừa nhận rằng các vòng lặp vẫn cần được quản lý cẩn thận do có khả năng xảy ra sự trôi nổi, lặp vô hạn và chi phí token. ^blk-layered-arch

[Transcript download Tải bản ghi](https://ai.engineer/api/data/transcript?slug=ontologies-for-agentic-systems&format=json)

Full transcript Bản ghi đầy đủ

Loading transcript…