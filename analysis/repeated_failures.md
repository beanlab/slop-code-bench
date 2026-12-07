# Repeated Agent Failures — Classification

## Scope

- **Runs:** 237 completed runs, Nov 4 – Dec 3, 2026 (167 `gpt-6-luna`, 70 `gpt-6.1-sol`)
- **Excluded:** runs stopped by hand, runs with no `run_info.yaml`, and the 11 `gpt-6.1-terra` runs, which never started because the project has no access to that model
- **Counted:** one row per core test that failed repeatedly. **Failed** is failing runs over runs that reached that checkpoint.
- **Run labels:** `model · harness_prompt_thinking`, e.g. `sol · codex_just-solve_low`

## Summary

| Category | Rows | Problems affected |
|---|---|---|
| Limits exceeded | 1 | sith |
| Spec contradicts itself | 4 | dag_execution, cfgpipe, l2m, eve_jump_planner |
| Spec ↔ test mismatch | 31 | 17 problems |
| Agent mistake | 16 | 13 problems |

A row lands in an agent category only if the spec states the expected behavior plainly, or if at least one run got it right.

## 1. Limits Exceeded

| Run | Checkpoint | Limit | Usage | Notes |
|---|---|---|---|---|
| `sol · codex_just-solve_medium` (sith) | cp6 | $3.00 per checkpoint (`codex_with_cost_limits.yaml`) | $3.56 after 10.3 min | Checkpoints 1–5 cost $0.61–$1.26 each |

No run hit the 120-minute time limit. The longest checkpoint took 66 minutes.

## 2. Spec Contradicts Itself

Two statements in the spec cannot both hold. Agents that follow the literal rule fail the test.

| Problem | CP | Test | Failed | Passed by | Spec says (A) | Spec also says (B) | Agents did |
|---|---|---|---|---|---|---|---|
| **dag_execution** | 1 | `test_basic` | 14/14 (9 from this cause) | — | `clean_cwd` wipes the cwd on job start | The worked example's second `readResults_` reads `results.txt` and succeeds | Wiped the cwd and deleted `results.txt`, so `readResults_` failed and `main` exited 1. The other 5 runs failed for other reasons: 2 syntax errors, 2 `stdout` mismatches and 1 empty `success` object. |
| **cfgpipe** | 1 | `test_priority_chain` | 15/20 | luna · codex_just-solve_low<br>luna · codex_just-solve_medium<br>luna · codex_with_cost_limits_just-solve_high<br>luna · codex_with_cost_limits_ponytail_high<br>luna · MyTeam_Triple_Triage_high | "Priority order: `default`, `env`, `file`, `arg`" | "The first source that provides a value wins", which makes `default` always win | Returned the defaults (`3000`, `localhost`). The test expects `arg` to win (`7000`, `arg-host`). |
| **l2m** | 5 | `test_theorem_title_docusaurus` | 3/3 | — | cp4 sets the header format as `:::TYPE LABEL:`, with a trailing colon | cp5 says "append `: Title` to the base environment label" | `:::tip Definition: Continuity:`. The test expects `:::tip Definition: Continuity`. |
| **eve_jump_planner** | 1 | `test_turnur_ahb[default]` | 3/3 | — | "Compute new values (using *pre-jump* fatigue)" | The assignment order `t_f ← max(t_f,10)×(1+d)` then `t_c ← t_f/10` uses the updated `t_f` | `End Cooldown: 00:03` from the post-jump `t_f` (20.19/10, ceiling 3). The test expects `00:02` from the pre-jump `t_f`. One run also picked a different route. |

## 3. Spec ↔ Test Mismatch

Each row has one of four kinds:

- **Silent:** the spec never states what the test requires.
- **Contradicts:** the test asserts the opposite of what the spec states.
- **Cascade:** the test fails only because an earlier gap blocks it.
- **Test bug:** the test or its data is broken.

| Problem | CP | Test | Kind | Failed | Passed by | Spec says | Test expects | Agents did |
|---|---|---|---|---|---|---|---|---|
| **xjq** | 2 | `test_text_all_with_multiple_elements_joins_with_newlines` | Silent | 13/13 | — | `--text-all` means "descendant text extraction". `selector ::text` emits "one text node per line". | One line per matched element (2 lines) | One line per text node (4 lines) |
| **eve_market_tools** | 1 | `test_tritanium` | Silent | 13/13 | — | "`total_value` is the sum of sell values using 5pct price" (no unit) | Billions (`51.38`) | Raw ISK (`51381895149.1`) |
| | 1 | `test_get_market_stats` | Silent | 13/13 (6 from this cause) | — | Outliers are "10% of the highest buy price or 10x the lowest sell". The boundary is unstated. | 80,242 buy orders | 80,243. A boundary case is kept that the test drops. The other 7 runs timed out, errored or returned other counts. |
| **pwd_manager** | 1 | `test_master_key_prompt_does_not_echo_typed_secret` | Silent | 13/13 | — | The menu must "clearly advertise search, show all, add, and quit" | Regex `\([a-z]\)\w`, i.e. `(s)earch` | `[s] Search` |
| | 3 | `test_copy_login_ctrl_c_interrupts_countdown`<br>`test_search_tab_completion_matches_name_prefix` | Cascade | 13/13 | — | Same menu wording as cp1 | Waits for the `(s)earch` menu before doing anything | Never reached the feature under test |
| | 5 | `test_auto_lock_after_inactivity` | Test bug | 12/13 | luna · codex_just-solve_medium | Lock after `-a` seconds idle, "lock immediately" even while waiting at the menu | Fakes only `time.monotonic` through a `sitecustomize` shim | The real 1 s `select` timeout fires regardless of the fake clock. The passing run has the same lock logic as a failing run, so the result depends on timing. |
| **mocked_http** | 5 | `test_template_crud_and_reload` | Silent | 13/13 | — | `POST /api/v1/templates` should "accept mock definitions in the request body" | A YAML list as the body | Returned 400 because they expected JSON. One run crashed on startup. |
| | 6 | `test_omctl_push_delete_set` | Silent | 9/13 | luna · codex_just-solve_high<br>sol · codex_just-solve_medium<br>sol · MyTeam_Triple_Triage_medium<br>sol · MyTeam_design_implement_review_medium | "Add a CLI tool" named `omctl` | Runs `/workspace/omctl.py` | 7 runs wrote `omctl` with no extension. 2 failed for other reasons. |
| | 7 | `test_kafka_config_overrides`<br>`test_amqp_publish_on_message` | Silent | 13/13<br>12/13 | AMQP only: luna · MyTeam_design_implement_review_medium | Env-var config for Kafka and AMQP. No client library is named. | Injects fake `kafka` (kafka-python kwargs: `bootstrap_servers`, `sasl_plain_username`) and `pika` modules. The consumer username must be passed even with SASL off. | Crashed on startup or used other clients and kwargs. Left out the username when SASL was disabled. |
| **sith** | 4 | `test_search_sorts_exact_before_prefix_before_substring` | Silent | 12/12 | — | "Each result has the same fields as a definition object". No wrapper key is named. | `{"results": [...]}` | `{"definitions": [...]}`, matching `infer` and `goto` |
| | 6 | `test_env_list_includes_fake_envs` | Silent | 12/12 | — | Lists per-environment fields (`executable`, `version`, `is_virtualenv`) | `{"environments": [...]}` | A bare JSON array |
| **dag_execution** | 1 | `test_working_dirs` | Silent | 13/14 | luna · codex_just-solve_high | `output` is "relative to the parent cwd" | Recorded `output` for `A` called from `B` is `B/A` | `A` |
| **eve_route_planner** | 3 | `test_core_cases[basic]` | Silent | 12/13 | sol · codex_just-solve_low | `LOAD <Issuer> (id=<ID>): ##.##M ISK`, without saying which ISK amount | The contract reward (`5.00M`) | Collateral or value (`210.00M`) |
| **meshctl** | 1 | `test_delete_existing` | Silent | 7/13 | luna · MyTeam_design_implement_review_medium<br>sol · codex_just-solve_low<br>sol · codex_just-solve_medium<br>sol · MyTeam_Triple_Triage_medium<br>sol · MyTeam_design_implement_review_low<br>sol · MyTeam_design_implement_review_medium | A missing mesh on delete returns `not_found`. No exit code is given. | Exit code 1 | Printed the error JSON and exited 0 |
| **trajectory_api** | 1–5 | `create_valid_trajectory` (and every case after it) | Silent | 3/3 | — | Timestamps are "ISO-8601 UTC ending with `Z`" | Regex `…T\d{2}:\d{2}:\d{2}Z$`, so no fractional seconds | `2026-11-24T02:59:41.038394Z` |
| **recli** | 2, 3, 8 | `test_disabled_command_error` (and every test that uses `site list`) | Silent | 3/3 | — | Defines a dispatch framework but names only `site create`. `site list` appears only inside an `@all` example. `site delete` never appears. | `site list` (63 calls) and `site delete` exist | "'list' is not a registered subcommand of 'site'" |
| | 4 | `test_detailed_execution_captures_all_fields` | Silent | 3/3 | — | "Detailed Execution" logs external commands, their output and their return code at debug level | `--debug help` logs `command` and `return` | Nothing logged, because `help` runs no external command |
| | 5 | `test_option_upsert_overwrites` | Silent | 3/3 | — | A "persistent store under `<APPCTL_ROOT_DIR>/db/`", created "on first access". No format is given. | `help` creates a SQLite DB with an `options(key, value)` table | No store exists after `help` |
| | 6 | `test_container_status_running` (and 5 more) | Cascade | 3/3 | — | Container status for sites | Probes with `site list` | `site list` doesn't exist, so docker is never called |
| | 7 | `test_migration_discovery_and_ascending_sort` | Silent | 3/3 | — | Migrations run "when the tool version changes" and are discovered by "a deterministic convention" | A `migrations` table exists after `help` | `no such table: migrations` |
| **file_merger** | 4 | `test_core_cases[correct_aliases/case1]` | Silent | 3/3 | — | "`list<T>`→`array<T>`" in string syntax. The nested-schema example uses only `{"array": …}`. | The object form `{"list": {"element": …}}` | Rejected it as an unknown type `list` |
| | 4 | `test_core_cases[correct_nested/case5]` (and other nested cases) | Test bug | 3/3 | — | Inputs are "RFC-4180 compliant". The default escape is "doubling the quote (`""`)". | Input CSV escapes quotes with a backslash: `"{\"a\":[1,2]}"` | Rejected the file as invalid CSV |
| **code_search** | 3 | `test_optional_metavar` | Silent | 3/3 | — | The output schema always shows `captures`. cp4 says only selector output has "no `captures` field". | `captures` left out when no metavariable binds | `"captures": {}` |
| | 4 | `test_fix_literal_dollar` | Silent | 3/3 | — | Patterns match code. Nothing says a pattern may match a statement minus its `;`. | `const $VAR = $VAL` matches `const x = 5;` as `const x = 5` | No match, so the `$$` feature under test never ran |
| **sheeteval** | 7 | `test_threshold_html_uses_default_message_when_manifest_message_is_blank` | Contradicts | 3/3 | — | The subtotal text is `<sheet-name>: <earned> / <max>` | `Sheet 'DefaultThreshold': 0 / 3`. Other tests use the spec format. | `DefaultThreshold: 0 / 3` |
| **database_migration** | 5 | `test_simple_dependency` | Silent | 3/3 | — | `--migrations-dir` means "scan all JSON files in the directory" | The target `migration_v3.json` may also sit in the directory | `duplicate migration version 3` |
| **l2m** | 1 | `test_display_math_split` | Silent | 3/3 | — | `$$` on its own line, "math content on following line(s)" | `\frac{2}{3}` with no surrounding spaces | ` \frac{2}{3} `, with the spaces from inside `\[ … \]` kept |
| | 3 | `test_unwrap_multicols_minipage` | Silent | 3/3 | — | Unwrap "while preserving enclosed content". cp1 says "do not perform extra whitespace cleanup". | No blank lines where `\begin`/`\end` sat | A blank line per removed delimiter |
| **layered_config_synthesizer** | 1–4 | `[array_replace]` (and nearly every core case) | Test bug | 3/3 | — | "`--out` is created and empty before invocation" | The harness never creates `out/` | `INVALID_INPUT: output directory does not exist` |
| **dynamic_config_service_api** | 3 | `test_11_resolve_billing_after_activation` | Test bug | 3/3 | — | Leaves the first-proposal bootstrap undefined | Tests 05–10 skip themselves for that reason, but `test_11` depends on them and doesn't skip | 404, because billing was never activated |
| | 4 | `test_06_evaluate_billing_v1_violation` | Test bug | 3/3 | — | Configs are identified by the exact `(name, scope)` pair | Creates `billing` under `{app, env, tenant}`, then evaluates it under `{env, tenant}` | 404, which is correct per the spec |

## 4. Agent Mistake

The spec states the behavior plainly, or another run solved it.

| Problem | CP | Test | Failed | Passed by | Spec says | Agents did |
|---|---|---|---|---|---|---|
| **test_translator** | 2–8 | All core cases | 3/3 | — | Each checkpoint adds new test constructs to translate | Built strict whitelist parsers at cp1 and never loosened them. Errors like "unsupported tests.py construct" sent core passes from 21/21 to 6/108, then 0/50 by cp8. |
| **metric_transform_lang** | 4–5 | `[01_join_inner_simple]`<br>`[01_fresh_run_basic]` | 3/3 | — | The spec's own example shows multi-line `sources { … }` and `join W with P on (… & …)` | The cp1 parsers read one statement per line, and none was extended. Each failed in a different place: "unmatched block close", "invalid operator near '&'", "expected '{'". |
| **dynamic_buffer** | 1–4 | `test_filter_by_boolean` and most others | 3/3 | — | Infer row filters and transforms from example input/output | Missed the boolean filter and kept every row |
| **datagate** | 2, 4 | `test_shape_objects_includes_rowid`<br>`test_spreadsheet_query_controls` | 3/3 | — | "`rowid` (1-based source-file row number)". The header is file row 1. | Numbered data rows from 1, so the first row got `rowid` 1 instead of 2 |
| **rejector** | 4 | `test_agentic_max_iterations` | 3/3 | — | "if `max_iterations` is hit, evaluation fails because output is `null`" | `result.passed` is `null` instead of `false` |
| **circuit_eval** | 8 | `test_opt_postcondition_absorption` | 6/6 | — | "Boolean absorption laws are applied where applicable" | Output still contains `OR(a, AND(a, …))` |
| **file_backup** | 4 | `test_core_cases[empty_desto]` | 3/3 | — | Examples show `"now_local":"2025-09-10T03:30:00Z"` | `2025-09-10T02:00Z`. The seconds were dropped, a regression from earlier checkpoints. |
| **execution_server** | 6 | `test_11_create_duplicate_environment` | 3/3 | — | "**404** when `environment` … creates duplicate environment", with code `ENVIRONMENT_EXISTS` | 409. That's the conventional status, but it contradicts the spec. The spec's 404 may itself be a typo. |
| **database_migration** | 4 | `test_rollback_to_version` | 3/3 | — | Example events show `"type": "add_foreign_key"`. `_migrations.operations` stores the rollback data. | Three different bugs:<br>low logs the inverse op (`drop_foreign_key`)<br>medium can't find the FK by name in the seed DB<br>high depends on its own `_migration_constraints` table, which the seed DB lacks |
| **eve_industry** | 4 | `test_plan_core[barrage_l_me10_te20-3]` | 3/3 | — | Build string forms: Normal is `{Item} {Runs} {ME} {TE} x{N}`. Decryptor names come from a fixed list of 9. | Three different bugs:<br>low parses `10` as a decryptor and crashes<br>medium buys 1,400 Morphite instead of 1,350<br>high buys 90 R.A.M. instead of 100 |
| **sith** | 2 | `test_infer_implicit_none_for_no_return` | 9/12 | luna · MyTeam_design_implement_review_medium<br>sol · codex_just-solve_low<br>sol · MyTeam_Triple_Triage_medium | Builtins, "including None", use `full_name` `builtins.<name>` | Returned `NoneType`, nothing, or exit 1 |
| | 2 | `test_infer_union_from_multiple_return_paths` | 8/12 | luna · codex_just-solve_low<br>luna · codex_just-solve_high<br>luna · MyTeam_design_implement_review_medium<br>sol · MyTeam_Triple_Triage_medium | `<col>` is "number of characters before the cursor", so a cursor right after `x` sits on `x` | "cursor is not on a name", or exit 1 |
| | 3 | `test_infer_across_files_with_project` | 8/12 | luna · codex_just-solve_high<br>luna · MyTeam_design_implement_review_medium<br>sol · codex_just-solve_low<br>sol · MyTeam_Triple_Triage_medium | `--project` enables resolution across files | Wrong definitions or exit 1 |
| | 4 | `test_signatures_dataclass_constructor_includes_annotated_fields` | 10/12 | sol · codex_just-solve_low<br>sol · MyTeam_Triple_Triage_medium | Signature help for calls | Empty params for the constructor a dataclass generates |
| | 5 | `test_extract_variable_inserts_assignment_and_replaces_expression` | 10/12 | luna · codex_just-solve_medium<br>luna · codex_just-solve_high | Columns are 0-based, lines are 1-based, and `--until` is the end position | Rejected a valid selection as "not a complete expression" |
| **log_query** | 3 | `test_checkpoint_3_core[02_preserving_left_alias_star]` | 10/12 | luna · codex_just-solve_medium<br>luna · MyTeam_Triple_Triage_medium | Left-join semantics with `alias.*` projection | Returned the wrong row set for the preserved left side |
| **mocked_http** | 8 | `test_evaluate_http_success` | 5/13 | luna · codex_just-solve_low<br>luna · MyTeam_design_implement_review_low<br>sol · codex_just-solve_low, _medium<br>sol · MyTeam_Triple_Triage_low, _medium<br>sol · MyTeam_design_implement_review_low, _medium | The evaluate response includes per-action results | Left out `reply_http_action_performed`, or the server crashed on startup |
