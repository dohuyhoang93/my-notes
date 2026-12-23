"""Test subsystem vault-native: iri, adapter, exporter, migrate, patcher, V-rules, aligner."""
import json
from pathlib import Path

import pytest

from skospipe import frontmatter
from skospipe.adapter import classify, reading_order
from skospipe.aligner import align_concepts
from skospipe.config import Settings, validate
from skospipe.iri import (SchemeRegistry, Scheme, load_scheme_registry, mint_iri, scheme_iri,
                          validate_identifier)
from skospipe.models import Candidate
from skospipe.patcher import apply_patches
from skospipe.util import UsageError
from skospipe.vault_checker import CheckConfig, Patch, check_vault, scan_vault
from skospipe.vault_exporter import VaultExportError, build_export, verify_export

REPO = Path(__file__).resolve().parents[1]
REG = load_scheme_registry(REPO / "schemes.yaml")


def fm_concept(name="RDF", ident="20261209160001", scheme="Computer Science", broader=None, status="growing"):
    fm = {"@context": {"schema": "https://schema.org", "skos": "http://w3.org"},
          "@type": ["schema:DefinedTerm", "skos:Concept"], "identifier": ident, "name": name,
          "skos:prefLabel": name, "skos:definition": "định nghĩa", "skos:inScheme": scheme,
          "creativeWorkStatus": status, "inLanguage": "vi"}
    if broader:
        fm["skos:broader"] = [f"[[{broader}]]"]
    return fm


# ---------------- iri ----------------
def test_iri_mint_and_validate():
    assert validate_identifier("20261209160001")
    assert validate_identifier("computer-science")
    assert not validate_identifier("Bad ID")
    assert mint_iri("concept", "20261209160001") == "urn:hoangvault:concept:20261209160001"
    assert mint_iri("document", "doc-0001", base="urn:x") == "urn:x:doc:doc-0001"
    assert scheme_iri("arts") == "urn:hoangvault:scheme:arts"
    with pytest.raises(Exception):
        mint_iri("concept", "bad id")


def test_registry_has_at_least_19_and_resolves():
    assert REG.size >= 19 and REG.inbox().id == "inbox"  # registry có thể thêm lĩnh vực; không cứng số
    assert REG.resolve("Computer Science").id == "computer-science"
    assert REG.resolve("arts").label == "Art & Aesthetics"
    assert REG.resolve("không có") is None


# ---------------- adapter ----------------
def test_classify_concept_collection_document_skip():
    assert classify(fm_concept(), "RDF", "").role == "concept"
    assert classify(None, "x", "").role == "skip"

    coll = {"@type": "schema:CollectionPage", "identifier": "20261209140201", "name": "M",
            "hasPart": ["[[B]]", "[[A]]"]}
    c = classify(coll, "M", "## Đường đọc gợi ý\n1. [[A]] → [[B]]\n\n## Khác\n")
    assert c.role == "collection" and c.model.members == ["A", "B"] and c.model.has_reading_order

    doc = {"@type": "schema:TechArticle", "identifier": "20261209140101", "name": "D",
           "about": ["RDF"], "mentions": ["[[RDF]]"]}
    d = classify(doc, "D", "")
    assert d.role == "document" and d.model.mentions == ["RDF"]


def test_reading_order_none_when_absent():
    assert reading_order("không có mục này") is None


def test_altlabel_language_tagging():
    fm = fm_concept()
    fm["skos:altLabel"] = ["Resource Description Framework", "Khung mô tả tài nguyên", "vi:nhãn việt"]
    m = classify(fm, "RDF", "").model
    assert "Resource Description Framework" in m.alt_labels["en"]
    assert "Khung mô tả tài nguyên" in m.alt_labels["vi"]
    assert "nhãn việt" in m.alt_labels["vi"]


# ---------------- exporter ----------------
def _two_concepts():
    return [classify(fm_concept("Triết học", "20260101000001", "Philosophy"), "Triết học", ""),
            classify(fm_concept("Bản thể học", "20260101000002", "Philosophy", broader="Triết học"),
                     "Bản thể học", "")]


def test_export_counts_verify_and_idempotent():
    doc, stats = build_export(_two_concepts(), REG)
    assert stats["concepts"] == 2 and stats["schemes"] == REG.size and stats["collections"] == 0
    verify_export(doc, 2, REG.size, 0)
    doc2, _ = build_export(_two_concepts(), REG)
    assert json.dumps(doc, sort_keys=True, ensure_ascii=False) == json.dumps(doc2, sort_keys=True, ensure_ascii=False)
    # inScheme + broader là IRI (dict @id)
    concept = next(n for n in doc["@graph"] if n["@id"].endswith("20260101000002"))
    assert concept["inScheme"]["@id"] == "urn:hoangvault:scheme:philosophy"
    assert concept["broader"][0]["@id"] == "urn:hoangvault:concept:20260101000001"


def test_export_blocks_missing_identifier_and_duplicate():
    no_id = classify({"@type": ["skos:Concept"], "name": "X", "skos:prefLabel": "X"}, "X", "")
    with pytest.raises(VaultExportError):
        build_export([no_id], REG)
    dup = [classify(fm_concept("A", "20260101000001"), "A", ""),
           classify(fm_concept("B", "20260101000001"), "B", "")]
    with pytest.raises(VaultExportError):
        build_export(dup, REG)


# ---------------- migrate op ----------------
def test_set_mapping_value_migrates_and_is_idempotent():
    text = ('---\n"@context":\n  schema: "https://schema.org"\n  skos: "http://w3.org"\n'
            '"@type": "schema:TechArticle"\nname: "T"\n---\nthân\n')
    op = [{"op": "set_mapping_value", "field": "@context", "key": "skos",
           "value": "http://www.w3.org/2004/02/skos/core#"}]
    new = frontmatter.apply_ops_text(text, op)
    assert 'skos: "http://www.w3.org/2004/02/skos/core#"' in new and "http://w3.org" not in new
    assert '"@type": "schema:TechArticle"' in new      # trường khác giữ nguyên
    assert frontmatter.apply_ops_text(new, op) == new  # idempotent


# ---------------- patcher deny list (AC-07) ----------------
def test_patcher_denies_readonly(tmp_path):
    src = tmp_path / "_source" / "x.md"
    src.parent.mkdir(parents=True)
    src.write_text("---\nname: x\n---\n", encoding="utf-8")
    p = Patch("P1", "_source/x.md", "V-01", "deadbeef", "d",
              [{"op": "set_scalar", "field": "prefLabel", "value": "x"}])
    res = apply_patches(tmp_path, [p], "all")
    assert res.applied == [] and res.skipped and "chỉ đọc" in res.skipped[0][1]


# ---------------- validate approve-all (AC-11) ----------------
def test_validate_approve_all_requires_yes():
    s = Settings(vault="v", apply=True, approve_all=True, yes=False)
    with pytest.raises(UsageError):
        validate(s)
    s.yes = True
    validate(s)  # không ném


# ---------------- V-rules ----------------
def test_native_rules_v22_v23(tmp_path):
    (tmp_path / "A.md").write_text(
        '---\n"@type": "skos:Concept"\nname: "A"\nskos:prefLabel: "A"\n'
        'skos:inScheme: "Unknown-ish"\ncreativeWorkStatus: "archived"\n---\nx\n', encoding="utf-8")
    cfg = CheckConfig(registry=REG)
    res = check_vault(scan_vault(tmp_path, cfg), cfg)
    rules = {f.rule for f in res.findings}
    assert "V-22" in rules   # thiếu identifier
    assert "V-23" in rules   # inScheme không thuộc registry


# ---------------- aligner ----------------
class _FakeSource:
    name = "fake"

    def resolve(self, term, lang):
        return [Candidate(id="Q1", label=f"{term} (en)", description="d", source="fake",
                          url="http://fake/Q1", exact=True)]

    def suggest(self, term, lang):
        return []

    def owns(self, cid):
        return False


def test_aligner_label_only_match_is_review_not_exact():
    """Khớp chỉ theo nhãn (mô tả ngoài 'd' không chia sẻ nội dung) KHÔNG được thành exactMatch."""
    m = classify(fm_concept("RDF"), "RDF", "").model
    findings = align_concepts([m], [_FakeSource()], lang="vi")
    assert any(f["rule"] == "ALIGN-REVIEW" for f in findings)
    assert not any(f["rule"] == "ALIGN-EXACT" for f in findings)
    assert not any("patch" in f for f in findings)
    assert all(f["severity"] == "Info" for f in findings)
    assert all("reason" in f["evidence"] for f in findings)


def test_align_wiring_adds_findings(tmp_path, monkeypatch):
    from skospipe import cli
    (tmp_path / "RDF.md").write_text(
        '---\n"@type": ["schema:DefinedTerm", "skos:Concept"]\nidentifier: "20261209160001"\n'
        'name: "RDF"\nskos:prefLabel: "RDF"\nskos:inScheme: "Computer Science"\n'
        'skos:definition: "x"\ncreativeWorkStatus: "growing"\n---\nx\n', encoding="utf-8")
    scan = scan_vault(tmp_path, CheckConfig())
    check = check_vault(scan, CheckConfig())
    monkeypatch.setattr(cli, "make_sources", lambda names, cfg: [_FakeSource()])
    cli._add_align_findings(check, scan, Settings(vault=str(tmp_path)), ("vi", "en"), tmp_path)
    assert any(f.rule.startswith("ALIGN") for f in check.findings)
    assert all("reason:" in f.suggestion for f in check.findings if f.rule.startswith("ALIGN"))


def test_v01_no_false_positive_on_native(tmp_path):
    (tmp_path / "RDF.md").write_text(
        '---\n"@type": ["schema:DefinedTerm", "skos:Concept"]\nidentifier: "20261209160001"\n'
        'name: "RDF"\nskos:prefLabel: "RDF"\n---\nx\n', encoding="utf-8")
    res = check_vault(scan_vault(tmp_path, CheckConfig()), CheckConfig())
    assert not [f for f in res.findings if f.rule == "V-01"]


def test_v01_still_fires_for_missing_legacy_prefLabel(tmp_path):
    (tmp_path / "A.md").write_text("---\ntype: concept\n---\nx\n", encoding="utf-8")
    res = check_vault(scan_vault(tmp_path, CheckConfig()), CheckConfig())
    assert [f for f in res.findings if f.rule == "V-01"]
