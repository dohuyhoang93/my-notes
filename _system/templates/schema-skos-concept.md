---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type":
  - "schema:DefinedTerm"
  - "skos:Concept"
identifier: "<% tp.date.now("YYYYMMDDHHmmss") %>"
name: "<% tp.file.title %>"
skos:prefLabel: "<% tp.file.title %>"
skos:altLabel: []
skos:definition: ""
skos:inScheme: "Inbox"
skos:broader: []
skos:narrower: []
skos:related: []
dateCreated: "<% tp.date.now("YYYY-MM-DDTHH:mm:ss+07:00") %>"
dateModified: "<% tp.date.now("YYYY-MM-DDTHH:mm:ss+07:00") %>"
inLanguage: "vi"
keywords:
  - concept
creativeWorkStatus: "seed" # seed | growing | evergreen | archived
---

# <% tp.file.title %>

## Định nghĩa cốt lõi (Definition)
<% tp.file.cursor() %>

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)
* **Khái niệm rộng hơn (Broader):** 
* **Khái niệm hẹp hơn (Narrower):** 
* **Khái niệm liên quan ngang hàng (Related):** 

## Các tài liệu nhắc đến khái niệm này
```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```
