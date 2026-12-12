"""FR-04: gắn kiểu schema.org. Chỉ mang tính phân loại (schema.org không có quan hệ khái niệm)."""
from __future__ import annotations

import json
from pathlib import Path

from .graph_builder import Graph, ancestors
from .util import DataError, SkosError

# Tập hạt giống "trừu tượng" (mã Wikidata). CHƯA kiểm chứng với Wikidata thật (F-33). Cấu hình lại được.
ABSTRACT_SEEDS = frozenset({
    "wd:Q151885",    # concept
    "wd:Q7184903",   # abstract object
    "wd:Q11862829",  # academic discipline
    "wd:Q2465832",   # branch of science
    "wd:Q17737",     # theory
})

# Bản chọn lọc các kiểu schema.org thường dùng. Dùng --schema-vocab để kiểm bằng bộ đầy đủ.
DEFAULT_ALLOWED = frozenset("""
Thing Intangible DefinedTerm DefinedTermSet CategoryCode CategoryCodeSet Class Property Enumeration
CreativeWork Article ScholarlyArticle Book Course Dataset WebPage WebSite Report Thesis Review Recipe
Movie TVSeries Episode MusicRecording MusicAlbum MusicGroup Photograph ImageObject VideoObject AudioObject
Collection CreativeWorkSeries Periodical Game VideoGame SoftwareApplication SoftwareSourceCode MobileApplication
Event Organization Corporation NGO GovernmentOrganization LocalBusiness EducationalOrganization CollegeOrUniversity
Person Place AdministrativeArea Country State City Landform Mountain Product Brand Service Offer Order Invoice
Language Quantity Distance Duration Energy Mass Rating StructuredValue QuantitativeValue MonetaryAmount PropertyValue
Role Occupation Skill Audience Taxon Action MedicalEntity MedicalCondition Drug BioChemEntity Gene Protein
Question Answer Comment Message JobPosting Vehicle Car Demand Season
""".split())


class SchemaVocabError(SkosError):
    exit_code = 70


def load_vocab(path: Path) -> frozenset:
    """Nạp bộ từ vựng schema.org đầy đủ (JSON-LD hoặc Turtle)."""
    path = Path(path)
    if not path.is_file():
        raise DataError(f"Không thấy --schema-vocab: {path}")
    names = set()

    def strip(i: str) -> str:
        for p in ("schema:", "https://schema.org/", "http://schema.org/"):
            if i.startswith(p):
                return i[len(p):]
        return ""

    if path.suffix.lower() in (".jsonld", ".json"):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise DataError(f"--schema-vocab hỏng: {exc}") from exc
        for node in doc.get("@graph", []):
            t = node.get("@type")
            ts = t if isinstance(t, list) else [t]
            if "rdfs:Class" in ts or "http://www.w3.org/2000/01/rdf-schema#Class" in ts:
                nm = strip(node.get("@id", ""))
                if nm:
                    names.add(nm)
    else:
        import rdflib
        from rdflib.namespace import RDF, RDFS

        g = rdflib.Graph()
        try:
            g.parse(str(path))
        except Exception as exc:
            raise DataError(f"--schema-vocab hỏng: {exc}") from exc
        for s in g.subjects(RDF.type, RDFS.Class):
            nm = strip(str(s))
            if nm:
                names.add(nm)
    if not names:
        raise DataError("--schema-vocab không có lớp nào")
    return frozenset(names)


def map_types(graph: Graph, allowed: frozenset = DEFAULT_ALLOWED, seeds: frozenset = ABSTRACT_SEEDS) -> dict[str, list[str]]:
    """Trả về {id: [kiểu CURIE]} theo thứ tự cố định. Kiểu ngoài danh sách cho phép là lỗi nội bộ (F-32)."""
    out: dict[str, list[str]] = {}
    for cid in sorted(graph.concepts):
        c = graph.concepts[cid]
        types = ["Thing"]
        anc = ancestors(graph.concepts, cid)
        pool = set(c.types) | anc
        for a in anc:
            pool |= graph.concepts[a].types
        abstract = bool(pool & seeds)
        if c.defined_term:
            types += ["Intangible", "DefinedTerm"]
        elif abstract:
            types.append("Intangible")
        for t in types:
            if t not in allowed:
                raise SchemaVocabError(f"Kiểu schema.org không có trong danh sách cho phép: {t}")
        out[cid] = ["skos:Concept"] + [f"schema:{t}" for t in types]
    return out
