"""Adapter file SKOS local (.ttl, .rdf, .jsonld, .nt) bằng rdflib."""
from __future__ import annotations

import difflib
import json
import re
from pathlib import Path

from ..models import Candidate, RawNode
from ..util import DataError, compact_iri, expand_iri, fold_key, natural_key, nfc
from .base import BaseSource

MAX_BYTES = 50 * 1024 * 1024
FORMATS = {".ttl": "turtle", ".rdf": "xml", ".xml": "xml", ".jsonld": "json-ld", ".json": "json-ld", ".nt": "nt"}


def _has_remote_context(node) -> bool:
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "@context":
                if _ctx_remote(v):
                    return True
            if _has_remote_context(v):
                return True
    elif isinstance(node, list):
        return any(_has_remote_context(x) for x in node)
    return False


def _ctx_remote(v) -> bool:
    if isinstance(v, str):
        return bool(re.match(r"^https?://", v))
    if isinstance(v, list):
        return any(_ctx_remote(x) for x in v)
    return False  # dict: định nghĩa nội tuyến


def _lang(lit) -> str:
    tag = getattr(lit, "language", None)
    if not tag:
        return "und"
    tag = tag.lower()
    return tag


def _iri_tail(iri: str) -> str:
    tail = re.split(r"[#/]", iri.rstrip("#/"))[-1]
    return tail or iri


class LocalSkosSource(BaseSource):
    name = "local"

    def __init__(self, cfg):
        super().__init__(cfg)
        self._g = None
        self._index = None

    # ---- nạp ----
    def _load(self):
        if self._g is not None:
            return self._g
        import rdflib

        path = self.cfg.local_file
        if path is None:
            raise DataError("Nguồn local cần --local-file")
        path = Path(path)
        if not path.is_file():
            raise DataError(f"Không thấy file SKOS local: {path}")
        if path.stat().st_size > MAX_BYTES:
            raise DataError(f"File local quá lớn (>{MAX_BYTES} byte): {path}")
        fmt = FORMATS.get(path.suffix.lower())
        if fmt is None:
            raise DataError(f"Đuôi file không hỗ trợ: {path.suffix}")
        if fmt == "json-ld":
            try:
                doc = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                raise DataError(f"File JSON-LD hỏng: {exc}") from exc
            if _has_remote_context(doc):
                raise DataError("File JSON-LD dùng @context từ xa; từ chối để không tải nội dung ngoài. "
                                "Hãy nhúng context vào file.")
        g = rdflib.Graph()
        try:
            g.parse(str(path), format=fmt)
        except Exception as exc:  # rdflib ném nhiều loại lỗi
            raise DataError(f"Không đọc được file SKOS: {exc}") from exc
        self._g = g
        return g

    def _build_index(self):
        if self._index is not None:
            return self._index
        import rdflib
        from rdflib.namespace import RDF, SKOS

        g = self._load()
        subjects = set()
        for pred in (SKOS.prefLabel, SKOS.altLabel, SKOS.broader, SKOS.narrower, SKOS.related, SKOS.exactMatch):
            subjects.update(s for s in g.subjects(pred, None) if isinstance(s, rdflib.URIRef))
        subjects.update(s for s in g.subjects(RDF.type, SKOS.Concept) if isinstance(s, rdflib.URIRef))
        idx = {}
        for s in sorted(subjects):
            labels, alts, temp = {}, {}, False
            for o in g.objects(s, SKOS.prefLabel):
                lg = _lang(o)
                labels.setdefault(lg, nfc(str(o)))
            for o in g.objects(s, SKOS.altLabel):
                alts.setdefault(_lang(o), []).append(nfc(str(o)))
            if not labels:
                labels["und"] = nfc(_iri_tail(str(s)))
                temp = True
            idx[compact_iri(str(s))] = (s, labels, alts, temp)
        self._index = idx
        return idx

    def owns(self, concept_id: str) -> bool:
        return concept_id in self._build_index()

    def _all_labels(self):
        for cid, (_s, labels, alts, _t) in self._build_index().items():
            for lg, v in labels.items():
                yield cid, v
            for lg, vs in alts.items():
                for v in vs:
                    yield cid, v

    def _cand(self, cid: str, lang: str, exact: bool) -> Candidate:
        s, labels, _a, _t = self._build_index()[cid]
        label = labels.get(lang) or labels.get("en") or next(iter(sorted(labels.values())))
        from rdflib.namespace import SKOS

        d = ""
        for o in self._g.objects(s, SKOS.definition):
            if _lang(o) in (lang, "en", "und"):
                d = nfc(str(o))
                break
        return Candidate(id=cid, label=label, description=d[:200], source=self.name, url=str(s), exact=exact)

    def resolve(self, term: str, lang: str) -> list[Candidate]:
        key = fold_key(term)
        hits = sorted({cid for cid, v in self._all_labels() if fold_key(v) == key}, key=natural_key)
        return [self._cand(c, lang, True) for c in hits]

    def suggest(self, term: str, lang: str) -> list[Candidate]:
        pool = {}
        for cid, v in self._all_labels():
            pool.setdefault(fold_key(v), cid)
        near = difflib.get_close_matches(fold_key(term), sorted(pool), n=5, cutoff=0.6)
        return [self._cand(pool[k], lang, False) for k in near]

    def describe(self, concept_id: str, lang: str) -> Candidate | None:
        return self._cand(concept_id, lang, True) if self.owns(concept_id) else None

    def expand(self, ids, lang, narrower_limit, want_narrower):
        import rdflib
        from rdflib.namespace import OWL, RDF, SKOS

        idx = self._build_index()
        g = self._g
        out = {}

        def rel(s, fwd, inv):
            vals = {compact_iri(str(o)) for o in g.objects(s, fwd) if isinstance(o, rdflib.URIRef)}
            vals |= {compact_iri(str(x)) for x in g.subjects(inv, s) if isinstance(x, rdflib.URIRef)}
            return sorted(v for v in vals if v in idx)

        for cid in ids:
            if cid not in idx:
                continue
            s, labels, alts, temp = idx[cid]
            n = RawNode(id=cid, source=self.name, url=str(s), temp_label=temp)
            n.labels = dict(labels)
            n.alt = {k: sorted(set(v)) for k, v in alts.items()}
            for o in g.objects(s, SKOS.definition):
                n.definitions.setdefault(_lang(o), nfc(str(o)))
            n.broader = [x for x in rel(s, SKOS.broader, SKOS.narrower) if x != cid]
            n.narrower = [x for x in rel(s, SKOS.narrower, SKOS.broader) if x != cid][:narrower_limit]
            n.related = [x for x in sorted(set(rel(s, SKOS.related, SKOS.related))) if x != cid and x not in n.broader]
            n.same_as = sorted({compact_iri(str(o)) for p in (SKOS.exactMatch, OWL.sameAs)
                                for o in g.objects(s, p) if isinstance(o, rdflib.URIRef)})
            n.in_scheme = sorted(compact_iri(str(o)) for o in g.objects(s, SKOS.inScheme))
            n.types = sorted(compact_iri(str(o)) for o in g.objects(s, RDF.type)
                             if isinstance(o, rdflib.URIRef) and o != SKOS.Concept)
            out[cid] = n
        return out
