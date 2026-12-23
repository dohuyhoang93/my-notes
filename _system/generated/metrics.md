# Vault metrics (tự động sinh — KHÔNG sửa tay)

- Sinh lúc: `2026-12-23T15:47:13+07:00`
- Script: `_system/scripts/vault_ops.py metrics` (nguồn: registry + quét vault)
- AGENTS.md chỉ được trỏ tới file này, không chép số liệu viết tay.

## Tổng quan

- File `.md` toàn vault (trừ `.git`/`.obsidian`): **384**
- Note ở root (nội dung sống + meta): **343**
  - Khái niệm Lớp 1: **295**
  - Tài liệu Lớp 2: **33**
  - MOC: **12**
  - Dashboard: **1**
  - Meta (`AGENTS.md`, `handoff.md`): **2**

## Thư mục nguồn / phụ trợ / hệ thống

| Thư mục | File `.md` | Tổng file |
|---|---:|---:|
| `_source/` | 16 | 18 |
| `_support/` | 1 | 14 |
| `Clippings/` | 5 | 5 |
| `_system/` | 18 | 1580 |

## Trạng thái (`creativeWorkStatus`)

- `archived`: 4
- `evergreen`: 10
- `growing`: 195
- `seed`: 131

## Phân bố khái niệm theo 18 lĩnh vực (từ registry)

| # | Lĩnh vực (label) | tag | Số khái niệm | Từ TB | Min | Max |
|---:|---|---|---:|---:|---:|---:|
| 1 | Software Design | `software-design` | 0 | 0 | 0 | 0 |
| 2 | Performance Engineering | `performance-engineering` | 0 | 0 | 0 | 0 |
| 3 | Personal Computing | `personal-computing` | 0 | 0 | 0 | 0 |
| 4 | Human-Computer Interaction | `hci` | 0 | 0 | 0 | 0 |
| 5 | Operating System | `os` | 0 | 0 | 0 | 0 |
| 6 | Design by Contract | `dbc` | 0 | 0 | 0 | 0 |
| 7 | Concurrency | `concurrency` | 4 | 185 | 176 | 194 |
| 8 | Computer Science | `cs` | 91 | 925 | 170 | 2195 |
| 9 | Programming & Software Engineering | `programming` | 101 | 467 | 166 | 1706 |
| 10 | Artificial Intelligence & LLM | `ai-llm` | 15 | 1476 | 186 | 4172 |
| 11 | Data Analytics & Thinking Tools | `data-tools` | 20 | 1105 | 191 | 2099 |
| 12 | Industrial Automation & Lean | `automation` | 26 | 1248 | 191 | 2525 |
| 13 | Philosophy | `philosophy` | 5 | 1577 | 229 | 2534 |
| 14 | Ontology | `ontology` | 2 | 1420 | 922 | 1919 |
| 15 | Mathematics | `math` | 11 | 1713 | 887 | 5262 |
| 16 | Linguistics | `linguistics` | 1 | 1240 | 1240 | 1240 |
| 17 | Cognitive Science & Thinking | `thinking` | 4 | 1350 | 280 | 2190 |
| 18 | Neurobiology | `neurobiology` | 1 | 185 | 185 | 185 |
| 19 | Operations & Organization | `operations` | 0 | 0 | 0 | 0 |
| 20 | Corporate Governance | `governance` | 0 | 0 | 0 | 0 |
| 21 | Risk Management | `risk` | 2 | 143 | 97 | 189 |
| 22 | Economics | `economics` | 0 | 0 | 0 | 0 |
| 23 | Marketing | `marketing` | 0 | 0 | 0 | 0 |
| 24 | Finance & Investing | `investing` | 0 | 0 | 0 | 0 |
| 25 | Art & Aesthetics | `arts` | 12 | 709 | 278 | 5117 |
| 26 | Inbox | `unclassified` | 0 | 0 | 0 | 0 |

## MOC và số thành viên (`hasPart`)

| MOC | hasPart |
|---|---:|
| MOC - AI và Bản thể học | 39 |
| MOC - Cơ sở dữ liệu và Hệ phân tán | 43 |
| MOC - Hệ điều hành và Hiệu năng hệ thống | 24 |
| MOC - Lập trình đồng thời và Mô hình Actor | 56 |
| MOC - Nghệ thuật và Văn hóa | 13 |
| MOC - Nền tảng hình thức và Phân tích chương trình | 34 |
| MOC - SDD và Điều phối tác nhân | 11 |
| MOC - Thiết kế phần mềm và Lập trình hướng đối tượng | 55 |
| MOC - Triết học và Nhận thức luận | 11 |
| MOC - Tư duy hệ thống và Công cụ tư duy | 27 |
| MOC - Tự động hóa và Lean | 11 |
| MOC - Điều khiển học và Tự động hoá | 22 |

## Sức khoẻ liên kết & MOC

- Wikilink gãy thực: **0**
- Note nội dung không thuộc MOC nào (trừ archived): **0**

## 20 khái niệm ngắn nhất (ưu tiên viết sâu)

| Khái niệm | Từ | Lĩnh vực | Trạng thái |
|---|---:|---|---|
| Rủi ro ảo giác AI | 97 | Risk Management | seed |
| stop_token | 166 | Programming & Software Engineering | seed |
| Access Modifier | 168 | Programming & Software Engineering | seed |
| Continuation | 169 | Programming & Software Engineering | seed |
| Akka HTTP | 170 | Programming & Software Engineering | seed |
| Docker | 170 | Computer Science | seed |
| CFS | 173 | Computer Science | seed |
| Container | 173 | Computer Science | seed |
| Go Runtime | 173 | Programming & Software Engineering | seed |
| AbortController | 174 | Programming & Software Engineering | seed |
| Rebalancing | 174 | Programming & Software Engineering | seed |
| Resource Limit | 175 | Computer Science | seed |
| Scheduler (Go) | 175 | Computer Science | seed |
| WebSocket | 175 | Computer Science | seed |
| gRPC | 175 | Programming & Software Engineering | seed |
| Deadline | 176 | Concurrency | seed |
| Generator | 176 | Programming & Software Engineering | seed |
| Sealed Class | 176 | Programming & Software Engineering | seed |
| systemd | 176 | Computer Science | seed |
| Abstract Class | 177 | Programming & Software Engineering | seed |

