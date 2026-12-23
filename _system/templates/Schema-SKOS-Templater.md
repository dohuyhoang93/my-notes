<%*
// 1. Chọn bản chất ghi chú: Khái niệm (SKOS + Schema.org) hay Tài liệu (Schema.org)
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

// 2. Danh sách lĩnh vực — SINH TỰ ĐỘNG từ _system/registry/vault.yaml
// (đừng sửa tay; chạy: python -X utf8 _system/scripts/vault_ops.py sync)
// BEGIN GENERATED:schemes
// Sinh từ _system/registry/vault.yaml — KHÔNG sửa tay; chạy vault_ops.py sync
const domains = [
  { label: "0. Thiết kế phần mềm", genre: "Software Design", docType: "TechArticle", tag: "software-design" },
  { label: "0. Kỹ thuật hiệu năng", genre: "Performance Engineering", docType: "TechArticle", tag: "performance-engineering" },
  { label: "0. Máy tính cá nhân", genre: "Personal Computing", docType: "TechArticle", tag: "personal-computing" },
  { label: "0. Tương tác người-máy", genre: "Human-Computer Interaction", docType: "TechArticle", tag: "hci" },
  { label: "0. Hệ điều hành", genre: "Operating System", docType: "TechArticle", tag: "os" },
  { label: "0. Thiết kế bằng hợp đồng", genre: "Design by Contract", docType: "TechArticle", tag: "dbc" },
  { label: "0. Tính đồng thời", genre: "Concurrency", docType: "TechArticle", tag: "concurrency" },
  { label: "1. Khoa học máy tính", genre: "Computer Science", docType: "TechArticle", tag: "cs" },
  { label: "2. Lập trình & Kỹ nghệ phần mềm", genre: "Programming & Software Engineering", docType: "TechArticle", tag: "programming" },
  { label: "3. Trí tuệ nhân tạo & LLM", genre: "Artificial Intelligence & LLM", docType: "TechArticle", tag: "ai-llm" },
  { label: "4. Phân tích dữ liệu & Công cụ tư duy", genre: "Data Analytics & Thinking Tools", docType: "HowTo", tag: "data-tools" },
  { label: "5. Tự động hóa công nghiệp & Lean", genre: "Industrial Automation & Lean", docType: "HowTo", tag: "automation" },
  { label: "6. Triết học", genre: "Philosophy", docType: "ScholarlyArticle", tag: "philosophy" },
  { label: "7. Ontology (tin học)", genre: "Ontology", docType: "ScholarlyArticle", tag: "ontology" },
  { label: "8. Toán học", genre: "Mathematics", docType: "ScholarlyArticle", tag: "math" },
  { label: "9. Ngôn ngữ học", genre: "Linguistics", docType: "ScholarlyArticle", tag: "linguistics" },
  { label: "10. Khoa học nhận thức & Tư duy", genre: "Cognitive Science & Thinking", docType: "ScholarlyArticle", tag: "thinking" },
  { label: "11. Sinh học thần kinh", genre: "Neurobiology", docType: "ScholarlyArticle", tag: "neurobiology" },
  { label: "12. Vận hành & Tổ chức", genre: "Operations & Organization", docType: "HowTo", tag: "operations" },
  { label: "13. Quản trị doanh nghiệp", genre: "Corporate Governance", docType: "Report", tag: "governance" },
  { label: "14. Quản lý rủi ro", genre: "Risk Management", docType: "AnalysisNewsArticle", tag: "risk" },
  { label: "15. Kinh tế học", genre: "Economics", docType: "AnalysisNewsArticle", tag: "economics" },
  { label: "16. Marketing", genre: "Marketing", docType: "Article", tag: "marketing" },
  { label: "17. Tài chính & Đầu tư", genre: "Finance & Investing", docType: "AnalysisNewsArticle", tag: "investing" },
  { label: "18. Nghệ thuật & Thẩm mỹ", genre: "Art & Aesthetics", docType: "ScholarlyArticle", tag: "arts" },
];
// END GENERATED:schemes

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
  skos: "http://www.w3.org/2004/02/skos/core#"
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
<%* } else { -%>
## Overview


## Content


## Related Notes & Concepts

<%* } -%>
