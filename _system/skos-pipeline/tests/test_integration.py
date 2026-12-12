"""Integration test: chạy toàn pipeline qua CLI, đối chiếu tiêu chí nghiệm thu A-xx (đặc tả v2.0 mục 10.1).

Dữ liệu Wikidata/DBpedia là dữ liệu giả lập (tests/fakes.py). Không chứng minh được hành vi với dịch vụ thật.
"""
import hashlib
import json
import os
from pathlib import Path

import pytest
import rdflib
from rdflib.namespace import RDF, SKOS

from skospipe.cli import main

TTL = """@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix ex: <http://example.org/c/> .
ex:ai a skos:Concept ; skos:prefLabel "artificial intelligence"@en, "trí tuệ nhân tạo"@vi ;
  skos:altLabel "A.I."@en ; skos:broader ex:cs ; skos:exactMatch <http://www.wikidata.org/entity/Q11660> .
ex:cs a skos:Concept ; skos:prefLabel "computer science"@en .
"""


def cli(args, factory=None, cwd=None):
    old = os.getcwd()
    os.chdir(cwd or old)
    try:
        return main(args, factory)
    finally:
        os.chdir(old)


def tree(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(root).rglob("*")) if p.is_file()}


def types_of(n):
    t = n["@type"]
    return t if isinstance(t, list) else [t]


def is_concept(n):
    return "skos:Concept" in types_of(n)          # so khớp theo phần tử, không phải chuỗi con


def load(path):
    g = rdflib.Graph()
    g.parse(str(path), format="json-ld")
    return g


# A-01, A-02
def test_a01_a02_wikidata_graph(tmp_path, http_factory):
    assert cli(["--term", "artificial intelligence", "--non-interactive"], http_factory, tmp_path) == 0
    p = tmp_path / "_generated/skos/graphs/artificial_intelligence__Q11660.jsonld"
    doc = json.loads(p.read_text(encoding="utf-8"))
    concepts = [n for n in doc["@graph"] if is_concept(n)]
    assert len(concepts) >= 10
    for n in concepts:
        assert n["@id"] and n["prefLabel"]
        assert "schema:Thing" in types_of(n)
        assert n.get("broader") or n.get("narrower") or n.get("related")
    g = load(p)
    iris = {str(s) for s in g.subjects(RDF.type, SKOS.Concept)}
    assert "http://www.wikidata.org/entity/Q11660" in iris and not any(i.startswith("wd:") for i in iris)
    # mọi quan hệ trỏ tới một khái niệm có trong graph
    for pred in (SKOS.broader, SKOS.narrower, SKOS.related):
        for _, _, o in g.triples((None, pred, None)):
            assert str(o) in iris
    # quan hệ ngược nhất quán
    for s, _, o in g.triples((None, SKOS.broader, None)):
        assert (o, SKOS.narrower, s) in g


# A-03
def test_a03_local_turtle_and_merge_with_wikidata(tmp_path, http_factory):
    (tmp_path / "my.ttl").write_text(TTL, encoding="utf-8")
    assert cli(["--term", "artificial intelligence", "--source", "local", "--local-file", "my.ttl",
                "--non-interactive", "--offline", "--out", "only_local"], http_factory, tmp_path) == 0
    only = tmp_path / "only_local/graphs/artificial_intelligence__ai.jsonld"
    assert only.is_file() and len(load(only)) > 0
    assert cli(["--term", "artificial intelligence", "--source", "local,wikidata", "--local-file", "my.ttl",
                "--non-interactive", "--out", "merged"], http_factory, tmp_path) == 0
    doc = json.loads((tmp_path / "merged/graphs/artificial_intelligence__ai.jsonld").read_text(encoding="utf-8"))
    ai = next(n for n in doc["@graph"] if n["@id"] == "http://example.org/c/ai")
    assert ai["sourceName"] == ["local", "wikidata"]
    assert ai["prefLabel"]["en"] == "artificial intelligence" and ai["prefLabel"]["vi"] == "trí tuệ nhân tạo"
    assert "wd:Q11660" in [x["@id"] for x in ai["exactMatch"]]
    assert "A.I." in ai["altLabel"]["en"] and "AI" in ai["altLabel"]["en"]     # hợp nhất altLabel hai nguồn
    assert sum(1 for n in doc["@graph"] if is_concept(n)) >= 10


# A-04
def test_a04_dbpedia_graph_valid(tmp_path, http_factory):
    assert cli(["--term", "artificial intelligence", "--source", "dbpedia", "--non-interactive"], http_factory, tmp_path) == 0
    p = tmp_path / "_generated/skos/graphs/artificial_intelligence__Artificial_intelligence.jsonld"
    g = load(p)
    iris = {str(s) for s in g.subjects(RDF.type, SKOS.Concept)}
    assert "http://dbpedia.org/resource/Artificial_intelligence" in iris
    # độ sâu 1: cha trực tiếp của bài viết là các thể loại; thể loại "Computer science" là ông nên chưa có
    assert iris == {"http://dbpedia.org/resource/Artificial_intelligence",
                    "http://dbpedia.org/resource/Category:Artificial_intelligence",
                    "http://dbpedia.org/resource/Category:Cybernetics"}
    assert cli(["--term", "artificial intelligence", "--source", "dbpedia", "--non-interactive", "--depth", "2",
                "--out", "d2"], http_factory, tmp_path) == 0
    g2 = load(tmp_path / "d2/graphs/artificial_intelligence__Artificial_intelligence.jsonld")
    iris2 = {str(s) for s in g2.subjects(RDF.type, SKOS.Concept)}
    assert "http://dbpedia.org/resource/Category:Computer_science" in iris2


def test_dbpedia_plus_wikidata_aligned_by_same_as(tmp_path, http_factory):
    assert cli(["--term", "artificial intelligence", "--source", "dbpedia,wikidata", "--non-interactive",
                "--depth", "2"], http_factory, tmp_path) == 0
    p = next((tmp_path / "_generated/skos/graphs").glob("*.jsonld"))
    doc = json.loads(p.read_text(encoding="utf-8"))
    ids = {n["@id"] for n in doc["@graph"]}
    assert "dbr:Artificial_intelligence" in ids and "wd:Q11660" not in ids          # dbpedia ưu tiên nên giữ định danh
    root = next(n for n in doc["@graph"] if n["@id"] == "dbr:Artificial_intelligence")
    assert "wd:Q11660" in [x["@id"] for x in root["exactMatch"]] and root["sourceName"] == ["dbpedia", "wikidata"]


# A-05 + A-06 + A-07: vault đầy đủ
VAULT = {
    "Concepts/Artificial intelligence.md": '---\ntype: concept\nprefLabel:\n  en: "artificial intelligence"\nconcept_id: "wd:Q11660"\nbroader:\n  - "[[Computer science]]"\nrelated:\n  - "[[Cognitive science]]"\n---\nnội dung\n',
    "Concepts/Computer science.md": '---\ntype: concept\nprefLabel: "computer science"\nconcept_id: "wd:Q9000001"\ntop_concept: true\n---\n',
    "Concepts/Cognitive science.md": '---\ntype: concept\nprefLabel: "cognitive science"\nconcept_id: "wd:Q9000013"\ntop_concept: true\n---\n',
    "Concepts/Machine learning.md": '---\ntype: concept\nprefLabel: "machine learning"\nbroader: [[Artificial intelligence]]\n---\n',
    "Concepts/Broken.md": '---\ntype: concept\nbroader:\n  - "[[Không tồn tại]]"\n---\n',
    "Concepts/Loop A.md": '---\ntype: concept\nprefLabel: "loop a"\nbroader:\n  - "[[Loop B]]"\n---\n',
    "Concepts/Loop B.md": '---\ntype: concept\nprefLabel: "loop b"\nbroader:\n  - "[[Loop A]]"\n---\n',
    "Daily/2026-12-12.md": "hôm nay đọc về [[Artificial intelligence]]\n",
    "Plain.md": "không frontmatter\n",
}


@pytest.fixture
def vault(tmp_path):
    v = tmp_path / "vault"
    for rel, t in VAULT.items():
        p = v / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8")
    return v


def test_a05_a06_detection_without_apply_leaves_vault_untouched(tmp_path, vault, http_factory):
    before = tree(vault)
    rc = cli(["--vault", str(vault), "--term", "artificial intelligence", "--non-interactive",
              "--jsonld-dir", str(tmp_path / "ext")], http_factory, tmp_path)
    assert rc == 0
    after = tree(vault)
    new = {k for k in after if k not in before}
    assert {k for k in before if after.get(k) != before[k]} == set()              # A-06: file cũ không đổi
    assert all(k.startswith("_generated/skos/") for k in new)                      # chỉ thêm báo cáo + diff
    rep = json.loads((vault / "_generated/skos/reports/validation.json").read_text(encoding="utf-8"))
    by = {}
    for f in rep["findings"]:
        by.setdefault(f["rule"], []).append(f["note"])
    assert by["V-01"] == ["Concepts/Broken.md"]
    assert by["V-05"] == ["Concepts/Broken.md"]
    assert by["V-07"] == ["Concepts/Loop A.md"]                                   # đúng một vòng, báo ở nút đầu theo thứ tự
    v07 = next(f for f in rep["findings"] if f["rule"] == "V-07")
    assert "Loop A.md" in v07["message"] and "Loop B.md" in v07["message"]
    assert by["V-12"] == ["Concepts/Machine learning.md"]
    assert by["V-09"] == ["Concepts/Artificial intelligence.md"]                  # related một chiều
    # ghép được 4 note: 3 bằng concept_id, và "Machine learning" bằng nhãn duy nhất (không có concept_id)
    assert rep["vault"]["matched_to_graph"] == 4
    missing = {m["id"] for m in rep["missing_in_vault"]}
    assert "wd:Q9000002" not in missing                                           # ML đã có note
    assert {"wd:Q9000012", "wd:Q9000003"} <= missing                              # intelligent agent, computer vision chưa có
    assert not [f for f in rep["findings"] if f["note"] == "Plain.md"]
    md = (vault / "_generated/skos/reports/validation.md").read_text(encoding="utf-8")
    import re
    assert "[[" not in re.sub(r"`[^`\n]*`", "", md)      # chỉ còn wikilink bên trong code span


def test_a07_apply_changes_only_expected_fields(tmp_path, vault, http_factory):
    args = ["--vault", str(vault), "--term", "artificial intelligence", "--non-interactive",
            "--jsonld-dir", str(tmp_path / "ext")]
    assert cli(args, http_factory, tmp_path) == 0
    patches = json.loads((vault / "_generated/skos/patches/patches.json").read_text(encoding="utf-8"))["patches"]
    want = [p["id"] for p in patches if set(p["rule"].split("+")) & {"V-09", "V-12"}]
    assert want
    before = {rel: (vault / rel).read_text(encoding="utf-8") for rel in VAULT}
    assert cli([*args, "--apply", "--approve", ",".join(want)], http_factory, tmp_path) == 0
    changed = {rel for rel in VAULT if (vault / rel).read_text(encoding="utf-8") != before[rel]}
    assert changed == {"Concepts/Machine learning.md", "Concepts/Cognitive science.md"}
    ml = (vault / "Concepts/Machine learning.md").read_text(encoding="utf-8")
    assert ml == before["Concepts/Machine learning.md"].replace("broader: [[Artificial intelligence]]",
                                                                 'broader: ["[[Artificial intelligence]]"]')
    cog = (vault / "Concepts/Cognitive science.md").read_text(encoding="utf-8")
    assert cog == before["Concepts/Cognitive science.md"].replace(
        "top_concept: true\n", 'top_concept: true\nrelated:\n  - "[[Artificial intelligence]]"\n')
    # chạy lại: các lỗi đã vá biến mất
    assert cli(args, http_factory, tmp_path) == 0
    rep = json.loads((vault / "_generated/skos/reports/validation.json").read_text(encoding="utf-8"))
    assert not {"V-09", "V-12"} & {f["rule"] for f in rep["findings"]}


# A-08
def test_a08_rerun_is_byte_identical_including_reports(tmp_path, vault, http_factory):
    args = ["--vault", str(vault), "--term", "artificial intelligence", "--non-interactive", "--turtle"]
    assert cli(args, http_factory, tmp_path) == 0
    first = tree(vault / "_generated")
    assert cli(args, http_factory, tmp_path) == 0
    assert tree(vault / "_generated") == first
    assert any(k.endswith(".ttl") for k in first)


def test_a08_identical_between_cold_and_warm_cache(tmp_path, http_factory):
    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir(); b.mkdir()
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--depth", "2"], http_factory, a) == 0
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--depth", "2"], http_factory, b) == 0
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--depth", "2", "--out", "again"],
               http_factory, a) == 0
    g1 = (a / "_generated/skos/graphs/artificial_intelligence__Q11660.jsonld").read_bytes()
    assert g1 == (b / "_generated/skos/graphs/artificial_intelligence__Q11660.jsonld").read_bytes()
    assert g1 == (a / "again/graphs/artificial_intelligence__Q11660.jsonld").read_bytes()


# A-09 chạy thật chặn socket
def test_a09_offline_blocks_socket_even_for_uncached_term(tmp_path, monkeypatch, capsys):
    import socket

    def boom(*a, **k):
        raise AssertionError("offline mà mở socket")

    monkeypatch.setattr(socket.socket, "connect", boom)
    rc = cli(["--term", "artificial intelligence", "--offline", "--non-interactive"], cwd=tmp_path)
    assert rc == 3


# giới hạn, độ sâu, truncated
def test_limit_and_truncation_flow_through_to_index_and_report(tmp_path, http_factory):
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--limit", "5"], http_factory, tmp_path) == 0
    idx = json.loads((tmp_path / "_generated/skos/index.json").read_text(encoding="utf-8"))
    run = idx["runs"][0]
    assert run["concepts"] == 5 and run["truncated"] is True and run["stale"] is False
    g = load(tmp_path / "_generated/skos/graphs/artificial_intelligence__Q11660.jsonld")
    iris = {str(s) for s in g.subjects(RDF.type, SKOS.Concept)}
    for pred in (SKOS.broader, SKOS.narrower, SKOS.related):
        for _, _, o in g.triples((None, pred, None)):
            assert str(o) in iris


def test_stale_cache_flagged_end_to_end(tmp_path, world):
    from fakes import FakeHttpClient
    from skospipe.util import NetworkError

    state = {"down": False}

    class Flaky(FakeHttpClient):
        def _fetch(self, url, params, headers):
            if state["down"]:
                raise NetworkError("mất mạng")
            return super()._fetch(url, params, headers)

    f = lambda c, s: Flaky(world, cache=c)
    assert cli(["--term", "artificial intelligence", "--non-interactive"], f, tmp_path) == 0
    state["down"] = True
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--refresh"], f, tmp_path) == 0   # F-20
    run = json.loads((tmp_path / "_generated/skos/index.json").read_text(encoding="utf-8"))["runs"][0]
    assert run["stale"] is True


def test_schema_types_and_turtle_exported(tmp_path, http_factory):
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--turtle"], http_factory, tmp_path) == 0
    ttl = rdflib.Graph().parse(str(tmp_path / "_generated/skos/graphs/artificial_intelligence__Q11660.ttl"), format="turtle")
    S = rdflib.Namespace("https://schema.org/")
    ai = rdflib.URIRef("http://www.wikidata.org/entity/Q11660")
    assert {(ai, RDF.type, S.Thing), (ai, RDF.type, S.Intangible), (ai, RDF.type, SKOS.Concept)} <= set(ttl)
    assert (rdflib.URIRef("http://www.wikidata.org/entity/Q9000012"), RDF.type, S.Intangible) not in ttl


def test_gitignore_warning_end_to_end(tmp_path, http_factory, capsys):
    import subprocess
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--check-gitignore"], http_factory, tmp_path) == 0
    assert "chưa bị .gitignore" in capsys.readouterr().err
    (tmp_path / ".gitignore").write_text("_generated/\n.skos-cache/\n", encoding="utf-8")
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--check-gitignore"], http_factory, tmp_path) == 0
    assert "CẢNH BÁO" not in capsys.readouterr().err


def test_vault_with_1000_notes_end_to_end(tmp_path, http_factory):                 # A-10
    import time
    v = tmp_path / "big"
    for i in range(1000):
        p = v / f"d{i % 10}" / f"N{i}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f'---\ntype: concept\nprefLabel: "Nhãn {i}"\nbroader:\n  - "[[N{(i * 7 + 1) % 1000}]]"\n---\nx [[N{i + 1}]]\n', encoding="utf-8")
    t = time.perf_counter()
    assert cli(["--vault", str(v)], http_factory, tmp_path) == 0
    dt = time.perf_counter() - t
    assert dt < 10, f"{dt:.2f}s"
    rep = json.loads((v / "_generated/skos/reports/validation.json").read_text(encoding="utf-8"))
    assert rep["vault"]["notes_scanned"] == 1000


def test_graph_option_checks_vault_against_exported_graph_without_network(tmp_path, http_factory, world):
    """--graph dùng graph đã xuất ở nơi khác; không truy xuất lại, không gọi mạng."""
    assert cli(["--term", "artificial intelligence", "--non-interactive", "--out", "elsewhere"], http_factory, tmp_path) == 0
    graph = tmp_path / "elsewhere/graphs/artificial_intelligence__Q11660.jsonld"
    v = tmp_path / "vault"
    v.mkdir()
    (v / "AI.md").write_text('---\ntype: concept\nprefLabel: "ai"\nconcept_id: "wd:Q11660"\n---\n', encoding="utf-8")
    n = len(world.calls)
    assert cli(["--vault", str(v), "--graph", str(graph), "--out", str(tmp_path / "vout")], http_factory, tmp_path) == 0
    assert len(world.calls) == n
    rep = json.loads((tmp_path / "vout/reports/validation.json").read_text(encoding="utf-8"))
    assert rep["vault"]["graph_checked"] and rep["vault"]["matched_to_graph"] == 1
    assert rep["graph"]["concepts"] == 13 and len(rep["missing_in_vault"]) == 12
    assert rep["graph_file"].endswith("artificial_intelligence__Q11660.jsonld")


def test_graph_option_missing_file_exit65(tmp_path):
    assert cli(["--vault", str(tmp_path), "--graph", str(tmp_path / "none.jsonld")], cwd=tmp_path) == 65
