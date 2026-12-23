---
'@context':
  schema: https://schema.org
  skos: http://www.w3.org/2004/02/skos/core#
'@type':
- schema:DefinedTerm
- skos:Concept
identifier: '20261222223000'
name: Live Programming
skos:prefLabel: Live Programming
skos:altLabel:
- Liveness
- Lập trình trực tiếp
- Live coding
- Interactive programming
skos:definition: 'Phong cách lập trình nơi **feedback loop giữa sửa code và thấy kết
  quả gần như tức thì** — chương trình **chạy liên tục** trong khi developer sửa đổi.
  Đặc trưng: **Hot Reload** (giữ state), **REPL-driven development**, **Time-travel
  debugging**, **Visual feedback**, **Example-based programming**. Triển khai: **Smalltalk**
  (image-based, live debugger), **Lisp/Scheme/Clojure** (REPL, Emacs/SLIME), **Smalltalk/Pharo**
  (live inspector, debugger), **Flutter/React** (Hot Reload), **Jupyter/Observable**
  (notebook), **Light Table/Eve** (live IDE), **Bret Victor** (Inventing on Principle).
  Mục tiêu: **Tư duy qua hành động** — code không phải văn bản tĩnh, mà hệ thống sống.'
skos:inScheme: Programming & Software Engineering
skos:broader:
- '[[Programming]]'
- '[[Developer Experience]]'
skos.narrower: []
skos.related:
- '[[REPL]]'
- '[[Smalltalk]]'
- '[[Lisp]]'
- '[[Clojure]]'
- '[[Jupyter]]'
- '[[Observable]]'
- '[[Light Table]]'
- '[[Bret Victor]]'
- '[[Time Travel Debugging]]'
- '[[Example-Based Programming]]'
- '[[Developer Velocity]]'
dateCreated: '2026-12-22T22:30:00+07:00'
dateModified: '2026-12-22T22:30:00+07:00'
inLanguage: vi
keywords:
- live-programming
- liveness
- repl
- smalltalk
- lisp
- clojure
- jupyter
- observable
- light-table
- bret-victor
- time-travel-debugging
- example-based-programming
- hot-reload
- developer-velocity
tags:
- live-programming
- liveness
- repl
- smalltalk
- lisp
- clojure
- jupyter
- observable
- light-table
- bret-victor
- time-travel-debugging
- example-based-programming
- hot-reload
- developer-velocity
creativeWorkStatus: growing
skos:narrower:
- '[[Hot Reload]]'
---



# Live Programming (Lập trình trực tiếp)

## Định nghĩa cốt lõi (Definition)

**Live Programming** (Lập trình trực tiếp / Liveness) là phong cách phát triển nơi **feedback loop giữa sửa code và thấy kết quả gần như tức thì** — chương trình **chạy liên tục** trong khi developer sửa đổi.

> *"Programming should be an interactive conversation with a live system, not a batch process of editing text files."* — Alan Kay

Đặc trưng cốt lõi:
1. **Hot Reload** — Cập nhật code giữ state (UI, variable, session).
2. **REPL-Driven Development** — Evaluate expression ngay tại editor, thấy kết quả ngay.
3. **Time-Travel Debugging** — Quay ngược thời gian, inspect state tại bất kỳ thời điểm.
4. **Visual Feedback** — Kết quả render/update ngay lập tức (UI, graph, data).
5. **Example-Based Programming** — Viết code bằng ví dụ cụ thể, generalize sau.

## Trực giác & ẩn dụ

**Nấu ăn mà nếm thử liên tục (Live) vs Nấu xong mới nếm (Batch):**
- **Batch (Traditional):** Viết code → Compile → Run → Crash → Fix → Compile → Run... (Feedback loop: phút-giờ).
- **Live:** Sửa code → Kết quả cập nhật ngay (ms) → Tiếp tục sửa. Như **nghệ sĩ vẽ tranh** — nét bút hiện ra ngay, điều chỉnh liên tục.

## Giải trừu tượng: 5 trụ cột

### 1. Hot Reload (Stateful Code Update)
```javascript
// React Fast Refresh / Vite HMR
// Sửa component → UI update ngay, giữ useState, useRef
// Không remount component cha, không mất input user

// Flutter Hot Reload
// Sửa widget → UI rebuild, giữ State object
// Không mất scroll position, text input, animation
```

### 2. REPL-Driven Development (Interactive Evaluation)
```clojure
; Clojure: CIDER/Emacs - Evaluate at point (C-x C-e)
(defn factorial [n]
  (reduce * (range 1 (inc n))))

(factorial 5)  ; => 120 (inline result)

; Sửa code → Re-evaluate → Kết quả cập nhật ngay
; Không restart JVM, không mất REPL state
```

```python
# Python: Jupyter Notebook / IPython
# Cell-based execution, variable persist across cells
# %autoreload 2: Auto reload module trước mỗi execution
```

### 3. Time-Travel Debugging (Rewind & Inspect)
```javascript
// Redux DevTools / rr (Mozilla) / Elm Debugger
// - Record every state change
// - Slider: jump to any past state
// - Inspect: state, action, diff
// - Replay: re-run from any point

// Elm: Pure functions → deterministic time travel
// Redux: Immutable state → easy record/replay
```

### 4. Visual Feedback (Immediate Visualization)
```javascript
// Observable / ObservableHQ
// Cell-based reactive notebook
// Biến đổi dữ liệu → chart update ngay
// Slider input → output recalc real-time

// Light Table (Chris Granger)
// Inline evaluation: expression → result tooltip
// Watch expression: variable → live value panel
```

### 5. Example-Based Programming (Programming by Example)
```smalltalk
"Smalltalk: Morphic / Playground"
"Vẽ hình → code sinh ra tự động"
"Drag component → inspector chỉnh property → code update"

"Bret Victor: Inventing on Principle"
"Game of Life: Vẽ pattern → rule engine chạy ngay"
"Circuit: Kết nối component → simulate real-time"
```

## Triển khai điển hình

| Platform | Live Features |
|---|---|
| **Smalltalk/Pharo** | Live image, live debugger, inspector, code browser, hot swap method |
| **Lisp/Scheme/Clojure** | REPL (SLIME, CIDER, nREPL), hot reload, inspector, condition system |
| **Python/Jupyter** | Notebook cell, inline plot, `%autoreload`, ipywidgets |
| **JavaScript/Observable** | Reactive cell, live chart, hot module replacement |
| **Flutter/React** | Hot Reload, Fast Refresh, widget inspector |
| **Light Table/Eve** | Inline eval, watch expression, live docs |
| **Bret Victor Demos** | Drawing→code, circuit sim, animation timeline |

## So sánh: Live vs Batch Programming

| Tiêu chí | Live Programming | Batch (Traditional) |
|---|---|---|
| **Feedback loop** | < 1s (ms) | Phút - Giờ |
| **State** | Giữ (hot reload) | Mất (restart) |
| **Debugging** | Time-travel, live inspect | Print/breakpoint, restart |
| **Exploration** | Thử-nếm (trial-error) | Suy nghĩ-kế hoạch (plan) |
| **Cognitive load** | Thấp (ngay lập tức) | Cao (giữ context trong đầu) |
| **Tooling** | REPL, Hot Reload, Live Inspector | Compiler, Debugger, Log |

## Sai lầm thường gặp & câu hỏi tự kiểm

- **Live Programming = Hot Reload.** Sai — Live Programming = **triết lý + tooling toàn diện** (REPL, time-travel, visual, example-based). Hot Reload chỉ là một kỹ thuật.
- **Chỉ dành cho dynamic language.** Sai — C++ (Cling REPL), Rust (cargo-watch + dlopen), Go (Air), C# (ScriptCS), Java (JShell, JRebel) đều có live features.
- **Live = không cần test.** Sai — Live programming **hỗ trợ** test (REPL test ngay, example-based test), không thay thế test automation.
- **Live = chaostructure.** Cần **discipline**: REPL hygiene, version control, reproducibility (notebook export, REPL transcript).
- **Câu hỏi tự kiểm:** (1) Feedback loop hiện tại bao lâu? (2) Có thể eval expression tại editor không? (3) Có time-travel debugging không? (4) State có survive hot reload không?

## Phân cấp & Liên kết khái niệm (SKOS Taxonomy)

* **Khái niệm rộng hơn (Broader):** [[Programming]], [[Developer Experience]]
* **Khái niệm hẹp hơn (Narrower):** —
* **Khái niệm liên quan ngang hàng (Related):**
  - [[Hot Reload]]
  - [[REPL]]
  - [[Smalltalk]]
  - [[Lisp]]
  - [[Clojure]]
  - [[Jupyter]]
  - [[Observable]]
  - [[Light Table]]
  - [[Bret Victor]]
  - [[Time Travel Debugging]]
  - [[Example-Based Programming]]
  - [[Developer Velocity]]

## Liên kết trong vault

- [[Hot Reload]]
- [[REPL]]
- [[Smalltalk]]
- [[Lisp]]
- [[Clojure]]
- [[Jupyter]]
- [[Observable]]
- [[Light Table]]
- [[Bret Victor]]
- [[Time Travel Debugging]]
- [[Example-Based Programming]]
- [[Developer Velocity]]
- [[Phân tích Alan Kay - OOP, Actor Model, CSP]]

## Các tài liệu nhắc đến khái niệm này

```dataview
LIST
WHERE contains(mentions, this.file.link) OR contains(about, this.file.name)
```

## Ghi nguồn

- Bret Victor, *Inventing on Principle* (2012).
- Chris Granger, *Light Table* (2012).
- Alan Kay, *The Early History of Smalltalk* (1993).
- _source/chuoi-hoi-thoai-alan-kay-va-kien-truc-he-thong.md (2026-12-22).
