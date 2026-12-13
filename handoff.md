# Handoff Note — Obsidian Vault `hoang's vault`

**Cập nhật:** 2026-12-13 (sau khi triển khai subsystem vault-native)
**Trạng thái:** Đã validate + sửa handoff cũ; triển khai xong SPEC §4–§15 (scheme registry, adapter, exporter, aligner, CLI, V-20..V-30, migrate-context). Test pipeline: **230 passed**.

---

## 1. Đã sửa lỗi tài liệu (validate handoff cũ)

Các sai lệch factual đã xác minh và sửa:

| Trước (sai) | Thực tế |
|---|---|
| "3 tài liệu mới" | **4** (00_index, 01_req, 02_sfmeca, 03_spec) |
| `schemes.yaml` liệt kê như file có sẵn | Trước đây **không tồn tại** — nay đã tạo |
| `.md` gốc 79 / tổng 104 | **80** gốc / **110** (loại `.venv`) |
| `skos:definition` non-empty 54 | **53** (không note nào thiếu) |
| `.obsidian` "26 file D chờ commit" | Đã commit từ `a8228d2`, 0 tracked |
| `_is_concept` "đã sửa" | Đúng — nhưng trước đó còn **uncommitted** |

`AGENTS.md` cũng đã sửa 2 sai lệch: §2 "18 → **20** tài liệu Lớp 2"; "17 → **18** lĩnh vực" (dòng 159, 221, 365). Template `Schema-SKOS-Templater.md` sửa "17 → 18". Dashboard vốn đã đúng "18 Lĩnh vực".

---

## 2. Đã triển khai (theo `_system/skos-pipeline/docs/hop-nhat/03_spec.md`)

### Module mới
| Module | Nội dung |
|---|---|
| `skospipe/iri.py` | `load_scheme_registry`, `mint_iri`, `scheme_iri`, `validate_identifier`, `duplicate_identifiers` |
| `skospipe/vault_model.py` | dataclass `ConceptModel`, `CollectionModel`, `DocumentModel`, `Classified` |
| `skospipe/adapter.py` | phân loại 8 bước (§8), chuẩn hoá native/legacy, đọc "Đường đọc", gắn ngôn ngữ altLabel (§3.2) |
| `skospipe/vault_exporter.py` | dựng JSON-LD SKOS (§3.3, §9): 19 scheme node, concept, collection (memberList/member), document, archive, cạnh nghịch đảo, S27, `verify_export` bằng rdflib |
| `skospipe/aligner.py` | đề xuất `exactMatch`/`altLabel` mức Info từ nguồn ngoài (§12), có `evidence` |
| `_system/skos-pipeline/schemes.yaml` | registry **18 thể loại + Inbox** (§5) |

### Mở rộng
- `frontmatter.py`: thêm op `set_mapping_value` (migration `@context`).
- `patcher.py`: deny list cứng `_source/`, `Clippings/`, `_support/`, `.obsidian/`, `.git/`, `.trash/` (AC-07).
- `vault_checker.py`: thêm **V-20..V-30** (đủ 28 quy tắc V-xx). Native-only để không nhiễu note legacy; V-23/V-30 bỏ qua khi không có registry.
- `vault_checker.py`: **V-01 đọc cả `skos:prefLabel`** (native) — hết 53 false-positive trên vault.
- `cli.py`: `--align`/`--align-strict` đã nối vào `run()` — chạy aligner, chèn Info/Warning + evidence.
- `config.py`: field mới + `validate` (`--approve-all` bắt buộc `--yes` — AC-11).
- `cli.py`: cờ `--export-vault`, `--iri-base`, `--scheme-registry`, `--include-sources`, `--documents`, `--check-export`, `--migrate-context`, `--align`, `--align-strict`, `--approve-all`, `--yes`, `--top-concepts-max`; routing 3 lệnh vault-native.
- Mã thoát (§15): export lỗi = **6** (`VaultExportError`); sai tham số = 64; dữ liệu sai = 65; fail-on = 1; apply bỏ vá = 5.

### Test
- `tests/test_vault_native.py` — 15 test (iri, adapter, exporter idempotent+verify, migrate, deny list, approve-all, V-22/V-23, aligner, align wiring, V-01 native).
- Tổng: **230 passed** (215 cũ + 15 mới) trên venv có `rdflib`, `pytest`, `requests`.

---

## 3. Trạng thái dữ liệu vault (đo lại, parse độc lập)

| Hạng mục | Số |
|---|---:|
| File `.md` gốc | 80 |
| Tổng `.md` (loại `.venv`) | 110 |
| Phân loại: concept / collection / document / skip | **53 / 4 / 20 / 3** |
| Note có `tags` = note có `keywords` không rỗng | 70 |
| Note `dateModified = 2026-12-13T01:27:33` | 70 |
| Concept có `skos:broader` + `skos:inScheme` + `skos:definition` | 53/53 |
| `skos:inScheme` đã dùng (trên 18) | 10 |
| Scheme registry | 19 (18 + inbox) |

Kết quả `--export-vault` trên vault thật: **53 concept, 19 scheme, 4 collection, 20 document**; rdflib roundtrip OK; hai lần export giống từng byte (AC-08).

Vault check thật: V-21 = 77 note cần migrate `@context`; V-26 = 4 (trường lạ); V-30 = 10 (scheme 0/>max top). V-22/23/24/25/29 = 0.

---

## 4. Tiêu chí nghiệm thu

| AC | Kết quả |
|---|---|
| AC-01 adapter 53 concept / 0 nhầm L2 | **PASS** |
| AC-02 sau migrate `@context` chuẩn | **PASS** — đã áp 77 note gốc ngày 2026-12-13 |
| AC-03 export rdflib, object broader là IRI | **PASS** (`verify_export`) |
| AC-04 19 scheme + 4 collection | **PASS** |
| AC-05 export không chứa `_source`/`Clippings`/`_support` | PASS (mặc định chỉ note gốc; `--include-sources` mới nạp `_source`/`Clippings`, `_support` luôn cấm) |
| AC-06 không vá 6 tài liệu L2 | **PASS** (adapter gán document) |
| AC-07 apply từ chối vùng chỉ đọc | **PASS** (deny list + test) |
| AC-08 export 2 lần giống byte | **PASS** |
| AC-09 `--check-export` fail khi drift | **PASS** (so byte) |
| AC-10 28 chế độ lỗi có test | 28 rule hiện diện; test phủ đại diện + 230 pass |
| AC-11 `--approve-all` thiếu `--yes` bị từ chối | **PASS** (exit 64) |
| AC-12 0 wikilink gãy | PASS (audit cũ; không đổi link) |
| AC-13 1000 note < 10s | Chưa đo (vault 80 gốc) |

---

## 5. Lệnh tiếp theo

```bash
cd _system/skos-pipeline

# Xuất JSON-LD vault
python skos_pipeline.py --vault "$VAULT" --export-vault --documents

# Kiểm drift so với export đã có
python skos_pipeline.py --vault "$VAULT" --check-export <out>/graphs/vault.jsonld

# Kiểm vault (V-rules) — mặc định chỉ đọc
python skos_pipeline.py --vault "$VAULT"

# Migration @context (sinh diff; thêm --apply --approve-all --yes để ghi)
python skos_pipeline.py --vault "$VAULT" --migrate-context
```

**Đã làm sau handoff ban đầu:** migration `@context` đã áp lên **77 note gốc** ngày 2026-12-13 (mỗi note đổi đúng 1 dòng `skos:`; chạy lại = 0 note, idempotent). Export/classify/pytest vẫn OK sau migrate.

**Chưa làm (cần quyết định của con người):**
- Commit đợt migration 77 note (đang uncommitted).
- `_support/signature.html` hỏng YAML — vùng chỉ đọc, không sửa.

---

## 6. File thay đổi (git)

```
M  AGENTS.md, _system/templates/Schema-SKOS-Templater.md
M  _system/skos-pipeline/skospipe/{cli,config,frontmatter,patcher,vault_checker}.py
?? _system/skos-pipeline/schemes.yaml
?? _system/skos-pipeline/skospipe/{iri,vault_model,adapter,vault_exporter,aligner}.py
?? _system/skos-pipeline/tests/test_vault_native.py
?? handoff.md
M  _support/signature.html   ← thay đổi cũ, KHÔNG liên quan (không commit kèm)
```

> `vault_checker.py` chứa fix `_is_concept` + V-20..V-30 — commit kèm để không mất.
