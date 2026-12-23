---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222211000'
name: Hot Code Swap
skos:prefLabel: Hot Code Swap
skos:altLabel:
- Hot code upgrade
- Hot reload
- Live upgrade
- Zero-downtime deployment
skos:definition: 'Khả năng **thay thế code đang chạy bằng version mới mà không restart
  process/VM** — giữ nguyên **process state, mailbox, open port, socket**. Đặc trưng
  của **BEAM VM (Erlang/Elixir)**, **Smalltalk**, **JVM (JRebel, HotswapAgent)**,
  **Lua**, **PHP (opcache)**, **Python (importlib.reload)**. Trong Erlang/OTP: thực
  hiện qua **Release Handling (appup/relup)**, callback `code_change/3` migrate state.
  Cho phép **zero-downtime deployment**, bug fix production không ngắt kết nối user.'
skos:inScheme: Computer Science
skos:broader:
- '[[Erlang]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[Smalltalk]]'
skos.narrower: []
skos.related:
- '[[Erlang]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[Smalltalk]]'
- '[[GenServer]]'
- '[[Release Handling]]'
- '[[code_change/3]]'
- '[[Live Programming]]'
- '[[Hot Reload]]'
- '[[JVM HotSwap]]'
- '[[Zero-downtime Deployment]]'
dateCreated: '2026-12-22T21:10:00+07:00'
dateModified: '2026-12-22T21:10:00+07:00'
inLanguage: vi
keywords:
- hot-code-swap
- hot-code-upgrade
- hot-reload
- live-upgrade
- zero-downtime
- erlang
- otp
- release-handling
- code-change
- smalltalk
tags:
- hot-code-swap
- hot-code-upgrade
- hot-reload
- live-upgrade
- zero-downtime
- erlang
- otp
- release-handling
- code-change
- smalltalk
creativeWorkStatus: growing
---



# Hot Code Swap

## Định nghĩa cốt lõi (Definition)

**Hot Code Swap** (Hot Code Upgrade / Live Upgrade) là khả năng **thay thế code đang chạy bằng phiên bản mới mà KHÔNG restart process/VM** — giữ nguyên:
- **Process state** (heap, stack, register)
- **Mailbox** (message queue)
- **Open port/socket** (network connection, file descriptor)
- **Registered name** (registry)
- **Link/Monitor** relationship

Đặc trưng của: **BEAM VM (Erlang/Elixir)**, **Smalltalk**, **JVM (JRebel, HotswapAgent)**, **Lua**, **PHP (opcache)**, **Python (importlib.reload)**.

## Trực giác & ẩn dụ

**Sửa máy bay khi đang bay:** Máy bay (process) đang bay với hành khách (state). Kỹ sư (developer) thay động cơ (code) mới mà **không hạ cánh** — hành khách không bị gián đoạn, hành lý (state) vẫn nguyên vẹn.

## Giải trừu tượng: 3 mức độ

### 1. Erlang/OTP: Native, Production-grade
```erlang
% 1. Developer sửa code, compile .beam mới
% 2. Tạo .appup (application upgrade) script
% 3. Tạo .relup (release upgrade) script
% 4. Release mới: release_handler:install_release("1.0.1").
% 5. VM tự động upgrade running process

% Callback bắt buộc trong GenServer:
code_change(OldVsn, State, Extra) ->
    % Migrate state từ OldVsn format sang NewVsn format
    {ok, NewState}.
```
- **Appup/Relup:** Script upgrade mô tả: add/remove/update module, change state, supervisor spec.
- **code_change/3:** Migrate state từ version cũ sang mới — **bắt buộc** cho stateful process.
- **Zero-downtime:** Process tiếp tục xử lý message trong khi upgrade — mailbox không bị flush.

### 2. Smalltalk: Image-based, Live Programming
```smalltalk
"Trong Smalltalk Browser:"
MyClass >> newMethod
    "Sửa method, Ctrl+S (accept)"
    "VM compile method mới, update methodDict ngay lập tức"
    "Stack frame tiếp theo gọi method này → dùng code mới"

"Không cần restart, không cần script upgrade"
"Toàn bộ image (object graph) intact"
```
- **Method-level granularity:** Sửa 1 method → chỉ method đó thay đổi.
- **Live debugging:** Sửa code trong debugger → resume → code mới chạy.
- **Class redefinition:** Thêm/bớt instance variable → migrate instance tự động (becomeForward:).

### 3. JVM: Limited (JRebel, HotswapAgent, DCEVM)
```java
// Standard JVM HotSwap (JDK 1.4+): Chỉ đổi method body
// - Không thêm/bớt field/method
// - Không đổi signature
// - Không đổi class hierarchy

// JRebel / HotswapAgent / DCEVM: Full hot reload
// - Thêm/bớt field, method, annotation
// - Đổi class hierarchy
// - Reload Spring context, Hibernate mapping
// - Plugin cho IDE (IntelliJ, Eclipse)
```
- **Standard HotSwap:** Chỉ method body, rất hạn chế.
- **Tooling commercial/open-source:** Cần agent (`-javaagent:jrebel.jar`), cấu hình.

## So sánh: Hot Swap Capabilities

| Tiêu chí | Erlang/OTP | Smalltalk | JVM (Standard) | JVM (JRebel) | Go | Python |
|---|---|---|---|---|---|---|
| **Granularity** | Module (.beam) | Method | Method body | Class/Method/Field | Package (plugin) | Module (reload) |
| **State migration** | `code_change/3` (manual) | Automatic (become) | Không | Tùy config | Không (plugin restart) | Manual (reload) |
| **Zero-downtime** | ✅ Production | ✅ Development | ❌ (limited) | ✅ (với config) | ❌ (restart) | ❌ (restart) |
| **Production use** | ✅ WhatsApp, RabbitMQ | ❌ (dev only) | ❌ | ✅ (Enterprise) | ❌ | ❌ |
| **Granularity** | Module | Method | Method body | Class/Field/Method | Package | Module |

## Release Handling (Erlang/OTP) - Chi tiết

```erlang
% 1. .appup file (application upgrade)
{"1.0.1",
 [{kernel, "8.2", "8.3"},
  {stdlib, "3.17", "3.18"}],
 [{update_module, my_server, {advanced, []}},
  {add_module, new_module}]}.

% 2. .relup file (release upgrade) - sinh từ .appup
% 3. Release mới: relx, rebar3, mix release
% 4. Upgrade:
release_handler:which_releases().  % Xem release hiện tại
release_handler:install_release("1.0.1").  % Cài đặt
release_handler:make_permanent("1.0.1").   % Commit
```

### `code_change/3` Pattern

```erlang
-module(my_server).
-behaviour(gen_server).

code_change(_OldVsn, State, _Extra) ->
    % State v1: #{count => 0}
    % State v2: #{count => 0, history => []}
    case is_map_key(history, State) of
        true  -> {ok, State};  % Already migrated
        false -> {ok, State#{history => []}}  % Migrate v1→v2
    end.
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Hot swap = deploy không cần test.** Sai — `code_change` bug → state corrupt → crash loop. Cần test upgrade path kỹ (staging, canary).
- **State migration tự động.** Erlang **không tự migrate** — developer viết `code_change/3`. Smalltalk tự động qua `becomeForward:`.
- **Hot swap = không cần blue-green/canary.** Hot swap complement, không replace. Rollback hot swap phức tạp hơn blue-green.
- **Mọi thay đổi đều hot swap được.** Erlang: không đổi `-export`, `-behaviour`, record definition, macro thay đổi layout. Cần full restart.
- **Câu hỏi tự kiểm:** (1) `code_change/3` có handle mọi version cũ không? (2) Có test upgrade path staging không? (3) Có rollback plan nếu upgrade fail không? (4) Schema change (DB, message format) có compatible không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Erlang]], [[OTP (Open Telecom Platform)]], [[Smalltalk]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Erlang]]
  - [[OTP (Open Telecom Platform)]]
  - [[Smalltalk]]
  - [[GenServer]]
  - [[Release Handling]]
  - [[code_change/3]]
  - [[Live Programming]]
  - [[Hot Reload]]
  - [[JVM HotSwap]]
  - [[Zero-downtime Deployment]]

## Liên kết trong vault

- [[Erlang]]
- [[OTP (Open Telecom Platform)]]
- [[Smalltalk]]
- [[GenServer]]
- [[Release Handling]]
- [[code_change/3]]
- [[Live Programming]]
- [[Hot Reload]]
- [[JVM HotSwap]]
- [[Zero-downtime Deployment]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Erlang/OTP Documentation: Release Handling, `code_change/3`.
- Joe Armstrong, *Programming Erlang* (2013).
- Dan Ingalls, *Design Principles Behind Smalltalk* (1981).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
