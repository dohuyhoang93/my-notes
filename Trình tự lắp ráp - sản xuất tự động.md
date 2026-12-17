---

"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:HowTo"
identifier: "20261209000013"
name: "Trình tự lắp ráp - sản xuất tự động"
description: ["Thay vì viết văn bản mô tả thủ công, quy trình sản xuất được tiếp cận như một hệ thống phần mềm: *   **Lập trình hàm (Functional Programming):** Các thao tác lặp đi lặp lại được đóng gói thành các *Function Block* (hàm thuần túy). Cùng một đầu vào (linh kiện, thông số) luôn cho ra quy trình và tiêu "]  
genre: "Industrial Automation & Lean"
inLanguage: "vi"
dateCreated: "2026-12-09T00:00:00+07:00"
dateModified: "2026-12-17T17:37:00+07:00"
creativeWorkStatus: "growing"
keywords:
  - assembly-sequence
  - dsl
  - lean
tags:
  - assembly-sequence
  - dsl
  - lean
isPartOf:
  - "[[MOC - Tự động hóa và Lean]]"
mentions:
  - "[[Lean]]"
  - "[[PFMECA]]"
about:
  - "Lean"
---


# Trình tự lắp ráp - Sản xuất tự động: Từ DSL đến SQL Database & Visual UI

## 1. Triết lý thiết kế & Tư duy lập trình
Thay vì viết văn bản mô tả thủ công, quy trình sản xuất được tiếp cận như một hệ thống phần mềm:
*   **Lập trình hàm (Functional Programming):** Các thao tác lặp đi lặp lại được đóng gói thành các *Function Block* (hàm thuần túy). Cùng một đầu vào (linh kiện, thông số) luôn cho ra quy trình và tiêu chuẩn chất lượng (QCCD) chính xác tuyệt đối.
*   **Dataclass / Struct tập trung:** Các đối tượng (thiết bị, linh kiện, tiêu chuẩn QC) được định nghĩa cấu trúc tĩnh, rõ ràng kiểu dữ liệu.
*   **YAML DSL:** Các process độc lập được kết hợp, xâu chuỗi và tùy biến thông qua file cấu hình YAML gọn nhẹ (trong giai đoạn prototyping hoặc cấu hình nhanh).
*   **AI LLM làm "Compiler":** AI đọc cấu trúc Dataclass và YAML, kiểm tra tính hợp lệ (dependency, missing steps) và tự động sinh ra văn bản **Trình tự công đoạn** chi tiết cùng sơ đồ trực quan.

---

## 2. Cấu trúc Dữ liệu Dataclass (Schema)
Mọi công đoạn trong dây chuyền được chuẩn hóa theo cấu trúc sau:

```python
@dataclass
class QualityStandard:
    parameter: str          # Thông số (ví dụ: Lực siết, Nhiệt độ)
    target_value: float     # Giá trị chuẩn
    tolerance: float        # Dung sai cho phép
    unit: str               # Đơn vị (N.m, °C, mm)

@dataclass
class FunctionBlock:
    id: str                 # Mã định danh block (ví dụ: FB_SCREW_01)
    name: str               # Tên thao tác
    type: str               # manual | robotic | automated | inspection
    traits: List[str]       # Đặc tính (ví dụ: ["IsAuditable", "TorqueLog"])
    domains: List[str]      # Đa nhãn lĩnh vực (ví dụ: ["mechanical", "safety"])
    inputs: List[str]       # Linh kiện/Vật tư đầu vào
    outputs: List[str]      # Bán thành phẩm đầu ra
    cycle_time_sec: float   # Thời gian thực hiện (giây)
    qc_standards: List[QualityStandard] = field(default_factory=list)

@dataclass
class ProcessStep:
    step_id: str            # Mã bước (ví dụ: STEP_01)
    block_ref: str          # Tham chiếu tới Function Block
    parent_step: Optional[str] = None # Quan hệ Cha - Con
    depends_on: List[str] = field(default_factory=list) # Phụ thuộc
    parameters_override: Dict[str, any] = field(default_factory=dict)
```

---

## 3. Cấu hình Quy trình bằng YAML (DSL)
Ví dụ thực tế về một chuỗi lắp ráp được khai báo tập trung:

```yaml
process_metadata:
  process_code: PRJ_MOTOR_ASSY_01
  product_name: "Động cơ điện BLDC 24V"
  version: "1.0.0"

function_blocks:
  - id: FB_PREP_BASE
    name: "Cố định đế nhôm lên đồ gá"
    type: manual
    traits: ["ErgonomicCheck"]
    domains: ["mechanical"]
    inputs: ["Base_Aluminium_v2"]
    outputs: ["WIP_Base_Jig"]
    cycle_time_sec: 15.0

  - id: FB_ROBOT_SCREW
    name: "Siết 4 ốc lục giác M4"
    type: robotic
    traits: ["HighPrecision", "TorqueLog"]
    domains: ["mechanical", "automation"]
    inputs: ["WIP_Base_Jig", "Screw_M4"]
    outputs: ["WIP_Assembled_Base"]
    cycle_time_sec: 8.5
    qc_standards:
      - parameter: "Torque"
        target_value: 2.5
        tolerance: 0.1
        unit: "N.m"

  - id: FB_AOI_INSPECT
    name: "Kiểm tra quang học vị trí ốc"
    type: inspection
    traits: ["QualityGate"]
    domains: ["quality", "vision"]
    inputs: ["WIP_Assembled_Base"]
    outputs: ["Passed_Module"]
    cycle_time_sec: 4.0
    qc_standards:
      - parameter: "Position Offset"
        target_value: 0.0
        tolerance: 0.05
        unit: "mm"

execution_sequence:
  - step_id: S1
    block_ref: FB_PREP_BASE
    parent_step: null
    depends_on: []

  - step_id: S2
    block_ref: FB_ROBOT_SCREW
    parent_step: null
    depends_on: ["S1"]

  - step_id: S2_SUB_1
    block_ref: FB_ROBOT_SCREW
    parent_step: "S2" # Bước con của S2
    depends_on: []
    parameters_override:
      cycle_time_sec: 4.2

  - step_id: S3
    block_ref: FB_AOI_INSPECT
    parent_step: null
    depends_on: ["S2"]
```

---

## 4. Mở rộng khi quy mô lớn: Tích hợp SQL Database & Visual UI
Khi danh mục linh kiện, Function Block, Trait tăng lên hàng nghìn đối tượng, việc quản lý bằng văn bản thủ công hoặc YAML đơn lẻ không còn khả thi. Hệ thống cần chuyển dịch lên **Cơ sở dữ liệu quan hệ (SQL)** kết hợp **Giao diện người dùng (UI)**.

### 4.1. Kiến trúc Hệ thống Tổng thể
```text
┌─────────────────────────────────────────────────────────┐
│                    User Interface (UI)                  │
│  - Visual Node Editor (Kéo thả Function Blocks)         │
│  - Dataclass Form Builders (Quản lý Traits, Components) │
└────────────────────────────┬────────────────────────────┘
                             │ REST API / GraphQL
┌────────────────────────────▼────────────────────────────┐
│                    Application Backend                  │
│  - Xử lý logic lập trình hàm (Pure Functions)            │
│  - Trình biên dịch quy trình (Process Compiler)         │
└────────────────────────────┬────────────────────────────┘
                             │ ORM / SQL Queries
┌────────────────────────────▼────────────────────────────┐
│                 Relational Database (SQL)               │
│  - Tables: Components, FunctionBlocks, Traits,          │
│            Processes, Steps, Relations (Cha-Con)        │
└────────────────────────────┬────────────────────────────┘
                             │ Export / Sync
┌────────────────────────────▼────────────────────────────┐
│                  Obsidian Vault (Markdown)              │
│  - Tự động sinh ra tài liệu Trình tự công đoạn cuối cùng │
│  - Render sơ đồ trực quan (Mermaid/Graph)               │
└─────────────────────────────────────────────────────────┘
```

### 4.2. Thiết kế Cơ sở dữ liệu SQL (Relational Schema)
```sql
-- 1. Bảng lưu trữ Linh kiện / Đối tượng vật lý
CREATE TABLE components (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    properties JSONB
);

-- 2. Bảng lưu trữ Tiêu chuẩn / Trait
CREATE TABLE traits (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    rule_definition JSONB
);

-- 3. Bảng Function Block (Hàm thuần túy / Thao tác chuẩn)
CREATE TABLE function_blocks (
    id SERIAL PRIMARY KEY,
    block_code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    type VARCHAR(50) NOT NULL,
    cycle_time_sec DECIMAL(5,2),
    domains TEXT[],
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Bảng trung gian: Function Block <-> Traits (N-N)
CREATE TABLE block_traits (
    block_id INT REFERENCES function_blocks(id) ON DELETE CASCADE,
    trait_id INT REFERENCES traits(id) ON DELETE CASCADE,
    PRIMARY KEY (block_id, trait_id)
);

-- 4. Bảng Quy trình tổng thể (Process Master)
CREATE TABLE processes (
    id SERIAL PRIMARY KEY,
    process_code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    version VARCHAR(20) DEFAULT '1.0.0'
);

-- 5. Bảng Các bước trong quy trình (Process Steps) hỗ trợ quan hệ Cha - Con
CREATE TABLE process_steps (
    id SERIAL PRIMARY KEY,
    process_id INT REFERENCES processes(id) ON DELETE CASCADE,
    step_code VARCHAR(50) NOT NULL,
    block_id INT REFERENCES function_blocks(id),
    parent_step_id INT REFERENCES process_steps(id) ON DELETE CASCADE,
    sequence_order INT NOT NULL,
    parameters_override JSONB
);

-- Bảng phụ thuộc giữa các bước (Depends On)
CREATE TABLE step_dependencies (
    step_id INT REFERENCES process_steps(id) ON DELETE CASCADE,
    depends_on_step_id INT REFERENCES process_steps(id) ON DELETE CASCADE,
    PRIMARY KEY (step_id, depends_on_step_id)
);
```

### 4.3. Giao diện Người dùng (UI)
Thay vì viết mã giả thuần túy, người dùng thao tác qua:
1. **Component & Trait Manager:** Quản lý linh kiện và tiêu chuẩn dạng bảng, hỗ trợ lọc đa nhãn.
2. **Visual Process Designer (Node-based Editor):** Kéo thả các `Function Block` từ thư viện, nối mũi tên thể hiện thứ tự, quan hệ phụ thuộc (`depends_on`) hoặc kéo lồng vào nhau để tạo quan hệ Cha - Con.
3. **Nút "Compile & Sync":** Chuyển đổi dữ liệu SQL thành tài liệu Markdown và sơ đồ trực quan.

---

## 5. Đầu ra: Sơ đồ Trực quan hóa (Mermaid Flowchart)
Dưới đây là sơ đồ quan hệ (Cha - con, Phụ thuộc, Tuần tự) được render trực tiếp:

```mermaid
graph TD
    classDef manual fill:#f9f,stroke:#333,stroke-width:2px;
    classDef robotic fill:#bbf,stroke:#333,stroke-width:2px;
    classDef inspection fill:#bfb,stroke:#333,stroke-width:2px;

    S1["S1: Cố định đế nhôm lên đồ gá<br/>(FB_PREP_BASE)"]:::manual
    S2["S2: Siết 4 ốc lục giác M4<br/>(FB_ROBOT_SCREW)"]:::robotic
    S2_SUB_1["↳ S2_SUB_1: Siết sơ bộ 2 ốc<br/>(Sub-step)"]:::robotic
    S3["S3: Kiểm tra quang học vị trí ốc<br/>(FB_AOI_INSPECT)"]:::inspection

    S1 --> S2
    S2 --- S2_SUB_1
    S2 --> S3

    subgraph Metadata
        M["Product: Động cơ điện BLDC 24V<br/>Domains: mechanical, automation, quality"]
    end
```

---

## 6. Đầu ra: Văn bản Trình tự Công đoạn chi tiết
*Được AI / Hệ thống biên dịch tự động từ cấu trúc dữ liệu:*

> ### Tài liệu Trình tự công đoạn: Động cơ điện BLDC 24V (Mã: PRJ_MOTOR_ASSY_01)
> 
> - **Domain:** `mechanical`, `automation`, `quality`, `vision`
> - **Tổng thời gian chu kỳ (Cycle Time):** ~27.5 giây
> 
> #### Chi tiết các bước thực hiện:
> 
> 1. **Bước S1: Cố định đế nhôm lên đồ gá**
>    - **Mã Function Block:** `FB_PREP_BASE` (Loại: Thủ công)
>    - **Đặc tính (Traits):** `ErgonomicCheck`
>    - **Vật tư vào:** `Base_Aluminium_v2` $\rightarrow$ **Đầu ra:** `WIP_Base_Jig`
>    - **Thao tác:** Công nhân gá đặt đế nhôm vào vị trí định vị số 1 trên bàn xoay, kẹp chặt bằng cơ cấu khí nén.
> 
> 2. **Bước S2: Siết 4 ốc lục giác M4**
>    - **Mã Function Block:** `FB_ROBOT_SCREW` (Loại: Rô-bốt tự động)
>    - **Phụ thuộc:** Phải hoàn thành **S1**.
>    - **Tiêu chuẩn QC:** Lực siết (Torque): **2.5 N.m** (Dung sai: $\pm 0.1$ N.m).
>    - *Bước con S2_SUB_1:* Siết sơ bộ 2 ốc định tâm trước trong 4.2 giây.
> 
> 3. **Bước S3: Kiểm tra quang học vị trí ốc**
>    - **Mã Function Block:** `FB_AOI_INSPECT` (Loại: Kiểm tra tự động)
>    - **Phụ thuộc:** Phải hoàn thành **S2**.
>    - **Tiêu chuẩn QC:** Sai lệch vị trí (Position Offset): **0.0 mm** (Dung sai: $\pm 0.05$ mm).

---

## Related Notes
- [[Reducing Excess Inventory Through Data-Driven Optimization Frameworks _ HackerNoon]] — Liên kết về tối ưu hóa tồn kho và dữ liệu chuỗi cung ứng.
- [[I replaced my entire stack with Postgres]] — Lưu trữ và xử lý dữ liệu hệ thống.
- [[AI Coding_ What Happens When Your Code Outpaces the Systems Around It and What to Do About It(1)]] — Bài học về tốc độ tự động hóa và hệ thống phản hồi.
