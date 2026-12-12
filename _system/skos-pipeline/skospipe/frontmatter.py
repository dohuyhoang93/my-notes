"""Đọc frontmatter an toàn và vá theo dòng (C-25, C-26, F-04, F-05, F-12)."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass

import yaml

try:
    _Loader = yaml.CSafeLoader
except AttributeError:  # pragma: no cover
    _Loader = yaml.SafeLoader

MAX_FM_BYTES = 64 * 1024
WIKILINK_RE = re.compile(r"!?\[\[([^\[\]\n]+?)\]\]")
CLEAN_LINK_RE = re.compile(r"^\[\[[^\[\]|#^/\\]+\]\]$")
_FENCE_RE = re.compile(r"(^|\n)(```|~~~).*?(\n(```|~~~)[^\n]*|$)", re.S)
_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
_COMMENT_RE = re.compile(r"%%.*?%%", re.S)


class FrontmatterError(Exception):
    pass


@dataclass
class Split:
    has_fm: bool
    bom: str
    eol: str
    head_lines: list      # các dòng frontmatter (không gồm dấu ---), không kèm xuống dòng
    body: str             # phần sau dấu đóng, nguyên văn
    open_line: str        # dòng mở nguyên văn (---)
    close_line: str       # dòng đóng nguyên văn
    close_nl: bool = True  # dòng đóng có xuống dòng theo sau không


def split_text(text: str) -> Split:
    bom = ""
    if text.startswith("﻿"):
        bom, text = "﻿", text[1:]
    eol = "\r\n" if "\r\n" in text[:4096] else "\n"
    if not (text.startswith("---\n") or text.startswith("---\r\n")):
        return Split(False, bom, eol, [], text, "", "")
    lines = text.split("\n")
    # lines[0] = '---' (có thể kèm \r)
    open_line = lines[0]
    for i in range(1, len(lines)):
        stripped = lines[i].rstrip("\r").rstrip()
        if stripped in ("---", "..."):
            head = [l.rstrip("\r") for l in lines[1:i]]
            close_line = lines[i]
            body = "\n".join(lines[i + 1:])
            return Split(True, bom, eol, head, body, open_line, close_line, close_nl=i < len(lines) - 1)
    return Split(False, bom, eol, [], text, "", "")


def render(sp: Split) -> str:
    """Ghép lại văn bản gốc. Với head không đổi, kết quả phải trùng từng byte."""
    if not sp.has_fm:
        return sp.bom + sp.body
    cr = "\r" if sp.eol == "\r\n" else ""
    parts = [sp.bom, sp.open_line, "\n"]
    for l in sp.head_lines:
        parts.append(l + cr + "\n")
    parts.append(sp.close_line)
    if sp.close_nl:
        parts.append("\n")
    parts.append(sp.body)
    return "".join(parts)


def parse_head(head_lines: list) -> dict:
    raw = "\n".join(head_lines)
    if len(raw.encode("utf-8")) > MAX_FM_BYTES:
        raise FrontmatterError(f"Frontmatter vượt {MAX_FM_BYTES} byte")
    try:
        data = yaml.load(raw, Loader=_Loader)
    except yaml.YAMLError as exc:
        raise FrontmatterError(f"YAML lỗi: {str(exc).splitlines()[0] if str(exc) else exc}") from exc
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise FrontmatterError("Frontmatter không phải ánh xạ khóa-giá trị")
    return data


def as_links(value) -> tuple[list[str], bool]:
    """Chuẩn hóa giá trị quan hệ thành danh sách chuỗi. Trả về (danh sách, có_dạng_lồng_không_nháy)."""
    nested = False
    out: list[str] = []
    if value is None:
        return out, nested
    if isinstance(value, str):
        return [value], nested
    if isinstance(value, list):
        for it in value:
            if isinstance(it, str):
                out.append(it)
            elif isinstance(it, list):
                nested = True
                if len(it) == 1 and isinstance(it[0], (str, int, float)):
                    out.append(f"[[{it[0]}]]")
                elif len(it) == 1 and isinstance(it[0], list) and len(it[0]) == 1 and isinstance(it[0][0], (str, int, float)):
                    out.append(f"[[{it[0][0]}]]")
                else:
                    out.append(json.dumps(it, ensure_ascii=False))
            elif it is None:
                continue
            else:
                out.append(str(it))
        return out, nested
    return [str(value)], nested


def link_target(raw: str) -> str:
    """'[[Note#Head|Alias]]' -> 'Note'. Chuỗi không phải wikilink thì trả về chính nó đã cắt."""
    s = raw.strip()
    m = re.fullmatch(r"!?\[\[(.+?)\]\]", s)
    if not m:
        return s
    inner = m.group(1)
    inner = inner.split("|", 1)[0].split("#", 1)[0].split("^", 1)[0]
    if inner.lower().endswith(".md"):
        inner = inner[:-3]
    return inner.strip()


def body_links(body: str) -> set[str]:
    b = _COMMENT_RE.sub(" ", body)
    b = _FENCE_RE.sub("\n", b)
    b = _INLINE_CODE_RE.sub(" ", b)
    return {link_target(m.group(0)) for m in WIKILINK_RE.finditer(b)}


# ---------------- vá theo dòng ----------------
class PatchError(Exception):
    pass


_KEY_RE = r"^{key}\s*:(?:\s|$)"


def _find_region(lines: list, key: str):
    pat = re.compile(_KEY_RE.format(key=re.escape(key)))
    start = next((i for i, l in enumerate(lines) if pat.match(l)), None)
    if start is None:
        return None
    end = start + 1
    for i in range(start + 1, len(lines)):
        l = lines[i]
        if l.strip() == "" or l.lstrip().startswith("#") or l[0] in " \t" or l.startswith("- ") or l.rstrip() == "-":
            end = i + 1
            continue
        break
    while end > start + 1 and (lines[end - 1].strip() == "" or lines[end - 1].lstrip().startswith("#")):
        end -= 1
    return start, end


def _q(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def _inline_value(line: str, key: str) -> str:
    return re.sub(_KEY_RE.format(key=re.escape(key)), "", line, count=1).strip()


def _item_value(line: str):
    m = re.match(r"^(\s*)-\s*(.*)$", line)
    if not m:
        return None
    try:
        v = yaml.load(m.group(2), Loader=_Loader)
    except yaml.YAMLError:
        return None
    vals, _ = as_links(v if isinstance(v, list) else [v] if v is not None else [])
    return vals[0] if len(vals) == 1 else None


def _current(lines: list, key: str, reg):
    if reg is None:
        return []
    raw = "\n".join(lines[reg[0]:reg[1]])
    try:
        d = yaml.load(raw, Loader=_Loader) or {}
    except yaml.YAMLError as exc:
        raise PatchError(f"Không phân tích được trường {key}: {exc}") from exc
    vals, _ = as_links(d.get(key))
    return vals


def op_apply(lines: list, op: dict) -> list:
    """op: {op: list_add|list_remove|list_replace|list_set|set_scalar, field, value/old/new/values}."""
    lines = list(lines)
    key = op["field"]
    kind = op["op"]
    reg = _find_region(lines, key)
    cur = _current(lines, key, reg)

    if kind == "set_scalar":
        newline = f"{key}: {_q(op['value'])}"
        if reg is None:
            return lines + [newline]
        s, e = reg
        inline = _inline_value(lines[s], key)
        if e - s == 1 and (inline == "" or inline in ("~", "null", '""', "''")):
            lines[s] = newline
            return lines
        if e - s == 1 and not inline.startswith(("[", "{", "|", ">", "&", "*", "!")):
            lines[s] = newline
            return lines
        raise PatchError(f"Trường {key} có dạng phức tạp, không vá tự động")

    if kind in ("list_add", "list_remove", "list_replace", "list_set"):
        if kind == "list_set":
            target = list(op["values"])
        elif kind == "list_add":
            target = cur + ([op["value"]] if op["value"] not in cur else [])
        elif kind == "list_remove":
            target = [x for x in cur if x != op["value"]]
        else:
            target = [op["new"] if x == op["old"] else x for x in cur]
            if op["new"] not in cur and op["old"] not in cur:
                target = cur
        if target == cur and kind != "list_set":
            return lines
        if reg is None:
            if not target:
                return lines
            return lines + [f"{key}:"] + [f"  - {_q(v)}" for v in target]
        s, e = reg
        inline = _inline_value(lines[s], key)
        is_block = inline == "" or inline in ("~", "null")
        if not is_block and inline.startswith("[") and e - s == 1:
            lines[s:e] = [f"{key}: " + json.dumps(target, ensure_ascii=False)]
            return lines
        if not is_block and e - s == 1:      # chuỗi đơn -> danh sách khối
            lines[s:e] = [f"{key}:"] + [f"  - {_q(v)}" for v in target]
            return lines
        if not is_block:
            raise PatchError(f"Trường {key} dạng nhiều dòng phức tạp, không vá tự động")
        item_idx = [i for i in range(s + 1, e) if re.match(r"^\s*-(\s|$)", lines[i])]
        indent = re.match(r"^(\s*)", lines[item_idx[0]]).group(1) if item_idx else "  "
        if kind == "list_add" and item_idx:
            lines.insert(item_idx[-1] + 1, f"{indent}- {_q(op['value'])}")
            return lines
        if kind == "list_remove" and item_idx:
            keep = [i for i in range(s + 1, e) if not (i in item_idx and _item_value(lines[i]) == op["value"])]
            new_region = [lines[s]] + [lines[i] for i in keep]
            if not [i for i in keep if i in item_idx]:
                new_region = [f"{key}: []"]
            lines[s:e] = new_region
            return lines
        if kind == "list_replace" and item_idx:
            for i in item_idx:
                if _item_value(lines[i]) == op["old"]:
                    lines[i] = f"{indent}- {_q(op['new'])}"
            return lines
        # list_set hoặc khối rỗng
        lines[s:e] = ([f"{key}:"] + [f"{indent}- {_q(v)}" for v in target]) if target else [f"{key}: []"]
        return lines
    if kind == "set_mapping_value":
        head_re = re.compile(rf'^(\s*)"?{re.escape(key)}"?\s*:\s*$')
        idx = next((i for i, l in enumerate(lines) if head_re.match(l)), None)
        if idx is None:
            return lines + [f'"{key}":', f'  {op["key"]}: {_q(op["value"])}']
        base_indent = re.match(r"^(\s*)", lines[idx]).group(1)
        child_indent = base_indent + "  "
        j = idx + 1
        while j < len(lines):
            l = lines[j]
            if l.strip() == "":
                j += 1
                continue
            cur_indent = re.match(r"^(\s*)", l).group(1)
            if len(cur_indent) <= len(base_indent):
                break
            child_indent = cur_indent
            m = re.match(rf'^(\s*)"?{re.escape(op["key"])}"?\s*:.*$', l)
            if m:
                lines[j] = f'{m.group(1)}{op["key"]}: {_q(op["value"])}'
                return lines
            j += 1
        lines.insert(j, f'{child_indent}{op["key"]}: {_q(op["value"])}')
        return lines
    raise PatchError(f"Thao tác không hỗ trợ: {kind}")


def apply_ops_text(text: str, ops: list[dict]) -> str:
    """Áp dụng các thao tác lên văn bản note, kiểm chứng rồi trả về văn bản mới."""
    sp = split_text(text)
    if not sp.has_fm:
        if not ops:
            return text
        sp = Split(True, sp.bom, sp.eol, [], sp.body, "---", "---", True)
    before = parse_head(sp.head_lines)
    lines = list(sp.head_lines)
    for op in ops:
        lines = op_apply(lines, op)
    try:
        after = parse_head(lines)
    except FrontmatterError as exc:
        raise PatchError(f"Sau khi vá, YAML lỗi: {exc}") from exc
    touched = {op["field"] for op in ops}
    for k in set(before) | set(after):
        if k in touched:
            continue
        if before.get(k) != after.get(k):
            raise PatchError(f"Bản vá làm đổi trường không liên quan: {k}")
    new_sp = Split(True, sp.bom, sp.eol, lines, sp.body, sp.open_line, sp.close_line, sp.close_nl)
    return render(new_sp)
