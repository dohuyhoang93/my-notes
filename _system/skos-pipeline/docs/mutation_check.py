#!/usr/bin/env python3
"""Thử nghiệm đột biến thủ công: cài một lỗi vào BẢN SAO của dự án, chạy pytest, mong đợi test ĐỎ.
Đột biến mà test không phát hiện (sống sót) nghĩa là bộ test còn lỗ hổng.

Chạy: python docs/mutation_check.py   (không sửa mã thật)
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (mô tả, file, chuỗi gốc, chuỗi thay) — chuỗi gốc phải xuất hiện đúng 1 lần
MUTATIONS = [
    ("F-02 bỏ kiểm tra hash trước khi ghi", "skospipe/patcher.py",
     "if sha256_bytes(raw) != plist[0].sha:", "if False:"),
    ("F-03 --apply không --approve áp dụng tất cả", "skospipe/cli.py",
     'apply_patches(vault, patches, s.approve if s.approve == "all" else set(s.approve))',
     'apply_patches(vault, patches, "all")'),
    ("F-13 ghi qua symlink", "skospipe/patcher.py",
     "if path.is_symlink() or not is_within(path, root):", "if False:"),
    ("F-04 mất BOM khi ghi lại", "skospipe/frontmatter.py",
     "parts = [sp.bom, sp.open_line, \"\\n\"]", "parts = [\"\", sp.open_line, \"\\n\"]"),
    ("F-04 mất CRLF khi ghi lại", "skospipe/frontmatter.py",
     'cr = "\\r" if sp.eol == "\\r\\n" else ""', 'cr = ""'),
    ("F-23 không bỏ mệnh đề deprecated", "skospipe/sources/base.py",
     'return statement.get("rank") != "deprecated"', "return True"),
    ("F-16 không lọc trang định hướng", "skospipe/sources/wikidata.py",
     'EXCLUDED_CLASSES = {"Q4167410", "Q4167836", "Q13406463", "Q11266439"}', "EXCLUDED_CLASSES = set()"),
    ("F-15 chọn ứng viên đầu khi mơ hồ", "skospipe/resolver.py",
     "if len(cands) > 1:", "if len(cands) > 1 and False:"),
    ("F-34 context thiếu tiền tố wd", "skospipe/exporter.py",
     '    "wd": "http://www.wikidata.org/entity/",\n', ""),
    ("F-30 không loại related trùng phân cấp", "skospipe/graph_builder.py",
     "for r in sorted(c.related & blocked, key=natural_key):", "for r in sorted(set(), key=natural_key):"),
    ("F-28 ghép nút theo nhãn", "skospipe/graph_builder.py",
     "for _, n in entries:\n        uf.find(n.id)",
     "for _, n in entries:\n        uf.find(n.id)\n        uf.union(n.id, 'L:' + n.labels.get('en', n.id))"),
    ("F-43 offline vẫn gọi mạng", "skospipe/http.py",
     "        if self.offline:\n            if env is None:", "        if False:\n            if env is None:"),
    ("F-22 khóa cache bỏ tham số", "skospipe/cache.py",
     'items = sorted((params or {}).items())', "items = []"),
    ("F-20 không đánh dấu stale", "skospipe/http.py",
     "return HttpResult(env[\"data\"], env[\"fetched_at\"], True, stale=True)",
     "return HttpResult(env[\"data\"], env[\"fetched_at\"], True, stale=False)"),
    ("F-08 ghép note bằng nhãn không cần duy nhất", "skospipe/vault_checker.py",
     "if len(found) == 1:", "if len(found) >= 1:"),
    ("F-07 V-06 không hạ mức khi graph bị cắt", "skospipe/vault_checker.py",
     'sev = "Info" if graph_truncated else "Warning"', 'sev = "Warning"'),
    ("F-06 không nhận diện danh sách lồng", "skospipe/frontmatter.py",
     "                nested = True\n", "                nested = False\n"),
    ("F-10 bỏ phát hiện vòng lặp", "skospipe/graph_builder.py",
     "return scc_cycles({k: set(c.broader) for k, c in concepts.items()})", "return []"),
    ("F-27 chấp nhận @context từ xa", "skospipe/sources/local_skos.py",
     "if _has_remote_context(doc):", "if False:"),
    ("F-32 schema mapper không kiểm tra danh sách cho phép", "skospipe/schema_mapper.py",
     "if t not in allowed:", "if False:"),
    ("F-33 không bao giờ gắn Intangible", "skospipe/schema_mapper.py",
     "abstract = bool(pool & seeds)", "abstract = False"),
    ("F-39 cho ghi vào .obsidian", "skospipe/util.py",
     "bad = parts & FORBIDDEN_DIRS", "bad = set()"),
    ("F-40 mã thoát lỗi tham số là 2", "skospipe/util.py",
     "class UsageError(SkosError):\n    exit_code = 64", "class UsageError(SkosError):\n    exit_code = 2"),
    ("F-36 không sắp xếp khóa JSON", "skospipe/util.py",
     "indent=2, sort_keys=True, default=str", "indent=2, sort_keys=False, default=str"),
    ("F-25 DBpedia bỏ dct:subject", "skospipe/sources/dbpedia.py",
     'elif pn in ("subject", "subClassOf", "broader")', 'elif pn in ("subClassOf", "broader")'),
    ("F-42 báo cáo dùng wikilink thật", "skospipe/report.py",
     'parts[i] = _WIKILINK.sub(r"`\\1`", parts[i])', "pass"),
    ("Bản vá trùng: mã phụ thuộc quy tắc", "skospipe/vault_checker.py",
     'h = hashlib.sha1(json.dumps([note, ops], sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()',
     'h = hashlib.sha1(json.dumps([note, ops, __import__("random").random()], ensure_ascii=False).encode("utf-8")).hexdigest()'),
    ("F-24 lỗi narrower hủy cả lần chạy", "skospipe/sources/wikidata.py",
     "                except NetworkError as exc:       # F-24: lỗi một truy vấn không hủy cả lần chạy",
     "                except ZeroDivisionError as exc:"),
    ("F-29 không bỏ cạnh tới nút bị cắt", "skospipe/graph_builder.py",
     "            g.dropped_edges += len(vals) - len(kept)\n            setattr(c, attr, kept)",
     "            g.dropped_edges += 0"),
    ("C-38 V-14 không miễn trừ top_concept", "skospipe/vault_checker.py",
     'if rel == root_note or fm.get("top_concept") is True:', "if rel == root_note:"),
    ("F-09 phân giải liên kết phân biệt hoa thường", "skospipe/vault_checker.py",
     "        key = t.casefold()\n        if key in self.by_name:", "        key = t\n        if key in self.by_name:"),
    ("F-35 tên file không có mã định danh", "skospipe/util.py",
     'return f"{slugify(term)}__{safe_id_part(concept_id)}.jsonld"', 'return f"{slugify(term)}.jsonld"'),
]


def run_tests(workdir: Path) -> int:
    r = subprocess.run([sys.executable, "-m", "pytest", "-x", "-q", "-p", "no:cacheprovider", "tests"],
                       cwd=workdir, capture_output=True, text=True)
    return r.returncode


def main() -> int:
    survivors, skipped = [], []
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "base"
        shutil.copytree(ROOT, base, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", ".skos-cache", "_generated"))
        if run_tests(base) != 0:
            print("Bản gốc đã có test đỏ; dừng.")
            return 2
        for desc, rel, old, new in MUTATIONS:
            work = Path(tmp) / "m"
            if work.exists():
                shutil.rmtree(work)
            shutil.copytree(base, work)
            f = work / rel
            src = f.read_text(encoding="utf-8")
            if src.count(old) != 1:
                skipped.append((desc, f"chuỗi gốc xuất hiện {src.count(old)} lần"))
                continue
            f.write_text(src.replace(old, new), encoding="utf-8")
            rc = run_tests(work)
            status = "BỊ PHÁT HIỆN" if rc != 0 else "SỐNG SÓT"
            print(f"{status:14} {desc}")
            if rc == 0:
                survivors.append(desc)
    print(f"\nTổng {len(MUTATIONS)} đột biến: {len(MUTATIONS) - len(survivors) - len(skipped)} bị phát hiện, "
          f"{len(survivors)} sống sót, {len(skipped)} không áp dụng được")
    for d in survivors:
        print("  SỐNG SÓT:", d)
    for d, why in skipped:
        print("  KHÔNG ÁP DỤNG:", d, "-", why)
    return 1 if survivors or skipped else 0


if __name__ == "__main__":
    sys.exit(main())
