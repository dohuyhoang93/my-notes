import json
import os
import socket

import pytest

from skospipe.cache import Cache
from skospipe.http import HttpClient
from skospipe.util import (NetworkError, UsageError, check_output_path, compact_iri, expand_iri, graph_filename,
                           natural_key, slugify, strip_diacritics)


# ---- UT-SLUG ----
def test_slug_vietnamese():
    assert slugify("Trí tuệ nhân tạo") == "tri_tue_nhan_tao"
    assert slugify("Đường đi") == "duong_di"


def test_slug_decomposed_input_same_as_composed():
    import unicodedata
    a = unicodedata.normalize("NFD", "Trí tuệ")
    assert slugify(a) == slugify("Trí tuệ") == "tri_tue"


def test_slug_reserved_and_empty_and_long():
    assert slugify("CON") == "con_"
    s = slugify("日本語")
    assert s.startswith("x") and len(s) == 9
    assert len(slugify("a" * 200)) <= 60


def test_filename_has_id_suffix_and_is_unique():
    assert graph_filename("artificial intelligence", "wd:Q11660") == "artificial_intelligence__Q11660.jsonld"
    assert graph_filename("Mercury", "wd:Q1") != graph_filename("Mercury", "wd:Q2")


def test_iri_roundtrip_and_natural_sort():
    assert expand_iri("wd:Q5") == "http://www.wikidata.org/entity/Q5"
    assert compact_iri("http://www.wikidata.org/entity/Q5") == "wd:Q5"
    assert sorted(["wd:Q10", "wd:Q2", "wd:Q1"], key=natural_key) == ["wd:Q1", "wd:Q2", "wd:Q10"]


def test_strip_diacritics():
    assert strip_diacritics("Đặng Thị Ánh") == "Dang Thi Anh"


# ---- UT-PATH-GUARD ----
def test_output_path_guard(tmp_path):
    with pytest.raises(UsageError):
        check_output_path(tmp_path / ".obsidian" / "x")
    check_output_path(tmp_path / "_generated")


# ---- UT-CACHE-* ----
def test_cache_key_is_order_independent_and_includes_params():
    assert Cache.make_key("u", {"a": 1, "b": 2}) == Cache.make_key("u", {"b": 2, "a": 1})
    assert Cache.make_key("u", {"a": 1}) != Cache.make_key("u", {"a": 2})
    assert Cache.make_key("u1", {}) != Cache.make_key("u2", {})


def test_cache_roundtrip_and_corrupt(tmp_path):
    c = Cache(tmp_path)
    c.put("ns", "k", {"x": 1})
    assert c.get("ns", "k")["data"] == {"x": 1}
    p = c._path("ns", "k")
    p.write_text("{không phải json", encoding="utf-8")
    assert c.get("ns", "k") is None          # hỏng thì coi như không có


def test_cache_wrong_key_inside_file_rejected(tmp_path):
    c = Cache(tmp_path)
    c.put("ns", "k1", 1)
    env = json.loads(c._path("ns", "k1").read_text(encoding="utf-8"))
    env["key"] = "khac"
    c._path("ns", "k1").write_text(json.dumps(env), encoding="utf-8")
    assert c.get("ns", "k1") is None


class _Flaky(HttpClient):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fail = False
        self.hits = 0

    def _fetch(self, url, params, headers):
        self.hits += 1
        if self.fail:
            raise NetworkError("giả lập mất mạng")
        return {"v": self.hits}


def test_cache_hit_then_stale_on_network_error(tmp_path):
    h = _Flaky(cache=Cache(tmp_path, ttl_days=0), min_interval=0)
    r1 = h.get_json("http://x", {"a": 1})
    assert not r1.from_cache
    h.fail = True
    r2 = h.get_json("http://x", {"a": 1})          # ttl=0: hết hạn, mạng lỗi, dùng bản cũ
    assert r2.from_cache and r2.stale and r2.data == r1.data
    assert h.stats.stale_hits == 1 and h.stats.warnings


def test_no_cache_and_network_error_raises(tmp_path):
    h = _Flaky(cache=Cache(tmp_path), min_interval=0)
    h.fail = True
    with pytest.raises(NetworkError):
        h.get_json("http://y")


def test_fresh_cache_skips_network(tmp_path):
    h = _Flaky(cache=Cache(tmp_path, ttl_days=30), min_interval=0)
    h.get_json("http://x")
    h.get_json("http://x")
    assert h.hits == 1 and h.stats.cache_hits == 1


def test_refresh_bypasses_cache(tmp_path):
    h = _Flaky(cache=Cache(tmp_path, ttl_days=30, refresh=True), min_interval=0)
    h.get_json("http://x")
    h.get_json("http://x")
    assert h.hits == 2


# ---- UT-HTTP-* / IT-OFFLINE ----
def test_offline_never_touches_network(tmp_path, monkeypatch):
    def boom(*a, **k):
        raise AssertionError("offline mà vẫn mở socket")

    monkeypatch.setattr(socket.socket, "connect", boom)
    h = HttpClient(cache=Cache(tmp_path), offline=True)
    with pytest.raises(NetworkError):
        h.get_json("https://www.wikidata.org/w/api.php", {"a": 1})


def test_offline_serves_from_cache(tmp_path):
    c = Cache(tmp_path)
    key = Cache.make_key("http://x", {"a": 1})
    c.put("http", key, {"ok": True})
    h = HttpClient(cache=Cache(tmp_path), offline=True)
    assert h.get_json("http://x", {"a": 1}).data == {"ok": True}


class _Resp:
    def __init__(self, code, body=b"{}", headers=None):
        self.status_code, self._b, self.headers = code, body, headers or {}

    def iter_content(self, n):
        yield self._b

    def close(self):
        pass


def test_retry_on_429_then_success(monkeypatch):
    import requests

    seq = [_Resp(429, headers={"Retry-After": "1"}), _Resp(200, b'{"ok": 1}')]
    sleeps = []

    class S:
        def get(self, *a, **k):
            return seq.pop(0)

    h = HttpClient(retries=3, min_interval=0, sleep=sleeps.append)
    h._session = S()
    assert h._fetch("http://x", None, None) == {"ok": 1}
    assert sleeps and sleeps[0] == 1.0


def test_gives_up_after_retries_and_sends_user_agent():
    seen = {}

    class S:
        def get(self, url, params=None, headers=None, timeout=None, stream=None):
            seen.update(headers)
            return _Resp(503)

    h = HttpClient(retries=2, min_interval=0, sleep=lambda s: None)
    h._session = S()
    with pytest.raises(NetworkError):
        h._fetch("http://x", None, None)
    assert "skospipe" in seen["User-Agent"]


def test_client_error_not_retried():
    calls = []

    class S:
        def get(self, *a, **k):
            calls.append(1)
            return _Resp(404)

    h = HttpClient(retries=3, min_interval=0, sleep=lambda s: None)
    h._session = S()
    with pytest.raises(NetworkError):
        h._fetch("http://x", None, None)
    assert len(calls) == 1


def test_non_json_response_is_error():
    class S:
        def get(self, *a, **k):
            return _Resp(200, b"<html>")

    h = HttpClient(retries=0, min_interval=0, sleep=lambda s: None)
    h._session = S()
    with pytest.raises(NetworkError):
        h._fetch("http://x", None, None)


# ---------- UT-HTTP-LIMIT: giới hạn dung lượng và thời gian chờ ----------
def test_oversized_response_rejected(monkeypatch):
    import skospipe.http as H

    monkeypatch.setattr(H, "MAX_BYTES", 10)

    class S:
        def get(self, *a, **k):
            return _Resp(200, b'{"x": "' + b"a" * 100 + b'"}')

    h = H.HttpClient(retries=0, min_interval=0, sleep=lambda s: None)
    h._session = S()
    with pytest.raises(NetworkError, match="vượt"):
        h._fetch("http://x", None, None)


def test_timeout_is_passed_to_requests():
    seen = {}

    class S:
        def get(self, url, params=None, headers=None, timeout=None, stream=None):
            seen["timeout"] = timeout
            return _Resp(200, b"{}")

    h = HttpClient(retries=0, min_interval=0, timeout=7, sleep=lambda s: None)
    h._session = S()
    h._fetch("http://x", None, None)
    assert seen["timeout"] == (10, 7)


def test_network_error_message_is_short_and_has_no_query():
    import requests

    class S:
        def get(self, *a, **k):
            raise requests.ConnectionError("chi tiết dài " + "x" * 500)

    h = HttpClient(retries=1, min_interval=0, sleep=lambda s: None)
    h._session = S()
    with pytest.raises(NetworkError) as e:
        h._fetch("https://query.wikidata.org/sparql", {"query": "SELECT * WHERE { secret }"}, None)
    msg = str(e.value)
    assert "query.wikidata.org" in msg and "ConnectionError" in msg and "secret" not in msg and len(msg) < 150
