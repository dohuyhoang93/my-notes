---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type": "schema:ScholarlyArticle"
identifier: "20261223142852"
name: "Phản biện lập luận AGI của David Deutsch"
alternateName:
  - "Đánh giá lập luận AGI của Deutsch theo chuẩn kiểm chứng"
  - "Appraisal of Deutsch's argument on artificial general intelligence"
genre: "Artificial Intelligence & LLM"
about:
  - "Trí tuệ nhân tạo"
  - "Nhận thức luận"
  - "Sự sáng tạo"
  - "Tư duy phản biện Paul-Elder"
isPartOf:
  - "[[MOC - AI và Bản thể học]]"
  - "[[MOC - Triết học và Nhận thức luận]]"
mentions:
  - "[[Trí tuệ nhân tạo]]"
  - "[[Mô hình ngôn ngữ lớn]]"
  - "[[Nhận thức luận]]"
  - "[[Sự sáng tạo]]"
  - "[[Giới hạn nhận thức]]"
  - "[[Tư duy phản biện Paul-Elder]]"
  - "[[Emergence]]"
  - "[[Luân lý học]]"
  - "[[Neurosymbolic-AI]]"
dateCreated: "2026-12-23T14:28:52+07:00"
dateModified: "2026-12-23T15:13:00+07:00"
inLanguage: "vi"
keywords:
  - agi
  - david-deutsch
  - popper
  - epistemology
  - critical-appraisal
  - universality
  - induction
  - bayesian
  - open-questions
tags:
  - agi
  - david-deutsch
  - popper
  - epistemology
  - critical-appraisal
  - universality
  - induction
  - bayesian
  - open-questions
source: "https://aeon.co/essays/how-close-are-we-to-creating-artificial-intelligence"
creativeWorkStatus: "growing"
---

# Phản biện lập luận AGI của David Deutsch

> [!info] Tình trạng nhận thức (epistemic status)
> - **Loại tài liệu:** phân tích lập luận từ văn bản (argument appraisal). Không có dữ liệu thực nghiệm mới.
> - **Người soạn:** Claude (trợ lý AI), theo yêu cầu của chủ vault, ngày 2026-12-23. Chưa có chuyên gia con người rà soát nên không gắn `reviewedBy` hay `approvedBy`.
> - **Văn bản được phân tích:** bản dịch tiếng Việt [[Clippings/How close are we to creating artificial intelligence]] của bài luận Deutsch (Aeon, 2012-10-03). Chưa đối chiếu với bản tiếng Anh; mọi trích dẫn lấy từ bản dịch.
> - **Nguồn gốc của tài liệu này:** viết lại, có hiệu chỉnh, từ bản phản biện không ghi tác giả tại [[_source/Phản biện bài viết AGI của David Deutsch]] (file đó không bị sửa). Chi tiết hiệu chỉnh ở mục 8. Bản trưng cất bài Deutsch nằm ở [[AGI là vấn đề triết học - Phân tích David Deutsch]]; tài liệu này không lặp lại phần trưng cất đó.
> - **Mốc thời gian:** nhận định về hiện trạng AI dựa trên hiểu biết của người soạn đến 2026-12 và có thể đã lỗi thời.

## Overview

Deutsch (2012) lập luận rằng trí tuệ nhân tạo tổng quát (AGI) khả thi về nguyên tắc nhưng khác về chất với mọi chương trình đã có, vì nó phải tạo ra lời giải thích mới; muốn biết thuật toán nào làm được điều đó cần một bước tiến nhận thức luận theo hướng Popper. Tài liệu này tái dựng lập luận thành 11 mệnh đề (D1–D11), phân loại từng mệnh đề, rồi đánh giá bằng cùng một chuẩn cho Deutsch, cho các phản biện và cho chính tài liệu này. Phần về khả thi nguyên tắc và về việc không thể đặc tả AGI chỉ bằng danh sách cặp vào–ra đứng vững ở mức có điều kiện; phần về tính thống nhất của cơ chế, về việc AGI không thể xuất hiện từ quy mô, và về nhân cách còn tranh cãi hoặc chưa đủ căn cứ. Nhiều bất đồng giữa Deutsch và các phản biện đến từ việc hai bên trả lời hai câu hỏi khác nhau: AGI là gì về bản chất, và đo tiến bộ bằng cách nào. Tài liệu không kết luận hệ thống AI nào đã hay chưa phải AGI; mục 6 nêu các phép thử có thể làm đổi đánh giá theo cả hai hướng.

## Content

### 1. Phạm vi và phương pháp

**Câu hỏi được đánh giá.** Từ các tiền đề mà bài luận nêu, những kết luận nào được suy ra hợp lệ, những kết luận nào cần tiền đề bổ sung, và có lập luận hay bằng chứng độc lập nào ủng hộ hoặc thách thức từng bước? **Ngoài phạm vi:** quyết định AGI đã đạt hay chưa; chứng minh hay bác bỏ nhận thức luận Popper; giải bài toán ý thức.

**Loại mệnh đề.** Loại quyết định tiêu chuẩn dùng để đánh giá.

| Mã | Loại | Đánh giá bằng |
|---|---|---|
| ĐN | Định nghĩa, quy ước | Tính nhất quán và hữu dụng; không đúng hay sai theo dữ liệu |
| VL | Giả thuyết vật lý | Khuôn khổ lý thuyết đi kèm và kiểm chứng gián tiếp |
| LG | Suy luận | Hiệu lực: kết luận có theo từ tiền đề không |
| TH | Luận đề triết học | Sức mạnh lập luận và các phản biện nghiêm túc |
| TN | Khẳng định thực nghiệm hoặc lịch sử | Dữ liệu và mốc thời gian |
| DB | Dự báo | Cơ sở suy luận và khả năng bị bác bỏ |
| CT | Chuẩn tắc | Lập luận đạo đức; dữ liệu không phân xử được |

**Mức hỗ trợ.** Đây là đánh giá về lập luận và bằng chứng *đã được xem xét*, không phải xác suất mệnh đề đúng.

| Mức | Nghĩa |
|---|---|
| Vững | Lập luận hợp lệ hoặc bằng chứng độc lập hội tụ; phản bác nghiêm túc hiếm hoặc đã được xử lý |
| Có điều kiện | Hợp lệ nếu các tiền đề nêu rõ đúng; các tiền đề đó còn tranh cãi |
| Tranh cãi | Có lập luận nghiêm túc ở cả hai phía, chưa có bằng chứng phân xử |
| Chưa đủ căn cứ | Khẳng định rộng hơn căn cứ được nêu. Không có nghĩa là sai |

**Nguyên tắc trung lập đã áp dụng.**

1. Một chuẩn cho mọi bên: Deutsch, người phản biện và tài liệu này đều bị hỏi cùng ba câu: tiền đề là gì, bằng chứng nào, điều gì sẽ làm đổi kết luận.
2. Tách ba trạng thái "không hợp lệ", "chưa được chứng minh" và "sai". Tài liệu hầu như chỉ dùng hai trạng thái đầu.
3. Đánh giá mệnh đề đúng như tác giả phát biểu, không thay bằng phiên bản mạnh hơn hay yếu hơn.
4. Mỗi phản biện đi kèm phản hồi khả dĩ mạnh nhất của phía bị phê bình (mục 5), gắn nhãn là tái dựng.
5. Bằng chứng gắn mốc thời gian; điều Deutsch không thể biết năm 2012 không bị tính là thiếu sót của ông.
6. Không phân xử khi bằng chứng không đủ; tránh từ đánh giá mang sắc thái cảm xúc.
7. Trung lập nghĩa là cùng chuẩn bằng chứng, không phải chia đều trọng số. Nơi bằng chứng nghiêng rõ về một phía, mức hỗ trợ nói rõ điều đó.

Tài liệu dùng các chuẩn trí tuệ của [[Tư duy phản biện Paul-Elder]] như danh mục kiểm tra nhưng không tự chấm điểm; các giới hạn còn lại nêu ở mục 9.

### 2. Tái dựng lập luận của Deutsch

Phần này chỉ diễn đạt lại, chưa đánh giá. Trích dẫn ngắn lấy từ bản dịch trong Clippings; cột "Neo" giúp tìm lại đoạn tương ứng.

| ID | Mệnh đề (diễn đạt lại) | Loại | Neo văn bản |
|---|---|---|---|
| D1 | Mọi hệ vật lý có thể được mô phỏng với độ chính xác tùy ý bởi một máy tính đa năng nếu đủ thời gian và bộ nhớ ("tính phổ quát của tính toán"). Tác giả nói đã chứng minh điều này trong khuôn khổ lý thuyết lượng tử về tính toán. | VL | "được mô phỏng với độ chính xác tùy ý bởi một chương trình nào đó trên máy tính đa năng" |
| D2 | Các hành vi nhận thức là hành vi của não, tức của các nguyên tử cấu thành nó. Vì vậy với chương trình phù hợp, máy tính phổ quát có thể thực hiện chúng; AGI khả thi về nguyên tắc. | LG | "đều là những hành vi của bộ não và do đó, của các nguyên tử cấu thành nên bộ não" |
| D3 | Chức năng cốt lõi phân biệt trí tuệ người là sáng tạo, tức tạo ra lời giải thích mới. Nó khác về chất với mọi chức năng đã được lập trình và không đạt được bằng cách cải thiện hiệu năng ở các nhiệm vụ hiện có. | ĐN, TH | "khả năng tạo ra những lời giải thích mới" |
| D4 | Chức năng đó không đặc tả được bằng danh sách cặp vào–ra, không kiểm tra tự động được bằng hành vi (bài kiểm tra Turing hay thuật toán tiến hóa đều cần người chấm đã có sẵn năng lực đó), và không định nghĩa được thuần theo hành vi ("não trong bình"). | LG | "chỉ có một thuật toán với chức năng phù hợp mới đủ"; "không thể được định nghĩa hoàn toàn dựa trên hành vi" |
| D5 | Muốn biết thuật toán nào có chức năng đó cần một lý thuyết nhận thức luận mới; cách tiếp cận không đi qua đó là vô ích. | TH | "Điều cần thiết không gì khác ngoài một bước đột phá trong triết học" |
| D6 | Mô tả tốt nhất hiện có về sự hình thành tri thức là của Popper: phỏng đoán rồi phê bình. Quy nạp từ quan sát lặp lại không tạo ra lý thuyết, minh họa bằng ví dụ hai chữ số đầu của năm trên lịch. | TH | "lời giải thích luôn phải có trước" |
| D7 | Chủ nghĩa Bayes là một dạng quy nạp: coi trí tuệ là gán và cập nhật xác suất cho ý tưởng. Nó đặc biệt không phù hợp với giá trị, vì chỉ cho phép mô hình hành vi luận (thưởng–phạt). | TH, TN | "gán xác suất cho các ý tưởng" |
| D8 | Tính "tổng quát" đến từ một logic thống nhất của phỏng đoán–phê bình: chương trình hoặc có nó hoặc không phải AGI. AGI khác các chương trình khác về chất chứ không về lượng; nó không xuất hiện như thuộc tính nổi lên của độ phức tạp, sức mạnh tính toán, song song hóa hay kiến trúc thần kinh; cải thiện chương trình nhiệm vụ hẹp không dẫn tới nó. | TH, TN | "có một logic duy nhất, thống nhất"; "khác biệt về chất lượng chứ không phải về số lượng" |
| D9 | Sau sáu thập kỷ, lĩnh vực AGI chưa có tiến bộ. Các thành tựu như Watson hay máy cờ vua dùng cơ chế khác tư duy người. Các cách giải thích thất bại bằng việc hạ thấp tiêu chuẩn (đã làm được, dễ, vượn cũng có, chỉ là khái niệm văn hóa) đều sai. | TN | "đến năm 2012, không ai lập trình trí tuệ nhân tạo tổng quát (AGI) giỏi hơn chính Turing" |
| D10 | Người được xác định bằng tiêu chí khách quan là năng lực tạo lời giải thích mới, không phải chất liệu. AGI sẽ là người và có quyền; "lập trình" một AGI đang chạy là giáo dục; nhân bản chương trình đặt ra vấn đề danh tính và quyền bầu cử. | ĐN, CT | "chính chương trình đang chạy mới là một con người" |
| D11 | Người và tinh tinh khác nhau về năng lực này nhưng DNA khác biệt tương đối ít, nên thông tin để đạt năng lực đó có thể nhỏ. Tác giả nói "có vẻ hợp lý" rằng chỉ cần một ý tưởng, nhưng đó phải là "một trong những ý tưởng hay nhất từ trước đến nay". | DB | "chỉ cần một ý tưởng duy nhất" |

### 3. Phân tích theo cụm mệnh đề

#### 3.1 Khả thi về nguyên tắc (D1–D2)

Bốn mệnh đề thường bị gộp thành một:

| Mệnh đề | Nội dung | Tình trạng |
|---|---|---|
| Luận đề Church–Turing (toán học) | Mọi hàm "tính được một cách hiệu quả" đều tính được bằng máy Turing | Luận đề được chấp nhận rộng rãi, không phải định lý |
| Luận đề Church–Turing vật lý | Giới hạn những gì hệ vật lý có thể tính | Có nhiều phiên bản mạnh yếu khác nhau; SEP lưu ý nhiều phát biểu hiện nay chỉ là "họ hàng xa" của luận đề gốc |
| Nguyên lý Church–Turing–Deutsch (1985) | Hệ vật lý hữu hạn thực hiện được có thể được mô phỏng bởi máy tính phổ quát | Giả thuyết vật lý; bài luận nói đã chứng minh trong khuôn khổ lý thuyết lượng tử về tính toán |
| Chủ nghĩa chức năng tính toán | Tính chất tâm trí do tổ chức tính toán quyết định, nên giữ nguyên khi đổi nền vật lý | Lập trường triết học tâm trí; tranh cãi |

- Với D1 và tiền đề rằng hành vi nhận thức là quá trình vật lý, D2 là hệ quả hợp lệ cho **hành vi và xử lý thông tin**: một mô phỏng đủ trung thực tái tạo đầu ra và quá trình tính toán của não.
- Với **tính chất hiện tượng** (trải nghiệm chủ quan), suy luận cần thêm chủ nghĩa chức năng hoặc tương đương. Bài luận nêu kết luận của Turing và dùng phép loại suy với phân biệt chủng tộc để bác việc suy luận từ chất liệu. Đó là thủ pháp tu từ mang tính chuẩn tắc, không thay cho một lập luận về việc tính chất nào phụ thuộc chất liệu.
- Các phản biện kiểu "mô phỏng dòng chảy không làm ướt", "mô phỏng tiêu hóa không tiêu hóa", và lập luận Phòng Trung Hoa của Searle (1980) ngầm giả định rằng tính chất tâm trí thuộc loại phụ thuộc cơ chế nhân quả vật lý cụ thể. Deutsch ngầm giả định điều ngược lại. Mỗi bên đặt một tiền đề chưa được chứng minh về bản chất tâm trí; logic của tính phổ quát không phân xử giữa họ.
- Penrose (1989) đề xuất rằng vật lý của não có phần không tính toán được. Bài luận cho biết hầu hết nhà nghiên cứu lý thuyết lượng tử về tính toán không đồng ý (dẫn Litt và cs., 2006); người soạn chưa kiểm tra khảo sát nào về mức đồng thuận và không biết xác nhận thực nghiệm nào được chấp nhận rộng rãi cho giả thuyết của Penrose.
- D1 chỉ nói về khả năng tính với tài nguyên tùy ý, không hàm ý khả thi thực tế. Bài luận tự giới hạn bằng cụm "miễn là nó được cung cấp đủ thời gian và bộ nhớ", nên chi phí tính toán không phải điểm yếu riêng của lập luận này.

**Mức hỗ trợ:** D1 *Có điều kiện*. D2 cho hành vi và chức năng: *Có điều kiện*. D2 cho trải nghiệm chủ quan: *Tranh cãi*.

#### 3.2 Đặc tả, kiểm tra và "bước đột phá triết học" (D3–D5)

**Cấu trúc của lập luận.** Gọi một nhiệm vụ là có *bộ kiểm tra độc lập* nếu tồn tại thủ tục V(x, y) quyết định đầu ra y có chấp nhận được với đầu vào x mà V không cần năng lực giải nhiệm vụ. Ví dụ: đổi độ C sang độ F (V kiểm tra y = 9x/5 + 32); chứng minh trong hệ hình thức (bộ kiểm tra chứng minh); xây cấu trúc tổ hợp có tính chất kiểm tra được. Với loại nhiệm vụ này có thể đặc tả bằng V và tìm kiếm có hướng dẫn bởi V.

Bài luận lập luận ba bước: (i) nếu "mới" nghĩa là không nằm trong danh sách đáp án đã biết khi viết đặc tả thì không thể đặc tả bằng danh sách; (ii) trong miền mở, bộ kiểm tra V cho "lời giải thích mới và tốt" không được biết là tồn tại độc lập với năng lực cần có, và thuật toán tiến hóa cần một "giám khảo" có năng lực đó; (iii) do đó cần chính thuật toán có chức năng, và điều đó đòi hỏi một lý thuyết.

- **(i) Vững.** Hợp lệ theo định nghĩa của "mới".
- **(ii) Có điều kiện, phụ thuộc miền.** Đây không phải bất khả thi được chứng minh. Trong miền hình thức, "mới và được kiểm chứng tự động" đã xảy ra: FunSearch ghép mô hình ngôn ngữ lớn với hàm đánh giá tự động trong vòng lặp tiến hóa và tìm ra cấu trúc cap set lớn hơn các cấu trúc đã biết (Romera-Paredes và cs., Nature 2023). Nhưng đề bài và hàm đánh giá do con người cung cấp, và kết quả là cấu trúc kiểm chứng được chứ chưa phải lý thuyết giải thích. Trước 2012 cũng đã có các hệ thống được báo cáo là tự sinh và kiểm tra giả thuyết trong không gian do người định nghĩa trước: Robot Scientist "Adam" đề xuất và kiểm tra giả thuyết về chức năng gen ở nấm men (King và cs., 2009), và hồi quy biểu tượng trích quy luật từ dữ liệu thực nghiệm (Schmidt và Lipson, 2009; một bình luận sau đó nêu nghi vấn về hàm thích nghi, Hillar và Sommer, 2012). Bài luận không bàn các hệ thống này. Trong miền thực nghiệm có các thước đo gần đúng (độ chính xác dự đoán trên dữ liệu giữ lại, độ dài mô tả). Các thước đo này kiểm tra dự đoán hay khả năng nén; việc chúng có đo chất lượng *giải thích* hay không chính là điểm bất đồng giữa D3 và các phản biện.
- **"Não trong bình" (D4), có điều kiện.** Lập luận này chống chủ nghĩa hành vi phân tích (trạng thái nhận thức được định nghĩa hoàn toàn bằng quan hệ vào–ra thực tế). Người theo hướng hành vi có thể đáp bằng khuynh hướng phản thực tế. Điểm hội tụ thực tiễn: điểm kỹ năng đơn thuần không đủ để kết luận về trí tuệ; Chollet (2019) lập luận tương tự và đề xuất đo hiệu quả thu nhận kỹ năng thay vì kỹ năng.
- **(iii) và D5.** Từ D3–D4 chỉ suy ra rằng **không thể đặc tả AGI trực tiếp bằng đặc tả hành vi**. Không suy ra rằng không thể đạt được gián tiếp, cũng không suy ra rằng phải có lý thuyết trước. Lịch sử công nghệ có cả hai kiểu (máy hơi nước có trước nhiệt động lực học; nhiều thành tựu khác dựa vào lý thuyết có trước); ví dụ chỉ để minh họa, không phải bằng chứng quyết định. Các hướng nghiên cứu cơ chế sinh giả thuyết đã tồn tại: suy luận giải thích theo Peirce (xem Douven, SEP), ánh xạ cấu trúc (Gentner, 1983), Copycat (Hofstadter và Mitchell, 1994). Chúng không được trình bày như lời giải cho D3 và chưa được chứng minh sinh ra lời giải thích theo nghĩa D3.

**Mức hỗ trợ:** D3 "sáng tạo là năng lực quan trọng": *Có điều kiện* (phụ thuộc định nghĩa); "khác về chất, là năng lực duy nhất": *Tranh cãi*. D4: *Vững* cho (i); *Có điều kiện* cho (ii) và "não trong bình". D5: bản yếu ("hiểu cơ chế giúp ích lớn cho kỹ thuật đáng tin cậy") *Có điều kiện*; bản mạnh ("mọi hướng khác vô ích") *Chưa đủ căn cứ*.

#### 3.3 Nhận thức luận: quy nạp, Popper, Bayes (D6–D7)

**Quy nạp và ví dụ lịch.** Vấn đề quy nạp của Hume và "câu đố mới" của Goodman (1955) cho thấy khái quát từ quan sát cần một khung nền xác định vị từ nào "chiếu được" sang tương lai. Ví dụ lịch trong bài luận minh họa đúng điểm này. Phiên bản yếu của D6 ("quan sát lặp lại không tự sinh lý thuyết") *Vững*.

**Popper như mô tả đầy đủ.** *Tranh cãi.* Các thách thức quen thuộc: luận đề Duhem–Quine (kiểm tra luôn nhắm vào một tập giả thuyết cộng giả định phụ, nên một quan sát mâu thuẫn không chỉ ra giả thuyết nào sai), phương pháp luận chương trình nghiên cứu của Lakatos (1970), và việc thực hành khoa học không loại bỏ lý thuyết ngay khi gặp bất thường. Phản hồi khả dĩ: "phê bình" trong bài luận rộng hơn bác bỏ bằng một quan sát; bài mô tả tư duy là "phê phán và sửa chữa những dự đoán đúng một phần". Vì vậy Duhem–Quine không phải phản bác trực tiếp mà là một *yêu cầu kỹ thuật*: mọi cài đặt cần cơ chế phân bổ lỗi và đánh giá chất lượng giải thích. Bài luận thừa nhận (D5) rằng cơ chế này chưa có.

**Bayes.** D7 gộp bốn thứ khác nhau:

| Thứ được gọi là "Bayes" | Nội dung | Liên hệ với D7 |
|---|---|---|
| Nhận thức luận Bayes | Chuẩn mực cập nhật mức độ tin | Không tự sinh giả thuyết mới; không mô tả giá trị |
| Thống kê Bayes trong thực hành | Mô hình, suy luận, rồi kiểm tra và sửa mô hình | Gelman và Shalizi (2013) lập luận rằng thực hành tốt vận hành theo kiểu giả thuyết–suy diễn; kiểm tra và sửa mô hình nằm ngoài cập nhật xác suất |
| Mô hình lý tưởng hóa (Solomonoff 1964; Hutter 2005) | Tiên nghiệm phổ quát duyệt mọi giả thuyết tính được | Không tính được; mở ra câu hỏi liệu dự đoán hay nén tối ưu có đồng nghĩa với giải thích tốt |
| Học tăng cường | Học hành vi hoặc giá trị từ phần thưởng | Họ phương pháp phù hợp nhất với mô tả "hành vi luận" trong D7 (người soạn diễn giải) |

- Điểm Deutsch có cơ sở: cập nhật trên không gian giả thuyết cố định không sinh giả thuyết ngoài không gian đó. Văn liệu Bayes tự thừa nhận điều này dưới tên "vấn đề lý thuyết mới" (Earman, 1992) và "các phương án chưa được hình dung" (Stanford, 2006).
- Điểm cần phân biệt: phê phán nhắm vào việc đồng nhất trí tuệ với cập nhật xác suất, không nhắm vào thống kê Bayes như công cụ. Việc kiểm tra và sửa mô hình trong thực hành Bayes gần với chu trình phỏng đoán–phê bình hơn là với quy nạp thuần túy, nên đây là điểm hội tụ nhiều hơn là xung đột.
- Câu hỏi thật sự còn mở là liệu giải thích có quy được về dự đoán hay nén hay không. Hai phía chưa có lập luận phân xử.
- Khẳng định "đặc biệt sai lệch với giá trị vì chỉ cho phép mô hình hành vi luận" không được suy ra từ nhận thức luận Bayes; lý thuyết quyết định Bayes coi hàm hữu dụng là đầu vào. Nó có thể đúng với các khung học giá trị từ phần thưởng, nhưng bài không phân biệt.
- **Ghi chú trích dẫn:** bản dịch bài luận ghi kết quả của Popper và Miller vào "năm 1988". Bài báo trên Nature là năm 1983 (302: 687–688), và có các thư hồi đáp trên Nature 310 (1984). Theo tóm tắt người soạn tra được, ít nhất một thư (Jeffrey) đồng ý với kết luận hình thức và bàn lại ý nghĩa của nó; người soạn chưa đọc các thư khác. Nguyên nhân sai khác năm chưa xác định (có thể là ghi nhầm hoặc dẫn một công bố khác). Nên xem kết quả này là *có tranh luận về diễn giải*, không phải bác bỏ được thừa nhận rộng rãi.

**Mức hỗ trợ:** D6 bản yếu *Vững*; D6 như mô tả đầy đủ của nhận thức *Tranh cãi*. D7 ở phạm vi tổng quát *Chưa đủ căn cứ*; D7 cho một họ phương pháp *Có điều kiện*.

#### 3.4 Tính tổng quát: ngưỡng hay thang? (D8)

D8 gồm ba mệnh đề con với nền tảng khác nhau:

| Mệnh đề con | Loại | Căn cứ trong bài | Căn cứ độc lập | Mức |
|---|---|---|---|---|
| 8a. Tính tổng quát là khác biệt về chất | TH | So sánh người–vượn và người–chương trình; không đưa tiêu chí vận hành để xác định ngưỡng | Có tiền lệ về tính chất ngưỡng trong tính toán (hệ hoặc phổ quát hoặc không), nhưng suy sang nhận thức là loại suy, chưa phải bằng chứng | Tranh cãi |
| 8b. Chỉ có một logic thống nhất (phỏng đoán–phê bình) | TH | Được khẳng định, không kèm bằng chứng | Có các quan điểm cạnh tranh: mô-đun hóa rộng (Cosmides và Tooby, 1992; Carruthers, 2006), kiến trúc hợp nhất nhiều cơ chế (Newell, 1990), thuyết văn hóa tích lũy cho rằng tính tổng quát của người dựa vào học xã hội (Tomasello, 1999; Henrich, 2016) | Chưa đủ căn cứ |
| 8c. Không nổi lên từ quy mô, độ phức tạp hay song song hóa | TN, DB | Suy từ D4 và từ các ví dụ năm 2012 (Watson, máy cờ) | Dữ liệu sau 2012 (mục 4), chưa phân xử | Tranh cãi |

Các quan điểm ở cột "căn cứ độc lập" của 8b không loại trừ phỏng đoán–phê bình; chúng chỉ không buộc nó là cơ chế *duy nhất*. Mệnh đề 8c còn cần cầu nối từ D4 ("không đặc tả được trực tiếp") sang "không thể xuất hiện gián tiếp từ tối ưu hóa một mục tiêu rộng"; cầu nối này chưa được cung cấp (xem 3.8, J2).

**Hai tầng mô tả có thể cùng đúng.** Tính phổ quát tính toán là tính chất ngưỡng về *phạm vi* (một hệ hoặc tính được mọi hàm tính được, hoặc không), trong khi *hiệu năng* của các hệ phổ quát biến thiên liên tục theo tốc độ và bộ nhớ. Tương tự, "người giải thích phổ quát" có thể là tính chất ngưỡng về phạm vi, còn "AGI theo thang năng lực" đo hiệu năng dưới ràng buộc tài nguyên. Nếu cách đọc này đúng thì hai quan điểm mô tả hai tầng khác nhau và không mâu thuẫn logic. Điểm còn thiếu là tiêu chí vận hành cho "phạm vi giải thích"; cùng khoảng trống này ảnh hưởng tới D3. Đây là một cách dung hòa khả dĩ, chưa phải kết quả đã được thiết lập.

#### 3.5 Lịch sử và định nghĩa (D9)

- "Sáu thập kỷ không có tiến bộ" phụ thuộc định nghĩa. Theo **cách đọc chặt** của D3 (người soạn diễn giải; bài luận không nêu ranh giới này), hệ thống phải tự đề xuất cả khung khái niệm mới, không chỉ cấu trúc hay tham số trong không gian giả thuyết do người định nghĩa. Với cách đọc này, người soạn không biết hệ thống nào trước 2012 đáp ứng, nhưng chưa khảo sát hệ thống. Theo **cách đọc lỏng** (sinh và kiểm tra giả thuyết trong không gian có sẵn), đã có hệ thống được báo cáo từ 2009 (xem 3.2). Vì vậy một phần bất đồng về D9 là bất đồng về việc *ai xác lập không gian giả thuyết và tiêu chí đánh giá* có thuộc định nghĩa của sáng tạo hay không. Theo tiêu chí thang năng lực, nhiều tác giả coi cùng giai đoạn là tiến bộ liên tục. Vì chưa có phép đo chung cho "tiến bộ về AGI", mệnh đề "không có bất kỳ tiến bộ nào" không kiểm chứng được.
- Nhận xét về Watson và máy cờ đúng cho các hệ thống cụ thể được mô tả (tìm kiếm và đánh giá thống kê); không tự động áp dụng cho các hệ thống sau 2012.
- Cách xếp các lập luận hạ thấp tiêu chuẩn thành "hình ảnh phản chiếu" của lập luận bất khả thi là một cách phân loại hữu ích. Khẳng định "đều sai" mang tính khái quát và bài không kiểm từng lập luận.

**Mức hỗ trợ:** "Chưa hệ thống nào đáp ứng D3 vào 2012" *Có điều kiện* (phụ thuộc cách đọc D3). "Không có tiến bộ nào" và "mọi cách hạ thấp tiêu chuẩn đều sai" *Chưa đủ căn cứ*.

#### 3.6 Nhân cách và đạo đức (D10)

Sáu khái niệm thường bị đồng nhất, mỗi khái niệm cần loại căn cứ riêng:

| Khái niệm | Câu hỏi | Loại căn cứ |
|---|---|---|
| Trí tuệ | Giải quyết vấn đề, học, thích ứng đến mức nào? | Hành vi, khả năng chuyển giao |
| Sáng tạo (theo D3) | Tạo lời giải thích mới đến mức nào? | Chưa có phép đo vận hành |
| Ý thức, trải nghiệm | Có "cảm giác là gì đó" không? | Chưa có dấu hiệu khách quan được thừa nhận rộng rãi |
| Agency | Hành động theo mục tiêu và lý do không? | Hành vi, cấu trúc nhân quả |
| Đối tượng đạo đức (moral patient) | Lợi ích hoặc trải nghiệm của nó có đáng được bảo vệ không? | Lập luận chuẩn tắc cùng căn cứ về cảm thụ |
| Chủ thể đạo đức (moral agent) | Có đủ năng lực để chịu trách nhiệm không? | Lập luận chuẩn tắc cùng năng lực lý tính |

Deutsch lấy năng lực tạo lời giải thích làm tiêu chí khách quan của "người". Điều này gần với các quan niệm đặt căn cứ địa vị đạo đức ở năng lực lý tính hoặc tự chủ. Một truyền thống khác đặt căn cứ ở năng lực cảm thụ (Singer, 1975). Hai tiêu chí cho kết quả khác nhau với AGI: theo tiêu chí lý tính, một hệ thống sáng tạo là "người" kể cả khi chưa có bằng chứng về trải nghiệm; theo tiêu chí cảm thụ, địa vị đạo đức phụ thuộc bằng chứng về trải nghiệm, mà hiện chưa có tiêu chí khách quan để kết luận. Đây là bất đồng chuẩn tắc, dữ liệu không phân xử được. Các câu hỏi về nhân bản (một hay nhiều người, quyền bầu cử) được bài luận nêu như vấn đề mở; chúng thuộc nhóm vấn đề đồng nhất cá nhân mà triết học đã bàn nhiều (Parfit, 1984) và không có đồng thuận.

**Mức hỗ trợ:** D10 *Tranh cãi* (chuẩn tắc).

#### 3.7 Suy đoán "chỉ cần một ý tưởng" (D11)

Suy luận là: khác biệt di truyền người–tinh tinh tương đối nhỏ, nên thông tin tạo ra năng lực khác biệt có thể nhỏ. Kiểm tra:

- Theo Chimpanzee Sequencing and Analysis Consortium (2005), hai bộ gen khác nhau ở khoảng 35 triệu vị trí nucleotide đơn và khoảng 5 triệu vị trí có thay đổi lớn hơn (chèn hoặc xóa đoạn); phần có thể so sánh trực tiếp giống nhau gần 99%. Nghĩa là "tương đối ít" vẫn là hàng chục triệu vị trí. Các con số này lấy từ tóm tắt thứ cấp; người soạn chưa đọc bài gốc.
- Phần lớn khác biệt có thể trung tính, và tập con liên quan tới nhận thức chưa được xác định. Khoảng cách di truyền do đó không cho cận trên hay cận dưới về độ phức tạp của khác biệt thuật toán.
- Một thay đổi nhỏ có thể tạo khác biệt lớn khi nó tác động lên một hệ thống nền lớn có sẵn, giống bản vá nhỏ trên cơ sở mã lớn. Năng lực của người còn phụ thuộc vào môi trường học tập và văn hóa tích lũy (Tomasello, 1999; Henrich, 2016). Vì vậy nếu "một ý tưởng" tồn tại thì nó là *ý tưởng cộng với hạ tầng*, và suy luận này không xác định hạ tầng cần có.
- Chính bài luận nêu mệnh đề với cụm "có vẻ hợp lý" và nói thêm rằng ý tưởng đó "phải là một trong những ý tưởng hay nhất từ trước đến nay". Đánh giá ở đây khớp với mức tự đánh dấu của tác giả.

**Mức hỗ trợ:** D11 *Chưa đủ căn cứ* (suy đoán có điều kiện).

#### 3.8 Các bước suy luận cần tiền đề bổ sung

| Bước | Từ | Đến | Tiền đề bổ sung cần có | Tình trạng tiền đề |
|---|---|---|---|---|
| J1 | D2 (mô phỏng được hành vi) | Máy tính có thể có trải nghiệm chủ quan | Chủ nghĩa chức năng hoặc tương đương | Tranh cãi |
| J2 | D4 (không đặc tả trực tiếp được) | D8c (không thể xuất hiện gián tiếp từ mục tiêu rộng hoặc quy mô) | Năng lực giải thích không phải sản phẩm phụ của tối ưu hóa mục tiêu rộng | Chưa có lập luận |
| J3 | D3 (sáng tạo là năng lực quan trọng) | Sáng tạo là điều kiện cần và đủ của AGI hoặc của nhân cách | Lập luận về tính cần và tính đủ | Chưa có lập luận |
| J4 | D6 (mô tả của Popper về tri thức) | D5 (thuật toán đúng phải là thuật toán Popper) | Cầu nối từ mô tả nhận thức luận sang đặc tả thuật toán | Chưa có lập luận |
| J5 | Khác biệt di truyền nhỏ | Khác biệt thuật toán nhỏ | Tiền đề về ánh xạ từ gen tới thuật toán | Chưa có lập luận |
| J6 | D3 (sáng tạo) | Địa vị đạo đức | Tiêu chí địa vị đạo đức dựa trên lý tính hoặc tự chủ | Tranh cãi (chuẩn tắc) |

J2 là bước có hệ quả lớn nhất cho cuộc tranh luận hiện nay về quy mô, vì cả sự bác bỏ lẫn sự ủng hộ cho 8c đều cần nó.

### 4. Bằng chứng và nghiên cứu sau 2012

Dấu (†) đánh dấu mục người soạn trích từ kiến thức nền, chưa tra cứu lại trong phiên soạn này. Các mục còn lại đã tra cứu qua kết quả tìm kiếm tóm tắt, chưa đọc toàn văn.

| Nguồn | Nội dung | Cách đọc theo Deutsch | Cách đọc theo thang năng lực | Khả năng phân biệt |
|---|---|---|---|---|
| Kaplan và cs. (2020) (†) | Mất mát của mô hình ngôn ngữ giảm theo luật lũy thừa khi tăng kích thước mô hình, dữ liệu, tính toán | Cải thiện mục tiêu dự đoán không chứng minh năng lực tạo giải thích | Năng lực cải thiện có thể dự báo theo quy mô | Thấp |
| Brown và cs. (2020) (†) | Một mô hình huấn luyện bằng mục tiêu rộng thích ứng với nhiều nhiệm vụ qua ngữ cảnh | Độ rộng hành vi chưa phải bằng chứng về phỏng đoán–phê bình | Độ rộng tăng theo quy mô là dấu hiệu của tính tổng quát | Thấp đến trung bình |
| Wei và cs. (2022) (†); Schaeffer và cs. (2023) | Năng lực "nổi lên" đột ngột được báo cáo; phân tích sau cho thấy phần lớn phụ thuộc thước đo phi tuyến, thước đo liên tục cho đường cong mượt | Nếu phân tích sau đúng, không có bước nhảy chất lượng tự phát chỉ nhờ quy mô, phù hợp 8c; nhưng đường cong mượt không nói gì về giải thích | Đường cong mượt phù hợp mô hình năng lực theo thang | Thấp |
| Romera-Paredes và cs. (2023), FunSearch | Mô hình ngôn ngữ đề xuất chương trình, hàm đánh giá tự động, vòng lặp tiến hóa; tìm ra cấu trúc cap set lớn hơn mọi cấu trúc đã biết | Miền hình thức có bộ kiểm tra; đề bài và hàm đánh giá do người đặt; kết quả là cấu trúc chứ chưa phải lý thuyết | Bằng chứng rằng đề xuất do mô hình sinh cộng kiểm chứng tự động tạo ra tri thức mới kiểm chứng được | Trung bình: phân biệt với bản yếu của D4(ii), không phân biệt với bản mạnh |
| Chollet (2019), ARC | Đề xuất đo trí tuệ bằng hiệu quả thu nhận kỹ năng, kiểm soát tri thức nền và kinh nghiệm; lập luận chỉ đo kỹ năng là không đủ | Cùng mối quan tâm: hiệu năng nhiệm vụ không bằng trí tuệ | Cho thấy có thể vận hành hóa tính tổng quát bằng phép đo hành vi | Trung bình: cầu nối giữa hai phía, chưa phải bằng chứng về cơ chế |
| Morris và cs. (2024), các mức AGI | Phân mức theo độ sâu (hiệu năng) và độ rộng (tính tổng quát); chủ trương định nghĩa theo năng lực chứ không theo quá trình; theo nguồn thứ cấp xếp các mô hình ngôn ngữ thời đó ở mức "Emerging" | Là khung đo hành vi mà D4 cho là không đủ để *định nghĩa bản chất* AGI | Công cụ thực dụng theo dõi tiến bộ | Không: là khung đo lường, không phải bằng chứng về cơ chế |

**Đọc chung (của người soạn).** Không nguồn nào ở trên phân xử được giữa hai cách đọc. Có hai dịch chuyển so với 2012. Thứ nhất, độ rộng hành vi của hệ thống AI đã khác hẳn, nên câu hỏi "hệ thống có đủ rộng không" không còn hiển nhiên theo một chiều. Thứ hai, vẫn chưa có thước đo được chấp nhận chung cho năng lực D3. Hệ quả là trọng tâm tranh luận chuyển từ "có hệ thống rộng không" sang "đo năng lực tạo giải thích bằng cách nào". Danh sách này là lựa chọn, không phải tổng quan hệ thống, nên có thể thiên lệch chọn mẫu; mức năng lực của các hệ thống AI thay đổi nhanh và không được liệt kê ở đây.

### 5. Phản biện mạnh nhất, phản hồi khả dĩ, phần còn lại

Cột "phản hồi khả dĩ" là **tái dựng của người soạn** từ nội dung bài luận, không phải phát ngôn của Deutsch; ông có thể trả lời khác. Người soạn chưa đọc lại các tác phẩm khác của ông trong phiên này.

| # | Phản biện | Phản hồi khả dĩ (tái dựng) | Phần còn lại sau cả hai |
|---|---|---|---|
| O1 | Mô phỏng không phải hiện thực hóa (Searle; "mô phỏng dòng chảy không làm ướt") | Tính chất đang bàn là tính chất của thông tin hoặc chương trình, không của vật liệu; bài viết: "chính chương trình đang chạy mới là một con người" | Mỗi bên có một tiền đề chưa chứng minh về bản chất tâm trí; không có phép thử trực tiếp |
| O2 | Miền hình thức có bộ kiểm tra tự động (FunSearch), nên "mới và kiểm chứng được" không đòi AGI | Đề bài và hàm đánh giá do người đặt; kết quả là cấu trúc, chưa phải lý thuyết; bài nói về miền chưa được hình thức hóa | Cần tiêu chí phân biệt "cấu trúc kiểm chứng được" với "lời giải thích" |
| O3 | Duhem–Quine và Lakatos làm yếu mô hình Popper | "Phê bình" rộng hơn bác bỏ bằng một quan sát | Thành yêu cầu kỹ thuật: cơ chế phân bổ lỗi và đánh giá chất lượng giải thích |
| O4 | Bayes không đồng nhất với quy nạp ngây thơ (Gelman và Shalizi) | Mục tiêu phê phán là việc đồng nhất trí tuệ với cập nhật xác suất, không phải thống kê như công cụ | Hội tụ ở vai trò của kiểm tra và sửa mô hình; bất đồng ở việc giải thích có quy về dự đoán hay không |
| O5 | Tính tổng quát có thể là thang hoặc nhiều cơ chế | Phổ quát là ngưỡng về phạm vi, hiệu năng thì có thang (3.4) | Thiếu tiêu chí vận hành cho "phạm vi giải thích" |
| O6 | Quy mô và dữ liệu đã tạo năng lực rộng ở các mô hình hiện nay | Hành vi rộng không đồng nghĩa với tạo giải thích; cần phép thử riêng | Chưa có phép thử được chấp nhận chung (mục 6) |
| O7 | Địa vị đạo đức dựa trên cảm thụ chứ không dựa trên sáng tạo | Tiêu chí lý tính hoặc tự chủ | Bất đồng chuẩn tắc, dữ liệu không phân xử |
| O8 | Khoảng cách di truyền không cho biết độ đơn giản thuật toán | Mệnh đề được nêu với "có vẻ hợp lý" | Cả hai phía đều thiếu lập luận định lượng |

### 6. Phép thử phân biệt và điều kiện thay đổi đánh giá

Các tiêu chí dưới đây do tài liệu này đề xuất để cả hai phía đều có thể bị kiểm chứng; chúng chưa phải giao thức được cộng đồng chấp nhận và cần phản biện.

| # | Mệnh đề | Phép thử đề xuất | Củng cố lập trường Deutsch nếu | Làm suy yếu nếu | Hiện trạng |
|---|---|---|---|---|---|
| T1 | D8c (quy mô) | Đo năng lực tạo và sửa lý thuyết trong miền mới bằng thước đo liên tục, kiểm soát rò rỉ dữ liệu huấn luyện, theo kích thước mô hình và tính toán, dùng nhiều thước đo | Năng lực này không cải thiện khi tăng quy mô trong điều kiện kiểm soát, và chỉ nhảy bậc khi thêm cơ chế phỏng đoán–phê bình tường minh | Cải thiện liên tục, độc lập thước đo, trên bài toán mới được kiểm soát rò rỉ, không đổi cơ chế | Chưa có thước đo được chấp nhận chung |
| T2 | D8b (một hay nhiều cơ chế) | Loại bỏ từng thành phần và can thiệp lên hệ thống có năng lực tạo giả thuyết; xem các thành phần suy giảm và cải thiện độc lập hay đồng thời | Năng lực sụp đổ đồng thời khi cắt một vòng chung phê bình–sửa | Các thành phần suy giảm và cải thiện độc lập | Người soạn chưa thấy thiết kế chuẩn hóa trong các nguồn đã xem |
| T3 | D4(ii) (bộ kiểm tra) | Xây bộ đánh giá tự động cho chất lượng giải thích ở nhiều miền; đo độ đồng thuận với chuyên gia độc lập và khả năng chống bị khai thác khi hệ thống tối ưu lên chính nó | Bộ đánh giá luôn cần chuyên gia người hoặc bị khai thác khi tối ưu | Bộ đánh giá ổn định, đồng thuận cao, bền trước tối ưu hóa đối kháng | Chưa có |
| T4 | D3, D9 (tiêu chí sáng tạo) | Nhiệm vụ có luật ẩn: hệ thống đề xuất khung khái niệm cho dữ liệu chưa công bố, dự đoán can thiệp mới, và tự chỉnh khi bằng chứng mâu thuẫn; kiểm chứng bằng thế giới mô phỏng hoặc thí nghiệm ngoài | Hệ thống chỉ tái tổ hợp mẫu đã có và không đổi khung khi gặp mâu thuẫn | Hệ thống đổi khung khái niệm và cải thiện dự đoán trên can thiệp mới | Tiêu chí đề xuất, chưa được thử |
| T5 | D2 (trải nghiệm) | Không có phép thử trực tiếp hiện nay; cần lý thuyết về ý thức có tiên đoán kiểm chứng | | | Phát biểu "AI có hoặc không có trải nghiệm" nên được gắn nhãn chưa kiểm chứng |
| T6 | D10 | Không phải phép thử thực nghiệm; cần lập luận chuẩn tắc | | | Dữ liệu không phân xử |

### 7. Kết luận có giới hạn

#### 7.1 Bảng đánh giá tổng hợp

| ID | Loại | Mức hỗ trợ | Điểm chính |
|---|---|---|---|
| D1 | VL | Có điều kiện | Đúng trong khuôn khổ lý thuyết đã dùng; là giả thuyết vật lý ngoài khuôn khổ đó |
| D2 | LG | Có điều kiện (hành vi, chức năng); Tranh cãi (trải nghiệm) | Phần hiện tượng cần chủ nghĩa chức năng |
| D3 | ĐN, TH | Có điều kiện (quan trọng); Tranh cãi (khác về chất, duy nhất) | Phụ thuộc định nghĩa; chưa có phép đo vận hành |
| D4 | LG | Vững (danh sách đáp án); Có điều kiện (bộ kiểm tra) | Phụ thuộc miền |
| D5 | TH | Có điều kiện (bản yếu); Chưa đủ căn cứ (bản mạnh) | Không suy ra từ D3–D4 |
| D6 | TH | Vững (bản yếu); Tranh cãi (mô tả đầy đủ) | |
| D7 | TH, TN | Chưa đủ căn cứ (tổng quát); Có điều kiện (một họ phương pháp) | Gộp bốn thứ khác nhau |
| D8 | TH, TN | Tranh cãi (8a, 8c); Chưa đủ căn cứ (8b) | Cần cầu nối J2 |
| D9 | TN | Có điều kiện; Chưa đủ căn cứ ("không tiến bộ nào") | Phụ thuộc cách đọc D3 và định nghĩa AGI |
| D10 | ĐN, CT | Tranh cãi | Bất đồng chuẩn tắc |
| D11 | DB | Chưa đủ căn cứ | Tự đánh dấu "có vẻ hợp lý" |

#### 7.2 Điều có thể nói

1. Lập luận về khả thi nguyên tắc hợp lệ có điều kiện. Bất đồng nằm ở tiền đề về bản chất tâm trí và ở việc mô phỏng có bảo toàn tính chất hay không, không nằm ở logic của tính phổ quát.
2. Không thể đặc tả AGI chỉ bằng danh sách cặp vào–ra là kết luận vững. "Không có bộ kiểm tra tự động" phụ thuộc miền: miền hình thức có, miền mở chưa có.
3. Bước từ "không đặc tả trực tiếp được" sang "không thể xuất hiện gián tiếp" và sang "phải có lý thuyết triết học trước" cần tiền đề bổ sung mà bài luận chưa cung cấp (J2, J4).
4. Tính thống nhất của cơ chế và vai trò của quy mô là các câu hỏi thực nghiệm mở. Bằng chứng 2012–2026 trong danh sách chưa phân xử.
5. Một phần bất đồng là bất đồng về *câu hỏi*: bản chất và phạm vi giải thích, so với đo hiệu năng và tiến bộ. Hai bên không nhất thiết mâu thuẫn logic.

#### 7.3 Điều chưa thể nói

- Một hệ thống AI cụ thể đã hay chưa phải AGI.
- Nhận thức luận Popper đúng hay sai như mô tả đầy đủ của khoa học.
- AGI, nếu có, có địa vị đạo đức hay không và theo tiêu chí nào.

### 8. Hiệu chỉnh so với bản phản biện gốc

Bản gốc nằm ở [[_source/Phản biện bài viết AGI của David Deutsch]]. Bảng dưới ghi các thay đổi để việc truy vết không phụ thuộc vào trí nhớ.

| Nội dung ở bản gốc | Xử lý ở tài liệu này | Lý do |
|---|---|---|
| "Tính phổ quát của tính toán không giải quyết toàn bộ vấn đề trí tuệ" trình bày như phản bác | Giữ ý, đặt lại thành phân tích tiền đề (3.1) | Bài luận tự nêu giới hạn này: cần "bước đột phá trong triết học" (D5) và "đủ thời gian và bộ nhớ" (D1) |
| "Sự đối lập quá tuyệt đối giữa đặc tả và sáng tạo" | Thay bằng phân tích phạm vi theo miền, kèm ví dụ miền hình thức (3.2) | Bài luận không nêu đối lập tuyệt đối; nó nói chỉ thuật toán có đúng chức năng mới đủ. Ý "đặc tả quá trình tạo sinh khác đặc tả đầu ra" được giữ như điểm làm rõ |
| Dùng Duhem–Quine để phê bình Popper | Giữ, chuyển thành yêu cầu kỹ thuật cho mọi cài đặt (3.3) | Bài luận mô tả phê bình rộng hơn bác bỏ đơn lẻ |
| Dùng Morris và cs. (2024) như bằng chứng chống Deutsch | Chuyển thành ví dụ của khung đo theo năng lực, trả lời câu hỏi khác (mục 4) | Khung này chủ trương định nghĩa theo năng lực chứ không theo quá trình; nó không ủng hộ luận đề về cơ chế |
| "Luận đề thay thế": AGI là hệ nhận thức đa cấu trúc (bốn cấu trúc, đồng tiến hóa) | Không giữ như luận đề; ghi nhận như một giả thuyết về cấu trúc (8b) và áp cùng tiêu chí kiểm chứng (mục 6) | Chưa có tiêu chí kiểm chứng; phân loại còn chung chung |
| Tự chấm theo 9 chuẩn và 8 phẩm chất | Thay bằng danh sách giới hạn (mục 9) | Tự chấm điểm không phải bằng chứng về chất lượng |
| Không có bằng chứng sau 2012; không xử lý hai lập luận mạnh của Deutsch (tính thống nhất, khoảng cách di truyền) | Bổ sung (3.4, 3.7, mục 4) | Tái dựng đầy đủ là điều kiện của trung lập |
| Danh mục tài liệu thiếu mục nhắc trong thân bài (Hofstadter và Mitchell, Peirce) | Bổ sung kèm trạng thái xác minh | Truy vết được |
| Giữ lại | Bảng phân biệt sáu khái niệm (3.6); nhận xét rằng Bayes bị mô tả hẹp (3.3) | Đóng góp có giá trị của bản gốc |

### 9. Giới hạn đã biết

- **Độ chính xác (bản dịch).** Trích dẫn lấy từ bản dịch; sắc thái có thể lệch so với bản tiếng Anh (ví dụ "phỏng đoán" và "suy đoán" cho *conjecture*).
- **Độ chính xác (quan điểm của Deutsch).** Chỉ dựa trên bài luận 2012. Chưa đọc lại *The Beginning of Infinity* hay các bài báo của ông trong phiên này. Mọi "phản hồi khả dĩ" là tái dựng và có thể sai lệch so với quan điểm thật của ông.
- **Độ chính xác (tài liệu tham khảo).** Trạng thái xác minh nêu ở mục Ghi nguồn; nhiều mục chưa được mở toàn văn.
- **Độ rộng.** Bằng chứng sau 2012 được chọn lọc, không phải tổng quan hệ thống. Chưa xét các lập trường khác như các lý thuyết khoa học về ý thức, hay các lý thuyết khám phá khoa học ngoài Popper, Lakatos và Peirce.
- **Chiều sâu.** Các mệnh đề được phân tích ở mức phi hình thức; không có chứng minh hình thức cho các khẳng định về bộ kiểm tra hay về tính chất ngưỡng.
- **Lựa chọn.** 11 mệnh đề là cách phân tách của người soạn; một số nội dung trong bài luận (ví dụ về giáo dục, Skynet) được lược.
- **Thiên lệch của người soạn.** Người soạn là một mô hình ngôn ngữ, có thể thiên về cân bằng quá mức hai phía hoặc về đồng thuận với khung phân tích sẵn có trong vault. Người đọc nên kiểm tra các nhãn mức hỗ trợ ở bảng 7.1.
- **Thời điểm.** Mô tả hiện trạng AI có hiệu lực đến hiểu biết của người soạn vào 2026-12.

## Related Notes & Concepts

- [[AGI là vấn đề triết học - Phân tích David Deutsch]] — trưng cất bài luận và phân tích theo Paul–Elder; tài liệu này đánh giá lập luận và đối chiếu bằng chứng, không lặp lại phần trưng cất.
- [[Sự sáng tạo]] — khái niệm Lớp 1 về sáng tạo (D3).
- [[Trí tuệ nhân tạo]], [[Mô hình ngôn ngữ lớn]] — bối cảnh hệ thống mục 4.
- [[Nhận thức luận]], [[Giới hạn nhận thức]] — nền triết học của D5–D7.
- [[Emergence]] — khái niệm "nổi lên" liên quan tới 8c; lưu ý rằng ở đây "nổi lên" được dùng theo nghĩa của bài luận, chưa đồng nhất với định nghĩa của note đó.
- [[Neurosymbolic-AI]] — một hướng kết hợp nhiều cơ chế, liên quan tới 8b.
- [[Luân lý học]] — nền chuẩn tắc cho D10.
- [[Tư duy phản biện Paul-Elder]] — khung kiểm tra được dùng làm danh mục.

## Ghi nguồn

**Quy ước trạng thái:** *Đã tra cứu* nghĩa là người soạn đã xác nhận sự tồn tại và nội dung được dùng qua kết quả tìm kiếm tóm tắt, chưa đọc toàn văn. *Chưa tra cứu* nghĩa là trích từ kiến thức nền của người soạn, chưa kiểm lại.

**Nguồn được phân tích**
- Deutsch, D. (2012-10-03). *How close are we to creating artificial intelligence?* Aeon. https://aeon.co/essays/how-close-are-we-to-creating-artificial-intelligence — bản dịch: [[Clippings/How close are we to creating artificial intelligence]]. Chưa đối chiếu bản gốc.
- Bản phản biện không ghi tác giả: [[_source/Phản biện bài viết AGI của David Deutsch]].

**Tính toán, vật lý và tâm trí**
- Deutsch, D. (1985). Quantum theory, the Church–Turing principle and the universal quantum computer. *Proceedings of the Royal Society of London A* 400: 97–117. Chưa tra cứu; phát biểu nguyên lý ở 3.1 lấy từ tóm tắt thứ cấp.
- Copeland, B. J. The Church–Turing Thesis. *Stanford Encyclopedia of Philosophy* (https://plato.stanford.edu/entries/church-turing/). Đã tra cứu: có phân biệt luận đề gốc với các bản mở rộng; việc SEP nêu đích danh Deutsch và Wolfram chưa xác nhận.
- Turing, A. M. (1950). Computing machinery and intelligence. *Mind* 59(236): 433–460. Chưa tra cứu.
- Searle, J. (1980). Minds, brains, and programs. *Behavioral and Brain Sciences* 3(3): 417–424. Chưa tra cứu.
- Penrose, R. (1989). *The Emperor's New Mind*. Chưa tra cứu. Litt, A. và cs. (2006). Is the brain a quantum computer? *Cognitive Science* 30(3). Chưa tra cứu; do bài luận dẫn.

**Nhận thức luận**
- Popper, K. (1959). *The Logic of Scientific Discovery*. Chưa tra cứu.
- Popper, K. và Miller, D. (1983). A proof of the impossibility of inductive probability. *Nature* 302: 687–688, doi:10.1038/302687a0. Đã tra cứu thông tin xuất bản; các thư hồi đáp trên *Nature* 310 (1984) tồn tại, nội dung đầy đủ chưa đọc.
- Goodman, N. (1955). *Fact, Fiction, and Forecast*. Chưa tra cứu.
- Quine, W. V. O. (1951). Two dogmas of empiricism. *Philosophical Review* 60(1): 20–43. Duhem, P. (1906). *La théorie physique*. Lakatos, I. (1970). Falsification and the methodology of scientific research programmes, trong Lakatos và Musgrave (chủ biên), *Criticism and the Growth of Knowledge*. Chưa tra cứu.
- Earman, J. (1992). *Bayes or Bust?* Stanford, P. K. (2006). *Exceeding Our Grasp*. Solomonoff, R. (1964). A formal theory of inductive inference. Hutter, M. (2005). *Universal Artificial Intelligence*. Chưa tra cứu.
- Gelman, A. và Shalizi, C. R. (2013). Philosophy and the practice of Bayesian statistics. *British Journal of Mathematical and Statistical Psychology* 66: 8–38. Đã tra cứu.
- Douven, I. Abduction. *Stanford Encyclopedia of Philosophy*. Gentner, D. (1983). Structure-mapping: a theoretical framework for analogy. *Cognitive Science* 7(2): 155–170. Hofstadter, D. và Mitchell, M. (1994). The Copycat project. Chưa tra cứu.

**Tính tổng quát và nguồn gốc năng lực của người**
- The Chimpanzee Sequencing and Analysis Consortium (2005). Initial sequence of the chimpanzee genome and comparison with the human genome. *Nature* 437, doi:10.1038/nature04072. Đã tra cứu qua tóm tắt thứ cấp (khoảng 35 triệu vị trí nucleotide đơn, khoảng 5 triệu vị trí thay đổi lớn hơn); chưa đọc bài gốc.
- Cosmides, L. và Tooby, J. (1992), trong *The Adapted Mind*. Carruthers, P. (2006). *The Architecture of the Mind*. Newell, A. (1990). *Unified Theories of Cognition*. Tomasello, M. (1999). *The Cultural Origins of Human Cognition*. Henrich, J. (2016). *The Secret of Our Success*. Chưa tra cứu.

**Hệ thống khám phá tự động trước 2012**
- King, R. D. và cs. (2009). The automation of science. *Science* 324(5923): 85–89, doi:10.1126/science.1165620. Đã tra cứu (tóm tắt).
- Schmidt, M. và Lipson, H. (2009). Distilling free-form natural laws from experimental data. *Science* 324(5923): 81–85, doi:10.1126/science.1165893. Hillar, C. và Sommer, F. (2012). Comment on the article "Distilling free-form natural laws from experimental data". arXiv:1210.7273. Đã tra cứu (tóm tắt); chưa đọc toàn văn.

**Bằng chứng và khung đo lường sau 2012**
- Kaplan, J. và cs. (2020). Scaling laws for neural language models. arXiv:2001.08361. Brown, T. và cs. (2020). Language models are few-shot learners. arXiv:2005.14165. Wei, J. và cs. (2022). Emergent abilities of large language models. arXiv:2206.07682. Chưa tra cứu.
- Schaeffer, R., Miranda, B., Koyejo, S. (2023). Are emergent abilities of large language models a mirage? NeurIPS 2023, arXiv:2304.15004. Đã tra cứu.
- Romera-Paredes, B. và cs. (2023). Mathematical discoveries from program search with large language models. *Nature* 625: 468–475, doi:10.1038/s41586-023-06924-6. Đã tra cứu.
- Chollet, F. (2019). On the measure of intelligence. arXiv:1911.01547. Đã tra cứu.
- Morris, M. R. và cs. (2024). Position: Levels of AGI for operationalizing progress on the path to AGI. ICML 2024, arXiv:2311.02462. Đã tra cứu (nguyên tắc "năng lực, không phải quá trình"); việc xếp các mô hình ngôn ngữ ở mức "Emerging" lấy từ nguồn thứ cấp (DeepLearning.AI, TechXplore, MIT Technology Review), chưa kiểm bảng gốc.

**Đạo đức và nhân cách**
- Singer, P. (1975). *Animal Liberation*. Parfit, D. (1984). *Reasons and Persons*. Chưa tra cứu.
