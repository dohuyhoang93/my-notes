"""FR-05: xuất JSON-LD, Turtle (tùy chọn) và index.json."""
from __future__ import annotations

import json
import os
import shutil
from dataclasses import dataclass
from pathlib import Path

from .graph_builder import Graph
from .util import (SkosError, atomic_write_text, check_output_path, dumps_json, expand_iri, graph_filename,
                   natural_key, now_iso)

CONTEXT = {
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "schema": "https://schema.org/",
    "wd": "http://www.wikidata.org/entity/",
    "dbr": "http://dbpedia.org/resource/",
    "dct": "http://purl.org/dc/terms/",
    "prov": "http://www.w3.org/ns/prov#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "prefLabel": {"@id": "skos:prefLabel", "@container": "@language"},
    "altLabel": {"@id": "skos:altLabel", "@container": "@language"},
    "definition": {"@id": "skos:definition", "@container": "@language"},
    "broader": {"@id": "skos:broader", "@type": "@id"},
    "narrower": {"@id": "skos:narrower", "@type": "@id"},
    "related": {"@id": "skos:related", "@type": "@id"},
    "exactMatch": {"@id": "skos:exactMatch", "@type": "@id"},
    "inScheme": {"@id": "skos:inScheme", "@type": "@id"},
    "hasTopConcept": {"@id": "skos:hasTopConcept", "@type": "@id"},
    "sameAs": {"@id": "schema:sameAs", "@type": "@id"},
    "sourceName": {"@id": "dct:source"},
    "retrievedAt": {"@id": "prov:generatedAtTime", "@type": "xsd:dateTime"},
}


class ExportError(SkosError):
    exit_code = 70


@dataclass
class ExportResult:
    graph_path: Path
    index_path: Path
    ttl_path: Path | None
    concepts: int
    relations: int


def _lang_key(lg: str) -> str:
    return "@none" if lg == "und" else lg


def scheme_iri(graph: Graph) -> str:
    return "urn:skospipe:scheme:" + graph_filename(graph.term, graph.root)[:-len(".jsonld")]


def _ref(cid: str) -> dict:
    return {"@id": cid}


def to_jsonld(graph: Graph, types: dict[str, list[str]]) -> dict:
    scheme = scheme_iri(graph)
    nodes = [{
        "@id": scheme,
        "@type": "skos:ConceptScheme",
        "prefLabel": {_lang_key(graph.lang): graph.term},
        "hasTopConcept": [_ref(graph.root)],
    }]
    for cid in sorted(graph.concepts, key=natural_key):
        c = graph.concepts[cid]
        n: dict = {
            "@id": cid,
            "@type": types[cid],
            "prefLabel": {_lang_key(k): v for k, v in sorted(c.labels.items())},
            "inScheme": scheme,
        }
        alt = {_lang_key(k): sorted(set(v) - {c.labels.get(k)}) for k, v in sorted(c.alt.items())}
        alt = {k: v for k, v in alt.items() if v}
        if alt:
            n["altLabel"] = alt
        if c.definitions:
            n["definition"] = {_lang_key(k): v for k, v in sorted(c.definitions.items())}
        for rel in ("broader", "narrower", "related"):
            vals = sorted(getattr(c, rel), key=natural_key)
            if vals:
                n[rel] = [_ref(v) for v in vals]
        if c.exact_match:
            n["exactMatch"] = [_ref(v) for v in sorted(c.exact_match, key=natural_key)]
        if c.urls:
            n["sameAs"] = sorted(c.urls)
        n["sourceName"] = sorted(c.sources)
        if c.retrieved_at:
            n["retrievedAt"] = c.retrieved_at
        nodes.append(n)
    return {"@context": CONTEXT, "@graph": nodes}


def verify_roundtrip(doc: dict, graph: Graph) -> None:
    """Nạp lại bằng rdflib và kiểm tra IRI (C-13, F-34)."""
    import rdflib
    from rdflib.namespace import RDF, SKOS

    g = rdflib.Graph()
    try:
        g.parse(data=json.dumps(doc), format="json-ld")
    except Exception as exc:
        raise ExportError(f"JSON-LD xuất ra không nạp được bằng rdflib: {exc}") from exc
    found = {str(s) for s in g.subjects(RDF.type, SKOS.Concept)}
    want = {expand_iri(c) for c in graph.concepts}
    if found != want:
        raise ExportError(f"IRI sau khi nạp lại khác mong đợi: thiếu {sorted(want - found)[:3]}, thừa {sorted(found - want)[:3]}")
    bad = [s for s in found if s.startswith(("wd:", "dbr:"))]
    if bad:
        raise ExportError(f"IRI chưa mở rộng tiền tố: {bad[:3]}")


def _relpath(target: Path, start: Path) -> str:
    return os.path.relpath(target, start).replace(os.sep, "/")


def update_index(index_path: Path, graph: Graph, graph_path: Path, sources: list[str], count: int, rels: int) -> None:
    index_path = Path(index_path)
    data = {"version": 1, "runs": []}
    if index_path.exists():
        try:
            data = json.loads(index_path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or not isinstance(data.get("runs"), list):
                raise ValueError("sai cấu trúc")
        except (OSError, ValueError):
            shutil.copyfile(index_path, index_path.with_suffix(".json.bad"))
            data = {"version": 1, "runs": []}
    rel = _relpath(graph_path, index_path.parent)
    retrieved = max((c.retrieved_at for c in graph.concepts.values() if c.retrieved_at), default=None)
    entry = {
        "term": graph.term, "root": graph.root, "graph_file": rel, "concepts": count, "relations": rels,
        "sources": sorted(sources), "stale": graph.stale, "truncated": graph.truncated,
        "cycles": len(graph.cycles), "retrieved_at": retrieved,
    }
    runs = [r for r in data["runs"] if r.get("graph_file") != rel] + [entry]
    runs.sort(key=lambda r: r["graph_file"])
    data = {"version": 1, "generated_at": now_iso(), "runs": runs}
    atomic_write_text(index_path, dumps_json(data))


def export(graph: Graph, types: dict[str, list[str]], jsonld_dir: Path, index_file: Path,
           sources: list[str], turtle: bool = False) -> ExportResult:
    jsonld_dir, index_file = Path(jsonld_dir), Path(index_file)
    check_output_path(jsonld_dir)
    check_output_path(index_file.parent)
    doc = to_jsonld(graph, types)
    verify_roundtrip(doc, graph)
    path = jsonld_dir / graph_filename(graph.term, graph.root)
    atomic_write_text(path, dumps_json(doc))
    ttl_path = None
    if turtle:
        import rdflib

        g = rdflib.Graph()
        g.parse(data=json.dumps(doc), format="json-ld")
        for p, ns in CONTEXT.items():
            if isinstance(ns, str):
                g.bind(p, ns)
        ttl_path = path.with_suffix(".ttl")
        atomic_write_text(ttl_path, g.serialize(format="turtle"))
    count = len(graph.concepts)
    rels = graph.relation_count()
    update_index(index_file, graph, path, sources, count, rels)
    return ExportResult(path, index_file, ttl_path, count, rels)


def load_graph_jsonld(path: Path) -> dict:
    """Nạp graph JSON-LD đã xuất: trả về {id: {labels, alt, broader, narrower, related, exact, root, truncated}}."""
    from .util import DataError

    try:
        doc = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise DataError(f"Không đọc được graph: {exc}") from exc
    nodes, root = {}, None
    for n in doc.get("@graph", []):
        t = n.get("@type")
        ts = t if isinstance(t, list) else [t]
        if "skos:ConceptScheme" in ts:
            tops = n.get("hasTopConcept") or []
            root = tops[0]["@id"] if tops else None
            continue
        if "skos:Concept" not in ts:
            continue
        nodes[n["@id"]] = {
            "labels": dict(n.get("prefLabel", {})),
            "alt": {k: list(v) for k, v in n.get("altLabel", {}).items()},
            "broader": [x["@id"] for x in n.get("broader", [])],
            "narrower": [x["@id"] for x in n.get("narrower", [])],
            "related": [x["@id"] for x in n.get("related", [])],
            "exact": [x["@id"] for x in n.get("exactMatch", [])],
        }
    return {"root": root, "nodes": nodes}
