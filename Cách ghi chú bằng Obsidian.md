---

"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:HowTo"
identifier: "20261209000012"
name: "Cách ghi chú bằng Obsidian"
description: ["Video nguồn: https://youtube.com/watch?v=S_-uD3GtFno&si=U2o5e2pRdpt7kpXP Transcript: [[_support/Obsidian_Note_PhD.txt]]  Video trình bày một hệ thống ghi chú nghiên cứu trong Obsidian, được xây dựng theo mô hình “Wikipedia cá nhân”: tổ chức tri thức theo **chủ đề**, liên kết các ý tưởng với nhau và "]  
genre: "Cognitive Science & Thinking"
inLanguage: "vi"
dateCreated: "2026-12-09T00:00:00+07:00"
dateModified: "2026-12-17T17:37:00+07:00"
creativeWorkStatus: "growing"
keywords:
  - pkm
  - note-taking
  - obsidian
  - zettelkasten
tags:
  - pkm
  - note-taking
  - obsidian
  - zettelkasten
isPartOf:
  - "[[MOC - Tư duy hệ thống và Công cụ tư duy]]"
mentions: []
about: []
---


# Cách ghi chú bằng Obsidian

## Overview

Video nguồn: https://youtube.com/watch?v=S_-uD3GtFno&si=U2o5e2pRdpt7kpXP
Transcript: [[_support/Obsidian_Note_PhD.txt]]
## Content
Video trình bày một hệ thống ghi chú nghiên cứu trong Obsidian, được xây dựng theo mô hình “Wikipedia cá nhân”: tổ chức tri thức theo **chủ đề**, liên kết các ý tưởng với nhau và truy vết mọi tuyên bố về nguồn gốc. Mục tiêu không phải ghi chú từng bài báo, mà tạo một kho tri thức có thể tái sử dụng để viết bài, tổng quan tài liệu và sinh ý tưởng nghiên cứu. 

## Phương pháp và cơ sở lý luận

Tác giả lập luận rằng nghiên cứu sinh thường “cày” nhiều giờ nhưng thiếu chiến lược quản lý tri thức; hệ thống ghi chú tốt là chiến lược đó, tương tự tư duy chiến lược trong cờ vua. 

Cơ sở trung tâm là học từ cách Wikipedia tổ chức tri thức:

- **Không dùng thư mục làm trục tổ chức chính**: tri thức được tổ chức quanh các khái niệm và liên kết giữa chúng. 
- **Liên kết giữa các khái niệm**: mỗi khái niệm là một trang/note, kết nối với các khái niệm liên quan để tạo mạng lưới tri thức. 
- **Truy vết nguồn cho từng tuyên bố**: một claim phải dẫn về nguồn gốc, giúp phân biệt dữ kiện, diễn giải và suy đoán. 
- **Không lưu tổng kết bài báo làm trung tâm**: tổng kết chỉ nén tri thức để truyền tải; nó không phải cấu trúc tốt để tìm lại và tái sử dụng chi tiết. 

Sự chuyển đổi tư duy quan trọng nhất là: thay vì ghi chú theo **tài liệu** — highlight, tóm tắt từng PDF — hãy ghi chú theo **chủ đề**, trích các claim từ nguồn vào note chủ đề tương ứng. 

## Ba loại note cốt lõi

Hệ thống chỉ cần ba loại note, phân tách rõ “người khác nói gì”, “tôi hiểu họ nói gì” và “tôi nghĩ gì”. 

| Loại note | Nội dung | Vai trò | Tính chất |
|---|---|---|---|
| **Source note** | Nguồn gốc: PDF, sách, bài báo, trang web, hình ảnh, trích dẫn | Điểm neo để kiểm chứng claim | Gần như bất biến; ghi một lần rồi để đó.   |
| **Topic note** | Các claim được trích và diễn giải từ nguồn, gắn với một chủ đề hẹp | Tạo mạng lưới tri thức và cơ sở cho viết bài | Có thể chỉnh sửa, mở rộng, cập nhật theo hiểu biết tăng dần.   |
| **Argument/thinking note** | Ý tưởng, câu hỏi, giả thuyết, quan điểm, tranh luận, dự thảo của chính bạn | Nơi lưu suy đoán và tư duy cá nhân | Hoàn toàn mang tính cá nhân, tách bạch khỏi nguồn.   |

Ví dụ: từ một đoạn trong bài Van Vijk 2020 nói rằng tốc độ thay đổi đa dạng sinh học rất khác nhau, tác giả tạo câu “Rates of biodiversity change are highly variable” trong note **Biodiversity**, rồi gắn link về source note **Van Vijk 2020**. Nhờ vậy, khi cần dùng lại claim, họ biết ngay phải kiểm chứng ở đâu. 

## Cách tổ chức Obsidian

### Cấu trúc vault

Tác giả dùng một vault đơn giản, lưu trực tiếp trên ổ cứng thay vì phụ thuộc vào nền tảng đám mây như Notion hay Evernote. 

Cấu trúc cơ bản gồm:

- **`notes/`**: chứa topic notes và argument notes, tức các note do bạn tạo và phát triển. 
- **`sources/`**: chứa source notes cho bài báo, sách, trang web; mỗi source note gắn với PDF hoặc nội dung gốc. 
- **`support/`**: chứa hình ảnh, file nhúng, tài liệu phụ trợ để không làm rối khu vực note chính. 

Ví dụ, một source note tên `Van Vijk 2020` nằm trong `sources/`; PDF được lưu trong `support/`; còn các claim trích từ bài được đưa vào topic note như `Biodiversity` hoặc `Biological processes` trong `notes/`. 

### Source note

Source note không phải bản tóm tắt dài. Nó là “cổng vào” nguồn gốc và cần bảo đảm luôn truy được về tài liệu thô. 

Các thành phần hữu ích:

- **Properties/metadata**: author, journal, title, year, type, category, tag; các trường này có thể được dùng làm bộ lọc trong Bases. 
- **Link tới PDF**: đặt ở đầu note để mở nhanh tài liệu gốc. 
- **Callout “Summary” và “Author’s intentions”**: giúp nhớ lại bài viết nói gì và tác giả muốn làm gì, thay vì chỉ sao chép abstract. 
- **Screenshot hình/charts quan trọng**: khi một hình là bằng chứng cốt lõi, chèn trực tiếp vào source note kèm diễn giải ngắn. 
- **Web Clipper với trang web**: nhập toàn bộ nội dung, ảnh và link của bài web vào source note; khi đó note chứa tài liệu gốc thay vì chỉ link ra ngoài. 

Nguyên tắc quan trọng: source note phải dẫn tới PDF, văn bản gốc hoặc nội dung đã lưu; nếu không, các claim trong topic note sẽ khó kiểm chứng sau này. 

### Topic note

Topic note là trái tim của hệ thống. Mỗi note tập trung vào một chủ đề hẹp, ví dụ `Biodiversity`, `Biological processes`, `Impacts of biodiversity decline`, hoặc `Examples of biodiversity decline`. 

Cách viết:

- Trích claim từ nguồn thành **câu nguyên tử** ngắn, tự chứa, dễ ghép lại. 
- Mỗi claim phải có link ngược về source note. 
- Khi chủ đề trở nên quá rộng, tách thành topic con; ví dụ tách “impacts of biodiversity decline” khỏi note tổng quát về biodiversity. 
- Liên kết topic note với các topic note khác để hình thành mạng tri thức, ví dụ `Biodiversity` liên kết tới `Biological processes`. 

Theo thời gian, một topic note trở thành một **mini literature review** cho chủ đề hẹp đó; ngược lại, source note trở thành bản đồ các chủ đề mà bài báo đó đề cập. 

### Argument note

Argument note lưu những gì thuộc về bạn: câu hỏi nghiên cứu, giả thuyết, quan điểm, email trao đổi với đồng nghiệp, outline chương, mục tiêu luận án và bản nháp lập luận. 

Ví dụ trong video: một note hỏi “Does grazing have an effect on rainforests?” được phát triển dần bằng email trao đổi, các paper được dẫn ra và các linked mentions. 

## Kỹ thuật Obsidian được dùng

### Markdown và Editing Toolbar

Tác giả khuyên không cần thuộc lòng cú pháp Markdown. Cài plugin **Editing Toolbar** để bôi đậm, in nghiêng, gạch ngang, tạo heading, list và highlight bằng giao diện trực quan. 

Các thành phần cơ bản:

- `## Heading` để tạo đề mục.
- `- item` để tạo bullet list.
- `[[Tên note]]` để tạo internal link.
- `[text](URL)` để tạo external link.
- `![[file]]` để embed file hoặc note.
- `![[image.png|400]]` để điều chỉnh kích thước ảnh.  

### Callouts

Callout được dùng để gom nhóm nội dung trong một khung trực quan, ví dụ định nghĩa, cảnh báo, tóm tắt hoặc phần “author’s intentions”. 

Trick hữu ích:

- Thêm `-` sau dấu ngoặc callout để mặc định thu gọn nội dung. 
- Dùng **Callout Manager** nếu muốn quản lý nhiều loại callout hiệu quả hơn. 
- Đặt nội dung do AI tạo vào callout riêng để phân biệt rõ phần nào là AI-generated, phần nào là suy nghĩ/ghi chú của bạn. 

### Internal links, aliases và embeds

Internal link là công cụ chính để xây “Wikipedia cá nhân”. Khi gõ `

Các kỹ thuật:

- **Alias**: đặt tên ngắn hoặc tên thay thế, ví dụ `Box 2018`, để link dễ đọc và dễ tìm hơn. 
- **Pipe `|`**: hiển thị văn bản đẹp trong khi link vẫn trỏ đúng đối tượng; ví dụ hiện tên bài báo nhưng link tới PDF.  
- **Block reference**: link tới một đoạn/block cụ thể trong trang web hoặc note, không chỉ link cả trang. 
- **Embed `![[...]]`**: nhúng toàn bộ note hoặc file vào note khác; dấu `!` là điểm khác biệt giữa embed và link thường. 

### PDF, PDF++ và link tới đoạn văn

Tác giả không khuyến khích embed PDF trực tiếp trong note vì cuộn trang dễ bị PDF “chiếm” thao tác cuộn. Thay vào đó, mở PDF ở khung bên phải và để source note bên trái. 

Kỹ thuật quan trọng:

- Copy link tới một câu được highlight trong PDF bằng **Copy link to selection**. 
- Chèn link đó vào topic note để khi hover có thể nhảy thẳng tới câu gốc. 
- Dùng quy ước **“in” link**: một claim có hai link — một link `in` tới đoạn PDF gốc để kiểm chứng, một link tới source note để kết nối vào mạng lưới. 
- Dùng plugin **PDF++** để tự động hóa việc tạo link và highlight trực tiếp trên PDF. 

Đây là cơ chế chống “citation sai”: một câu trong phần introduction của bài A có thể chỉ là dẫn chiếu tới bài B; nếu chỉ cite bài A, người đọc có thể phát hiện claim không thực sự đến từ bài đó. Link trực tiếp tới đoạn PDF giúp phát hiện và sửa lỗi này. 

### Properties và Bases

Properties là các trường metadata của note, ví dụ `author`, `journal`, `title`, `year`, `type`. Chúng biến note thành dữ liệu có cấu trúc. 

**Bases** là tính năng được tác giả coi là nền tảng của Obsidian học thuật, hoạt động giống bảng Excel:

- **Rows** là các note.
- **Columns** là properties.
- **Filters** giúp chỉ hiển thị note thỏa điều kiện, ví dụ `folder = sources`. 

Các ứng dụng thực tế:

- Tạo base **Papers** liệt kê toàn bộ source note trong `sources/`, hiển thị author, journal, title. 
- Tạo base theo dự án, sắp xếp paper theo mức độ quan trọng và summary tự viết. 
- Tạo reading list với title và lý do muốn đọc. 
- Tạo base lớn theo năm xuất bản hoặc các property khác. 
- Dùng hover preview để xem nhanh source note và mở PDF ngay từ bảng. 

Tác giả cho rằng Bases có thể thay thế phần lớn nhu cầu dùng Zotero vì linh hoạt hơn trong việc chọn cột, bộ lọc và thao tác nhanh tới note/PDF. 

### Graph view

Graph view hiển thị các note và liên kết dưới dạng mạng lưới. Tác giả dùng màu để phân biệt: nguồn một màu, topic note một màu; ví dụ sources màu đỏ/xanh và topics màu xanh lá trong các ví dụ. 

Tuy nhiên, ông nhấn mạnh graph view chủ yếu để **trực quan hóa** mạng lưới đã tạo, không phải công cụ điều hướng hiệu quả hàng ngày. Giá trị thực nằm ở các link, backlinks và khả năng khám phá kết nối giữa các chủ đề. 

## Quy trình đọc và ghi chú

Quy trình lặp lại như sau:

1. Mở nguồn ở bên trái; mở hoặc tạo topic note ở bên phải. 
2. Đọc lướt để xác định phần nào đáng chú ý, bỏ qua phần “fluff” không liên quan. 
3. Highlight câu hoặc đoạn quan trọng. 
4. Xác định claim thuộc topic note nào; nếu chưa có, tạo topic note mới hẹp và rõ. 
5. Viết claim thành câu ngắn, có thể là diễn giải trong bối cảnh nghiên cứu của bạn. 
6. Thêm link tới source note và, nếu có thể, link trực tiếp tới block/đoạn PDF. 
7. Liên kết topic note với các topic liên quan. 
8. Kiểm tra backlinks để thấy source note đang nối tới những chủ đề nào và topic note đang tập hợp những nguồn nào. 

Ví dụ, khi đọc một bài về biodiversity, tác giả không ghi “tóm tắt bài báo”; ông tạo các claim như “biodiversity decline leads to diminished resilience and flexibility”, rồi gắn về đúng block trong bài Box 2018. 

## Viết bài từ hệ thống

Các atomic sentence trong topic note được xem như mảnh ghép để lắp thành đoạn văn học thuật. Bạn có thể tự sắp xếp 20–25 bullet point thành một đoạn, hoặc yêu cầu AI ghép chúng thành bản nháp đầu tiên. 

Lợi ích:

- Bản nháp đã sẵn các reference đúng chỗ vì mỗi claim đều có nguồn. 
- Việc kiểm chứng dễ hơn: từ claim → source note → PDF → đoạn gốc. 
- Viết bài nhanh hơn vì không phải “săn” lại tài liệu cũ mỗi khi cần viết. 

Tác giả mô tả sự khác biệt giữa hai kiểu người: **information hunter** phải tìm lại và nạp lại tri thức mỗi lần viết; **knowledge farmer** đã gieo, liên kết và chăm sóc tri thức từ trước, nên lúc viết chỉ cần “thu hoạch”. 

## Sinh ý tưởng nghiên cứu

Sinh ý tưởng là sản phẩm phụ của mạng lưới tri thức, không phải một buổi brainstorming riêng biệt. 

Ví dụ trong video:

- Đi từ `Fossil fuels` → `Climate change` → `Melting ice sheets` → `Penguins`.
- Thấy có paper cũ về sự suy giảm quần thể chim cánh cụt ở Nam Cực.
- Tạo argument note/question note: “How are penguin populations impacted by the new fossil fuel emission projections?”
- Từ đó tìm thêm paper và bắt đầu literature review. 

Nói cách khác, hệ thống giúp bạn phát hiện kết nối giữa các chủ đề vốn tưởng không liên quan, rồi biến kết nối đó thành câu hỏi nghiên cứu. 

## Lưu ý, trick và cạm bẫy

### Những cạm bẫy chính

- **Ghi chú theo bài báo thay vì theo chủ đề**: đây là lỗi lớn nhất; nó tạo các tóm tắt rời rạc, khó tìm và khó tái sử dụng. 
- **Coi summary là note**: abstract đã là bản tóm tắt do tác giả viết; sao chép hoặc tóm tắt lại không tạo giá trị cấu trúc tương đương topic note. 
- **Cite nguồn trung gian**: dẫn một claim theo bài A trong khi claim thực ra đến từ tài liệu B mà A trích dẫn. Link trực tiếp tới đoạn PDF giúp tránh lỗi này. 
- **Để topic note thành “dump”**: khi một note chứa định nghĩa, rủi ro, tác động và ví dụ lẫn lộn, hãy tách thành các topic note hẹp hơn. 
- **Nhầm lẫn giữa nguồn, diễn giải và suy đoán**: nếu không tách source–topic–argument, bạn có thể vô tình biến suy đoán cá nhân thành claim có nguồn. 
- **Cố học hết Obsidian ngay từ đầu**: tác giả cảnh báo điều này dễ gây quá tải; hãy bắt đầu bằng hệ thống tối giản rồi cải tiến dần. 
- **Phụ thuộc nền tảng đóng**: ưu tiên vault lưu trên máy để dữ liệu vẫn thuộc sở hữu của bạn kể cả khi dịch vụ thay đổi chính sách hoặc tính phí. 

### Các trick đáng nhớ

- Dùng `[[...]]` để tạo internal link và để Obsidian tự tạo note mới khi cần. 
- Dùng alias để link ngắn gọn, ví dụ `Box 2018`. 
- Dùng `|` để hiển thị tên bài báo nhưng link tới PDF.  
- Dùng block reference để trỏ tới đúng đoạn, thay vì chỉ link cả bài. 
- Dùng callout thu gọn để giữ note gọn và phân loại nội dung. 
- Dùng stack tabs để đọc nguồn ở một tab và cập nhật nhiều topic note ở các tab bên cạnh. 
- Dùng Bases làm “bảng điều khiển” cho paper, reading list, dự án và bộ lọc theo năm/property. 
- Dùng backlinks để nhìn một source note từ góc độ các chủ đề nó phục vụ. 
- Dùng AI để ghép các atomic sentences thành draft, nhưng vẫn giữ khả năng kiểm chứng từng claim về nguồn. 

## Vấn đề đạo đức khi dùng AI

Tác giả thừa nhận việc dùng AI để ghép các ghi chú thành đoạn văn đặt ra câu hỏi đạo đức. Ông kể rằng từng công khai mô tả hệ thống này và gặp phản ứng dữ dội, thậm chí suýt bị đuổi khỏi trường; ông khuyên người xem tự đánh giá vấn đề này. 

Điểm an toàn hơn trong chính hệ thống là: AI có thể hỗ trợ **tổng hợp và soạn nháp**, nhưng mỗi claim vẫn phải truy được về nguồn gốc; trách nhiệm kiểm chứng và lập luận học thuật vẫn thuộc về người nghiên cứu. 

## Tổng kết

Hệ thống được đề xuất gồm bốn lớp:

1. **Triết lý**: tổ chức tri thức như Wikipedia, theo chủ đề và liên kết, thay vì theo file/PDF. 
2. **Cấu trúc note**: source notes, topic notes và argument notes; phân tách nguồn, diễn giải, suy đoán. 
3. **Cơ chế Obsidian**: internal links, properties, Bases, PDF links, block references, callouts, aliases, backlinks và graph view. 
4. **Sản phẩm**: một kho tri thức cá nhân giúp viết nhanh, kiểm chứng claim, tìm lại mọi thứ đã đọc và sinh ý tưởng nghiên cứu như sản phẩm phụ. 

Thông điệp cốt lõi là: **đừng ghi chú để lưu bài báo; hãy ghi chú để xây dựng mạng lưới tri thức có thể tái sử dụng**. Khi mỗi claim đều có đường dẫn rõ ràng về nguồn, việc viết, sửa, tổng quan và phát triển ý tưởng trở nên bền vững hơn theo thời gian. 
## Related Notes
