---

"@context": "https://schema.org"
"@type": "CollectionPage"
name: "Knowledge Dashboard"
description: "Trung tâm điều phối tri thức chuẩn Schema.org & SKOS"
cssclasses:
  - wide-page
creativeWorkStatus: "growing"
keywords: []
inLanguage: "vi"
dateModified: "2026-12-17T17:37:00+07:00"
dateCreated: "2026-12-12T00:00:00+07:00"
identifier: "20261217173700"
---

# 🧠 Knowledge Dashboard

> [!abstract] Tổng quan hệ thống tri thức
> Trang điều khiển tự động tổng hợp dữ liệu từ toàn bộ ghi chú tuân theo chuẩn **Schema.org** (Tài liệu, Phân tích, Quy trình) và **SKOS** (Hệ thống phân cấp khái niệm).

---

## 📥 1. Inbox & Ý tưởng thô cần xử lý (`seed`)
*Danh sách các ghi chú chưa phân loại hoặc đang ở trạng thái hạt giống (`creativeWorkStatus: "seed"`).*

```dataview
TABLE WITHOUT ID
  file.link AS "Ghi chú",
  choice(genre, genre, file.frontmatter["skos:inScheme"]) AS "Lĩnh vực / Hệ thống",
  file.frontmatter["@type"] AS "Loại thực thể",
  dateCreated AS "Ngày tạo"
WHERE creativeWorkStatus = "seed" OR genre = "Inbox"
SORT dateCreated DESC
LIMIT 20
```

---

## 🌳 2. Cây phân cấp Khái niệm (SKOS Taxonomy Tree)
*Tự động vẽ sơ đồ nhiều tầng từ các liên kết `skos:broader` và `skos:narrower` theo từng lĩnh vực.*

```dataviewjs
const concepts = dv.pages()
  .where(p => {
    const t = p["@type"];
    return Array.isArray(t) ? t.includes("skos:Concept") : t === "skos:Concept";
  });

function getLinks(field) {
  if (!field) return [];
  const arr = Array.isArray(field) ? field : [field];
  return arr.map(item => item?.path ? item.path : String(item).replace(/[\[\]]/g, ""));
}

const childrenMap = new Map();
const hasParent = new Set();

for (const page of concepts) {
  const path = page.file.path;
  if (!childrenMap.has(path)) childrenMap.set(path, new Set());

  for (const broaderRaw of getLinks(page["skos:broader"])) {
    const parentPage = dv.page(broaderRaw);
    if (parentPage) {
      const pPath = parentPage.file.path;
      if (!childrenMap.has(pPath)) childrenMap.set(pPath, new Set());
      childrenMap.get(pPath).add(path);
      hasParent.add(path);
    }
  }

  for (const narrowerRaw of getLinks(page["skos:narrower"])) {
    const childPage = dv.page(narrowerRaw);
    if (childPage) {
      const cPath = childPage.file.path;
      childrenMap.get(path).add(cPath);
      hasParent.add(cPath);
    }
  }
}

function buildTree(pagePath, visited = new Set()) {
  if (visited.has(pagePath)) return null;
  visited.add(pagePath);

  const page = dv.page(pagePath);
  if (!page) return null;

  const childPaths = Array.from(childrenMap.get(pagePath) || []);
  const subItems = childPaths
    .map(cPath => buildTree(cPath, new Set(visited)))
    .filter(Boolean);

  return {
    page: page,
    children: subItems
  };
}

function renderList(nodes, container) {
  const ul = container.createEl("ul");
  for (const node of nodes) {
    const li = ul.createEl("li");
    const a = li.createEl("a", {
      text: node.page.file.name,
      href: node.page.file.path,
      cls: "internal-link"
    });
    a.setAttr("data-href", node.page.file.path);
    
    if (node.children && node.children.length > 0) {
      renderList(node.children, li);
    }
  }
}

const roots = concepts.where(p => !hasParent.has(p.file.path));
const schemes = [...new Set(roots.map(p => p["skos:inScheme"] || "Chưa phân nhóm"))].sort();

if (schemes.length === 0) {
  dv.paragraph("*Chưa có ghi chú khái niệm (`skos:Concept`) nào được tạo.*");
} else {
  for (const scheme of schemes) {
    dv.header(3, `📂 ${scheme}`);
    const schemeRoots = roots
      .where(p => (p["skos:inScheme"] || "Chưa phân nhóm") === scheme)
      .sort(p => p.file.name);
    
    const treeData = schemeRoots.map(r => buildTree(r.file.path)).filter(Boolean);
    renderList(treeData, dv.container);
  }
}
```

## 🗺️ Sơ đồ Đồ thị Tri thức Trực quan (SKOS Graph)
*Tự động vẽ sơ đồ khối: Mũi tên liền = Cha/Con (Broader/Narrower), Mũi tên đứt = Liên ngành (Related).*

```dataviewjs
const concepts = dv.pages()
  .where(p => {
    const t = p["@type"];
    return Array.isArray(t) ? t.includes("skos:Concept") : t === "skos:Concept";
  });

if (concepts.length === 0) {
  dv.paragraph("*Chưa có khái niệm nào để vẽ sơ đồ.*");
} else {
  function getLinks(field) {
    if (!field) return [];
    const arr = Array.isArray(field) ? field : [field];
    return arr.map(item => item?.path ? item.path : String(item).replace(/[\[\]]/g, ""));
  }

  // Tạo ID an toàn cho từng node trong Mermaid
  const idMap = new Map();
  let idx = 0;
  for (const p of concepts) {
    idMap.set(p.file.path, `N${idx++}`);
  }

  // Gom nhóm theo lĩnh vực (skos:inScheme)
  const schemes = new Map();
  for (const p of concepts) {
    const scheme = p["skos:inScheme"] || "Chưa phân nhóm";
    if (!schemes.has(scheme)) schemes.set(scheme, []);
    schemes.get(scheme).push(p);
  }

  let lines = ["graph TD"];

  // 1. Vẽ các khung nhóm (Subgraph) và các hộp Khái niệm
  let sIdx = 0;
  for (const [schemeName, pages] of schemes.entries()) {
    lines.push(`  subgraph S${sIdx++} ["📂 ${schemeName}"]`);
    for (const p of pages) {
      const id = idMap.get(p.file.path);
      const label = p.file.name.replace(/"/g, "'");
      lines.push(`    ${id}["${label}"]`);
    }
    lines.push("  end");
  }

  // 2. Vẽ các đường nối (Cạnh đồ thị)
  const edges = new Set();

  for (const p of concepts) {
    const u = idMap.get(p.file.path);

    // Quan hệ Cha -> Con (Broader / Narrower)
    for (const bRaw of getLinks(p["skos:broader"])) {
      const parent = dv.page(bRaw);
      if (parent && idMap.has(parent.file.path)) {
        const v = idMap.get(parent.file.path);
        edges.add(`  ${v} --> ${u}`);
      }
    }
    for (const nRaw of getLinks(p["skos:narrower"])) {
      const child = dv.page(nRaw);
      if (child && idMap.has(child.file.path)) {
        const v = idMap.get(child.file.path);
        edges.add(`  ${u} --> ${v}`);
      }
    }

    // Quan hệ Liên ngành (Related - nét đứt 2 chiều)
    for (const rRaw of getLinks(p["skos:related"])) {
      const rel = dv.page(rRaw);
      if (rel && idMap.has(rel.file.path)) {
        const v = idMap.get(rel.file.path);
        const pair = [u, v].sort();
        edges.add(`  ${pair[0]} <-.->|related| ${pair[1]}`);
      }
    }
  }

  lines.push(...edges);

  // Xuất ra khối mã Mermaid để Obsidian tự động render thành hình vẽ
  dv.paragraph("```mermaid\n" + lines.join("\n") + "\n```");
}
```

---

## 🔗 3. Mạng lưới Khái niệm & Liên kết ngang (`skos:related`)
*Tra cứu nhanh định nghĩa, từ đồng nghĩa và các cầu nối tư duy liên ngành.*

```dataview
TABLE WITHOUT ID
  file.link AS "Khái niệm",
  file.frontmatter["skos:inScheme"] AS "Lĩnh vực",
  file.frontmatter["skos:altLabel"] AS "Tên gọi khác",
  file.frontmatter["skos:related"] AS "Liên kết ngang (Related)"
WHERE contains(file.frontmatter["@type"], "skos:Concept")
SORT file.frontmatter["skos:inScheme"] ASC, file.name ASC
```

---

## 📚 4. Thống kê Tài liệu theo 18 Lĩnh vực (`schema:genre`)
*Gom nhóm toàn bộ bài viết kỹ thuật, nghiên cứu, phân tích và quy trình theo từng chuyên ngành.*

```dataview
TABLE WITHOUT ID
  key AS "Lĩnh vực (Genre)",
  rows.file.link AS "Danh sách tài liệu",
  length(rows) AS "Số lượng"
WHERE genre != null AND genre != "Inbox"
GROUP BY genre
SORT length(rows) DESC
```

---

## 🗂️ 5. Phân loại theo Bản chất Nội dung (`@type`)
*Phân tách các dạng bài viết: Bài kỹ thuật (`TechArticle`), Nghiên cứu (`ScholarlyArticle`), Quy trình (`HowTo`), Phân tích (`AnalysisNewsArticle`)...*

```dataview
TABLE WITHOUT ID
  key AS "Loại thực thể (@type)",
  rows.file.link AS "Ghi chú",
  length(rows) AS "Tổng số"
WHERE file.frontmatter["@type"] != null AND !contains(file.frontmatter["@type"], "skos:Concept") AND file.frontmatter["@type"] != "CollectionPage"
GROUP BY file.frontmatter["@type"]
SORT length(rows) DESC
```

---

## ⏱️ 6. Cập nhật gần đây nhất
*10 ghi chú vừa được chỉnh sửa trong toàn bộ kho tri thức.*

```dataview
TABLE WITHOUT ID
  file.link AS "Ghi chú",
  choice(genre, genre, file.frontmatter["skos:inScheme"]) AS "Lĩnh vực",
  creativeWorkStatus AS "Trạng thái",
  dateModified AS "Cập nhật lúc"
WHERE file.name != this.file.name AND dateModified != null
SORT dateModified DESC
LIMIT 10
```
