import os
from pathlib import Path

import pytest

from skospipe.patcher import apply_patches, build_diff
from skospipe.vault_checker import CheckConfig, check_vault, scan_vault


def mk(root: Path, files: dict):
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8") if isinstance(text, str) else text)
    return root


def concept(label=None, **fields):
    lines = ["---", "type: concept"]
    if label is not None:
        lines.append(f'prefLabel: "{label}"')
    for k, v in fields.items():
        if isinstance(v, list):
            lines.append(f"{k}:")
            lines += [f'  - "{x}"' for x in v]
        else:
            lines.append(f"{k}: {v}")
    lines += ["---", "thân", ""]
    return "\n".join(lines)


def run(root, graph=None, truncated=False, **cfgkw):
    cfg = CheckConfig(**cfgkw)
    scan = scan_vault(root, cfg)
    return scan, check_vault(scan, cfg, graph, truncated)


def rules(res, note=None):
    return sorted((f.rule, f.note) for f in res.findings if note is None or f.note == note)


def codes(res):
    return sorted({f.rule for f in res.findings})


# ---------- quét ----------
def test_scan_skips_dot_dirs_symlinks_and_excluded(tmp_path):
    outside = tmp_path / "outside"
    mk(outside, {"x.md": concept("X")})
    v = mk(tmp_path / "v", {"a.md": concept("A"), ".obsidian/n.md": concept("N"), "Templates/t.md": concept("T"),
                            "_generated/skos/r.md": concept("R")})
    os.symlink(outside, v / "link")
    os.symlink(outside / "x.md", v / "lnk.md")
    scan = scan_vault(v, CheckConfig(exclude=("templates",), exclude_paths=(str(v / "_generated" / "skos"),)))
    assert sorted(scan.notes) == ["a.md"]                                    # UT-SYMLINK


def test_scan_non_utf8_and_bad_yaml_do_not_stop(tmp_path):
    v = mk(tmp_path, {"a.md": concept("A"), "bad.md": b"\xff\xfe\x00bad", "y.md": "---\na: [1\n---\n",
                      "plain.md": "chỉ văn bản"})
    scan, res = run(v)
    assert scan.no_frontmatter == 1 and scan.errors == 2
    assert [f.note for f in res.findings if f.rule == "V-00"] == ["bad.md", "y.md"]   # UT-ENCODING


# ---------- quy tắc ----------
def test_v01_v02_missing_and_empty_label(tmp_path):
    v = mk(tmp_path, {"A.md": "---\ntype: concept\n---\n", "B.md": '---\ntype: concept\nprefLabel: ""\n---\n'})
    _, res = run(v)
    assert ("V-01", "A.md") in rules(res) and ("V-02", "B.md") in rules(res)
    assert all(f.patch_ids for f in res.findings if f.rule in ("V-01", "V-02"))


def test_v16_wrong_types(tmp_path):                                         # UT-FM-TYPES
    v = mk(tmp_path, {"No.md": "---\ntype: concept\nprefLabel: No\n---\n",
                      "N.md": "---\ntype: concept\nprefLabel: 42\n---\n",
                      "R.md": '---\ntype: concept\nprefLabel: "R"\nbroader: 5\n---\n'})
    _, res = run(v)
    assert [f.note for f in res.findings if f.rule == "V-16"] == ["N.md", "No.md", "R.md"]


def test_v03_duplicate_label_case_and_nfc_insensitive(tmp_path):
    import unicodedata
    v = mk(tmp_path, {"A.md": concept("Trí Tuệ"), "B.md": concept(unicodedata.normalize("NFD", "trí tuệ")), "C.md": concept("Khác")})
    _, res = run(v)
    assert [f.note for f in res.findings if f.rule == "V-03"] == ["A.md", "B.md"]


def test_v04_candidate_without_concept_type(tmp_path):
    v = mk(tmp_path, {"A.md": '---\nprefLabel: "A"\n---\n', "B.md": '---\ntype: note\nbroader: ["[[A]]"]\n---\n',
                      "C.md": "---\ntype: note\ntitle: x\n---\n", "D.md": "---\ntype: concept\n---\n"})
    _, res = run(v)
    v04 = {f.note: f for f in res.findings if f.rule == "V-04"}
    assert set(v04) == {"A.md", "B.md"}                                       # C không giống khái niệm
    assert v04["A.md"].patch_ids and not v04["B.md"].patch_ids                # chỉ vá khi thiếu hẳn type


def test_v05_missing_target_with_suggestion_and_safe_autofix(tmp_path):
    v = mk(tmp_path, {"Machine learning.md": concept("ML"),
                      "A.md": concept("A", broader=["[[Machine learnin]]", "[[Hoàn toàn khác]]"])})
    _, res = run(v)
    f = [x for x in res.findings if x.rule == "V-05"]
    assert len(f) == 2
    fixed = [x for x in f if x.patch_ids]
    assert len(fixed) == 1 and "Machine learning" in res.patches[fixed[0].patch_ids[0]].description


def test_wikilink_resolution_alias_path_case_and_heading(tmp_path):         # UT-LINK
    v = mk(tmp_path, {"sub/Deep.md": concept("Deep"),
                      "Real.md": '---\ntype: concept\nprefLabel: "R"\naliases:\n  - "Bí danh"\n---\n',
                      "A.md": concept("A", broader=["[[bí danh]]", "[[sub/deep]]", "[[REAL#Mục|x]]", "[[Deep]]"])})
    _, res = run(v)
    assert not [f for f in res.findings if f.rule == "V-05"]


def test_v12_unquoted_nested_and_alias_forms(tmp_path):                      # UT-FM-NESTED
    v = mk(tmp_path, {"Target.md": concept("T"),
                      "A.md": "---\ntype: concept\nprefLabel: A\nbroader: [[Target]]\nrelated:\n  - \"[[Target|bí danh]]\"\n---\n"})
    _, res = run(v)
    f = [x for x in res.findings if x.rule == "V-12" and x.note == "A.md"]
    assert len(f) == 2 and all(x.patch_ids for x in f)
    assert not [x for x in res.findings if x.rule == "V-05"]


def test_v07_cycle_not_infinite(tmp_path):                                   # UT-CYCLE
    v = mk(tmp_path, {"A.md": concept("A", broader=["[[B]]"]), "B.md": concept("B", broader=["[[C]]"]),
                      "C.md": concept("C", broader=["[[A]]"])})
    _, res = run(v)
    v07 = [f for f in res.findings if f.rule == "V-07"]
    assert len(v07) == 1 and "A.md" in v07[0].message and "C.md" in v07[0].message


def test_v08_same_target_in_broader_and_narrower_but_multi_parent_ok(tmp_path):
    v = mk(tmp_path, {"A.md": concept("A", broader=["[[B]]", "[[C]]"], narrower=["[[B]]"]),
                      "B.md": concept("B"), "C.md": concept("C")})
    _, res = run(v)
    assert [f.rule for f in res.findings if f.rule == "V-08"] == ["V-08"]    # chỉ B; hai cha khác nhau không phải lỗi


def test_v09_related_asymmetry_with_patch(tmp_path):
    v = mk(tmp_path, {"A.md": concept("A", related=["[[B]]"]), "B.md": concept("B")})
    _, res = run(v)
    f = [x for x in res.findings if x.rule == "V-09"]
    assert len(f) == 1 and f[0].note == "A.md"
    p = res.patches[f[0].patch_ids[0]]
    assert p.note == "B.md" and p.ops[0]["value"] == "[[A]]"


def test_v10_related_overlaps_indirect_hierarchy(tmp_path):                  # S27
    v = mk(tmp_path, {"A.md": concept("A", broader=["[[B]]"], related=["[[C]]"]),
                      "B.md": concept("B", broader=["[[C]]"]), "C.md": concept("C", related=["[[A]]"])})
    _, res = run(v)
    assert sorted(f.note for f in res.findings if f.rule == "V-10") == ["A.md", "C.md"]


def test_v11_schema_type_vocab(tmp_path):
    v = mk(tmp_path, {"A.md": concept("A", schema_type="DefinedTerm"), "B.md": concept("B", schema_type="schema:Intangible"),
                      "C.md": concept("C", schema_type="Intangbile")})
    _, res = run(v)
    f = [x for x in res.findings if x.rule == "V-11"]
    assert [x.note for x in f] == ["C.md"] and "Intangible" in f[0].suggestion


def test_v14_orphan_exemptions(tmp_path):
    v = mk(tmp_path, {"Orphan.md": concept("O"), "Top.md": concept("T", top_concept="true"),
                      "Linked.md": concept("L"), "Index.md": "---\ntitle: i\n---\nxem [[Linked]]\n",
                      "Child.md": concept("C", broader=["[[Top]]"]),
                      # Solo: top_concept, KHÔNG có liên kết ngược, KHÔNG có broader. Chỉ cờ top_concept mới miễn trừ được.
                      "Solo.md": concept("S", top_concept="true"),
                      # Solo2 y hệt nhưng không có cờ: phải bị báo
                      "Solo2.md": concept("S2")})
    _, res = run(v)
    assert sorted(f.note for f in res.findings if f.rule == "V-14") == ["Orphan.md", "Solo2.md"]


# ---------- ghép graph ----------
GRAPH = {"root": "wd:Q1", "nodes": {
    "wd:Q1": {"labels": {"en": "artificial intelligence"}, "alt": {"en": ["AI", "machine intelligence"]},
              "broader": ["wd:Q2"], "narrower": ["wd:Q3"], "related": [], "exact": ["dbr:Artificial_intelligence"]},
    "wd:Q2": {"labels": {"en": "computer science"}, "alt": {}, "broader": [], "narrower": ["wd:Q1"], "related": [], "exact": []},
    "wd:Q3": {"labels": {"en": "machine learning"}, "alt": {}, "broader": ["wd:Q1"], "narrower": [], "related": [], "exact": []},
    "wd:Q4": {"labels": {"en": "robotics"}, "alt": {}, "broader": [], "narrower": [], "related": [], "exact": []},
}}


def test_matching_by_concept_id_then_unique_label_and_ambiguity(tmp_path):    # UT-MATCH
    v = mk(tmp_path, {"AI.md": concept("AI note", concept_id="wd:Q1"),
                      "Computer science.md": concept("cs"),
                      "ML.md": concept("Machine Learning"),
                      "Dup1.md": concept("Robotics"), "Dup2.md": concept("robotics"),
                      "Bad.md": concept("x", concept_id="wd:Q999")})
    _, res = run(v, GRAPH)
    # Dup1/Dup2 trùng nhãn giữa hai NOTE nhưng chỉ khớp đúng MỘT nút graph, nên vẫn ghép được cả hai.
    assert res.matched == {"AI.md": "wd:Q1", "Computer science.md": "wd:Q2", "ML.md": "wd:Q3",
                           "Dup1.md": "wd:Q4", "Dup2.md": "wd:Q4"}
    assert "Bad.md" not in res.matched                                        # concept_id sai: không rơi về nhãn


def test_matching_ambiguous_label_not_matched(tmp_path):
    g = {"root": "a", "nodes": {"a": {"labels": {"en": "x"}, "alt": {}, "broader": [], "narrower": [], "related": [], "exact": []},
                                 "b": {"labels": {"en": "x"}, "alt": {}, "broader": [], "narrower": [], "related": [], "exact": []}}}
    v = mk(tmp_path, {"X.md": concept("x")})
    _, res = run(v, g)
    assert res.matched == {}


def test_v06_only_for_matched_notes_and_downgrades_when_truncated(tmp_path):  # UT-RULE-V06
    files = {"AI.md": concept("ai", concept_id="wd:Q1", broader=["[[Math]]"]), "Math.md": concept("Math")}
    v = mk(tmp_path, files)
    _, res = run(v, GRAPH)
    f = [x for x in res.findings if x.rule == "V-06"]
    assert len(f) == 1 and f[0].severity == "Warning" and f[0].note == "AI.md"   # Math.md không ghép: không bị so sánh
    _, res2 = run(v, GRAPH, truncated=True)
    assert [x.severity for x in res2.findings if x.rule == "V-06"] == ["Info"]


def test_v13_alt_label_from_graph_and_patch(tmp_path):
    v = mk(tmp_path, {"AI.md": concept("artificial intelligence", concept_id="wd:Q1", altLabel=["AI"])})
    _, res = run(v, GRAPH)
    f = [x for x in res.findings if x.rule == "V-13"]
    assert len(f) == 1 and "machine intelligence" in f[0].message and "'AI'" not in f[0].message
    assert res.patches[f[0].patch_ids[0]].ops == [{"op": "list_add", "field": "altLabel", "value": "machine intelligence"}]


def test_v15_graph_relation_missing_in_note_only_if_target_note_exists(tmp_path):
    v = mk(tmp_path, {"AI.md": concept("ai", concept_id="wd:Q1"), "ML.md": concept("machine learning", concept_id="wd:Q3")})
    _, res = run(v, GRAPH)
    f = [x for x in res.findings if x.rule == "V-15"]
    # AI thiếu narrower->ML, ML thiếu broader->AI. Q2 (computer science) không có note nên không đề xuất.
    assert [(x.note, "`narrower`" in x.message, "`broader`" in x.message) for x in f] == \
        [("AI.md", True, False), ("ML.md", False, True)]
    assert {m["id"] for m in res.missing_in_vault} == {"wd:Q2", "wd:Q4"}


def test_no_graph_skips_graph_rules(tmp_path):
    v = mk(tmp_path, {"AI.md": concept("ai", concept_id="wd:Q1")})
    _, res = run(v)
    assert not res.graph_checked and not {"V-06", "V-13", "V-15"} & set(codes(res))


def test_findings_sorted_errors_first_and_deterministic(tmp_path):
    v = mk(tmp_path, {"A.md": concept("A", broader=["[[Missing]]"]), "B.md": "---\ntype: concept\n---\n", "C.md": concept("C")})
    _, r1 = run(v)
    _, r2 = run(v)
    sev = [f.severity for f in r1.findings]
    assert sev == sorted(sev, key=["Error", "Warning", "Info"].index)
    assert [f.to_dict() for f in r1.findings] == [f.to_dict() for f in r2.findings]
    assert sorted(r1.patches) == sorted(r2.patches)                           # UT-PATCH-ID: mã ổn định


# ---------- bản vá ----------
def sha_tree(root):
    import hashlib
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(root).rglob("*")) if p.is_file()}


def test_checking_never_modifies_vault(tmp_path):                           # A-06
    v = mk(tmp_path, {"A.md": concept("A", broader=["[[Missing]]"]), "B.md": "---\ntype: concept\n---\n"})
    before = sha_tree(v)
    scan, res = run(v)
    build_diff(v, list(res.patches.values()))
    assert sha_tree(v) == before


def test_apply_only_approved_and_minimal_diff(tmp_path):                    # A-07
    a = '---\ntype: concept\nprefLabel: "A"   # giữ\nrelated:\n  - "[[B]]"\nnote: x\n---\nthân [[B]]\n'
    v = mk(tmp_path, {"A.md": a, "B.md": concept("B"), "C.md": "---\ntype: concept\n---\n"})
    scan, res = run(v)
    patches = list(res.patches.values())
    p09 = next(p for p in patches if p.rule == "V-09")
    p01 = next(p for p in patches if p.rule == "V-01")
    before = sha_tree(v)
    r = apply_patches(v, patches, {p09.id})
    after = sha_tree(v)
    assert r.applied == [p09.id] and not r.skipped
    assert [k for k in after if after[k] != before[k]] == ["B.md"]           # chỉ B đổi; C (V-01) chưa duyệt
    assert (v / "B.md").read_text(encoding="utf-8") == concept("B").replace("prefLabel: \"B\"\n", 'prefLabel: "B"\nrelated:\n  - "[[A]]"\n')
    r2 = apply_patches(v, patches, {p01.id})
    assert r2.skipped == [] and 'prefLabel: "C"' in (v / "C.md").read_text(encoding="utf-8")


def test_apply_skips_when_file_changed_since_scan(tmp_path):                  # UT-PATCH-HASH
    v = mk(tmp_path, {"A.md": "---\ntype: concept\n---\nx\n"})
    _, res = run(v)
    (v / "A.md").write_text("---\ntype: concept\n---\nNGƯỜI DÙNG VỪA SỬA\n", encoding="utf-8")
    r = apply_patches(v, list(res.patches.values()), "all")
    assert r.applied == [] and "đã đổi" in r.skipped[0][1]
    assert "NGƯỜI DÙNG VỪA SỬA" in (v / "A.md").read_text(encoding="utf-8")


def test_apply_unknown_id_reported_not_crash(tmp_path):
    v = mk(tmp_path, {"A.md": "---\ntype: concept\n---\n"})
    _, res = run(v)
    r = apply_patches(v, list(res.patches.values()), {"P-deadbeef"})
    assert r.applied == [] and r.skipped[0][0] == "P-deadbeef"


def test_apply_empty_approval_changes_nothing(tmp_path):
    v = mk(tmp_path, {"A.md": "---\ntype: concept\n---\n"})
    before = sha_tree(v)
    _, res = run(v)
    apply_patches(v, list(res.patches.values()), set())
    assert sha_tree(v) == before


def test_apply_preserves_crlf_bom_and_other_bytes(tmp_path):                  # UT-PATCH-CRLF
    raw = '﻿---\r\ntype: concept\r\nprefLabel: "A"\r\nrelated:\r\n  - "[[B]]"\r\n---\r\nthân\r\n\r\ncuối'
    v = mk(tmp_path, {"A.md": raw, "B.md": '﻿---\r\ntype: concept\r\nprefLabel: "B"\r\n---\r\nb\r\n'})
    _, res = run(v)
    apply_patches(v, list(res.patches.values()), "all")
    assert (v / "B.md").read_bytes().decode("utf-8") == \
        '﻿---\r\ntype: concept\r\nprefLabel: "B"\r\nrelated:\r\n  - "[[A]]"\r\n---\r\nb\r\n'
    assert (v / "A.md").read_bytes().decode("utf-8") == raw


def test_apply_is_idempotent_and_clears_findings(tmp_path):
    v = mk(tmp_path, {"A.md": concept("A", related=["[[B]]"]), "B.md": concept("B"),
                      "C.md": "---\ntype: concept\nprefLabel: No\nbroader: [[A]]\n---\n"})
    _, res = run(v)
    apply_patches(v, list(res.patches.values()), "all")
    _, res2 = run(v)
    left = {f.rule for f in res2.findings}
    assert "V-09" not in left and "V-12" not in left
    assert "V-16" in left                                                      # V-16 không có bản vá tự động
    snap = sha_tree(v)
    apply_patches(v, list(res2.patches.values()), "all")
    _, res3 = run(v)
    assert {f.rule for f in res3.findings} == left


def test_apply_refuses_symlink_target(tmp_path):                              # F-13
    outside = tmp_path / "out.md"
    outside.write_text("---\ntype: concept\n---\n", encoding="utf-8")
    v = tmp_path / "v"
    v.mkdir()
    (v / "A.md").write_text("---\ntype: concept\n---\n", encoding="utf-8")
    _, res = run(v)
    pid = next(iter(res.patches))
    (v / "A.md").unlink()
    os.symlink(outside, v / "A.md")
    r = apply_patches(v, list(res.patches.values()), {pid})
    assert r.applied == [] and outside.read_text(encoding="utf-8") == "---\ntype: concept\n---\n"


def test_diff_text_contains_only_changed_lines(tmp_path):
    v = mk(tmp_path, {"A.md": concept("A", related=["[[B]]"]), "B.md": concept("B")})
    _, res = run(v)
    diff, errs = build_diff(v, list(res.patches.values()))
    plus = [l for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
    minus = [l for l in diff.splitlines() if l.startswith("-") and not l.startswith("---")]
    assert not errs and minus == [] and plus == ['+related:', '+  - "[[A]]"']


def test_patch_ids_depend_on_content(tmp_path):
    v1 = mk(tmp_path / "1", {"A.md": concept("A", related=["[[B]]"]), "B.md": concept("B")})
    v2 = mk(tmp_path / "2", {"A.md": concept("A", related=["[[B]]"]), "B.md": concept("B")})
    _, r1 = run(v1)
    _, r2 = run(v2)
    assert sorted(r1.patches) == sorted(r2.patches)
    (v2 / "B.md").write_text(concept("B", label_extra="x"), encoding="utf-8")   # đổi nội dung B
    _, r3 = run(v2)
    pid = next(iter(r1.patches))
    assert r1.patches[pid].sha != "" and pid in r2.patches
    # bản vá cho B đã đổi sha256 của file, nên không còn áp dụng được bằng mã cũ
    r = apply_patches(v2, list(r1.patches.values()), {pid})
    assert r.applied == [] and "đã đổi" in r.skipped[0][1]


def test_performance_1000_notes(tmp_path):                                    # PT-1000 / A-10
    import time
    files = {}
    for i in range(1000):
        b = f"[[N{(i * 7 + 1) % 1000}]]"
        files[f"d{i % 10}/N{i}.md"] = concept(f"Nhãn {i}", broader=[b] if i % 5 else [], related=[f"[[N{(i + 1) % 1000}]]"])
    v = mk(tmp_path, files)
    t = time.perf_counter()
    scan, res = run(v)
    dt = time.perf_counter() - t
    assert len(scan.notes) == 1000 and dt < 10, f"quá chậm: {dt:.2f}s"
    print(f"PT-1000: {dt:.2f}s")


def test_two_rules_proposing_same_edit_share_one_patch(tmp_path):
    g = {"root": "wd:Q1", "nodes": {
        "wd:Q1": {"labels": {"en": "a"}, "alt": {}, "broader": [], "narrower": [], "related": ["wd:Q2"], "exact": []},
        "wd:Q2": {"labels": {"en": "b"}, "alt": {}, "broader": [], "narrower": [], "related": ["wd:Q1"], "exact": []}}}
    v = mk(tmp_path, {"A.md": concept("a", concept_id="wd:Q1", related=["[[B]]"]),
                      "B.md": concept("b", concept_id="wd:Q2", top_concept="true")})
    _, res = run(v, g)
    ids = {f.rule: f.patch_ids for f in res.findings if f.rule in ("V-09", "V-15")}
    assert ids["V-09"] == ids["V-15"] and len(res.patches) == 1           # cùng sửa B.related += [[A]]
    assert next(iter(res.patches.values())).rule == "V-09+V-15"
    diff, _ = build_diff(v, list(res.patches.values()))
    assert diff.count('+  - "[[A]]"') == 1
