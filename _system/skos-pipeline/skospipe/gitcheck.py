"""--check-gitignore: cảnh báo khi đầu ra bị Git theo dõi hoặc chưa bị bỏ qua (F-41)."""
from __future__ import annotations

import subprocess
from pathlib import Path


def _git(args: list[str], cwd: Path):
    try:
        return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True, timeout=15, check=False)
    except (OSError, subprocess.SubprocessError):
        return None


def check_paths(paths: list[Path]) -> list[str]:
    msgs = []
    for p in paths:
        p = Path(p)
        probe = p
        while not probe.exists() and probe != probe.parent:
            probe = probe.parent
        base = probe if probe.is_dir() else probe.parent
        top = _git(["rev-parse", "--show-toplevel"], base)
        if top is None or top.returncode != 0:
            continue                       # không phải kho Git: không cần cảnh báo
        root = Path(top.stdout.strip())
        try:
            rel = p.resolve().relative_to(root.resolve())
        except ValueError:
            continue
        tracked = _git(["ls-files", "--", str(rel)], root)
        if tracked is not None and tracked.stdout.strip():
            msgs.append(f"CẢNH BÁO: {rel.as_posix()} đang được Git theo dõi. "
                        f"Thêm \"_generated/\" vào .gitignore hoặc dùng --jsonld-dir ngoài vault.")
            continue
        probe_path = (rel / ".probe") if (p.is_dir() or not p.suffix) else rel
        ign = _git(["check-ignore", "-q", "--", probe_path.as_posix()], root)
        if ign is not None and ign.returncode == 1:
            msgs.append(f"CẢNH BÁO: {rel.as_posix()} nằm trong kho Git nhưng chưa bị .gitignore bỏ qua; "
                        f"dễ bị commit nhầm. Thêm \"_generated/\" vào .gitignore.")
    return msgs
