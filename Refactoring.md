---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222120004"
name: "Refactoring"
skos:prefLabel: "Refactoring"
skos:altLabel:
  - "Tái cấu trúc mã nguồn"
  - "Tái cấu trúc code"
skos:definition: "Thay đổi cấu trúc nội bộ của mã nguồn (đặt lại tên, tách hàm, di chuyển code, đổi cách tổ chức dữ liệu) mà không thay đổi hành vi quan sát được từ bên ngoài — do Martin Fowler hệ thống hóa — nhằm nâng cao khả năng đọc, bảo trì và mở rộng."
skos:inScheme: "Programming & Software Engineering"
skos:broader:
  - "[[Programming]]"
skos:narrower: []
skos:related:
  - "[[Abstraction]]"
  - "[[Separation of Concerns]]"
  - "[[Data-Oriented Design]]"
  - "[[Giải quyết vấn đề bằng sự trừu tượng - phần 3]]"
dateCreated: "2026-12-22T12:30:00+07:00"
dateModified: "2026-12-22T12:30:00+07:00"
inLanguage: "vi"
keywords:
  - refactoring
  - extract-function
  - clean-code
  - programming
tags:
  - refactoring
  - extract-function
  - clean-code
  - programming
source: "_source/problem_solving_abstract_003.txt"
creativeWorkStatus: "growing"
---

# Refactoring

## Định nghĩa cốt lõi (Definition)

**Refactoring (tái cấu trúc)** là thay đổi cấu trúc nội bộ của mã nguồn **mà không thay đổi hành vi quan sát được từ bên ngoài**: cùng đầu vào → cùng đầu ra, cùng hiệu ứng phụ. Khác với viết tính năng mới (đổi *hệ thống làm gì*) và khác với tối ưu hiệu năng (đổi *chạy nhanh bao nhiêu*), refactoring chỉ đổi *hệ thống được tổ chức thế nào* — vì mục tiêu khả năng đọc, bảo trì và mở rộng. Martin Fowler hệ thống hóa thành danh mục các "mùi code" (code smells) và "liều thuốc" tương ứng; thao tác phổ biến nhất là **Extract to Function** — tách một khối code thành hàm có tên từ Problem Domain.

## Trực giác & ẩn dụ

Refactoring giống **dọn nhà trong khi vẫn đang sống trong đó**: sau mỗi buổi dọn, mọi thứ vẫn hoạt động bình thường (nấu ăn được, ngủ được) nhưng dễ tìm đồ hơn. Ai dọn "một phát ăn ngay" toàn căn nhà thì giữa chừng có ngày không nấu được cơm. Fowler rút thành quy tắc: **mũ hai đội không lẫn** — một buổi chỉ refactor, một buổi chỉ thêm tính năng, không bao giờ làm cả hai trong cùng một lần commit.

## Giải trừu tượng: điều kiện "giữ nguyên hành vi" và cơ chế Extract Function

Một phép refactor là **an toàn** khi và chỉ khi quan sát từ bên ngoài không đổi. Cơ chế của Extract Function:

```python
# TRƯỚC: khối code nằm lẫn trong hàm lớn
def tick():
    delta = (now() - last) / 1000      # ← khối này chỉ dùng last, trả về delta
    ...

# SAU: extract to function — 3 bước cơ chế
# (1) Chọn khối code cần tách
# (2) Xác định BIẾN VÀO (last — truyền làm tham số)
#     và BIẾN RA (delta — trả về giá trị)
# (3) Đặt tên từ Problem Domain: calculateDelta
def calculate_delta(last):
    return (now() - last) / 1000       # hành vi KHÔNG đổi

def tick():
    delta = calculate_delta(last)
    ...
```

Điều kiện an toàn thực hành: mỗi bước refactor **nhỏ** (tách một hàm, đổi một tên), sau mỗi bước **chạy lại bộ test** (lưới an toàn — không có test thì refactor là đánh cược), và **commit sau mỗi bước** để có điểm quay lại. Các phép refactor kinh điển: Extract Function, Rename, Move Function, Replace Magic Number with Constant, Introduce Parameter Object.

## Ví dụ dẫn chứng (worked example)

Trong [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]], hàm `tick()` bị trộn nhiều tầng trừu tượng. Chuỗi refactor: (1) extract `calculateDelta` (tầng platform tách ra); (2) extract `checkCollisions` (vòng lặp va chạm); (3) extract `displaySpaceship`, `displayAsteroids`, `displayScore`, `displayHealth`. Kết quả không đổi bất kỳ pixel nào trên màn hình — nhưng ngay khi đọc `tick()` mới, **lộ ra bug**: có `displayAsteroids` mà thiếu `displayShots` (nguyên nhân shots không hiện ở phần trước). Refactoring không sửa bug trực tiếp — nó làm bug **không còn chỗ nấp**.

## So sánh & phân biệt

| Tiêu chí | **Refactoring** | Thêm tính năng | Tối ưu hiệu năng | Viết lại (rewrite) |
|---|---|---|---|---|
| Hành vi quan sát | Không đổi | Thêm | Đổi (thời gian) | Có thể đổi |
| Mục tiêu | Cấu trúc, khả năng đọc | Chức năng | Tốc độ/bộ nhớ | Bắt đầu lại |
| Kỹ thuật an toàn | Test + bước nhỏ | Test | Profiler + benchmark | Kế hoạch chuyển đổi |
| Nguy cơ | Quên giữ hành vi | Bug logic | Tối ưu chỗ sai | Mất tính năng ngầm |

Refactoring **gần** tối ưu hiệu năng nhưng khác: tối ưu có thể đổi cấu trúc dữ liệu (ví dụ [[Data-Oriented Design]] đổi AoS → SoA) — vẫn phải giữ hành vi, nhưng mục tiêu là tốc độ; và thường cần profiler dẫn đường thay vì mắt thường.

## Ứng dụng trong vault & thực tế

- **Trong chuỗi Problem Solving:** phần 3 — toàn bộ `tick()` được refactor trước khi hoàn thành tính năng; kết quả là bug lộ ra và tính năng cuối hoàn thành "took like no time at all".
- **Quy tắc đá code:** refactor *trước khi* thêm tính năng (làm đường), refactor *sau khi* thêm (dọn dẹp) — nhưng tách commit.
- **Kết nối [[Data-Oriented Design]]:** đổi AoS → SoA là một phép refactor cấu trúc dữ liệu lớn — cần test chặt vì hành vi "quan sát được" gồm cả thời gian.
- **Trong vault:** [[Programming]], [[Abstraction]], [[Separation of Concerns]], [[MOC - Nền tảng hình thức và Phân tích chương trình]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Refactor + thêm tính năng trong một lần commit:** hai "mũ" lẫn nhau — khi có bug không biết do refactor hay do tính năng.
- **Refactor không có lưới an toàn:** không test → "giữ nguyên hành vi" chỉ là niềm tin.
- **Refactor theo thẩm mỹ cá nhân vô tận:** không có tiêu chí dừng — mỗi lần refactor phải gắn với một mục tiêu (chuẩn bị thêm tính năng, sửa chỗ khó đọc).
- **Đổi tên mà quên cập nhật hết tham chiếu:** dùng công cụ rename của IDE, không tìm-thay thế thủ công.
- **Quá tham trừu tượng:** tách hàm quá nhỏ sinh ra "rừng hàm" — quay lại làm code khó hiểu ([[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] cảnh báo: "so many functions that we create a complex of caves where you actually do get lost").
- Câu hỏi tự kiểm: (1) Sau bước refactor này, hành vi quan sát được có đổi không — test nào chứng minh? (2) Tôi có đang đội hai mũ cùng lúc không? (3) Tiêu chí dừng của đợt refactor là gì?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Programming]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Abstraction]], [[Separation of Concerns]], [[Data-Oriented Design]], [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]]

## Liên kết trong vault

- [[Programming]]
- [[Abstraction]]
- [[Separation of Concerns]]
- [[Data-Oriented Design]]
- [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]]
- [[MOC - Nền tảng hình thức và Phân tích chương trình]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/problem_solving_abstract_003.txt` (Phần 1 — extract to function, rename).
- **Liên kết trong vault:** [[Giải quyết vấn đề bằng sự trừu tượng - phần 3]] — ví dụ refactor `tick()` lộ bug; [[Abstraction]] — mục tiêu của refactor là mức trừu tượng đúng.
