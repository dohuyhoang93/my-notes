"""Bộ nhớ đệm theo từng yêu cầu HTTP (F-21, F-22)."""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

from .util import atomic_write_text, now_iso

SCHEMA = 1


class Cache:
    def __init__(self, directory: Path, ttl_days: float = 30, refresh: bool = False):
        self.dir = Path(directory)
        self.ttl = ttl_days * 86400
        self.refresh = refresh

    @staticmethod
    def make_key(url: str, params: dict | None) -> str:
        items = sorted((params or {}).items())
        return url + "?" + json.dumps(items, ensure_ascii=False, sort_keys=True)

    def _path(self, namespace: str, key: str) -> Path:
        h = hashlib.sha256(key.encode("utf-8")).hexdigest()
        return self.dir / namespace / h[:2] / f"{h}.json"

    def get(self, namespace: str, key: str):
        """Trả về (envelope|None). Envelope hỏng coi như không có."""
        p = self._path(namespace, key)
        try:
            env = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        if not isinstance(env, dict) or env.get("schema") != SCHEMA or env.get("key") != key:
            return None
        if "data" not in env or "fetched_at" not in env:
            return None
        try:
            env["mtime"] = p.stat().st_mtime
        except OSError:
            env["mtime"] = 0
        return env

    def is_fresh(self, env: dict) -> bool:
        if self.refresh:
            return False
        return (time.time() - env.get("mtime", 0)) <= self.ttl

    def put(self, namespace: str, key: str, data) -> dict:
        env = {"schema": SCHEMA, "key": key, "fetched_at": now_iso(), "data": data}
        atomic_write_text(self._path(namespace, key), json.dumps(env, ensure_ascii=False, sort_keys=True))
        env["mtime"] = time.time()
        return env
