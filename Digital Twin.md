---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261222110003"
name: "Digital Twin"
skos:prefLabel: "Digital Twin"
skos:altLabel:
  - "Bản sao kỹ thuật số"
  - "Bản sao số"
skos:definition: "Bản sao ảo (mô hình mô phỏng) của một hệ thống vật lý — nhà máy, lưới điện, chuỗi cung ứng — được đồng bộ trạng thái liên tục với dữ liệu cảm biến IoT/ERP theo thời gian thực, dùng để dự báo vận hành, chạy kịch bản what-if an toàn và phản hồi quyết định ngược về hệ thống thật."
skos:inScheme: "Data Analytics & Thinking Tools"
skos:broader: []
skos:narrower: []
skos:related:
  - "[[Data Assimilation]]"
  - "[[Agent-Based Modeling]]"
  - "[[Động lực học hệ thống]]"
dateCreated: "2026-12-22T11:30:00+07:00"
dateModified: "2026-12-22T11:35:00+07:00"
inLanguage: "vi"
keywords:
  - digital-twin
  - iot
  - simulation
  - what-if
tags:
  - digital-twin
  - iot
  - simulation
  - what-if
source: "_source/system_dynamics_den_complexity_theory.md"
creativeWorkStatus: "growing"
---

# Digital Twin

## Định nghĩa cốt lõi (Definition)

**Digital Twin** là bản sao ảo của một hệ thống vật lý, được **đồng bộ trạng thái liên tục** với hệ thống thật qua dữ liệu cảm biến IoT, camera, hệ thống quản trị (ERP/MES). Khác với mô hình mô phỏng thuần (chạy trong môi trường giả định để khám phá quy luật), Digital Twin **sống cùng nhịp** với đối tượng thật: hiện trạng được nạp liên tục, dự báo được hiệu chỉnh, và quyết định được phản hồi ngược xuống hệ thống vật lý. Ba vai trò: (1) đồng bộ trạng thái thời gian thực; (2) neo mô hình sát thực tế (chống trôi — cùng [[Data Assimilation]]); (3) chạy kịch bản what-if an toàn trước khi can thiệp thật.

## Trực giác & ẩn dụ

Digital Twin giống **hồ sơ bệnh án điện tử của một nhà máy**: bác sĩ (người vận hành) không cần mổ xem bên trong — hồ sơ cập nhật liên tục từ máy đo (cảm biến), dự báo diễn tiến dựa trên tiền sử, và thử "nếu dùng liệu trình A thì dự kiến thế nào" trước khi kê đơn thật. Ẩn dụ lệch ở chỗ: hồ sơ bệnh án chỉ ghi chép, còn Digital Twin **chạy được** — nó là mô hình động lực học, không chỉ là bảng dữ liệu.

## Giải trừu tượng: vòng đồng bộ kép

Digital Twin = **mô hình động lực học** (SD/ABM/DES) + **vòng dữ liệu hai chiều**:

```python
while running:                                  # vận hành liên tục
    z = iot.read()                              # cảm biến: trạng thái thật
    x_est = data_assimilation(x_model, z)       # đồng hóa: kéo mô hình về thực tế
    x_model = x_est                             # chống trôi (model drift)
    if need_decision(x_est):
        scenario = twin.simulate(policy_A)      # what-if trên bản sao ảo
        if scenario.risk < threshold:
            actuate(scenario.actions)           # phản hồi về hệ thống THẬT
        else:
            alert(operator, scenario)           # cảnh báo người vận hành
```

Điểm kỹ thuật quyết định độ tin cậy: **tần suất đồng bộ** (mỗi giây? mỗi phút?), **độ trễ mạng**, và chất lượng [[Data Assimilation]] (EnKF/Particle cho hệ phi tuyến). Nếu đồng hóa yếu, twin trôi — quyết định what-if dựa trên một thế giới ảo đã lệch.

## Ví dụ dẫn chứng (worked example)

Một kho phân phối chạy Digital Twin gồm mô hình DES của luồng hàng + trạng thái thực từ quét barcode mỗi 30 giây. Sáng thứ Hai, hai xe tải đến trễ 3 giờ. Twin cập nhật: phương án "ưu tiên đơn sàn thương mại điện tử" dự báo 12% đơn trễ hạn; phương án "gộp chuyến" dự báo 4% nhưng cần thêm 2 nhân viên đêm. Người quản lý chạy cả hai kịch bản trên twin (không đụng kho thật), chọn phương án gộp, và lệnh sắp xếp được gửi xuống hệ thống điều hành thật. Toàn bộ thử nghiệm diễn ra trong 20 phút, không rủi ro thao tác sai trên hàng thật.

## So sánh & phân biệt

| Tiêu chí | **Digital Twin** | Mô hình mô phỏng thuần (SD/ABM/DES) | Dashboard giám sát |
|---|---|---|---|
| Đồng bộ dữ liệu thật | Liên tục, hai chiều | Một lần khi hiệu chuẩn | Chỉ hiển thị, không mô hình |
| Chạy what-if | Có, trên trạng thái hiện tại | Có, trên trạng thái giả định | Không |
| Phản hồi điều khiển | Có (đóng vòng) | Không | Không |
| Rủi ro chính | Twin trôi nếu đồng hóa yếu | Không bám thực tế | Ảo giác "đã giám sát là an toàn" |

Digital Twin khác **dashboard**: dashboard trả lời "đang xảy ra gì", twin trả lời "nếu làm X thì sẽ xảy ra gì". Digital Twin khác **mô hình nghiên cứu**: twin bám một đối tượng vật lý cụ thể và sống cùng nó.

## Ứng dụng trong vault & thực tế

- **Chuỗi mô phỏng trong vault:** [[Từ System Dynamics đến Complexity Theory]] (vai trò của twin trong chu trình 4 giai đoạn với ABM + GA) → [[Data Assimilation]] (kỹ thuật chống trôi) → [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]] (chạy twin quy mô tỷ tác tử).
- **Thực tế:** nhà máy (bảo trì dự đoán, what-if dây chuyền), lưới điện (khôi phục sau sự cố), chuỗi cung ứng (kịch bản gián đoạn), bệnh viện (luồng bệnh nhân theo ca).
- **Trong vault:** [[Động lực học hệ thống]], [[Agent-Based Modeling]], [[MOC - Tư duy hệ thống và Công cụ tư duy]].

## Sai lầm thường gặp & câu hỏi tự kiểm

- **"Có mô hình + có dữ liệu là có twin."** Nếu không có vòng đồng hóa liên tục, mô hình sẽ trôi khỏi thực tế chỉ sau vài giờ — đó là mô hình tĩnh, không phải twin.
- **Twin chạy nhanh hơn thật là đủ.** Phải chạy nhanh hơn **để ra quyết định kịp** — nếu dự báo 2 giờ sau đến tay sau 3 giờ, giá trị what-if mất.
- **Tin twin tuyệt đối:** twin là mô hình có giả định; quyết định quan trọng cần human-in-the-loop và cảnh báo độ không chắc chắn.
- **Bỏ qua an ninh:** twin kết nối hai chiều với hệ thống vật lý là bề mặt tấn công (OT security) — tấn công twin = điều khiển nhà máy.
- Câu hỏi tự kiểm: (1) Trạng thái twin lệch thực tế bao nhiêu, đo bằng cách nào? (2) Kịch bản what-if có được phê duyệt bởi ai trước khi tác động thật? (3) Nếu cảm biến mất tín hiệu 1 giờ, twin làm gì?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** — (top concept)
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[Data Assimilation]], [[Agent-Based Modeling]], [[Động lực học hệ thống]]

## Liên kết trong vault

- [[Data Assimilation]]
- [[Agent-Based Modeling]]
- [[Động lực học hệ thống]]
- [[Từ System Dynamics đến Complexity Theory]]
- [[Hiệu năng và đánh đổi nhân quả trong mô phỏng Complexity]]
- [[MOC - Tư duy hệ thống và Công cụ tư duy]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn gốc:** `_source/system_dynamics_den_complexity_theory.md` (Phần 2, 4).
- **Liên kết trong vault:** [[Data Assimilation]] — kỹ thuật đồng bộ lõi; [[Agent-Based Modeling]] — động cơ mô phỏng bên trong twin.
