---
"@context":
  schema: "https://schema.org"
  skos: "http://www.w3.org/2004/02/skos/core#"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "20261212000010"
name: "Dòng chảy lịch sử nghệ thuật thế giới"
skos:prefLabel: "Dòng chảy lịch sử nghệ thuật thế giới"
skos:altLabel:
  - "Lịch sử nghệ thuật thế giới"
  - "World Art History"
skos:definition: "Tổng thể các thời kỳ, trào lưu và truyền thống nghệ thuật trên thế giới, trình bày qua âm nhạc, hội họa và kiến trúc từ tiền sử đến đương đại."
skos:inScheme: "Art & Aesthetics"
skos:broader:
  - "[[Triết học]]"
skos:narrower:
  - "[[Nghệ thuật tiền sử và Cổ đại]]"
  - "[[Nghệ thuật Trung đại]]"
  - "[[Phục hưng]]"
  - "[[Baroque]]"
  - "[[Rococo và Tân cổ điển]]"
  - "[[Lãng mạn và Hiện thực]]"
  - "[[Ấn tượng và Hậu ấn tượng]]"
  - "[[Hiện đại]]"
  - "[[Đương đại]]"
skos:related:
  - "[[Bản thể học]]"
dateCreated: "2026-12-12T00:00:00+07:00"
dateModified: "2026-12-15T01:11:59+07:00"
inLanguage: "vi"
keywords:
  - lich-su-nghe-thuat
  - am-nhac
  - hoi-hoa
  - kien-truc
tags:
  - lich-su-nghe-thuat
  - am-nhac
  - hoi-hoa
  - kien-truc
genre: "Art & Aesthetics"
about:
  - "Triết học"
mentions:
  - "[[Triết học]]"
isPartOf:
  - "[[MOC - Nghệ thuật và Văn hóa]]"
source: "https://www.metmuseum.org/toah/"
creativeWorkStatus: "growing"
---

# Dòng chảy lịch sử nghệ thuật thế giới

> Ghi chú này trình bày lịch sử nghệ thuật như một dòng chảy: các thời kỳ không thay thế nhau hoàn toàn mà thường chồng lấn, giao thoa và cùng tồn tại ở những vùng địa lý khác nhau. Trọng tâm là ba lĩnh vực **âm nhạc, hội họa và kiến trúc**, từ nghệ thuật tiền sử đến đương đại.

> [!tip] Hình ảnh trong ghi chú
> Ảnh minh họa nhúng bằng cú pháp Markdown `![mô tả](đường-dẫn)`, tải từ Wikimedia Commons; sáu tác phẩm còn bản quyền (Guernica, Sự dai dẳng của ký ức, Hai chị em nhà Kahlo, No. 61 của Rothko, Campbell's Soup Cans, Whaam!) dùng bản fair-use trên Wikipedia tiếng Anh. Phần hội họa, kiến trúc và âm nhạc dùng bảng hai cột: chân dung nghệ sĩ cỡ nhỏ bên trái; bên phải là ảnh tác phẩm/công trình cỡ lớn, hoặc tác phẩm tiêu biểu kèm link nghe với âm nhạc. Lần đầu mở cần Internet; muốn dùng ngoại tuyến, tải ảnh vào `attachments/` rồi đổi sang `![[ten-anh.jpg]]`.

## Sơ đồ dòng chảy dọc

```mermaid
flowchart TD
    A["1. Tiền sử &amp; Cổ đại
40.000 TCN – 500 CN
Hang động · Kim tự tháp · Parthenon"]
    B["2. Trung đại
500 – 1400
Gregorian · Byzantine · Gothic"]
    C["3. Phục hưng
1400 – 1600
Đa bè · Phối cảnh · Tỉ lệ cổ điển"]
    D["4. Baroque
1600 – 1750
Kịch tính · Tương phản · Mái vòm"]
    E["5. Rococo &amp; Tân cổ điển
1700 – 1800
Trang trí · Lý tính · Cổ điển"]
    F["6. Lãng mạn &amp; Hiện thực
1800 – 1870
Cảm xúc · Thiên nhiên · Đời sống"]
    G["7. Ấn tượng &amp; Hậu ấn tượng
1860 – 1900
Ánh sáng · Màu sắc · Cấu trúc"]
    H["8. Hiện đại
1900 – 1945
Lập thể · Trừu tượng · Công năng"]
    I["9. Hậu chiến &amp; Đương đại
1945 – nay
Pop · Sắp đặt · Kỹ thuật số"]

    A --> B --> C --> D --> E --> F --> G --> H --> I

    A1["Âm nhạc: nhạc nghi lễ, Seikilos"] -.-> A
    A2["Hội họa: Lascaux, Ai Cập, Pompeii"] -.-> A
    A3["Kiến trúc: Giza, Parthenon, Pantheon"] -.-> A

    C1["Âm nhạc: Josquin, Palestrina"] -.-> C
    C2["Hội họa: Botticelli, Leonardo, Raphael"] -.-> C
    C3["Kiến trúc: Brunelleschi, Palladio"] -.-> C

    F1["Âm nhạc: Beethoven, Wagner, Verdi"] -.-> F
    F2["Hội họa: Turner, Delacroix, Courbet"] -.-> F
    F3["Kiến trúc: Gothic Revival, Crystal Palace"] -.-> F

    H1["Âm nhạc: Stravinsky, Schoenberg"] -.-> H
    H2["Hội họa: Picasso, Kandinsky, Kahlo"] -.-> H
    H3["Kiến trúc: Wright, Le Corbusier, Bauhaus"] -.-> H

    classDef period fill:#f6efe2,stroke:#8a5a2b,stroke-width:2px,color:#2b2118;
    classDef detail fill:#eef4f8,stroke:#5b7c99,stroke-width:1px,color:#1f2d3a;
    class A,B,C,D,E,F,G,H,I period;
    class A1,A2,A3,C1,C2,C3,F1,F2,F3,H1,H2,H3 detail;
```

## 1. Tiền sử và Cổ đại (khoảng 40.000 TCN - 500 CN)

Đây là giai đoạn nghệ thuật gắn với nghi lễ, săn bắt, tín ngưỡng và quyền lực. Hình tượng động vật trong hang động cho thấy con người đã có ý thức biểu đạt thẩm mỹ từ rất sớm; các nền văn minh lớn sau đó phát triển hệ thống hình ảnh, âm nhạc nghi lễ và kiến trúc hoành tráng.

![Tranh ngựa trong hang Lascaux, Pháp](https://commons.wikimedia.org/wiki/Special:FilePath/Lascaux_painting.jpg?width=1000)

*Tranh ngựa trong hang Lascaux, Pháp. [Xem tại nguồn chính thức](https://archeologie.culture.gouv.fr/lascaux/en).*

#### Nghệ sĩ & Âm nhạc

[Seikilos epitaph - bản nhạc hoàn chỉnh cổ nhất](https://www.youtube.com/results?search_query=Seikilos%20epitaph%20ancient%20Greek%20song)

[Nhạc nghi lễ Hy Lạp cổ đại](https://www.youtube.com/results?search_query=ancient%20Greek%20music%20aulos%20lyre)

### Âm nhạc

- Tham khảo: [Ancient Greek music - Britannica](https://www.britannica.com/art/ancient-Greek-music), [Seikilos epitaph - UNESCO Memory of the World](https://www.unesco.org/en/memory-world).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Thời tiền sử](https://commons.wikimedia.org/wiki/Special:FilePath/Fl%C3%B6te_aus_der_Steinzeit.jpg?width=160)<br>**Thời tiền sử** | sáo xương từ hang Hohle Fels (Đức), khoảng 40.000 năm trước, là một trong những nhạc cụ lâu đời nhất còn lại. |
| ![Hy Lạp cổ đại](https://commons.wikimedia.org/wiki/Special:FilePath/Banquet_Euaion_Louvre_G467_n2_cropped.jpg?width=160)<br>**Hy Lạp cổ đại** | lý thuyết âm nhạc gắn với Pythagoras, hệ thức quãng tám và các điệu thức; nhạc cụ tiêu biểu là aulos và kithara. |
| ![Bia mộ Seikilos](https://commons.wikimedia.org/wiki/Special:FilePath/Seikilos_epitaph_04.jpg?width=160)<br>**Bia mộ Seikilos** | (khoảng thế kỷ 1-2 CN) là bản nhạc hoàn chỉnh cổ nhất còn lại, ghi lại giai điệu và lời ca. |

### Hội họa

- **Hang Lascaux (Pháp)** và **Altamira (Tây Ban Nha)** nổi bật với hình bò rừng, ngựa, hươu được vẽ bằng khoáng chất màu. Đường nét giàu chuyển động, tận dụng địa hình vách đá để tạo khối.
- **Ai Cập cổ đại:** tranh tường trong mộ, quy ước hình học rõ ràng, góc nhìn kết hợp để kể chuyện; màu sắc bền từ khoáng vật.
- **Hy Lạp:** gốm đen và đỏ khắc họa thần thoại, đời sống; hội họa tường La Mã còn lại ở Pompeii cho thấy kỹ thuật phối cảnh sơ khai.
- Tác phẩm trực tiếp: [Lascaux - Bộ Văn hóa Pháp](https://archeologie.culture.gouv.fr/lascaux/en), [Altamira - Bảo tàng Altamira](https://www.cultura.gob.es/mnaltamira/home.html), [Tranh Pompeii - Bảo tàng Khảo cổ Napoli](https://mann-napoli.it/en/).

### Kiến trúc

- **Stonehenge (Anh)** thể hiện tri thức thiên văn và nghi lễ; các khối đá được dựng theo trục mặt trời.
- **Kim tự tháp Giza (Ai Cập)** là đỉnh cao kỹ thuật xây dựng, biểu tượng quyền lực pharaoh.
- **Parthenon (Athens)** cân bằng tỉ lệ, hệ cột Doric thanh thoát; **Colosseum** và **Pantheon** cho thấy kỹ thuật vòm, bê tông La Mã.
- Link trực tiếp: [Kim tự tháp Giza - UNESCO](https://whc.unesco.org/en/list/86/), [Parthenon - Bảo tàng Acropolis](https://www.theacropolismuseum.gr/en), [Colosseum](https://colosseo.it/en/), [Pantheon](https://www.pantheonroma.com/en/).

## 2. Trung đại (khoảng 500 - 1400)

Nghệ thuật trung đại chịu ảnh hưởng sâu sắc của tôn giáo. Byzantine giữ ánh vàng và tính biểu tượng; Romanesque nặng nề, Gothic vươn cao với ánh sáng; âm nhạc phát triển từ thánh ca một bè đến đa bè.

![Nội thất mái vòm Hagia Sophia, Istanbul](https://commons.wikimedia.org/wiki/Special:FilePath/Hagia_Sophia_Mars_2013.jpg?width=1000)

*Nội thất mái vòm Hagia Sophia, Istanbul. [Xem tại nguồn chính thức](https://whc.unesco.org/en/list/356/).*

#### Nghệ sĩ & Âm nhạc

[Hildegard von Bingen - Ordo Virtutum](https://www.youtube.com/results?search_query=Hildegard%20von%20Bingen%20Ordo%20Virtutum)

[Guillaume de Machaut - Messe de Nostre Dame](https://www.youtube.com/results?search_query=Machaut%20Messe%20de%20Nostre%20Dame)

### Âm nhạc

- Tham khảo: [Medieval music - Britannica](https://www.britannica.com/art/medieval-music), [Hildegard - Bảo tàng Âm nhạc](https://www.metmuseum.org/toah/hd/hild/hd_hild.htm).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Gregorian chant](https://commons.wikimedia.org/wiki/Special:FilePath/Graduale_Aboense_2.jpg?width=160)<br>**Gregorian chant** | là nền tảng phụng vụ, giai điệu đơn âm, nhịp tự do. |
| ![Chân dung Hildegard von Bingen](https://commons.wikimedia.org/wiki/Special:FilePath/Hildegard_von_Bingen.jpg?width=160)<br>**Hildegard von Bingen** | (1098-1179) sáng tác thánh ca và vở nhạc kịch đạo đức *Ordo Virtutum*.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Hildegard%20von%20Bingen%20Ordo%20Virtutum) |
| ![Chân dung Guillaume de Machaut](https://commons.wikimedia.org/wiki/Special:FilePath/Machaut.jpg?width=160)<br>**Ars Nova** | thế kỷ 14 đưa nhịp điệu và ký âm phức tạp hơn; **Guillaume de Machaut** với *Messe de Nostre Dame*.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Machaut%20Messe%20de%20Nostre%20Dame) |

### Hội họa

- **Byzantine:** tranh khảm và icon với nền vàng, nhân vật được cách điệu, không gian phi phối cảnh. Tiêu biểu là mosaic ở Ravenna và Hagia Sophia.
- **Giotto di Bondone:** phá vỡ tính cách điệu, tạo khối và cảm xúc trong *Scrovegni Chapel*.
- **Duccio di Buoninsegna:** *Maestà* kết hợp truyền thống Byzantine với quan sát hiện thực.
- Tác phẩm trực tiếp: [Giotto - Nhà nguyện Scrovegni](https://www.giottoagliscrovegni.it/en/), [Duccio Maestà - Opera del Duomo Siena](https://www.operaduomo.siena.it/en/), [Ravenna mosaics - UNESCO](https://whc.unesco.org/en/list/788/).

| Họa sĩ | Tác phẩm tiêu biểu |
|:---:|---|
| ![Chân dung Giotto di Bondone](https://commons.wikimedia.org/wiki/Special:FilePath/Uffizi_Giotto.jpg?width=160)<br>**Giotto di Bondone** | ![Scrovegni Chapel](https://commons.wikimedia.org/wiki/Special:FilePath/Giotto_di_Bondone.jpg?width=800)<br>Scrovegni Chapel |
| ![Chân dung Duccio di Buoninsegna](https://commons.wikimedia.org/wiki/Special:FilePath/Vite_de_pi%C3%B9_eccellenti_pittori_scultori_ed_architetti_%281767%29_%2814781159891%29.jpg?width=160)<br>**Duccio di Buoninsegna** | ![Maestà](https://commons.wikimedia.org/wiki/Special:FilePath/Duccio_maesta1021.jpg?width=800)<br>Maestà |

### Kiến trúc

- **Hagia Sophia (Istanbul)** kết hợp mái vòm khổng lồ với ánh sáng thần thánh, ảnh hưởng đến kiến trúc Ottoman.
- **Romanesque:** tường dày, cửa nhỏ, vòm tròn; tiêu biểu là tu viện Cluny và nhà thờ Santiago de Compostela.
- **Gothic:** vòm nhọn, trụ bay, cửa kính màu; **Chartres**, **Notre-Dame Paris**, **Duomo Florence**.
- Link trực tiếp: [Hagia Sophia - UNESCO](https://whc.unesco.org/en/list/356/), [Chartres - UNESCO](https://whc.unesco.org/en/list/81/), [Notre-Dame de Paris](https://www.notredamedeparis.fr/en/), [Duomo Florence](https://www.operaduomo.firenze.it/en).

## 3. Phục hưng (khoảng 1400 - 1600)

Phục hưng đặt con người vào trung tâm, phục hồi mẫu mực cổ điển, phát triển phối cảnh tuyến tính và giải phẫu học. Âm nhạc đa bè đạt độ tinh tế cao; kiến trúc tìm lại tỉ lệ và đối xứng.

![Sandro Botticelli, The Birth of Venus](https://commons.wikimedia.org/wiki/Special:FilePath/Sandro_Botticelli_-_La_nascita_di_Venere_-_Google_Art_Project_-_edited.jpg?width=1000)

*Sandro Botticelli, The Birth of Venus. [Xem tại nguồn chính thức](https://www.uffizi.it/en/artworks/birth-of-venus).*

#### Nghệ sĩ & Âm nhạc

[Josquin des Prez - Ave Maria](https://www.youtube.com/results?search_query=Josquin%20Ave%20Maria)

[Palestrina - Sicut cervus](https://www.youtube.com/results?search_query=Palestrina%20Sicut%20cervus)

[Monteverdi - L'Orfeo](https://www.youtube.com/results?search_query=Monteverdi%20L%27Orfeo%20full%20opera)

### Âm nhạc

- Tham khảo: [Renaissance music - Britannica](https://www.britannica.com/art/Renaissance-music), [Josquin - Bảo tàng Met](https://www.metmuseum.org/toah/hd/josq/hd_josq.htm).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Chân dung Josquin des Prez](https://commons.wikimedia.org/wiki/Special:FilePath/Josquin_des_Prez.jpg?width=160)<br>**Josquin des Prez** | đưa kỹ thuật mô phỏng và cân bằng giọng hát lên đỉnh cao trong các motet và mass.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Josquin%20Ave%20Maria) |
| ![Chân dung Giovanni Pierluigi da Palestrina](https://commons.wikimedia.org/wiki/Special:FilePath/Giovanni_Pierluigi_da_Palestrina.jpg?width=160)<br>**Giovanni Pierluigi da Palestrina** | chuẩn hóa phong cách đa bè phụng vụ, trong sáng và cân đối.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Palestrina%20Sicut%20cervus) |
| ![Chân dung Claudio Monteverdi](https://commons.wikimedia.org/wiki/Special:FilePath/Bernardo_Strozzi_-_Claudio_Monteverdi_%28c.1630%29.jpg?width=160)<br>**Madrigal** | phát triển ở Ý, gắn âm nhạc với thơ; **Claudio Monteverdi** là cầu nối sang Baroque.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Monteverdi%20L%27Orfeo) |

### Hội họa

- **Sandro Botticelli:** *The Birth of Venus* ca ngợi vẻ đẹp lý tưởng, đường nét uyển chuyển.
- **Leonardo da Vinci:** *Mona Lisa* với kỹ thuật sfumato; *The Last Supper* về bố cục và tâm lý nhân vật.
- **Michelangelo:** trần nhà nguyện Sistine, sức mạnh hình thể và giải phẫu.
- **Raphael:** *The School of Athens* tổng hòa triết học, phối cảnh và cân bằng.
- **Titian:** màu sắc phong phú, chất liệu sơn dầu; *Venus of Urbino*.
- Tác phẩm trực tiếp: [Botticelli - Uffizi](https://www.uffizi.it/en/artworks/birth-of-venus), [Mona Lisa - Louvre](https://collections.louvre.fr/en/ark:/53355/cl010062370), [Sistine Chapel - Vatican Museums](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/cappella-sistina/volta.html), [School of Athens - Vatican Museums](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-della-segnatura/scuola-di-atene.html), [Titian - Uffizi](https://www.uffizi.it/en/artworks/venus-urbino-titian).

| Họa sĩ | Tác phẩm tiêu biểu |
|:---:|---|
| ![Chân dung Sandro Botticelli](https://commons.wikimedia.org/wiki/Special:FilePath/Sandro_Botticelli_Self-portrait_ca_1475.jpg?width=160)<br>**Sandro Botticelli** | ![The Birth of Venus](https://commons.wikimedia.org/wiki/Special:FilePath/Sandro_Botticelli_-_La_nascita_di_Venere_-_Google_Art_Project_-_edited.jpg?width=800)<br>The Birth of Venus |
| ![Chân dung Leonardo da Vinci](https://commons.wikimedia.org/wiki/Special:FilePath/Francesco_Melzi_-_Portrait_of_Leonardo.png?width=160)<br>**Leonardo da Vinci** | ![Mona Lisa](https://commons.wikimedia.org/wiki/Special:FilePath/Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg?width=800)<br>Mona Lisa |
| ![Chân dung Michelangelo](https://commons.wikimedia.org/wiki/Special:FilePath/Michelangelo_Daniele_da_Volterra_%28dettaglio%29.jpg?width=160)<br>**Michelangelo** | ![Creation of Adam](https://commons.wikimedia.org/wiki/Special:FilePath/Michelangelo_-_Creation_of_Adam_%28cropped%29.jpg?width=800)<br>Creation of Adam |
| ![Chân dung Raphael](https://commons.wikimedia.org/wiki/Special:FilePath/Raffaello_Sanzio.jpg?width=160)<br>**Raphael** | ![The School of Athens](https://commons.wikimedia.org/wiki/Special:FilePath/%22The_School_of_Athens%22_by_Raffaello_Sanzio_da_Urbino.jpg?width=800)<br>The School of Athens |
| ![Chân dung Titian](https://commons.wikimedia.org/wiki/Special:FilePath/Vecellio_di_Gregorio_Tiziano_-_autoritratto.jpg?width=160)<br>**Titian** | ![Venus of Urbino](https://commons.wikimedia.org/wiki/Special:FilePath/Tiziano_-_Venere_di_Urbino_-_Google_Art_Project.jpg?width=800)<br>Venus of Urbino |

### Kiến trúc

- **Filippo Brunelleschi:** mái vòm Duomo Florence, giải pháp kỹ thuật và tỉ lệ cổ điển.
- **Leon Battista Alberti:** lý thuyết kiến trúc, mặt tiền Sant'Andrea Mantua.
- **Donato Bramante:** Tempietto, thiết kế ban đầu cho Vương cung thánh đường St. Peter.
- **Andrea Palladio:** biệt thựVeneto, Villa Rotonda; ảnh hưởng đến kiến trúc tân cổ điển toàn cầu.
- Link trực tiếp: [Duomo Florence](https://www.operaduomo.firenze.it/en/dome), [Villa Rotonda - UNESCO](https://whc.unesco.org/en/list/712/), [St. Peter's Basilica - Vatican](https://www.vatican.va/various/basiliche/san_pietro/index_en.htm).

| Kiến trúc sư | Công trình tiêu biểu |
|:---:|---|
| ![Chân dung Filippo Brunelleschi](https://commons.wikimedia.org/wiki/Special:FilePath/Filippo_Brunelleschi.jpg?width=160)<br>**Filippo Brunelleschi** | ![Mái vòm Duomo Florence](https://commons.wikimedia.org/wiki/Special:FilePath/Cattedrale_di_Santa_Maria_del_Fiore_%E2%80%93_Il_Duomo_di_Firenze.jpg?width=800)<br>Mái vòm Duomo Florence |
| ![Chân dung Leon Battista Alberti](https://commons.wikimedia.org/wiki/Special:FilePath/Leon_Battista_Alberti.jpg?width=160)<br>**Leon Battista Alberti** | ![Sant&#x27;Andrea, Mantua](https://commons.wikimedia.org/wiki/Special:FilePath/Mantoue_basilique_saint_andre_bis.jpg?width=800)<br>Sant&#x27;Andrea, Mantua |
| ![Chân dung Donato Bramante](https://commons.wikimedia.org/wiki/Special:FilePath/Donato_Bramante.jpg?width=160)<br>**Donato Bramante** | ![Tempietto](https://commons.wikimedia.org/wiki/Special:FilePath/Tempietto.jpg?width=800)<br>Tempietto |
| ![Chân dung Andrea Palladio](https://commons.wikimedia.org/wiki/Special:FilePath/Andrea_Palladio.jpg?width=160)<br>**Andrea Palladio** | ![Villa Rotonda](https://commons.wikimedia.org/wiki/Special:FilePath/Larotonda2009.JPG?width=800)<br>Villa Rotonda |

## 4. Baroque (khoảng 1600 - 1750)

Baroque tìm kiếm cảm xúc mãnh liệt, tương phản sáng tối, chuyển động và quy mô hoành tráng. Đây là thời kỳ của nhà hát, nhạc khí phức điệu và không gian kiến trúc kịch tính.

![Rembrandt, The Night Watch](https://commons.wikimedia.org/wiki/Special:FilePath/The_Night_Watch_-_HD.jpg?width=1000)

*Rembrandt, The Night Watch. [Xem tại nguồn chính thức](https://www.rijksmuseum.nl/en/collection/SK-C-5).*

#### Nghệ sĩ & Âm nhạc

[Bach - Brandenburg Concerto No. 3](https://www.youtube.com/results?search_query=Bach%20Brandenburg%20Concerto%20No%203)

[Handel - Messiah, Hallelujah](https://www.youtube.com/results?search_query=Handel%20Messiah%20Hallelujah)

[Vivaldi - The Four Seasons](https://www.youtube.com/results?search_query=Vivaldi%20Four%20Seasons%20complete)

### Âm nhạc

- Tham khảo: [Baroque music - Britannica](https://www.britannica.com/art/Baroque-music), [Bach - Bach Archive Leipzig](https://www.bacharchivleipzig.de/).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Chân dung Claudio Monteverdi](https://commons.wikimedia.org/wiki/Special:FilePath/Bernardo_Strozzi_-_Claudio_Monteverdi_%28c.1630%29.jpg?width=160)<br>**Claudio Monteverdi** | *L'Orfeo* đặt nền móng opera; ngôn ngữ âm nhạc gắn với cảm xúc. |
| ![Chân dung Johann Sebastian Bach](https://commons.wikimedia.org/wiki/Special:FilePath/Johann_Sebastian_Bach.png?width=160)<br>**Johann Sebastian Bach** | đỉnh cao đa âm, *Brandenburg Concertos*, *Mass in B minor*.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Bach%20Brandenburg%20Concerto%20No%203) |
| ![Chân dung George Frideric Handel](https://commons.wikimedia.org/wiki/Special:FilePath/George_Frideric_Handel_by_Balthasar_Denner.jpg?width=160)<br>**George Frideric Handel** | *Messiah*, opera seria, âm nhạc nghi lễ.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Handel%20Messiah%20Hallelujah) |
| ![Chân dung Antonio Vivaldi](https://commons.wikimedia.org/wiki/Special:FilePath/Onbekend_-_Antonio_Vivaldi_-_Bologna_Museo_Internationale_e_biblioteca_della_musica_di_bologna_28-04-2012_9-21-050.jpg?width=160)<br>**Antonio Vivaldi** | *The Four Seasons*, concerto cho violin.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Vivaldi%20Four%20Seasons%20complete) |

### Hội họa

- **Caravaggio:** *The Calling of Saint Matthew*, tenebrism, ánh sáng kịch tính.
- **Artemisia Gentileschi:** *Judith Beheading Holofernes*, sức mạnh và góc nhìn nữ.
- **Peter Paul Rubens:** cơ thể năng động, màu sắc rực rỡ, quy mô lớn.
- **Rembrandt van Rijn:** *The Night Watch*, ánh sáng tâm lý, chân dung tự họa.
- **Johannes Vermeer:** *Girl with a Pearl Earring*, ánh sáng tĩnh lặng, đời sống thường nhật.
- Tác phẩm trực tiếp: [Caravaggio - San Luigi dei Francesi](https://www.sanluigideifrancesi.it/), [Artemisia - Uffizi](https://www.uffizi.it/en/artworks/judith-beheading-holofernes), [Rembrandt - Rijksmuseum](https://www.rijksmuseum.nl/en/collection/SK-C-5), [Vermeer - Mauritshuis](https://www.mauritshuis.nl/en/our-collection/artworks/670-girl-with-a-pearl-earring/).

| Họa sĩ | Tác phẩm tiêu biểu |
|:---:|---|
| ![Chân dung Caravaggio](https://commons.wikimedia.org/wiki/Special:FilePath/Bild-Ottavio_Leoni,_Caravaggio.jpg?width=160)<br>**Caravaggio** | ![The Calling of Saint Matthew](https://commons.wikimedia.org/wiki/Special:FilePath/Caravaggio_%E2%80%94_The_Calling_of_Saint_Matthew.jpg?width=800)<br>The Calling of Saint Matthew |
| ![Chân dung Artemisia Gentileschi](https://commons.wikimedia.org/wiki/Special:FilePath/Artemisia_Gentileschi_Selfportrait_Martyr.jpg?width=160)<br>**Artemisia Gentileschi** | ![Judith Beheading Holofernes](https://commons.wikimedia.org/wiki/Special:FilePath/Artemisia_Gentileschi_-_Judith_Beheading_Holofernes_-_WGA8563.jpg?width=800)<br>Judith Beheading Holofernes |
| ![Chân dung Peter Paul Rubens](https://commons.wikimedia.org/wiki/Special:FilePath/Sir_Peter_Paul_Rubens_-_Portrait_of_the_Artist_-_Google_Art_Project.jpg?width=160)<br>**Peter Paul Rubens** | ![The Three Graces](https://commons.wikimedia.org/wiki/Special:FilePath/Rubens,_Sir_Peter_Paul_-_The_Three_Graces_-_Google_Art_Project.jpg?width=800)<br>The Three Graces |
| ![Chân dung Rembrandt van Rijn](https://commons.wikimedia.org/wiki/Special:FilePath/Rembrandt_van_Rijn_-_Self-Portrait_-_Google_Art_Project.jpg?width=160)<br>**Rembrandt van Rijn** | ![The Night Watch](https://commons.wikimedia.org/wiki/Special:FilePath/The_Night_Watch_-_HD.jpg?width=800)<br>The Night Watch |
| ![Chân dung Johannes Vermeer](https://commons.wikimedia.org/wiki/Special:FilePath/Cropped_version_of_Jan_Vermeer_van_Delft_002.jpg?width=160)<br>**Johannes Vermeer** | ![Girl with a Pearl Earring](https://commons.wikimedia.org/wiki/Special:FilePath/Meisje_met_de_parel.jpg?width=800)<br>Girl with a Pearl Earring |

### Kiến trúc

- **Gian Lorenzo Bernini:** colonnade St. Peter's, *Apollo and Daphne*, kiến trúc và điêu khắc giao hòa.
- **Francesco Borromini:** mặt tiền uốn lượn, hình học phức tạp, San Carlo all Quattro Fontane.
- **Versailles:** cung điện và vườn cảnh biểu trưng quyền lực tuyệt đối.
- Link trực tiếp: [St. Peter's Square - Vatican](https://www.vatican.va/various/basiliche/san_pietro/index_en.htm), [San Carlo all Quattro Fontane](https://www.borromini.it/), [Versailles](https://en.chateauversailles.fr/).

| Kiến trúc sư | Công trình tiêu biểu |
|:---:|---|
| ![Chân dung Gian Lorenzo Bernini](https://commons.wikimedia.org/wiki/Special:FilePath/Gian_Lorenzo_Bernini,_self-portrait,_c1623.jpg?width=160)<br>**Gian Lorenzo Bernini** | ![Quảng trường St. Peter](https://commons.wikimedia.org/wiki/Special:FilePath/St_Peter's_Square,_Vatican_City_-_April_2007.jpg?width=800)<br>Quảng trường St. Peter |
| ![Chân dung Francesco Borromini](https://commons.wikimedia.org/wiki/Special:FilePath/Francesco_Borromini.jpg?width=160)<br>**Francesco Borromini** | ![San Carlo all Quattro Fontane](https://commons.wikimedia.org/wiki/Special:FilePath/San_Carlo_alle_Quattro_Fontane_-_Front.jpg?width=800)<br>San Carlo all Quattro Fontane |

## 5. Rococo và Tân cổ điển (khoảng 1700 - 1800)

Rococo đề cao duyên dáng, trang trí, niềm vui thị giác; Tân cổ điển quay lại sự nghiêm cẩn, đạo đức và mẫu mực cổ điển. Âm nhạc chuyển sang Classical với hình thức sonata, giao hưởng.

![Jean-Honoré Fragonard, The Swing](https://commons.wikimedia.org/wiki/Special:FilePath/The_Swing_%28P430%29.jpg?width=1000)

*Jean-Honoré Fragonard, The Swing. [Xem tại nguồn chính thức](https://www.nationalgallery.org.uk/paintings/jean-honore-fragonard-the-swing).*

#### Nghệ sĩ & Âm nhạc

[Mozart - The Marriage of Figaro](https://www.youtube.com/results?search_query=Mozart%20Marriage%20of%20Figaro%20full%20opera)

[Haydn - Symphony No. 94 Surprise](https://www.youtube.com/results?search_query=Haydn%20Symphony%2094%20Surprise)

### Âm nhạc

- Tham khảo: [Classical music - Britannica](https://www.britannica.com/art/Classical-music), [Mozart - Mozarteum](https://www.mozarteum.at/en/).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Chân dung Jean-Philippe Rameau](https://commons.wikimedia.org/wiki/Special:FilePath/Attribu%C3%A9_%C3%A0_Joseph_Aved,_Portrait_de_Jean-Philippe_Rameau_%28vers_1728%29_-_001.jpg?width=160)<br>**Jean-Philippe Rameau** | lý thuyết hòa âm và opera-ballet.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Rameau%20opera%20ballet) |
| ![Chân dung Joseph Haydn](https://commons.wikimedia.org/wiki/Special:FilePath/Joseph_Haydn,_m%C3%A5lning_av_Thomas_Hardy_fr%C3%A5n_1792.jpg?width=160)<br>**Joseph Haydn** | cha đẻ giao hưởng và tứ tấu dây.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Haydn%20Symphony%2094%20Surprise) |
| ![Chân dung Wolfgang Amadeus Mozart](https://commons.wikimedia.org/wiki/Special:FilePath/Wolfgang-amadeus-mozart_1.jpg?width=160)<br>**Wolfgang Amadeus Mozart** | *The Marriage of Figaro*, *Don Giovanni*, *Requiem*; cân bằng hoàn hảo giữa hình thức và cảm xúc.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Mozart%20Marriage%20of%20Figaro) |

### Hội họa

- **Antoine Watteau:** *Pilgrimage to Cythera*, cảnh lễ hội lãng mạn, màu sắc mềm.
- **Jean-Honoré Fragonard:** *The Swing*, khoái lạc quý tộc, chuyển động nhẹ nhàng.
- **Jacques-Louis David:** *Oath of the Horatii*, lý tưởng công dân, bố cục cứng cỏi.
- **Jean-Auguste-Dominique Ingres:** *Grande Odalisque*, đường nét lý tưởng hóa.
- Tác phẩm trực tiếp: [Watteau - Louvre](https://www.louvre.fr/en/explore/the-palace/a-pilgrimage-to-cythera), [Fragonard - National Gallery](https://www.nationalgallery.org.uk/paintings/jean-honore-fragonard-the-swing), [David - Louvre](https://www.louvre.fr/en/explore/the-palace/oath-of-the-horatii), [Ingres - Louvre](https://www.louvre.fr/en/explore/the-palace/grande-odalisque).

| Họa sĩ | Tác phẩm tiêu biểu |
|:---:|---|
| ![Chân dung Antoine Watteau](https://commons.wikimedia.org/wiki/Special:FilePath/Rosalba_Carriera_Portrait_Antoine_Watteau.jpg?width=160)<br>**Antoine Watteau** | ![Pilgrimage to Cythera](https://commons.wikimedia.org/wiki/Special:FilePath/L'Embarquement_pour_Cyth%C3%A8re,_by_Antoine_Watteau,_from_C2RMF_retouched.jpg?width=800)<br>Pilgrimage to Cythera |
| ![Chân dung Jean-Honoré Fragonard](https://commons.wikimedia.org/wiki/Special:FilePath/Jean-Honor%C3%A9_Fragonard_self-portrait.jpg?width=160)<br>**Jean-Honoré Fragonard** | ![The Swing](https://commons.wikimedia.org/wiki/Special:FilePath/The_Swing_%28P430%29.jpg?width=800)<br>The Swing |
| ![Chân dung Jacques-Louis David](https://commons.wikimedia.org/wiki/Special:FilePath/David_Self_Portrait.jpg?width=160)<br>**Jacques-Louis David** | ![Oath of the Horatii](https://commons.wikimedia.org/wiki/Special:FilePath/Jacques-Louis_David,_Le_Serment_des_Horaces.jpg?width=800)<br>Oath of the Horatii |
| ![Chân dung Jean-Auguste-Dominique Ingres](https://commons.wikimedia.org/wiki/Special:FilePath/Ingres,_Self-portrait.jpg?width=160)<br>**Jean-Auguste-Dominique Ingres** | ![Grande Odalisque](https://commons.wikimedia.org/wiki/Special:FilePath/Jean_Auguste_Dominique_Ingres,_La_Grande_Odalisque,_1814.jpg?width=800)<br>Grande Odalisque |

### Kiến trúc

- **Balthasar Neumann:** cung điện Würzburg, cầu thang và gian phòng Rococo.
- **Robert Adam:** phong cách Adam, trang trí nội thất tinh tế.
- **Jacques-Germain Soufflot:** Panthéon Paris, mái vòm và hàng cột cổ điển.
- **Claude-Nicolas Ledoux:** kiến trúc lý tưởng, hình học thuần khiết.
- Link trực tiếp: [Würzburg Residence - UNESCO](https://whc.unesco.org/en/list/169/), [Panthéon Paris](https://www.paris-pantheon.fr/en/), [Ledoux - Bảo tàng Carnavalet](https://www.carnavalet.paris.fr/en).

| Kiến trúc sư | Công trình tiêu biểu |
|:---:|---|
| ![Chân dung Balthasar Neumann](https://commons.wikimedia.org/wiki/Special:FilePath/Balthasar_Neumann.jpg?width=160)<br>**Balthasar Neumann** | ![Würzburg Residence](https://commons.wikimedia.org/wiki/Special:FilePath/Residencia,_Wurzburgo,_Alemania,_2025-10-03,_DD_104.jpg?width=800)<br>Würzburg Residence |
| ![Chân dung Robert Adam](https://commons.wikimedia.org/wiki/Special:FilePath/Robert-adam.jpg?width=160)<br>**Robert Adam** | ![Phong cách Adam](https://commons.wikimedia.org/wiki/Special:FilePath/Syon_House_2018-06.jpg?width=800)<br>Phong cách Adam |
| ![Chân dung Jacques-Germain Soufflot](https://commons.wikimedia.org/wiki/Special:FilePath/Jacques-Germain_Soufflot_%281713_-1780%29.jpg?width=160)<br>**Jacques-Germain Soufflot** | ![Panthéon Paris](https://commons.wikimedia.org/wiki/Special:FilePath/Pantheon_of_Paris_007.JPG?width=800)<br>Panthéon Paris |
| ![Chân dung Claude-Nicolas Ledoux](https://commons.wikimedia.org/wiki/Special:FilePath/Claude-Nicolas_Ledoux_and_his_Daughter.JPG?width=160)<br>**Claude-Nicolas Ledoux** | ![Kiến trúc lý tưởng](https://commons.wikimedia.org/wiki/Special:FilePath/France_arc_et_senas_saline_royal_main_building_1.jpg?width=800)<br>Kiến trúc lý tưởng |

## 6. Lãng mạn và Hiện thực (khoảng 1800 - 1870)

Lãng mạn đề cao cảm xúc, thiên nhiên, cá nhân và lịch sử dân tộc. Hiện thực quay về đời sống thường nhật, lao động và bất công xã hội. Đây cũng là thời kỳ âm nhạc bùng nổ về quy mô và biểu cảm.

![Eugène Delacroix, Liberty Leading the People](https://commons.wikimedia.org/wiki/Special:FilePath/Eug%C3%A8ne_Delacroix_-_Le_28_Juillet._La_Libert%C3%A9_guidant_le_peuple.jpg?width=1000)

*Eugène Delacroix, Liberty Leading the People. [Xem tại nguồn chính thức](https://www.louvre.fr/en/explore/the-palace/liberty-leading-the-people).*

#### Nghệ sĩ & Âm nhạc

[Beethoven - Symphony No. 9](https://www.youtube.com/results?search_query=Beethoven%20Symphony%20No%209)

[Chopin - Nocturne Op. 9 No. 2](https://www.youtube.com/results?search_query=Chopin%20Nocturne%20Op%209%20No%202)

[Wagner - Ride of the Valkyries](https://www.youtube.com/results?search_query=Wagner%20Ride%20of%20the%20Valkyries)

[Verdi - La Traviata](https://www.youtube.com/results?search_query=Verdi%20La%20Traviata%20full%20opera)

### Âm nhạc

- Tham khảo: [Romantic music - Britannica](https://www.britannica.com/art/Romantic-music), [Beethoven - Beethoven-Haus Bonn](https://www.beethoven.de/en/).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Chân dung Ludwig van Beethoven](https://commons.wikimedia.org/wiki/Special:FilePath/Beethoven.jpg?width=160)<br>**Ludwig van Beethoven** | cầu nối Classical và Romantic; *Symphony No. 9* mở rộng hình thức giao hưởng.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Beethoven%20Symphony%20No%209) |
| ![Chân dung Franz Schubert](https://commons.wikimedia.org/wiki/Special:FilePath/Franz_Schubert_by_Wilhelm_August_Rieder_1875_larger_version.png?width=160)<br>**Franz Schubert** | Lied, giai điệu giàu chất thơ.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Schubert%20lied) |
| ![Chân dung Frédéric Chopin](https://commons.wikimedia.org/wiki/Special:FilePath/Chopin,_by_Wodzinska.JPG?width=160)<br>**Frédéric Chopin** | piano độc tấu, ballad và nocturne.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Chopin%20Nocturne%20Op%209%20No%202) |
| ![Chân dung Giuseppe Verdi](https://commons.wikimedia.org/wiki/Special:FilePath/Giuseppe_Verdi_xilografia.jpg?width=160)<br>**Giuseppe Verdi** | opera Ý, *La Traviata*, *Aida*.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Verdi%20La%20Traviata) |
| ![Chân dung Richard Wagner](https://commons.wikimedia.org/wiki/Special:FilePath/RichardWagner.jpg?width=160)<br>**Richard Wagner** | nhạc kịch tổng thể, *Ring Cycle*, leitmotif.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Wagner%20Ride%20of%20the%20Valkyries) |

### Hội họa

- **Francisco Goya:** *The Third of May 1808*, chiến tranh và bạo lực; *Black Paintings*.
- **Eugène Delacroix:** *Liberty Leading the People*, màu sắc và chuyển động.
- **Caspar David Friedrich:** *Wanderer above the Sea of Fog*, thiên nhiên siêu hình.
- **J. M. W. Turner:** *Rain, Steam and Speed*, ánh sáng và khí quyển.
- **Gustave Courbet:** *The Stone Breakers*, hiện thực lao động.
- **Jean-François Millet:** *The Gleaners*, đời sống nông dân.
- Tác phẩm trực tiếp: [Goya - Prado](https://www.museodelprado.es/en/the-collection/art-work/the-3rd-of-may-1808-in-madrid/9f9a4a1d-1a4d-4b6d-b8a1-1e1b1f7b1b1b), [Delacroix - Louvre](https://www.louvre.fr/en/explore/the-palace/liberty-leading-the-people), [Friedrich - Hamburger Kunsthalle](https://www.hamburger-kunsthalle.de/en/collection/artists/caspar-david-friedrich), [Turner - National Gallery](https://www.nationalgallery.org.uk/paintings/joseph-mallord-william-turner-rain-steam-and-speed-the-great-western-railway), [Courbet - Met essay](https://www.metmuseum.org/toah/hd/rlsm/hd_rlsm.htm), [Millet - Musée d'Orsay](https://www.musee-orsay.fr/en/artworks/des-glaneuses-7130).

| Họa sĩ | Tác phẩm tiêu biểu |
|:---:|---|
| ![Chân dung Francisco Goya](https://commons.wikimedia.org/wiki/Special:FilePath/Vicente_L%C3%B3pez_Porta%C3%B1a_-_el_pintor_Francisco_de_Goya.jpg?width=160)<br>**Francisco Goya** | ![The Third of May 1808](https://commons.wikimedia.org/wiki/Special:FilePath/El_Tres_de_Mayo,_by_Francisco_de_Goya,_from_Prado_thin_black_margin.jpg?width=800)<br>The Third of May 1808 |
| ![Chân dung Eugène Delacroix](https://commons.wikimedia.org/wiki/Special:FilePath/Autoportrait_-_Eug%C3%A8ne_Delacroix_-_Mus%C3%A9e_du_Louvre_Peintures_RF_25.jpg?width=160)<br>**Eugène Delacroix** | ![Liberty Leading the People](https://commons.wikimedia.org/wiki/Special:FilePath/Eug%C3%A8ne_Delacroix_-_Le_28_Juillet._La_Libert%C3%A9_guidant_le_peuple.jpg?width=800)<br>Liberty Leading the People |
| ![Chân dung Caspar David Friedrich](https://commons.wikimedia.org/wiki/Special:FilePath/Carl_Johann_Baehr_-_Bildnis_des_Malers_Caspar_David_Friedrich.jpg?width=160)<br>**Caspar David Friedrich** | ![Wanderer above the Sea of Fog](https://commons.wikimedia.org/wiki/Special:FilePath/Caspar_David_Friedrich_-_Wanderer_above_the_Sea_of_Fog.jpeg?width=800)<br>Wanderer above the Sea of Fog |
| ![Chân dung J. M. W. Turner](https://commons.wikimedia.org/wiki/Special:FilePath/Joseph_Mallord_William_Turner_auto-retrato.jpg?width=160)<br>**J. M. W. Turner** | ![Rain, Steam and Speed](https://commons.wikimedia.org/wiki/Special:FilePath/Rain_Steam_and_Speed_the_Great_Western_Railway.jpg?width=800)<br>Rain, Steam and Speed |
| ![Chân dung Gustave Courbet](https://commons.wikimedia.org/wiki/Special:FilePath/Gustave_Courbet,_photograph_Atelier_Nadar,_c._1860s.jpg?width=160)<br>**Gustave Courbet** | ![The Stone Breakers](https://commons.wikimedia.org/wiki/Special:FilePath/Gustave_Courbet_-_The_Stonebreakers_-_WGA05457.jpg?width=800)<br>The Stone Breakers |
| ![Chân dung Jean-François Millet](https://commons.wikimedia.org/wiki/Special:FilePath/Jean-FrancoisMillet%28Nadar%29.jpg?width=160)<br>**Jean-François Millet** | ![The Gleaners](https://commons.wikimedia.org/wiki/Special:FilePath/Jean-Fran%C3%A7ois_Millet_-_Gleaners_-_Google_Art_Project.jpg?width=800)<br>The Gleaners |

### Kiến trúc

- **Gothic Revival:** Augustus Plugin, Charles Barry; Nhà Quốc hội Anh.
- **Neo-Renaissance và Eclecticism:** Opéra Garnier, Paris.
- **Kiến trúc sắt kính:** Crystal Palace (Joseph Paxton) cho Triển lãm 1851.
- Link trực tiếp: [Palace of Westminster - UNESCO](https://whc.unesco.org/en/list/426/), [Opéra Garnier](https://www.operadeparis.fr/en/visit/opera-garnier), [Crystal Palace - V&A](https://www.vam.ac.uk/articles/the-crystal-palace).

| Kiến trúc sư | Công trình tiêu biểu |
|:---:|---|
| ![Chân dung Augustus Plugin](https://commons.wikimedia.org/wiki/Special:FilePath/Augustus_Welby_Northmore_Pugin_from_NPG.jpg?width=160)<br>**Augustus Plugin** | ![Gothic Revival](https://commons.wikimedia.org/wiki/Special:FilePath/Scarisbrick_Hall,_April_2015.JPG?width=800)<br>Gothic Revival |
| ![Chân dung Charles Barry](https://commons.wikimedia.org/wiki/Special:FilePath/Sir_Charles_Barry_by_John_Prescott_Knight.jpg?width=160)<br>**Charles Barry** | ![Palace of Westminster](https://commons.wikimedia.org/wiki/Special:FilePath/Palace_of_Westminster_as_seen_from_Westminster_Bridge.jpg?width=800)<br>Palace of Westminster |
| ![Chân dung Joseph Paxton](https://commons.wikimedia.org/wiki/Special:FilePath/Joseph_Paxton_by_Maull_&_Co,_c1860s.jpg?width=160)<br>**Joseph Paxton** | ![Crystal Palace](https://commons.wikimedia.org/wiki/Special:FilePath/Crystal_Palace_General_view_from_Water_Temple.jpg?width=800)<br>Crystal Palace |

## 7. Ấn tượng và Hậu ấn tượng (khoảng 1860 - 1900)

Ấn tượng tập trung vào ánh sáng, màu sắc và khoảnh khắc; Hậu ấn tượng mở rộng cấu trúc, biểu cảm và biểu tượng. Âm nhạc đi tìm màu sắc hòa âm mới, tiến tới hiện đại.

![Vincent van Gogh, The Starry Night](https://commons.wikimedia.org/wiki/Special:FilePath/VanGogh-starry_night_ballance1.jpg?width=1000)

*Vincent van Gogh, The Starry Night. [Xem tại nguồn chính thức](https://www.moma.org/collection/works/79802).*

#### Nghệ sĩ & Âm nhạc

[Debussy - Prélude à l'après-midi d'un faune](https://www.youtube.com/results?search_query=Debussy%20Prelude%20afternoon%20faun)

[Ravel - Boléro](https://www.youtube.com/results?search_query=Ravel%20Bolero)

### Âm nhạc

- Tham khảo: [Impressionism in music - Britannica](https://www.britannica.com/art/impressionism-music), [Debussy - BnF](https://www.bnf.fr/en).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Chân dung Claude Debussy](https://commons.wikimedia.org/wiki/Special:FilePath/Claude_Debussy_by_Atelier_Nadar.jpg?width=160)<br>**Claude Debussy** | *Prélude à l'après-midi d'un faune*, hòa âm toàn cung, màu sắc mơ hồ.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Debussy%20Prelude%20afternoon%20faun) |
| ![Chân dung Maurice Ravel](https://commons.wikimedia.org/wiki/Special:FilePath/Maurice_Ravel_1925.jpg?width=160)<br>**Maurice Ravel** | *Boléro*, *Daphnis et Chloé*, dàn nhạc tinh xảo.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Ravel%20Bolero) |
| ![Chân dung Erik Satie](https://commons.wikimedia.org/wiki/Special:FilePath/Satie-erik-4ff9d0bde1749.jpg?width=160)<br>**Erik Satie** | tối giản, Gymnopédies, ảnh hưởng đến nghệ thuật tiên phong.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Satie%20Gymnopedie) |

### Hội họa

- **Claude Monet:** *Impression, Sunrise*, *Water Lilies*; nghiên cứu ánh sáng theo thời gian.
- **Pierre-Auguste Renoir:** *Bal du moulin de la Galette*, niềm vui đời sống.
- **Edgar Degas:** *The Dance Class*, chuyển động và bố cục cắt góc.
- **Berthe Morisot:** *The Cradle*, góc nhìn nữ tính, nét bút nhẹ.
- **Vincent van Gogh:** *The Starry Night*, màu sắc biểu cảm, nét xoáy.
- **Paul Cézanne:** *Mont Sainte-Victoire*, hình khối và cấu trúc tiền lập thể.
- **Georges Seurat:** *A Sunday on La Grande Jatte*, pointillism.
- **Paul Gauguin:** *Where Do We Come From? What Are We? Where Are We Going?*, màu sắc biểu tượng.
- Tác phẩm trực tiếp: [Monet - Marmottan](https://www.marmottan.fr/en/collections/impression-sunrise/), [Renoir - Musée d'Orsay](https://www.musee-orsay.fr/en/artworks/bal-du-moulin-de-la-galette-7260), [Degas - Musée d'Orsay](https://www.musee-orsay.fr/en/artworks/la-classe-de-danse-7100), [Morisot - Musée d'Orsay](https://www.musee-orsay.fr/en/artworks/le-berceau-7170), [Van Gogh - MoMA](https://www.moma.org/collection/works/79802), [Cézanne - MoMA](https://www.moma.org/collection/works/78486), [Seurat - Art Institute Chicago](https://www.arctic.edu/artworks/27992/a-sunday-on-la-grande-jatte-1884), [Gauguin - MFA Boston](https://www.mfa.org/collections/object/where-do-we-come-from-what-are-we-what-are-we-going-to-33558).

| Họa sĩ | Tác phẩm tiêu biểu |
|:---:|---|
| ![Chân dung Claude Monet](https://commons.wikimedia.org/wiki/Special:FilePath/Claude_Monet_1899_Nadar_crop.jpg?width=160)<br>**Claude Monet** | ![Impression, Sunrise](https://commons.wikimedia.org/wiki/Special:FilePath/Claude_Monet,_Impression,_soleil_levant.jpg?width=800)<br>Impression, Sunrise |
| ![Chân dung Pierre-Auguste Renoir](https://commons.wikimedia.org/wiki/Special:FilePath/Pierre_Auguste_Renoir,_uncropped_image.jpg?width=160)<br>**Pierre-Auguste Renoir** | ![Bal du moulin de la Galette](https://commons.wikimedia.org/wiki/Special:FilePath/Pierre-Auguste_Renoir,_Le_Moulin_de_la_Galette.jpg?width=800)<br>Bal du moulin de la Galette |
| ![Chân dung Edgar Degas](https://commons.wikimedia.org/wiki/Special:FilePath/Edgar_Degas_self_portrait_1855FXD.jpg?width=160)<br>**Edgar Degas** | ![The Dance Class](https://commons.wikimedia.org/wiki/Special:FilePath/Edgar_Degas_The_Dance_Class.jpg?width=800)<br>The Dance Class |
| ![Chân dung Berthe Morisot](https://commons.wikimedia.org/wiki/Special:FilePath/Morisot_berthe_photo.jpg?width=160)<br>**Berthe Morisot** | ![The Cradle](https://commons.wikimedia.org/wiki/Special:FilePath/Berthe_Morisot_-_The_Cradle_-_Google_Art_Project.jpg?width=800)<br>The Cradle |
| ![Chân dung Vincent van Gogh](https://commons.wikimedia.org/wiki/Special:FilePath/Self-portrait_-_Vincent_van_Gogh.jpg?width=160)<br>**Vincent van Gogh** | ![The Starry Night](https://commons.wikimedia.org/wiki/Special:FilePath/VanGogh-starry_night_ballance1.jpg?width=800)<br>The Starry Night |
| ![Chân dung Paul Cézanne](https://commons.wikimedia.org/wiki/Special:FilePath/Paul-Cezanne.jpg?width=160)<br>**Paul Cézanne** | ![Mont Sainte-Victoire](https://commons.wikimedia.org/wiki/Special:FilePath/Paul_C%C3%A9zanne_-_Montagne_Saint-victoire_-_Google_Art_Project.jpg?width=800)<br>Mont Sainte-Victoire |
| ![Chân dung Georges Seurat](https://commons.wikimedia.org/wiki/Special:FilePath/Georges_Seurat_1888_%28cropped%29.jpg?width=160)<br>**Georges Seurat** | ![A Sunday on La Grande Jatte](https://commons.wikimedia.org/wiki/Special:FilePath/A_Sunday_on_La_Grande_Jatte,_Georges_Seurat,_1884.jpg?width=800)<br>A Sunday on La Grande Jatte |
| ![Chân dung Paul Gauguin](https://commons.wikimedia.org/wiki/Special:FilePath/Paul_Gauguin_1891.png?width=160)<br>**Paul Gauguin** | ![Where Do We Come From?](https://commons.wikimedia.org/wiki/Special:FilePath/Paul_Gauguin_-_D'ou_venons-nous.jpg?width=800)<br>Where Do We Come From? |

### Kiến trúc

- **Art Nouveau:** Hector Guimard với các ga metro Paris; Antoni Gaudí với Sagrada Família, Casa Batlló.
- **Kỹ thuật mới:** tháp Eiffel (1889) biểu tượng của sắt và kỹ thuật.
- Link trực tiếp: [Eiffel Tower](https://www.toureiffel.paris/en), [Sagrada Família](https://sagradafamilia.org/en/), [Casa Batlló](https://www.casabatllo.es/en/), [Guimard - Musée d'Orsay](https://www.musee-orsay.fr/en/artworks).

| Kiến trúc sư | Công trình tiêu biểu |
|:---:|---|
| ![Chân dung Hector Guimard](https://commons.wikimedia.org/wiki/Special:FilePath/Hector-Guimard-%281907%29.jpg?width=160)<br>**Hector Guimard** | ![Ga metro Paris](https://commons.wikimedia.org/wiki/Special:FilePath/M%C3%A9tro_P%C3%A8re_Lachaise_sous_la_neige_01.jpg?width=800)<br>Ga metro Paris |
| ![Chân dung Antoni Gaudí](https://commons.wikimedia.org/wiki/Special:FilePath/Antoni_Gaud%C3%AD.jpg?width=160)<br>**Antoni Gaudí** | ![Sagrada Família](https://commons.wikimedia.org/wiki/Special:FilePath/SF_maig_2_cropped.jpg?width=800)<br>Sagrada Família |

## 8. Hiện đại (khoảng 1900 - 1945)

Chủ nghĩa hiện đại phá vỡ quy ước: không gian phẳng, hình học, vô thức, tốc độ và công nghiệp. Âm nhạc rời khỏi điệu tính; kiến trúc chức năng hóa; hội họa trở thành phòng thí nghiệm về hình thức.

![Frank Lloyd Wright, Fallingwater](https://commons.wikimedia.org/wiki/Special:FilePath/Fallingwater3.jpg?width=1000)

*Frank Lloyd Wright, Fallingwater. [Xem tại nguồn chính thức](https://fallingwater.org/).*

#### Nghệ sĩ & Âm nhạc

[Stravinsky - The Rite of Spring](https://www.youtube.com/results?search_query=Stravinsky%20Rite%20of%20Spring)

[Schoenberg - Pierrot Lunaire](https://www.youtube.com/results?search_query=Schoenberg%20Pierrot%20Lunaire)

[Gershwin - Rhapsody in Blue](https://www.youtube.com/results?search_query=Gershwin%20Rhapsody%20in%20Blue)

### Âm nhạc

- Tham khảo: [Modernism in music - Britannica](https://www.britannica.com/art/modernism-music), [Stravinsky - BnF](https://www.bnf.fr/en).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Chân dung Igor Stravinsky](https://commons.wikimedia.org/wiki/Special:FilePath/Igor_Stravinsky_LOC_32392u.jpg?width=160)<br>**Igor Stravinsky** | *The Rite of Spring*, nhịp điệu bất quy tắc, gây tranh cãi.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Stravinsky%20Rite%20of%20Spring) |
| ![Chân dung Arnold Schoenberg](https://commons.wikimedia.org/wiki/Special:FilePath/Arnold_sch%C3%B6nberg_man_ray.jpg?width=160)<br>**Arnold Schoenberg** | mười hai cung, *Pierrot Lunaire*.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Schoenberg%20Pierrot%20Lunaire) |
| ![Chân dung Alban Berg](https://commons.wikimedia.org/wiki/Special:FilePath/Alban_Berg_%281885%E2%80%931935%29_~1930_%C2%A9_Max_Fenichel_%281885%E2%80%931942%29.jpg?width=160)<br>**Alban Berg** | *Wozzeck*, biểu cảm và cấu trúc.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Berg%20Wozzeck) |
| ![Chân dung Béla Bartók](https://commons.wikimedia.org/wiki/Special:FilePath/B%C3%A9la_Bart%C3%B3k_1943.jpg?width=160)<br>**Béla Bartók** | âm nhạc dân gian Đông Âu, nhịp điệu phức tạp.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Bartok%20Music%20for%20Strings%20Percussion%20Celesta) |
| ![Chân dung George Gershwin](https://commons.wikimedia.org/wiki/Special:FilePath/George_Gershwin_1937.jpg?width=160)<br>**George Gershwin** | *Rhapsody in Blue*, giao thoa jazz và cổ điển.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Gershwin%20Rhapsody%20in%20Blue) |

### Hội họa

- **Henri Matisse:** *Dance*, màu sắc thuần khiết, fauvism.
- **Pablo Picasso:** *Guernica*, lập thể và phản chiến.
- **Georges Braque:** lập thể, phân mảnh không gian.
- **Wassily Kandinsky:** *Composition VII*, trừu tượng biểu cảm.
- **Piet Mondrian:** *Broadway Boogie Woogie*, hình học và nhịp điệu.
- **Salvador Dalí:** *The Persistence of Memory*, siêu thực.
- **Frida Kahlo:** chân dung tự họa, bản sắc và đau đớn.
- Tác phẩm trực tiếp: [Matisse - Hermitage](https://www.hermitagemuseum.org/wps/portal/hermitage/digital-collection/01.+Paintings/28450), [Picasso - Museo Reina Sofía](https://www.museoreinasofia.es/en/collection/artwork/guernica), [Kandinsky - Tretyakov](https://www.tretyakovgallery.ru/en/collection/kompozitsiya-vii/), [Mondrian - MoMA](https://www.moma.org/collection/works/78682), [Dalí - MoMA](https://www.moma.org/collection/works/79018), [Kahlo - Harry Ransom Center](https://www.hrc.utexas.edu/arts/kahlo/).

| Họa sĩ | Tác phẩm tiêu biểu |
|:---:|---|
| ![Chân dung Henri Matisse](https://commons.wikimedia.org/wiki/Special:FilePath/Portrait_of_Henri_Matisse_1933_May_20.jpg?width=160)<br>**Henri Matisse** | ![Dance II](https://commons.wikimedia.org/wiki/Special:FilePath/Henri_Matisse_-_Dance_II_%28Hermitage_Museum%29.jpg?width=800)<br>Dance II |
| ![Chân dung Pablo Picasso](https://commons.wikimedia.org/wiki/Special:FilePath/Pablo_picasso_1.jpg?width=160)<br>**Pablo Picasso** | ![Guernica](https://en.wikipedia.org/wiki/Special:FilePath/PicassoGuernica.jpg?width=800)<br>Guernica |
| ![Chân dung Georges Braque](https://commons.wikimedia.org/wiki/Special:FilePath/Georges_Braque,_1908,_photograph_published_in_Gelett_Burgess,_The_Wild_Men_of_Paris,_Architectural_Record,_May_1910.jpg?width=160)<br>**Georges Braque** | ![Trees at L&#x27;Estaque](https://commons.wikimedia.org/wiki/Special:FilePath/GeorgesBraqueTreesAtEstaque.jpg?width=800)<br>Trees at L&#x27;Estaque |
| ![Chân dung Wassily Kandinsky](https://commons.wikimedia.org/wiki/Special:FilePath/Wassily_kandinsky.jpg?width=160)<br>**Wassily Kandinsky** | ![Composition VII](https://commons.wikimedia.org/wiki/Special:FilePath/Composition_VII_-_Wassily_Kandinsky,_GAC.jpg?width=800)<br>Composition VII |
| ![Chân dung Piet Mondrian](https://commons.wikimedia.org/wiki/Special:FilePath/Piet_Mondriaan.jpg?width=160)<br>**Piet Mondrian** | ![Broadway Boogie Woogie](https://commons.wikimedia.org/wiki/Special:FilePath/Piet_Mondrian,_1942_-_Broadway_Boogie_Woogie.jpg?width=800)<br>Broadway Boogie Woogie |
| ![Chân dung Salvador Dalí](https://commons.wikimedia.org/wiki/Special:FilePath/Salvador_Dal%C3%AD_1939.jpg?width=160)<br>**Salvador Dalí** | ![The Persistence of Memory](https://en.wikipedia.org/wiki/Special:FilePath/The_Persistence_of_Memory.jpg?width=800)<br>The Persistence of Memory |
| ![Chân dung Frida Kahlo](https://commons.wikimedia.org/wiki/Special:FilePath/Frida_Kahlo,_by_Guillermo_Kahlo_%28cropped%29.jpg?width=160)<br>**Frida Kahlo** | ![The Two Fridas](https://en.wikipedia.org/wiki/Special:FilePath/The_Two_Fridas.jpg?width=800)<br>The Two Fridas |

### Kiến trúc

- **Frank Lloyd Wright:** Fallingwater, kiến trúc hòa vào thiên nhiên.
- **Le Corbusier:** Villa Savoye, năm điểm của kiến trúc hiện đại.
- **Bauhaus:** Walter Gropius, Dessau; công năng, hình học, công nghiệp.
- **Ludwig Mies van der Rohe:** Barcelona Pavilion, "less is more".
- Link trực tiếp: [Fallingwater](https://fallingwater.org/), [Villa Savoye](https://www.villa-savoye.fr/en/), [Bauhaus Dessau](https://www.bauhaus-dessau.de/en/), [Barcelona Pavilion](https://miesbcn.com/en/).

| Kiến trúc sư | Công trình tiêu biểu |
|:---:|---|
| ![Chân dung Frank Lloyd Wright](https://commons.wikimedia.org/wiki/Special:FilePath/Frank_Lloyd_Wright_portrait.jpg?width=160)<br>**Frank Lloyd Wright** | ![Fallingwater](https://commons.wikimedia.org/wiki/Special:FilePath/Fallingwater,_PA_1997_06.jpg?width=800)<br>Fallingwater |
| ![Chân dung Le Corbusier](https://commons.wikimedia.org/wiki/Special:FilePath/Le_Corbusier_%281964%29.jpg?width=160)<br>**Le Corbusier** | ![Villa Savoye](https://commons.wikimedia.org/wiki/Special:FilePath/Villa_Savoye_%288237925975%29.jpg?width=800)<br>Villa Savoye |
| ![Chân dung Walter Gropius](https://commons.wikimedia.org/wiki/Special:FilePath/WalterGropius-1919.jpg?width=160)<br>**Walter Gropius** | ![Bauhaus Dessau](https://commons.wikimedia.org/wiki/Special:FilePath/Dessau_Bauhaus-Geb%C3%A4ude_asv2024-06_img1.jpg?width=800)<br>Bauhaus Dessau |
| ![Chân dung Ludwig Mies van der Rohe](https://commons.wikimedia.org/wiki/Special:FilePath/Ludwig_Mies_van_der_Rohe.jpg?width=160)<br>**Ludwig Mies van der Rohe** | ![Barcelona Pavilion](https://commons.wikimedia.org/wiki/Special:FilePath/The_Barcelona_Pavilion,_Barcelona,_2010.jpg?width=800)<br>Barcelona Pavilion |

## 9. Hậu chiến và Đương đại (1945 - nay)

Sau 1945, trung tâm nghệ thuật dịch chuyển sang New York và lan rộng toàn cầu. Nghệ thuật trừu tượng, pop, tối giản, sắp đặt, video và kỹ thuật số mở rộng khái niệm tác phẩm. Kiến trúc chuyển sang hình dạng phi tuyến, bền vững và đô thị hóa.

![Guggenheim Museum Bilbao, Frank Gehry](https://commons.wikimedia.org/wiki/Special:FilePath/Museo_Guggenheim,_Bilbao_%2831273245344%29.jpg?width=1000)

*Guggenheim Museum Bilbao, Frank Gehry. [Xem tại nguồn chính thức](https://www.guggenheim-bilbao.eus/en).*

#### Nghệ sĩ & Âm nhạc

[John Cage - 4'33"](https://www.youtube.com/results?search_query=John%20Cage%204%2033)

[Steve Reich - Music for 18 Musicians](https://www.youtube.com/results?search_query=Steve%20Reich%20Music%20for%2018%20Musicians)

[Arvo Pärt - Spiegel im Spiegel](https://www.youtube.com/results?search_query=Arvo%20Part%20Spiegel%20im%20Spiegel)

### Âm nhạc

- Tham khảo: [Contemporary classical music - Britannica](https://www.britannica.com/art/contemporary-classical-music), [IRCAM](https://www.ircam.fr/).

| Nhạc sĩ / chủ đề | Tác phẩm tiêu biểu & nghe |
|:---:|---|
| ![Chân dung John Cage](https://commons.wikimedia.org/wiki/Special:FilePath/Opdracht_GPD_componist_John_Cage_,_kop,_Bestanddeelnr_934-2728.jpg?width=160)<br>**John Cage** | *4'33"*, âm thanh môi trường và ngẫu nhiên.<br>[▶ Nghe](https://www.youtube.com/results?search_query=John%20Cage%204%2033) |
| ![Chân dung Karlheinz Stockhausen](https://commons.wikimedia.org/wiki/Special:FilePath/Stockhausen_March_2004_excerpt.jpg?width=160)<br>**Karlheinz Stockhausen** | âm nhạc điện tử, không gian âm thanh.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Stockhausen%20electronic%20music) |
| ![Chân dung Steve Reich](https://commons.wikimedia.org/wiki/Special:FilePath/Steve_Reich,_composer,_cropped.jpg?width=160)<br>**Steve Reich** | minimalism, *Music for 18 Musicians*.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Steve%20Reich%20Music%20for%2018%20Musicians) |
| ![Chân dung Philip Glass](https://commons.wikimedia.org/wiki/Special:FilePath/Philip_Glass_018_crop.jpg?width=160)<br>**Philip Glass** | opera và tối giản.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Philip%20Glass%20opera) |
| ![Chân dung Arvo Pärt](https://commons.wikimedia.org/wiki/Special:FilePath/Arvo_P%C3%A4rt.jpg?width=160)<br>**Arvo Pärt** | tintinnabuli, thinh lặng và thiêng liêng.<br>[▶ Nghe](https://www.youtube.com/results?search_query=Arvo%20Part%20Spiegel%20im%20Spiegel) |

### Hội họa

- **Jackson Pollock:** *One: Number 31, 1950*, action painting.
- **Mark Rothko:** color field, trải nghiệm tĩnh lặng.
- **Andy Warhol:** *Campbell's Soup Cans*, pop art và văn hóa tiêu dùng.
- **Roy Lichtenstein:** *Whaam!*, truyện tranh và mỹ thuật.
- **Jean-Michel Basquiat:** biểu tượng đường phố, bản sắc và quyền lực.
- **Yayoi Kusama:** dots, infinity rooms, sắp đặt.
- Tác phẩm trực tiếp: [Pollock - MoMA](https://www.moma.org/collection/works/78386), [Rothko - Tate](https://www.tate.org.uk/art/artworks/rothko-no-61-rust-and-blue-t01167), [Warhol - MoMA](https://www.moma.org/collection/works/79809), [Lichtenstein - Tate](https://www.tate.org.uk/art/artworks/lichtenstein-whaam-t00897), [Basquiat - Brooklyn Museum](https://www.brooklynmuseum.org/opencollection/artists/307), [Kusama - Tate](https://www.tate.org.uk/art/artists/yayoi-kusama-8098).

| Họa sĩ | Tác phẩm tiêu biểu |
|:---:|---|
| ![Chân dung Jackson Pollock](https://commons.wikimedia.org/wiki/Special:FilePath/Jackson_Pollock's_passport_%28cropped%29.jpg?width=160)<br>**Jackson Pollock** | ![One: Number 31, 1950](https://commons.wikimedia.org/wiki/Special:FilePath/Regarding_One.jpg?width=800)<br>One: Number 31, 1950 |
| ![Chân dung Mark Rothko](https://commons.wikimedia.org/wiki/Special:FilePath/Consuelo_Kanaga,_Mark_Rothko,_Yorktown_Heights,_ca._1949.jpg?width=160)<br>**Mark Rothko** | ![No. 61 (Rust and Blue)](https://en.wikipedia.org/wiki/Special:FilePath/No_61_Mark_Rothko.jpg?width=800)<br>No. 61 (Rust and Blue) |
| ![Chân dung Andy Warhol](https://commons.wikimedia.org/wiki/Special:FilePath/Andy_Warhol_at_the_Jewish_Museum_%28by_Bernard_Gotfryd%29_%E2%80%93_LOC.jpg?width=160)<br>**Andy Warhol** | ![Campbell&#x27;s Soup Cans](https://commons.wikimedia.org/wiki/Special:FilePath/Campbell's_Soup_Cans_by_Andy_Warhol.jpg?width=800)<br>Campbell&#x27;s Soup Cans |
| ![Chân dung Roy Lichtenstein](https://commons.wikimedia.org/wiki/Special:FilePath/Roy_Lichtenstein,_painter_1969_%28cropped%29.jpg?width=160)<br>**Roy Lichtenstein** | ![Whaam!](https://en.wikipedia.org/wiki/Special:FilePath/Roy_Lichtenstein_Whaam.jpg?width=800)<br>Whaam! |
| **Jean-Michel Basquiat** | ![Chân dung Basquiat](https://commons.wikimedia.org/wiki/Special:FilePath/Jean-Michel_Basquiat.jpg?width=800)<br>Chân dung Basquiat |
| **Yayoi Kusama** | ![Chân dung Kusama](https://commons.wikimedia.org/wiki/Special:FilePath/Yayoi_Kusama_in_2005.jpg?width=800)<br>Chân dung Kusama |

### Kiến trúc

- **Frank Gehry:** Guggenheim Bilbao, hình khối kim loại uốn lượn.
- **Zaha Hadid:** phong cách tham số, đường cong chảy.
- **Tadao Ando:** bê tông, ánh sáng, thiền.
- **Renzo Piano:** Centre Pompidou, tái cấu trúc không gian văn hóa.
- Link trực tiếp: [Guggenheim Bilbao](https://www.guggenheim-bilbao.eus/en), [Zaha Hadid - Design Museum](https://designmuseum.org/designers/zaha-hadid), [Tadao Ando - Chichu Art Museum](https://benesse-artsite.jp/en/art/chichu.html), [Centre Pompidou](https://www.centrepompidou.fr/en/).

| Kiến trúc sư | Công trình tiêu biểu |
|:---:|---|
| ![Chân dung Frank Gehry](https://commons.wikimedia.org/wiki/Special:FilePath/Frank_Gehry,_Viljo_Revell_Centenary_reception,_2010_%28S2311_fl2969_it0089%29_%28cropped%29.jpg?width=160)<br>**Frank Gehry** | ![Guggenheim Bilbao](https://commons.wikimedia.org/wiki/Special:FilePath/2019-04-28_Bilbao_%28Espa%C3%B1a_2019%29_Guggenheim_Museum.jpg?width=800)<br>Guggenheim Bilbao |
| ![Chân dung Zaha Hadid](https://commons.wikimedia.org/wiki/Special:FilePath/Zaha_Hadid_in_Heydar_Aliyev_Cultural_center_in_Baku_nov_2013_%28cropped%29.jpg?width=160)<br>**Zaha Hadid** | ![Kiến trúc tham số](https://commons.wikimedia.org/wiki/Special:FilePath/Heydar_Aliyev_Center_1.2.jpg?width=800)<br>Kiến trúc tham số |
| ![Chân dung Tadao Ando](https://commons.wikimedia.org/wiki/Special:FilePath/Tadao_Ando.jpg?width=160)<br>**Tadao Ando** | ![Chichu Art Museum](https://commons.wikimedia.org/wiki/Special:FilePath/150505_Chichu_Art_Museum_Naoshima_Island_Kagawa_pref_Japan01s3.jpg?width=800)<br>Chichu Art Museum |
| ![Chân dung Renzo Piano](https://commons.wikimedia.org/wiki/Special:FilePath/Renzo_Piano.jpg?width=160)<br>**Renzo Piano** | ![Centre Pompidou](https://commons.wikimedia.org/wiki/Special:FilePath/Centre_Pompidou_%40_Jardin_Anne-Frank.jpg?width=800)<br>Centre Pompidou |

## Bảng đối chiếu nhanh

| Thời kỳ | Âm nhạc | Hội họa | Kiến trúc |
|---|---|---|---|
| Tiền sử - Cổ đại | Nhạc nghi lễ, Seikilos | Hang động, Ai Cập, Hy Lạp | Kim tự tháp, Parthenon, Pantheon |
| Trung đại | Gregorian, Ars Nova | Byzantine, Giotto | Romanesque, Gothic |
| Phục hưng | Đa bè, Palestrina | Leonardo, Michelangelo, Raphael | Brunelleschi, Palladio |
| Baroque | Bach, Handel, Vivaldi | Caravaggio, Rembrandt, Vermeer | Bernini, Versailles |
| Rococo - Tân cổ điển | Mozart, Haydn | Watteau, David, Ingres | Neumann, Soufflot |
| Lãng mạn - Hiện thực | Beethoven, Wagner, Verdi | Turner, Delacroix, Courbet | Gothic Revival, Crystal Palace |
| Ấn tượng - Hậu ấn tượng | Debussy, Ravel | Monet, Van Gogh, Cézanne | Eiffel, Gaudí |
| Hiện đại | Stravinsky, Schoenberg | Picasso, Kandinsky, Kahlo | Wright, Le Corbusier, Bauhaus |
| Đương đại | Cage, Reich, Pärt | Pollock, Warhol, Kusama | Gehry, Hadid, Ando |

## Nguồn tham khảo chính thống

- [The Met - Heilbrunn Timeline of Art History](https://www.metmuseum.org/toah/)
- [Britannica - Art Movements and Styles](https://www.britannica.com/explore/art-movements-styles)
- [UNESCO World Heritage List](https://whc.unesco.org/en/list/)
- [Louvre Collections](https://collections.louvre.fr/en/)
- [Uffizi Galleries](https://www.uffizi.it/en/artworks)
- [Vatican Museums](https://www.museivaticani.va/)
- [MoMA Collection](https://www.moma.org/collection/)
- [Tate Art](https://www.tate.org.uk/art)
- [Rijksmuseum Collection](https://www.rijksmuseum.nl/en/collection)
- [Musée d'Orsay](https://www.musee-orsay.fr/en/artworks)
- [National Gallery London](https://www.nationalgallery.org.uk/paintings)
- [The Metropolitan Museum of Art Collection](https://www.metmuseum.org/art/collection)

> **Ghi chú về niên đại:** Các mốc thời gian chỉ là tương đối. Nghệ thuật ngoài châu Âu (Trung Quốc, Ấn Độ, Nhật Bản, Hồi giáo, châu Phi, châu Mỹ bản địa) có những dòng chảy song song và riêng biệt; có thể bổ sung thành các nhánh `skos:narrower` trong frontmatter khi mở rộng ghi chú.

## Related Notes & Concepts

- [[Triết học]] — khái niệm cha (`skos:broader`)
- [[Bản thể học]] — liên kết ngang (`skos:related`)

### Các thời kỳ nghệ thuật (skos:narrower)

- [[Nghệ thuật tiền sử và Cổ đại]]
- [[Nghệ thuật Trung đại]]
- [[Phục hưng]]
- [[Baroque]]
- [[Rococo và Tân cổ điển]]
- [[Lãng mạn và Hiện thực]]
- [[Ấn tượng và Hậu ấn tượng]]
- [[Hiện đại]]
- [[Đương đại]]

### Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
