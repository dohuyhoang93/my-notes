---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222222000'
name: Hot Reload
skos:prefLabel: Hot Reload
skos:altLabel:
- Hot Module Replacement
- HMR
- Fast Refresh
- Live Reload
- Hot code reload
skos:definition: 'Khả năng **cập nhật code/module khi ứng dụng đang chạy** mà **không
  mất state** (UI state, variable, session). Khác với **Hot Restart** (reset state)
  và **Full Restart** (khởi động lại process). Triển khai: **Webpack HMR** (React/Vue/Svelte),
  **Flutter Hot Reload**, **Erlang/Elixir code_change**, **Smalltalk image save**,
  **JVM (JRebel, HotswapAgent, DCEVM)**, **Go (Air, Gin)**, **Rust (cargo-watch +
  dynamic library)**, **Python (importlib.reload)**. Mục tiêu: **Developer velocity**
  — feedback loop < 1s.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Live Programming]]'
- '[[Developer Experience]]'
skos.narrower: []
skos.related:
- '[[Live Programming]]'
- '[[Hot Code Swap]]'
- '[[Fast Refresh]]'
- '[[Webpack HMR]]'
- '[[Flutter Hot Reload]]'
- '[[JRebel]]'
- '[[HotswapAgent]]'
- '[[DCEVM]]'
- '[[Erlang Hot Upgrade]]'
- '[[Smalltalk Live Image]]'
- '[[Developer Velocity]]'
dateCreated: '2026-12-22T22:20:00+07:00'
dateModified: '2026-12-22T22:20:00+07:00'
inLanguage: vi
keywords:
- hot-reload
- hot-module-replacement
- hmr
- fast-refresh
- live-reload
- developer-velocity
- webpack
- flutter
- jrebel
- erlang
- smalltalk
tags:
- hot-reload
- hot-module-replacement
- hmr
- fast-refresh
- live-reload
- developer-velocity
- webpack
- flutter
- jrebel
- erlang
- smalltalk
creativeWorkStatus: growing
---



# Hot Reload

## Định nghĩa cốt lõi (Definition)

**Hot Reload** (Hot Module Replacement / HMR) là khả năng **cập nhật code/module khi ứng dụng đang chạy** mà **không mất state** (UI state, biến, session, kết nối).

| Loại | Mô tả | State |
|---|---|---|
| **Hot Reload / HMR** | Cập nhật module thay đổi, giữ state | ✅ Giữ |
| **Hot Restart** | Restart app/framework, reset state | ❌ Mất |
| **Full Restart** | Khởi động lại process hoàn toàn | ❌ Mất |

Mục tiêu: **Developer Velocity** — feedback loop **< 1 giây** từ sửa code → thấy kết quả.

## Trực giác & ẩn dụ

**Sửa áo khi đang mặc:** Thay tay áo, cài cúc áo mới **ngay trên người** — không cần cởi áo ra (restart), không bị rơi ví/điện thoại trong túi (state).

## Giải trừu tượng: 4 Triển khai phổ biến

### 1. Web Frontend: Webpack HMR / Vite HMR
```javascript
// Webpack HMR: Module accept API
if (module.hot) {
  module.hot.accept('./Counter', () => {
    // Re-render với component mới, giữ React state
    render(<App />, root);
  });
}

// Vite: Native ESM HMR (nhanh hơn Webpack)
// Automatic cho Vue SFC, React Fast Refresh, Svelte HMR
```

**React Fast Refresh:** Cập nhật component function, giữ component state (useState, useRef), remount chỉ component thay đổi.

### 2. Flutter: Hot Reload (JIT + Kernel)
```dart
// Flutter: Hot Reload trong ~1s
// 1. Dart compiler compile incremental (kernel binary diff)
// 2. VM reload isolate, patch class/method
// 3. Framework rebuild widget tree (giữ State object)

// Hot Restart: Reset toàn bộ state (Shift+R)
// Full Restart: Restart engine (Ctrl+F5)
```

### 3. Erlang/Elixir: Hot Code Upgrade (OTP)
```elixir
# Elixir: Hot upgrade qua release_handler
# 1. Code change + compile .beam mới
# 2. .appup script: {:add_module, NewModule}, {:update_module, MyServer, :advanced}
# 3. release_handler:install_release("1.0.1")

# GenServer callback bắt buộc:
def code_change(_old_vsn, state, _extra) do
  {:ok, migrate_state(state)}
end
```
- **Zero-downtime:** Process tiếp tục chạy, mailbox không flush.
- **State migration:** `code_change/3` migrate state format.

### 4. JVM: JRebel / HotswapAgent / DCEVM
```java
// Standard JVM HotSwap (JDK 1.4+): Chỉ method body
// JRebel / HotswapAgent / DCEVM: Full hot reload
// - Thêm/bớt field, method, annotation
// - Đổi class hierarchy
// - Reload Spring context, Hibernate mapping, config
// - Plugin IDE: IntelliJ, Eclipse, VS Code

// -javaagent:jrebel.jar -noverify
```

### 5. Go / Rust / Python
```go
// Go: Air / Gin (file watcher + rebuild + restart)
// Không true hot reload (process restart) — nhưng nhanh (~ms)
```

```rust
// Rust: cargo-watch + dynamic library (dlopen)
// True hot reload: compile .so, dlopen, swap function pointer
// Complex: cần ABI stable, state management manual
```

```python
# Python: importlib.reload(module)
# Chỉ reload module, không update existing object/class instance
# IPython/Jupyter: %autoreload 2 (auto reload trước mỗi execution)
```

## So sánh: Hot Reload Capabilities

| Platform | Granularity | State Preservation | Production Use |
|---|---|---|---|
| **Webpack HMR / Vite** | Module/Component | ✅ React/Vue/Svelte state | Dev only |
| **Flutter** | Class/Method | ✅ Widget state (State object) | Dev only |
| **Erlang/Elixir** | Module/Function | ✅ Process state (mailbox, heap) | ✅ Production (WhatsApp, RabbitMQ) |
| **Smalltalk** | Method | ✅ Full image (all objects) | Dev/Production |
| **JVM (JRebel)** | Class/Field/Method | ✅ Spring/Hibernate state | ✅ Production (Enterprise) |
| **JVM (Standard)** | Method body only | ❌ Limited | ❌ |
| **Go/Rust/Python** | Module/File | ❌/Limited | Dev only |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Hot Reload = Hot Restart.** Sai — Hot Reload **giữ state**, Hot Restart **reset state**. Flutter: `r` = Hot Reload, `R` = Hot Restart.
- **Hot Reload hoạt động cho mọi thay đổi.** Sai — Structural change (thêm field, đổi class hierarchy, đổi signature) thường cần restart. Erlang: không đổi record definition, macro. Flutter: không đổi `main.dart` entry point.
- **Hot Reload = Deploy production.** Dev only (trừ Erlang/Elixir/Smalltalk/JRebel). Production deploy cần blue-green/canary/rolling.
- **State tự động migrate.** Erlang: developer viết `code_change/3`. Flutter: State object giữ nguyên, widget rebuild. React: useState giữ nguyên. Cần test migration path.
- **Câu hỏi tự kiểm:** (1) Thay đổi này có cần restart không? (2) State có migrate đúng không? (3) Có test hot reload path trong CI không? (4) Có fallback plan nếu hot reload fail không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Live Programming]], [[Developer Experience]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Live Programming]]
  - [[Hot Code Swap]]
  - [[Fast Refresh]]
  - [[Webpack HMR]]
  - [[Flutter Hot Reload]]
  - [[JRebel]]
  - [[HotswapAgent]]
  - [[DCEVM]]
  - [[Erlang Hot Upgrade]]
  - [[Smalltalk Live Image]]
  - [[Developer Velocity]]

## Liên kết trong vault

- [[Live Programming]]
- [[Hot Code Swap]]
- [[Fast Refresh]]
- [[Webpack HMR]]
- [[Flutter Hot Reload]]
- [[JRebel]]
- [[HotswapAgent]]
- [[DCEVM]]
- [[Erlang Hot Upgrade]]
- [[Smalltalk Live Image]]
- [[Developer Velocity]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Webpack Documentation: Hot Module Replacement.
- Flutter Documentation: Hot Reload.
- Erlang/OTP Documentation: Release Handling.
- JRebel Documentation.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
