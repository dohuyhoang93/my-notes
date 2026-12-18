# Vault metrics (tự động sinh — KHÔNG sửa tay)

- Sinh lúc: `2026-12-18T23:53:19+07:00`
- Script: `_system/scripts/vault_ops.py metrics` (nguồn: registry + quét vault)
- AGENTS.md chỉ được trỏ tới file này, không chép số liệu viết tay.

## Tổng quan

- File `.md` toàn vault (trừ `.git`/`.obsidian`): **200**
- Note ở root (nội dung sống + meta): **164**
  - Khái niệm Lớp 1: **128**
  - Tài liệu Lớp 2: **24**
  - MOC: **9**
  - Dashboard: **1**
  - Meta (`AGENTS.md`, `handoff.md`): **2**

## Thư mục nguồn / phụ trợ / hệ thống

| Thư mục | File `.md` | Tổng file |
|---|---:|---:|
| `_source/` | 12 | 14 |
| `_support/` | 1 | 11 |
| `Clippings/` | 4 | 4 |
| `_system/` | 18 | 1580 |

## Trạng thái (`creativeWorkStatus`)

- `archived`: 4
- `evergreen`: 10
- `growing`: 109
- `seed`: 38

## Phân bố khái niệm theo 18 lĩnh vực (từ registry)

| # | Lĩnh vực (label) | tag | Số khái niệm | Từ TB | Min | Max |
|---:|---|---|---:|---:|---:|---:|
| 1 | Computer Science | `cs` | 37 | 1016 | 206 | 2096 |
| 2 | Programming & Software Engineering | `programming` | 4 | 596 | 222 | 1706 |
| 3 | Artificial Intelligence & LLM | `ai-llm` | 14 | 1384 | 236 | 1848 |
| 4 | Data Analytics & Thinking Tools | `data-tools` | 12 | 1188 | 206 | 2099 |
| 5 | Industrial Automation & Lean | `automation` | 26 | 948 | 160 | 1916 |
| 6 | Philosophy | `philosophy` | 5 | 223 | 177 | 303 |
| 7 | Ontology | `ontology` | 2 | 576 | 229 | 922 |
| 8 | Mathematics | `math` | 11 | 1713 | 887 | 5262 |
| 9 | Linguistics | `linguistics` | 0 | 0 | 0 | 0 |
| 10 | Cognitive Science & Thinking | `thinking` | 2 | 1052 | 280 | 1824 |
| 11 | Neurobiology | `neurobiology` | 1 | 185 | 185 | 185 |
| 12 | Operations & Organization | `operations` | 0 | 0 | 0 | 0 |
| 13 | Corporate Governance | `governance` | 0 | 0 | 0 | 0 |
| 14 | Risk Management | `risk` | 2 | 143 | 97 | 189 |
| 15 | Economics | `economics` | 0 | 0 | 0 | 0 |
| 16 | Marketing | `marketing` | 0 | 0 | 0 | 0 |
| 17 | Finance & Investing | `investing` | 0 | 0 | 0 | 0 |
| 18 | Art & Aesthetics | `arts` | 12 | 709 | 278 | 5117 |
| 19 | Inbox | `unclassified` | 0 | 0 | 0 | 0 |

## MOC và số thành viên (`hasPart`)

| MOC | hasPart |
|---|---:|
| MOC - AI và Bản thể học | 36 |
| MOC - Cơ sở dữ liệu và Hệ phân tán | 29 |
| MOC - Nghệ thuật và Văn hóa | 12 |
| MOC - Nền tảng hình thức và Phân tích chương trình | 20 |
| MOC - SDD và Điều phối tác nhân | 11 |
| MOC - Triết học và Nhận thức luận | 9 |
| MOC - Tư duy hệ thống và Công cụ tư duy | 16 |
| MOC - Tự động hóa và Lean | 11 |
| MOC - Điều khiển học và Tự động hoá | 22 |

## Sức khoẻ liên kết & MOC

- Wikilink gãy thực: **0**
- Note nội dung không thuộc MOC nào (trừ archived): **0**

## 20 khái niệm ngắn nhất (ưu tiên viết sâu)

| Khái niệm | Từ | Lĩnh vực | Trạng thái |
|---|---:|---|---|
| Rủi ro ảo giác AI | 97 | Risk Management | seed |
| DCS | 160 | Industrial Automation & Lean | seed |
| PLC | 167 | Industrial Automation & Lean | seed |
| Nhận thức luận | 177 | Philosophy | growing |
| Triết học | 181 | Philosophy | growing |
| Sinh học thần kinh | 185 | Neurobiology | growing |
| RPN-AP | 189 | Risk Management | growing |
| Lean | 191 | Industrial Automation & Lean | growing |
| PFMECA | 198 | Industrial Automation & Lean | growing |
| Bộ não thứ hai | 206 | Data Analytics & Thinking Tools | growing |
| Lakehouse | 206 | Computer Science | seed |
| Zettelkasten | 215 | Data Analytics & Thinking Tools | growing |
| Implementation Manifest | 222 | Programming & Software Engineering | growing |
| Luân lý học | 223 | Philosophy | growing |
| Independent Review | 227 | Programming & Software Engineering | growing |
| Epistemic trust | 229 | Philosophy | growing |
| TBox và ABox | 229 | Ontology | growing |
| Gate và Approval | 230 | Programming & Software Engineering | growing |
| PKM | 232 | Data Analytics & Thinking Tools | growing |
| Biến tần (VFD) | 236 | Industrial Automation & Lean | seed |

