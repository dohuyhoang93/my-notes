"""Aligner: mọi kết cục phải thành finding kèm lý do; khớp chỉ-theo-nhãn không được coi là cùng nghĩa."""
from skospipe.aligner import align_concepts
from skospipe.models import Candidate
from skospipe.util import NetworkError
from skospipe.vault_model import ConceptModel


def _c(name, definition="", alt=None):
    return ConceptModel(rel=f"{name}.md", name=name, pref_label={"vi": name},
                        alt_labels={"en": list(alt or [])}, definition={"vi": definition} if definition else {})


class _Src:
    """Nguồn giả: script theo nhãn. Giá trị là list Candidate, hoặc một Exception để ném."""
    name = "fake"

    def __init__(self, table):
        self.table, self.calls = table, []

    def resolve(self, term, lang):
        self.calls.append(term)
        v = self.table.get(term, [])
        if isinstance(v, Exception):
            raise v
        return v

    def suggest(self, term, lang):
        return []

    def owns(self, cid):
        return False


def _cand(i, label, desc, exact=True):
    return Candidate(id=i, label=label, description=desc, source="fake", url=f"http://x/{i}", exact=exact)


def _rules(fs):
    return [f["rule"] for f in fs]


def test_every_finding_carries_a_reason():
    src = _Src({"A": [_cand("Q1", "A", "xxxx")]})
    fs = align_concepts([_c("A"), _c("B")], [src], lang="vi")
    assert all(f["evidence"].get("reason") for f in fs)


def test_wikidata_ontology_case_label_only_is_not_exact():
    """Ca thật: 'bản thể học' khớp mục tin học (specification of a conceptualization)."""
    note = _c("Bản thể học", "Nhánh triết học nghiên cứu bản chất của tồn tại và các phạm trù cơ bản của hiện hữu")
    src = _Src({"Bản thể học": [_cand("wd:Q324254", "bản thể học", "specification of a conceptualization")]})
    fs = align_concepts([note], [src], lang="vi")
    assert "ALIGN-REVIEW" in _rules(fs) and "ALIGN-EXACT" not in _rules(fs)
    assert not any("patch" in f for f in fs)
    msg = next(f["message"] for f in fs if f["rule"] == "ALIGN-REVIEW")
    assert "specification of a conceptualization" in msg and "CHƯA xác nhận" in msg


def test_exact_requires_corroboration_and_proposes_patch():
    note = _c("RDF", "Resource description framework: mô hình dữ liệu dạng bộ ba cho description của resource",
              alt=["Resource Description Framework"])
    src = _Src({"RDF": [_cand("wd:Q54872", "RDF", "framework for describing resource data as triples")]})
    fs = align_concepts([note], [src], lang="vi")
    exact = [f for f in fs if f["rule"] == "ALIGN-EXACT"]
    assert len(exact) == 1 and exact[0]["patch"]["field"] == "skos:exactMatch"
    assert exact[0]["evidence"]["shared_terms"]


def test_alt_label_only_proposed_after_confirmed_match():
    note = _c("RDF", "x")
    src = _Src({"RDF": [_cand("Q1", "Different Name", "unrelated words only")]})
    assert "ALIGN-ALT" not in _rules(align_concepts([note], [src], lang="vi"))


def test_not_found_is_info_with_reason_not_silent():
    fs = align_concepts([_c("Không có")], [_Src({})], lang="vi")
    f = next(f for f in fs if f["rule"] == "ALIGN-NONE")
    assert f["severity"] == "Info" and "không-tìm-thấy" in f["evidence"]["reason"]


def test_ambiguous_is_warning_listing_candidates():
    src = _Src({"X": [_cand("Q1", "X", "first meaning"), _cand("Q2", "X", "second meaning")]})
    f = next(f for f in align_concepts([_c("X")], [src], lang="vi") if f["rule"] == "ALIGN-AMBIG")
    assert f["severity"] == "Warning" and "Q1" in f["message"] and "Q2" in f["message"]


def test_network_error_is_warning_and_aborts_early():
    names = [f"N{i:02d}" for i in range(10)]
    src = _Src({n: NetworkError("HTTP 429") for n in names})
    fs = align_concepts([_c(n) for n in names], [src], lang="vi")
    assert _rules(fs).count("ALIGN-NET") == 3            # dừng sau 3 lỗi liên tiếp
    abort = next(f for f in fs if f["rule"] == "ALIGN-ABORT")
    assert abort["severity"] == "Warning" and "7 concept còn lại" in abort["message"]
    assert len(src.calls) == 3                            # không dội tiếp vào nguồn đang lỗi


def test_isolated_network_failure_does_not_abort():
    src = _Src({"A": NetworkError("timeout"), "B": [_cand("Q2", "B", "zzzz")], "C": NetworkError("timeout")})
    fs = align_concepts([_c("A"), _c("B"), _c("C")], [src], lang="vi")
    assert "ALIGN-ABORT" not in _rules(fs) and _rules(fs).count("ALIGN-NET") == 2
    assert "ALIGN-REVIEW" in _rules(fs)


def test_unexpected_exception_is_reported_not_swallowed():
    class Boom(_Src):
        def resolve(self, term, lang):
            raise KeyError("boom")
    f = next(f for f in align_concepts([_c("A")], [Boom({})], lang="vi") if f["rule"] == "ALIGN-ERR")
    assert "KeyError" in f["message"] and f["severity"] == "Warning"


def test_two_concepts_same_target_conflict():
    same = [_cand("wd:Q324254", "ontology", "specification of a conceptualization")]
    src = _Src({"Bản thể học": same, "Ontology (tin học)": same})
    fs = align_concepts([_c("Bản thể học"), _c("Ontology (tin học)")], [src], lang="vi")
    conflicts = [f for f in fs if f["rule"] == "ALIGN-CONFLICT"]
    assert len(conflicts) == 2 and all(f["severity"] == "Warning" for f in conflicts)


def test_summary_counts_every_outcome():
    src = _Src({"A": [_cand("Q1", "A", "zzzz")], "B": NetworkError("x")})
    fs = align_concepts([_c("A"), _c("B"), _c("C")], [src], lang="vi")
    s = next(f for f in fs if f["rule"] == "ALIGN-SUMMARY")["message"]
    assert "review=1" in s and "network=1" in s and "none=1" in s


def test_strict_promotes_proposals_but_not_info_none():
    src = _Src({"A": [_cand("Q1", "A", "zzzz")]})
    fs = align_concepts([_c("A"), _c("Z")], [src], lang="vi", strict=True)
    assert next(f for f in fs if f["rule"] == "ALIGN-REVIEW")["severity"] == "Warning"
    assert next(f for f in fs if f["rule"] == "ALIGN-NONE")["severity"] == "Info"


def test_http_429_widens_request_spacing(monkeypatch):
    """Sau HTTP 429, khoảng cách giữa các yêu cầu phải tăng (không chỉ chờ rồi dội tiếp cùng nhịp)."""
    import requests
    from skospipe.http import HttpClient

    class R:
        def __init__(self, code): self.status_code, self.headers = code, {}
        def close(self): pass
        def iter_content(self, n): yield b"{}"

    codes = iter([429, 429, 200])

    class S:
        def get(self, *a, **k): return R(next(codes))

    c = HttpClient(retries=3, min_interval=0.2, sleep=lambda s: None)
    c._session = S()
    assert c._fetch("http://x", None, None) == {}
    assert c.min_interval >= 2.0 and c.stats.rate_limited == 2


def test_missing_requests_gives_clear_error_and_aborts_align():
    from skospipe.util import UsageError

    class Cfg(_Src):
        def resolve(self, term, lang):
            raise UsageError("Thiếu thư viện `requests`")
    fs = align_concepts([_c("A"), _c("B"), _c("C")], [Cfg({})], lang="vi")
    assert _rules(fs).count("ALIGN-ERR") == 1 and "ALIGN-ABORT" in _rules(fs)


def test_ambiguous_lists_all_candidates_in_evidence_not_only_five():
    src = _Src({"X": [_cand(f"Q{i}", "X", f"meaning {i}") for i in range(1, 9)]})
    f = next(f for f in align_concepts([_c("X")], [src], lang="vi") if f["rule"] == "ALIGN-AMBIG")
    assert len(f["evidence"]["candidates"]) == 8 and "3 mục nữa" in f["message"]


def test_truncated_source_is_flagged_in_ambiguous_finding():
    from skospipe.util import AmbiguousError

    class Cap(_Src):
        def resolve(self, term, lang):
            e = AmbiguousError("x", [{"id": "Q1", "description": "a"}, {"id": "Q2", "description": "b"}])
            e.truncated = True
            raise e
    f = next(f for f in align_concepts([_c("X")], [Cap({})], lang="vi") if f["rule"] == "ALIGN-AMBIG")
    assert "CHẠM MỨC TRẦN" in f["message"]


def test_resolver_warns_when_source_hits_cap():
    from skospipe.resolver import resolve
    from skospipe.util import AmbiguousError
    import pytest

    class Cap(_Src):
        last_truncated = True
        def resolve(self, term, lang):
            return [_cand("Q1", "X", "a"), _cand("Q2", "X", "b")]
    with pytest.raises(AmbiguousError) as ei:
        resolve([Cap({})], "X", "vi", chooser=None)
    assert ei.value.truncated and "CHẠM MỨC TRẦN" in str(ei.value)
