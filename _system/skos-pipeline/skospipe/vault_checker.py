"""FR-06/FR-07: quét vault, kiểm tra quy tắc V-xx, sinh bản vá."""
from __future__ import annotations

import difflib
import hashlib
import json
import os
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from .frontmatter import (CLEAN_LINK_RE, FrontmatterError, WIKILINK_RE, as_links, body_links, link_target,
                          parse_head, split_text)
from .graph_builder import scc_cycles
from .schema_mapper import DEFAULT_ALLOWED
from .util import fold_key, is_within, natural_key, sha256_bytes

SEV_ORDER = {"Error": 0, "Warning": 1, "Info": 2}
CONCEPT_KEYS = ("prefLabel", "altLabel", "broader", "narrower", "related", "concept_id", "schema_type")
REL_FIELDS = ("broader", "narrower", "related")
CORRECT_SKOS = "http://www.w3.org/2004/02/skos/core#"
CORRECT_SCHEMA = "https://schema.org/"
NATIVE_KNOWN = {
    "@context", "@type", "identifier", "name", "prefLabel", "altLabel", "definition", "inScheme",
    "broader", "narrower", "related", "creativeWorkStatus", "canonical", "dateCreated", "dateModified",
    "inLanguage", "keywords", "tags", "source", "aliases", "genre", "about", "mentions", "isPartOf",
    "hasPart", "description", "alternateName", "version",
    "skos:prefLabel", "skos:altLabel", "skos:definition", "skos:inScheme", "skos:broader",
    "skos:narrower", "skos:related",
}


def _at_types(fm: dict) -> list[str]:
    v = fm.get("@type")
    if isinstance(v, str):
        return [v]
    if isinstance(v, list):
        return [str(x) for x in v]
    return []


@dataclass
class Note:
    rel: str
    name: str
    sha: str
    has_fm: bool = False
    fm: dict | None = None
    error: str | None = None
    body_targets: set = field(default_factory=set)


@dataclass
class Scan:
    root: Path
    notes: dict = field(default_factory=dict)
    no_frontmatter: int = 0
    errors: int = 0


@dataclass
class Finding:
    rule: str
    severity: str
    note: str
    message: str
    suggestion: str = ""
    patch_ids: list = field(default_factory=list)

    def to_dict(self):
        return {"rule": self.rule, "severity": self.severity, "note": self.note, "message": self.message,
                "suggestion": self.suggestion, "patch_ids": sorted(self.patch_ids)}


@dataclass
class Patch:
    id: str
    note: str
    rule: str
    sha: str
    description: str
    ops: list

    def to_dict(self):
        return {"id": self.id, "note": self.note, "rule": self.rule, "sha256": self.sha,
                "description": self.description, "ops": self.ops}


@dataclass
class CheckConfig:
    allowed_schema: frozenset = DEFAULT_ALLOWED
    langs: tuple = ("en", "vi")
    exclude: tuple = ()
    exclude_paths: tuple = ()     # đường dẫn tuyệt đối của thư mục đầu ra
    registry: object | None = None   # SchemeRegistry (SPEC §5) — None thì bỏ qua V-23/V-30
    top_max: int = 20


@dataclass
class CheckResult:
    findings: list = field(default_factory=list)
    patches: dict = field(default_factory=dict)
    missing_in_vault: list = field(default_factory=list)
    not_in_graph: list = field(default_factory=list)
    matched: dict = field(default_factory=dict)
    concept_notes: int = 0
    graph_checked: bool = False


# ---------------- quét ----------------
def scan_vault(root: Path, cfg: CheckConfig) -> Scan:
    root = Path(root)
    scan = Scan(root=root)
    excl_names = {e.casefold() for e in cfg.exclude}
    excl_paths = [os.path.realpath(p) for p in cfg.exclude_paths]
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        keep = []
        for d in sorted(dirnames):
            full = os.path.join(dirpath, d)
            if d.startswith(".") or d.casefold() in excl_names or os.path.islink(full):
                continue
            real = os.path.realpath(full)
            if any(real == p or real.startswith(p + os.sep) for p in excl_paths):
                continue
            keep.append(d)
        dirnames[:] = keep
        for fn in sorted(filenames):
            if not fn.lower().endswith(".md"):
                continue
            full = os.path.join(dirpath, fn)
            if os.path.islink(full):
                continue
            rel = Path(os.path.relpath(full, root)).as_posix()
            try:
                data = Path(full).read_bytes()
            except OSError as exc:
                scan.notes[rel] = Note(rel, fn[:-3], "", error=f"Không đọc được file: {exc.__class__.__name__}")
                scan.errors += 1
                continue
            note = Note(rel=rel, name=fn[:-3], sha=sha256_bytes(data))
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                note.error = "Không phải UTF-8 hợp lệ"
                scan.errors += 1
                scan.notes[rel] = note
                continue
            sp = split_text(text)
            note.has_fm = sp.has_fm
            note.body_targets = body_links(sp.body)
            if sp.has_fm:
                try:
                    note.fm = parse_head(sp.head_lines)
                except FrontmatterError as exc:
                    note.error = str(exc)
                    scan.errors += 1
            else:
                scan.no_frontmatter += 1
            scan.notes[rel] = note
    return scan


# ---------------- tiện ích ----------------
def _types(fm: dict) -> list[str]:
    v = fm.get("type")
    vals, _ = as_links(v if isinstance(v, list) else [v] if isinstance(v, str) else [])
    return [str(x).strip().casefold() for x in vals]


def _is_concept(fm: dict | None) -> bool:
    """Check if note is a concept using either @type (native) or type (legacy)."""
    if not fm:
        return False
    # Native: @type contains skos:Concept or schema:DefinedTerm
    at = fm.get("@type")
    if at:
        at_list = at if isinstance(at, list) else [at]
        for t in at_list:
            if "skos:Concept" in t or "schema:DefinedTerm" in t:
                return True
    # Legacy: type == "concept"
    if fm.get("type") == "concept":
        return True
    return False


def _is_candidate(fm: dict | None) -> bool:
    """Note legacy có khóa khái niệm nhưng thiếu `type: concept`.

    Note đã có `@type` (native) tự xác định vai trò của nó; một tài liệu TechArticle/HowTo có khóa `related`
    kiểu cũ KHÔNG phải khái niệm thiếu type (trước đây bị gắn nhầm và còn nhận bản vá `type: concept`).
    """
    return bool(fm) and "@type" not in fm and "concept" not in _types(fm) and any(k in fm for k in CONCEPT_KEYS)


def _strip_schema(v: str) -> str:
    v = str(v).strip()
    for p in ("schema:", "https://schema.org/", "http://schema.org/"):
        if v.startswith(p):
            return v[len(p):]
    return v


def _patch_id(note: str, ops: list) -> str:
    """Mã chỉ phụ thuộc note và thao tác: hai quy tắc cùng đề xuất một sửa đổi thì dùng chung một bản vá."""
    h = hashlib.sha1(json.dumps([note, ops], sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    return "P-" + h[:8]


class _LinkIndex:
    def __init__(self, notes: dict):
        self.by_name = defaultdict(list)
        self.by_path = {}
        self.by_alias = defaultdict(list)
        for rel, n in notes.items():
            self.by_name[n.name.casefold()].append(rel)
            self.by_path[rel[:-3].casefold()] = rel
            if n.fm:
                al, _ = as_links(n.fm.get("aliases"))
                for a in al:
                    if isinstance(a, str) and a.strip():
                        self.by_alias[a.strip().casefold()].append(rel)
        for d in (self.by_name, self.by_alias):
            for k in d:
                d[k] = sorted(d[k])

    def resolve(self, target: str):
        t = target.strip().strip("/")
        if not t:
            return None
        if "/" in t:
            if t.lower().endswith(".md"):
                t = t[:-3]
            return self.by_path.get(t.casefold())
        key = t.casefold()
        if key in self.by_name:
            return self.by_name[key][0]
        if key in self.by_alias:
            return self.by_alias[key][0]
        return None

    def unique_name(self, rel: str, name: str) -> bool:
        return len(self.by_name.get(name.casefold(), [])) == 1


def _label_pairs(fm: dict) -> list[tuple[str, str]]:
    v = fm.get("skos:prefLabel", fm.get("prefLabel"))
    out = []
    if isinstance(v, str) and v.strip():
        out.append(("und", fold_key(v)))
    elif isinstance(v, dict):
        for lg, x in v.items():
            if isinstance(x, str) and x.strip():
                out.append((str(lg), fold_key(x)))
    return out


def _pref_strings(fm: dict) -> list[str]:
    v = fm.get("skos:prefLabel", fm.get("prefLabel"))
    if isinstance(v, str):
        return [v]
    if isinstance(v, dict):
        return [x for x in v.values() if isinstance(x, str)]
    return []


# ---------------- kiểm tra ----------------
def check_vault(scan: Scan, cfg: CheckConfig, graph: dict | None = None, graph_truncated: bool = False) -> CheckResult:
    res = CheckResult(graph_checked=graph is not None)
    notes = scan.notes
    idx = _LinkIndex(notes)

    def add(rule, sev, note, msg, sugg="", patch=None):
        f = Finding(rule, sev, note, msg, sugg)
        if patch:
            n = notes[patch["note"]]
            ops = patch["ops"]
            pid = _patch_id(patch["note"], ops)
            if pid not in res.patches:
                res.patches[pid] = Patch(pid, patch["note"], rule, n.sha, patch["desc"], ops)
            else:
                have = res.patches[pid]
                have.rule = "+".join(sorted(set(have.rule.split("+")) | {rule}))
            f.patch_ids.append(pid)
        res.findings.append(f)
        return f

    concept_rels = sorted(r for r, n in notes.items() if _is_concept(n.fm))
    res.concept_notes = len(concept_rels)

    # V-00
    for rel in sorted(notes):
        n = notes[rel]
        if n.error:
            add("V-00", "Error", rel, f"Không đọc được frontmatter: {n.error}",
                "Sửa cú pháp YAML hoặc mã hóa UTF-8 của file")

    # V-04
    for rel in sorted(notes):
        n = notes[rel]
        if _is_candidate(n.fm):
            has_type = "type" in n.fm
            patch = None
            if not has_type:
                patch = {"note": rel, "desc": "Thêm type: concept", "ops": [{"op": "set_scalar", "field": "type", "value": "concept"}]}
            add("V-04", "Warning", rel, "Note có trường khái niệm nhưng `type` " + ("không chứa `concept`" if has_type else "bị thiếu"),
                "Đặt `type: concept` nếu đây là note khái niệm", patch)

    # Trường của từng note khái niệm
    info = {}   # rel -> dict(rel_dests: {field: [(raw, dest)]}, ...)
    for rel in concept_rels:
        n = notes[rel]
        fm = n.fm
        # prefLabel: native dùng `skos:prefLabel`, legacy dùng `prefLabel`
        pkey = "skos:prefLabel" if "skos:prefLabel" in fm else ("prefLabel" if "prefLabel" in fm else None)
        if pkey is None:
            target = "skos:prefLabel" if _at_types(fm) else "prefLabel"
            add("V-01", "Error", rel, "Thiếu `skos:prefLabel`", f"Thêm `{target}: \"{n.name}\"` (lấy từ tên file)",
                {"note": rel, "desc": "Thêm prefLabel từ tên file",
                 "ops": [{"op": "set_scalar", "field": target, "value": n.name}]})
        else:
            v = fm[pkey]
            if v is None or (isinstance(v, str) and not v.strip()) or (isinstance(v, dict) and (not v or all(
                    (x is None or (isinstance(x, str) and not x.strip())) for x in v.values()))):
                add("V-02", "Error", rel, f"`{pkey}` rỗng", f"Điền `{pkey}` (gợi ý: \"{n.name}\")",
                    {"note": rel, "desc": f"Điền {pkey} từ tên file",
                     "ops": [{"op": "set_scalar", "field": pkey, "value": n.name}]} if not isinstance(v, dict) else None)
            elif not isinstance(v, (str, dict)):
                add("V-16", "Error", rel, f"`{pkey}` sai kiểu ({type(v).__name__}); YAML hiểu No/Yes/On/số thành kiểu khác chuỗi",
                    "Đặt giá trị trong dấu nháy kép")
            elif isinstance(v, dict) and any(not isinstance(x, str) for x in v.values() if x is not None):
                add("V-16", "Error", rel, f"`{pkey}` dạng ánh xạ có giá trị không phải chuỗi", "Đặt từng giá trị trong dấu nháy kép")
        # altLabel
        if "altLabel" in fm and not isinstance(fm["altLabel"], (str, list, type(None))):
            add("V-16", "Error", rel, f"`altLabel` sai kiểu ({type(fm['altLabel']).__name__})", "Dùng danh sách chuỗi")
        # schema_type
        if "schema_type" in fm:
            sts, _ = as_links(fm["schema_type"])
            for st in sts:
                nm = _strip_schema(st)
                if nm not in cfg.allowed_schema:
                    close = difflib.get_close_matches(nm, sorted(cfg.allowed_schema), n=3, cutoff=0.6)
                    add("V-11", "Warning", rel, f"`schema_type` không nằm trong danh sách cho phép: {st}",
                        "Gần nhất: " + ", ".join(close) if close else "Chọn kiểu có trong schema.org")
        # quan hệ
        dests = {}
        for fld in REL_FIELDS:
            if fld not in fm:
                dests[fld] = []
                continue
            val = fm[fld]
            if isinstance(val, (dict, bool, int, float)):
                add("V-16", "Error", rel, f"`{fld}` sai kiểu ({type(val).__name__})", "Dùng danh sách `\"[[Note]]\"`")
                dests[fld] = []
                continue
            raws, nested = as_links(val)
            items, unclean = [], False
            for raw in raws:
                tgt = link_target(raw)
                dest = idx.resolve(tgt) if tgt else None
                m = raw.strip()
                inner = m[2:-2] if m.startswith("[[") and m.endswith("]]") else None
                clean = bool(CLEAN_LINK_RE.match(raw)) and inner is not None and inner == inner.strip()
                items.append((raw, tgt, dest, clean))
                if not clean:
                    unclean = True
            dests[fld] = [(raw, dest) for raw, _t, dest, _c in items]
            # V-12
            if unclean or nested:
                new_vals, ok, changed = [], True, False
                for raw, tgt, dest, clean in items:
                    if clean and not nested:
                        new_vals.append(raw)
                        continue
                    if dest is not None and idx.unique_name(dest, notes[dest].name):
                        nv = f"[[{notes[dest].name}]]"
                    elif clean:
                        nv = raw
                    else:
                        nv = raw
                        ok = False
                    new_vals.append(nv)
                    changed = changed or nv != raw
                msg = f"`{fld}` có wikilink sai dạng"
                if nested:
                    msg += " (thiếu dấu nháy: YAML hiểu thành danh sách lồng)"
                bad = [raw for raw, _t, _d, clean in items if not clean]
                if bad:
                    msg += ": " + ", ".join(repr(b) for b in bad[:3])
                patch = None
                if ok and (changed or nested):
                    patch = {"note": rel, "desc": f"Chuẩn hóa wikilink trong {fld}",
                             "ops": [{"op": "list_set", "field": fld, "values": new_vals}]}
                add("V-12", "Warning", rel, msg, "Dùng dạng `\"[[Tên note]]\"` đặt trong dấu nháy", patch)
            # V-05
            for raw, tgt, dest, _c in items:
                if tgt and dest is None:
                    close = difflib.get_close_matches(tgt.casefold(), sorted(idx.by_name), n=3, cutoff=0.75)
                    patch = None
                    sugg = "Tạo note hoặc sửa liên kết"
                    if close:
                        best = notes[idx.by_name[close[0]][0]].name
                        sugg = f"Gần nhất: {', '.join(notes[idx.by_name[c][0]].name for c in close)}"
                        ratio = difflib.SequenceMatcher(None, tgt.casefold(), close[0]).ratio()
                        if ratio >= 0.85 and idx.unique_name(idx.by_name[close[0]][0], best):
                            patch = {"note": rel, "desc": f"Thay {raw!r} bằng [[{best}]]",
                                     "ops": [{"op": "list_replace", "field": fld, "old": raw, "new": f"[[{best}]]"}]}
                    add("V-05", "Error", rel, f"`{fld}` trỏ tới note không tồn tại: {raw!r}", sugg, patch)
        info[rel] = dests

    def dest_set(rel, fld):
        return {d for _r, d in info[rel][fld] if d and d in info}

    # V-03
    groups = defaultdict(list)
    for rel in concept_rels:
        for pair in set(_label_pairs(notes[rel].fm)):
            groups[pair].append(rel)
    for (lg, key), rels in sorted(groups.items()):
        if len(rels) > 1:
            for rel in sorted(rels):
                others = ", ".join(f"`{o}`" for o in sorted(rels) if o != rel)
                add("V-03", "Warning", rel, f"`prefLabel` ({lg}) trùng với: {others}", "Đổi nhãn hoặc gộp note")

    # V-07
    adj = {rel: dest_set(rel, "broader") for rel in concept_rels}
    for cyc in scc_cycles(adj):
        add("V-07", "Error", cyc[0], "Vòng lặp broader: " + " -> ".join(f"`{c}`" for c in cyc),
            "Bỏ một liên kết `broader` trong vòng")

    # V-08
    for rel in concept_rels:
        both = dest_set(rel, "broader") & dest_set(rel, "narrower")
        for d in sorted(both):
            add("V-08", "Warning", rel, f"`{d}` vừa nằm trong `broader` vừa trong `narrower`", "Giữ một trong hai")

    # V-09
    for rel in concept_rels:
        for raw, dest in info[rel]["related"]:
            if dest and dest in info and rel not in dest_set(dest, "related") and dest != rel:
                tgt_note = notes[rel].name
                patch = None
                if idx.unique_name(rel, tgt_note):
                    patch = {"note": dest, "desc": f"Thêm [[{tgt_note}]] vào related của {dest}",
                             "ops": [{"op": "list_add", "field": "related", "value": f"[[{tgt_note}]]"}]}
                add("V-09", "Warning", rel, f"`related` không đối xứng: `{dest}` chưa liên kết ngược",
                    f"Thêm `[[{tgt_note}]]` vào `related` của `{dest}`", patch)

    # V-10
    up = {rel: dest_set(rel, "broader") for rel in concept_rels}
    down = defaultdict(set)
    for rel in concept_rels:
        for p in up[rel]:
            down[p].add(rel)
        for c in dest_set(rel, "narrower"):
            down[rel].add(c)
            up[c].add(rel)

    def closure(start, graph_):
        seen, stack = set(), list(graph_.get(start, ()))
        while stack:
            x = stack.pop()
            if x in seen:
                continue
            seen.add(x)
            stack.extend(graph_.get(x, ()))
        return seen

    for rel in concept_rels:
        blocked = closure(rel, up) | closure(rel, down)
        for raw, dest in info[rel]["related"]:
            if dest and dest in blocked:
                add("V-10", "Warning", rel, f"`related` trùng quan hệ cha–con (trực tiếp hoặc gián tiếp): `{dest}`",
                    "Bỏ khỏi `related`",
                    {"note": rel, "desc": f"Bỏ {raw} khỏi related",
                     "ops": [{"op": "list_remove", "field": "related", "value": raw}]})

    # V-14
    inbound = defaultdict(set)
    for rel, n in notes.items():
        for t in n.body_targets:
            d = idx.resolve(t)
            if d and d != rel:
                inbound[d].add(rel)
        if n.fm:
            for k, v in n.fm.items():
                if k in REL_FIELDS and rel in info:
                    for _r, d in info[rel][k]:
                        if d and d != rel:
                            inbound[d].add(rel)
                else:
                    for s in _strings(v):
                        for m in WIKILINK_RE.finditer(s):
                            d = idx.resolve(link_target(m.group(0)))
                            if d and d != rel:
                                inbound[d].add(rel)
                if k in REL_FIELDS and rel not in info:
                    raws, _ = as_links(v)
                    for raw in raws:
                        d = idx.resolve(link_target(raw))
                        if d and d != rel:
                            inbound[d].add(rel)

    # Ghép graph
    node_to_note = {}
    root_note = None
    if graph is not None:
        matched = _match_graph(notes, concept_rels, graph)
        res.matched = matched
        for rel, nid in sorted(matched.items()):
            node_to_note.setdefault(nid, rel)
        if graph.get("root") in node_to_note:
            root_note = node_to_note[graph["root"]]

    for rel in concept_rels:
        fm = notes[rel].fm
        if rel == root_note or fm.get("top_concept") is True:
            continue
        has_broader = any(True for _r, d in info[rel]["broader"] if d) or bool(info[rel]["broader"])
        if not inbound.get(rel) and not has_broader:
            add("V-14", "Info", rel, "Không có liên kết ngược và không có `broader`",
                "Thêm `broader` hoặc đặt `top_concept: true` nếu là khái niệm gốc")

    # V-06, V-13, V-15, danh sách thiếu
    if graph is not None:
        nodes_g = graph["nodes"]
        for rel, nid in sorted(res.matched.items()):
            gn = nodes_g[nid]
            fm = notes[rel].fm
            # V-06
            for raw, dest in info[rel]["broader"]:
                if not dest:
                    continue
                dnode = res.matched.get(dest)
                if dnode is None or dnode not in gn["broader"]:
                    sev = "Info" if graph_truncated else "Warning"
                    add("V-06", sev, rel, f"`broader` khai báo {raw!r} không có trong graph nguồn của khái niệm này",
                        "Kiểm tra lại quan hệ, hoặc bỏ qua nếu là quan hệ riêng của bạn")
            # V-13
            have = {fold_key(x) for x in _strings(fm.get("altLabel"))} | {fold_key(x) for x in _pref_strings(fm)}
            want = []
            for lg, vals in sorted(gn["alt"].items()):
                if lg == "@none" or lg in cfg.langs:
                    for v in vals:
                        if fold_key(v) not in have and v not in want:
                            want.append(v)
            if want:
                add("V-13", "Info", rel, "Graph có `altLabel` mà note chưa có: " + ", ".join(repr(w) for w in want[:5]),
                    "Thêm vào `altLabel`",
                    {"note": rel, "desc": "Thêm altLabel từ graph",
                     "ops": [{"op": "list_add", "field": "altLabel", "value": w} for w in want]})
            # V-15
            for fld in REL_FIELDS:
                have_dest = dest_set(rel, fld)
                for tid in sorted(gn[fld], key=natural_key):
                    tnote = node_to_note.get(tid)
                    if tnote is None or tnote == rel:
                        continue
                    if tnote not in have_dest and tnote in info:
                        if not idx.unique_name(tnote, notes[tnote].name):
                            continue
                        add("V-15", "Info", rel, f"Graph có quan hệ `{fld}` tới `{tnote}` mà note chưa khai báo",
                            f"Thêm `[[{notes[tnote].name}]]` vào `{fld}`",
                            {"note": rel, "desc": f"Thêm [[{notes[tnote].name}]] vào {fld}",
                             "ops": [{"op": "list_add", "field": fld, "value": f"[[{notes[tnote].name}]]"}]})
        matched_nodes = set(res.matched.values())
        for nid in sorted(nodes_g, key=natural_key):
            if nid not in matched_nodes:
                lbl = nodes_g[nid]["labels"]
                res.missing_in_vault.append({"id": nid, "label": next(iter(sorted(lbl.values())), nid)})
        res.not_in_graph = sorted(r for r in concept_rels if r not in res.matched)

    # ---- V-20..V-30 (SPEC §10) — chỉ áp cho note native để không nhiễu note legacy ----
    id_seen = defaultdict(list)
    for rel in sorted(notes):
        n = notes[rel]
        fm = n.fm
        if not fm:
            continue
        ats = _at_types(fm)
        is_native = bool(ats)
        if any(str(k).startswith("skos:") for k in fm) and not any(t.strip().casefold() == "skos:concept" for t in ats):
            add("V-20", "Warning", rel, "Có trường `skos:*` nhưng `@type` thiếu `skos:Concept`",
                "Thêm `\"skos:Concept\"` vào `@type`")
        ctx = fm.get("@context")
        if isinstance(ctx, dict):
            ops = []
            if str(ctx.get("skos", "")).strip() != CORRECT_SKOS:
                ops.append({"op": "set_mapping_value", "field": "@context", "key": "skos", "value": CORRECT_SKOS})
            sv = str(ctx.get("schema", "")).strip().rstrip("#/")
            if "schema" in ctx and sv != CORRECT_SCHEMA.rstrip("#/"):
                ops.append({"op": "set_mapping_value", "field": "@context", "key": "schema", "value": CORRECT_SCHEMA})
            if ops:
                add("V-21", "Warning", rel, "`@context` khai báo prefix sai (note-level)",
                    "Chuẩn hoá `@context` bằng `--migrate-context`",
                    {"note": rel, "desc": "Chuẩn hoá @context", "ops": ops})
        is_concept_native = _is_concept(fm) and is_native
        is_coll_native = any("collectionpage" in t.lower() for t in ats)
        is_doc_native = any(("article" in t.lower() or "howto" in t.lower() or "report" in t.lower()) for t in ats)
        if is_native and (is_concept_native or is_coll_native or is_doc_native):
            ident = fm.get("identifier")
            if not (isinstance(ident, str) and ident.strip()):
                add("V-22", "Error", rel, "Thiếu `identifier` (bắt buộc cho note native)",
                    "Thêm `identifier` 14 chữ số hoặc slug")
            else:
                kind = "concept" if is_concept_native else ("collection" if is_coll_native else "document")
                id_seen[(kind, ident.strip())].append(rel)
            extra = sorted(k for k in fm if k not in NATIVE_KNOWN)
            if extra:
                add("V-26", "Info", rel, "Trường frontmatter chưa được ánh xạ: " + ", ".join(extra),
                    "Bỏ hoặc bổ sung vào schema")
        if cfg.registry is not None and _is_concept(fm) and fm.get("skos:inScheme"):
            sid = str(fm["skos:inScheme"]).strip()
            if cfg.registry.resolve(sid) is None:
                inbox = cfg.registry.inbox()
                lbl = inbox.label if inbox else "Inbox"
                add("V-23", "Warning", rel, f"`skos:inScheme` không có trong registry: {sid}",
                    f"Map về `{lbl}`",
                    {"note": rel, "desc": "Map inScheme về inbox",
                     "ops": [{"op": "set_scalar", "field": "skos:inScheme", "value": lbl}]})
        if is_concept_native:
            status = str(fm.get("creativeWorkStatus", "")).strip().casefold()
            if status in ("growing", "evergreen") and not (fm.get("skos:definition") or fm.get("definition")):
                add("V-24", "Warning", rel, "Thiếu `skos:definition` cho note `growing`/`evergreen`",
                    "Thêm định nghĩa 1–2 câu")
            if status == "archived" and not (fm.get("related") or fm.get("skos:related")):
                add("V-25", "Warning", rel, "Note `archived` không có bản thay thế",
                    "Trỏ `related` tới bản thay thế hoặc thêm callout")
            alt = fm.get("skos:altLabel", fm.get("altLabel"))
            vals, _ = as_links(alt) if alt is not None else ([], False)
            for v in vals:
                if isinstance(v, str) and (v.startswith("en:") or v.startswith("vi:")):
                    add("V-28", "Info", rel, f"Nhãn `altLabel` có tiền tố ngôn ngữ thủ công: {v}",
                        "Bỏ tiền tố; ngôn ngữ suy ra tự động")
                    break
        if is_coll_native:
            raws, _ = as_links(fm.get("hasPart"))
            for raw in raws:
                t = link_target(raw)
                if t and idx.resolve(t) is None:
                    add("V-27", "Info", rel, f"Thành viên MOC không phân giải: {raw!r}", "Sửa liên kết hoặc tạo note")
    for (kind, ident), rels in sorted(id_seen.items()):
        if len(rels) > 1:
            for rel in rels:
                add("V-29", "Error", rel, f"Trùng identifier `{ident}` trong loại {kind}", "Đổi identifier cho duy nhất")
    if cfg.registry is not None:
        tops = defaultdict(int)
        members = defaultdict(int)
        for rel in sorted(notes):
            fm = notes[rel].fm
            if fm and _is_concept(fm) and _at_types(fm):
                status = str(fm.get("creativeWorkStatus", "")).strip().casefold()
                s = cfg.registry.resolve(str(fm.get("skos:inScheme", "")).strip())
                if status != "archived":
                    sid_ = s.id if s else cfg.registry.inbox_id
                    members[sid_] += 1
                    if not fm.get("skos:broader"):
                        tops[sid_] += 1
        for sid in cfg.registry.ids():
            c, m = tops.get(sid, 0), members.get(sid, 0)
            if m == 0:
                # Scheme chưa có khái niệm nào: không phải lỗi phân cấp, chỉ là chưa dùng (Info, có lý do).
                add("V-30", "Info", f"(scheme){sid}", f"Scheme `{sid}` chưa có khái niệm nào (0 top concept vì trống)",
                    "Gán `skos:inScheme` cho khái niệm thuộc lĩnh vực này, hoặc bỏ lĩnh vực khỏi registry nếu không dùng")
            elif c == 0:
                add("V-30", "Warning", f"(scheme){sid}", f"Scheme `{sid}` có {m} khái niệm nhưng 0 top concept (mọi khái niệm đều có `broader`)",
                    "Kiểm tra phân cấp `broader`: cần ít nhất một khái niệm gốc, hoặc `broader` đang trỏ ra ngoài scheme")
            elif c > cfg.top_max:
                add("V-30", "Warning", f"(scheme){sid}", f"Scheme `{sid}` có {c} top concept (> {cfg.top_max}) trong {m} khái niệm",
                    "Kiểm tra phân cấp `broader`: phân cấp quá phẳng")

    res.findings.sort(key=lambda f: (SEV_ORDER[f.severity], f.note, f.rule, f.message))
    return res


def _strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, list):
        for x in v:
            yield from _strings(x)
    elif isinstance(v, dict):
        for x in v.values():
            yield from _strings(x)


def _match_graph(notes: dict, concept_rels: list, graph: dict) -> dict:
    """Ghép note với nút graph (C-28). Ưu tiên concept_id; rồi nhãn duy nhất."""
    from .util import compact_iri

    id_map = {}
    label_map = defaultdict(set)
    for nid, n in graph["nodes"].items():
        id_map[nid] = nid
        for e in n["exact"]:
            id_map.setdefault(e, nid)
        for v in n["labels"].values():
            label_map[fold_key(v)].add(nid)
        for vs in n["alt"].values():
            for v in vs:
                label_map[fold_key(v)].add(nid)
    out = {}
    for rel in concept_rels:
        n = notes[rel]
        cid = n.fm.get("concept_id")
        if isinstance(cid, str) and cid.strip():
            c = cid.strip()
            hit = id_map.get(c) or id_map.get(compact_iri(c))
            if hit:
                out[rel] = hit
            continue
        keys = {fold_key(n.name)} | {fold_key(x) for x in _pref_strings(n.fm)}
        found = set()
        for k in keys:
            found |= label_map.get(k, set())
        if len(found) == 1:
            out[rel] = next(iter(found))
    return out
