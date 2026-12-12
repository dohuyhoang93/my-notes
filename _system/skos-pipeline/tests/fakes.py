"""Dịch vụ giả lập Wikidata và DBpedia đúng định dạng phản hồi (dữ liệu tổng hợp, không phải dữ liệu thật).

Các mã Q9000001... là mã GIẢ. Chỉ Q11660 (artificial intelligence) là mã thật; các quan hệ của nó ở đây là giả.
"""
from __future__ import annotations

import re

from skospipe.http import HttpClient, HttpResult

TS = "2026-12-12T02:00:00Z"
WD = "http://www.wikidata.org/entity/"
RES = "http://dbpedia.org/resource/"


def wd_world():
    E = {}

    def ent(q, en, vi=None, desc=None, alias=None, p279=(), p31=(), p361=(), p527=(), enwiki=None, dep279=()):
        E[q] = dict(labels={"en": en, **({"vi": vi} if vi else {})}, desc={"en": desc or f"fixture {en}"},
                    aliases={"en": list(alias or [])}, P279=list(p279), P31=list(p31), P361=list(p361),
                    P527=list(p527), enwiki=enwiki, dep279=list(dep279))

    ent("Q11660", "artificial intelligence", "trí tuệ nhân tạo", "intelligence demonstrated by machines",
        ["AI", "machine intelligence"], p279=["Q9000001"], p31=["Q11862829"], p527=["Q9000012"], p361=["Q9000013"],
        enwiki="Artificial intelligence", dep279=["Q9000999"])
    ent("Q9000001", "computer science", "khoa học máy tính", p279=["Q9000020"], p31=["Q11862829"])
    ent("Q9000020", "science", "khoa học")
    ent("Q9000002", "machine learning", "học máy", alias=["ML"], p279=["Q11660"], enwiki="Machine learning")
    ent("Q9000003", "computer vision", "thị giác máy tính", p279=["Q11660"])
    ent("Q9000004", "natural language processing", "xử lý ngôn ngữ tự nhiên", alias=["NLP"], p279=["Q11660"])
    ent("Q9000005", "expert system", "hệ chuyên gia", p279=["Q11660"])
    ent("Q9000006", "robotics", "robot học", p279=["Q11660"])
    ent("Q9000007", "knowledge representation", "biểu diễn tri thức", p279=["Q11660"])
    ent("Q9000008", "automated planning", p279=["Q11660"])
    ent("Q9000009", "speech recognition", "nhận dạng giọng nói", p279=["Q11660"])
    ent("Q9000010", "generative AI", "AI tạo sinh", p279=["Q11660"])
    ent("Q9000011", "reinforcement learning", "học tăng cường", p279=["Q9000002"])
    ent("Q9000012", "intelligent agent", "tác tử thông minh")
    ent("Q9000013", "cognitive science", "khoa học nhận thức")
    ent("Q9000999", "wrong parent (deprecated)")
    # mơ hồ
    ent("Q9100001", "Mercury", desc="planet", p31=["Q9100100"])
    ent("Q9100002", "Mercury", desc="chemical element", p31=["Q9100101"])
    ent("Q9100003", "Mercury", desc="Wikimedia disambiguation page", p31=["Q4167410"])
    ent("Q9100004", "Mercury (disambiguation list)", desc="list", p31=["Q13406463"])
    return E


def _claims(e):
    def st(q, rank="normal"):
        return {"mainsnak": {"snaktype": "value", "datavalue": {"value": {"entity-type": "item", "id": q}}}, "rank": rank}

    c = {}
    for p in ("P279", "P31", "P361", "P527"):
        if e[p]:
            c[p] = [st(q) for q in e[p]]
    if e["dep279"]:
        c.setdefault("P279", []).extend(st(q, "deprecated") for q in e["dep279"])
    return c


class FakeWorld:
    def __init__(self):
        self.wd = wd_world()
        self.dbp = dbp_world()
        self.calls = []

    def fetch(self, url, params):
        self.calls.append((url, dict(params or {})))
        if "wikidata.org/w/api.php" in url:
            return self._wd_api(params)
        if "query.wikidata.org" in url:
            return self._wd_sparql(params["query"])
        if "dbpedia.org/sparql" in url:
            return self._dbp(params["query"])
        raise AssertionError(f"URL không mong đợi: {url}")

    # ---- Wikidata API ----
    def _wd_api(self, p):
        act = p["action"]
        if act == "wbgetentities":
            langs = p["languages"].split("|")
            out = {}
            for q in p["ids"].split("|"):
                e = self.wd.get(q)
                if e is None:
                    out[q] = {"id": q, "missing": True}
                    continue
                d = {"id": q, "type": "item",
                     "labels": {l: {"language": l, "value": v} for l, v in e["labels"].items() if l in langs},
                     "descriptions": {l: {"language": l, "value": v} for l, v in e["desc"].items() if l in langs},
                     "aliases": {l: [{"language": l, "value": x} for x in vs] for l, vs in e["aliases"].items() if vs and l in langs},
                     "claims": _claims(e)}
                if e["enwiki"]:
                    d["sitelinks"] = {"enwiki": {"site": "enwiki", "title": e["enwiki"]}}
                out[q] = d
            return {"entities": out, "success": 1}
        if act == "wbsearchentities":
            s = p["search"].casefold()
            lg = p["language"]
            hits = []
            for q, e in sorted(self.wd.items(), key=lambda t: int(t[0][1:])):
                labs = [e["labels"].get(lg, "")] + e["aliases"].get("en", [])
                if any(s in x.casefold() or x.casefold() in s and len(x) > 2 for x in labs if x):
                    hits.append({"id": q, "label": e["labels"].get(lg, e["labels"]["en"]),
                                 "description": e["desc"].get("en", "")})
            return {"search": hits[: int(p.get("limit", 7))]}
        raise AssertionError(act)

    # ---- Wikidata SPARQL ----
    def _wd_sparql(self, q):
        if "VALUES ?l" in q:
            pairs = re.findall(r'"((?:[^"\\]|\\.)*)"@(\w+)', q)
            want = {(t.replace('\\"', '"').replace("\\\\", "\\"), lg) for t, lg in pairs}
            ids = [qid for qid, e in self.wd.items() if any((e["labels"].get(lg) == t) for t, lg in want)]
            ids.sort(key=lambda x: int(x[1:]))
            return {"results": {"bindings": [{"item": {"type": "uri", "value": WD + i}} for i in ids[:25]]}}
        m = re.search(r"\?s \(([^)]*)\) wd:(Q\d+)", q)
        if m:
            props = [x.split(":")[1] for x in m.group(1).split("|")]
            target = m.group(2)
            lim = int(re.search(r"LIMIT (\d+)", q).group(1))
            ids = [qid for qid, e in self.wd.items() if any(target in e[p] for p in props if p in e)]
            ids.sort(key=lambda x: int(x[1:]))
            return {"results": {"bindings": [{"s": {"type": "uri", "value": WD + i}} for i in ids[:lim]]}}
        raise AssertionError("SPARQL Wikidata không nhận diện: " + q[:80])

    # ---- DBpedia ----
    def _dbp(self, q):
        D = self.dbp
        if "VALUES ?l" in q:
            pairs = re.findall(r'"((?:[^"\\]|\\.)*)"@(\w+)', q)
            want = {(t, lg) for t, lg in pairs}
            hits = sorted(i for i, e in D.items() if "/Category:" not in i and
                          any(e["labels"].get(lg) == t for t, lg in want))
            return {"results": {"bindings": [
                {"s": {"type": "uri", "value": i}, **({"c": {"type": "literal", "xml:lang": "en", "value": D[i]["comment"]}} if D[i].get("comment") else {})}
                for i in hits]}}
        m = re.search(r"VALUES \?s \{ ([^}]*) \}", q)
        if m and "VALUES ?p" in q:
            iris = re.findall(r"<([^>]+)>", m.group(1))
            rows = []
            for i in sorted(iris):
                e = D.get(i)
                if not e:
                    continue
                for lg, v in sorted(e["labels"].items()):
                    rows.append((i, "http://www.w3.org/2000/01/rdf-schema#label", {"type": "literal", "xml:lang": lg, "value": v}))
                if e.get("comment"):
                    rows.append((i, "http://www.w3.org/2000/01/rdf-schema#comment", {"type": "literal", "xml:lang": "en", "value": e["comment"]}))
                for o in e.get("subject", []):
                    rows.append((i, "http://purl.org/dc/terms/subject", {"type": "uri", "value": o}))
                for o in e.get("subclass", []):
                    rows.append((i, "http://www.w3.org/2000/01/rdf-schema#subClassOf", {"type": "uri", "value": o}))
                for o in e.get("broader", []):
                    rows.append((i, "http://www.w3.org/2004/02/skos/core#broader", {"type": "uri", "value": o}))
                for o in e.get("sameAs", []):
                    rows.append((i, "http://www.w3.org/2002/07/owl#sameAs", {"type": "uri", "value": o}))
            return {"results": {"bindings": [{"s": {"type": "uri", "value": s}, "p": {"type": "uri", "value": p}, "o": o} for s, p, o in rows]}}
        m = re.search(r"skos:broader <([^>]+)>", q)
        if m:
            target = m.group(1)
            lim = int(re.search(r"LIMIT (\d+)", q).group(1))
            ids = sorted(i for i, e in D.items() if target in e.get("broader", []) or target in e.get("subclass", []))
            return {"results": {"bindings": [{"c": {"type": "uri", "value": i}} for i in ids[:lim]]}}
        raise AssertionError("SPARQL DBpedia không nhận diện: " + q[:80])


def dbp_world():
    def e(label, comment=None, subject=(), subclass=(), broader=(), same=()):
        return dict(labels={"en": label}, comment=comment, subject=list(subject), subclass=list(subclass),
                    broader=list(broader), sameAs=list(same))

    return {
        RES + "Artificial_intelligence": e("Artificial intelligence", "Intelligence of machines (fixture)",
                                           subject=[RES + "Category:Artificial_intelligence", RES + "Category:Cybernetics"],
                                           same=[WD + "Q11660"]),
        RES + "Category:Artificial_intelligence": e("Artificial intelligence", broader=[RES + "Category:Computer_science"]),
        RES + "Category:Cybernetics": e("Cybernetics", broader=[RES + "Category:Computer_science"]),
        RES + "Category:Computer_science": e("Computer science"),
        RES + "Category:Machine_learning": e("Machine learning", broader=[RES + "Category:Artificial_intelligence"]),
        RES + "Mercury_(planet)": e("Mercury", "planet"),
        RES + "Mercury_(element)": e("Mercury", "element"),
    }


class FakeHttpClient(HttpClient):
    """HttpClient thật (có cache, thử lại) nhưng lớp mạng trả dữ liệu giả."""

    def __init__(self, world: FakeWorld, **kw):
        kw.setdefault("min_interval", 0)
        super().__init__(sleep=lambda s: None, **kw)
        self.world = world

    def _fetch(self, url, params, headers):
        self.stats.network_calls += 1
        return self.world.fetch(url, params)
