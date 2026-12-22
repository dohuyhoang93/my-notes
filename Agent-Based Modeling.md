---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222110001"
name: "Agent-Based Modeling"
skos:prefLabel: "Agent-Based Modeling"
skos:altLabel:
  - "ABM"
  - "Mô hình hóa dựa trên tác tử"
  - "Mô phỏng đa tác tử"
skos:definition: "Phương pháp mô phỏng hệ thống bằng hàng nghìn đến hàng tỷ cá thể (agent) độc lập, mỗi cá thể có thuộc tính, trí nhớ và bộ quy tắc hành xử cục bộ riêng; các hiện tượng vĩ mô (emergence) tự nảy sinh từ tương tác giữa các tác tử mà không được lập trình trực tiếp."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader:
  - "[[Complex Systems]]"
skos:narrower: []
skos:related:
  - "[[Động lực học hệ thống]]"
  - "[[Genetic Algorithms]]"
  - "[[Discrete Event Simulation]]"
  - "[[Digital Twin]]"
  - "[[Emergence]]"
  - "[[Cellular Automata]]"
dateCreated: "2026-12-22T11:00:00+07:00"
dateModified: "2026-12-22T13:05:00+07:00"
inLanguage: "vi"
keywords:
  - abm
  - agent-based-modeling
  - emergence
  - simulation
  - bottom-up
tags:
  - abm
  - agent-based-modeling
  - emergence
  - simulation
  - bottom-up
source: "_source/system_dynamics_den_complexity_theory.md"
creativeWorkStatus: "growing"
---

# Agent-Based Modeling

## Định nghĩa cốt lõi (Definition)

**Agent-Based Modeling (ABM)** là phương pháp mô phỏng hệ thống bằng cách mô tả **từng cá thể riêng lẻ** (agent) — từng khách hàng, phương tiện, tế bào hay máy móc — với thuộc tính, nhận thức giới hạn và bộ quy tắc phản ứng **cục bộ** của riêng nó, rồi để các hiện tượng vĩ mô **tự nảy sinh (emergence)** từ hàng nghìn đến hàng tỷ tương tác. Điều này đối lập với [[Động lực học hệ thống]], vốn gom các cá thể giống nhau vào các bể chứa ([[Tồn lượng và dòng]]) đồng nhất và mô tả hành vi toàn cục bằng phương trình.

## Trực giác & ẩn dụ

Nếu SD là **nhìn thành phố từ máy bay** (thấy dòng xe chảy như chất lỏng trong các kênh), thì ABM là **đứng giữa ngã tư** (thấy từng xe: xe buýt dừng đón khách, xe máy luồn lách, tài xế mới lạ đi nhầm đường). Không ai lập trình "ùn tắc" — ùn tắc chỉ là cái *nhiễu vĩ mô* tự xuất hiện khi đủ nhiều lái xe phanh gấp cùng lúc vì đèn đỏ và một chiếc xe hỏng. Ẩn dụ lệch ở chỗ: người lái xe thật học hỏi và đổi chiến lược theo thời gian (cần GA để mô phỏng phần này), còn trong ABM cơ bản, quy tắc có thể bị đóng cứng.

## Giải trừu tượng: vòng lặp mô phỏng và quy tắc cục bộ

Mọi ABM quy về một vòng lặp: mỗi agent đọc trạng thái môi trường cục bộ (những gì nó "thấy"), áp dụng quy tắc của mình, ghi hành động ra. Toàn bộ phức hợp nằm ở số lượng tương tác, không ở độ phức tạp của từng quy tắc:

```python
class Agent:
    """Tác tử: thuộc tính + trí nhớ + quy tắc cục bộ."""
    def __init__(self, pos, rules):
        self.pos, self.rules = pos, rules

# Vòng lặp mô phỏng — emergence đến từ TƯƠNG TÁC, không từ lập trình kết quả
for step in range(T):
    for agent in agents:
        neighbors = space.neighbors(agent.pos)   # chỉ thấy hàng xóm
        agent.act(neighbors, environment)        # quy tắc cục bộ
    environment.update()                          # lan truyền tương tác
# Không dòng nào ghi "if congested: create_jam" — ùn tắc tự đột sinh
```

Điểm kỹ thuật quyết định quy mô: tổ chức bộ nhớ **SoA/ECS** và chạy trên GPU (xem [[Data-Oriented Design]] và [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] — nhịp `tick` đồng bộ còn sinh "đột sinh giả", cần PDES hoặc thời gian liên tục để bảo toàn nhân quả).

## Ví dụ dẫn chứng (worked example)

Mô phỏng dịch bệnh một trường học 1.000 học sinh: mỗi agent có trạng thái {susceptible, infected, recovered}, quy tắc "nếu gần (< 1 m) một agent infected trong > 15 phút và chưa miễn dịch → xác suất p bị lây". Chạy 30 ngày: đường cong dịch tự xuất hiện, đỉnh dịch và hiệu quả của biện pháp "đóng cửa khi > 5% nhiễm" có thể đo được — dù không ai viết phương trình dịch tễ nào. Thay đổi p hoặc bán kính tiếp xúc → thấy ngay chính sách nào đè bẹp đỉnh dịch.

## So sánh & phân biệt

| Tiêu chí | **ABM** | [[Động lực học hệ thống]] | [[Discrete Event Simulation]] |
|---|---|---|---|
| Đơn vị | Từng cá thể riêng biệt | Bể chứa đồng nhất (stock) | Sự kiện + hàng đợi |
| Góc nhìn | Bottom-up | Top-down | Quy trình/tài nguyên |
| Số lượngheterogeneity | Tôn trọng dị biệt từng cá thể | Gom chung theo đặc điểm | Theo lượt đi qua |
| Mạnh cho | Hành vi đa dạng, mạng xã hội, dịch tễ | Quy trình liên tục có vòng phản hồi | Xếp hàng, logistics, dây chuyền |
| Điểm yếu | Tốn tính toán, cần hiệu chuẩn quy tắc | Mất dị biệt, khó mô tả hành vi thích nghi | Không mô tả hành vi liên tục |

## Ứng dụng trong vault & thực tế

- **Chuỗi mô phỏng trong vault:** [[Từ System Dynamics đến Complexity Theory]] (vị trí của ABM trong lộ trình) → note này → [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] (chạy quy mô lớn trên GPU/HPC).
- **Thực tế:** dịch tễ học (covid), giao thông đô thị, bong bóng tài chính, lan truyền tin giả, thị trường điện, và kết hợp GA ([[Genetic Algorithms]]) để tác tử tự tiến hóa chiến lược.
- **Trong vault:** [[Complex Systems]] (nền lý thuyết), [[MOC - Tư duy hệ thống và Công cụ tư duy]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lập trình trực tiếp kết quả vĩ mô:** nếu viết "if nhiều xe → tạo ùn tắc" thì đó không phải emergence — quy tắc phải chỉ ở mức cá thể.
- **Bỏ qua dị biệt:** cho mọi agent cùng tốc độ, cùng ngưỡng phản ứng → mất chính điểm mạnh của ABM.
- **Quên hiệu chuẩn:** quy tắc cục bộ đẹp nhưng không khớp dữ liệu thực → mô hình trôi (cần [[Data Assimilation]] / Digital Twin).
- **Chạy tick đồng bộ vô điều kiện:** mất tính bất đồng bộ → đột sinh giả (xem [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]).
- Câu hỏi tự kiểm: (1) Quy tắc của tôi có ở mức cá thể không? (2) Tôi có thể chỉ ra emergence nào tự xuất hiện mà không được lập trình không? (3) Tham số quy tắc được hiệu chuẩn bằng dữ liệu nào?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Complex Systems]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Động lực học hệ thống]], [[Genetic Algorithms]], [[Discrete Event Simulation]], [[Digital Twin]]

## Liên kết trong vault

- [[Complex Systems]]
- [[Động lực học hệ thống]]
- [[Genetic Algorithms]]
- [[Discrete Event Simulation]]
- [[Digital Twin]]
- [[Từ System Dynamics đến Complexity Theory]]
- [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/system_dynamics_den_complexity_theory.md` (Phần 2, 4) và `_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md`.
- **Liên kết trong vault:** [[Complex Systems]] — nền lý thuyết; [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] — chạy quy mô lớn.
