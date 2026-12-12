"""Truy vết SFMECA -> test. Mỗi mã kiểm chứng trong docs/02_sfmeca.md phải trỏ tới test có thật.

Bảng này chỉ bảo đảm test TỒN TẠI và được gắn đúng mã. Test có đủ mạnh hay không được kiểm riêng
bằng thử nghiệm đột biến (docs/mutation_check.py).
"""
import ast
import re
from pathlib import Path

TESTS = Path(__file__).parent
SFMECA = TESTS.parent / "docs" / "02_sfmeca.md"

TRACE = {
    "UT-PATCH-HASH": ["test_apply_skips_when_file_changed_since_scan"],
    "UT-PATCH-ID": ["test_findings_sorted_errors_first_and_deterministic", "test_patch_ids_depend_on_content"],
    "UT-PATCH-CRLF": ["test_split_render_is_lossless", "test_crlf_and_bom_preserved_when_patching",
                      "test_apply_preserves_crlf_bom_and_other_bytes"],
    "UT-PATCH-*": ["test_list_add_block_keeps_everything_else", "test_list_remove_and_replace",
                   "test_apply_only_approved_and_minimal_diff", "test_apply_empty_approval_changes_nothing",
                   "test_apply_unknown_id_reported_not_crash", "test_verification_rejects_when_other_key_changes",
                   "test_diff_text_contains_only_changed_lines", "test_checking_never_modifies_vault"],
    "IT-APPLY-*": ["test_a07_apply_changes_only_expected_fields", "test_cli_apply_flow_and_fail_exit5"],
    "IT-VAULT-*": ["test_a05_a06_detection_without_apply_leaves_vault_untouched"],
    "UT-FM-TYPES": ["test_v16_wrong_types", "test_norway_problem_gives_bool"],
    "UT-FM-NESTED": ["test_nested_unquoted_wikilink_normalized", "test_v12_unquoted_nested_and_alias_forms"],
    "UT-FM-LIMIT": ["test_parse_head_errors_and_limits", "test_yaml_is_safe_loader"],
    "UT-RULE-V06": ["test_v06_only_for_matched_notes_and_downgrades_when_truncated"],
    "UT-MATCH-*": ["test_matching_by_concept_id_then_unique_label_and_ambiguity", "test_matching_ambiguous_label_not_matched"],
    "UT-LINK-*": ["test_wikilink_resolution_alias_path_case_and_heading", "test_link_target", "test_clean_link_regex"],
    "UT-CYCLE-*": ["test_v07_cycle_not_infinite", "test_cycle_detected_and_edges_kept",
                   "test_cycle_detection_handles_deep_chain_without_recursion"],
    "PT-1000": ["test_performance_1000_notes", "test_vault_with_1000_notes_end_to_end"],
    "UT-SYMLINK": ["test_scan_skips_dot_dirs_symlinks_and_excluded", "test_apply_refuses_symlink_target"],
    "UT-ENCODING": ["test_scan_non_utf8_and_bad_yaml_do_not_stop"],
    "UT-RESOLVE-AMBIG": ["test_resolver_ambiguous_raises_with_candidates", "test_resolver_ambiguous_uses_chooser",
                         "test_cli_ambiguous_exit4_lists_candidates"],
    "UT-RESOLVE-FILTER": ["test_wd_filters_disambiguation_and_list"],
    "UT-RESOLVE-CASE": ["test_wd_resolve_case_variants"],
    "UT-HTTP-RETRY": ["test_retry_on_429_then_success", "test_gives_up_after_retries_and_sends_user_agent",
                      "test_client_error_not_retried"],
    "UT-HTTP-LIMIT": ["test_oversized_response_rejected", "test_timeout_is_passed_to_requests", "test_non_json_response_is_error"],
    "UT-CACHE-STALE": ["test_cache_hit_then_stale_on_network_error", "test_stale_cache_flagged_end_to_end"],
    "UT-CACHE-CORRUPT": ["test_cache_roundtrip_and_corrupt", "test_cache_wrong_key_inside_file_rejected"],
    "UT-CACHE-KEY": ["test_cache_key_is_order_independent_and_includes_params"],
    "UT-WD-*": ["test_wd_fetch_depth1_contents", "test_wd_fetch_depth2_reaches_grandchildren", "test_wd_missing_entity",
                "test_wd_rejects_injection_ids"],
    "UT-WD-NARROWER": ["test_wd_narrower_query_failure_degrades_with_warning", "test_wd_limit_truncates_deterministically"],
    "UT-DBP-*": ["test_dbp_resolve_and_fetch", "test_dbp_ambiguous", "test_dbp_narrower_query_failure_degrades_with_warning"],
    "UT-LOCAL-LABEL": ["test_local_temp_label_is_iri_tail_not_filename"],
    "UT-LOCAL-CONTEXT": ["test_local_rejects_remote_jsonld_context", "test_local_accepts_inline_jsonld_context"],
    "UT-MERGE-*": ["test_merge_same_as_priority_and_exact_match", "test_merge_does_not_merge_by_label_alone",
                   "test_merge_conflict_when_cycle_created_across_sources", "test_fetch_all_unalignable_supplement_gives_k03"],
    "UT-GRAPH-LIMIT": ["test_limit_keeps_root_and_nearest_deterministically"],
    "UT-GRAPH-S27": ["test_related_overlapping_hierarchy_dropped_s27", "test_v10_related_overlaps_indirect_hierarchy"],
    "UT-GRAPH-LABEL": ["test_label_fallback_chain"],
    "UT-SCHEMA-VOCAB": ["test_schema_unknown_type_rejected", "test_default_allowed_has_core_types", "test_load_vocab_jsonld"],
    "UT-SCHEMA-ABSTRACT": ["test_schema_default_thing_and_abstract", "test_schema_defined_term_for_scheme_member"],
    "UT-EXPORT-RDFLIB": ["test_export_roundtrip_iris_correct", "test_verify_roundtrip_detects_bad_iri"],
    "UT-SLUG-*": ["test_slug_vietnamese", "test_slug_decomposed_input_same_as_composed",
                  "test_slug_reserved_and_empty_and_long", "test_filename_has_id_suffix_and_is_unique"],
    "UT-DETERMINISM": ["test_build_is_deterministic", "test_export_is_byte_identical_on_rerun"],
    "IT-DETERMINISM": ["test_a08_rerun_is_byte_identical_including_reports", "test_a08_identical_between_cold_and_warm_cache"],
    "UT-INDEX-*": ["test_index_upserts_not_duplicates_and_sorted", "test_corrupt_index_backed_up"],
    "UT-CONFIG-*": ["test_cli_overrides_config_overrides_default", "test_cli_unset_flag_does_not_override_config",
                    "test_config_sources_order_and_priority_field", "test_config_errors"],
    "UT-PATH-GUARD": ["test_output_path_guard", "test_cli_forbidden_output_dir", "test_export_refuses_forbidden_dir"],
    "UT-EXITCODE": ["test_cli_usage_errors_exit64", "test_cli_missing_vault_exit65", "test_cli_not_found_exit2_with_json_suggestions",
                    "test_cli_network_error_without_cache_exit3", "test_validate_rejects"],
    "UT-GITIGNORE": ["test_gitcheck_warns_unignored_then_silent_when_ignored_then_warns_tracked", "test_gitignore_warning_end_to_end"],
    "UT-REPORT-NOLINK": ["test_report_never_emits_wikilinks_and_escapes_pipes"],
    "IT-OFFLINE": ["test_a09_offline_blocks_socket_even_for_uncached_term", "test_offline_never_touches_network",
                   "test_cli_offline_after_cache_works_and_makes_no_network_call"],
}


def _all_test_names():
    names = set()
    for f in TESTS.glob("test_*.py"):
        tree = ast.parse(f.read_text(encoding="utf-8"))
        names |= {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")}
    return names


def _sfmeca_codes():
    codes = set()
    for row in SFMECA.read_text(encoding="utf-8").splitlines():
        if row.startswith("| F-"):
            for c in row.rstrip("|").rsplit("|", 1)[-1].split(","):
                codes.add(c.strip())
    return codes


def test_every_traced_test_exists():
    existing = _all_test_names()
    ghost = {(c, t) for c, ts in TRACE.items() for t in ts if t not in existing}
    assert not ghost, f"test không tồn tại: {sorted(ghost)}"


def test_every_sfmeca_verification_code_has_a_test():
    codes = _sfmeca_codes()
    assert len(codes) >= 40                                   # bảo đảm đã đọc được bảng
    uncovered = sorted(c for c in codes if not TRACE.get(c))
    assert not uncovered, f"mã SFMECA chưa có test: {uncovered}"


def test_trace_has_no_stale_codes():
    stale = sorted(set(TRACE) - _sfmeca_codes())
    assert not stale, f"mã không còn trong SFMECA: {stale}"


def test_sfmeca_has_no_row_above_target_after_mitigation():
    """RPN' < 100 và với S' >= 9 thì O' <= 1 và D' <= 2. Đọc lại từ file đã sinh, không tin bộ nhớ."""
    bad = []
    for row in SFMECA.read_text(encoding="utf-8").splitlines():
        if not row.startswith("| F-"):
            continue
        cells = [c.strip() for c in row.strip("|").split("|")]
        s, o, d, rpn, s2, o2, d2, rpn2 = (int(re.sub(r"\D", "", cells[i])) for i in (5, 6, 7, 8, 10, 11, 12, 13))
        assert rpn == s * o * d and rpn2 == s2 * o2 * d2, cells[0]
        if rpn2 >= 100 or (s2 >= 9 and not (o2 <= 1 and d2 <= 2)):
            bad.append(cells[0])
    assert not bad, bad
