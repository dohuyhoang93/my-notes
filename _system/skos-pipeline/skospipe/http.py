"""Lớp HTTP: User-Agent, thời gian chờ, thử lại, cache, chế độ offline (F-18..F-22, F-43)."""
from __future__ import annotations

import logging
import time
from dataclasses import dataclass, field

from .cache import Cache
from .util import NetworkError

log = logging.getLogger("skospipe.http")

USER_AGENT = "skospipe/2.0 (Obsidian SKOS pipeline; python-requests)"
MAX_BYTES = 25 * 1024 * 1024


@dataclass
class HttpResult:
    data: object
    fetched_at: str
    from_cache: bool
    stale: bool = False


@dataclass
class HttpStats:
    network_calls: int = 0
    cache_hits: int = 0
    stale_hits: int = 0
    rate_limited: int = 0
    warnings: list = field(default_factory=list)


class OfflineViolation(AssertionError):
    pass


class HttpClient:
    def __init__(self, cache: Cache | None = None, offline: bool = False, timeout: float = 30,
                 retries: int = 3, min_interval: float = 0.2, user_agent: str = USER_AGENT,
                 sleep=time.sleep):
        self.cache = cache
        self.offline = offline
        self.timeout = timeout
        self.retries = retries
        self.min_interval = min_interval
        self.user_agent = user_agent
        self._sleep = sleep
        self._last = 0.0
        self.stats = HttpStats()
        self._session = None

    # ---- lớp mạng thật (được thay trong test) ----
    def _fetch(self, url: str, params: dict | None, headers: dict | None):
        try:
            import requests
        except ImportError as exc:
            from .util import UsageError

            raise UsageError("Thiếu thư viện `requests` cho chế độ mạng. Cài bằng: "
                             "python -m pip install -r requirements.txt (trong _system/skos-pipeline)") from exc

        if self._session is None:
            self._session = requests.Session()
        h = {"User-Agent": self.user_agent, "Accept": "application/json"}
        h.update(headers or {})
        last_err = None
        for attempt in range(self.retries + 1):
            wait = self.min_interval - (time.time() - self._last)
            if wait > 0:
                self._sleep(wait)
            self._last = time.time()
            try:
                self.stats.network_calls += 1
                resp = self._session.get(url, params=params, headers=h, timeout=(10, self.timeout), stream=True)
            except requests.RequestException as exc:
                last_err = exc
                self._sleep(min(2 ** attempt, 8))
                continue
            try:
                if resp.status_code in (429, 500, 502, 503, 504):
                    last_err = NetworkError(f"HTTP {resp.status_code} từ {url}")
                    if resp.status_code == 429:
                        # Bị giới hạn tốc độ: giãn khoảng cách các yêu cầu SAU đó (không chỉ chờ rồi dội tiếp cùng nhịp).
                        self.min_interval = min(max(self.min_interval, 0.5) * 2, 5.0)
                        self.stats.rate_limited += 1
                    ra = resp.headers.get("Retry-After", "")
                    delay = float(ra) if ra.replace(".", "", 1).isdigit() else min(2 ** attempt, 8)
                    self._sleep(min(delay, 30))
                    continue
                if resp.status_code >= 400:
                    raise NetworkError(f"HTTP {resp.status_code} từ {url}")
                body = b""
                for chunk in resp.iter_content(65536):
                    body += chunk
                    if len(body) > MAX_BYTES:
                        raise NetworkError(f"Phản hồi vượt {MAX_BYTES} byte: {url}")
                import json as _json

                return _json.loads(body.decode("utf-8"))
            except ValueError as exc:
                raise NetworkError(f"Phản hồi không phải JSON: {url}") from exc
            finally:
                resp.close()
        from urllib.parse import urlparse

        host = urlparse(url).netloc or url
        log.debug("Chi tiết lỗi mạng: %r", last_err)
        reason = last_err.__class__.__name__ if not isinstance(last_err, NetworkError) else str(last_err)
        raise NetworkError(f"Lỗi mạng sau {self.retries + 1} lần thử tới {host} ({reason})")

    # ---- giao diện công khai ----
    def get_json(self, url: str, params: dict | None = None, headers: dict | None = None,
                 namespace: str = "http") -> HttpResult:
        key = Cache.make_key(url, params)
        env = self.cache.get(namespace, key) if self.cache else None
        if self.offline:
            if env is None:
                raise NetworkError(f"--offline: không có cache cho {url}")
            self.stats.cache_hits += 1
            return HttpResult(env["data"], env["fetched_at"], True)
        if env is not None and self.cache.is_fresh(env):
            self.stats.cache_hits += 1
            return HttpResult(env["data"], env["fetched_at"], True)
        try:
            data = self._fetch(url, params, headers)
        except NetworkError as exc:
            if env is not None:
                msg = f"Mạng lỗi, dùng cache cũ ({env['fetched_at']}): {exc}"
                log.warning(msg)
                self.stats.warnings.append(msg)
                self.stats.stale_hits += 1
                return HttpResult(env["data"], env["fetched_at"], True, stale=True)
            raise
        if self.cache:
            env = self.cache.put(namespace, key, data)
            return HttpResult(data, env["fetched_at"], False)
        from .util import now_iso

        return HttpResult(data, now_iso(), False)
