"""Adapter Wikidata: wbgetentities (nhãn, quan hệ xuôi), SPARQL (quan hệ ngược, khớp chính xác),
wbsearchentities (gợi ý gần đúng)."""
from __future__ import annotations

import logging
import re

from ..models import Candidate, RawNode
from ..util import NetworkError, natural_key, nfc, norm_space
from .base import BaseSource, lang_variants, rank_ok, sparql_literal

log = logging.getLogger("skospipe.wikidata")

API = "https://www.wikidata.org/w/api.php"
SPARQL = "https://query.wikidata.org/sparql"
EXCLUDED_CLASSES = {"Q4167410", "Q4167836", "Q13406463", "Q11266439"}  # định hướng, thể loại, danh sách, bản mẫu
RELATED_PROPS = ("P361", "P527")
QID = re.compile(r"^Q[1-9]\d*$")
PID = re.compile(r"^P[1-9]\d*$")
BATCH = 50


def _qid(cid: str) -> str:
    if not cid.startswith("wd:") or not QID.match(cid[3:]):
        raise ValueError(f"Mã Wikidata không hợp lệ: {cid!r}")
    return cid[3:]


RESOLVE_LIMIT = 25    # số mục khớp-chính-xác-nhãn tối đa lấy về (SPARQL LIMIT)
SUGGEST_LIMIT = 10    # số gợi ý gần đúng tối đa (giới hạn của wbsearchentities là 50; 10 đủ để duyệt)

class WikidataSource(BaseSource):
    name = "wikidata"

    def owns(self, concept_id: str) -> bool:
        return concept_id.startswith("wd:")

    # ---------- HTTP ----------
    def _api(self, params: dict):
        p = {"format": "json", "formatversion": "2", **params}
        res = self._track(self.cfg.http.get_json(API, p, namespace="wikidata"))
        data = res.data
        if isinstance(data, dict) and "error" in data:
            raise NetworkError(f"Wikidata API lỗi: {data['error'].get('info', data['error'])}")
        return data, res.fetched_at

    def _sparql(self, query: str):
        res = self._track(self.cfg.http.get_json(SPARQL, {"query": query, "format": "json"}, namespace="wikidata"))
        return res.data, res.fetched_at

    def _entities(self, qids: list[str], langs: list[str], props: str):
        out, fetched = {}, {}
        for i in range(0, len(qids), BATCH):
            chunk = qids[i:i + BATCH]
            data, ts = self._api({
                "action": "wbgetentities", "ids": "|".join(chunk), "props": props,
                "languages": "|".join(langs), "sitefilter": "enwiki",
            })
            for key, ent in (data.get("entities") or {}).items():
                if not isinstance(ent, dict) or "missing" in ent:
                    continue
                out[ent.get("id", key)] = ent
                fetched[ent.get("id", key)] = ts
        return out, fetched

    # ---------- phân tích ----------
    @staticmethod
    def _claim_ids(ent: dict, pid: str) -> list[str]:
        ids = []
        for st in (ent.get("claims") or {}).get(pid, []):
            if not rank_ok(st):
                continue
            snak = st.get("mainsnak") or {}
            if snak.get("snaktype") != "value":
                continue
            val = (snak.get("datavalue") or {}).get("value")
            if isinstance(val, dict) and val.get("entity-type") == "item" and QID.match(val.get("id", "")):
                ids.append("wd:" + val["id"])
        return ids

    def _langs(self, lang: str) -> list[str]:
        out = []
        for x in [lang, *self.cfg.langs, "en", "vi"]:
            if x not in out:
                out.append(x)
        return out

    def _node(self, ent: dict, langs: list[str], ts: str) -> RawNode:
        qid = ent["id"]
        n = RawNode(id="wd:" + qid, source=self.name, url=f"https://www.wikidata.org/wiki/{qid}", retrieved_at=ts)
        for lg, v in (ent.get("labels") or {}).items():
            if lg in langs and v.get("value"):
                n.labels[lg] = nfc(v["value"])
        for lg, v in (ent.get("descriptions") or {}).items():
            if lg in langs and v.get("value"):
                n.definitions[lg] = nfc(v["value"])
        for lg, vs in (ent.get("aliases") or {}).items():
            if lg in langs:
                vals = [nfc(x["value"]) for x in vs if x.get("value")]
                if vals:
                    n.alt[lg] = vals
        broader: list[str] = []
        for pid in self.cfg.broader_props:
            if PID.match(pid):
                broader += self._claim_ids(ent, pid)
        n.broader = sorted(set(broader), key=natural_key)
        rel: list[str] = []
        for pid in RELATED_PROPS:
            rel += self._claim_ids(ent, pid)
        n.related = sorted(set(rel) - set(n.broader), key=natural_key)
        n.types = sorted(set(self._claim_ids(ent, "P31") + self._claim_ids(ent, "P279")), key=natural_key)
        title = ((ent.get("sitelinks") or {}).get("enwiki") or {}).get("title")
        if title:
            n.same_as.append("dbr:" + title.replace(" ", "_"))
        return n

    # ---------- giao diện ----------
    def expand(self, ids, lang, narrower_limit, want_narrower):
        qids = [_qid(i) for i in ids]
        langs = self._langs(lang)
        ents, fetched = self._entities(qids, langs, "labels|descriptions|aliases|claims|sitelinks")
        out = {}
        for qid, ent in ents.items():
            out["wd:" + qid] = self._node(ent, langs, fetched[qid])
        if want_narrower:
            props = "|".join("wdt:" + p for p in self.cfg.broader_props if PID.match(p))
            for cid in ids:
                node = out.get(cid)
                if node is None:
                    continue
                q = (f"SELECT ?s WHERE {{ ?s ({props}) wd:{_qid(cid)} . }} "
                     f"ORDER BY xsd:integer(STRAFTER(STR(?s), \"http://www.wikidata.org/entity/Q\")) "
                     f"LIMIT {int(narrower_limit)}")
                try:
                    data, _ = self._sparql(q)
                except NetworkError as exc:       # F-24: lỗi một truy vấn không hủy cả lần chạy
                    msg = f"Không lấy được quan hệ narrower của {cid}: {exc}"
                    log.warning(msg)
                    self.warnings.append(msg)
                    continue
                found = []
                for b in data["results"]["bindings"]:
                    v = b["s"]["value"]
                    if v.startswith("http://www.wikidata.org/entity/Q"):
                        found.append("wd:" + v.rsplit("/", 1)[1])
                node.narrower = sorted(set(found) - {cid}, key=natural_key)
        return out

    def _filter_types(self, ids: list[str], lang: str):
        """Loại trang định hướng, thể loại, danh sách, bản mẫu (C-17)."""
        if not ids:
            return {}
        ents, _ = self._entities([_qid(i) for i in ids], self._langs(lang), "labels|descriptions|claims")
        keep = {}
        for qid, ent in ents.items():
            types = {t[3:] for t in self._claim_ids(ent, "P31")}
            if types & EXCLUDED_CLASSES:
                continue
            keep["wd:" + qid] = ent
        return keep

    def _cand(self, cid: str, ent: dict, lang: str, exact: bool) -> Candidate:
        qid = cid[3:]
        labels = {k: v["value"] for k, v in (ent.get("labels") or {}).items()}
        desc = {k: v["value"] for k, v in (ent.get("descriptions") or {}).items()}
        label = next((labels[l] for l in self._langs(lang) if l in labels), qid)
        d = next((desc[l] for l in self._langs(lang) if l in desc), "")
        return Candidate(id=cid, label=nfc(label), description=nfc(d), source=self.name,
                         url=f"https://www.wikidata.org/wiki/{qid}", exact=exact)

    def resolve(self, term: str, lang: str) -> list[Candidate]:
        term = norm_space(term)
        langs = [lang] + (["en"] if lang != "en" else [])
        values = " ".join(f'"{sparql_literal(v)}"@{lg}' for lg in langs for v in lang_variants(term))
        q = (f"SELECT DISTINCT ?item WHERE {{ VALUES ?l {{ {values} }} ?item rdfs:label ?l . }} "
             f"ORDER BY xsd:integer(STRAFTER(STR(?item), \"http://www.wikidata.org/entity/Q\")) LIMIT {RESOLVE_LIMIT}")
        data, _ = self._sparql(q)
        # Chạm mức trần = kết quả có thể bị cắt (còn mục khác không thấy); resolver sẽ cảnh báo.
        self.last_truncated = len(data["results"]["bindings"]) >= RESOLVE_LIMIT
        ids = []
        for b in data["results"]["bindings"]:
            v = b["item"]["value"]
            if v.startswith("http://www.wikidata.org/entity/Q"):
                ids.append("wd:" + v.rsplit("/", 1)[1])
        ids = sorted(set(ids), key=natural_key)
        keep = self._filter_types(ids, lang)
        return [self._cand(i, keep[i], lang, True) for i in sorted(keep, key=natural_key)][:RESOLVE_LIMIT]

    def suggest(self, term: str, lang: str) -> list[Candidate]:
        data, _ = self._api({"action": "wbsearchentities", "search": norm_space(term), "language": lang,
                             "uselang": lang, "type": "item", "limit": str(SUGGEST_LIMIT)})
        ids = [x["id"] for x in data.get("search", []) if QID.match(x.get("id", ""))]
        keep = self._filter_types(["wd:" + i for i in ids], lang)
        out = []
        for i in ids:
            cid = "wd:" + i
            if cid in keep:
                out.append(self._cand(cid, keep[cid], lang, False))
        return out[:SUGGEST_LIMIT]

    def describe(self, concept_id: str, lang: str) -> Candidate | None:
        ents, _ = self._entities([_qid(concept_id)], self._langs(lang), "labels|descriptions")
        ent = ents.get(concept_id[3:])
        return self._cand(concept_id, ent, lang, True) if ent else None
