<%*
// 1. Khai báo danh sách 17 chủ đề và ánh xạ tự động sang @type & genre chuẩn Schema.org
const domains = [
  { label: "1. Khoa học máy tính", genre: "Computer Science", type: "TechArticle", tag: "cs" },
  { label: "2. Lập trình", genre: "Programming & Software Engineering", type: "TechArticle", tag: "programming" },
  { label: "3. AI, Trí tuệ nhân tạo, LLM", genre: "Artificial Intelligence & LLM", type: "TechArticle", tag: "ai-llm" },
  { label: "4. Phân tích dữ liệu & Công cụ tư duy", genre: "Data Analytics & Thinking Tools", type: "HowTo", tag: "data-tools" },
  { label: "5. Sản xuất công nghiệp & Tự động hóa", genre: "Industrial Automation & Lean", type: "HowTo", tag: "automation" },
  { label: "6. Triết học", genre: "Philosophy", type: "ScholarlyArticle", tag: "philosophy" },
  { label: "7. Bản thể học (Ontology)", genre: "Ontology", type: "DefinedTerm", tag: "ontology" },
  { label: "8. Toán học", genre: "Mathematics", type: "ScholarlyArticle", tag: "math" },
  { label: "9. Ngôn ngữ học", genre: "Linguistics", type: "DefinedTerm", tag: "linguistics" },
  { label: "10. Tư duy & Nhận thức", genre: "Cognitive Science & Thinking", type: "ScholarlyArticle", tag: "thinking" },
  { label: "11. Sinh học thần kinh", genre: "Neurobiology", type: "ScholarlyArticle", tag: "neurobiology" },
  { label: "12. Điều phối, Quản lý, Tổ chức", genre: "Operations & Organization", type: "HowTo", tag: "operations" },
  { label: "13. Quản trị (Governance)", genre: "Corporate Governance", type: "Report", tag: "governance" },
  { label: "14. Quản trị Rủi ro", genre: "Risk Management", type: "AnalysisNewsArticle", tag: "risk" },
  { label: "15. Kinh tế học", genre: "Economics", type: "AnalysisNewsArticle", tag: "economics" },
  { label: "16. Marketing", genre: "Marketing", type: "Article", tag: "marketing" },
  { label: "17. Cổ phiếu, Chứng khoán, Đầu tư", genre: "Finance & Investing", type: "AnalysisNewsArticle", tag: "investing" }
];

// 2. Mở hộp thoại chọn lĩnh vực
const selected = await tp.system.suggester(
  (item) => item.label,
  domains,
  false,
  "Chọn lĩnh vực chính của ghi chú (nhấn Esc để để mặc định Inbox):"
);

const chosen = selected || { genre: "Inbox", type: "DigitalDocument", tag: "unclassified" };

// 3. Mở hộp thoại nhập chủ đề trọng tâm (about)
const aboutInput = await tp.system.prompt("Chủ đề cụ thể / Khái niệm trọng tâm (about):", "unclassified");
const aboutValue = aboutInput ? aboutInput.trim() : "unclassified";

// 4. Khởi tạo thông số thời gian & định danh chuẩn ISO 8601
const noteTitle = tp.file.title;
const noteId = tp.date.now("YYYYMMDDHHmmss");
const isoNow = tp.date.now("YYYY-MM-DDTHH:mm:ssZ");
-%>
---
"@context": "https://schema.org"
"@type": "<% chosen.type %>"
identifier: "<% noteId %>"
name: "<% noteTitle %>"
alternateName: []
dateCreated: "<% isoNow %>"
dateModified: "<% isoNow %>"
inLanguage: "vi"
genre: "<% chosen.genre %>"
about:
  - "<% aboutValue %>"
keywords:
  - <% chosen.tag %>
creativeWorkStatus: "seed"
isPartOf: []
mentions:
  - "[[Welcome]]"
---

# <% noteTitle %>

## Overview


## Content


## Related Notes


```json-ld
{
  "@context": "https://schema.org",
  "@type": "<% chosen.type %>",
  "@id": "urn:obsidian:note:<% noteId %>",
  "name": "<% noteTitle %>",
  "dateCreated": "<% isoNow %>",
  "dateModified": "<% isoNow %>",
  "inLanguage": "vi",
  "genre": "<% chosen.genre %>",
  "about": [
    {
      "@type": "DefinedTerm",
      "name": "<% aboutValue %>"
    }
  ],
  "creativeWorkStatus": "seed",
  "mentions": ["Welcome"]
}
```
