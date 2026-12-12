import json

import pytest

from skospipe.resolver import resolve
from skospipe.sources import SourceConfig, make_sources
from skospipe.sources.base import safe_iri, sparql_literal
from skospipe.util import AmbiguousError, DataError, NotFoundError, UsageError

TTL = """@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix ex: <http://example.org/c/> .
ex:ai a skos:Concept ; skos:prefLabel "artificial intelligence"@en, "trí tuệ nhân tạo"@vi ;
  skos:altLabel "AI"@en ; skos:definition "machines that think"@en ;
  skos:broader ex:cs ; skos:related ex:cog ; skos:exactMatch <http://www.wikidata.org/entity/Q11660> ;
  skos:inScheme ex:scheme .
ex:cs a skos:Concept ; skos:prefLabel "computer science"@en .
ex:ml a skos:Concept ; skos:prefLabel "machine learning"@en ; skos:broader ex:ai .
ex:cog a skos:Concept ; skos:prefLabel "cognitive science"@en .
ex:nolabel a skos:Concept ; skos:broader ex:cs .
"""


def cfg(http, **kw):
    return SourceConfig(http=http, langs=["en", "vi"], **kw)


# ---------- Wikidata ----------
def test_wd_exact_resolve_single(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    c = src.resolve("artificial intelligence", "en")
    assert [x.id for x in c] == ["wd:Q11660"]


def test_wd_resolve_case_variants(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    assert [x.id for x in src.resolve("Artificial Intelligence", "en")] == ["wd:Q11660"]   # UT-RESOLVE-CASE
    assert [x.id for x in src.resolve("  trí  tuệ nhân tạo ", "vi")] == ["wd:Q11660"]


def test_wd_filters_disambiguation_and_list(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    ids = [x.id for x in src.resolve("Mercury", "en")]
    assert ids == ["wd:Q9100001", "wd:Q9100002"]        # UT-RESOLVE-FILTER: Q9100003 là trang định hướng


def test_resolver_ambiguous_raises_with_candidates(http):
    srcs = make_sources(["wikidata"], cfg(http))
    with pytest.raises(AmbiguousError) as e:
        resolve(srcs, "Mercury", "en")
    assert e.value.exit_code == 4 and len(e.value.candidates) == 2


def test_resolver_ambiguous_uses_chooser(http):
    srcs = make_sources(["wikidata"], cfg(http))
    r = resolve(srcs, "Mercury", "en", chooser=lambda cands: cands[1])
    assert r.candidate.id == "wd:Q9100002"


def test_resolver_id_bypasses_search(http, world):
    srcs = make_sources(["wikidata"], cfg(http))
    r = resolve(srcs, None, "en", "wd:Q9100002")
    assert r.candidate.label == "Mercury"
    assert not any("query.wikidata" in u for u, _ in world.calls)


def test_resolver_not_found_gives_suggestions(http):
    srcs = make_sources(["wikidata"], cfg(http))
    with pytest.raises(NotFoundError) as e:
        resolve(srcs, "machine", "en")        # không khớp chính xác nhãn nào
    assert e.value.exit_code == 2
    assert any(s["id"] == "wd:Q9000002" for s in e.value.suggestions)
    assert len(e.value.suggestions) <= 5


def test_resolver_id_not_in_sources(http):
    srcs = make_sources(["wikidata"], cfg(http))
    with pytest.raises(UsageError):
        resolve(srcs, None, "en", "dbr:Foo")


def test_wd_fetch_depth1_contents(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    g = src.fetch("wd:Q11660", "en", 1, 50)
    root = g.nodes["wd:Q11660"]
    assert root.labels["vi"] == "trí tuệ nhân tạo"
    assert root.alt["en"] == ["AI", "machine intelligence"]
    assert root.broader == ["wd:Q9000001"]
    assert "wd:Q9000999" not in root.broader                      # UT-WD: bỏ mệnh đề deprecated
    assert root.narrower == [f"wd:Q90000{n:02d}" for n in (2, 3, 4, 5, 6, 7, 8, 9, 10)]
    assert set(root.related) == {"wd:Q9000012", "wd:Q9000013"}
    assert root.same_as == ["dbr:Artificial_intelligence"]
    assert "wd:Q11862829" in root.types
    assert len(g.nodes) == 13 and not g.truncated


def test_wd_fetch_depth2_reaches_grandchildren(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    g = src.fetch("wd:Q11660", "en", 2, 50)
    assert "wd:Q9000011" in g.nodes and "wd:Q9000020" in g.nodes


def test_wd_limit_truncates_deterministically(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    g = src.fetch("wd:Q11660", "en", 1, 5)
    assert g.truncated
    assert sorted(g.nodes) == ["wd:Q11660", "wd:Q9000001", "wd:Q9000002", "wd:Q9000003", "wd:Q9000004"]
    # broader trước, rồi narrower theo mã tăng dần
    g2 = make_sources(["wikidata"], cfg(http))[0].fetch("wd:Q11660", "en", 1, 5)
    assert sorted(g2.nodes) == sorted(g.nodes)


def test_wd_missing_entity(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    g = src.fetch("wd:Q8999999", "en", 1, 10)
    assert g.nodes == {}


def test_wd_rejects_injection_ids(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    with pytest.raises(ValueError):
        src.expand(["wd:Q1 } DROP"], "en", 5, False)


def test_sparql_literal_escapes():
    assert sparql_literal('a"b\\c\nd') == 'a\\"b\\\\c\\nd'
    with pytest.raises(ValueError):
        safe_iri("http://x/<script>")


def test_resolve_term_with_quote_does_not_break(http):
    src = make_sources(["wikidata"], cfg(http))[0]
    assert src.resolve('say "hi" \\ there', "en") == []


# ---------- DBpedia ----------
def test_dbp_resolve_and_fetch(http):
    src = make_sources(["dbpedia"], cfg(http))[0]
    c = src.resolve("artificial intelligence", "en")
    assert [x.id for x in c] == ["dbr:Artificial_intelligence"]
    g = src.fetch("dbr:Artificial_intelligence", "en", 2, 50)
    root = g.nodes["dbr:Artificial_intelligence"]
    assert root.kind == "article"
    assert root.broader == ["dbr:Category:Artificial_intelligence", "dbr:Category:Cybernetics"]
    assert root.same_as == ["wd:Q11660"]
    cat = g.nodes["dbr:Category:Artificial_intelligence"]
    assert cat.kind == "category" and cat.broader == ["dbr:Category:Computer_science"]
    assert "dbr:Category:Machine_learning" in cat.narrower                  # UT-DBP: quan hệ ngược của skos:broader


def test_dbp_ambiguous(http):
    srcs = make_sources(["dbpedia"], cfg(http))
    with pytest.raises(AmbiguousError):
        resolve(srcs, "Mercury", "en")


def test_dbp_id_validation(http):
    src = make_sources(["dbpedia"], cfg(http))[0]
    with pytest.raises(ValueError):
        src.expand(["dbr:A b"], "en", 5, False)


# ---------- Local ----------
@pytest.fixture
def ttl(tmp_path):
    p = tmp_path / "my.ttl"
    p.write_text(TTL, encoding="utf-8")
    return p


def test_local_resolve_alt_and_vi(ttl):
    src = make_sources(["local"], cfg(None, local_file=ttl))[0]
    assert [c.id for c in src.resolve("AI", "en")] == ["http://example.org/c/ai"]
    assert [c.id for c in src.resolve("Trí tuệ nhân tạo", "vi")] == ["http://example.org/c/ai"]


def test_local_fetch_infers_inverse_and_scheme(ttl):
    src = make_sources(["local"], cfg(None, local_file=ttl))[0]
    g = src.fetch("http://example.org/c/ai", "en", 1, 50)
    n = g.nodes["http://example.org/c/ai"]
    assert n.broader == ["http://example.org/c/cs"]
    assert n.narrower == ["http://example.org/c/ml"]                    # suy ra từ ml skos:broader ai
    assert n.related == ["http://example.org/c/cog"]
    assert n.same_as == ["wd:Q11660"]
    assert n.in_scheme and n.source == "local" and n.retrieved_at is None


def test_local_temp_label_is_iri_tail_not_filename(ttl):
    src = make_sources(["local"], cfg(None, local_file=ttl))[0]
    g = src.fetch("http://example.org/c/nolabel", "en", 1, 5)
    n = g.nodes["http://example.org/c/nolabel"]
    assert n.temp_label and n.labels == {"und": "nolabel"}              # UT-LOCAL-LABEL


def test_local_missing_or_bad_file(tmp_path):
    with pytest.raises(DataError):
        make_sources(["local"], cfg(None, local_file=tmp_path / "none.ttl"))[0].resolve("x", "en")
    bad = tmp_path / "bad.ttl"
    bad.write_text("@prefix broken", encoding="utf-8")
    with pytest.raises(DataError):
        make_sources(["local"], cfg(None, local_file=bad))[0].resolve("x", "en")
    odd = tmp_path / "a.docx"
    odd.write_text("x")
    with pytest.raises(DataError):
        make_sources(["local"], cfg(None, local_file=odd))[0].resolve("x", "en")


def test_local_rejects_remote_jsonld_context(tmp_path):
    p = tmp_path / "r.jsonld"
    p.write_text(json.dumps({"@context": "http://example.org/ctx.json", "@id": "http://e/x"}), encoding="utf-8")
    with pytest.raises(DataError, match="@context"):                    # UT-LOCAL-CONTEXT
        make_sources(["local"], cfg(None, local_file=p))[0].resolve("x", "en")


def test_local_accepts_inline_jsonld_context(tmp_path):
    p = tmp_path / "ok.jsonld"
    p.write_text(json.dumps({
        "@context": {"skos": "http://www.w3.org/2004/02/skos/core#"},
        "@id": "http://e/x", "skos:prefLabel": {"@value": "hello", "@language": "en"}}), encoding="utf-8")
    src = make_sources(["local"], cfg(None, local_file=p))[0]
    assert [c.id for c in src.resolve("Hello", "en")] == ["http://e/x"]


def test_local_suggest(ttl):
    src = make_sources(["local"], cfg(None, local_file=ttl))[0]
    assert any("machine learning" == c.label for c in src.suggest("machin learnin", "en"))


def test_unknown_source():
    with pytest.raises(UsageError):
        make_sources(["nope"], SourceConfig())


# ---------- F-24: lỗi một truy vấn narrower không hủy cả lần chạy (UT-WD-NARROWER) ----------
def test_wd_narrower_query_failure_degrades_with_warning(world, tmp_path):
    from fakes import FakeHttpClient
    from skospipe.cache import Cache
    from skospipe.util import NetworkError

    class NoSparql(FakeHttpClient):
        def _fetch(self, url, params, headers):
            if "query.wikidata.org" in url:
                raise NetworkError("SPARQL quá thời gian")
            return super()._fetch(url, params, headers)

    src = make_sources(["wikidata"], SourceConfig(http=NoSparql(world, cache=Cache(tmp_path / "c")), langs=["en", "vi"]))[0]
    g = src.fetch("wd:Q11660", "en", 1, 50)
    root = g.nodes["wd:Q11660"]
    assert root.narrower == [] and root.broader == ["wd:Q9000001"]        # quan hệ xuôi vẫn còn
    assert g.warnings and "narrower" in g.warnings[0]


def test_dbp_narrower_query_failure_degrades_with_warning(world, tmp_path):
    from fakes import FakeHttpClient
    from skospipe.cache import Cache
    from skospipe.util import NetworkError

    class Flaky(FakeHttpClient):
        def _fetch(self, url, params, headers):
            if "skos:broader <" in params["query"] and "UNION" in params["query"]:
                raise NetworkError("hết thời gian")
            return super()._fetch(url, params, headers)

    src = make_sources(["dbpedia"], SourceConfig(http=Flaky(world, cache=Cache(tmp_path / "c")), langs=["en"]))[0]
    g = src.fetch("dbr:Artificial_intelligence", "en", 1, 50)
    assert g.nodes["dbr:Artificial_intelligence"].broader and g.warnings
