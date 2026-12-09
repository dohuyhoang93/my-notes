---
"@context":
  schema: "https://schema.org"
  skos: "http://w3.org"
"@type": "schema:AnalysisNewsArticle" # schema:TechArticle | schema:ScholarlyArticle | schema:HowTo | schema:AnalysisNewsArticle | schema:Report
identifier: "<% tp.date.now("YYYYMMDDHHmmss") %>"
name: "<% tp.file.title %>"
alternateName: []
genre: "Inbox"
about: []
isPartOf: []
mentions: []
dateCreated: "<% tp.date.now("YYYY-MM-DDTHH:mm:ss+07:00") %>"
dateModified: "<% tp.date.now("YYYY-MM-DDTHH:mm:ss+07:00") %>"
inLanguage: "vi"
keywords:
  - unclassified
creativeWorkStatus: "seed" # seed | growing | evergreen | archived
---

# <% tp.file.title %>

## Overview
<% tp.file.cursor() %>

## Content


## Related Notes & Concepts


> [!info]- Đặc tả JSON-LD của Tài liệu này
> ```json-ld
> {
>   "@context": {
>     "schema": "https://schema.org",
>     "skos": "http://w3.org"
>   },
>   "@type": "schema:AnalysisNewsArticle",
>   "@id": "urn:obsidian:note:<% tp.date.now("YYYYMMDDHHmmss") %>",
>   "name": "<% tp.file.title %>",
>   "genre": "Inbox",
>   "about": [],
>   "inLanguage": "vi",
>   "creativeWorkStatus": "seed",
>   "dateCreated": "<% tp.date.now("YYYY-MM-DDTHH:mm:ss+07:00") %>",
>   "dateModified": "<% tp.date.now("YYYY-MM-DDTHH:mm:ss+07:00") %>"
> }
> ```
