---

"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:HowTo"
identifier: "20261209000011"
name: "PFMECA - RPN - APN"
description: "Hướng dẫn phân biệt AP với RPN Cách dễ hiểu nhất"
genre: "Industrial Automation & Lean"
inLanguage: "vi"
dateCreated: "2026-12-09T00:00:00+07:00"
dateModified: "2026-12-17T17:37:00+07:00"

source: "https://vi.wikipedia.org/wiki/PFMEA"
creativeWorkStatus: "growing"
keywords:
  - pfmeca
  - rpn
  - ap
  - risk-priority
tags:
  - pfmeca
  - rpn
  - ap
  - risk-priority
isPartOf:
  - "[[MOC - Tự động hóa và Lean]]"
mentions:
  - "[[PFMECA]]"
  - "[[RPN-AP]]"
about:
  - "PFMECA"
  - "RPN/AP"
---


# PFMECA - RPN - APN

## Overview
Hướng dẫn phân biệt AP với RPN
## Content
Cách dễ hiểu nhất là:

> **RPN trả lời câu hỏi: "Rủi ro này lớn bao nhiêu?"**
> 
> **AP trả lời câu hỏi: "Tôi có phải hành động ngay không?"**

Đây là khác biệt cốt lõi giữa hai phương pháp.

---

# 1. RPN là gì?

Công thức:

RPN=S×O×DRPN = S \times O \times DRPN=S×O×D

Trong đó:

- S = Severity
- O = Occurrence
- D = Detection

Ví dụ:

|S|O|D|RPN|
|---|---|---|---|
|10|1|1|10|
|5|5|5|125|

Nếu chỉ dùng RPN:

➡️ RPN=125 nguy hiểm hơn RPN=10.

Nhưng thực tế chưa chắc đúng.

---

# 2. AP là gì?

AP không dùng phép nhân.

AP xem:

1. Severity cao hay không?
2. Occurrence cao hay không?
3. Detection có kém hay không?

Sau đó kết luận:

- H = High
- M = Medium
- L = Low

---

# Ví dụ điển hình để thấy nhược điểm của RPN

## Trường hợp 1: Sai mạch Emergency Stop

|Chỉ số|Giá trị|
|---|---|
|S|10|
|O|1|
|D|1|

RPN:

10×1×1=1010 \times 1 \times 1 = 1010×1×1=10

### Theo RPN

Nguy cơ thấp.

### Theo AP

AP = H

Lý do:

- Liên quan an toàn
- Có thể gây tai nạn

⇒ Phải xử lý ngay.

---

## Trường hợp 2: Trầy nhẹ mặt tủ điện

|Chỉ số|Giá trị|
|---|---|
|S|4|
|O|5|
|D|6|

RPN:

4×5×6=1204 \times 5 \times 6 = 1204×5×6=120

### Theo RPN

120 > 10

Có vẻ nguy hiểm hơn trường hợp 1.

### Theo AP

AP = L hoặc M

Vì:

- Chỉ ảnh hưởng thẩm mỹ
- Không ảnh hưởng an toàn

---

# 3. RPN có nhược điểm gì?

RPN coi:

10×2×210 \times 2 \times 210×2×2

và

5×4×25 \times 4 \times 25×4×2

là tương đương.

Ví dụ:

|S|O|D|RPN|
|---|---|---|---|
|10|2|2|40|
|5|4|2|40|

Cùng RPN = 40.

Nhưng:

- Dòng 1 có thể gây thương tích.
- Dòng 2 chỉ gây lỗi vận hành.

Rõ ràng dòng 1 phải ưu tiên hơn.

RPN không phản ánh được điều này.

---

# 4. AP giải quyết như thế nào?

AP ưu tiên Severity trước.

Một cách nhớ:

Plain Text

Bước 1:

S >= 9 ?

Có → H gần như chắc chắn

Bước 2:

S = 7~8 ?

Xem O và D

Bước 3:

S <= 4 ?

Thường là L

---

# So sánh trực quan

|Tiêu chí|RPN|AP|
|---|---|---|
|Cách tính|S×O×D|Ma trận AIAG-VDA|
|Kết quả|1 → 1000|H/M/L|
|Có xét an toàn đặc biệt không?|Không|Có|
|Có thể bỏ sót lỗi nghiêm trọng?|Có|Hạn chế|
|Dễ tính toán|Rất dễ|Cần bảng tra|
|Được AIAG-VDA khuyến nghị hiện nay|Không|Có|

---

# Khi nào dùng RPN?

RPN vẫn hữu ích để:

- So sánh trước và sau cải tiến.
- Đo xu hướng giảm rủi ro.
- Báo cáo nội bộ.

Ví dụ:

### Trước cải tiến

|S|O|D|RPN|
|---|---|---|---|
|8|6|5|240|

### Sau cải tiến

|S|O|D|RPN|
|---|---|---|---|
|8|2|2|32|

⇒ RPN giảm từ 240 xuống 32.

Dễ nhìn thấy hiệu quả cải tiến.

---

# Khi nào dùng AP?

AP dùng để quyết định:

✅ Có cần hành động không?

✅ Hành động gấp hay không?

✅ Ưu tiên nguồn lực cho lỗi nào?

Ví dụ trong PFMEA tủ điện:

|Failure Mode|RPN|AP|Ưu tiên|
|---|---|---|---|
|Sai đấu E-Stop|20|H|1|
|Sai chương trình PLC|90|H|2|
|Sai nhãn dây|144|M|3|
|Trầy sơn cửa tủ|80|L|4|

Mặc dù RPN của "Sai nhãn dây" lớn hơn "Sai đấu E-Stop", nhưng AP cho thấy lỗi E-Stop phải xử lý trước.

---

### Kết luận ngắn gọn

- **RPN = Độ lớn rủi ro (Risk Score).**
- **AP = Mức ưu tiên hành động (Action Priority).**
- **RPN dùng để đo lường.**
- **AP dùng để ra quyết định.**
- Trong AIAG-VDA hiện nay, **AP quan trọng hơn RPN**, đặc biệt với các lỗi có **Severity cao (S ≥ 9)** liên quan đến an toàn, pháp lý hoặc chức năng quan trọng của sản phẩm.
## Related Notes