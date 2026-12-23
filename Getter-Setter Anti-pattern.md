---
'@context': null
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222234000'
name: Getter/Setter Anti-pattern
skos:prefLabel: Getter/Setter Anti-pattern
skos:altLabel:
- Anemic Domain Model
- Getter/Setter Abuse
- Property Bag
- Chống pattern Getter/Setter
skos:definition: 'Anti-pattern phổ biến: class chỉ chứa **private field + public getter/setter**
  cho mọi field — về bản chất là **public field với cú pháp khác**. Vi phạm **Information
  Hiding** và **Encapsulation**: client biết representation (type, tên field, cấu
  trúc), coupling chặt chẽ, invariant không thể enforce. Ngược với **"Tell, Don''t
  Ask"**: object nên tự xử lý logic của mình, không expose data để outside xử lý.
  Dẫn đến **Anemic Domain Model** — logic business rải rác ở service layer, domain
  object chỉ là data container.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Software Design]]'
- '[[Information Hiding]]'
- '[[Encapsulation]]'
skos.narrower: []
skos.related:
- '[[Information Hiding]]'
- '[[Encapsulation]]'
- '[[Anemic Domain Model]]'
- '[[Tell Don''t Ask]]'
- '[[Invariant]]'
- '[[Coupling]]'
- '[[Cohesion]]'
- '[[Domain-Driven Design]]'
- '[[Rich Domain Model]]'
- '[[Value Object]]'
- '[[Entity]]'
dateCreated: '2026-12-22T23:40:00+07:00'
dateModified: '2026-12-22T23:40:00+07:00'
inLanguage: vi
keywords:
- getter-setter
- anti-pattern
- anemic-domain-model
- tell-dont-ask
- information-hiding
- encapsulation
- invariant
- domain-driven-design
- rich-domain-model
- value-object
- entity
tags:
- getter-setter
- anti-pattern
- anemic-domain-model
- tell-dont-ask
- information-hiding
- encapsulation
- invariant
- domain-driven-design
- rich-domain-model
- value-object
- entity
creativeWorkStatus: growing
---

# Getter/Setter Anti-pattern

## Định nghĩa cốt lõi (Definition)

**Getter/Setter Anti-pattern** (Chống pattern Getter/Setter) là việc class chỉ chứa **private field + public getter/setter cho mọi field** — về bản chất là **public field với cú pháp khác**.

> *"Getters and setters are evil. They violate encapsulation, they violate information hiding, they violate the principle of least knowledge."* — Allen Holub

Vi phạm:
- **Information Hiding:** Client biết representation (type, tên field, cấu trúc).
- **Encapsulation:** Client tự quyết định logic business dựa trên data → logic rải rác.
- **Invariant:** Không thể enforce (client set giá trị bất kỳ).
- **Tell, Don't Ask:** Object bị "hỏi" data thay vì được "bảo" làm việc.

## Trực giác & ẩn dụ

**Người bệnh tự chẩn đoán (Getter/Setter) vs Bác sĩ chẩn đoán (Behavior):**
- **Getter/Setter:** Bệnh nhân đưa sổ bệnh án (getter) cho bác sĩ, bác sĩ đọc → tự quyết định thuốc → ghi đơn (setter). Bệnh nhân không hiểu y khoa → invariant vi phạm (uống thuốc sai).
- **Behavior:** Bệnh nhân nói triệu chứng → bác sĩ khám (method) → bác sĩ quyết định → bệnh nhân uống thuốc. Bệnh nhân không cần biết thuốc gì.

## So sánh: Anemic vs Rich Domain Model

| Tiêu chí | Anemic (Getter/Setter) | Rich Domain Model |
|---|---|---|
| **Class** | Data container (field + getter/setter) | Behavior + Data |
| **Logic** | Rải rác ở Service/Manager | Tập trung trong Entity/Value Object |
| **Invariant** | Không enforce (client tự set) | Enforce trong method |
| **Coupling** | High (client biết representation) | Low (client chỉ biết behavior) |
| **Test** | Khó (cần mock service) | Dễ (test entity trực tiếp) |
| **Refactor** | Khó (logic rải rác) | Dễ (logic tập trung) |

## Ví dụ & Refactor

### 1. Anemic Account (Getter/Setter)
```java
// SAI: Anemic Domain Model
class BankAccount {
    private String id;
    private double balance;
    private String currency;

    public String getId() { return id; }
    public void setId(String id) { this.id = id; }
    public double getBalance() { return balance; }
    public void setBalance(double balance) { this.balance = balance; }
    public String getCurrency() { return currency; }
    public void setCurrency(String currency) { this.currency = currency; }
}

// Service layer chứa TẤT CẢ logic
class AccountService {
    public void deposit(Account account, double amount) {
        account.setBalance(account.getBalance() + amount);  // Logic ở service
    }
    public void withdraw(Account account, double amount) {
        if (account.getBalance() >= amount) {
            account.setBalance(account.getBalance() - amount);
        }
    }
    public void transfer(Account from, Account to, double amount) {
        withdraw(from, amount);
        deposit(to, amount);
    }
}

// Client code: biết representation, tự quyết định logic
account.setBalance(account.getBalance() + 100);  // Bypass validation!
account.setBalance(-1000);  // Invariant vi phạm!
```

### 2. Rich Domain Model (Behavior-Centric)
```java
// ĐÚNG: Rich Domain Model
class BankAccount {
    private final AccountId id;
    private Money balance;
    private Currency currency;

    // Constructor: enforce invariant
    public BankAccount(AccountId id, Money initialBalance, Currency currency) {
        if (initialBalance.isNegative()) throw new IllegalArgumentException("Initial balance cannot be negative");
        this.id = id;
        this.balance = initialBalance;
        this.currency = currency;
    }

    // Behavior: deposit
    public void deposit(Money amount) {
        if (amount.isZeroOrNegative()) throw new IllegalArgumentException("Deposit amount must be positive");
        if (!amount.sameCurrencyAs(this.currency)) throw new IllegalArgumentException("Currency mismatch");
        this.balance = this.balance.add(amount);
    }

    // Behavior: withdraw
    public void withdraw(Money amount) {
        if (amount.isZeroOrNegative()) throw new IllegalArgumentException("Withdrawal amount must be positive");
        if (!amount.sameCurrencyAs(this.currency)) throw new IllegalArgumentException("Currency mismatch");
        if (this.balance.isLessThan(amount)) throw new InsufficientFundsException();
        this.balance = this.balance.subtract(amount);
    }

    // Behavior: transfer (tell, don't ask)
    public void transferTo(BankAccount target, Money amount) {
        this.withdraw(amount);
        target.deposit(amount);
    }

    // Read-only access (nếu cần)
    public Money getBalance() { return balance; }  // Read-only, no setter
    public AccountId getId() { return id; }
}

// Client code: tell, don't ask
account.deposit(Money.of(100, "USD"));
account.withdraw(Money.of(50, "USD"));
account.transferTo(otherAccount, Money.of(25, "USD"));

// Invariant TỰ ĐỘNG được enforce: balance >= 0, currency match, positive amount
```

## Tell, Don't Ask (Nói, đừng hỏi)

```java
// SAI: Ask (Getter) → Decision outside
if (account.getBalance() >= amount) {
    account.setBalance(account.getBalance() - amount);
}

// ĐÚNG: Tell (Method) → Object tự quyết định
account.withdraw(amount);  // Object tự check invariant, throw exception nếu fail

// SAI: Ask → Compute outside
double total = 0;
for (Item item : order.getItems()) {  // Expose internal collection
    total += item.getPrice() * item.getQuantity();
}
order.setTotal(total);

// ĐÚNG: Tell
order.calculateTotal();  // Order tự tính, tự enforce invariant (total >= 0)
```

## Value Object vs Entity (DDD)

```java
// Value Object: Immutable, no identity, no getter/setter needed
final class Money {
    private final BigDecimal amount;
    private final Currency currency;

    public Money(BigDecimal amount, Currency currency) {
        if (amount == null || amount.signum() < 0) throw new IllegalArgumentException();
        this.amount = amount;
        this.currency = currency;
    }

    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) throw new IllegalArgumentException();
        return new Money(this.amount.add(other.amount), this.currency);
    }

    // NO setter, only behavior
    public boolean isGreaterThan(Money other) { ... }
    public boolean isZeroOrNegative() { ... }
}

// Entity: Has identity, mutable state (but controlled)
class Order {
    private final OrderId id;
    private final List<OrderItem> items = new ArrayList<>();
    private OrderStatus status = OrderStatus.PENDING;

    public void addItem(Product product, int quantity) {
        if (status != OrderStatus.PENDING) throw new IllegalStateException();
        items.add(new OrderItem(product, quantity));
    }

    public void confirm() {
        if (items.isEmpty()) throw new IllegalStateException();
        this.status = OrderStatus.CONFIRMED;
    }

    // NO getter for items (expose immutable view if needed)
    public List<OrderItem> getItems() { return Collections.unmodifiableList(items); }
}
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Getter/Setter = Encapsulation.** Sai — getter/setter cho mọi field = **vi phạm encapsulation**. Encapsulation = **che giấu representation**, expose **behavior**.
- **Immutable = không cần getter.** Value object immutable vẫn có getter (read-only access), nhưng **không có setter**.
- **ORM/Hibernate cần getter/setter.** Hibernate hỗ trợ field access (`@Access(AccessType.FIELD)`) — không cần getter/setter public.
- **Builder pattern = setter.** Builder = **construction pattern**, object sau khi build là immutable/rich.
- **Câu hỏi tự kiểm:** (1) Class này có getter/setter cho mọi field không? (2) Logic business có tập trung ở service thay vì entity không? (3) Invariant có được enforce bởi method không? (4) Có áp dụng "Tell, Don't Ask" không? (5) Domain object có anemic không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Software Design]], [[Information Hiding]], [[Encapsulation]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Information Hiding]]
  - [[Encapsulation]]
  - [[Anemic Domain Model]]
  - [[Tell Don't Ask]]
  - [[Invariant]]
  - [[Coupling]]
  - [[Cohesion]]
  - [[Domain-Driven Design]]
  - [[Rich Domain Model]]
  - [[Value Object]]
  - [[Entity]]

## Liên kết trong vault

- [[Information Hiding]]
- [[Encapsulation]]
- [[Anemic Domain Model]]
- [[Tell Don't Ask]]
- [[Invariant]]
- [[Coupling]]
- [[Cohesion]]
- [[Domain-Driven Design]]
- [[Rich Domain Model]]
- [[Value Object]]
- [[Entity]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Martin Fowler, *Anemic Domain Model* (2003).
- Martin Fowler, *TellDontAsk* (2006).
- Eric Evans, *Domain-Driven Design* (2003).
- Allen Holub, *Why getter and setter methods are evil* (2003).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
