"""Dataclass vault-native cho concept / collection / document (SPEC §3)."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ConceptModel:
    rel: str
    name: str
    iri: str | None = None
    identifier: str | None = None
    pref_label: dict = field(default_factory=dict)        # lang -> str
    alt_labels: dict = field(default_factory=dict)        # lang -> [str]
    definition: dict = field(default_factory=dict)         # lang -> str
    scheme_label: str | None = None                       # skos:inScheme gốc trong note
    scheme_id: str | None = None                          # id trong registry
    broader: list = field(default_factory=list)           # tên note đích (đã chuẩn hoá)
    narrower: list = field(default_factory=list)
    related: list = field(default_factory=list)
    status: str | None = None
    canonical: bool = False
    date_created: str | None = None
    date_modified: str | None = None
    in_language: str | None = None
    keywords: list = field(default_factory=list)
    types: list = field(default_factory=list)             # schema types (bỏ skos:Concept/DefinedTerm)
    unmapped_fields: list = field(default_factory=list)
    legacy: bool = False


@dataclass
class CollectionModel:
    rel: str
    name: str
    iri: str | None = None
    identifier: str | None = None
    description: str | None = None
    members: list = field(default_factory=list)           # tên note theo thứ tự
    has_reading_order: bool = False
    date_created: str | None = None
    date_modified: str | None = None
    in_language: str | None = None
    keywords: list = field(default_factory=list)
    types: list = field(default_factory=list)


@dataclass
class DocumentModel:
    rel: str
    name: str
    iri: str | None = None
    identifier: str | None = None
    about: list = field(default_factory=list)             # tên note khái niệm
    mentions: list = field(default_factory=list)          # tên note khái niệm
    source: str | None = None
    date_created: str | None = None
    date_modified: str | None = None
    in_language: str | None = None
    keywords: list = field(default_factory=list)
    types: list = field(default_factory=list)


@dataclass
class Classified:
    role: str                    # concept | collection | document | skip
    reason: str = ""
    model: object | None = None  # ConceptModel/CollectionModel/DocumentModel
