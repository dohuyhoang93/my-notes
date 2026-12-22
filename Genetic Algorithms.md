---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222110005"
name: "Genetic Algorithms"
skos:prefLabel: "Genetic Algorithms"
skos:altLabel:
  - "GA"
  - "Thuật toán di truyền"
  - "Evolutionary computation"
skos:definition: "Thuật toán tối ưu tìm cảm hứng từ tiến hóa sinh học (John Holland, Viện Santa Fe): một quần thể các lời giải (bộ gen) được đánh giá bằng hàm thích nghi (fitness), rồi qua các thế hệ được chọn lọc, lai ghép (crossover) và đột biến (mutation) để tiến hóa về cấu hình tối ưu trong không gian tham số phi tuyến mà phương pháp giải tích không giải nổi."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader:
  - "[[Complex Systems]]"
skos:narrower: []
skos:related:
  - "[[Agent-Based Modeling]]"
  - "[[Complex Systems]]"
  - "[[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]"
dateCreated: "2026-12-22T11:50:00+07:00"
dateModified: "2026-12-22T11:55:00+07:00"
inLanguage: "vi"
keywords:
  - genetic-algorithms
  - ga
  - fitness
  - crossover
  - mutation
  - optimization
tags:
  - genetic-algorithms
  - ga
  - fitness
  - crossover
  - mutation
  - optimization
source: "_source/system_dynamics_den_complexity_theory.md"
creativeWorkStatus: "growing"
---

# Genetic Algorithms

## Định nghĩa cốt lõi (Definition)

**Genetic Algorithms (GA)** là thuật toán tối ưu mô phỏng tiến hóa sinh học: thay vì giải phương trình, GA duy trì một **quần thể** các lời giải ứng viên (mỗi lời giải là một "bộ gen"), đánh giá chúng bằng **hàm thích nghi (fitness function)**, rồi qua từng thế hệ áp dụng **chọn lọc** (giữ cái tốt), **lai ghép (crossover)** (trộn hai lời giải tốt) và **đột biến (mutation)** (thay đổi ngẫu nhiên để khám phá) — quần thể dần tiến hóa về vùng tối ưu. John Holland phát triển GA tại Viện Santa Fe, gắn nó với Complexity Theory: khi gắn GA vào [[Agent-Based Modeling]], mô hình tĩnh trở thành **hệ thống thích nghi phức tạp** — tác tử tự tiến hóa quy tắc hành xử.

## Trực giác & ẩn dụ

GA giống **chọn giống lúa của nông dân**: không hiểu toàn bộ di truyền học, nhưng biết gieo cả một cánh đồng, chọn bông tốt nhất để lấy hạt, trộn phấn của hai cây tốt, và occasionally để thiên nhiên "tung xúc xắc" (đột biến) — sau nhiều vụ, giống lúa tốt dần lên. Không cần biết "công thức" của giống lúa hoàn hảo — chỉ cần **đo được** cái nào tốt hơn cái nào (fitness) và có cách trộn/xáo trộn (crossover/mutation).

## Giải trừu tượng: vòng tiến hóa và hai lực cân bằng

```python
population = random_genomes(N)                 # quần thể khởi đầu: ngẫu nhiên
for gen in range(generations):
    fitness = [evaluate(g) for g in population]  # ĐÁNH GIÁ: đo, không suy luận
    parents  = select(population, fitness)       # CHỌN LỌC: tốt sống sót
    children = crossover(parents)                # LAI GHÉP: trộn hai lời giải tốt
    mutate(children, rate=p)                     # ĐỘT BIẾN: khám phá ngẫu nhiên
    population = children + elite                # ưu tú được giữ lại
```

Hai lực phải **cân bằng**: chọn lọc + crossover là lực **khai thác** (exploitation — hội tụ về cái đã biết tốt); mutation là lực **khám phá** (exploration — nhảy sang vùng chưa thử). Mutation quá nhỏ → quần thể hội tụ sớm về tối ưu cục bộ (premature convergence); quá lớn → trở thành tìm kiếm ngẫu nhiên, không nhớ gì. Không gian phi tuyến có vô số tối ưu cục bộ chính là lý do cần cặp lực này thay vì gradient descent.

**Ở quy mô 1 tỷ agent:** mỗi thế hệ GA cần đánh giá fitness = chạy mô phỏng ABM đầy đủ → vét cạn tốn hàng tháng. Giải pháp: **Surrogate-Assisted GA** — huấn luyện mô hình học máy xấp xỉ hàm gen → kết quả, chạy GA trên surrogate, chỉ kiểm chứng trên ABM thật ở thế hệ cuối (chi tiết: [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]).

## Ví dụ dẫn chứng (worked example)

Tối ưu lịch tín hiệu 20 nút giao thông: mỗi bộ gen là vector thời lượng đèn xanh (20 số). Fitness = thời gian chờ trung bình mô phỏng trên ABM giao thông. Thế hệ 1: bộ gen ngẫu nhiên — chờ trung bình 240 giây. Sau 200 thế hệ (mỗi thế hệ đánh giá 50 bộ gen × mô phỏng 15 phút mô phỏng): chờ trung bình 95 giây. Không kỹ sư nào viết được "công thức" lịch tín hiệu đó — GA **khám phá** trong không gian 20 chiều mà hàm mục tiêu không có đạo hàm tường minh và có nhiều tối ưu cục bộ.

## So sánh & phân biệt

| Tiêu chí | **Genetic Algorithms** | Gradient descent | Tìm kiếm ngẫu nhiên thuần | Giải tích (toán) |
|---|---|---|---|---|
| Cần | Chỉ cần hàm fitness đo được | Cần đạo hàm, hàm liên tục | Chỉ cần hàm fitness | Cần cấu trúc toán đẹp |
| Điểm mạnh | Không cần đạo hàm; đa cực; song song tốt | Nhanh khi khả thi | Đơn giản | Chứng minh được tối ưu |
| Điểm yếu | Tốn nhiều lần đánh giá; không chứng minh tối ưu toàn cục | Kẹt tối ưu cục bộ; cần đạo hàm | Không hội tụ | Hiếm khi khả thi với hệ phức hợp |
| Khí sang trọng | Exploration + exploitation | Chỉ exploitation | Chỉ exploration | — |

## Ứng dụng trong vault & thực tế

- **Chuỗi trong vault:** [[Từ System Dynamics đến Complexity Theory]] (GA = "cơ chế thích nghi" trong chu trình 4 giai đoạn) → [[Agent-Based Modeling]] (GA biến ABM tĩnh thành hệ thích nghi) → [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] (surrogate + CMA-ES ở quy mô tỷ).
- **Thực tế:** tối ưu lịch sản xuất, thiết kế antenna/khung máy bay (NASA evolved antenna), chiến lược trading, phân phối tài nguyên cứu trợ (ví dụ trong [[Luân lý học]] — mỗi truyền thống đạo đức đưa fitness khác nhau).
- **Trong vault:** [[Complex Systems]], [[Agent-Based Modeling]], [[MOC - Tư duy hệ thống và Công cụ tư duy]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Fitness sai mục tiêu:** tối ưu "thời gian chờ" có thể sinh lịch bất công hoặc bỏ sót xe khẩn cấp — hàm thích nghi phải mã hóa đúng giá trị đa chiều (xem [[Luân lý học]]: lựa chọn hàm fitness là quyết định đạo đức).
- **Hội tụ sớm:** mutation quá nhỏ, áp lực chọn lọc quá lớn → cả quần thể thành bản sao; cần giữ đa dạng.
- **Vét cạn ở quy mô lớn:** mỗi thế hệ = một lần chạy ABM đầy đủ → phải dùng surrogate/CMA-ES.
- **Quên kiểm chứng trên mô hình thật:** surrogate chỉ là xấp xỉ — bộ gen "tốt trên surrogate" phải được verify trên ABM đầy đủ.
- Câu hỏi tự kiểm: (1) Fitness của tôi đo đúng giá trị nghiệp vụ không, hay chỉ đo cái dễ đo? (2) Tỷ lệ mutation và áp lực chọn lọc có cân bằng không? (3) Ở quy mô này, có cần surrogate không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Complex Systems]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Agent-Based Modeling]], [[Complex Systems]], [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]

## Liên kết trong vault

- [[Complex Systems]]
- [[Agent-Based Modeling]]
- [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]
- [[Từ System Dynamics đến Complexity Theory]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/system_dynamics_den_complexity_theory.md` (Phần 4) và `_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md` (Phần 1–2).
- **Liên kết trong vault:** [[Agent-Based Modeling]] — GA biến ABM thành hệ thích nghi; [[Complex Systems]] — nền lý thuyết (Holland, Santa Fe).
