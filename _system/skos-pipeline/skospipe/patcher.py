"""FR-07: xuất diff và áp dụng bản vá đã duyệt (F-01..F-04)."""
from __future__ import annotations

import difflib
import os
from dataclasses import dataclass, field
from pathlib import Path

from .frontmatter import PatchError, apply_ops_text
from .util import atomic_write_bytes, is_within, sha256_bytes

# Vùng chỉ đọc bị chặn cứng khi --apply, không phụ thuộc cấu hình (SPEC §11, CON-01).
READONLY_DIRS = {"_source", "clippings", "_support", ".obsidian", ".git", ".trash"}


@dataclass
class ApplyResult:
    applied: list = field(default_factory=list)
    skipped: list = field(default_factory=list)     # (mã, lý do)


def _group(patches) -> dict:
    by = {}
    for p in sorted(patches, key=lambda p: p.id):
        by.setdefault(p.note, []).append(p)
    return by


def _apply_sequence(text: str, plist) -> tuple[str, list, list]:
    ok, bad = [], []
    for p in plist:
        try:
            text = apply_ops_text(text, p.ops)
            ok.append(p.id)
        except PatchError as exc:
            bad.append((p.id, str(exc)))
    return text, ok, bad


def build_diff(root: Path, patches) -> tuple[str, list]:
    """Diff unified cho mọi bản vá (không ghi gì). Trả về (diff, danh sách (mã, lỗi))."""
    out, errors = [], []
    for rel, plist in sorted(_group(patches).items()):
        path = Path(root) / rel
        try:
            before = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            errors += [(p.id, f"Không đọc được {rel}: {exc.__class__.__name__}") for p in plist]
            continue
        after, _ok, bad = _apply_sequence(before, plist)
        errors += bad
        if after != before:
            out.extend(difflib.unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                            fromfile=f"a/{rel}", tofile=f"b/{rel}"))
            if out and not out[-1].endswith("\n"):
                out[-1] += "\n\\ No newline at end of file\n"
    return "".join(out), errors


def apply_patches(root: Path, patches, approved) -> ApplyResult:
    """approved: tập mã hoặc 'all'. Chỉ ghi note có hash không đổi (F-02)."""
    root = Path(root)
    res = ApplyResult()
    chosen = [p for p in patches if approved == "all" or p.id in approved]
    known = {p.id for p in patches}
    if approved != "all":
        for pid in sorted(set(approved) - known):
            res.skipped.append((pid, "Mã bản vá không tồn tại ở lần quét này"))
    for rel, plist in sorted(_group(chosen).items()):
        path = root / rel
        if any(part.casefold() in READONLY_DIRS for part in Path(rel).parts[:-1]):
            res.skipped += [(p.id, "Bản vá vào vùng chỉ đọc bị chặn") for p in plist]
            continue
        if path.is_symlink() or not is_within(path, root):
            res.skipped += [(p.id, "Đường dẫn ngoài vault hoặc là symlink") for p in plist]
            continue
        try:
            raw = path.read_bytes()
        except OSError as exc:
            res.skipped += [(p.id, f"Không đọc được file: {exc.__class__.__name__}") for p in plist]
            continue
        if sha256_bytes(raw) != plist[0].sha:
            res.skipped += [(p.id, "File đã đổi sau khi quét; chạy lại để tạo bản vá mới") for p in plist]
            continue
        try:
            before = raw.decode("utf-8")
        except UnicodeDecodeError:
            res.skipped += [(p.id, "Không phải UTF-8") for p in plist]
            continue
        after, ok, bad = _apply_sequence(before, plist)
        res.skipped += bad
        if after != before:
            atomic_write_bytes(path, after.encode("utf-8"))
        res.applied += ok
    return res
