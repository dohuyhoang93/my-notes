"""Xuất vault-native thành JSON-LD SKOS (SPEC §3.3, §4, §9)."""
from __future__ import annotations

import json
from pathlib import Path

from .iri import SchemeRegistry, mint_iri, scheme_iri
from .util import (SkosError, atomic_write_text, check_output_path, dumps_json, sha256_bytes)
from .vault_model import CollectionModel, ConceptModel, DocumentModel


class VaultExportError(SkosError):
    """Export không hợp lệ (context/IRI/trùng id) — mã thoát 6 (SPEC §15)."""

    exit_code = 6


VAULT_CONTEXT = {
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "schema": "https://schema.org/",
    "dct": "http://purl.org/dc/terms/",
    "prov": "http://www.w3.org/ns/prov#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "prefLabel": {"@id": "skos:prefLabel", "@container": "@language"},
    "altLabel": {"@id": "skos:altLabel", "@container": "@language"},
    "definition": {"@id": "skos:definition", "@container": "@language"},
    "broader": {"@id": "skos:broader", "@type": "@id"},
    "narrower": {"@id": "skos:narrower", "@type": "@id"},
    "related": {"@id": "skos:related", "@type": "@id"},
    "inScheme": {"@id": "skos:inScheme", "@type": "@id"},
    "exactMatch": {"@id": "skos:exactMatch", "@type": "@id"},
    "member": {"@id": "skos:member", "@type": "@id"},
    "memberList": {"@id": "skos:memberList", "@type": "@id", "@container": "@list"},
    "hasTopConcept": {"@id": "skos:hasTopConcept", "@type": "@id"},
    "topConceptOf": {"@id": "skos:topConceptOf", "@type": "@id"},
}


def _ref(iri: str) -> dict:
    return {"@id": iri}


def _lang_key(lg: str) -> str:
    return "@none" if not lg or lg == "und" else lg


def _lang_map(d: dict) -> dict:
    return {_lang_key(k): v for k, v in sorted(d.items()) if v}


def is_archived(m: ConceptModel) -> bool:
    return (m.status or "").casefold() == "archived"


def _closure(start_iri: str, adj: dict) -> set:
    seen, stack = set(), list(adj.get(start_iri, ()))
    while stack:
        x = stack.pop()
        if x in seen:
            continue
        seen.add(x)
        stack.extend(adj.get(x, ()))
    return seen


def build_export(classified, registry: SchemeRegistry, iri_base: str = "urn:hoangvault",
                 documents: bool = False, top_concepts_max: int = 20) -> tuple[dict, dict]:
    concepts: list[ConceptModel] = [c.model for c in classified if c.role == "concept"]
    collections: list[CollectionModel] = [c.model for c in classified if c.role == "collection"]
    docs: list[DocumentModel] = [c.model for c in classified if c.role == "document"]

    # --- identifier bắt buộc + duy nhất (V-22, V-29) ---
    missing = [m.name for m in [*concepts, *collections, *docs] if not m.identifier]
    if missing:
        raise VaultExportError("Thiếu identifier (V-22): " + ", ".join(sorted(missing)[:8]))
    seen, dups = set(), []
    for kind, m in [("concept", c) for c in concepts] + [("collection", c) for c in collections] + \
                   [("document", d) for d in docs]:
        key = (kind, m.identifier)
        if key in seen:
            dups.append(f"{kind}:{m.identifier}")
        seen.add(key)
    if dups:
        raise VaultExportError("Trùng identifier/IRI (V-29): " + ", ".join(sorted(dups)[:8]))

    name_to_iri: dict[str, str] = {}
    key_map: dict[str, set] = {}

    def _add_key(key: str, iri: str) -> None:
        if key and key.strip():
            key_map.setdefault(key.strip().casefold(), set()).add(iri)

    for c in concepts:
        c.iri = mint_iri("concept", c.identifier, iri_base)
        name_to_iri[c.name] = c.iri
        _add_key(c.name, c.iri)
        for v in c.pref_label.values():
            _add_key(v, c.iri)
        for vs in c.alt_labels.values():
            for v in vs:
                _add_key(v, c.iri)

    name_cf: dict[str, str] = {n.casefold(): i for n, i in name_to_iri.items()}

    def resolve_target(tgt: str) -> str | None:
        # Wikilink Obsidian phân giải theo TÊN FILE trước. Tên note chính xác thắng nhãn phụ: trước đây
        # `[[Encapsulation]]` bị bỏ vì chữ đó vừa là tên note vừa là altLabel của note khác (khớp 2 => "mơ hồ").
        exact = name_cf.get(tgt.strip().casefold())
        if exact:
            return exact
        hits = key_map.get(tgt.strip().casefold())
        return next(iter(hits)) if hits and len(hits) == 1 else None

    def why_unresolved(tgt: str) -> str:
        hits = key_map.get(tgt.strip().casefold())
        if hits and len(hits) > 1:
            return f"mơ hồ: nhãn khớp {len(hits)} khái niệm và không trùng tên note nào"
        return "đích không phải khái niệm (tài liệu/MOC) hoặc chưa có note"

    unresolved: list[dict] = []
    s27_dropped: list[dict] = []
    for c in concepts:
        c.scheme_id = registry.resolve(c.scheme_label).id if registry.resolve(c.scheme_label) else registry.inbox_id

    # --- cạnh + nghịch đảo ---
    broader: dict[str, set] = {c.iri: set() for c in concepts}
    narrower: dict[str, set] = {c.iri: set() for c in concepts}
    related: dict[str, set] = {c.iri: set() for c in concepts}
    for c in concepts:
        for tgt in c.broader:
            iri = resolve_target(tgt)
            if iri and iri != c.iri:
                broader[c.iri].add(iri)
                narrower[iri].add(c.iri)
            elif not iri:
                unresolved.append({"note": c.name, "field": "broader", "target": tgt, "reason": why_unresolved(tgt)})
        for tgt in c.narrower:
            iri = resolve_target(tgt)
            if iri and iri != c.iri:
                narrower[c.iri].add(iri)
                broader[iri].add(c.iri)
            elif not iri:
                unresolved.append({"note": c.name, "field": "narrower", "target": tgt, "reason": why_unresolved(tgt)})
        for tgt in c.related:
            iri = resolve_target(tgt)
            if iri and iri != c.iri:
                related[c.iri].add(iri)
            elif not iri:
                unresolved.append({"note": c.name, "field": "related", "target": tgt, "reason": why_unresolved(tgt)})

    # S27: bỏ related trùng quan hệ cha–con (transitive)
    for c in concepts:
        blocked = _closure(c.iri, broader) | _closure(c.iri, narrower)
        drop = related[c.iri] & blocked
        if drop:
            s27_dropped.append({"note": c.name, "dropped": sorted(drop)})
            related[c.iri] -= drop

    # --- node concept ---
    concept_nodes = []
    archived_nodes = []
    for c in sorted(concepts, key=lambda x: x.iri):
        node = {
            "@id": c.iri,
            "@type": ["skos:Concept", *c.types],
            "prefLabel": _lang_map(c.pref_label) or {_lang_key(c.in_language): c.name},
            "inScheme": _ref(scheme_iri(c.scheme_id, iri_base)),
        }
        alt = {k: v for k, v in _lang_map(c.alt_labels).items() if v}
        if alt:
            node["altLabel"] = {k: sorted(set(v)) for k, v in alt.items()}
        if c.definition:
            node["definition"] = _lang_map(c.definition)
        if broader[c.iri]:
            node["broader"] = [_ref(x) for x in sorted(broader[c.iri])]
        if narrower[c.iri]:
            node["narrower"] = [_ref(x) for x in sorted(narrower[c.iri])]
        if related[c.iri]:
            node["related"] = [_ref(x) for x in sorted(related[c.iri])]
        if c.status:
            node["creativeWorkStatus"] = c.status
        if c.date_created:
            node["dct:created"] = c.date_created
        if c.date_modified:
            node["dct:modified"] = c.date_modified
        if c.in_language:
            node["inLanguage"] = c.in_language
        if c.keywords:
            node["keywords"] = list(c.keywords)
        if is_archived(c) and c.date_modified:
            node["prov:invalidatedAtTime"] = c.date_modified
        (archived_nodes if is_archived(c) else concept_nodes).append(node)

    # --- top concept theo scheme (dựa broader gốc, không archived) ---
    top_by_scheme: dict[str, list] = {}
    for c in concepts:
        if is_archived(c) or broader[c.iri]:
            continue
        top_by_scheme.setdefault(c.scheme_id, []).append(c.iri)
    top_warnings = []
    for sid in registry.ids():
        tops = top_by_scheme.get(sid, [])
        if len(tops) == 0 or len(tops) > top_concepts_max:
            top_warnings.append({"scheme": sid, "top": len(tops)})

    # --- node scheme (đủ 19) ---
    scheme_nodes = []
    for s in registry.schemes:
        node = {
            "@id": scheme_iri(s.id, iri_base),
            "@type": "skos:ConceptScheme",
            "prefLabel": _lang_map(s.pref_label) or {"en": s.label},
            "dct:identifier": s.id,
        }
        tops = top_by_scheme.get(s.id, [])
        if tops:
            node["hasTopConcept"] = [_ref(x) for x in sorted(tops)]
        scheme_nodes.append(node)

    # --- collection ---
    collection_nodes = []
    for col in collections:
        col.iri = mint_iri("collection", col.identifier, iri_base)
        members = [(n, resolve_target(n)) for n in col.members]
        resolved = [(n, iri) for n, iri in members if iri]
        for n, iri in members:
            if not iri:
                unresolved.append({"note": col.name, "field": "hasPart", "target": n, "reason": "thành viên MOC không phải khái niệm (tài liệu/MOC khác) hoặc chưa có note"})
        node = {
            "@id": col.iri,
            "@type": ["schema:CollectionPage", *col.types],
            "name": col.name,
        }
        if col.description:
            node["description"] = col.description
        if col.date_created:
            node["dct:created"] = col.date_created
        if col.date_modified:
            node["dct:modified"] = col.date_modified
        if col.in_language:
            node["inLanguage"] = col.in_language
        if col.keywords:
            node["keywords"] = list(col.keywords)
        if col.has_reading_order:
            node["memberList"] = [_ref(iri) for _n, iri in resolved]
        else:
            node["member"] = [_ref(iri) for _n, iri in resolved]
        collection_nodes.append(node)

    # --- document ---
    document_nodes = []
    if documents:
        for d in sorted(docs, key=lambda x: x.name):
            d.iri = mint_iri("document", d.identifier, iri_base)
            node = {"@id": d.iri, "@type": d.types or ["schema:CreativeWork"], "name": d.name}
            about = [resolve_target(n) for n in d.about if resolve_target(n)]
            mentions = [resolve_target(n) for n in d.mentions if resolve_target(n)]
            for n in d.about:
                if not resolve_target(n):
                    unresolved.append({"note": d.name, "field": "about", "target": n, "reason": "`about` không khớp khái niệm nào"})
            if about:
                node["schema:about"] = [_ref(x) for x in sorted(set(about))]
            if mentions:
                node["schema:mentions"] = [_ref(x) for x in sorted(set(mentions))]
            if d.source:
                node["dct:source"] = d.source
            if d.date_created:
                node["dct:created"] = d.date_created
            if d.date_modified:
                node["dct:modified"] = d.date_modified
            if d.in_language:
                node["inLanguage"] = d.in_language
            if d.keywords:
                node["keywords"] = list(d.keywords)
            document_nodes.append(node)

    graph = [*scheme_nodes, *concept_nodes, *collection_nodes, *document_nodes]
    doc = {"@context": VAULT_CONTEXT, "@graph": graph}
    stats = {
        "concepts": len(concept_nodes),
        "archived": len(archived_nodes),
        "schemes": len(scheme_nodes),
        "collections": len(collection_nodes),
        "documents": len(document_nodes),
        "relations": sum(len(broader[c.iri]) for c in concepts),
        "unresolved": unresolved,
        "s27_dropped": s27_dropped,
        "top_warnings": top_warnings,
    }
    return doc, stats


def verify_export(doc: dict, expected_concepts: int, expected_schemes: int, expected_collections: int) -> None:
    """Nạp lại bằng rdflib và kiểm tập IRI + object quan hệ là IRI (SPEC §9.3)."""
    import rdflib
    from rdflib.namespace import RDF, SKOS

    g = rdflib.Graph()
    try:
        g.parse(data=json.dumps(doc), format="json-ld")
    except Exception as exc:
        raise VaultExportError(f"JSON-LD không nạp được bằng rdflib: {exc}") from exc
    n_concepts = len(set(g.subjects(RDF.type, SKOS.Concept)))
    if n_concepts != expected_concepts:
        raise VaultExportError(f"Số skos:Concept sau roundtrip {n_concepts} != {expected_concepts}")
    n_schemes = len(set(g.subjects(RDF.type, SKOS.ConceptScheme)))
    if n_schemes != expected_schemes:
        raise VaultExportError(f"Số skos:ConceptScheme {n_schemes} != {expected_schemes}")
    # mọi object của broader/narrower/related/inScheme phải là IRI (không literal)
    for pred in (SKOS.broader, SKOS.narrower, SKOS.related, SKOS.inScheme):
        for _s, _p, o in g.triples((None, pred, None)):
            if isinstance(o, rdflib.Literal):
                raise VaultExportError(f"Object của {pred} là literal, không phải IRI: {o}")


def export_vault(classified, registry: SchemeRegistry, out_path: Path, iri_base: str = "urn:hoangvault",
                 documents: bool = False, top_concepts_max: int = 20) -> dict:
    doc, stats = build_export(classified, registry, iri_base, documents, top_concepts_max)
    verify_export(doc, stats["concepts"], stats["schemes"], stats["collections"])
    out_path = Path(out_path)
    check_output_path(out_path)
    atomic_write_text(out_path, dumps_json(doc))
    stats["path"] = str(out_path)
    stats["sha256"] = sha256_bytes(out_path.read_bytes())
    return stats


def vault_signature(classified) -> str:
    """Hash tổng các note tham gia (dùng cho --check-export / AC-09)."""
    h = __import__("hashlib").sha256()
    for c in sorted(classified, key=lambda x: x.role + ":" + x.model.name if x.model else x.role):
        if c.model is None:
            continue
        h.update((c.role + "\x1f" + c.model.name + "\x1f" + json.dumps(
            c.model.__dict__, sort_keys=True, ensure_ascii=False, default=str)).encode("utf-8"))
    return h.hexdigest()
