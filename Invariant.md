---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222231000'
name: Invariant
skos:prefLabel: Invariant
skos:altLabel:
- Bất biến
- Loop invariant
- Class invariant
- Data invariant
- Contract
skos:definition: 'Điều kiện **luôn đúng** tại các điểm cụ thể trong vòng đời chương
  trình/đối tượng. 3 loại chính: (1) **Class Invariant** — điều kiện đúng trước và
  sau mọi public method call (constructor thiết lập, destructor bảo toàn); (2) **Loop
  Invariant** — điều kiện đúng trước, giữa, sau mỗi vòng lặp (dùng để chứng minh đúng
  đắn thuật toán); (3) **Data Invariant** — ràng buộc trên dữ liệu (ví dụ: balance
  ≥ 0, size ≤ capacity, sorted order). Invariant là trái tim của **Design by Contract**
  (Meyer) và **Information Hiding** — method có **precondition** (yêu cầu đầu vào),
  **postcondition** (cam kết đầu ra), invariant được bảo toàn qua mọi transition.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Software Design]]'
- '[[Information Hiding]]'
- '[[Design by Contract]]'
skos.narrower: []
skos.related:
- '[[Information Hiding]]'
- '[[Design by Contract]]'
- '[[Precondition]]'
- '[[Postcondition]]'
- '[[Encapsulation]]'
- '[[Coupling]]'
- '[[Cohesion]]'
- '[[Assertion]]'
- '[[Loop Invariant]]'
- '[[Class Invariant]]'
- '[[Type Invariant]]'
- '[[Runtime Assertion]]'
dateCreated: '2026-12-22T23:10:00+07:00'
dateModified: '2026-12-22T23:10:00+07:00'
inLanguage: vi
keywords:
- invariant
- class-invariant
- loop-invariant
- data-invariant
- contract
- precondition
- postcondition
- design-by-contract
- encapsulation
- assertion
- rust
- eiffel
tags:
- invariant
- class-invariant
- loop-invariant
- data-invariant
- contract
- precondition
- postcondition
- design-by-contract
- encapsulation
- assertion
- rust
- eiffel
creativeWorkStatus: growing
---



# Invariant (Bất biến)

## Định nghĩa cốt lõi (Definition)

**Invariant (Bất biến)** là điều kiện **luôn đúng** tại các điểm cụ thể trong vòng đời chương trình/đối tượng. Là cơ sở của **Design by Contract** (Bertrand Meyer) và trung tâm của **Information Hiding** — method bảo vệ invariant thông qua **precondition** (yêu cầu đầu vào) và **postcondition** (cam kết đầu ra).

> *"An invariant is a condition that can be relied upon to be true during execution of a program, or during some portion of it."*

## 3 Loại Invariant Chính

### 1. Class Invariant (Bất biến lớp/đối tượng)
Điều kiện đúng **trước và sau mọi public method call** (constructor thiết lập, destructor bảo toàn).

```cpp
class BankAccount {
private:
    double balance = 0;
    // CLASS INVARIANT: balance >= 0
public:
    BankAccount(double initial) {
        if (initial < 0) throw InvalidAmount();
        balance = initial;  // Thiết lập invariant
    }
    void deposit(double amount) {
        // PRECONDITION: amount > 0
        if (amount <= 0) throw InvalidAmount();
        balance += amount;
        // POSTCONDITION: balance increased by amount
        // INVARIANT: balance >= 0 (vẫn đúng)
    }
    void withdraw(double amount) {
        // PRECONDITION: amount > 0 && amount <= balance
        if (amount <= 0 || amount > balance) throw InsufficientFunds();
        balance -= amount;
        // POSTCONDITION: balance decreased by amount
        // INVARIANT: balance >= 0 (vẫn đúng)
    }
    ~BankAccount() { /* Invariant vẫn đúng khi hủy */ }
};
```
- **Constructor:** Thiết lập invariant (initialize).
- **Public method:** Giữ invariant (pre/post condition).
- **Destructor:** Invariant vẫn đúng khi hủy (cleanup).

### 2. Loop Invariant (Bất biến vòng lặp)
Điều kiện đúng **trước, giữa, sau mỗi iteration** — dùng để chứng minh đúng đắn thuật toán.

```cpp
// Binary Search: Loop Invariant
// Invariant: target ∈ array[left..right] (nếu target tồn tại)
int binarySearch(const vector<int>& arr, int target) {
    int left = 0, right = arr.size() - 1;
    // Invariant trước loop: target ∈ arr[0..n-1]
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] == target) return mid;
        else if (arr[mid] < target) left = mid + 1;
        else right = mid - 1;
        // Invariant sau mỗi iteration: target ∈ arr[left..right]
    }
    return -1;  // Invariant: target ∉ arr[left..right] (vì left > right)
}
```
- **Khởi tạo:** Invariant đúng trước lần lặp đầu.
- **Bảo toàn:** Mỗi iteration giữ invariant.
- **Kết thúc:** Invariant + điều kiện dừng → postcondition (đúng đắn).

### 3. Data Invariant (Bất biến dữ liệu)
Ràng buộc trên cấu trúc dữ liệu — được enforce bởi type system hoặc runtime check.

```rust
// Rust: Type-level invariant (compile-time guarantee)
struct NonEmptyVec<T> {
    head: T,
    tail: Vec<T>,
    // INVARIANT: length >= 1 (guaranteed by type structure)
}

// C++: Runtime invariant (assert)
class SortedVector {
    std::vector<int> data;
    // INVARIANT: data is sorted ascending
public:
    void insert(int x) {
        auto it = std::lower_bound(data.begin(), data.end(), x);
        data.insert(it, x);  // Maintain sorted invariant
    }
    // Debug: assert(std::is_sorted(data.begin(), data.end()));
};
```

## Invariant & Design by Contract (Meyer)

```
METHOD CONTRACT:
  PRECONDITION:  What caller must ensure before call
  POSTCONDITION: What method guarantees after call (if precondition met)
  INVARIANT:     What remains true before/after every public call

  CALLER ensures PRECONDITION
  METHOD ensures POSTCONDITION + preserves INVARIANT
```

```eiffel
-- Eiffel: Native Design by Contract
class BANK_ACCOUNT
feature
    balance: REAL
        -- INVARIANT: balance >= 0
    deposit (amount: REAL)
        require
            positive_amount: amount > 0
        do
            balance := balance + amount
        ensure
            balance_increased: balance = old balance + amount
        end

    withdraw (amount: REAL)
        require
            positive_amount: amount > 0
            sufficient_funds: amount <= balance
        do
            balance := balance - amount
        ensure
            balance_decreased: balance = old balance - amount
        end

invariant
    non_negative_balance: balance >= 0
end
```

## Invariant & Type System (Static Guarantee)

```rust
// Rust: Invariant encoded in type system (compile-time)
struct NonZeroU32(u32);  // INVARIANT: value != 0
impl NonZeroU32 {
    pub const fn new(x: u32) -> Option<Self> {
        if x != 0 { Some(Self(x)) } else { None }
    }
    pub const fn get(self) -> u32 { self.0 }
}

// Usage: Compile-time guarantee invariant holds
fn divide(numerator: u32, denominator: NonZeroU32) -> u32 {
    numerator / denominator.get()  // No zero-check needed!
}

// C++: Contract (C++20 [[assert]]) + static analysis
void withdraw(double amount) [[pre: amount > 0 && amount <= balance]]
                              [[post: balance == old(balance) - amount]]
                              [[assert: balance >= 0]];
```

## Invariant & Testing / Verification

| Kỹ thuật | Mức độ bảo vệ |
|---|---|
| **Runtime Assert** | `assert(invariant)` — debug build, crash nếu vi phạm |
| **Contract Library** | `contracts.h` (C++20), `icontract` (Python), `icontract` (Rust) |
| **Static Analysis** | Frama-C, CBMC, KLEE, VeriFast — chứng minh invariant |
| **Model Checking** | TLA+, Alloy, SPIN — exhaustive state exploration |
| **Theorem Proving** | Coq, Isabelle, Lean — mathematical proof |
| **Type System** | Rust ownership, Linear types, Dependent types — compile-time |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Invariant = assertion。** Assertion là **công cụ check** invariant. Invariant là **thuộc tính logic** của hệ thống.
- **Chỉ check invariant trong debug.** Production build bỏ assert → invariant không được check. Cần **fail-fast** hoặc **contract library** cho production.
- **Public field = invariant không thể enforce.** Đúng — public field = client tự set giá trị bất kỳ → invariant không thể bảo vệ. **Encapsulation + method** mới enforce được.
- **Loop invariant khó tìm.** Quy tắc: Invariant = **weakened postcondition** (yếu hơn postcondition, đủ mạnh để chứng minh đúng khi loop kết thúc).
- **Câu hỏi tự kiểm:** (1) Class này có invariant nào không? (2) Precondition của method có bảo vệ invariant không? (3) Postcondition có tái thiết lập invariant không? (4) Có runtime check (assert/contract) cho invariant không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Software Design]], [[Information Hiding]], [[Design by Contract]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Information Hiding]]
  - [[Design by Contract]]
  - [[Precondition]]
  - [[Postcondition]]
  - [[Encapsulation]]
  - [[Coupling]]
  - [[Cohesion]]
  - [[Assertion]]
  - [[Loop Invariant]]
  - [[Class Invariant]]
  - [[Type Invariant]]
  - [[Runtime Assertion]]

## Liên kết trong vault

- [[Information Hiding]]
- [[Design by Contract]]
- [[Precondition]]
- [[Postcondition]]
- [[Encapsulation]]
- [[Coupling]]
- [[Cohesion]]
- [[Assertion]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Bertrand Meyer, *Object-Oriented Software Construction* (1988) — Design by Contract.
- David Parnas, *On the Criteria To Be Used in Decomposing Systems into Modules* (1972).
- Rust Reference: Type invariants, NonZero types.
- Eiffel Language Specification: Design by Contract.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
