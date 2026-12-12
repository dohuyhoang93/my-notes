import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from skospipe.cli import build_parser, main
from skospipe.config import DEFAULTS, Settings, load_config_file, merge, resolve_path, validate
from skospipe.gitcheck import check_paths
from skospipe.report import MAX_ROWS, build_report, render_markdown
from skospipe.util import UsageError

ROOT = Path(__file__).resolve().parents[1]


def S(**kw):
    return merge(kw, {})


# ---------- config ----------
def test_cli_overrides_config_overrides_default(tmp_path):
    cfgf = tmp_path / "c.yaml"
    cfgf.write_text("limits:\n  depth: 2\n  limit: 7\nlang: vi\n", encoding="utf-8")
    cfg = load_config_file(cfgf)
    s = merge({"limit": 9}, cfg)                              # UT-CONFIG
    assert (s.depth, s.limit, s.lang) == (2, 9, "vi")
    assert merge({}, {}).depth == DEFAULTS["depth"]


def test_cli_unset_flag_does_not_override_config():
    p = build_parser().parse_args([])
    cli = {k: v for k, v in vars(p).items() if v is not None}
    assert cli == {}                                           # mặc định None: không đè cấu hình


def test_config_sources_order_and_priority_field(tmp_path):
    f = tmp_path / "c.yaml"
    f.write_text("sources:\n  - {name: wikidata, priority: 2}\n  - {name: local, file: a.ttl, priority: 1}\n  - {name: dbpedia}\n",
                 encoding="utf-8")
    c = load_config_file(f)
    assert c["source"] == ["dbpedia", "local", "wikidata"] and c["local_file"] == "a.ttl"


def test_config_errors(tmp_path):
    f = tmp_path / "c.yaml"
    f.write_text("- not a map", encoding="utf-8")
    with pytest.raises(UsageError):
        load_config_file(f)
    f.write_text("sources: [{file: x}]", encoding="utf-8")
    with pytest.raises(UsageError):
        load_config_file(f)
    with pytest.raises(UsageError):
        load_config_file(tmp_path / "none.yaml")


@pytest.mark.parametrize("kw", [
    dict(term="x", apply=True, dry_run=True), dict(term="x", depth=3), dict(term="x", limit=0), dict(),
    dict(report_only=True, vault="v"), dict(term="x", source=["local"]), dict(term="x", broader_props=["P279; DROP"]),
])
def test_validate_rejects(kw):                                 # UT-EXITCODE: mã 64
    with pytest.raises(UsageError):
        validate(S(**kw))


def test_validate_parses_comma_lists():
    s = S(term="x", source="local,wikidata", local_file="a", broader_props="P279,P31", approve="P-1, P-2")
    validate(s)
    assert s.source == ["local", "wikidata"] and s.broader_props == ["P279", "P31"] and s.approve == ["P-1", "P-2"]
    s2 = S(term="x", approve="ALL")
    validate(s2)
    assert s2.approve == "all"


def test_resolve_path_bases(tmp_path):
    assert resolve_path("a/b", tmp_path) == tmp_path / "a" / "b"
    assert resolve_path(str(tmp_path / "x"), Path("/elsewhere")) == tmp_path / "x"
    assert resolve_path(None, tmp_path) is None


# ---------- report ----------
class _R:
    def __init__(self, findings, patches=None):
        self.findings, self.patches = findings, patches or {}
        self.concept_notes, self.matched, self.graph_checked = 3, {}, False
        self.missing_in_vault, self.not_in_graph = [], []


class _Sc:
    notes = {"a": 1}
    no_frontmatter = 0
    errors = 0


def _finding(i, rule="V-05", note="a.md", msg="m"):
    from skospipe.vault_checker import Finding
    return Finding(rule, "Error", note, msg, "gợi ý")


def _report(findings, **kw):
    return build_report(term="t", graph_file="g.jsonld", vault_name="v", scan=_Sc(), check=_R(findings),
                        graph_info={}, conflicts=[], warnings=[], **kw)


def test_report_never_emits_wikilinks_and_escapes_pipes():                  # UT-REPORT-NOLINK
    import re
    md = render_markdown(_report([_finding(0, msg="trỏ tới [[Note|Alias]] và a|b và `[[Sẵn]]` trong code")]))
    outside_code = re.sub(r"`[^`\n]*`", "", md)
    assert "[[" not in outside_code                      # không còn wikilink thật nào ngoài code span
    assert "`[[Note\\|Alias]]`" in md                    # được bọc nguyên văn, không chèn ký tự ẩn
    assert "`[[Sẵn]]`" in md and "``" not in md           # code span có sẵn không bị bọc đôi
    assert "\u200b" not in md and "a\\|b" in md


def test_report_table_truncates_and_summarizes():
    md = render_markdown(_report([_finding(i, note=f"n{i}.md") for i in range(MAX_ROWS + 50)]))
    assert f"Có {MAX_ROWS + 50} phát hiện" in md and md.count("| V-05 |") == MAX_ROWS + 1   # +1 dòng tóm tắt theo quy tắc


def test_report_json_has_schema_version_and_counts():
    r = _report([_finding(0)])
    assert r["schema_version"] == "1.0" and r["counts"] == {"Error": 1, "Warning": 0, "Info": 0}
    json.dumps(r)


def test_report_without_graph_says_so():
    assert "chỉ chạy các quy tắc cấu trúc" in render_markdown(_report([]))


# ---------- gitignore ----------
def _git(cwd, *a):
    subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True,
                   env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                        "GIT_COMMITTER_EMAIL": "t@t"})


def test_gitcheck_not_a_repo(tmp_path):
    assert check_paths([tmp_path / "_generated"]) == []


def test_gitcheck_warns_unignored_then_silent_when_ignored_then_warns_tracked(tmp_path):   # A-11 / UT-GITIGNORE
    _git(tmp_path, "init", "-q")
    out = tmp_path / "_generated" / "skos"
    out.mkdir(parents=True)
    assert any("chưa bị .gitignore" in m for m in check_paths([out]))
    (tmp_path / ".gitignore").write_text("_generated/\n", encoding="utf-8")
    assert check_paths([out]) == []
    (out / "x.txt").write_text("x")
    _git(tmp_path, "add", "-f", "_generated/skos/x.txt")
    assert any("đang được Git theo dõi" in m for m in check_paths([out]))


# ---------- CLI (trong tiến trình, mạng giả) ----------
def cli(args, http_factory=None, cwd=None):
    old = os.getcwd()
    if cwd:
        os.chdir(cwd)
    try:
        return main(args, http_factory)
    finally:
        os.chdir(old)


def test_cli_term_creates_graph_index_and_prints(tmp_path, http_factory, capsys):
    rc = cli(["--term", "artificial intelligence", "--non-interactive"], http_factory, tmp_path)
    assert rc == 0
    g = tmp_path / "_generated/skos/graphs/artificial_intelligence__Q11660.jsonld"
    assert g.is_file() and (tmp_path / "_generated/skos/index.json").is_file()
    assert "13 khái niệm" in capsys.readouterr().out


def test_cli_not_found_exit2_with_json_suggestions(tmp_path, http_factory, capsys):
    rc = cli(["--term", "machine", "--non-interactive"], http_factory, tmp_path)
    out = capsys.readouterr()
    assert rc == 2 and json.loads(out.out)["suggestions"][0]["id"]


def test_cli_ambiguous_exit4_lists_candidates(tmp_path, http_factory, capsys):
    rc = cli(["--term", "Mercury", "--non-interactive"], http_factory, tmp_path)
    assert rc == 4 and len(json.loads(capsys.readouterr().out)["candidates"]) == 2
    rc2 = cli(["--id", "wd:Q9100002", "--non-interactive"], http_factory, tmp_path)
    assert rc2 == 0 and (tmp_path / "_generated/skos/graphs/mercury__Q9100002.jsonld").is_file()


def test_cli_usage_errors_exit64(tmp_path, capsys):
    assert cli(["--bogus"], cwd=tmp_path) == 64
    assert cli(["--term", "x", "--apply", "--dry-run"], cwd=tmp_path) == 64
    assert cli([], cwd=tmp_path) == 64


def test_cli_missing_vault_exit65(tmp_path):
    assert cli(["--vault", str(tmp_path / "none")], cwd=tmp_path) == 65


def test_cli_network_error_without_cache_exit3(tmp_path, world):
    from fakes import FakeHttpClient
    from skospipe.util import NetworkError

    class Down(FakeHttpClient):
        def _fetch(self, url, params, headers):
            raise NetworkError("mất mạng")

    rc = cli(["--term", "artificial intelligence", "--non-interactive"], lambda c, s: Down(world, cache=c), tmp_path)
    assert rc == 3


def test_cli_offline_after_cache_works_and_makes_no_network_call(tmp_path, http_factory, world, capsys):   # A-09 / IT-OFFLINE
    assert cli(["--term", "artificial intelligence", "--non-interactive"], http_factory, tmp_path) == 0
    n = len(world.calls)
    rc = cli(["--term", "artificial intelligence", "--non-interactive", "--offline", "--out", "off"], http_factory, tmp_path)
    assert rc == 0 and len(world.calls) == n


def test_cli_vault_only_runs_structural_rules(tmp_path):
    v = tmp_path / "vault"
    v.mkdir()
    (v / "A.md").write_text('---\ntype: concept\nprefLabel: "A"\nbroader:\n  - "[[Nope]]"\n---\n', encoding="utf-8")
    rc = cli(["--vault", str(v), "--fail-on", "error"], cwd=tmp_path)
    rep = json.loads((v / "_generated/skos/reports/validation.json").read_text(encoding="utf-8"))
    assert rc == 1 and rep["vault"]["graph_checked"] is False
    assert [f["rule"] for f in rep["findings"]] == ["V-05"]
    assert (v / "_generated/skos/patches/proposed_changes.diff").is_file()


def test_cli_output_in_vault_is_not_rescanned(tmp_path, http_factory):
    v = tmp_path / "vault"
    v.mkdir()
    (v / "A.md").write_text('---\ntype: concept\nprefLabel: "A"\n---\n', encoding="utf-8")
    cli(["--vault", str(v)], http_factory, tmp_path)
    cli(["--vault", str(v)], http_factory, tmp_path)
    rep = json.loads((v / "_generated/skos/reports/validation.json").read_text(encoding="utf-8"))
    assert rep["vault"]["notes_scanned"] == 1


def test_cli_forbidden_output_dir(tmp_path):
    v = tmp_path / "vault"
    v.mkdir()
    assert cli(["--vault", str(v), "--out", ".obsidian/x"], cwd=tmp_path) == 64
    assert not (v / ".obsidian").exists()


def test_cli_apply_flow_and_fail_exit5(tmp_path, capsys):
    v = tmp_path / "vault"
    v.mkdir()
    (v / "A.md").write_text('---\ntype: concept\nprefLabel: "A"\nrelated:\n  - "[[B]]"\n---\n', encoding="utf-8")
    (v / "B.md").write_text('---\ntype: concept\nprefLabel: "B"\n---\n', encoding="utf-8")
    assert cli(["--vault", str(v)], cwd=tmp_path) == 0
    pid = json.loads((v / "_generated/skos/patches/patches.json").read_text(encoding="utf-8"))["patches"][0]["id"]
    before = (v / "B.md").read_bytes()
    assert cli(["--vault", str(v), "--apply"], cwd=tmp_path) == 0           # --apply không --approve: không đổi gì
    assert (v / "B.md").read_bytes() == before
    assert cli(["--vault", str(v), "--apply", "--approve", pid], cwd=tmp_path) == 0
    assert "[[A]]" in (v / "B.md").read_text(encoding="utf-8")
    assert cli(["--vault", str(v), "--apply", "--approve", "P-00000000"], cwd=tmp_path) == 5


def test_cli_report_only_uses_existing_graph(tmp_path, http_factory, world):
    v = tmp_path / "vault"
    v.mkdir()
    (v / "AI.md").write_text('---\ntype: concept\nprefLabel: "ai"\nconcept_id: "wd:Q11660"\n---\n', encoding="utf-8")
    assert cli(["--vault", str(v), "--term", "artificial intelligence", "--non-interactive"], http_factory, tmp_path) == 0
    n = len(world.calls)
    assert cli(["--vault", str(v), "--term", "artificial intelligence", "--report-only"], http_factory, tmp_path) == 0
    assert len(world.calls) == n
    rep = json.loads((v / "_generated/skos/reports/validation.json").read_text(encoding="utf-8"))
    assert rep["vault"]["graph_checked"] and rep["vault"]["matched_to_graph"] == 1


def test_cli_jsonld_dir_outside_vault(tmp_path, http_factory):
    v = tmp_path / "vault"
    v.mkdir()
    ext = tmp_path / "external"
    assert cli(["--term", "artificial intelligence", "--vault", str(v), "--jsonld-dir", str(ext / "g"),
                "--non-interactive"], http_factory, tmp_path) == 0
    assert (ext / "g" / "artificial_intelligence__Q11660.jsonld").is_file()
    assert not any(p.suffix == ".jsonld" for p in v.rglob("*"))


# ---------- CLI thật bằng tiến trình riêng ----------
def test_subprocess_entrypoint(tmp_path):
    r = subprocess.run([sys.executable, str(ROOT / "skos_pipeline.py"), "--version"], capture_output=True, text=True)
    assert r.returncode == 0 and "skospipe" in r.stdout
    r = subprocess.run([sys.executable, str(ROOT / "skos_pipeline.py"), "--depth", "7", "--term", "x"],
                       capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 64 and "LỖI" in r.stderr
