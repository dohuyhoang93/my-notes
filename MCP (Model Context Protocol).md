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
dateModified: "2026-12-17T18:00:39+07:00"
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

Giao thức mở chuẩn hoá cách mô hình/agent kết nối với công cụ, dữ liệu và tài nguyên bên ngoài qua một giao diện thống nhất (tools, resources, prompts).

## Điểm cốt lõi

- Tách tích hợp khỏi mô hình: một server MCP có thể phục vụ nhiều client/agent khác nhau.
- Ba khái niệm chính: tools (hàm gọi được), resources (dữ liệu đọc), prompts (mẫu tương tác).
- Cần kiểm soát quyền và xác thực vì agent có thể gọi công cụ có tác dụng phụ — liên hệ [[Human-in-the-loop]].
- Giảm chi phí tích hợp N×M giữa agent và hệ thống.

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[AI-Agent]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):** [[AI-Agent]], [[Prompt-Engineering]], [[Human-in-the-loop]]

## Liên kết trong vault

- [[AI-Agent]]
- [[Sử dụng LangGraph để điều phối các tác nhân]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(about, this.file.name) OR contains(mentions, this.file.link)
```

## Ghi nguồn

- **Nguồn tham khảo:** <https://modelcontextprotocol.io/>
- **Liên kết trong vault:** [[AI-Agent]]
- **Liên kết trong vault:** [[Sử dụng LangGraph để điều phối các tác nhân]]
