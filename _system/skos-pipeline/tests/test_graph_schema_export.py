import json

import pytest
import rdflib
from rdflib.namespace import RDF, SKOS

from skospipe.exporter import CONTEXT, ExportError, export, load_graph_jsonld, to_jsonld, verify_roundtrip
from skospipe.fetcher import fetch_all
from skospipe.graph_builder import build_graph, find_cycles
from skospipe.models import RawGraph, RawNode
from skospipe.resolver import resolve
from skospipe.schema_mapper import DEFAULT_ALLOWED, SchemaVocabError, load_vocab, map_types
from skospipe.sources import SourceConfig, make_sources


def N(id, label=None, src="wikidata", **kw):
    n = RawNode(id=id, source=src, labels={"en": label or id}, **kw)
    return n


def RG(*nodes, src="wikidata", root=None):
    return RawGraph(source=src, root=root or nodes[0].id, nodes={n.id: n for n in nodes})


def build(raws, limit=50, root=None):
    return build_graph(raws, "t", "en", root or next(iter(raws[0].nodes)), limit)


# ---------- graph builder ----------
def test_inverse_relations_are_materialized():
    g = build([RG(N("a", broader=["b"]), N("b"), N("c", related=["a"]))])
    assert g.concepts["b"].narrower == {"a"}
    assert g.concepts["a"].related == {"c"}


def test_edges_to_unknown_nodes_dropped_and_counted():
    g = build([RG(N("a", broader=["zzz"], related=["a"]))])
    assert g.concepts["a"].broader == set() and g.dropped_edges == 2     # cạnh ra ngoài + vòng tự trỏ


def test_limit_keeps_root_and_nearest_deterministically():
    nodes = [N("r", narrower=[f"n{i}" for i in range(10)])] + [N(f"n{i}") for i in range(10)]
    g = build([RG(*nodes)], limit=4, root="r")
    assert g.truncated and sorted(g.concepts) == ["n0", "n1", "n2", "r"]
    for c in g.concepts.values():                       # UT-GRAPH-LIMIT: không còn cạnh tới nút bị cắt
        assert (c.broader | c.narrower | c.related) <= set(g.concepts)


def test_cycle_detected_and_edges_kept():
    g = build([RG(N("a", broader=["b"]), N("b", broader=["c"]), N("c", broader=["a"]), N("d", broader=["a"]))])
    assert g.cycles == [["a", "b", "c"]]
    assert g.concepts["a"].broader == {"b"}
    assert any(c["code"] == "K-02" for c in g.conflicts)


def test_cycle_detection_handles_deep_chain_without_recursion():
    nodes = {f"n{i}": {f"n{i+1}"} for i in range(5000)}
    nodes["n5000"] = {"n0"}

    class C:
        def __init__(self, b):
            self.broader = b

    cyc = find_cycles({k: C(v) for k, v in nodes.items()})
    assert len(cyc) == 1 and len(cyc[0]) == 5001


def test_self_loop_removed():
    g = build([RG(N("a", broader=["a"]))])
    assert g.concepts["a"].broader == set()


def test_related_overlapping_hierarchy_dropped_s27():
    g = build([RG(N("a", broader=["b"]), N("b", broader=["c"]), N("c", related=["a"]), N("x", related=["b"]))],
              root="a")
    assert "a" not in g.concepts["c"].related            # tổ tiên gián tiếp
    assert g.dropped_related == [["a", "c"]]
    assert g.concepts["x"].related == {"b"}


def test_label_fallback_chain():
    n = RawNode(id="wd:Q5", source="wikidata")
    g = build([RG(n)])
    assert g.concepts["wd:Q5"].labels == {"und": "Q5"} and g.concepts["wd:Q5"].label_fallback
    assert any("không có nhãn" in w for w in g.warnings)


def test_merge_same_as_priority_and_exact_match():
    local = RG(N("http://ex/ai", "AI local", src="local", same_as=["wd:Q1"], broader=["http://ex/cs"]),
               N("http://ex/cs", "cs local", src="local"), src="local")
    wd = RG(N("wd:Q1", "AI wikidata", broader=["wd:Q2"], alt={"en": ["A.I."]}, definitions={"en": "d"}),
            N("wd:Q2", "cs wikidata", same_as=["http://ex/cs"]), src="wikidata")
    g = build_graph([local, wd], "t", "en", "http://ex/ai", 50)
    assert sorted(g.concepts) == ["http://ex/ai", "http://ex/cs"]       # local ưu tiên định danh
    ai = g.concepts["http://ex/ai"]
    assert ai.labels["en"] == "AI local"
    assert ai.exact_match == {"wd:Q1"}
    assert ai.alt["en"] == ["A.I."] and ai.definitions["en"] == "d"
    assert ai.broader == {"http://ex/cs"}
    assert {c["code"] for c in g.conflicts} == {"K-01"}                 # nhãn khác nhau giữa hai nguồn
    assert ai.sources == {"local", "wikidata"}


def test_merge_does_not_merge_by_label_alone():
    a = RG(N("wd:Q1", "same label"), src="wikidata")
    b = RG(N("dbr:X", "same label", src="dbpedia"), src="dbpedia")
    g = build_graph([a, b], "t", "en", "wd:Q1", 50)
    assert len(g.concepts) == 2                                         # UT-MERGE: không ghép theo nhãn


def test_merge_conflict_when_cycle_created_across_sources():
    a = RG(N("wd:Q1", broader=["wd:Q2"]), N("wd:Q2"), src="wikidata")
    b = RG(N("wd:Q2", src="local", broader=["wd:Q1"]), N("wd:Q1", src="local"), src="local")
    g = build_graph([a, b], "t", "en", "wd:Q1", 50)
    assert g.cycles == [["wd:Q1", "wd:Q2"]]


def test_temp_label_replaced_by_real_label():
    t = RawNode(id="http://ex/x", source="local", labels={"und": "x"}, temp_label=True, same_as=["wd:Q9"])
    w = N("wd:Q9", "real")
    g = build_graph([RG(t, src="local"), RG(w)], "t", "en", "http://ex/x", 50)
    assert g.concepts["http://ex/x"].labels == {"en": "real"}


def test_build_is_deterministic(world, http):
    srcs = make_sources(["wikidata"], SourceConfig(http=http, langs=["en", "vi"]))
    res = resolve(srcs, "artificial intelligence", "en")
    raws, _ = fetch_all(srcs, res, "en", 2, 50)
    a = json.dumps(to_jsonld(build_graph(raws, "t", "en", res.candidate.id, 50), map_types(build_graph(raws, "t", "en", res.candidate.id, 50))), sort_keys=True)
    b = json.dumps(to_jsonld(build_graph(raws, "t", "en", res.candidate.id, 50), map_types(build_graph(raws, "t", "en", res.candidate.id, 50))), sort_keys=True)
    assert a == b


def test_fetch_all_aligns_supplement_by_same_as(http):
    cfg = SourceConfig(http=http, langs=["en", "vi"])
    srcs = make_sources(["wikidata", "dbpedia"], cfg)
    res = resolve(srcs, "artificial intelligence", "en")
    raws, conflicts = fetch_all(srcs, res, "en", 1, 50)
    assert [r.source for r in raws] == ["wikidata", "dbpedia"] and not conflicts
    g = build_graph(raws, "ai", "en", res.candidate.id, 50)
    assert g.root == "wd:Q11660"
    assert "dbr:Artificial_intelligence" in g.concepts["wd:Q11660"].exact_match    # hợp nhất theo sameAs
    assert "dbr:Artificial_intelligence" not in g.concepts


def test_fetch_all_unalignable_supplement_gives_k03(http, tmp_path):
    ttl = tmp_path / "x.ttl"
    ttl.write_text('@prefix skos: <http://www.w3.org/2004/02/skos/core#> . <http://e/a> skos:prefLabel "hello"@en .',
                   encoding="utf-8")
    cfg = SourceConfig(http=http, langs=["en"], local_file=ttl)
    srcs = make_sources(["local", "wikidata"], cfg)
    res = resolve(srcs, "hello", "en")
    raws, conflicts = fetch_all(srcs, res, "en", 1, 10)
    assert len(raws) == 1 and conflicts[0]["code"] == "K-03"


# ---------- schema mapper ----------
def _g(http, depth=1):
    srcs = make_sources(["wikidata"], SourceConfig(http=http, langs=["en", "vi"]))
    res = resolve(srcs, "artificial intelligence", "en")
    raws, _ = fetch_all(srcs, res, "en", depth, 50)
    return build_graph(raws, "artificial intelligence", "en", res.candidate.id, 50)


def test_schema_default_thing_and_abstract(http):
    g = _g(http)
    t = map_types(g)
    assert t["wd:Q11660"] == ["skos:Concept", "schema:Thing", "schema:Intangible"]     # P31 = academic discipline (hạt giống)
    assert t["wd:Q9000002"] == ["skos:Concept", "schema:Thing", "schema:Intangible"]   # tổ tiên trừu tượng
    assert t["wd:Q9000012"] == ["skos:Concept", "schema:Thing"]


def test_schema_defined_term_for_scheme_member():
    g = build([RG(N("http://e/a", src="local", in_scheme=["http://e/s"]))])
    t = map_types(g)
    assert t["http://e/a"] == ["skos:Concept", "schema:Thing", "schema:Intangible", "schema:DefinedTerm"]


def test_schema_unknown_type_rejected():
    g = build([RG(N("a"))])
    with pytest.raises(SchemaVocabError):
        map_types(g, allowed=frozenset({"Intangible"}))           # thiếu Thing


def test_default_allowed_has_core_types():
    assert {"Thing", "Intangible", "DefinedTerm", "Person"} <= DEFAULT_ALLOWED


def test_load_vocab_jsonld(tmp_path):
    p = tmp_path / "v.jsonld"
    p.write_text(json.dumps({"@graph": [{"@id": "schema:Thing", "@type": "rdfs:Class"},
                                        {"@id": "schema:name", "@type": "rdf:Property"},
                                        {"@id": "https://schema.org/Person", "@type": ["rdfs:Class"]}]}), encoding="utf-8")
    assert load_vocab(p) == frozenset({"Thing", "Person"})


# ---------- exporter ----------
def test_export_roundtrip_iris_correct(http, tmp_path):
    g = _g(http)
    r = export(g, map_types(g), tmp_path / "g", tmp_path / "i.json", ["wikidata"], turtle=True)
    gr = rdflib.Graph().parse(str(r.graph_path), format="json-ld")
    concepts = {str(s) for s in gr.subjects(RDF.type, SKOS.Concept)}
    assert "http://www.wikidata.org/entity/Q11660" in concepts and len(concepts) == 13
    assert not any(c.startswith("wd:") for c in concepts)                # C-13: tiền tố được mở rộng đúng
    ttl = rdflib.Graph().parse(str(r.ttl_path), format="turtle")
    assert len(ttl) == len(gr)


def test_export_labels_languages_and_scheme(http, tmp_path):
    g = _g(http)
    r = export(g, map_types(g), tmp_path / "g", tmp_path / "i.json", ["wikidata"])
    doc = json.loads(r.graph_path.read_text(encoding="utf-8"))
    ai = next(n for n in doc["@graph"] if n["@id"] == "wd:Q11660")
    assert ai["prefLabel"] == {"en": "artificial intelligence", "vi": "trí tuệ nhân tạo"}
    assert ai["altLabel"]["en"] == ["AI", "machine intelligence"]
    assert ai["inScheme"].startswith("urn:skospipe:scheme:artificial_intelligence__Q11660")
    scheme = doc["@graph"][0]
    assert scheme["@type"] == "skos:ConceptScheme" and scheme["hasTopConcept"] == [{"@id": "wd:Q11660"}]
    assert doc["@context"] == CONTEXT


def test_export_each_concept_has_id_label_and_relation(http, tmp_path):
    g = _g(http)
    doc = to_jsonld(g, map_types(g))
    for n in doc["@graph"][1:]:
        assert n["@id"] and n["prefLabel"]
        assert n.get("broader") or n.get("narrower") or n.get("related")


def test_export_is_byte_identical_on_rerun(http, tmp_path):
    g = _g(http)
    r1 = export(g, map_types(g), tmp_path / "g", tmp_path / "i.json", ["wikidata"])
    b1, i1 = r1.graph_path.read_bytes(), r1.index_path.read_bytes()
    r2 = export(_g(http), map_types(_g(http)), tmp_path / "g", tmp_path / "i.json", ["wikidata"])
    assert r2.graph_path.read_bytes() == b1 and r2.index_path.read_bytes() == i1


def test_index_upserts_not_duplicates_and_sorted(http, tmp_path):
    g = _g(http)
    export(g, map_types(g), tmp_path / "g", tmp_path / "i.json", ["wikidata"])
    g2 = build([RG(N("wd:Q1", "zeta"))])
    g2.term = "zeta"
    export(g2, map_types(g2), tmp_path / "g", tmp_path / "i.json", ["wikidata"])
    export(g, map_types(g), tmp_path / "g", tmp_path / "i.json", ["wikidata"])
    runs = json.loads((tmp_path / "i.json").read_text(encoding="utf-8"))["runs"]
    assert [r["graph_file"] for r in runs] == ["g/artificial_intelligence__Q11660.jsonld", "g/zeta__Q1.jsonld"]


def test_corrupt_index_backed_up(http, tmp_path):
    (tmp_path / "i.json").write_text("{hỏng", encoding="utf-8")
    g = _g(http)
    export(g, map_types(g), tmp_path / "g", tmp_path / "i.json", ["wikidata"])
    assert (tmp_path / "i.json.bad").exists()
    assert json.loads((tmp_path / "i.json").read_text(encoding="utf-8"))["runs"]


def test_verify_roundtrip_detects_bad_iri(http):
    g = _g(http)
    doc = to_jsonld(g, map_types(g))
    doc["@context"] = {k: v for k, v in doc["@context"].items() if k != "wd"}
    with pytest.raises(ExportError):
        verify_roundtrip(doc, g)


def test_export_refuses_forbidden_dir(http, tmp_path):
    from skospipe.util import UsageError
    g = _g(http)
    with pytest.raises(UsageError):
        export(g, map_types(g), tmp_path / ".obsidian" / "g", tmp_path / "i.json", ["wikidata"])


def test_load_graph_jsonld(http, tmp_path):
    g = _g(http)
    r = export(g, map_types(g), tmp_path / "g", tmp_path / "i.json", ["wikidata"])
    d = load_graph_jsonld(r.graph_path)
    assert d["root"] == "wd:Q11660" and len(d["nodes"]) == 13
    assert d["nodes"]["wd:Q11660"]["labels"]["vi"] == "trí tuệ nhân tạo"
    assert "wd:Q9000002" in d["nodes"]["wd:Q11660"]["narrower"]


def test_json_output_keys_are_sorted_at_every_level(http, tmp_path):          # đặc tả 2.4
    g = _g(http)
    r = export(g, map_types(g), tmp_path / "g", tmp_path / "i.json", ["wikidata"])

    def check(node, where):
        if isinstance(node, dict):
            assert list(node) == sorted(node), f"khóa chưa sắp xếp tại {where}: {list(node)}"
            for k, v in node.items():
                check(v, f"{where}/{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node):
                check(v, f"{where}[{i}]")

    check(json.loads(r.graph_path.read_text(encoding="utf-8")), "graph")
    check(json.loads(r.index_path.read_text(encoding="utf-8")), "index")
