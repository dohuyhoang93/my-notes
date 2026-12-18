---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261217180039"
name: "MCP (Model Context Protocol)"
skos:prefLabel: "MCP (Model Context Protocol)"
skos:altLabel:
  - "Model Context Protocol"
  - "MCP"
skos:definition: "Giao thức mở chuẩn hoá cách mô hình/agent kết nối với công cụ, dữ liệu và tài nguyên bên ngoài qua một giao diện thống nhất (tools, resources, prompts)."
skos:inScheme: "Artificial Intelligence & LLM"
skos:broader:
  - "[[AI-Agent]]"
skos:narrower: []
skos:related:
  - "[[AI-Agent]]"
  - "[[Prompt-Engineering]]"
  - "[[Human-in-the-loop]]"
dateCreated: "2026-12-17T18:00:39+07:00"
dateModified: "2026-12-18T23:26:00+07:00"
inLanguage: "vi"
keywords:
  - mcp
  - model-context-protocol
  - tool-use
  - agent
tags:
  - mcp
  - model-context-protocol
  - tool-use
  - agent
source: "https://modelcontextprotocol.io/"
creativeWorkStatus: "growing"
---

# MCP (Model Context Protocol)

## Định nghĩa cốt lõi (Definition)

**Model Context Protocol (MCP)** là một giao thức mở chuẩn hoá cách mô hình ngôn ngữ và tác nhân AI kết nối với công cụ, dữ liệu và tài nguyên bên ngoài qua một giao diện thống nhất. Thay vì mỗi ứng dụng tự viết tích hợp riêng cho từng nguồn dữ liệu hay dịch vụ, MCP định nghĩa một **client** (ứng dụng, agent, IDE, trợ lý) nói chuyện với một **server** (dịch vụ cung cấp năng lực) theo các thông điệp chuẩn, thường dựa trên JSON-RPC. Giao thức được giới thiệu vào cuối năm 2024 và công khai đặc tả tại `modelcontextprotocol.io`; là khái niệm con của [[AI-Agent]], nó tách phần tích hợp khỏi phần suy luận của mô hình.

## Trực giác & ẩn dụ

Ẩn dụ quen thuộc: **cổng USB-C cho ứng dụng AI**. Trước khi có chuẩn chung, mỗi thiết bị một loại dây, mỗi tác nhân một kiểu tích hợp. Khi có một chuẩn giao diện, nhà cung cấp công cụ làm một "đầu cắm", và nhiều ứng dụng khác nhau đều dùng được. MCP làm điều tương tự cho ngữ cảnh và công cụ: một server có thể phục vụ nhiều client mà không phải viết lại từng cặp.

Ẩn dụ thứ hai là **bảng menu và người phục vụ trong nhà hàng**: client hỏi "quán có món gì, cần nguyên liệu gì" (khám phá công cụ), rồi gọi món cụ thể; server trả kết quả hoặc từ chối. Chỗ ẩn dụ không khớp: công cụ không chỉ "trả món" mà có thể gây **tác dụng phụ** (ghi tệp, gửi email, gọi API tốn tiền), và thực đơn có thể do chính nội dung độc hại chèn vào. Vì thế MCP chỉ giải quyết bài toán kết nối, không thay thế phân quyền, xác thực và duyệt của con người.

## Các tầng trừu tượng: từ lý thuyết tới thực hành

| Tầng | Nội dung | Vấn đề tồn đọng |
|---|---|---|
| **Mô hình giao tiếp** | Client–server, thông điệp có cấu trúc (JSON-RPC), khám phá năng lực khi kết nối | Không quyết định nội dung có đúng đắn hay không |
| **Ba loại năng lực** | **Tools** (hàm gọi được, có tham số và kết quả), **Resources** (dữ liệu/tài nguyên đọc), **Prompts** (mẫu tương tác) | Ranh giới giữa đọc và ghi phải do thiết kế quy định |
| **Tầng ứng dụng agent** | Agent dùng mô tả công cụ để lập kế hoạch và gọi; kết quả được đưa lại vào ngữ cảnh; liên hệ [[Prompt-Engineering]] | Cần giới hạn vòng lặp, ngân sách và định dạng kết quả |
| **Tầng bảo mật & kiểm soát** | Xác thực client/server, phân quyền tối thiểu, kiểm tra tham số, xác nhận trước tác dụng phụ | [[Human-in-the-loop]] và log kiểm toán cho hành động rủi ro |
| **Hệ sinh thái** | Nhiều server công cụ dùng chung cho nhiều client, giảm tích hợp N×M thành N+M | Chất lượng, tin cậy và độ an toàn của server bên thứ ba |

## Ví dụ dẫn chứng (worked example)

*(Ví dụ minh hoạ tự chế, không phải đoạn mã hay phiên bản đặc tả cụ thể.)*

Một nhóm làm việc có kho ghi chú và hệ thống theo dõi công việc. Thay vì viết tích hợp riêng cho từng công cụ AI, họ dựng hai server MCP nội bộ: một server **đọc tài liệu** (cung cấp resource là các ghi chú có cấu trúc) và một server **quản lý công việc** (cung cấp tool tạo công việc). Các ứng dụng client khác nhau đều kết nối được.

Một phiên minh hoạ:

1. **Khám phá:** client kết nối, nhận danh sách năng lực từ hai server — resource "ghi chú theo chủ đề", tool "tạo công việc", prompt mẫu "tóm tắt và đề xuất việc cần làm".
2. **Đọc:** người dùng hỏi "từ ghi chú tuần này, việc nào còn treo?". Agent đọc resource tương ứng rồi tổng hợp. Đây là thao tác chỉ đọc, rủi ro thấp.
3. **Đề xuất ghi:** agent soạn 2 đề xuất công việc nhưng **chưa gọi tool ghi**. Chính sách quy định mọi tool có tác dụng phụ phải được người dùng xác nhận, phù hợp tinh thần [[Human-in-the-loop]].
4. **Thực thi có kiểm soát:** sau khi người dùng duyệt, client gọi tool "tạo công việc" với tham số đã kiểm tra hình dạng; server trả về mã công việc, client ghi nhật ký.
5. **Lỗi:** nếu tham số thiếu trường bắt buộc, server trả lỗi có cấu trúc và agent sửa trong giới hạn số lần thử. Nếu server từ chối vì quyền thiếu, agent dừng và báo người thay vì thử lại mù quáng.

Điểm cốt lõi của ví dụ: MCP chuẩn hoá *cách nói chuyện* giữa client và server, nhờ đó giảm số tích hợp phải tự viết, nhưng **quyền và trách nhiệm** vẫn phải thiết kế ở tầng ứng dụng.

## So sánh & phân biệt

| Tiêu chí | **MCP** | **Gọi hàm (function calling) của mô hình** | **API tích hợp riêng** | **RAG** |
|---|---|---|---|---|
| Vai trò | Giao thức mở kết nối client–server | Cơ chế để mô hình sinh lời gọi công cụ | Hợp đồng của từng dịch vụ | Kỹ thuật truy hồi tri thức |
| Phạm vi | Chuẩn hoá công cụ, tài nguyên, prompt mẫu | Cú pháp đầu ra của một lượt gọi | Chỉ một cặp ứng dụng–dịch vụ | Tìm đoạn văn liên quan |
| Quan hệ | Có thể mang tool/resource tới client; client dùng function calling để gọi | Là cơ chế thực thi phía mô hình | Từng ứng dụng tự viết N×M tích hợp | Có thể cung cấp dữ liệu qua resource hoặc tool |
| Giới hạn | Không bảo đảm an toàn/đúng đắn tự động | Phụ thuộc mô hình, có thể gọi sai | Phình to, khó tái sử dụng | Không thay thế hành động |

Phân biệt thêm: **MCP không phải một mô hình** cũng không phải một ngôn ngữ lập trình; nó là giao diện. **MCP khác [[Prompt-Engineering]]**: prompt thiết kế chỉ dẫn cho mô hình, còn MCP tổ chức cách công cụ và dữ liệu hiện diện với mô hình. Với [[AI Hallucination]], MCP giúp đưa dữ liệu thật vào tác nhân, nhưng dữ liệu từ server bên ngoài vẫn có thể sai hoặc bị thao túng.

## Ứng dụng trong vault & thực tế

- **Trong vault:** [[AI-Agent]] là khái niệm cha trực tiếp; [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]] nêu ý tưởng cung cấp kho tri thức có cấu trúc cho tác nhân qua MCP dưới dạng công cụ truy vấn đồ thị. [[Sử dụng LangGraph để điều phối các tác nhân]] cho thấy lớp điều phối nhiều tác nhân cần phân quyền, log và cổng người duyệt — những yêu cầu đặt lên bất kỳ công cụ nào agent gọi qua MCP.
- **Thực tế:** kết nối trợ lý lập trình với cơ sở dữ liệu, hệ thống quản lý tệp, trình quản lý ticket, công cụ tìm kiếm nội bộ; cho phép nhiều ứng dụng dùng chung một server công cụ của tổ chức.
- **Điểm thiết kế quan trọng:** tách biệt môi trường đọc (resources) khỏi hành động ghi (tools), đặt tên và mô tả công cụ rõ ràng cho mô hình, kiểm tra tham số trước khi thực thi, giới hạn quyền, xác nhận với người dùng ở điểm rủi ro và ghi log để kiểm toán.

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Lỗi 1 — Nghĩ MCP là bảo mật tự động:** giao thức chỉ là đường truyền; xác thực, phân quyền và kiểm tra input vẫn phải cấu hình.
- **Lỗi 2 — Đưa mọi thứ thành tool ghi:** resources và tool đọc nên tách khỏi tool tạo/sửa/xoá. Hành động có tác dụng phụ cần cổng xác nhận.
- **Lỗi 3 — Bỏ qua chất lượng mô tả công cụ:** mô hình chọn sai công cụ hoặc điền sai tham số nếu mô tả mơ hồ; cần mô tả và lược đồ rõ ràng.
- **Lỗi 4 — Tin dữ liệu trả về là chân lý:** dữ liệu từ server có thể lỗi thời hoặc bị chèn nội dung độc hại; cần kiểm tra và giới hạn tác động.
- **Lỗi 5 — Không giới hạn số lần gọi:** vòng lặp agent gọi tool lỗi liên tục gây tốn kém và rủi ro.

**Câu hỏi tự kiểm:** (1) Server của tôi phục vụ client nào, với quyền tối thiểu gì? (2) Thao tác nào chỉ đọc, thao tác nào có tác dụng phụ và ai phê duyệt? (3) Nếu agent gọi sai công cụ, nhật ký nào cho phép truy vết và khôi phục?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[AI-Agent]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[AI-Agent]], [[Prompt-Engineering]], [[Human-in-the-loop]]

## Liên kết trong vault

- [[AI-Agent]]
- [[Prompt-Engineering]]
- [[Human-in-the-loop]]
- [[Kiến trúc Tri thức Ngữ nghĩa với Schema.org và SKOS]]
- [[Sử dụng LangGraph để điều phối các tác nhân]]
- [[MOC - AI và Bản thể học]]
- [[MOC - SDD và Điều phối tác nhân]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://modelcontextprotocol.io/>
- **Liên kết trong vault:** [[AI-Agent]]
- **Liên kết trong vault:** [[Sử dụng LangGraph để điều phối các tác nhân]]
