---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222120006"
name: "Cellular Automata"
skos:prefLabel: "Cellular Automata"
skos:altLabel:
  - "CA"
  - "Tự động tế bào"
  - "Tự động hóa tế bào"
skos:definition: "Mô hình gồm một lưới ô rời rạc (grid), mỗi ô có trạng thái hữu hạn (ví dụ sống/chết), cập nhật ĐỒNG LOẠT theo từng nhịp dựa trên quy tắc cục bộ chỉ phụ thuộc trạng thái của ô và các ô láng giềng (von Neumann hoặc Moore neighborhood); điển hình là Game of Life của Conway."
skos:inScheme: "Computer Science"
skos:broader:
  - "[[Complex Systems]]"
skos:narrower: []
skos:related:
  - "[[Emergence]]"
  - "[[Agent-Based Modeling]]"
  - "[[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]"
dateCreated: "2026-12-22T12:50:00+07:00"
dateModified: "2026-12-22T12:50:00+07:00"
inLanguage: "vi"
keywords:
  - cellular-automata
  - game-of-life
  - emergence
  - grid
  - discrete
tags:
  - cellular-automata
  - game-of-life
  - emergence
  - grid
  - discrete
source: "_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md"
creativeWorkStatus: "growing"
---

# Cellular Automata

## Định nghĩa cốt lõi (Definition)

**Cellular Automata (CA)** là mô hình gồm: (1) một **lưới ô** rời rạc (1D, 2D hoặc cao hơn); (2) mỗi ô có **trạng thái hữu hạn** (đơn giản nhất: sống/chết); (3) một **quy tắc cục bộ** xác định trạng thái kế tiếp của ô dựa chỉ trên trạng thái hiện tại của nó và các ô láng giềng; (4) cập nhật **đồng loạt theo từng nhịp** (synchronous update) — cả lưới tính trạng thái mới từ trạng thái cũ, rồi hoán đổi. Điển hình: **Game of Life** của John Conway — 4 quy tắc sinh ra thế giới có "glider" bay, "oscillator" nhịp nhàng, thậm chí Turing-complete.

## Trực giác & ẩn dụ

CA giống **bàn cờ vô tận mà mọi quân đi cùng lúc**: không có "lượt" của riêng ai; mỗi ô nhìn hàng xóm (8 ô quanh nó) và quyết định sống/chết theo luật chung. Từ ba "hạt" đơn giản, những cấu trúc phức tạp tự di chuyển, tự sao chép — không ai vẽ chúng ra. Ẩn dụ lệch ở chỗ: trong CA, mọi ô **đồng nhất** (cùng quy tắc, không di chuyển) — khác với ABM nơi các agent dị biệt và di chuyển tự do.

## Giải trừu tượng: quy tắc Game of Life và bản chất "đồng bộ"

Bốn quy tắc của Game of Life (đếm 8 láng giềng Moore):

```python
# Trạng thái kế = f(trạng thái hiện tại của ô + 8 láng giềng)
alive_neighbors = count(grid[i-1:i+2, j-1:j+2]) - grid[i, j]
if grid[i, j] == 1:
    new = 1 if alive_neighbors in (2, 3) else 0   # sống: cần 2-3 hàng xóm
else:
    new = 1 if alive_neighbors == 3 else 0        # chết: đúng 3 → sinh
# CẢ LƯỚI tính new từ grid CŨ → gán đồng loạt (double buffering).
# Nếu xửa grid ngay khi duyệt: ô sau "thấy" kết quả ô trước
#   → quy tắc mất tính cục bộ thuần, kết quả phụ thuộc thứ tự duyệt.
```

Điểm kỹ thuật quan trọng nhất: **cập nhật đồng loạt từ trạng thái cũ** (double buffering) chính là điều khiến CA... và cũng là điều khiến nhịp `tick` GPU của [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] bị tố là "mất tính bất đồng bộ": một hệ tác tử bất đồng bộ bị ép vào khuôn CA sẽ sinh làn sóng đồng pha nhân tạo (**đột sinh giả**). Ngược lại, CA **đúng nghĩa** cần đồng bộ — đó là định nghĩa của nó. Phân biệt này quyết định: chọn CA khi hệ thật sự đồng nhất + đồng bộ; chọn ABM/PDES khi hệ dị biệt + bất đồng bộ.

## Ví dụ dẫn chứng (worked example)

Game of Life với "glider" — 5 ô sống xếp chữ L lệch: sau 4 thế hệ, toàn bộ cấu trúc **dịch chéo một ô**. Không ô nào "di chuyển" — mỗi ô chỉ sống/chết theo đếm hàng xóm — nhưng **mẫu hình** di chuyển. Tương tự: mô hình lan cháy rừng (ô cháy lan sang láng giềng theo xác suất), mô hình giao thông Nagel–Schreckenberg (ô = đoạn đường, ô bị chiếm = xe). Trong mỗi trường hợp: quy tắc dưới 10 dòng, hiện tượng vĩ mô hàng trăm dòng mô tả.

## So sánh & phân biệt

| Tiêu chí | **Cellular Automata** | [[Agent-Based Modeling]] | [[Động lực học hệ thống]] |
|---|---|---|---|
| Không gian | Lưới ô cố định, ô không di chuyển | Không gian tự do, agent di chuyển | Không cần không gian (bể chứa) |
| Cá thể | Đồng nhất (cùng quy tắc) | Dị biệt (thuộc tính, quy tắc riêng) | Gom chung (stock) |
| Thời gian | Đồng bộ tuyệt đối (tick) | Bất đồng bộ có thể | Liên tục |
| Đột sinh | Từ quy tắc cực giản + số lượng | Từ dị biệt + tương tác | Từ vòng phản hồi + độ trễ |
| Khi hợp | Lan truyền, quá trình vật lý trên lưới | Hành vi đa dạng, xã hội | Tồn lượng, vòng phản hồi |

## Ứng dụng trong vault & thực tế

- **Trong vault:** [[Emergence]] (đột sinh từ quy tắc tối giản — glider), [[Agent-Based Modeling]] (đối chiếu: dị biệt vs đồng nhất), [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] (tick đồng bộ biến ABM thành CA-like — đột sinh giả), [[Từ System Dynamics đến Complexity Theory]] (CA trong tầng công cụ của Complexity Theory), [[MOC - Nền tảng hình thức và Phân tích chương trình]].
- **Thực tế:** lan cháy rừng, xói mòn, phát triển đô thị, mã hóa/mật mã (CA dòng), thiết kế mạch, đồ họa procedural.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Cập nhật xửa ngay khi duyệt:** phá tính "đồng loạt từ trạng thái cũ" → kết quả phụ thuộc thứ tự duyệt ô (lỗi kinh điển khi cài Game of Life).
- **Nghĩ CA chỉ là đồ chơi:** Game of Life Turing-complete — mọi tính toán đều mô phỏng được.
- **Nhầm mô hình cần bất đồng bộ với CA:** ép hệ tác tử dị biệt vào khuôn CA làm mất dị biệt và sinh artifact (xem [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]).
- **Điều chỉnh quy tắc mà không tái chạy bộ kịch bản:** hành vi CA cực kỳ nhạy với quy tắc — đổi 1 số đổi cả thế giới.
- Câu hỏi tự kiểm: (1) Tôi có dùng hai mảng (cũ/mới) khi cập nhật lưới không? (2) Quy tắc của tôi có thuần cục bộ không (chỉ thấy hàng xóm)? (3) Cấu trúc vĩ mô nào đột sinh và tôi có thể đếm/đo nó không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Complex Systems]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Emergence]], [[Agent-Based Modeling]], [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]

## Liên kết trong vault

- [[Emergence]]
- [[Agent-Based Modeling]]
- [[Complex Systems]]
- [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/hieu_nang_va_danh_doi_nhan_qua_mo_phong_complexity.md` (Phần 3 — tick đồng bộ ≈ CA) và `_source/system_dynamics_den_complexity_theory.md` (Phần 3 — tầng công cụ).
- **Liên kết trong vault:** [[Emergence]] — glider là ví dụ đột sinh kinh điển; [[Agent-Based Modeling]] — đối chiếu dị biệt vs đồng nhất.
