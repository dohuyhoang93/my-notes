---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222232000'
name: Coupling
skos:prefLabel: Coupling
skos:altLabel:
- Độ kết dính
- Sự phụ thuộc
- Module coupling
skos:definition: 'Độ đo **mức độ phụ thuộc** giữa các module/class/component. **Low
  Coupling** (lỏng lẻo) = thay đổi module A ít ảnh hưởng module B — mục tiêu thiết
  kế tốt. **High Coupling** (chặt chẽ) = thay đổi A kéo theo sửa B — rủi ro, khó bảo
  trì. 6 loại coupling (từ yếu đến mạnh): (1) **Data Coupling** — truyền data đơn
  giản (parameter), (2) **Stamp Coupling** — truyền cấu trúc dữ liệu (struct/object),
  (3) **Control Coupling** — truyền flag/control flow, (4) **External Coupling** —
  chia sẻ format/file/protocol bên ngoài, (5) **Common Coupling** — chia sẻ global
  data, (6) **Content Coupling** — truy cập trực tiếp internals của module khác. Nguyên
  tắc: **Maximize cohesion, minimize coupling**.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Software Design]]'
skos:narrower: []
skos:related:
- '[[Cohesion]]'
- '[[Information Hiding]]'
- '[[Encapsulation]]'
- '[[Coupling vs Cohesion]]'
- Dependency Inversion
- Interface Segregation
- Law of Demeter
- '[[Getter-Setter Anti-pattern]]'
- Coupling Metrics
dateCreated: '2026-12-22T23:20:00+07:00'
dateModified: '2026-12-23T15:10:00+07:00'
inLanguage: vi
keywords:
- coupling
- cohesion
- software-design
- data-coupling
- stamp-coupling
- control-coupling
- external-coupling
- common-coupling
- content-coupling
- dependency-inversion
- law-of-demeter
tags:
- coupling
- cohesion
- software-design
- data-coupling
- stamp-coupling
- control-coupling
- external-coupling
- common-coupling
- content-coupling
- dependency-inversion
- law-of-demeter
creativeWorkStatus: growing
---




# Coupling (Độ kết dính)

## Định nghĩa cốt lõi (Definition)

**Coupling (Độ kết dính)** là độ đo **mức độ phụ thuộc** giữa các module/class/component.

- **Low Coupling (Lỏng lẻo):** Thay đổi module A **ít hoặc không** ảnh hưởng module B — **mục tiêu thiết kế tốt**.
- **High Coupling (Chặt chẽ):** Thay đổi module A **kéo theo** phải sửa module B — rủi ro, khó bảo trì, khó test, khó reuse.

> *"Maximize cohesion, minimize coupling."* — Larry Constantine

## 6 Loại Coupling (Từ Yếu → Mạnh) — Constantine & Yourdon

| Loại | Mô tả | Ví dụ | Mức độ |
|---|---|---|---|
| **1. Data Coupling** | Truyền **data đơn giản** (primitive, value) qua parameter | `func calculate(int x, int y)` | **Yếu nhất** ✅ |
| **2. Stamp Coupling** | Truyền **cấu trúc dữ liệu** (struct, object, DTO) | `func process(UserDTO dto)` | Yếu ✅ |
| **3. Control Coupling** | Truyền **flag/control flow** điều khiển logic bên trong | `func save(bool isNew)` | Trung bình ⚠️ |
| **4. External Coupling** | Chia sẻ **format/file/protocol** bên ngoài (API, DB schema, file format) | REST API contract, SQL schema | Trung bình ⚠️ |
| **5. Common Coupling** | Chia sẻ **global data** (global variable, singleton, static field) | `GlobalConfig.instance()` | Mạnh ❌ |
| **6. Content Coupling** | Module A **truy cập trực tiếp internals** của module B (private field, private method) | `moduleB.privateField = 1` | **Mạnh nhất** ❌ |

## Ví dụ & Cách Refactor

### 1. Content Coupling → Data Coupling
```java
// SAI: Content Coupling
class OrderService {
    public void process(Order order) {
        order.status = "PROCESSING";  // Truy cập trực tiếp field private
        order.items.forEach(item -> item.price *= 1.1); // Truy cập internals
    }
}

// ĐÚNG: Data Coupling
class OrderService {
    public void process(Order order) {
        order.markAsProcessing();     // Method public
        order.applyDiscount(1.1);     // Method public
    }
}

class Order {
    private String status;
    private List<Item> items;
    public void markAsProcessing() { this.status = "PROCESSING"; }
    public void applyDiscount(double factor) { items.forEach(i -> i.price *= factor); }
}
```

### 2. Common Coupling → Dependency Injection
```java
// SAI: Common Coupling (Global Singleton)
class Config {
    public static String apiUrl = "https://api.example.com";
}
class PaymentService {
    public void pay() {
        String url = Config.apiUrl;  // Phụ thuộc global state
    }
}

// ĐÚNG: Dependency Injection
class Config {
    private final String apiUrl;
    public Config(String apiUrl) { this.apiUrl = apiUrl; }
    public String getApiUrl() { return apiUrl; }
}
class PaymentService {
    private final Config config;
    public PaymentService(Config config) { this.config = config; }  // Injected
    public void pay() { String url = config.getApiUrl(); }
}
```

### 3. Control Coupling → Polymorphism/Strategy
```java
// SAI: Control Coupling (Flag điều khiển)
class ReportGenerator {
    public void generate(ReportType type) {  // type = PDF | HTML | EXCEL
        if (type == PDF) generatePdf();
        else if (type == HTML) generateHtml();
        else generateExcel();
    }
}

// ĐÚNG: Strategy Pattern (Data Coupling)
interface ReportStrategy { void generate(); }
class PdfStrategy implements ReportStrategy { public void generate() { ... } }
class HtmlStrategy implements ReportStrategy { public void generate() { ... } }

class ReportGenerator {
    public void generate(ReportStrategy strategy) {  // Data coupling
        strategy.generate();
    }
}
```

### 4. Stamp Coupling → Data Coupling (Law of Demeter)
```java
// SAI: Stamp Coupling (Truyền cả object lớn)
class ShippingService {
    public void ship(User user) {  // Chỉ cần address, nhưng truyền cả User
        String address = user.getProfile().getAddress().getFullAddress();
    }
}

// ĐÚNG: Data Coupling (Chỉ truyền thứ cần thiết)
class ShippingService {
    public void ship(Address address) {  // Chỉ truyền Address
        String full = address.getFullAddress();
    }
}
```

## Coupling Metrics (Đo lường)

| Metric | Mô tả | Tool |
|---|---|---|
| **CBO (Coupling Between Objects)** | Số class khác mà class này depend on / depend on it | SonarQube, CKJM |
| **RFC (Response For Class)** | Số method có thể được invoke (kể cả inherited) | SonarQube |
| **Fan-in / Fan-out** | Số module gọi đến / module này gọi đến | Structure101, NDepend |
| **Afferent / Efferent Coupling** | Ca / Ce — trong/đi | JDepend, ArchUnit |

## Nguyên tắc Giảm Coupling

| Nguyên tắc | Mô tả |
|---|---|
| **Dependency Inversion** | Depend on abstraction (interface), not concretions |
| **Interface Segregation** | Nhiều interface nhỏ > 1 interface lớn |
| **Law of Demeter** | Chỉ talk to immediate friends (a.b.c() → vi phạm) |
| **Information Hiding** | Hide implementation details, expose stable interface |
| **Single Responsibility** | Class chỉ có 1 lý do để thay đổi |
| **Prefer Composition over Inheritance** | Inheritance = tight coupling (white-box reuse) |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Zero Coupling = tốt.** Không thể zero coupling (module phải interact). Mục tiêu: **loose coupling** (data coupling), không **no coupling**.
- **Interface = Low Coupling.** Interface **phân phối** coupling, không tự động giảm nó. Interface expose quá nhiều method → vẫn tight coupling.
- **DI Container = Low Coupling.** DI container **manage** dependency, không tự động giảm coupling. Cần đúng abstraction.
- **Câu hỏi tự kiểm:** (1) Module này coupling loại nào với module khác? (2) Có thể refactor từ Content/Common/Control → Data/Stamp không? (2) Có vi phạm Law of Demeter không? (4) Coupling metrics có trong ngưỡng cho phép không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Software Design]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Cohesion]]
  - [[Information Hiding]]
  - [[Encapsulation]]
  - [[Coupling vs Cohesion]]
  - Dependency Inversion
  - Interface Segregation
  - Law of Demeter
  - [[Getter-Setter Anti-pattern|Getter/Setter Anti-pattern]]
  - Coupling Metrics

## Liên kết trong vault

- [[Cohesion]]
- [[Information Hiding]]
- [[Encapsulation]]
- Dependency Inversion
- Interface Segregation
- Law of Demeter
- [[Getter-Setter Anti-pattern|Getter/Setter Anti-pattern]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Constantine & Yourdon, *Structured Design* (1979).
- Steve McConnell, *Code Complete* (2004).
- Robert Martin, *Clean Architecture* (2017).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
