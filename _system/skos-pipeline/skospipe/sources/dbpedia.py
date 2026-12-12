"""Adapter DBpedia (SPARQL).

Bài viết: broader = dct:subject (thể loại Wikipedia, gắn kind="category" ở nút thể loại).
Lớp: broader = rdfs:subClassOf. Thể loại: broader = skos:broader. (C-14)
"""
from __future__ import annotations

import logging

from ..models import Candidate, RawNode
from ..util import NetworkError, compact_iri, expand_iri, natural_key, nfc, norm_space
from .base import BaseSource, lang_variants, safe_iri, sparql_literal

log = logging.getLogger("skospipe.dbpedia")

ENDPOINT = "https://dbpedia.org/sparql"
RES = "http://dbpedia.org/resource/"
WD = "http://www.wikidata.org/entity/"
PREFIX = ("PREFIX dbo: <http://dbpedia.org/ontology/> PREFIX dct: <http://purl.org/dc/terms/> "
          "PREFIX skos: <http://www.w3.org/2004/02/skos/core#> PREFIX owl: <http://www.w3.org/2002/07/owl#> "
          "PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> ")
SKIP_SUPER = {"http://www.w3.org/2002/07/owl#Thing", "http://www.w3.org/2000/01/rdf-schema#Resource"}


class DBpediaSource(BaseSource):
    name = "dbpedia"

    def owns(self, concept_id: str) -> bool:
        return concept_id.startswith("dbr:") or concept_id.startswith("http://dbpedia.org/")

    def _q(self, query: str):
        res = self._track(self.cfg.http.get_json(
            ENDPOINT, {"query": PREFIX + query, "format": "application/sparql-results+json"}, namespace="dbpedia"))
        return res.data["results"]["bindings"], res.fetched_at

    def _langs(self, lang):
        out = []
        for x in [lang, *self.cfg.langs, "en"]:
            if x not in out:
                out.append(x)
        return out

    @staticmethod
    def _iri(cid: str) -> str:
        return safe_iri(expand_iri(cid))

    def resolve(self, term: str, lang: str) -> list[Candidate]:
        term = norm_space(term)
        langs = [lang] + (["en"] if lang != "en" else [])
        values = " ".join(f'"{sparql_literal(v)}"@{lg}' for lg in langs for v in lang_variants(term))
        q = (f"SELECT DISTINCT ?s ?c WHERE {{ VALUES ?l {{ {values} }} ?s rdfs:label ?l . "
             f"FILTER NOT EXISTS {{ ?s dbo:wikiPageRedirects ?r }} FILTER NOT EXISTS {{ ?s dbo:wikiPageDisambiguates ?d }} "
             f'FILTER(STRSTARTS(STR(?s), "{RES}") && !STRSTARTS(STR(?s), "{RES}Category:") && !CONTAINS(STR(?s), "/List_of_")) '
             f'OPTIONAL {{ ?s rdfs:comment ?c . FILTER(lang(?c) = "{langs[0]}") }} }} ORDER BY ?s LIMIT 25')
        rows, _ = self._q(q)
        seen, out = set(), []
        for b in rows:
            iri = b["s"]["value"]
            if iri in seen:
                continue
            seen.add(iri)
            cid = compact_iri(iri)
            label = iri[len(RES):].replace("_", " ")
            out.append(Candidate(id=cid, label=nfc(label), description=nfc(b.get("c", {}).get("value", ""))[:200],
                                 source=self.name, url=iri.replace("/resource/", "/page/"), exact=True))
        return sorted(out, key=lambda c: natural_key(c.id))

    def describe(self, concept_id: str, lang: str) -> Candidate | None:
        iri = self._iri(concept_id)
        rows, _ = self._q(f"SELECT ?l ?c WHERE {{ OPTIONAL {{ <{iri}> rdfs:label ?l . FILTER(lang(?l)=\"{lang}\"||lang(?l)=\"en\") }} "
                          f"OPTIONAL {{ <{iri}> rdfs:comment ?c . FILTER(lang(?c)=\"{lang}\"||lang(?c)=\"en\") }} }} LIMIT 1")
        label = iri[len(RES):].replace("_", " ") if iri.startswith(RES) else iri
        desc = ""
        if rows:
            label = rows[0].get("l", {}).get("value", label)
            desc = rows[0].get("c", {}).get("value", "")
        return Candidate(id=concept_id, label=nfc(label), description=nfc(desc)[:200], source=self.name,
                         url=iri.replace("/resource/", "/page/"), exact=True)

    def expand(self, ids, lang, narrower_limit, want_narrower):
        langs = self._langs(lang)
        iris = {i: self._iri(i) for i in ids}
        values = " ".join(f"<{iri}>" for iri in iris.values())
        lang_list = ", ".join(f'"{l}"' for l in langs)
        q = (f"SELECT ?s ?p ?o WHERE {{ VALUES ?s {{ {values} }} "
             f"VALUES ?p {{ rdfs:label rdfs:comment dct:subject rdfs:subClassOf skos:broader owl:sameAs rdf:type }} "
             f"?s ?p ?o . FILTER(!isBlank(?o)) FILTER(!isLiteral(?o) || lang(?o) IN ({lang_list})) }} ORDER BY ?s ?p ?o")
        rows, ts = self._q(q)
        by_iri = {iri: cid for cid, iri in iris.items()}
        nodes: dict[str, RawNode] = {}
        for b in rows:
            s, p, o = b["s"]["value"], b["p"]["value"], b["o"]
            cid = by_iri.get(s)
            if cid is None:
                continue
            n = nodes.setdefault(cid, RawNode(id=cid, source=self.name, retrieved_at=ts,
                                              url=s.replace("/resource/", "/page/")))
            pn = p.rsplit("#", 1)[-1] if "#" in p else p.rsplit("/", 1)[-1]
            val = o["value"]
            lg = o.get("xml:lang", "")
            if pn == "label" and lg:
                n.labels.setdefault(lg, nfc(val))
            elif pn == "comment" and lg:
                n.definitions.setdefault(lg, nfc(val)[:300])
            elif pn in ("subject", "subClassOf", "broader") and o["type"] == "uri" and val not in SKIP_SUPER:
                n.broader.append(compact_iri(val))
            elif pn == "sameAs" and val.startswith(WD):
                n.same_as.append("wd:" + val[len(WD):])
            elif pn == "type" and val == "http://www.w3.org/2002/07/owl#Class":
                n.kind = n.kind or "class"
        for cid, n in nodes.items():
            if "/Category:" in iris[cid]:
                n.kind = "category"
            elif not n.kind:
                n.kind = "article"
            n.broader = sorted(set(n.broader) - {cid}, key=natural_key)
            n.same_as = sorted(set(n.same_as), key=natural_key)
            if not n.labels:
                tail = iris[cid][len(RES):] if iris[cid].startswith(RES) else iris[cid]
                n.labels["en"] = nfc(tail.replace("Category:", "").replace("_", " "))
                n.temp_label = True
        if want_narrower:
            for cid, iri in iris.items():
                if cid not in nodes:
                    continue
                try:
                    rows, _ = self._q(f"SELECT DISTINCT ?c WHERE {{ {{ ?c skos:broader <{iri}> }} UNION {{ ?c rdfs:subClassOf <{iri}> }} "
                                      f"FILTER(isIRI(?c)) }} ORDER BY ?c LIMIT {int(narrower_limit)}")
                except NetworkError as exc:       # F-24
                    msg = f"Không lấy được quan hệ narrower của {cid}: {exc}"
                    log.warning(msg)
                    self.warnings.append(msg)
                    continue
                nodes[cid].narrower = sorted({compact_iri(b["c"]["value"]) for b in rows} - {cid}, key=natural_key)
        return nodes
