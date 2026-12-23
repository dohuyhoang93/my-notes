---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222201000'
name: Monitor
skos:prefLabel: Monitor
skos:altLabel:
- Erlang monitor
- Process monitor
- Giám sát process
skos:definition: 'Cơ chế **theo dõi một chiều (unidirectional)** giữa process Erlang:
  process A `monitor(process, Pid_B)` → nhận `{''DOWN'', Ref, process, Pid_B, Reason}`
  khi B crash. **Khác với `link`**: A không bị kill khi B crash, B không nhận signal
  khi A crash. Dùng cho **observing** (theo dõi), **cleanup resource**, **timeout
  handling**, **registry** — nơi không muốn crash lan.'
skos:inScheme: Computer Science
skos:broader:
- '[[Process (Erlang)]]'
- '[[Actor Model]]'
skos.narrower: []
skos.related:
- '[[Process (Erlang)]]'
- '[[Process Link]]'
- '[[Erlang]]'
- '[[OTP (Open Telecom Platform)]]'
- '[[GenServer]]'
- '[[Down Message]]'
- '[[Reference]]'
dateCreated: '2026-12-22T20:10:00+07:00'
dateModified: '2026-12-22T20:10:00+07:00'
inLanguage: vi
keywords:
- monitor
- erlang-monitor
- process-monitor
- down-message
- reference
- unidirectional
- observation
tags:
- monitor
- erlang-monitor
- process-monitor
- down-message
- reference
- unidirectional
- observation
creativeWorkStatus: growing
---



# Monitor (Erlang)

## Định nghĩa cốt lõi (Definition)

**Monitor** là cơ chế **theo dõi một chiều (unidirectional)** trong Erlang:

- Process A gọi `monitor(process, Pid_B)` → nhận **reference** `Ref`.
- Khi B **thoát (exit)** với bất kỳ reason nào (kể cả `normal`) → A nhận message:
  ```erlang
  {'DOWN', Ref, process, Pid_B, Reason}
  ```
- **Khác với `link`:**
  - A **không bị kill** khi B crash.
  - B **không nhận signal** khi A crash.
  - Monitor **tự động hủy** khi A hoặc B chết.

## Trực giác & ẩn dụ

**Camera giám sát (CCTV) vs Dây an toàn đôi:**
- **Link** = Dây an toàn đôi: Hai người buộc dây, một rơi → kéo người kia.
- **Monitor** = Camera: Camera quan sát người leo. Người rơi → camera ghi lại sự kiện, camera **không bị rơi theo**. Người leo không biết camera đang quay.

## Giải trừu tượng: 4 trường hợp dùng

### 1. Tạo Monitor: `monitor/2`, `spawn_monitor/1`
```erlang
% Monitor process hiện có
Ref = monitor(process, Pid).

% Tạo process + monitor (atomic)
{Pid, Ref} = spawn_monitor(fun worker/0).

% Hủy monitor
demonitor(Ref).
demonitor(Ref, [flush]).  % Flush 'DOWN' message nếu đã trong mailbox
```

### 2. DOWN Message Format
```erlang
{'DOWN', Ref, process, Pid, Reason}
% Reason = normal | shutdown | {error, Term} | killed | noconnection | ...
```
- **Luôn nhận** DOWN message khi monitored process thoát (kể cả `normal`).
- **Reference `Ref`** duy nhất — dùng để match với request tương ứng.

### 3. Monitor vs Link — So sánh chi tiết
| Tiêu chí | `link(Pid)` / `spawn_link` | `monitor(process, Pid)` / `spawn_monitor` |
|---|---|---|
| **Chiều** | Hai chiều (bidirectional) | Một chiều (unidirectional) |
| **A crash → B** | B nhận EXIT, crash (mặc định) | B **không** nhận gì |
| **B crash → A** | A nhận EXIT, crash (mặc định) | A nhận DOWN message, **không crash** |
| **Normal exit** | Không gửi signal | **Gửi DOWN** (Reason = normal) |
| **Hủy** | `unlink(Pid)` | `demonitor(Ref)` |
| **Dùng cho** | Supervision, cùng sinh cùng tử | Observing, cleanup, timeout, registry |

### 4. Pattern phổ biến: Monitor + Timeout + Cleanup

```erlang
% Client gọi async, monitor server, cleanup nếu server crash
async_call(ServerPid, Request) ->
    Ref = monitor(process, ServerPid),
    ServerPid ! {self(), Ref, Request},
    receive
        {Ref, Result} ->
            demonitor(Ref, [flush]),
            {ok, Result};
        {'DOWN', Ref, process, ServerPid, Reason} ->
            {error, {server_crashed, Reason}}
    after 5000 ->
        demonitor(Ref, [flush]),
        {error, timeout}
    end.
```

```erlang
% Registry: monitor registered process, cleanup khi crash
register_service(Name, Pid) ->
    Ref = monitor(process, Pid),
    ets:insert(registry, {Name, Pid, Ref}),
    ok.

handle_info({'DOWN', Ref, process, Pid, _Reason}, State) ->
    % Cleanup registry
    ets:match_delete(registry, {'_', Pid, Ref}),
    {noreply, State}.
```

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Monitor = Link yếu hơn.** Không — monitor **khác mục đích**. Link = cùng sinh cùng tử (supervision). Monitor = quan sát, cleanup, không muốn crash lan.
- **`spawn_monitor` không cần thiết.** `spawn` + `monitor` có **race condition**: process crash giữa `spawn` và `monitor`. `spawn_monitor` atomic.
- **DOWN message có thể mất.** Nếu monitor process mailbox đầy hoặc process chết trước khi xử lý → DOWN message có thể bị drop (nếu không `demonitor(Ref, [flush])`). Luôn flush khi demonitor.
- **Monitor process nào đó rồi quên demonitor.** → Rò rỉ reference, memory leak (monitor table không tự dọn). Luôn `demonitor` trong `terminate` hoặc sau khi nhận DOWN.
- **Câu hỏi tự kiểm:** (1) Có `demonitor` trong mọi đường thoát (normal, error, timeout) không? (2) Có flush khi demonitor không? (3) Monitor có tạo cycle không (A monitor B, B monitor A)? (4) Có handle `noconnection` reason cho remote monitor không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Process (Erlang)]], [[Actor Model]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Process (Erlang)]]
  - [[Process Link]]
  - [[Erlang]]
  - [[OTP (Open Telecom Platform)]]
  - [[GenServer]]
  - [[Down Message]]
  - [[Reference]]

## Liên kết trong vault

- [[Process (Erlang)]]
- [[Process Link]]
- [[Erlang]]
- [[OTP (Open Telecom Platform)]]
- [[GenServer]]
- [[Down Message]]
- [[Reference]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Joe Armstrong, *Programming Erlang* (2013).
- Erlang/OTP Documentation: `erlang:monitor/2`, `erlang:demonitor/1`.
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
