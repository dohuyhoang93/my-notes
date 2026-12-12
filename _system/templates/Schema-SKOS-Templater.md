<%*
// 1. Chọn bản chất ghi chú: Khái niệm (SKOS + Schema.org) hay Tài liệu/Bài phân tích (Schema.org)
const noteModes = [
  { label: "💡 Khái niệm / Thuật ngữ cốt lõi (Schema.org DefinedTerm + SKOS Concept)", mode: "concept" },
  { label: "📄 Tài liệu / Bài phân tích / Quy trình (Schema.org Article/HowTo/Report)", mode: "document" }
];

const selectedMode = await tp.system.suggester(
  (item) => item.label,
  noteModes,
  false,
  "1/3. Chọn bản chất của ghi chú:"
);
const isConcept = selectedMode && selectedMode.mode === "concept";

// 2. Danh sách 17 lĩnh vực của bạn
const domains = [
  { label: "1. Khoa học máy tính", genre: "Computer Science", docType: "TechArticle", tag: "cs" },
  { label: "2. Lập trình", genre: "Programming & Software Engineering", docType: "TechArticle", tag: "programming" },
  { label: "3. AI, Trí tuệ nhân tạo, LLM", genre: "Artificial Intelligence & LLM", docType: "TechArticle", tag: "ai-llm" },
  { label: "4. Phân tích dữ liệu & Công cụ tư duy", genre: "Data Analytics & Thinking Tools", docType: "HowTo", tag: "data-tools" },
  { label: "5. Sản xuất công nghiệp & Tự động hóa", genre: "Industrial Automation & Lean", docType: "HowTo", tag: "automation" },
  { label: "6. Triết học", genre: "Philosophy", docType: "ScholarlyArticle", tag: "philosophy" },
  { label: "7. Bản thể học (Ontology)", genre: "Ontology", docType: "ScholarlyArticle", tag: "ontology" },
  { label: "8. Toán học", genre: "Mathematics", docType: "ScholarlyArticle", tag: "math" },
  { label: "9. Ngôn ngữ học", genre: "Linguistics", docType: "ScholarlyArticle", tag: "linguistics" },
  { label: "10. Tư duy & Nhận thức", genre: "Cognitive Science & Thinking", docType: "ScholarlyArticle", tag: "thinking" },
  { label: "11. Sinh học thần kinh", genre: "Neurobiology", docType: "ScholarlyArticle", tag: "neurobiology" },
  { label: "12. Điều phối, Quản lý, Tổ chức", genre: "Operations & Organization", docType: "HowTo", tag: "operations" },
  { label: "13. Quản trị (Governance)", genre: "Corporate Governance", docType: "Report", tag: "governance" },
  { label: "14. Quản trị Rủi ro", genre: "Risk Management", docType: "AnalysisNewsArticle", tag: "risk" },
  { label: "15. Kinh tế học", genre: "Economics", docType: "AnalysisNewsArticle", tag: "economics" },
  { label: "16. Marketing", genre: "Marketing", docType: "Article", tag: "marketing" },
  { label: "17. Cổ phiếu, Chứng khoán, Đầu tư", genre: "Finance & Investing", docType: "AnalysisNewsArticle", tag: "investing" },
  { label: "18. Nghệ thuật & Thẩm mỹ", genre: "Art & Aesthetics", docType: "ScholarlyArticle", tag: "arts" }
];

const selectedDomain = await tp.system.suggester(
  (item) => item.label,
  domains,
  false,
  "2/3. Chọn lĩnh vực (inScheme / genre):"
);
const chosen = selectedDomain || { genre: "Inbox", docType: "DigitalDocument", tag: "unclassified" };

// 3. Nhập thông tin bổ sung tùy theo chế độ
let promptLabel = isConcept 
  ? "3/3. Khái niệm cha bao trùm (skos:broader - nhập tên file hoặc Enter để bỏ qua):" 
  : "3/3. Chủ đề trọng tâm (schema:about):";
const userInput = await tp.system.prompt(promptLabel, "");
const cleanInput = userInput ? userInput.trim() : "";

// 4. Thông số định danh & thời gian chuẩn ISO 8601
const noteTitle = tp.file.title;
const noteId = tp.date.now("YYYYMMDDHHmmss");
const isoNow = tp.date.now("YYYY-MM-DDTHH:mm:ssZ");
-%>
---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
<%* if (isConcept) { -%>
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "<% noteId %>"
name: "<% noteTitle %>"
skos:prefLabel: "<% noteTitle %>"
skos:altLabel: []
skos:definition: ""
skos:inScheme: "<% chosen.genre %>"
skos:broader:
<%* if (cleanInput) { -%>
  - "[[<% cleanInput %>]]"
<%* } else { -%>
  []
<%* } -%>
skos:narrower: []
skos:related: []
<%* } else { -%>
"@type": "schema:<% chosen.docType %>"
identifier: "<% noteId %>"
name: "<% noteTitle %>"
alternateName: []
genre: "<% chosen.genre %>"
about:
  - "<% cleanInput || 'unclassified' %>"
isPartOf: []
mentions: []
<%* } -%>
dateCreated: "<% isoNow %>"
dateModified: "<% isoNow %>"
inLanguage: "vi"
keywords:
  - <% chosen.tag %>
creativeWorkStatus: "seed"
---

# <% noteTitle %>

<%* if (isConcept) { -%>
## Định nghĩa cốt lõi (Definition)


## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)
* **Khái niệm rộng hơn (Broader):** <% cleanInput ? `[[${cleanInput}]]` : "" %>
* **Khái niệm hẹp hơn (Narrower):** 
* **Khái niệm liên quan ngang hàng (Related):** 

## Diễn giải & Ví dụ thực tế


## Các tài liệu nhắc đến khái niệm này
```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

> [!info]- Dữ liệu JSON-LD (Schema.org + SKOS)
> ```json-ld
> {
>   "@context": {
>     "schema": "https://schema.org",
>     "skos": "http://w3.org"
>   },
>   "@type": ["schema:DefinedTerm", "skos:Concept"],
>   "@id": "urn:obsidian:concept:<% noteId %>",
>   "skos:prefLabel": "<% noteTitle %>",
>   "skos:inScheme": "<% chosen.genre %>",
>   "skos:broader": "<% cleanInput %>",
>   "schema:dateCreated": "<% isoNow %>"
> }
> ```
<%* } else { -%>
## Overview


## Content


## Related Notes & Concepts


> [!info]- Dữ liệu JSON-LD (Schema.org)
> ```json-ld
> {
>   "@context": "https://schema.org",
>   "@type": "<% chosen.docType %>",
>   "@id": "urn:obsidian:note:<% noteId %>",
>   "name": "<% noteTitle %>",
>   "genre": "<% chosen.genre %>",
>   "about": "<% cleanInput || 'unclassified' %>",
>   "dateCreated": "<% isoNow %>",
>   "dateModified": "<% isoNow %>"
> }
> ```
<%* } -%>
