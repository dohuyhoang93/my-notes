"""FR-03: hợp nhất đồ thị thô thành đồ thị SKOS nhất quán."""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field

from .models import RawGraph
from .util import fold_key, natural_key


@dataclass
class Concept:
    id: str
    labels: dict = field(default_factory=dict)
    alt: dict = field(default_factory=dict)
    definitions: dict = field(default_factory=dict)
    broader: set = field(default_factory=set)
    narrower: set = field(default_factory=set)
    related: set = field(default_factory=set)
    exact_match: set = field(default_factory=set)
    urls: set = field(default_factory=set)
    sources: set = field(default_factory=set)
    retrieved_at: str | None = None
    types: set = field(default_factory=set)
    kind: str = ""
    defined_term: bool = False
    label_fallback: bool = False
    temp_label: bool = False


@dataclass
class Graph:
    term: str
    root: str
    lang: str
    concepts: dict = field(default_factory=dict)
    conflicts: list = field(default_factory=list)
    cycles: list = field(default_factory=list)
    stale: bool = False
    truncated: bool = False
    dropped_edges: int = 0
    dropped_related: list = field(default_factory=list)
    warnings: list = field(default_factory=list)

    def relation_count(self) -> int:
        b = sum(len(c.broader) for c in self.concepts.values())
        r = sum(len(c.related) for c in self.concepts.values()) // 2
        return b + r


class _UF:
    def __init__(self):
        self.p = {}

    def find(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[rb] = ra


def ancestors(concepts: dict, cid: str) -> set:
    seen, stack = set(), list(concepts[cid].broader)
    while stack:
        x = stack.pop()
        if x in seen or x not in concepts:
            continue
        seen.add(x)
        stack.extend(concepts[x].broader)
    return seen


def descendants(concepts: dict, cid: str) -> set:
    seen, stack = set(), list(concepts[cid].narrower)
    while stack:
        x = stack.pop()
        if x in seen or x not in concepts:
            continue
        seen.add(x)
        stack.extend(concepts[x].narrower)
    return seen


def find_cycles(concepts: dict) -> list[list[str]]:
    """Vòng lặp theo cạnh broader của đồ thị khái niệm."""
    return scc_cycles({k: set(c.broader) for k, c in concepts.items()})


def scc_cycles(adj: dict) -> list[list[str]]:
    """Thành phần liên thông mạnh (Tarjan lặp) kích thước > 1, hoặc nút tự trỏ. Không đệ quy (F-10)."""
    concepts = {k: type("N", (), {"broader": set(v) & set(adj)}) for k, v in adj.items()}
    index, low, on, stack, out = {}, {}, set(), [], []
    counter = 0
    for k in concepts:
        if k in concepts[k].broader:
            out.append([k])
    for start in sorted(concepts, key=natural_key):
        if start in index:
            continue
        work = [(start, iter(sorted(concepts[start].broader, key=natural_key)))]
        index[start] = low[start] = counter
        counter += 1
        stack.append(start)
        on.add(start)
        while work:
            v, it = work[-1]
            advanced = False
            for w in it:
                if w not in concepts:
                    continue
                if w not in index:
                    index[w] = low[w] = counter
                    counter += 1
                    stack.append(w)
                    on.add(w)
                    work.append((w, iter(sorted(concepts[w].broader, key=natural_key))))
                    advanced = True
                    break
                elif w in on:
                    low[v] = min(low[v], index[w])
            if advanced:
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    w = stack.pop()
                    on.discard(w)
                    comp.append(w)
                    if w == v:
                        break
                if len(comp) > 1:
                    out.append(sorted(comp, key=natural_key))
    return sorted(out)


def build_graph(raws: list[RawGraph], term: str, lang: str, root_raw_id: str, limit: int,
                langs: list[str] | None = None, extra_conflicts: list | None = None) -> Graph:
    langs = langs or [lang, "en", "vi"]
    g = Graph(term=term, root="", lang=lang)
    g.conflicts = list(extra_conflicts or [])
    g.stale = any(r.stale for r in raws)
    g.truncated = any(r.truncated for r in raws)
    for r in raws:
        g.warnings += r.warnings

    # 1. Gom nút theo thứ tự ưu tiên nguồn
    entries = []  # (ưu tiên, node)
    for prio, r in enumerate(raws):
        for nid in sorted(r.nodes, key=natural_key):
            entries.append((prio, r.nodes[nid]))
    node_ids = {n.id for _, n in entries}

    # 2. Hợp nhất định danh bằng sameAs
    uf = _UF()
    for _, n in entries:
        uf.find(n.id)
        for o in n.same_as:
            uf.union(n.id, o)
    classes: dict[str, list] = {}
    for prio, n in entries:
        classes.setdefault(uf.find(n.id), []).append((prio, n))
    canon: dict[str, str] = {}
    for members in classes.values():
        chosen = min(members, key=lambda t: (t[0], natural_key(t[1].id)))[1].id
        for _, m in members:
            canon[m.id] = chosen
            for o in m.same_as:
                canon[o] = chosen

    def cn(x: str) -> str:
        return canon.get(x, x)

    # 3. Hợp nhất nội dung
    concepts: dict[str, Concept] = {}
    seen_nodes: set[str] = set()
    for prio, n in entries:
        cid = cn(n.id)
        first_node = cid not in seen_nodes
        seen_nodes.add(cid)
        c = concepts.setdefault(cid, Concept(id=cid))
        if first_node:
            c.temp_label = n.temp_label
        elif c.temp_label and not n.temp_label:
            c.labels = {}          # nhãn tạm bị thay bằng nhãn thật
            c.temp_label = False
        else:
            c.temp_label = c.temp_label and n.temp_label
        for lg, v in sorted(n.labels.items()):
            if n.temp_label and not c.temp_label:
                continue
            if lg in c.labels and fold_key(c.labels[lg]) != fold_key(v) and not n.temp_label:
                g.conflicts.append({"code": "K-01", "id": cid, "lang": lg,
                                    "message": f"Nhãn khác nhau giữa nguồn ({lg}): {c.labels[lg]!r} và {v!r} ({n.source})"})
            c.labels.setdefault(lg, v)
        for lg, vals in n.alt.items():
            cur = c.alt.setdefault(lg, [])
            for v in vals:
                if v not in cur:
                    cur.append(v)
        for lg, v in n.definitions.items():
            c.definitions.setdefault(lg, v)
        c.broader |= {cn(x) for x in n.broader}
        c.narrower |= {cn(x) for x in n.narrower}
        c.related |= {cn(x) for x in n.related}
        c.exact_match |= {x for x in ([n.id] + n.same_as) if x != cid and cn(x) == cid}
        if n.url:
            c.urls.add(n.url)
        c.sources.add(n.source)
        if n.retrieved_at and (c.retrieved_at is None or n.retrieved_at > c.retrieved_at):
            c.retrieved_at = n.retrieved_at
        c.types |= {cn(t) if t.startswith(("wd:", "dbr:")) else t for t in n.types}
        c.kind = c.kind or n.kind
        c.defined_term = c.defined_term or bool(n.in_scheme)
    root = cn(root_raw_id)
    g.root = root

    # 4. Bỏ tự trỏ, bỏ cạnh ra ngoài tập
    def clean(c: Concept):
        for attr in ("broader", "narrower", "related"):
            vals = getattr(c, attr)
            kept = {v for v in vals if v in concepts and v != c.id}
            g.dropped_edges += len(vals) - len(kept)
            setattr(c, attr, kept)

    for c in concepts.values():
        clean(c)

    # 5. Quan hệ ngược
    for c in list(concepts.values()):
        for b in c.broader:
            concepts[b].narrower.add(c.id)
        for nn in c.narrower:
            concepts[nn].broader.add(c.id)
        for r in c.related:
            concepts[r].related.add(c.id)

    # 6. Cắt theo --limit (BFS từ gốc, khoảng cách rồi mã)
    if len(concepts) > limit:
        dist = {root: 0}
        dq = deque([root])
        while dq:
            x = dq.popleft()
            nbrs = concepts[x].broader | concepts[x].narrower | concepts[x].related
            for y in sorted(nbrs, key=natural_key):
                if y not in dist:
                    dist[y] = dist[x] + 1
                    dq.append(y)
        order = sorted(concepts, key=lambda k: (dist.get(k, 10 ** 6), natural_key(k)))
        keep = set(order[:limit]) | {root}
        g.truncated = True
        for k in list(concepts):
            if k not in keep:
                del concepts[k]
        for c in concepts.values():
            clean(c)

    # 7. related trùng quan hệ phân cấp (SKOS S27)
    for cid in sorted(concepts, key=natural_key):
        c = concepts[cid]
        blocked = ancestors(concepts, cid) | descendants(concepts, cid)
        for r in sorted(c.related & blocked, key=natural_key):
            c.related.discard(r)
            concepts[r].related.discard(cid)
            pair = sorted([cid, r], key=natural_key)
            if pair not in g.dropped_related:
                g.dropped_related.append(pair)

    # 8. Nhãn dự phòng
    for c in concepts.values():
        if not c.labels:
            tail = c.id.split(":")[-1].split("/")[-1].split("#")[-1] or c.id
            c.labels["und"] = tail
            c.label_fallback = True
            g.warnings.append(f"Khái niệm {c.id} không có nhãn; dùng mã làm nhãn")

    # 9. Vòng lặp
    g.cycles = find_cycles(concepts)
    for cyc in g.cycles:
        g.conflicts.append({"code": "K-02", "id": cyc[0], "message": "Vòng lặp broader: " + " -> ".join(cyc)})
    g.concepts = concepts
    g.conflicts.sort(key=lambda x: (x["code"], x.get("id", ""), x.get("message", "")))
    return g
