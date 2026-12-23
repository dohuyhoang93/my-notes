"""Hồi quy cho hai lỗi thật tìm thấy khi chạy pipeline trên vault (2026-12-23)."""
from pathlib import Path

from skospipe.vault_checker import CheckConfig, check_vault, scan_vault
from skospipe.iri import load_scheme_registry

REG = load_scheme_registry(Path(__file__).resolve().parent.parent / "schemes.yaml")


def _write(d, name, body):
    (d / f"{name}.md").write_text(body, encoding="utf-8")


def _check(d, registry=None):
    cfg = CheckConfig(registry=registry)
    return check_vault(scan_vault(d, cfg), cfg)


def test_v04_not_raised_for_native_document_with_legacy_related_key(tmp_path):
    _write(tmp_path, "Doc", '---\n"@type": "schema:TechArticle"\nidentifier: "20260101000001"\nname: "Doc"\n'
                            'genre: "Computer Science"\nrelated:\n- "[[X]]"\n---\nx\n')
    res = _check(tmp_path)
    assert not [f for f in res.findings if f.rule == "V-04"]
    assert not res.patches                       # không bao giờ vá `type: concept` lên tài liệu native


def test_v04_still_raised_for_genuine_legacy_concept(tmp_path):
    _write(tmp_path, "Old", "---\nprefLabel: Old\nbroader: []\n---\nx\n")
    assert [f for f in _check(tmp_path).findings if f.rule == "V-04"]


def _concept(name, ident, scheme, broader=""):
    b = f'skos:broader:\n- "[[{broader}]]"\n' if broader else "skos:broader: []\n"
    return (f'---\n"@type": ["schema:DefinedTerm", "skos:Concept"]\nidentifier: "{ident}"\nname: "{name}"\n'
            f'skos:prefLabel: "{name}"\nskos:inScheme: "{scheme}"\n{b}creativeWorkStatus: "growing"\n---\nx\n')


def test_v30_empty_scheme_is_info_not_warning(tmp_path):
    _write(tmp_path, "A", _concept("A", "20260101000001", "Philosophy"))
    res = _check(tmp_path, REG)
    f = next(f for f in res.findings if f.rule == "V-30" and "economics" in f.note)
    assert f.severity == "Info" and "chưa có khái niệm nào" in f.message


def test_v30_scheme_with_members_but_no_top_is_warning(tmp_path):
    _write(tmp_path, "Root", _concept("Root", "20260101000001", "Philosophy"))
    _write(tmp_path, "Kid", _concept("Kid", "20260101000002", "Mathematics", broader="Root"))
    res = _check(tmp_path, REG)
    f = next(f for f in res.findings if f.rule == "V-30" and "mathematics" in f.note)
    assert f.severity == "Warning" and "1 khái niệm nhưng 0 top concept" in f.message


def test_export_exact_note_name_beats_altlabel_ambiguity(tmp_path):
    """Hồi quy: `[[Encapsulation]]` vừa là tên note vừa là altLabel của note khác => trước đây bị bỏ cạnh."""
    from skospipe.adapter import classify
    from skospipe.vault_exporter import build_export
    import yaml

    def fm(name, ident, alt=(), broader=()):
        d = {"@type": ["schema:DefinedTerm", "skos:Concept"], "identifier": ident, "name": name,
             "skos:prefLabel": name, "skos:altLabel": list(alt), "skos:inScheme": "Philosophy",
             "skos:broader": [f"[[{b}]]" for b in broader], "skos:narrower": [], "skos:related": [],
             "creativeWorkStatus": "growing"}
        return d
    cl = [classify(fm("Encapsulation", "20260101000001", alt=["Information hiding"]), "Encapsulation", ""),
          classify(fm("Information Hiding", "20260101000002", alt=["Encapsulation"]), "Information Hiding", ""),
          classify(fm("Access Modifier", "20260101000003", broader=["Encapsulation"]), "Access Modifier", "")]
    doc, st = build_export(cl, REG)
    assert not [u for u in st["unresolved"] if u["target"] == "Encapsulation"]
    node = next(n for n in doc["@graph"] if n["@id"].endswith("20260101000003"))
    assert node["broader"][0]["@id"].endswith("20260101000001")      # trỏ đúng note tên Encapsulation


def test_export_unresolved_edges_carry_reason(tmp_path):
    from skospipe.adapter import classify
    from skospipe.vault_exporter import build_export
    d = {"@type": ["schema:DefinedTerm", "skos:Concept"], "identifier": "20260101000001", "name": "A",
         "skos:prefLabel": "A", "skos:inScheme": "Philosophy", "skos:broader": [], "skos:narrower": [],
         "skos:related": ["[[Chưa có note]]"], "creativeWorkStatus": "growing"}
    _doc, st = build_export([classify(d, "A", "")], REG)
    assert st["unresolved"] and all(u.get("reason") for u in st["unresolved"])
