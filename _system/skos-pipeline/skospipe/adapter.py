"""Adapter: phân loại note và chuẩn hoá thành model (SPEC §3, §8)."""
from __future__ import annotations

import re

from .frontmatter import as_links, link_target
from .vault_model import Classified, CollectionModel, ConceptModel, DocumentModel

CONCEPT_ONLY_TYPES = {"skos:concept", "schema:definedterm"}
DOC_TYPE_RE = re.compile(r"schema:(techarticle|scholarlyarticle|howto|analysisnewsarticle|report|article|newsarticle)\b", re.I)

# Các trường đã được ánh xạ trong SPEC §3.1; phần còn lại vào unmapped_fields.
CONCEPT_KNOWN = {
    "@context", "@type", "identifier", "name", "skos:prefLabel", "skos:altLabel", "skos:definition",
    "skos:inScheme", "skos:broader", "skos:narrower", "skos:related", "creativeWorkStatus", "canonical",
    "dateCreated", "dateModified", "inLanguage", "keywords", "tags", "source", "aliases", "type",
}
DOC_KNOWN = {
    "@context", "@type", "identifier", "name", "alternateName", "genre", "about", "mentions", "isPartOf",
    "dateCreated", "dateModified", "inLanguage", "keywords", "tags", "source", "creativeWorkStatus", "aliases",
}


def _types(fm: dict) -> list[str]:
    v = fm.get("@type")
    if v is None:
        v = fm.get("type")
    if isinstance(v, str):
        return [v]
    if isinstance(v, list):
        return [str(x) for x in v if isinstance(x, str)]
    return []


def _has_type(types: list[str], needle: str) -> bool:
    n = needle.casefold()
    return any(t.strip().casefold() == n for t in types)


def _has_doc_type(types: list[str]) -> bool:
    return any(DOC_TYPE_RE.search(t) for t in types)


def _present(fm: dict, key: str) -> bool:
    v = fm.get(key)
    if v is None:
        return False
    if isinstance(v, str):
        return bool(v.strip())
    if isinstance(v, (list, dict)):
        return len(v) > 0
    return True


def classify(fm: dict | None, name: str, body: str = "") -> Classified:
    """Áp dụng thứ tự 8 bước của SPEC §8; dừng ở kết quả đầu tiên."""
    if not fm:
        return Classified("skip", "no_frontmatter")
    types = _types(fm)
    # 2
    if _has_type(types, "skos:Concept"):
        return Classified("concept", "native:skos:Concept", build_concept(fm, name))
    # 3
    if _has_type(types, "schema:DefinedTerm") and _present(fm, "skos:prefLabel"):
        return Classified("concept", "native:DefinedTerm+prefLabel", build_concept(fm, name))
    # 4
    if _has_type(types, "schema:CollectionPage") or _present(fm, "hasPart"):
        return Classified("collection", "native:CollectionPage/hasPart", build_collection(fm, name, body))
    # 5
    if _has_doc_type(types) or _present(fm, "about") or _present(fm, "mentions"):
        return Classified("document", "native:document", build_document(fm, name))
    # 6
    if str(fm.get("type", "")).strip().casefold() == "concept":
        return Classified("concept", "legacy:type", build_concept(fm, name, legacy=True))
    # 7
    if _present(fm, "prefLabel") and not fm.get("@type"):
        return Classified("concept", "legacy:prefLabel", build_concept(fm, name, legacy=True))
    # 8
    return Classified("skip", "unclassified")


# ---------------- ngôn ngữ & literal ----------------

def _is_ascii_printable(s: str) -> bool:
    return all(0x20 <= ord(c) <= 0x7E for c in s)


def tag_label(value: str, default_lang: str = "und") -> tuple[str, str]:
    """Trả về (lang, text) theo quy tắc 3.2 của SPEC."""
    text = value.strip()
    low = text.casefold()
    if low.startswith("en:"):
        return "en", text[3:].strip()
    if low.startswith("vi:"):
        return "vi", text[3:].strip()
    if not text:
        return default_lang, text
    if _is_ascii_printable(text):
        return "en", text
    return "vi", text


def _lang_of(fm: dict) -> str:
    v = fm.get("inLanguage")
    return str(v).strip() if isinstance(v, str) and v.strip() else "und"


def _pref_labels(fm: dict, default_lang: str) -> dict:
    v = fm.get("skos:prefLabel", fm.get("prefLabel"))
    if isinstance(v, dict):
        return {str(k): str(x) for k, x in v.items() if isinstance(x, str) and x.strip()}
    if isinstance(v, str) and v.strip():
        return {default_lang: v.strip()}
    return {}


def _alt_labels(fm: dict, default_lang: str) -> dict:
    v = fm.get("skos:altLabel", fm.get("altLabel"))
    out: dict[str, list[str]] = {}
    for item in as_links(v)[0] if v is not None else []:
        lg, text = tag_label(item, default_lang)
        if text and text not in out.setdefault(lg, []):
            out[lg].append(text)
    return out


def _definition(fm: dict, default_lang: str) -> dict:
    v = fm.get("skos:definition", fm.get("definition"))
    if isinstance(v, dict):
        return {str(k): str(x) for k, x in v.items() if isinstance(x, str) and x.strip()}
    if isinstance(v, str) and v.strip():
        return {default_lang: v.strip()}
    return {}


def _rel_names(fm: dict, key: str) -> list[str]:
    raw, _ = as_links(fm.get(key))
    out = []
    for r in raw:
        t = link_target(r)
        if t and t not in out:
            out.append(t)
    return out


def _strings(value) -> list[str]:
    out = []
    if isinstance(value, str):
        out.append(value)
    elif isinstance(value, list):
        for x in value:
            out.extend(_strings(x))
    return out


def _schema_types(types: list[str]) -> list[str]:
    return [t for t in types if t.strip().casefold() not in CONCEPT_ONLY_TYPES]


# ---------------- build models ----------------

def build_concept(fm: dict, name: str, legacy: bool = False) -> ConceptModel:
    lang = _lang_of(fm)
    ident = fm.get("identifier")
    m = ConceptModel(
        rel="", name=name,
        identifier=str(ident).strip() if ident is not None else None,
        pref_label=_pref_labels(fm, lang),
        alt_labels=_alt_labels(fm, lang),
        definition=_definition(fm, lang),
        scheme_label=(str(fm.get("skos:inScheme")).strip() if fm.get("skos:inScheme") else None),
        broader=_rel_names(fm, "skos:broader"),
        narrower=_rel_names(fm, "skos:narrower"),
        related=_rel_names(fm, "skos:related"),
        status=(str(fm["creativeWorkStatus"]).strip() if fm.get("creativeWorkStatus") else None),
        canonical=bool(fm.get("canonical")),
        date_created=_scalar(fm.get("dateCreated")),
        date_modified=_scalar(fm.get("dateModified")),
        in_language=lang,
        keywords=_strings(fm.get("keywords")),
        types=_schema_types(_types(fm)),
        legacy=legacy,
    )
    m.unmapped_fields = sorted(k for k in fm if k not in CONCEPT_KNOWN)
    return m


def build_document(fm: dict, name: str) -> DocumentModel:
    lang = _lang_of(fm)
    ident = fm.get("identifier")
    m = DocumentModel(
        rel="", name=name,
        identifier=str(ident).strip() if ident is not None else None,
        about=_strings(fm.get("about")),
        mentions=[link_target(r) for r in as_links(fm.get("mentions"))[0] if link_target(r)],
        source=_scalar(fm.get("source")),
        date_created=_scalar(fm.get("dateCreated")),
        date_modified=_scalar(fm.get("dateModified")),
        in_language=lang,
        keywords=_strings(fm.get("keywords")),
        types=_schema_types(_types(fm)),
    )
    return m


_READING_RE = re.compile(r"^##\s+.*Đường đọc", re.M)


def reading_order(body: str) -> list[str] | None:
    """Lấy danh sách wikilink theo thứ tự trong mục 'Đường đọc', None nếu không có."""
    m = _READING_RE.search(body)
    if not m:
        return None
    start = m.end()
    nxt = re.search(r"^##\s+", body[start:], re.M)
    section = body[start:start + nxt.start()] if nxt else body[start:]
    out = []
    for wl in re.finditer(r"\[\[([^\[\]\n]+?)\]\]", section):
        t = link_target(wl.group(0))
        if t and t not in out:
            out.append(t)
    return out or None


def build_collection(fm: dict, name: str, body: str = "") -> CollectionModel:
    lang = _lang_of(fm)
    ident = fm.get("identifier")
    order = reading_order(body)
    if order:
        members, has_order = order, True
    else:
        members = sorted({link_target(r) for r in as_links(fm.get("hasPart"))[0] if link_target(r)})
        has_order = False
    desc = fm.get("description")
    return CollectionModel(
        rel="", name=name,
        identifier=str(ident).strip() if ident is not None else None,
        description=str(desc).strip() if isinstance(desc, str) and desc.strip() else None,
        members=members, has_reading_order=has_order,
        date_created=_scalar(fm.get("dateCreated")),
        date_modified=_scalar(fm.get("dateModified")),
        in_language=lang,
        keywords=_strings(fm.get("keywords")),
        types=_schema_types(_types(fm)),
    )


def _scalar(v):
    if v is None:
        return None
    return str(v).strip()
