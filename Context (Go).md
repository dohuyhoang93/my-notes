---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222205000'
name: Context (Go)
skos:prefLabel: Context (Go)
skos:altLabel:
- Go context
- context.Context
- Context package
skos:definition: 'Package chuẩn `context` trong Go cung cấp **cancellation signal**,
  **deadline/timeout**, và **request-scoped values** truyền qua call chain và API
  boundary. Interface `context.Context` có 4 method: `Deadline()`, `Done()`, `Err()`,
  `Value(key)`. Tạo bằng: `context.Background()`, `context.TODO()`, `WithCancel`,
  `WithTimeout`, `WithDeadline`, `WithValue`. Là backbone của **structured concurrency**
  trong Go: cancellation lan theo cây (parent cancel → child cancel).'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Concurrency]]'
- '[[Goroutine]]'
skos:narrower: []
skos:related:
- '[[Concurrency]]'
- '[[Goroutine]]'
- '[[Select Statement]]'
- '[[Cancellation]]'
- '[[Timeout]]'
- '[[Deadline]]'
- '[[Structured Concurrency]]'
- '[[Go Runtime]]'
- '[[HTTP Server]]'
- '[[gRPC]]'
dateCreated: '2026-12-22T20:50:00+07:00'
dateModified: '2026-12-23T15:10:00+07:00'
inLanguage: vi
keywords:
- go-context
- context-package
- cancellation
- deadline
- timeout
- structured-concurrency
- context-value
- goroutine
tags:
- go-context
- context-package
- cancellation
- deadline
- timeout
- structured-concurrency
- context-value
- goroutine
creativeWorkStatus: growing
---



# Context (Go)

## Định nghĩa cốt lõi (Definition)

**Context (Go)** — Package chuẩn `context` cung cấp **cancellation signal**, **deadline/timeout**, và **request-scoped values** truyền qua call chain và API boundary.

Interface `context.Context`:
```go
type Context interface {
    Deadline() (deadline time.Time, ok bool)  // Thời điểm hết hạn
    Done() <-chan struct{}                    // Channel closed khi cancel/timeout
    Err() error                               // Nguyên nhân cancel (context.Canceled, context.DeadlineExceeded)
    Value(key any) any                        // Request-scoped value (trace-id, user-id, auth)
}
```

## Trực giác & ẩn dụ

**Thẻ lệnh hủy (Cancellation token) + Hạn chót (Deadline) + Sổ ghi chú (Values):**
- **Cancellation:** Sếp ra lệnh "Dừng tất cả" → mọi nhân viên con dừng việc.
- **Deadline:** "Hoàn thành trước 5h" → tự động dừng khi hết giờ.
- **Values:** "Mã đơn hàng #12345" đính kèm cho mọi nhân viên xử lý đơn đó.

## Giải trừu tượng: 4 hàm tạo chính

### 1. Root Context
```go
context.Background()  // Root context, never canceled, no deadline, no values
context.TODO()        // Placeholder khi chưa biết dùng context nào
```
- Dùng cho `main`, `init`, test, root của context tree.

### 2. Cancellation (`WithCancel`)
```go
ctx, cancel := context.WithCancel(context.Background())
defer cancel()  // Luôn defer cancel để tránh leak

go func() {
    select {
    case <-ctx.Done():  // Channel closed khi cancel()
        return
    case result := <-doWork():
        // process
    }
}()
// Khi cần dừng: cancel()
```
- **Tree-structured:** Parent cancel → tất cả child context `Done()` closed.

### 3. Timeout/Deadline (`WithTimeout`, `WithDeadline`)
```go
// Timeout: relative duration
ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
defer cancel()

// Deadline: absolute time
deadline := time.Now().Add(5 * time.Second)
ctx, cancel := context.WithDeadline(context.Background(), deadline)
defer cancel()
```
- **Auto-cancel:** Khi hết thời gian → `Done()` closed, `Err()` = `context.DeadlineExceeded`.

### 4. Values (`WithValue`)
```go
type ctxKey string
const traceIDKey = ctxKey("trace-id")

ctx = context.WithValue(context.Background(), traceIDKey, "abc-123")
// Truy xuất
if traceID, ok := ctx.Value(traceIDKey).(string); ok {
    log.Printf("trace: %s", traceID)
}
```
- **Key type:** Dùng `struct{}` hoặc custom type tránh collision.
- **Chỉ cho request-scoped data** (trace-id, user-id, auth token, locale) — **KHÔNG** cho optional parameters, config, database connection.

## Structured Concurrency: Cancellation Tree

```
main (Background)
  └── HTTP Handler (WithTimeout 5s)
        ├── DB Query (WithCancel)
        │     └── Retry Loop (child of DB Query)
        ├── Cache Lookup (WithTimeout 100ms)
        └── External API Call (WithTimeout 2s)
              └── Retry with Backoff (child)
```
- **Parent cancel → Child cancel** (automatic via `Done()` channel).
- **Child cancel ⇏ Parent cancel** (isolation).
- **Leak prevention:** Luôn `defer cancel()` ngay sau tạo context có cancel.

## Select Pattern với Context

```go
func doWork(ctx context.Context) error {
    for {
        select {
        case <-ctx.Done():
            return ctx.Err()  // context.Canceled hoặc context.DeadlineExceeded
        case result := <-doStep():
            // process result
        case <-time.After(100 * time.Millisecond):
            // periodic check
        }
    }
}

// HTTP Server: context từ request
func handler(w http.ResponseWriter, r *http.Request) {
    ctx := r.Context()  // Context có timeout từ Server.ReadTimeout/WriteTimeout
    result := doWork(ctx)
    // ...
}
```

## Integration: HTTP, gRPC, Database

| Framework | Context Source | Propagation |
|---|---|---|
| `net/http` | `r.Context()` (timeout từ `Server.ReadTimeout`) | Tự động cho `http.Client.Do(req.WithContext(ctx))` |
| `database/sql` | `db.QueryContext(ctx, ...)` | Cancel query khi context cancel |
| `gRPC` | `grpc.Context` (metadata, deadline) | Tự động propagate qua interceptor |
| `net/http` client | `req.WithContext(ctx)` | Cancel request khi context cancel |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Context.Value cho mọi thứ.** Sai — chỉ cho **request-scoped metadata** (trace-id, auth, locale). Không cho config, DB connection, logger, optional params.
- **Quên `defer cancel()`.** Context có cancel (`WithCancel`, `WithTimeout`, `WithDeadline`) **phải** `defer cancel()` — không thì leak goroutine/context.
- **Truyền `context.Background()` xuống library.** Mất cancellation/timeout propagation. Luôn truyền context từ caller.
- **Dùng context cho optional parameter.** `ctx.Value("config")` — anti-pattern. Dùng explicit parameter hoặc functional options.
- **Câu hỏi tự kiểm:** (1) Mọi goroutine có check `ctx.Done()` không? (2) Có `defer cancel()` cho mọi context con không? (3) Context.Value chỉ dùng cho metadata không? (4) HTTP handler có dùng `r.Context()` không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Concurrency]], [[Goroutine]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Concurrency]]
  - [[Goroutine]]
  - [[Select Statement]]
  - [[Cancellation]]
  - [[Timeout]]
  - [[Deadline]]
  - [[Structured Concurrency]]
  - [[Go Runtime]]
  - [[HTTP Server]]
  - [[gRPC]]

## Liên kết trong vault

- [[Concurrency]]
- [[Goroutine]]
- [[Select Statement]]
- [[Cancellation]]
- [[Timeout]]
- [[Deadline]]
- [[Structured Concurrency]]
- [[Go Runtime]]
- [[HTTP Server]]
- [[gRPC]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Go Blog: *Go Concurrency Patterns: Context* (Sameer Ajmani).
- Go Documentation: `context` package.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
