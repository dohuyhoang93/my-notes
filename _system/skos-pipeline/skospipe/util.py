"""Tiện ích chung: chuẩn hóa văn bản, tên file, ghi file nguyên tử, JSON ổn định."""
from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

PREFIXES = {
    "wd": "http://www.wikidata.org/entity/",
    "dbr": "http://dbpedia.org/resource/",
}

WINDOWS_RESERVED = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}

# Ký tự không tách được bằng NFD
_FOLD_EXTRA = {"đ": "d", "Đ": "D", "ø": "o", "Ø": "O", "ł": "l", "Ł": "L"}


class SkosError(Exception):
    """Lỗi có mã thoát riêng."""

    exit_code = 70


class UsageError(SkosError):
    exit_code = 64


class DataError(SkosError):
    exit_code = 65


class NotFoundError(SkosError):
    exit_code = 2

    def __init__(self, message: str, suggestions: list | None = None):
        super().__init__(message)
        self.suggestions = suggestions or []


class NetworkError(SkosError):
    exit_code = 3


class AmbiguousError(SkosError):
    exit_code = 4

    def __init__(self, message: str, candidates: list):
        super().__init__(message)
        self.candidates = candidates


def nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def norm_space(text: str) -> str:
    return re.sub(r"\s+", " ", nfc(text)).strip()


def fold_key(text: str) -> str:
    """Khóa so sánh: NFC, gập hoa thường, gọn khoảng trắng."""
    return norm_space(text).casefold()


def strip_diacritics(text: str) -> str:
    out = []
    for ch in nfc(text):
        if ch in _FOLD_EXTRA:
            out.append(_FOLD_EXTRA[ch])
            continue
        for c in unicodedata.normalize("NFD", ch):
            if unicodedata.category(c) != "Mn":
                out.append(c)
    return "".join(out)


def slugify(text: str, max_len: int = 60) -> str:
    base = strip_diacritics(norm_space(text)).lower()
    base = re.sub(r"[^a-z0-9]+", "_", base).strip("_")
    base = base[:max_len].strip("_")
    if not base:
        base = "x" + hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]
    if base in WINDOWS_RESERVED:
        base = base + "_"
    return base


def safe_id_part(concept_id: str) -> str:
    """Phần mã dùng trong tên file: wd:Q11660 -> Q11660."""
    tail = re.split(r"[:/#]", concept_id.rstrip("/#"))[-1] or concept_id
    tail = re.sub(r"[^A-Za-z0-9_\-]+", "_", strip_diacritics(tail)).strip("_")
    if not tail:
        tail = hashlib.sha1(concept_id.encode("utf-8")).hexdigest()[:8]
    return tail[:40]


def graph_filename(term: str, concept_id: str) -> str:
    return f"{slugify(term)}__{safe_id_part(concept_id)}.jsonld"


def compact_iri(iri: str) -> str:
    for p, ns in PREFIXES.items():
        if iri.startswith(ns):
            return f"{p}:{iri[len(ns):]}"
    return iri


def expand_iri(cid: str) -> str:
    if ":" in cid:
        p, rest = cid.split(":", 1)
        if p in PREFIXES:
            return PREFIXES[p] + rest
    return cid


def natural_key(cid: str):
    """Sắp xếp tự nhiên: wd:Q2 < wd:Q10."""
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", cid)]


def now_iso() -> str:
    fixed = os.environ.get("SKOSPIPE_FIXED_TIME")
    if fixed:
        return fixed
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def dumps_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True, default=str) + "\n"


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".tmp_skos_", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        if path.exists():
            try:
                os.chmod(tmp, path.stat().st_mode & 0o7777)
            except OSError:
                pass
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def atomic_write_text(path: Path, text: str) -> None:
    atomic_write_bytes(path, text.encode("utf-8"))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_within(child: Path, parent: Path) -> bool:
    try:
        child = Path(os.path.realpath(child))
        parent = Path(os.path.realpath(parent))
        child.relative_to(parent)
        return True
    except ValueError:
        return False


FORBIDDEN_DIRS = {".obsidian", ".git", ".trash"}


def check_output_path(path: Path) -> None:
    """Cấm ghi vào .obsidian, .git, .trash."""
    parts = {p.lower() for p in Path(os.path.realpath(path)).parts}
    bad = parts & FORBIDDEN_DIRS
    if bad:
        raise UsageError(f"Không được ghi vào thư mục cấm: {sorted(bad)[0]} ({path})")
