import pytest

from skospipe.frontmatter import (CLEAN_LINK_RE, FrontmatterError, PatchError, apply_ops_text, as_links, body_links,
                                  link_target, parse_head, render, split_text)


def roundtrip(text):
    return render(split_text(text))


@pytest.mark.parametrize("text", [
    "---\na: 1\n---\nbody\n",
    "---\r\na: 1\r\n---\r\nbody\r\n",
    "﻿---\na: 1\n---\nbody",
    "---\na: 1\n---",                     # không có xuống dòng cuối
    "no frontmatter\n",
    "---\nkhông đóng\n",
    "---\n---\n",
    "---\na: 1\n...\nsau\n",
])
def test_split_render_is_lossless(text):                       # UT-PATCH-CRLF
    assert roundtrip(text) == text


def test_split_basic_fields():
    sp = split_text("---\ntype: concept\n---\nthân [[X]]\n")
    assert sp.has_fm and sp.head_lines == ["type: concept"] and sp.body == "thân [[X]]\n"


def test_parse_head_errors_and_limits():
    with pytest.raises(FrontmatterError):
        parse_head(["a: [1, 2"])
    with pytest.raises(FrontmatterError):
        parse_head(["- a", "- b"])
    with pytest.raises(FrontmatterError):
        parse_head(["x: " + "a" * 70000])                      # UT-FM-LIMIT
    assert parse_head([]) == {}


def test_yaml_is_safe_loader():
    with pytest.raises(FrontmatterError):
        parse_head(["x: !!python/object/apply:os.system ['echo hi']"])


def test_norway_problem_gives_bool():
    assert parse_head(["prefLabel: No"])["prefLabel"] is False  # UT-FM-TYPES: kiểm tra kiểu ở vault_checker


def test_nested_unquoted_wikilink_normalized():               # UT-FM-NESTED
    fm = parse_head(["broader: [[Machine learning]]", "related:", "  - [[A]]", "  - \"[[B]]\""])
    assert as_links(fm["broader"]) == (["[[Machine learning]]"], True)
    vals, nested = as_links(fm["related"])
    assert vals == ["[[A]]", "[[B]]"] and nested


def test_as_links_scalar_and_none():
    assert as_links("[[A]]") == (["[[A]]"], False)
    assert as_links(None) == ([], False)
    assert as_links(["[[A]]", None]) == (["[[A]]"], False)


@pytest.mark.parametrize("raw,target", [
    ("[[Note]]", "Note"), ("[[Note|Alias]]", "Note"), ("[[Note#Heading]]", "Note"), ("[[Note^blk]]", "Note"),
    ("[[Note.md]]", "Note"), ("[[ Note ]]", "Note"), ("Bare text", "Bare text"), ("![[Img]]", "Img"),
    ("[[a/b/Note|x]]", "a/b/Note"),
])
def test_link_target(raw, target):
    assert link_target(raw) == target


@pytest.mark.parametrize("raw,ok", [
    ("[[Note]]", True), ("[[Note|A]]", False), ("[[Note#H]]", False), ("[[a/Note]]", False),
    ("Note", False), ("[[]]", False), ("[Note](x.md)", False), ("[[A]] [[B]]", False),
])
def test_clean_link_regex(raw, ok):
    assert bool(CLEAN_LINK_RE.match(raw)) == ok


def test_body_links_ignores_code_and_comments():
    body = "văn bản [[A]]\n```\n[[CodeBlock]]\n```\nvà `[[Inline]]` và %% [[Hidden]] %% cùng [[B|x]]"
    assert body_links(body) == {"A", "B"}


# ---------- vá ----------
BASE = '---\ntype: concept\nprefLabel: "AI"\nbroader:\n  - "[[CS]]"   # chú thích\nnote: giữ nguyên  # chú thích\n---\nthân\n'


def test_list_add_block_keeps_everything_else():            # UT-PATCH-*
    out = apply_ops_text(BASE, [{"op": "list_add", "field": "broader", "value": "[[Math]]"}])
    assert out == BASE.replace('  - "[[CS]]"   # chú thích\n', '  - "[[CS]]"   # chú thích\n  - "[[Math]]"\n')


def test_list_add_is_idempotent():
    out = apply_ops_text(BASE, [{"op": "list_add", "field": "broader", "value": "[[CS]]"}])
    assert out == BASE


def test_list_add_creates_missing_field_before_close():
    out = apply_ops_text(BASE, [{"op": "list_add", "field": "related", "value": "[[X]]"}])
    assert out.endswith('  - "[[X]]"\n---\nthân\n') and out.startswith(BASE[:BASE.index("---\nthân")])


def test_flow_list_rewritten_inline():
    t = '---\ntype: concept\nrelated: ["[[A]]"]\n---\n'
    out = apply_ops_text(t, [{"op": "list_add", "field": "related", "value": "[[B]]"}])
    assert 'related: ["[[A]]", "[[B]]"]' in out


def test_scalar_to_list():
    t = '---\nbroader: "[[A]]"\n---\n'
    out = apply_ops_text(t, [{"op": "list_add", "field": "broader", "value": "[[B]]"}])
    assert parse_head(split_text(out).head_lines)["broader"] == ["[[A]]", "[[B]]"]


def test_list_remove_and_replace():
    t = '---\nrelated:\n  - "[[A]]"\n  - "[[B]]"\n---\n'
    out = apply_ops_text(t, [{"op": "list_remove", "field": "related", "value": "[[A]]"}])
    assert out == '---\nrelated:\n  - "[[B]]"\n---\n'
    out2 = apply_ops_text(t, [{"op": "list_replace", "field": "related", "old": "[[B]]", "new": "[[C]]"}])
    assert out2 == '---\nrelated:\n  - "[[A]]"\n  - "[[C]]"\n---\n'
    out3 = apply_ops_text(out, [{"op": "list_remove", "field": "related", "value": "[[B]]"}])
    assert out3 == "---\nrelated: []\n---\n"


def test_list_set_fixes_nested_unquoted():
    t = "---\ntype: concept\nbroader: [[Machine learning]]\nz: 1\n---\n"
    out = apply_ops_text(t, [{"op": "list_set", "field": "broader", "values": ["[[Machine learning]]"]}])
    assert out == '---\ntype: concept\nbroader: ["[[Machine learning]]"]\nz: 1\n---\n'


def test_set_scalar_absent_empty_and_existing():
    assert apply_ops_text("---\na: 1\n---\n", [{"op": "set_scalar", "field": "prefLabel", "value": "X"}]) == \
        '---\na: 1\nprefLabel: "X"\n---\n'
    assert apply_ops_text("---\nprefLabel:\n---\n", [{"op": "set_scalar", "field": "prefLabel", "value": "X"}]) == \
        '---\nprefLabel: "X"\n---\n'
    assert apply_ops_text('---\ntype: note\n---\n', [{"op": "set_scalar", "field": "type", "value": "concept"}]) == \
        '---\ntype: "concept"\n---\n'


def test_set_scalar_refuses_complex_value():
    with pytest.raises(PatchError):
        apply_ops_text("---\nprefLabel:\n  en: a\n  vi: b\n---\n", [{"op": "set_scalar", "field": "prefLabel", "value": "X"}])


def test_crlf_and_bom_preserved_when_patching():
    t = '﻿---\r\ntype: concept\r\nrelated:\r\n  - "[[A]]"\r\n---\r\nthân\r\n'
    out = apply_ops_text(t, [{"op": "list_add", "field": "related", "value": "[[B]]"}])
    assert out == '﻿---\r\ntype: concept\r\nrelated:\r\n  - "[[A]]"\r\n  - "[[B]]"\r\n---\r\nthân\r\n'


def test_unicode_value_not_escaped():
    out = apply_ops_text("---\ntype: concept\n---\n", [{"op": "list_add", "field": "altLabel", "value": "trí tuệ"}])
    assert '  - "trí tuệ"' in out


def test_patch_on_note_without_frontmatter_creates_one():
    out = apply_ops_text("chỉ có thân\n", [{"op": "set_scalar", "field": "type", "value": "concept"}])
    assert out == '---\ntype: "concept"\n---\nchỉ có thân\n'


def test_verification_rejects_when_other_key_changes():
    # khóa trùng lặp làm YAML hiểu khác -> bản vá bị từ chối thay vì ghi sai
    t = "---\nrelated:\n  - a\nrelated2: x\n---\n"
    out = apply_ops_text(t, [{"op": "list_add", "field": "related", "value": "[[B]]"}])
    assert parse_head(split_text(out).head_lines)["related2"] == "x"


def test_unsupported_multiline_flow_list_refused():
    t = '---\nrelated: ["[[A]]",\n  "[[B]]"]\n---\n'
    with pytest.raises(PatchError):
        apply_ops_text(t, [{"op": "list_add", "field": "related", "value": "[[C]]"}])


def test_unknown_op():
    with pytest.raises(PatchError):
        apply_ops_text("---\na: 1\n---\n", [{"op": "boom", "field": "a"}])
