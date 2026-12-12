import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

from fakes import FakeHttpClient, FakeWorld  # noqa: E402
from skospipe.cache import Cache  # noqa: E402


@pytest.fixture(autouse=True)
def fixed_time(monkeypatch):
    monkeypatch.setenv("SKOSPIPE_FIXED_TIME", "2026-12-12T03:00:00Z")


@pytest.fixture
def world():
    return FakeWorld()


@pytest.fixture
def http(world, tmp_path):
    return FakeHttpClient(world, cache=Cache(tmp_path / "cache"))


@pytest.fixture
def http_factory(world):
    def make(cache, settings):
        return FakeHttpClient(world, cache=cache, offline=bool(settings.offline))

    return make
