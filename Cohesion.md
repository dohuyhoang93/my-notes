---
'@context': null
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222233000'
name: Cohesion
skos:prefLabel: Cohesion
skos:altLabel:
- Cohésion
- Độ gắn kết
- Sự gắn kết
- Module cohesion
skos:definition: 'Độ đo **mức độ liên quan** giữa các thành phần (method, field, class)
  **bên trong** một module/class. **High Cohesion** (gắn kết cao) = mọi thành phần
  cùng phục vụ **một mục đích đơn lẻ** — dễ hiểu, dễ bảo trì, dễ test, dễ reuse. **Low
  Cohesion** (gắn kết thấp) = module làm quá nhiều việc không liên quan — "god class",
  "utility class". 7 loại cohesion (từ thấp đến cao): (1) **Coincidental** — ngẫu
  nhiên, (2) **Logical** — cùng nhóm logic nhưng khác mục đích, (3) **Temporal** —
  cùng lúc thực thi, (4) **Procedural** — cùng quy trình, (5) **Communicational**
  — cùng dữ liệu, (6) **Sequential** — output của này là input của kia, (7) **Functional**
  — một mục đích đơn lẻ (cao nhất). Nguyên tắc: **Maximize cohesion, minimize coupling**.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Software Design]]'
skos.narrower: []
skos.related:
- '[[Coupling]]'
- '[[Information Hiding]]'
- '[[Encapsulation]]'
- '[[Single Responsibility Principle]]'
- '[[Coupling vs Cohesion]]'
- '[[Single Responsibility Principle]]'
- '[[Coupling vs Cohesion]]'
- '[[Module]]'
- '[[Class Design]]'
dateCreated: '2026-12-22T23:30:00+07:00'
dateModified: '2026-12-22T23:30:00+07:00'
inLanguage: vi
keywords:
- cohesion
- coupling
- software-design
- functional-cohesion
- sequential-cohesion
- communicational-cohesion
- procedural-cohesion
- temporal-cohesion
- logical-cohesion
- coincidental-cohesion
- single-responsibility
- god-class
tags:
- cohesion
- coupling
- software-design
- functional-cohesion
- sequential-cohesion
- communicational-cohesion
- procedural-cohesion
- temporal-cohesion
- logical-cohesion
- coincidental-cohesion
- single-responsibility
- god-class
creativeWorkStatus: growing
---

# Cohesion (Độ gắn kết)

## Định nghĩa cốt lõi (Definition)

**Cohesion (Độ gắn kết)** là độ đo **mức độ liên quan** giữa các thành phần (method, field, class) **bên trong** một module/class.

- **High Cohesion (Gắn kết cao):** Mọi thành phần cùng phục vụ **một mục đích đơn lẻ** — dễ hiểu, dễ bảo trì, dễ test, dễ reuse. **Mục tiêu thiết kế tốt**.
- **Low Cohesion (Gắn kết thấp):** Module làm quá nhiều việc không liên quan — "god class", "utility class", "manager class".

> *"Maximize cohesion, minimize coupling."* — Larry Constantine

## 7 Loại Cohesion (Từ Thấp → Cao) — Constantine & Yourdon

| Loại | Mô tả | Ví dụ | Mức độ |
|---|---|---|---|
| **1. Coincidental** | Các phần tử **ngẫu nhiên**, không liên quan | `Utils` class: `formatDate()`, `parseInt()`, `sendEmail()`, `calculateTax()` | **Thấp nhất** ❌ |
| **2. Logical** | Cùng **nhóm logic** nhưng khác mục đích (dùng flag/switch) | `processData(type)` — `type=XML` parse, `type=JSON` serialize, `type=CSV` validate | Thấp ❌ |
| **3. Temporal** | Cùng **lúc thực thi** (init, cleanup, startup) | `init()`: connect DB, load config, start thread, open file | Thấp ❌ |
| **4. Procedural** | Cùng **quy trình** (bước 1, bước 2, bước 3) | `checkout()`: validate → calculateTax → processPayment → sendEmail | Trung bình ⚠️ |
| **5. Communicational** | Cùng **dữ liệu** (input/output chung) | `CustomerService`: `getCustomer()`, `updateCustomer()`, `deleteCustomer()` (cùng `Customer` entity) | Cao ✅ |
| **6. Sequential** | Output của này là **input của kia** (pipeline) | `Parser` → `Validator` → `Transformer` → `Serializer` (data flow) | Cao ✅ |
| **7. Functional** | **Một mục đích đơn lẻ** (single well-defined task) | `Parser.parse()`, `Validator.validate()`, `Math.sqrt()` | **Cao nhất** ✅ |

## Ví dụ & Cách Refactor

### 1. Coincidental → Functional (Utility Class → Focused Modules)
```java
// SAI: Coincidental Cohesion (God Utility Class)
class StringUtils {
    public static String formatDate(Date d) { ... }
    public static int parseInt(String s) { ... }
    public static void sendEmail(String to, String body) { ... }
    public static double calculateTax(double income) { ... }
    public static String encrypt(String data) { ... }
}

// ĐÚNG: Functional Cohesion (Mỗi module 1 trách nhiệm)
class DateFormatter { public static String format(Date d) { ... } }
class NumberParser { public static int parseInt(String s) { ... } }
class EmailService { public void send(String to, String body) { ... } }
class TaxCalculator { public double calculate(double income) { ... } }
class CryptoUtils { public static String encrypt(String data) { ... } }
```

### 2. Logical → Functional (Switch/Flag → Polymorphism)
```java
// SAI: Logical Cohesion (Flag điều khiển)
class DataProcessor {
    public void process(String data, String format) {  // format = "xml" | "json" | "csv"
        if ("xml".equals(format)) parseXml(data);
        else if ("json".equals(format)) parseJson(data);
        else parseCsv(data);
    }
}

// ĐÚNG: Functional Cohesion (Strategy Pattern)
interface Parser { void parse(String data); }
class XmlParser implements Parser { public void parse(String data) { ... } }
class JsonParser implements Parser { public void parse(String data) { ... } }
class CsvParser implements Parser { public void parse(String data) { ... } }

class DataProcessor {
    private final Parser parser;
    public DataProcessor(Parser parser) { this.parser = parser; }
    public void process(String data) { parser.parse(data); }
}
```

### 3. Temporal → Functional (Init/Cleanup → Separate Modules)
```java
// SAI: Temporal Cohesion (Cùng lúc chạy)
class ApplicationInitializer {
    public void init() {
        Database.connect();
        Config.load();
        ThreadPool.start();
        FileLogger.open();
        Metrics.register();
    }
}

// ĐÚNG: Functional Cohesion (Tách riêng)
class DatabaseModule { public void init() { Database.connect(); } }
class ConfigModule { public void init() { Config.load(); } }
class ThreadPoolModule { public void init() { ThreadPool.start(); } }
class LoggingModule { public void init() { FileLogger.open(); } }
class MetricsModule { public void init() { Metrics.register(); } }

// Orchestrator (Sequential Cohesion)
class ApplicationBootstrap {
    private final List<Initializable> modules;
    public void init() { modules.forEach(Initializable::init); }
}
```

### 4. Procedural → Sequential/Communicational
```java
// SAI: Procedural Cohesion (Bước 1, 2, 3... trong 1 method)
class OrderProcessor {
    public void process(Order order) {
        validate(order);
        calculateTax(order);
        processPayment(order);
        sendConfirmation(order);
    }
}

// ĐÚNG: Sequential Cohesion (Pipeline)
class OrderPipeline {
    private final Validator validator;
    private final TaxCalculator taxCalc;
    private final PaymentProcessor payment;
    private final Notifier notifier;
    public Order process(Order order) {
        return notifier.notify(
            payment.pay(
                taxCalc.calculate(
                    validator.validate(order))));
    }
}
```

## Cohesion Metrics (Đo lường)

| Metric | Mô tả | Công thức/Tool |
|---|---|---|
| **LCOM (Lack of Cohesion of Methods)** | Số cặp method không share field / tổng cặp method | LCOM4, LCOM5 (SonarQube, CKJM) |
| **TCC (Tight Class Cohesion)** | % cặp method directly connected via shared field | > 0.5 = tốt |
| **LCC (Loose Class Cohesion)** | % cặp method indirectly connected | > 0.8 = tốt |
| **Number of Methods / Fields** | Quá nhiều method/field → low cohesion risk | < 20 methods, < 10 fields |

## Nguyên tắc Tăng Cohesion

| Nguyên tắc | Mô tả |
|---|---|
| **Single Responsibility Principle (SRP)** | Class chỉ có **1 lý do để thay đổi** |
| **Separation of Concerns** | Tách concerns khác nhau vào module riêng |
| **High Cohesion = Low Coupling** | Functional cohesion → data coupling (tốt nhất) |
| **Tell, Don't Ask** | Object tự xử lý logic của nó, không expose data để outside xử lý |
| **Replace Conditional with Polymorphism** | Logical cohesion → Functional cohesion |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Cohesion = số method ít.** Sai — class 1 method nhưng làm 2 việc không liên quan vẫn low cohesion. Class 20 method nhưng cùng 1 mục đích = high cohesion.
- **Utility class = low cohesion luôn.** Không — `Math` class (sin, cos, sqrt, max, min) = **Functional cohesion** (tất cả là math operations).
- **High Cohesion = Class nhỏ.** Class nhỏ có thể low cohesion (làm 2 việc không liên quan). Class lớn có thể high cohesion (nhiều method cùng serve 1 domain).
- **Câu hỏi tự kiểm:** (1) Class này có bao nhiêu "lý do để thay đổi"? (2) Method này có dùng chung field với method khác không? (3) Có thể tách thành class/module nhỏ hơn cùng trách nhiệm không? (4) Cohesion type nào: Functional/Sequential/Communicational/Procedural/Temporal/Logical/Coincidental?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Software Design]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Coupling]]
  - [[Information Hiding]]
  - [[Encapsulation]]
  - [[Single Responsibility Principle]]
  - [[Coupling vs Cohesion]]
  - [[Module]]
  - [[Class Design]]

## Liên kết trong vault

- [[Coupling]]
- [[Information Hiding]]
- [[Encapsulation]]
- [[Single Responsibility Principle]]
- [[Coupling vs Cohesion]]
- [[Module]]
- [[Class Design]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Constantine & Yourdon, *Structured Design* (1979).
- Steve McConnell, *Code Complete* (2004).
- Robert Martin, *Clean Code* (2008) — SRP.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
