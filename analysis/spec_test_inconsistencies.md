# Spec vs. Test Inconsistencies — SCBench Problems

## Scope

- Source: `~/.cache/scbench/problems` (synced catalog)
- Inputs: `checkpoint_N.md`, `tests/` (test files, conftest, helpers, data). Solutions not read.
- Specs and tests taken at face value. Nothing was executed.
- Reviewed: 36 of 36 problems, every checkpoint of each.

## Severity

| Level | Meaning |
|---|---|
| high | Contradiction, or a test a spec-faithful solution cannot pass |
| medium | Test asserts an unstated detail or one reading of an ambiguous rule |
| low | Minor wording, cosmetic, or broken spec example |

## Summary

| Problem | High | Medium | Low | Total |
|---|---|---|---|---|
| cfgpipe | 2 | 7 | 12 | 21 |
| circuit_eval | 0 | 6 | 4 | 10 |
| code_search | 0 | 10 | 4 | 14 |
| dag_execution | 0 | 5 | 6 | 11 |
| database_migration | 3 | 9 | 6 | 18 |
| datagate | 0 | 4 | 9 | 13 |
| dynamic_buffer | 4 | 5 | 6 | 15 |
| dynamic_config_service_api | 4 | 8 | 6 | 18 |
| env_manager | 1 | 10 | 6 | 17 |
| etl_pipeline | 0 | 5 | 5 | 10 |
| eve_industry | 4 | 4 | 4 | 12 |
| eve_jump_planner | 1 | 8 | 4 | 13 |
| eve_market_tools | 6 | 11 | 5 | 22 |
| eve_route_planner | 5 | 7 | 6 | 18 |
| execution_server | 0 | 12 | 6 | 18 |
| file_backup | 5 | 6 | 5 | 16 |
| file_merger | 0 | 10 | 6 | 16 |
| file_query_tool | 4 | 6 | 8 | 18 |
| forge | 3 | 9 | 7 | 19 |
| l2m | 6 | 5 | 3 | 14 |
| layered_config_synthesizer | 4 | 9 | 3 | 16 |
| log_query | 1 | 11 | 3 | 15 |
| meshctl | 3 | 13 | 4 | 20 |
| metric_transform_lang | 5 | 8 | 7 | 20 |
| migrate_configs | 4 | 8 | 3 | 15 |
| mocked_http | 3 | 14 | 5 | 22 |
| mvvault | 2 | 14 | 8 | 24 |
| pwd_manager | 4 | 16 | 5 | 25 |
| recli | 11 | 28 | 5 | 44 |
| rejector | 1 | 10 | 2 | 13 |
| sheeteval | 2 | 18 | 3 | 23 |
| sith | 2 | 13 | 7 | 22 |
| test_translator | 9 | 12 | 1 | 22 |
| textdrop | 2 | 8 | 8 | 18 |
| trajectory_api | 5 | 6 | 8 | 19 |
| xjq | 0 | 6 | 4 | 10 |
| **Total** | **106** | **341** | **194** | **641** |

## High-Severity Index

| Problem | Checkpoint | Finding |
|---|---|---|
| cfgpipe | checkpoint_1 | Priority rule says "first source wins" but tests require the last present source to win |
| cfgpipe | checkpoint_6 | Test fails implementations that emit the optional secondary baseline event |
| database_migration | checkpoint_2 | transform_data on a missing target column must fail, but the spec says the column is created |
| database_migration | checkpoint_4 | Seed stores `operations` as a JSON object, but the spec says a JSON array |
| database_migration | checkpoint_5 | `migrate` with `--migrations-dir` auto-applies dependencies, which is never specified |
| dynamic_buffer | checkpoint_1 | JS harness requires `new` + `.process(path)`, but the spec's usage calls the preprocessor directly |
| dynamic_buffer | checkpoint_2 | STATE_TOGGLE_LABEL expected values violate the spec's state-machine model |
| dynamic_buffer | checkpoint_3 | Same STATE_TOGGLE_LABEL sample, opposite expectations from checkpoint_2 |
| dynamic_buffer | checkpoint_3 | JS usage restated as `new` + direct call; harness still requires `.process` |
| dynamic_config_service_api | checkpoint_3 | No way to make the first proposal, so the core workflow is skipped and `test_11` fails |
| dynamic_config_service_api | checkpoint_4 | Evaluate looks up configs with a scope that doesn't match any created config |
| dynamic_config_service_api | checkpoint_4 | First-proposal bootstrap gap breaks checkpoint_4 proposal, merge, and regression tests |
| dynamic_config_service_api | checkpoint_4 | Bundles without a `warn` rule are expected to be accepted |
| env_manager | checkpoint_5 | Archive format is "implementation-defined", but tests require a `shutil.unpack_archive`-recognized extension |
| eve_industry | checkpoint_5 | Job at exactly the split threshold is split, contradicting the ">" rule and the pseudocode |
| eve_industry | checkpoint_6 | Stock-target items with stock are omitted from materials.csv |
| eve_industry | checkpoint_6 | Datacore stock fully consumed by a 24-datacore invention |
| eve_industry | checkpoint_6 | Exact-threshold split carried into the checkpoint 6 core test |
| eve_jump_planner | checkpoint_1 | Spec example docks at a different Egghelende station than the core test |
| eve_market_tools | checkpoint_1 | Hub-compare volumes are declared float but the test expects ints |
| eve_market_tools | checkpoint_3 | `raw_ship` must include collateral, but the spec formula leaves it out |
| eve_market_tools | checkpoint_4 | Trade competition counts are declared int but the test expects floats |
| eve_market_tools | checkpoint_4 | Trade results exceed the default competition limits |
| eve_market_tools | checkpoint_4 | Trade prices under 1000 are rounded to integers and do not match the reported margin and ppu |
| eve_market_tools | checkpoint_4 | Haul `sell_price` is declared float but the test expects ints |
| eve_route_planner | checkpoint_2 | Freighter routed through null-sec Zarzakh |
| eve_route_planner | checkpoint_2 | multi_hop splits cargo that fits in one hold into two trips |
| eve_route_planner | checkpoint_3 | Duplicated contract in same_location_contract |
| eve_route_planner | checkpoint_3 | Trip output adds a START line that the plan format does not have |
| eve_route_planner | checkpoint_3 | Contracts that fit one hold are split into separate trips |
| file_backup | checkpoint_1 | Relative `--mount mount` is never resolved to the test's tmp dir |
| file_backup | checkpoint_2 | `verify` JOB_COMPLETED must omit `total_size`, but the spec says verify output matches full's |
| file_backup | checkpoint_2 | Spec pack example finalizes an oversized pack early; tests finalize it late |
| file_backup | checkpoint_4 | Excluded files are emitted before selected files, breaking lexicographic order |
| file_backup | checkpoint_4 | Spec "all unchanged" example emits PACK_UNCHANGED before the next FILE_SELECTED; tests emit it after |
| file_query_tool | checkpoint_2 | JSON file layout in tests contradicts the spec's JSON example |
| file_query_tool | checkpoint_5 | Example 2 (high-earning managers) omits Bob; test includes him |
| file_query_tool | checkpoint_5 | Example 6 (EXISTS) lists Charlie instead of David; test lists David |
| file_query_tool | checkpoint_5 | Correlated-subquery AVG formatting: spec shows `94000.0`, test requires `94000` |
| forge | checkpoint_1 | Tests rewrite an unspecified on-disk store file (`blueprints.json`) |
| forge | checkpoint_4 | Tests rewrite an unspecified on-disk store file (`units.json`) |
| forge | checkpoint_8 | Test seeds an unspecified schema storage file (`schema.json`) |
| l2m | checkpoint_4 | Docusaurus solution header drops the colon that the header template adds |
| l2m | checkpoint_5 | Default-mode itemize-in-enumerate now requires a blank line that checkpoint_2 forbade |
| l2m | checkpoint_5 | Simple mode inserts a blank line between parent item and first nested bullet |
| l2m | checkpoint_5 | Simple mode inserts a blank line after an enumerate nested in itemize |
| l2m | checkpoint_5 | Docusaurus headers with theorem titles drop the template's trailing colon |
| l2m | checkpoint_5 | Docusaurus exercice headers do not follow the header template |
| layered_config_synthesizer | checkpoint_2 | Spec says to leave warnings.txt at 0 bytes, but tests require "\n" |
| layered_config_synthesizer | checkpoint_2 | Env values are expected to be interpolated recursively |
| layered_config_synthesizer | checkpoint_3 | Regression tests require the defaults label to change to "overrides/defaults.yaml" |
| layered_config_synthesizer | checkpoint_3 | Multi-line violations.ndjson is compared as exact text, with sorted keys and fixed messages |
| log_query | checkpoint_5 | Part 5 predicate grammar permits field-to-field comparison, but a Part 1 regression test requires an error |
| meshctl | checkpoint_2 | Omitted `spec.instances` on a stopped mesh both resumes and does not resume |
| meshctl | checkpoint_2 | replicationFactor validation is skipped for stopped meshes |
| meshctl | checkpoint_3 | Vault tests assert exact error order although the spec says order is not part of the contract |
| metric_transform_lang | checkpoint_3 | Malformed timestamp in a "valid" row is counted in the expected totals |
| metric_transform_lang | checkpoint_4 | Full outer join keeps a row whose projected `timestamp` is null and windows it |
| metric_transform_lang | checkpoint_4 | Regression case expects recursive directory traversal without `recursive: true` |
| metric_transform_lang | checkpoint_5 | Full outer join null-timestamp row (same issue as checkpoint 4) |
| metric_transform_lang | checkpoint_5 | Regression case expects recursive traversal without `recursive: true` (same issue as checkpoint 4) |
| migrate_configs | checkpoint_3 | Inheritance parents and the inheritance config file are silently excluded from rule application |
| migrate_configs | checkpoint_4 | Inheritance resolution behavior contradicts checkpoint 3 (directive kept, parent sometimes not merged) |
| migrate_configs | checkpoint_4 | Spec Examples 5 and 9 contradict checkpoint 3 directive removal and each other |
| migrate_configs | checkpoint_5 | Validation ignores parent files and the inheritance config file |
| mocked_http | checkpoint_3 | `send_http` with GET can never be captured by the webhook sink |
| mocked_http | checkpoint_6 | `omctl` must be `omctl.py` beside the entrypoint, which the spec never states |
| mocked_http | checkpoint_7 | Tests require specific Python client libraries and API shapes |
| mvvault | checkpoint_1 | History tests require chronologically sorted JSON key order |
| mvvault | checkpoint_2 | Legacy-source tests only work if the HTTP client is `urllib.request.urlopen` |
| pwd_manager | checkpoint_3 | Tests pass `-t` / `-p` flags that checkpoint 3 never defines |
| pwd_manager | checkpoint_4 | `-c`-only test can only pass if the payload is named `.secure.db` |
| pwd_manager | checkpoint_4 | Auto-lock behavior tested in checkpoint 4 before checkpoint 5 defines it |
| pwd_manager | checkpoint_5 | Auto-lock tests require Python's `time.monotonic` as the clock |
| recli | checkpoint_1 | Concrete command set and signatures are never specified |
| recli | checkpoint_3 | `site list` must return a specific seeded row with `tags` and `meta` |
| recli | checkpoint_4 | Exit-code -1 test produces a signal exit, not -1, and depends on `site list` calling docker |
| recli | checkpoint_6 | `site list`/`site create`/`site delete` now require docker, breaking earlier no-docker tests |
| recli | checkpoint_6 | Base compose file location, override directory, and `docker-compose` binary unspecified |
| recli | checkpoint_6 | Exact project naming prefix asserted although spec leaves it open |
| recli | checkpoint_7 | Migration location, filename convention, module API, and columns are test-only |
| recli | checkpoint_7 | Discovery test expects an invalid migration to be silently ignored |
| recli | checkpoint_8 | `cli update` synopsis drops `--archive`/`--path` that checkpoint 4 tests still use |
| recli | checkpoint_8 | First-run success message breaks checkpoint 1 output-equality tests |
| recli | checkpoint_8 | Compose version check fails against the shared fake `docker-compose` |
| rejector | checkpoint_4 | Max-iterations row without evaluation expects `passed: false` |
| sheeteval | checkpoint_3 | Exponent associativity contradicts "spreadsheet-style" convention |
| sheeteval | checkpoint_7 | Normal-mode HTML subtotal text uses `Sheet '<name>':` prefix |
| sith | checkpoint_1 | Star import honors `__all__`, but the spec defines "public" as "does not start with `_`" |
| sith | checkpoint_6 | Fake Python executables only answer specific probe-script substrings |
| test_translator | checkpoint_3 | Assertions that never call the entrypoint are silently skipped at checkpoint 1 but become errors under single-call traceability |
| test_translator | checkpoint_4 | Loops that "cannot be evaluated" must `fail` per the spec, but the tests require `error` |
| test_translator | checkpoint_5 | Generated tester files match the "test-like" pattern that is now a discovery error |
| test_translator | checkpoint_5 | Checkpoint 2 regression cases break the new mutation-pattern constraints |
| test_translator | checkpoint_5 | Aliased variable passes even though the assert references neither the argument nor the result |
| test_translator | checkpoint_6 | Checkpoint 1 regression test still requires `cpp` and `rust` to be rejected |
| test_translator | checkpoint_7 | `--list-tests` on an empty file must pass, contradicting the empty-discovery error |
| test_translator | checkpoint_7 | Bare call followed by `assert True` must run and time out instead of being a discovery error |
| test_translator | checkpoint_7 | Python concurrent-async test makes two entrypoint calls but forbids a generate failure |
| textdrop | checkpoint_4 | Debug template test depends on guessed filenames and placeholder syntax |
| textdrop | checkpoint_4 | Debug docs-reload tests conflict with the template-reload test |
| trajectory_api | checkpoint_2 | Finalize tests contradict each other on "assistant only at the end" |
| trajectory_api | checkpoint_2 | Later tests create finalized trajectories that the checkpoint_1 test rejects |
| trajectory_api | checkpoint_3 | A fork whose only assistant step is last is expected to finalize |
| trajectory_api | checkpoint_5 | Trajectory create expects 200 instead of 201 |
| trajectory_api | checkpoint_5 | An oversized toolpack expects 413, but the spec says 400 |

## Findings by Problem

## cfgpipe

### checkpoint_1

#### Priority rule says "first source wins" but tests require the last present source to win
- **Severity:** high
- **Spec:** `checkpoint_1.md` §4 — "Priority order: `default`, `env`, `file`, `arg`. The first source that provides a value wins."
- **Test:** `tests/test_checkpoint_1.py::test_priority_chain` — default `3000`, env `5000`, file `42`, arg `-port=7000`; asserts `{"host": "arg-host", "port": "7000"}`. Also `test_file_overrides_env` expects file `8080` over env `5000`.
- **Inconsistency:** Read literally, the sentence makes `default` win whenever it is declared, so the result would be `localhost`/`3000`. The tests (and the spec's own example 8.1, where env `9090` beats default `3000`) require later sources in the list to override earlier ones. Later checkpoints ("A primary-store value overrides `default`, `env`, and `file`") confirm the override reading, but the checkpoint_1 sentence states the opposite.

#### Overridden lower-priority sources must still parse successfully
- **Severity:** medium
- **Spec:** `checkpoint_1.md` §4 — "When a source provides a value, it is parsed against the parameter's declared type. If parsing fails, resolution halts immediately — no further sources for that parameter are consulted".
- **Test:** `tests/test_checkpoint_1.py::test_default_parse_error_stops` (default `oops`, env `9000`, arg `--port=7000`; expects error naming `port`, `default`, `integer`) and `::test_env_parse_error_priority` (env `oops`, arg `--port=9000`; expects env error).
- **Inconsistency:** The tests require walking the sources from lowest to highest priority and failing on a bad value that a higher-priority source would override. A spec-faithful implementation that checks the highest-priority source first (the natural "highest priority wins" model) would return `7000`/`9000` and never look at the bad value. The spec's sentence is ambiguous about walk direction, and its "first source wins" wording points the other way (see the finding above).

#### Error messages must contain specific words the spec never names
- **Severity:** low
- **Spec:** `checkpoint_1.md` §4 — "The error must identify the parameter, the source, and the parse-failure reason"; "any unresolved parameters produce a single error naming all of them"; §3 says only that a non-string source field is "a schema validation failure".
- **Test:** `tests/test_checkpoint_1.py::test_unresolved_params_error` requires the word `unresolved`; `::test_invalid_schema_json` requires `schema` and `json`; `::test_non_string_default`, `::test_non_string_env`, `::test_non_string_file`, `::test_non_string_arg` require the word `string`.
- **Inconsistency:** The spec requires naming the parameters and source but never requires these literal words. An error such as "missing values for: db_host, db_port, db_name" meets the spec and fails the test.

#### Boolean input with surrounding whitespace must be rejected
- **Severity:** low
- **Spec:** `checkpoint_1.md` §6 — `boolean` accepts "common boolean string representations".
- **Test:** `tests/test_checkpoint_1.py::test_invalid_boolean[whitespace]` — `--enabled= true` must fail with `enabled`, `arg`, `boolean`.
- **Inconsistency:** The spec never says whether input is trimmed. File values are trimmed, so an implementer could reasonably trim arg values too, and this test would then fail.

### checkpoint_2

#### Duplicate-key error must win over missing-store error and must not mention "configured"
- **Severity:** medium
- **Spec:** `checkpoint_2.md` §3 — duplicate keys are "a schema error that fails before resolution, naming both parameters"; §6 — a missing `--primary-store` makes "setup fail before resolution begins". The spec gives no precedence between the two.
- **Test:** `tests/test_checkpoint_2.py::test_duplicate_keys_fail_first` — with no `--primary-store` flag, it asserts the duplicate error and `assert "configured" not in result.stderr.lower()`.
- **Inconsistency:** The spec does not say which pre-resolution check runs first. The test also bans the word "configured" from stderr, so a duplicate-key message such as "duplicate primary-store key configured for read_timeout and write_timeout" fails.

#### Duplicate error must contain the shared store key
- **Severity:** low
- **Spec:** `checkpoint_2.md` §3 — "a schema error that fails before resolution, naming both parameters."
- **Test:** `tests/test_checkpoint_2.py::test_duplicate_error_key` — `assert_error(result, "cfg/timeout")`. `test_duplicate_store_keys` also requires the literal word `duplicate`.
- **Inconsistency:** Checkpoint 2 requires naming both parameters but never the key. Checkpoint 3 example 6.4 adds the key, but this checkpoint_2 test asserts it a checkpoint early.

#### Non-200 error must include the HTTP status code
- **Severity:** low
- **Spec:** `checkpoint_2.md` §5 — "Connector failures (non-200, malformed response, network error) are fatal".
- **Test:** `tests/test_checkpoint_2.py::test_non_200_fatal` — `assert_error(result, "primary", "500")`.
- **Inconsistency:** The spec requires the failure to be fatal but never requires the status code in the message.

#### Missing `version` treated as malformed though only `value` matters
- **Severity:** low
- **Spec:** `checkpoint_2.md` §5 — "`200 OK` with body `{"found": true, "value": "<string>", "version": <int>}` means the key is present. Only `value` participates in resolution."
- **Test:** `tests/test_checkpoint_2.py::test_missing_version_field` — `{"found": true, "value": "store-name"}` must fail with a malformed-response error.
- **Inconsistency:** "Only `value` participates" suggests an implementer can ignore `version` during seed resolution. The test instead requires strict validation of a field the spec says is unused.

### checkpoint_3

#### No stderr line may end with a period
- **Severity:** medium
- **Spec:** `checkpoint_3.md` §4 — "Composed paths never have a leading or trailing dot."
- **Test:** `tests/test_checkpoint_3.py::test_composed_paths_format` — `assert ".\n" not in result.stderr`. For every line containing `"a"`, it also asserts `not line.strip().endswith("c.")`.
- **Inconsistency:** The spec forbids dots inside composed paths only. The test rejects any stderr line ending in sentence punctuation, so "error: unresolved parameters: a.b.c." fails even though the path `a.b.c` is correct.

#### Schema error messages must use specific literal words
- **Severity:** low
- **Spec:** `checkpoint_3.md` §3/§6.3/§6.5 — "Error identifies group path `cache` and the offending annotation"; "Error identifies `metrics.endpoint` and the unrecognized type `url`"; root "must be a non-empty JSON object".
- **Test:** `tests/test_checkpoint_3.py::test_group_annotation_rejected` requires `group`; `::test_unrecognized_type_path` requires `unrecognized`; `::test_root_non_empty_object` requires `object` (array root) and `empty` (`{}` root); `::test_duplicate_keys_hierarchy` requires `duplicate`.
- **Inconsistency:** The spec says what each error must identify (path, annotation, type), not which words it must use. A message like "cache: env not allowed here" or "unknown type 'url' at metrics.endpoint" meets the spec and fails these tests.

### checkpoint_4

#### Poll-interval duration syntax is unspecified, and checkpoint_5's duration grammar rejects the value the tests use
- **Severity:** medium
- **Spec:** `checkpoint_4.md` §5 — "`--secondary-store-poll-interval <duration>`". Only `2s` appears in an example. `checkpoint_5.md` §2 defines duration as "Recognized units: `h`, `m`, `s`" and calls "unknown units" "fatal parse failures".
- **Test:** `tests/test_checkpoint_4.py::test_secondary_polling` (and most watch tests) pass `--secondary-store-poll-interval 50ms`. `tests/test_checkpoint_6.py::_start_secondary_watch_with_optional_poll_interval` also retries with `50ms`. Meanwhile `tests/test_checkpoint_5.py::test_unknown_duration_units[5ms]` requires `5ms` to be rejected as a duration.
- **Inconsistency:** Checkpoint 4 never defines `<duration>`, so `ms` support is a guess. Once checkpoint 5 defines a duration grammar without `ms`, an implementer who reuses that parser for the poll interval fails every checkpoint 4 regression watch test.

#### Behavior for secondary `missing` items during monitoring is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_4.md` §5 — "Later successful observations emit events only when the string representation changes from the last successful one." It does not say whether a `missing` item is a successful observation or whether the parameter falls back to lower-priority sources.
- **Test:** `tests/test_checkpoint_4.py::test_secondary_missing_no_event` — after `queue_secondary_missing`, expects no output, then a later `8081` must report `previous == "8080"`.
- **Inconsistency:** Seed-time `missing` falls through to lower sources, so a reasonable implementation could treat a runtime `missing` as a fall back to the default `7000` and emit an event. The test encodes the other reading.

#### Behavior for secondary `error` items during monitoring is unspecified in checkpoint 4
- **Severity:** medium
- **Spec:** `checkpoint_4.md` §5 — defines `status` `error` but says only that "Parse-failing observations during monitoring are silently skipped". §4 makes primary-store monitoring failures fatal. Per-key error resilience first appears in `checkpoint_6.md` §4.
- **Test:** `tests/test_checkpoint_4.py::test_secondary_error_skipped` — an `error` item must produce no output and keep monitoring, with a later change reporting `previous == "8080"`.
- **Inconsistency:** Checkpoint 4 never says what an `error` item does. Primary monitoring treats connector failures as fatal, so treating a secondary `error` as fatal is a reasonable reading, and the test fails it. The skip behavior is only specified two checkpoints later.

#### Example 6.4 makes the optional baseline event look required and applies it to only one key
- **Severity:** low
- **Spec:** `checkpoint_4.md` §5 — "The implementation may emit an event for the initial baseline but is not required to." §6.4 says "First runtime observation emits an event even when matching the seed" and shows a baseline event for `server.port` only, not `server.host`.
- **Test:** `tests/test_checkpoint_4.py::_drain_optional_secondary_baseline` treats the baseline as optional.
- **Inconsistency:** The example contradicts the normative rule and is internally inconsistent, since both keys are monitored but only one gets a baseline event. The tests follow the normative rule, so this affects only a reader who trusts the example.

#### Missing `--secondary-store` failure is stated only under a condition where the flag is present
- **Severity:** low
- **Spec:** `checkpoint_4.md` §5 — "Watch setup requirements when `--watch` and `--secondary-store` are both present: ... and the store must be configured if any parameter references it."
- **Test:** `tests/test_checkpoint_4.py::test_secondary_no_flag` — without `--watch` and without `--secondary-store`, a schema declaring `secondary-store` must fail naming `secondary` and `app.name`.
- **Inconsistency:** The only sentence requiring a configured store sits under a condition where the store flag is already present, so it can never fire as written. The test relies on the implementer extending the checkpoint 2 primary-store rule by analogy.

#### Primary runtime updates are silently ignored when secondary holds the value
- **Severity:** low
- **Spec:** `checkpoint_4.md` §4 — "A runtime update applies only when newer than the last applied update for that parameter." §5 gives secondary priority over primary but never says how runtime events interact with that priority.
- **Test:** `tests/test_checkpoint_4.py::test_secondary_overrides_primary_runtime` — a newer primary update (v2) must produce no stdout.
- **Inconsistency:** The spec never says that change events track the effective resolved value rather than per-source updates. The v2 update is newer, so a per-source reading would emit an event. The test is a reasonable inference from the priority rules, but the spec never states it.

#### Error wording tokens
- **Severity:** low
- **Spec:** `checkpoint_4.md` §5 — "poll interval must be strictly positive"; §4 — monitoring failure "terminates non-zero with an error on stderr".
- **Test:** `tests/test_checkpoint_4.py::test_non_positive_poll` requires `poll` and `positive`; `::test_primary_watch_malformed_fatal` requires `primary` and (`malformed` or `response`); `::test_duplicate_secondary_keys` requires `duplicate`.
- **Inconsistency:** The spec requires only a stderr error, not these literal words.

### checkpoint_5

#### Typed-output switch versus earlier string-leaf tests
- **Severity:** low
- **Spec:** `checkpoint_5.md` §1 — "switches resolved configuration output from string-only leaves to type-native JSON serialization."
- **Test:** `tests/test_checkpoint_3.py::test_grouped_output_strings` branches on `checkpoint_name` and expects native types from checkpoint_5 on. Other earlier tests normalize through `stringify_resolved_payload`.
- **Inconsistency:** The earlier tests handle the change correctly, so there is no contradiction. The one leftover is the checkpoint_4 poll-interval `50ms` problem, recorded under checkpoint_4, which becomes live here because checkpoint_5 rejects `ms` as a duration unit.

#### Pattern error must contain the word "invalid"
- **Severity:** low
- **Spec:** `checkpoint_5.md` §2 — "The error identifies the parameter path, the invalid pattern, and the syntax error."
- **Test:** `tests/test_checkpoint_5.py::test_invalid_pattern` — `assert_error(result, "filter", "pattern", "invalid")`.
- **Inconsistency:** The spec requires the pattern text and the syntax error, not the literal word `invalid`. A message such as "filter: pattern '[unclosed': unterminated character set" meets the spec and fails the test.

### checkpoint_6

#### Test fails implementations that emit the optional secondary baseline event
- **Severity:** high
- **Spec:** `checkpoint_4.md` §5 (still in effect) — "The implementation may emit an event for the initial baseline but is not required to."
- **Test:** `tests/test_checkpoint_6.py::test_secondary_parse_skipped` — after reading the seed and config lines, it sets `ttl` to `not-an-int` and calls `process.expect_no_stdout(duration=0.6)` without first draining an optional baseline event. Sibling tests (`test_secondary_failure_baseline`, `test_secondary_recovery_no_event`) drain it explicitly.
- **Inconsistency:** An implementation that emits the permitted baseline event (`{"path":"cache.ttl",...,"current":"300"}`) on its first poll puts that line on stdout during the 0.6 s window, and `expect_no_stdout` fails. The test cannot pass for a spec-compliant implementation that takes the allowed option.

#### Default poll interval is unspecified; the test helper assumes a fast default or a specific error phrase
- **Severity:** medium
- **Spec:** No checkpoint gives a default for `--secondary-store-poll-interval` or says that omitting it in watch mode is an error. `checkpoint_4.md` §5 says only "poll interval must be strictly positive".
- **Test:** `tests/test_checkpoint_6.py::_start_secondary_watch_with_optional_poll_interval`, used by `test_secondary_partial_failure`, `test_secondary_failure_baseline`, `test_secondary_prefix_monitoring`, `test_secondary_batch_monitoring`, `test_secondary_parse_skipped`, and `test_secondary_recovery_no_event`. It first runs without the flag. It retries with `50ms` only if the process exits and stderr contains the exact phrase `poll interval`. Otherwise it continues and waits at most 3 s for change events.
- **Inconsistency:** An implementation with a reasonable default (say 5 s or 30 s) never polls inside the 3 s window, so these tests time out. An implementation that rejects the missing flag with a message like "--secondary-store-poll-interval is required" has no literal "poll interval" with a space, so the helper re-raises. Neither outcome follows from the spec.

---

## circuit_eval

### checkpoint_1

#### Bracket regression case now depends on malformed declaration, not on brackets being unsupported
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Brackets `[` and `]` are not supported in this part → `CircParseError`". `checkpoint_3.md` later allows brackets: "**Vector**: `v[msb:lsb]`".
- **Test:** `tests/test_checkpoint_1.py::test_check_parse_errors_have_location[brackets]` — `input a[0]` must give exit 2, `CircParseError`, with file/line/col. It runs as a regression test from checkpoint 3 onward.
- **Inconsistency:** From checkpoint 3 on, brackets are legal, so the case only stays an error because `a[0]` lacks the `msb:lsb` colon. Checkpoint 3 never says a single-index declaration is invalid or which error it raises. An implementer who reads `a[0]` as `[0:0]` or reports a semantic error (exit 3) fails a regression test.

### checkpoint_2

No inconsistencies found.

### checkpoint_3

#### IndexOutOfBoundsError message must contain the offending index
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Error messages must include the relevant width values." Nothing says the index value must appear.
- **Test:** `tests/test_checkpoint_3.py::test_check_index_out_of_bounds_error` — for `y = a[5]` on `a[3:0]`, asserts `"5" in message`.
- **Inconsistency:** The spec asks for widths in the message, and the width here is 4. The test instead requires the index (5). A message such as "index out of bounds for signal a of width 4" follows the spec but fails the test.

### checkpoint_4

No inconsistencies found.

### checkpoint_5

#### JsonSchemaError exit code assumes schema errors count as validation, not parse
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Format-specific errors follow existing conventions: parse/syntax errors exit `2`, validation/semantic errors exit `3`." The table lists `JsonSchemaError` with no exit code.
- **Test:** `tests/test_checkpoint_5.py::test_json_errors` — `bad_version.json` and `missing_inputs.json` must give `JsonSchemaError` with exit `3`.
- **Inconsistency:** The spec leaves it open whether a structural schema mismatch (missing key, wrong `format_version`) is a parse error or a validation error. The test fixes it at 3. A reasonable implementation could use 2, alongside `JsonParseError` and `BenchParseError`.

#### BENCH redefinition case also contains a bare-identifier RHS
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — the only listed assignment form is "`lhs = OP(arg1, arg2, ...)` | Wire assignment", and "RHS must only contain operator calls and identifiers".
- **Test:** `tests/test_checkpoint_5.py::test_bench_errors` (`redef.bench`) — the file has `t = NOT(a)`, `t = BUF(a)`, `y = t` and expects `RedefinitionError`, exit 3.
- **Inconsistency:** If bare `y = t` is not a valid BENCH statement, the file holds both a parse error and a redefinition. The test then assumes the redefinition is detected first. An implementation that parses the whole file before validating, and rejects non-call RHS, would report `BenchParseError` (exit 2). The spec allows either reading.

### checkpoint_6

#### BENCH `wires_count` assumes assigned OUTPUT names are not wires
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`OUTPUT(name)` | Declare an output reference"; "`OUTPUT(x)` must reference either an input or a defined wire"; "Wires are implicitly declared by assignment." `checkpoint_6.md` — "`wires_count` | Number of wire signals".
- **Test:** `tests/test_checkpoint_6.py::test_stats_cross_format[bench]` — for `DECODER_BENCH` (assignments to `nsel`, `y0`, `y1`; outputs `y0`, `y1`), asserts `wires_count == 1`.
- **Inconsistency:** The BENCH spec says assignments declare wires and that OUTPUT refers to a defined wire. Read literally, `y0` and `y1` are wires too, which gives `wires_count == 3`. The test requires that output-assigned names be left out of the wire count, and the spec never says so.

#### Exhaustive lint at 20 input bits must finish inside the 10 s harness timeout
- **Severity:** low
- **Spec:** `checkpoint_6.md` — "If M ≤ N: Evaluate all 2^M input combinations."
- **Test:** `tests/test_checkpoint_6.py::test_lint_max_input_bits[20-20-run]` — 20-bit input with `--max-input-bits 20`. `helpers.run_command` uses `timeout=10`.
- **Inconsistency:** A literal implementation evaluates 2^20 (about 1M) assignments, which can exceed 10 s in an interpreted language. The test passes only if the implementation is fast or stops early once an output is shown to be non-constant. The spec does not mention early exit.

### checkpoint_7

#### Cone assignment ordering encodes one reading of "dependency order; ties broken by LHS name"
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "Assignments in dependency order; ties broken by LHS name".
- **Test:** `tests/test_checkpoint_7.py::test_cone_outputs_sorted_and_inputs_pruned` — for `t = AND(a, b)`, `y = OR(a, t)`, `z = NOT(c)`, expects the order `t`, `y`, `z`.
- **Inconsistency:** The expected order comes from a Kahn-style topological sort that always picks the smallest ready LHS. The rule can also mean "sort by dependency depth, then by name," which puts `t` and `z` (depth 1) before `y` (depth 2) and gives `t`, `z`, `y`. The spec's only example (`t1`, `sum`) fits both readings.

#### Spec equiv example: `comparisons` count does not match its counterexample
- **Severity:** low
- **Spec:** `checkpoint_7.md` — the "Success JSON (not equivalent)" example shows `"comparisons": 3` with counterexample `a=1, b=1` on a 2-input circuit. The later xor/or example shows `"comparisons":4` for a mismatch at `a=1,b=1`.
- **Test:** not asserted by any test.
- **Inconsistency:** With ascending enumeration (00, 01, 10, 11), a first mismatch at `a=1,b=1` is comparison 4, as the second example shows. The first example's value of 3 contradicts that. The spec also never states the enumeration order or whether `comparisons` counts up to the first mismatch.

### checkpoint_8

#### "Deterministic sorted order" tested as plain lexicographic string order
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "**Sorted**: arguments in deterministic sorted order".
- **Test:** `tests/test_checkpoint_8.py::test_opt_postcondition_associative_ops_flattened_sorted` — asserts `args == sorted(args, key=normalize_sort_key)`, which is string order of each argument with whitespace removed.
- **Inconsistency:** The spec only requires a deterministic sorted order and does not name the key. An optimizer that sorts by structure (for example identifiers before literals or before nested calls, or by node id) meets the spec but fails this test.

#### Convergence test bounds the size and behavior of the unspecified `clean` pipeline
- **Severity:** low
- **Spec:** `checkpoint_8.md` — "`clean` | Minimal normalization and cleanup". The passes in each pipeline are not listed. Iteration runs "until no pass reports a change in an iteration".
- **Test:** `tests/test_checkpoint_8.py::test_opt_report_stops_before_max_iters_when_converged` — on `BENCH_CIRC` with `--pipeline clean --max-iters 4`, asserts `len(passes) < 8` and `passes[-1]["changed"] is False`.
- **Inconsistency:** The `< 8` bound holds only if `clean` has few passes and converges within one or two iterations. With 4 or more passes, plus any pass that reports a change on the first iteration (for example, normalize reformatting an already-canonical input), the report has 8 or more entries. The spec leaves the pipeline contents and the meaning of "changed" open.

---

## code_search

### checkpoint_1

No inconsistencies found.

### checkpoint_2

No inconsistencies found.

### checkpoint_3

#### Spec example lists a nonexistent `exact-todo` match, out of order
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — example `main.py` is `def run():\n    print("hello")\n    # print(  name  )  # comment: not code\n    print(greeting())`, yet the example output ends with `{"rule_id":"exact-todo","file":"main.py",...,"start":{"line":3,"col":5},"end":{"line":3,"col":10},"match":"TODO:"}`. The spec also requires ordering by `file` first (checkpoint_1 Normalization).
- **Test:** none of the tests use this example; `tests/test_checkpoint_3.py::test_mixed_rules` covers exact+pattern mixing on different input.
- **Inconsistency:** Line 3 of `main.py` contains no `TODO:`, so a spec-faithful tool emits no `exact-todo` line. The line is also printed after the `web.js` match, which breaks the file-first ordering rule.

#### Spec example coordinates disagree with the spec's own end-exclusive rule
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — `print("hello")` at line 2 is reported with `"start":{"line":2,"col":5},"end":{"line":2,"col":18}`. `print(greeting())` has `$GREETING` range `{"start":{"line":4,"col":11},"end":{"line":4,"col":22}}`. `console.log("user", "user")` has `"end":{"line":1,"col":27}`. Checkpoint_1 defines `end` as the "position immediately AFTER the match".
- **Test:** `tests/test_checkpoint_3.py::test_simple_pattern_python` expects `print("hello")` at col 1 to end at col 15, which is the correct end-exclusive value.
- **Inconsistency:** With end-exclusive columns, `print("hello")` starting at col 5 ends at col 19, `greeting()` ends at col 21, and the `console.log(...)` call ends at col 28. The tests use correct values, so the spec example misleads anyone who calibrates against it.

#### `$$` literal-dollar test runs on invalid Python
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "The `pattern` must be valid code in the target language (with metavariables treated as valid placeholders)." and "`$$` in the pattern matches a literal `$` in the source code."
- **Test:** `tests/test_checkpoint_3.py::test_literal_dollar_sign` — source `$price = 100\n$cost = 50` and pattern `$$price = $VAL` with `languages: ["python"]`. The test expects a match `"$price = 100"` with `$VAL` = `100`.
- **Inconsistency:** Neither `$price = $VAL` nor the source file is valid Python, so the spec's validity precondition fails. A solution that parses patterns with a real Python parser and rejects invalid ones cannot pass. Only a lenient text/token matcher passes.

#### Optional metavariable with no binding omits the `captures` key
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — the pattern-match output schema always includes `"captures": { ... // one entry per metavariable bound in this match }`. The spec does not say how an optional `$X?` is keyed.
- **Test:** `tests/test_checkpoint_3.py::test_optional_metavar` — the `[]` match has no `captures` field at all. The `[value]` match uses the key `"$X"`, not `"$X?"`.
- **Inconsistency:** A spec-faithful output for an unbound optional would carry `"captures": {}`, and the test's exact-dict comparison rejects that. Dropping `?` from the capture key is also never stated.

#### JS pattern without `;` must exclude the source `;` from the match
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "A metavariable matches a single code element appropriate for that position." The spec says nothing about whether the match range covers the whole AST node or only the tokens the pattern spells out.
- **Test:** `tests/test_checkpoint_3.py::test_language_filtering` — pattern `const $VAR = $VAL` on `const x = 5;` expects `"match": "const x = 5"`, `end` col 12. `tests/test_checkpoint_4.py::test_fix_literal_dollar` asserts the same.
- **Inconsistency:** In JS the declaration node `const x = 5;` includes the semicolon, so a node-based matcher reports col 13 and `"const x = 5;"`. The tests encode a token-span reading that the spec never states.

#### Nested-call example shows only the outermost match despite "Find all matches"
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "Find all matches in source files where the rule's language applies." The `$X($Y)` example on `f(g(h(z)))` shows one output line, for the outermost call only.
- **Test:** `tests/test_checkpoint_3.py::test_sorting_same_start_different_end` — requires the outermost match and accepts extra nested matches if they are sorted.
- **Inconsistency:** `g(h(z))` and `h(z)` also match `$X($Y)`, so "find all matches" contradicts the single-line example output. The test is lenient and accepts both readings, but the spec gives contradictory guidance.

### checkpoint_4

#### Selector node-type names have no defined mapping to language AST nodes
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Matches AST nodes of the specified type." The spec gives only a flat list (`function_declaration`, `definition`, `numeric_literal`, `string_literal`, ...) and no per-language mapping.
- **Test:** `tests/test_checkpoint_4.py::test_simple_selector_cpp` — `function_declaration` must match the C++ function definitions `int add(int a, int b) {...}` and `void print() {...}`. `test_selector_with_fix` — `numeric_literal` must match Python integers. `test_selector_multi_language` — `string_literal` must match Python, JS, and C++ strings including the quotes.
- **Inconsistency:** The list also offers `definition`, and C++ grammars call these nodes function definitions. A solution could map `function_declaration` to C++ prototypes only and still be spec-faithful. The tests encode one specific mapping that the spec never gives.

#### Dry-run fix lines never report overlap
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — Fix semantics: "Fixes that overlap an earlier fix are skipped with `"skipped_reason": "overlap"`." This sits under general fix semantics, not under apply mode. The dry-run template shows `"applied": false, "skipped_reason": null`.
- **Test:** `tests/test_checkpoint_4.py::test_output_ordering_raw` (`--dry-run`) — rules `aaa` and `bbb` both fix `foo()` at the same range, and both fix lines expect `"skipped_reason": None`.
- **Inconsistency:** Under the general conflict-resolution rule, `bbb` overlaps `aaa` and gets `"overlap"` in dry-run too. The test encodes the reading that dry-run skips conflict resolution, which the spec only implies through a template.

#### Spec example repeats the wrong end column and uses the wrong root
- **Severity:** low
- **Spec:** `checkpoint_4.md` — `print("hello")` at line 2 col 5 is shown with `"end":{"line":2,"col":18}`. The apply-fixes run uses `... proj --rules rules.json --apply-fixes`, but the tree is `repo/`.
- **Test:** `tests/test_checkpoint_4.py::test_simple_fix_dry_run` expects the correct end-exclusive value (`print("hello")` from col 1 to col 15).
- **Inconsistency:** The correct end column is 19. The `proj` vs `repo` mismatch is cosmetic.

### checkpoint_5

#### Spec example coordinates are wrong throughout
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — for `func main() { log.Println("hi", 42) }` the spec gives start col 14, end col 37, and `$ARGS` cols 25–37. For `fn main() { println!("hi {}", 42); }` it gives 12–32, with the capture at 21–32. For the Java line it gives 37–61, with the capture at 57–61. For `main = putStrLn "hi"` it gives end col 24.
- **Test:** `tests/test_checkpoint_5.py::test_fix_dry_run_new_languages` and `test_pattern_match_go` use correct 1-based end-exclusive coordinates. For example, `putStrLn "test"` after `main = ` spans cols 8–23.
- **Inconsistency:** The correct values are 15–36 for the Go call (capture 27–35), 13–34 for the Rust macro (capture 22–33), 44–68 for the Java call (capture 63–67), and 8–21 for the Haskell call. The example contradicts the coordinate rules that the tests enforce.

#### Spec example output order violates the file sort rule
- **Severity:** low
- **Spec:** `checkpoint_5.md` — the example lists `main.go`, `main.rs`, `Main.java`, `Main.hs` in that order. The Normalization rule sorts by `file` lexicographically.
- **Test:** `tests/test_checkpoint_5.py::test_fix_dry_run_new_languages` lists `Main.java`, `app.go`, `main.hs`, `main.rs`, which is code-point order, but compares the outputs after sorting.
- **Inconsistency:** Code-point order puts `Main.*` before `main.*`, so the example ordering is wrong under the spec's own rule. It could lead an implementer toward a non-lexicographic sort.

#### One metavariable captures a multi-argument list
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "A metavariable matches a single code element appropriate for that position." Yet the `checkpoint_5.md` example shows `log.Println($ARGS)` capturing `"\"hi\", 42"`.
- **Test:** `tests/test_checkpoint_5.py::test_rust_println_macro_pattern` — `println!($ARGS)` on `println!("{}", x)` expects `$ARGS` text `"\"{}\", x"` (cols 10–17).
- **Inconsistency:** Two comma-separated arguments are not a single code element. A spec-faithful matcher binds `$ARGS` to one argument and fails to match a two-argument call. The test and the example require a metavariable to span a whole argument list or token tree.

#### Go `struct_declaration` must span the whole `type ... struct {}` declaration
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`selector` rules are the same." No mapping is given for the new languages.
- **Test:** `tests/test_checkpoint_5.py::test_go_struct_and_interface` — `struct_declaration` must match `type Person struct {\n\tName string\n\tAge  int\n}` from line 1 col 1, and `interface_declaration` must match `type Writer interface {...}` likewise.
- **Inconsistency:** In Go, the struct type itself starts at `struct {`, and the type spec starts at `Person`. The test requires the enclosing `type` declaration, which is one unstated mapping among several plausible ones.

#### Selector tests depend on statements at top level in invalid Go/Java files
- **Severity:** low
- **Spec:** `checkpoint_5.md` — not specified. Nothing says how to handle source files that do not parse.
- **Test:** `tests/test_checkpoint_5.py::test_checkpoint4_selector_fix_regression` — `test.go` = `return 42` and `test.java` = `return 42;` with no enclosing function or class. The test expects `return_statement` matches and applied fixes.
- **Inconsistency:** Neither file is valid Go or Java. Only an error-tolerant parser that still yields a return-statement node passes, and the spec never asks for error-tolerant parsing.

---

## dag_execution

### checkpoint_1

#### Nested task `output` recorded as parent-joined path
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`output` is the output directory where the results are saved too. Relative to the working dir if called from the entry point, otherwise relative to the parent cwd." The jobs example shows only `"output": "task_1"` for a task called from the entry task.
- **Test:** `tests/test_checkpoint_1.py::test_working_dirs` — `assert "B/A" in a_outputs` and `assert "C/A" in a_outputs` for task `A` (declared `output: "A"`) called from `B` and `C`.
- **Inconsistency:** The spec says where the directory lives but not what the jobs.jsonl `output` field holds. An implementer could reasonably record the declared value `"A"` (or an absolute path). The test requires the workspace-relative path joined onto the parent's output.

#### `fails(...)` vs `fail(...)` naming
- **Severity:** low
- **Spec:** `checkpoint_1.md` — Requires section says "`fails(<task>)` continues if the task fails", while the builtins list says "`requires` specific functions: `fail(<task>)`" and the example uses `fail(readResults_());`.
- **Test:** `tests/test_checkpoint_1.py::test_basic` (and `test_timeout`) — use `fail(readResults_());` / `fail(SlowTask());`.
- **Inconsistency:** The spec names the builtin two ways. The tests only use `fail`, so an implementer who followed the Requires section and implemented only `fails` would fail core tests.

#### Spec jobs.jsonl example contradicts its own echo/escape rule
- **Severity:** low
- **Spec:** `checkpoint_1.md` — the Run section says `echo "Done\n" >> task_1` yields `Done` followed by an extra blank line, so `\n` is interpreted. Yet the "exactly" jobs.jsonl example gives `"stdout": "hello\n"` for `echo "hello\n"`, `"stdout": "Finished."` for `echo "Finished."`, and `"stdout": "\n"` for `cat results.txt` on a missing file, which writes nothing to stdout.
- **Test:** `tests/test_checkpoint_1.py::test_basic` / `verify_jobs` — compares `stdout` after `.strip()`, so the expected values `"hello\n"`, `"Finished."` and `"\n"` pass only because whitespace is stripped.
- **Inconsistency:** The spec example claims to be exact but its stdout values don't match what its own rules produce (`"hello\n\n"`, `"Finished.\n"`, `""`). The tests mask this by stripping. An implementer who tried to reproduce the example byte-for-byte would be misled.

#### Bool params must render as `TRUE`/`FALSE` in `run`
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Bool values are `TRUE` and `FALSE`". Nothing says how a bool param renders when `${params.x}` is substituted into a `run` command.
- **Test:** `tests/test_checkpoint_1.py::test_bool_params` — the run block uses `if [ "${params.verbose}" = "TRUE" ]` and the test asserts `"Verbose mode enabled" in verbose_job["stdout"]` and `flag_exists` is True.
- **Inconsistency:** An implementation that substitutes Python/JSON-style `True`/`true` fails this test. The literal form is a reasonable inference but is never stated. Checkpoint 2's `test_cache_exclude` compares against lowercase `"true"` in its run block instead, as noted under checkpoint 2.

#### Logical `&&` operator used but not specified
- **Severity:** low
- **Spec:** `checkpoint_1.md` — Expressions lists negation `!`, `%` concat, and "All standard arithmetic are allowed for ints/floats". No logical or comparison operators are listed.
- **Test:** `tests/test_checkpoint_1.py::test_nested_loops` — `if (i == 1 && j == 2) { break; }`, expecting 11 `CreateMatrix` calls.
- **Inconsistency:** The test requires `&&` (and `==`, `>=`), which the spec never lists. C-like syntax makes them plausible, but the spec doesn't require them.

#### Error-path tests marked `functionality` instead of `error`
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Exit 2: `SYNTAX_ERROR`… Exit 3: `INVALID_PIPE`… (… undefined tasks, type mismatch …)".
- **Test:** `tests/test_checkpoint_1.py::test_edge_type_mismatch_invalid_pipe`, `::test_edge_undefined_task_invalid_pipe`, `::test_edge_bad_toml_syntax` — each is decorated `@pytest.mark.functionality` but asserts exit 3/2 with `INVALID_PIPE`/`SYNTAX_ERROR`.
- **Inconsistency:** These are error-handling cases like the other `@pytest.mark.error` tests in the file, so they are grouped as FUNCTIONALITY rather than ERROR.

### checkpoint_2

#### Lowercase `true`/`false` used as bool param values
- **Severity:** medium
- **Spec:** `checkpoint_1.md` (still in force) — "Bool values are `TRUE` and `FALSE`". Checkpoint 2 does not change this for params.
- **Test:** `tests/test_checkpoint_2.py::test_cache_exclude` (core) — `debug: bool = false`, `verbose: bool = false`, and calls such as `generate_report("sales", "pdf", true, false);`. The run block tests `[ "${params.debug}" = "true" ]`, while checkpoint 1's `test_bool_params` tests `= "TRUE"`.
- **Inconsistency:** A parser that accepts only `TRUE`/`FALSE` as the spec says would reject or mis-type these literals and fail a core test. The two checkpoints' tests also assume different string renderings of bools in `run`.

#### Global cache default assumed to be enabled
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — `[cache] enabled = true  # Global cache enable/disable`, with no default stated. "If `cache.enabled` is false, treat all tasks as if there are no cache settings for them." The task-level `enabled` default is stated as false.
- **Test:** `tests/test_checkpoint_2.py::test_basic_cache`, `::test_file_change`, `::test_cache_exclude`, `::test_ttl_strategy`, `::test_cascade_invalidation`, plus all checkpoint_3 tests — the configs have no `[cache]` section (or no config at all), yet the tests expect `CACHE_CHECK`/`CACHE_HIT` events and `cache_hit: true`.
- **Inconsistency:** The tests require global caching to default to on. The spec never says so, and it states the task-level default as false, which makes "default off" a plausible reading for the global flag too.

#### Cache hit still executes `requires` (cache checked after dependencies)
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "When task is called with same parameters/inputs → returns cached result". "Any task is cacheable so long as it modifies the state or something it depends on has been modified." Checkpoint 1 says "Run ALWAYS runs after requires finishes." Nothing says whether a cache hit skips the task's `requires`.
- **Test:** `tests/test_checkpoint_2.py::test_cascade_invalidation` — `orchestrate` calls `finalize()` three times. The test asserts `len(base_42_hits) >= 2` and that all calls after the first are hits.
- **Inconsistency:** `generate_base(42)` is reached only through `finalize → transform`. If a cache hit on `finalize` returns before running its `requires`, `generate_base(42)` runs only once and the assertion fails. The test therefore requires dependencies to execute before the cache lookup on every call. That is one reading of the garbled "something it depends on has been modified" sentence, which the spec never makes explicit.

### checkpoint_3

#### CachedTask variants assumed to share cache entries with the base task
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`CachedTask` takes in any of the cache specific parameters as a keyword argument… This means that the `module_1h` will now only re-fire if the cache is older than 1 hour and 1 second." Nothing says whether overridden settings (strategy, ttl, version) change the cache key. Checkpoint 2 describes `version` as "The version to use from the cache", which suggests it selects among entries.
- **Test:** `tests/test_checkpoint_3.py::test_strategy_override` (`always_cached(50)` must be a hit on the entry written by `hash_compute(50)`), `::test_full_object_replacement` (`partial("core")` must hit `build("core")`'s entry), `::test_ttl_override_basic` (`compute_10s(100)` must hit), `::test_noop_override`, `::test_disable_cache_override` (fourth call hits).
- **Inconsistency:** Core tests require the variant and the base task to read the same cache entry, so the cache key must ignore strategy and TTL overrides. The spec example implies this only for TTL. An implementation that folds the cache config (e.g. strategy) into the key would be a defensible reading and would fail `test_strategy_override`.

#### Invalid-override error test marked `functionality`
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "if the new cached parameters are invalid, you should `CACHE_ERROR`". `checkpoint_2.md` — "Exit 5: `CACHE_ERROR:<msg>`".
- **Test:** `tests/test_checkpoint_3.py::test_invalid_cached_param_cache_error` — decorated `@pytest.mark.functionality` and asserts `result.returncode == 5` with `CACHE_ERROR` in stderr.
- **Inconsistency:** This is an expected-error case but is grouped as FUNCTIONALITY rather than ERROR.

---

## database_migration

### checkpoint_1

#### Wording required for "column does not exist" error is not specified
- **Severity:** low
- **Spec:** `checkpoint_1.md` — lists "A column doesn't exist when trying to drop it" as an error and says "Error messages should be descriptive". The examples cover a missing file, an existing table, "SQL error: no such table", and a missing field. None covers a missing column.
- **Test:** `tests/test_checkpoint_1.py::test_column_missing_for_drop` — `assert "no such column" in stderr or "does not exist" in stderr`
- **Inconsistency:** The test only accepts two phrasings. A descriptive message such as "Error: invalid operation: column 'age' not found in table 'users'" follows the spec but fails. The sibling tests `test_column_already_exists` ("already exists"/"duplicate") and `test_table_missing_for_add_column` ("no such table"/"does not exist") are better anchored, because spec examples use those phrasings.

### checkpoint_2

#### transform_data on a missing target column must fail, but the spec says the column is created
- **Severity:** high
- **Spec:** `checkpoint_2.md` (transform_data constraints) — "Column must exist (for updates) or will be created (for new columns)"
- **Test:** `tests/test_checkpoint_2.py::test_transform_target_column_not_exists` — runs transform_data with `{"column": "nonexistent_column", "expression": "first_name"}` on a table without that column and asserts `result.returncode == 1`
- **Inconsistency:** The spec says a missing target column "will be created", so a faithful implementation adds `nonexistent_column` and exits 0. The test requires an error. The test docstring quotes only the first half of the spec sentence.

#### Output event shapes for the three new operations are never specified
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — has no Output section and no example output for `transform_data`, `migrate_column_data`, or `backfill_data`
- **Test:** `tests/test_checkpoint_2.py::test_migrate_column_data`, `test_backfill_data`, `test_transform_data` (all core) — expect exactly `{"event": "operation_applied", "type": "migrate_column_data", "table": "users", "from_column": ..., "to_column": ..., "version": 2}`, `{"event": "operation_applied", "type": "backfill_data", "table": "users", "column": "status", "version": 2}`, and `{"event": "operation_applied", "type": "transform_data", "table": "users", "version": 2}`
- **Inconsistency:** The tests compare whole event lists for equality, so the field set must match exactly. An implementer must guess that migrate_column_data includes `from_column`/`to_column`, that backfill_data includes `column`, and that transform_data includes no column field. A reasonable alternative, such as a `columns` list for transform_data, fails the core tests.

#### default_value interpreted as a SQL expression, which is unstated
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`default_value` is used for rows where `from_column` is NULL (optional)". The only example is `"default_value": null`.
- **Test:** `tests/test_checkpoint_2.py::test_migrate_column_data_default_value_for_null` — passes `"default_value": "'unknown'"` and asserts `rows[0] == (1, None, "unknown")`
- **Inconsistency:** The spec never says whether `default_value` is a literal or a SQL expression. If an implementation binds it as a literal parameter, the stored value is `'unknown'` with the quotes included, and the test fails. The test silently requires SQL-expression semantics, which the spec states only for `backfill_data.value`.

#### Spec's backfill_data example uses an unquoted value that the spec's own rules make a column reference
- **Severity:** low
- **Spec:** `checkpoint_2.md` — the backfill_data format example shows `"value": "active"`, the constraints say "`value` can be a constant or SQL expression", and Example 1 uses `"value": "'active'"`
- **Test:** `tests/test_checkpoint_2.py::test_backfill_data` uses `"'active'"`. `test_backfill_with_numeric_constant` uses the JSON number `42`.
- **Inconsistency:** If `value` is a SQL expression, the bare string `active` refers to a non-existent column and the update errors. The format example and Example 1 therefore disagree on how string constants are written. The tests follow the quoted form, which leaves the spec's first example misleading.

### checkpoint_3

No inconsistencies found.

### checkpoint_4

#### Seed stores `operations` as a JSON object, but the spec says a JSON array
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "`operations TEXT NOT NULL  -- JSON array of operations for rollback`" and "The `operations` field stores a JSON array of all operations in the migration". The spec never says where `rollback_operations` are persisted.
- **Test:** `tests/test_checkpoint_4.py::test_explicit_rollback` (core) uses seed `tests/assets/seeds/checkpoint_4_explicit_rollback.db`, whose version-2 row stores `{"operations": [...], "rollback_operations": [{"type": "drop_column", ...}]}`. The test expects a `drop_column` rollback event.
- **Inconsistency:** A faithful implementation reads `operations` as an array and stores `rollback_operations` somewhere of its own choosing, such as another column. It then misreads this seed. It either iterates dict keys or finds no explicit rollback and errors on `transform_data`. The test passes only if the implementation happens to use the seed's undocumented `{"operations", "rollback_operations"}` object format.

#### Rollback seeds require undocumented `original_definition` formats for index, FK, and check constraints
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — gives a storage format only for `drop_column` (`"original_definition": {"name": ..., "type": ..., ...}`). For the other drop operations it says only "Requires storing the original index definition / foreign key definition / constraint expression".
- **Test:** `tests/test_checkpoint_4.py::test_rollback_drop_index`, `test_rollback_drop_foreign_key`, `test_rollback_drop_check_constraint` use pre-built seeds:
  - `checkpoint_4_rollback_drop_index.db` stores `{"type": "drop_index", "name": ..., "table": "users", "original_definition": {"name", "table", "columns", "unique"}}`
  - `checkpoint_4_rollback_drop_fk.db` stores `"original_definition": "CONSTRAINT \"fk_posts_user_id\" FOREIGN KEY (\"user_id\") REFERENCES \"users\"(\"id\")"`, a raw SQL string
  - `checkpoint_4_rollback_drop_check.db` stores `"original_definition": "CONSTRAINT \"chk_users_age\" CHECK (age >= 0 AND age <= 150)"`, a raw SQL string
- **Inconsistency:** An implementation that picks its own key or structure for these definitions cannot rebuild the dropped object from these seeds. The formats are also mixed, with dicts for some operations and SQL fragments for others. The tests pass only for an implementation that reproduces the seeds' exact undocumented formats, or one that falls back to searching earlier migrations' stored operations.

#### drop_index rollback event must include `table`, a field the operation does not have
- **Severity:** medium
- **Spec:** `checkpoint_3.md` defines drop_index as `{"type": "drop_index", "name": "idx_users_email"}` with no `table` field. `checkpoint_4.md` shows no rollback event for drop_index.
- **Test:** `tests/test_checkpoint_4.py::test_rollback_drop_index` — expects `{"event": "operation_rolled_back", "type": "drop_index", "name": "idx_users_email", "table": "users", "version": 2}` with exact list equality
- **Inconsistency:** The `table` key is unspecified for this event, and the operation does not carry a table. The test passes only because the seed injects `"table": "users"` into the stored operation. An implementation that emits the operation's own fields (`name` only) fails.

#### Spec's generic Output example contradicts its explicit-rollback rule
- **Severity:** medium
- **Spec:** `checkpoint_4.md` Output section — for version 5, which has `rollback_operations: [drop_column full_name]`, it shows `{"event": "operation_rolled_back", "type": "transform_data", ...}` followed by `{"event": "operation_rolled_back", "type": "add_column", ...}`. The same spec says "If `rollback_operations` are provided, use them instead of automatic rollback", says transform_data "Cannot be automatically rolled back", and Example 4 shows only a `drop_column` event.
- **Test:** `tests/test_checkpoint_4.py::test_explicit_rollback` — expects only the `drop_column` event, matching Example 4
- **Inconsistency:** The spec's own Output example is wrong under its rules. The test follows Example 4, so an implementer who modelled the Output section fails.

#### Legacy `_migrations` tables in earlier seeds lack the `operations` column the new schema requires
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`CREATE TABLE IF NOT EXISTS _migrations (... operations TEXT NOT NULL ...)`" and "Store operation metadata in `_migrations.operations`". Nothing says how to upgrade an existing tracking table.
- **Test:** checkpoint 1–3 regression tests such as `tests/test_checkpoint_1.py::test_add_column`, `tests/test_checkpoint_2.py::test_migrate_column_data`, and `tests/test_checkpoint_3.py::test_add_foreign_key` use seeds (`add_column.db`, `checkpoint_2_users.db`, `checkpoint_3_*.db`) whose `_migrations` has only `version, description, applied_at`. They require `returncode == 0`.
- **Inconsistency:** Following the spec, `CREATE TABLE IF NOT EXISTS` is a no-op on these seeds, and the subsequent `INSERT ... operations` fails with "no such column". The regression tests therefore require an unstated schema upgrade, such as `ALTER TABLE _migrations ADD COLUMN operations`.

#### `final_version` is 0 when nothing remains, which is unstated
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "The highest remaining version indicates the current database state". No example covers rolling back the only migration.
- **Test:** `tests/test_checkpoint_4.py::test_rollback_only_one_migration` — expects `{"event": "rollback_finished", "versions_rolled_back": [1], "final_version": 0}`
- **Inconsistency:** With no remaining versions, `null` is an equally plausible encoding. The test requires `0`.

#### Spec requires rollbacks to be idempotent but also lists dropping a missing table as an error
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "Rollback operations must be idempotent (safe to run multiple times)" versus "Exit with code 1 ... if ... Rollback operation fails (e.g., table doesn't exist when trying to drop it)" and "Error: rollback failed: table 'users' does not exist"
- **Test:** None directly. `test_rollback_transactional_on_failure` and `test_rollback_fails_with_dependent_index` follow the strict fail-on-error reading.
- **Inconsistency:** An idempotent rollback would treat a missing table as a no-op, while the error list requires failure. The spec contradicts itself, and the tests lean toward the strict reading.

### checkpoint_5

#### `migrate` with `--migrations-dir` auto-applies dependencies, which is never specified
- **Severity:** high
- **Spec:** `checkpoint_5.md` — documents `--migrations-dir` only for `validate` and `migrate-all`. It says "Support both single migration and batch migration modes" and "Dependency validation must occur before migration application", but it never says `migrate` accepts `--migrations-dir`, emits a `dependency_check` event, or applies missing dependencies.
- **Test:** `tests/test_checkpoint_5.py::test_simple_dependency` (core) runs `migrate migration_v3.json app.db --migrations-dir dir/` on an empty DB and asserts:
  - a `dependency_check` event equal to `{"event": "dependency_check", "version": 3, "depends_on": [1, 2], "status": "ok"}`
  - `operation_applied` events for versions 1, 2, and 3, in that order

  `test_migrate_transitive_dependencies` and `test_migrate_skips_already_applied_dependencies` also require transitive auto-apply and `migration_started` events from `migrate`.
- **Inconsistency:** A faithful implementation of `migrate` would either reject the unknown option or validate the dependencies and fail because versions 1 and 2 are unapplied. The core test instead requires the command to resolve, apply, and report the dependency chain. None of that behavior or event format appears in the spec for `migrate`.

#### Topological order pinned where the spec says either order is valid
- **Severity:** medium
- **Spec:** `checkpoint_5.md` Example 4 — "Valid application order: [1, 2, 3, 4, 5] or [1, 3, 2, 4, 5] (2 and 3 can be in any order)"
- **Test:** `tests/test_checkpoint_5.py::test_complex_dependency` — the exact event list requires `{"event": "dependency_resolved", "order": [1, 2, 3, 4, 5]}` and applies 2 before 3. `test_parallel_dependencies` similarly requires `[1, 2, 3, 4]` even though versions 2 and 3 both depend only on 1. In that test, `migration_v2.json` holds version 3, so a filename-ordered Kahn queue yields `[1, 3, 2, 4]`.
- **Inconsistency:** The spec explicitly allows either order for independent nodes, but the tests accept only ascending-version tie-breaking. A valid topological sort that breaks ties by discovery or file order fails.

#### Cycle example violates the spec's own "no future dependency" rule, and the test encodes cycle-first checking
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Dependency order: Dependencies must have lower version numbers (cannot depend on future migrations)" and "Error: migration version 5 cannot depend on future version 6". Yet Example 2 has version 1 with `"depends_on": [3]`, outputs `{"event": "dependency_check", "version": 1, "depends_on": [3], "status": "ok"}`, and then reports `circular_dependency_detected`.
- **Test:** `tests/test_checkpoint_5.py::test_circular_dependency` — uses the same 1→3→2→1 graph and requires a `circular_dependency_detected` event with `status == "error"` and a 4-element cycle
- **Inconsistency:** Every cycle must contain a forward dependency. An implementation that enforces rule 4 first therefore reports "cannot depend on future version" and never emits the cycle event, so it fails. The example's `"status": "ok"` dependency check also contradicts rule 4.

#### `validation_started.migration_file` must be the basename, which is unstated
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — `{"event": "validation_started", "migration_file": "migration_v5.json"}`, shown only for a command invoked with the bare filename `validate migration_v5.json`
- **Test:** `tests/test_checkpoint_5.py::test_validate_command` (core) passes a full tmp path and expects `"migration_file": "migration_v5.json"`. The test comment says "solution outputs basename, not full path".
- **Inconsistency:** The spec example cannot distinguish echoing the argument from taking the basename. Meanwhile `scan_started.directory` must be echoed exactly as given (`str(migrations_dir) + "/"`). Echoing the file argument the same way is a natural reading, and it fails this core test.

#### Discovery event order is asserted exactly but never specified
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "Scan all JSON files in the directory". The spec never states an ordering for `migration_discovered` events.
- **Test:** `tests/test_checkpoint_5.py::test_migrate_all` (core) and `test_complex_dependency` require the exact sequence `migration_v1.json`, `migration_v2.json`, `migration_v3.json`, and so on. `test_parallel_dependencies` explicitly says "Discovery events can be in any filesystem order".
- **Inconsistency:** The tests treat discovery order inconsistently. Two of them require sorted-by-filename output, which the spec never requires. An implementation using raw `os.listdir` order can fail the core test.

#### migrate-all Output example is internally inconsistent
- **Severity:** low
- **Spec:** `checkpoint_5.md` Migrate-All Output — `"migrations_found": 5`, only two `migration_discovered` lines, order `[1, 2, 3, 4, 5]`, versions 1 and 2 applied, then `{"event": "batch_complete", "migrations_applied": 2, "migrations_skipped": 3, "final_version": 2}`
- **Test:** `tests/test_checkpoint_5.py::test_migrate_all_skips_applied` — expects `final_version == 2` after applying v2 and skipping the already-applied v1
- **Inconsistency:** Versions 1 and 2 are applied while 3–5 are "skipped", even though skipping is defined as "Skip already-applied migrations". If 3–5 were already applied, `final_version` should be 5, not 2. The example cannot be produced by the stated rules. The test avoids the ambiguity by using a case where skipped versions are lower.

---

## datagate

### checkpoint_1

#### `file://` source URL expected as 400 "invalid URL" rather than 404 "unreachable"
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "`source` | yes | URL of the remote CSV file"; errors table: "Invalid URL | 400", "Source unreachable or remote HTTP error | 404".
- **Test:** `tests/test_checkpoint_1.py::TestError::test_convert_bad_url[bad-scheme]` — `file:///tmp/nope.csv` must return 400.
- **Inconsistency:** `file:///tmp/nope.csv` is a syntactically valid URL, and the spec never restricts schemes to http/https. An implementation could treat it as an unreachable source (404). The test encodes the reading that non-http schemes count as "invalid".

#### Error-path tests marked `functionality` instead of `error`
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Missing `source` | 400"; "Source unreachable or remote HTTP error | 404".
- **Test:** `tests/test_checkpoint_1.py::TestError::test_empty_source_parameter` (asserts 400) and `::TestError::test_upstream_403_to_404` (asserts 404) are both `@pytest.mark.functionality`.
- **Inconsistency:** Both tests assert error envelopes and sit in `TestError`, but they carry the `functionality` marker, so they are grouped as FUNCTIONALITY rather than ERROR.

#### Entrypoint placeholder name differs from config key
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "`%%%ENTRYPOINT:entry_command%%% start --port <port> --address <address>`".
- **Test:** `config.yaml` — `entry_file: datagate`.
- **Inconsistency:** The placeholder names `entry_command`, but the config defines `entry_file`. If the placeholder resolver only knows `entry_file`, the rendered spec shows the raw placeholder instead of the command name.

### checkpoint_2

#### `rowid` counts the header line, but the spec calls it "1-based"
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`_shape=objects`: `rows` is objects and includes `rowid` (1-based source-file row number)."
- **Test:** `tests/test_checkpoint_2.py::TestCore::test_shape_objects_includes_rowid` asserts `first["rowid"] == 2`. `::TestFunctionality::test_rowid_sequential_all_rows` asserts `[2, 3, 4, 5, 6]`, while its docstring says "sequential 1-based rowid values". `tests/test_checkpoint_4.py::TestCore::test_spreadsheet_query_controls` also expects `rowid: 2` for the first data row.
- **Inconsistency:** "1-based row number" reads naturally as "the first data row is 1". The tests require counting the header as row 1, so the first data row is 2. A spec-faithful implementation that numbers data rows 1..N fails every rowid assertion.

### checkpoint_3

#### Representation of empty cells is never specified, yet `__exact=""` must match them
- **Severity:** low
- **Spec:** `checkpoint_1.md` — type handling covers only strings, integers/decimals, and time-like values. `checkpoint_3.md` — "`exact`: case-sensitive string equality." Neither spec says how empty cells are stored.
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_exact_empty_value_matches_empty_cells` — `note__exact=""` must match the two rows with empty `note` cells (`total == 2`).
- **Inconsistency:** An implementation that stores empty cells as `null` (a reasonable type-inference choice) would compare `""` against `None` and match nothing. The test assumes empty cells stay as the empty string, which no spec text states.

### checkpoint_4

#### Invalid `charset` must be silently ignored for spreadsheets
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Unsupported or malformed `charset` | 400". `checkpoint_4.md` — "`charset` applies only to text CSV sources."
- **Test:** `tests/test_checkpoint_4.py::TestCore::test_convert_spreadsheet_invalid_charset_ignored` and `::test_upload_spreadsheet_invalid_charset_ignored` send `charset=bad-charset-name` with xls/xlsx and require HTTP 200 plus the parsed rows.
- **Inconsistency:** CP1 makes a malformed `charset` a 400 at the request level. CP4 says only that charset "applies only to" CSV. An implementation that validates the parameter before detecting the format (keeping the CP1 rule) returns 400. The tests encode the reading that validation is skipped for spreadsheets.

#### `/upload` must accept a `charset` query parameter
- **Severity:** low
- **Spec:** `checkpoint_1.md` defines `charset` only as a `/convert` query parameter. `checkpoint_4.md` — "`charset` applies only to text CSV sources." The `/upload` section lists only multipart fields `file`/`attachment`.
- **Test:** `tests/test_checkpoint_4.py::TestCore::test_upload_csv_charset_honored` and `::TestFunctionality::test_export_charset_upload` POST `/upload?charset=iso-8859-1` and expect `café`.
- **Inconsistency:** The spec never says `/upload` takes `charset` or how to pass it (query vs form field). Implementations with working auto-detection still pass, so the impact is small.

### checkpoint_5

#### Value-bearing `force` must be rejected, though the spec's wording is ambiguous
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`force` is a presence flag. If present once, it forces re-ingestion and replaces the cached dataset. Any additional `force` value is `HTTP 400`."
- **Test:** `tests/test_checkpoint_5.py::TestFunctionality::test_force_variants_trigger_refresh` (`force=true|1|yes|on`) and `::test_arbitrary_force_triggers_refresh` (`force=ignored`) require 400.
- **Inconsistency:** "Any additional `force` value" can mean a repeated `force` parameter, which is the reading implied by "If present once". It can also mean a `force` that carries a value. The tests require the second reading, so a single `force=true` gets 400 even though `force` is present once. The test names ("trigger_refresh") also say the opposite of what the tests assert.

#### Spec says the cache "can" skip re-download, but the tests require it
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "With caching enabled, repeated `/convert` requests for the same source URL can return the cached dataset id without re-downloading."
- **Test:** `tests/test_checkpoint_5.py::TestCore::test_cache_reuses_without_refetch` asserts `hit_count(path) == 1` after the second convert. `::test_cached_serves_when_source_down` requires 200 after the route is removed.
- **Inconsistency:** "can" is permissive, but the tests make serving from cache without a network fetch mandatory. A revalidating cache (for example, a HEAD or conditional GET) would fail.

#### Marker mislabels on cache tests
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "When disabled, every `/convert` request re-downloads/parses and replaces stored data."
- **Test:** `tests/test_checkpoint_5.py::TestCore::test_cache_disabled_refetches` is marked `error` although it tests core disabled-cache behavior. `::test_false_spellings_disable_cache` carries both `error` and `functionality`.
- **Inconsistency:** These tests verify normal configuration behavior, and the doubled markers make the group assignment ambiguous.

### checkpoint_6

#### Empty `ORIGIN_ALLOWLIST` treated as "no allowlist"
- **Severity:** low
- **Spec:** `checkpoint_6.md` — "`ORIGIN_ALLOWLIST` | list of domain suffixes | unset"; "No allowlist means all requests pass."
- **Test:** `tests/test_checkpoint_6.py::TestFunctionality::test_empty_allowlist_disables` and `::test_inactive_allowlist_ignores_present_referer` (with `ORIGIN_ALLOWLIST=""`) require that no 403 is returned.
- **Inconsistency:** The spec distinguishes only "unset" from "configured". An empty value could reasonably be read as a configured, empty allowlist that rejects everything, or as invalid config. The tests require it to behave like unset.

### checkpoint_7

#### Re-ingestion without `enrich=yes` must drop existing enrichment
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "Requests without re-ingestion do not change stored enrichment state." "Re-ingestion recomputes metadata from current source bytes." "Enrichment failures ... must not downgrade to non-enriched storage."
- **Test:** `tests/test_checkpoint_7.py::TestCore::test_force_removes_metadata` (bare `force` after an enriched ingest must remove `dataset_summary`/`column_details`). `::test_enrich_cache_disabled` (with the cache disabled, a plain convert after an enriched one must remove metadata).
- **Inconsistency:** The spec covers requests without re-ingestion, and says re-ingestion "recomputes metadata". That suggests an enriched dataset stays enriched and its metadata is refreshed. It never says that a re-ingestion without `enrich=yes` downgrades the dataset. The tests encode the downgrade reading.

#### Duplicate `enrich` parameters must silently disable enrichment
- **Severity:** low
- **Spec:** `checkpoint_7.md` — "Only exact `enrich=yes` enables enrichment. All other states keep enrichment off."
- **Test:** `tests/test_checkpoint_7.py::TestFunctionality::test_duplicate_enrich_params_do_not_enable_metadata` — `enrich=no&enrich=yes` and `enrich=yes&enrich=no` must return 200 with no metadata.
- **Inconsistency:** The spec doesn't address repeated `enrich`. Many frameworks take the last value, which makes `no-then-yes` enrich. Elsewhere the spec makes repeated parameters a 400 (`_size` etc. in CP2, `force` in CP5). The tests require a third behavior, a 200 response with enrichment off.

---

## dynamic_buffer

### checkpoint_1

#### JS harness requires `new` + `.process(path)`, but the spec's usage calls the preprocessor directly
- **Severity:** high
- **Spec:** `checkpoint_1.md` — "You must support the usage pattern described in the prompt ... `var preprocessor = require("./dyna").DynamicPreprocessor({ buffer: 1024 }); for (const row of preprocessor("/path/to/my/data"))`" and "You may implement `DynamicPreprocessor` as a **function** ... Calling it with a path returns an **iterable** of row objects." The constructor key is `cache_dir`.
- **Test:** `tests/assets/run.js` (used by every `lang="javascript"` case in `tests/test_checkpoint_1.py`, e.g. `test_filter_by_boolean[javascript]`) — `const preprocessor = new DynamicPreprocessor({ buffer: args.buffer, cacheDir: args.cache_dir }); for (const row of preprocessor.process(args.data_file))`
- **Inconsistency:** The harness only works if the returned object has a `.process(path)` method. A spec-faithful implementation that follows the mandated call shape `preprocessor(path)` (a function or callable) fails with `preprocessor.process is not a function`. The spec names `.process` only as an optional alternative ("OR a method like process(path)"), never as required. The harness also passes `cacheDir` rather than the spec's `cache_dir`. That mismatch is masked today only because no test passes `--cache_dir`.

#### Numeric filter threshold placement is unstated; tests encode one choice per case
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — filters are "Comparisons (`==`, `!=`, `<`, `<=`, `>`, `>=`) of a column to a **constant**". The spec gives no rule for choosing the constant when the sample leaves a gap.
- **Test:** `tests/test_checkpoint_1.py::test_filter_numeric_greater_than`. The sample keeps ages 30 and 25 and drops 19 and 20. Expected output keeps age 21 (`{"id": "103", "name": "Wei"}`) and age 22. `tests/test_checkpoint_1.py::test_filter_numeric_less_than`. The sample keeps scores 72, 65 and 78 and drops 85 and 90. Expected output keeps score 79 (`{"id": "12", "name": "Xander"}`).
- **Inconsistency:** Any threshold in the gap fits each sample. A midpoint threshold (`age > 22.5`, `score < 81.5`) or a tightest-on-kept threshold (`age >= 25`, `score <= 78`) is equally valid but drops ids 103/100 or 12. The tests assume the boundary sits right at the dropped class (`age > 20`, `score < 85`). The spec never states that rule. (The same cases are reused in `test_checkpoint_3.py`.)

#### "Combining two columns" contradicts the single-input-column constraint
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Any column in the output either: Is identical to an input column, or Is a simple function of a **single** input column, or Is a constant". Further down, the same section lists "Combining two columns" under string transforms.
- **Test:** `tests/test_checkpoint_1.py::test_combine_columns` — expects `full_name` = `first + " " + last` (e.g. `"Dave Wilson"`).
- **Inconsistency:** The test requires a two-input-column output, which the spec's own constraint list rules out. The tested behavior is only supported by a one-word bullet that conflicts with the rule above it.

#### JS module output path stated two different ways
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "`--output/<module_name>.js` (JavaScript)" in the Deliverable section, but "`<output_dir>/<module_name>/...`" under "Generated module API (JavaScript)". `checkpoint_3.md` repeats `<output_dir>/<module_name>.js`.
- **Test:** `tests/assets/run.js` — `require("./dynamic_js_buffer")`
- **Inconsistency:** `require` resolves either layout, so no test fails. The spec still contradicts itself on where the module must live.

### checkpoint_2

#### STATE_TOGGLE_LABEL expected values violate the spec's state-machine model
- **Severity:** high
- **Spec:** `checkpoint_2.md` — "The next label `state[i]` is a deterministic function of: the current row's values, and the previous label `state[i-1]`."
- **Test:** `tests/test_checkpoint_2.py::test_state_toggle_label`. The sample has toggle `false,true,false,true,false` and states `A,B,B,A,A`, so the sample fixes f(toggle=true, prev=A) = B. Test rows 105 and 106 both have `toggle: "true"`. The expected states are `105 -> "A"`, `106 -> "A"`, `107 -> "A"`.
- **Inconsistency:** Under the spec's model, row 106 has toggle=true and previous label A, so it must become B (then 107 stays B). The expected A requires rising-edge detection on the previous row's `toggle` value, which is neither a current-row value nor the previous label. The test's own docstring ("toggles A/B on toggle=true") also describes the B, B result. Checkpoint 3 uses the identical sample and expects B, B (see checkpoint_3).

#### Example 4 output contradicts its stated rule
- **Severity:** medium
- **Spec:** `checkpoint_2.md` Example 4 — the rule says "if the **next row** has `status == "duplicate"`, drop the current row as well". Rows 2 and 4 are each followed by a duplicate, yet the output keeps `{"i": 2, ...}` and `{"i": 4, ...}`. The text itself hedges: "Row `2` is kept because row `3` is duplicate? (Depending on how the sample is constructed.)"
- **Test:** none directly. The `NEIGHBOR_FILTER_*` tests use different samples.
- **Inconsistency:** The example's output does not follow the example's own rule. Applying the stated rule would drop rows 2 and 4, leaving only row 1.

#### Combined filter: active-flag hypothesis chosen over equally consistent numeric thresholds
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "Drop/keep decisions use the same simple predicates as Part 1". No preference among hypotheses that fit the sample is given.
- **Test:** `tests/test_checkpoint_2.py::test_combined_filter_cumsum`. The sample keeps amounts 100, 150 and 50 (`active=true`) and drops 200 and 300 (`active=false`), so `amount < 200` fits equally well. Expected output drops row `103` (`active: "false", amount: "100"`).
- **Inconsistency:** An inferrer that picks the numeric predicate would keep row 103 and fail. The test assumes the boolean-column predicate is preferred, which the spec does not state.

### checkpoint_3

#### Same STATE_TOGGLE_LABEL sample, opposite expectations from checkpoint_2
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "All stateful logic from Part 2 must behave identically to Python/JS targets." Also: "You must not regress any Part 2 behavior".
- **Test:** `tests/test_checkpoint_3.py::test_state_toggle_label` (cpp/rust) expects `106 -> "B"`, `107 -> "B"`. `tests/test_checkpoint_2.py::test_state_toggle_label` (python/javascript, run as regression at checkpoints 3 and 4) expects `106 -> "A"`, `107 -> "A"`. The input, output and test_data are byte-identical.
- **Inconsistency:** One inference rule cannot satisfy both tests while also behaving identically across languages, as the spec requires. The checkpoint_3 expectation (B, B) matches the spec's `f(current row, previous label)` model. The checkpoint_2 expectation does not.

#### CACHE_RESUME_STATE_MACHINE uses every-true semantics, which conflicts with checkpoint_2's rising-edge toggle
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — allows both "If column X meets predicate P, move to state S_k" and "If a boolean condition flips from false to true, start a new segment_id".
- **Test:** `tests/test_checkpoint_3.py::test_cache_resume_state_machine`. Rows 33 and 34 both have `trigger: "true"`, and the expected segments are `33 -> "12"`, `34 -> "13"`, so every true row increments. `tests/test_checkpoint_2.py::test_state_toggle_label` treats consecutive trues as a single event (rising edge).
- **Inconsistency:** The samples never show two consecutive trues, so the spec allows either reading. The tests pick opposite readings in different cases. An implementation that consistently applies one reading fails one of the two tests.

#### JS usage restated as `new` + direct call; harness still requires `.process`
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "`const pre = new DynamicPreprocessor({ buffer: 1024, cache_dir: "..." }); for (const row of pre("path/to/data")) { ... }`"
- **Test:** `tests/assets/run.js` (checkpoint_1/2 JS regressions and checkpoint_4 `[javascript]` cases) — `new DynamicPreprocessor({ buffer, cacheDir })` then `preprocessor.process(args.data_file)`.
- **Inconsistency:** The checkpoint_3 spec now prescribes calling the constructed instance directly with a path. The harness never does that. It requires a `.process` method that the spec never mandates.

#### Threshold band boundaries placed by an unstated rule
- **Severity:** medium
- **Spec:** `checkpoint_2.md` / `checkpoint_3.md` — state transitions use "Column vs constant comparisons". No rule is given for choosing the constants.
- **Test:** `tests/test_checkpoint_3.py::test_state_threshold_bands`. The sample has low = {20, 25}, mid = {50, 65} and high = {80}. Expected output maps `30 -> "mid"` and `70 -> "high"`.
- **Inconsistency:** The sample leaves gaps (25, 50) and (65, 80). Midpoint thresholds (37.5, 72.5) give `30 -> low` and `70 -> mid`. Thresholds at the upper class's minimum give the same low/mid result. The test requires thresholds at the lower class's maximum (`> 25`, `> 65`). That placement also differs from `test_filter_numeric_less_than`, where the boundary sits at the upper class's minimum (`< 85`).

### checkpoint_4

#### Spec median examples contradict the spec's lower-middle median definition
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "For an even number: the **lower middle** (i.e., element at index `floor((k-1)/2)`)". Example 2 gives `u1,20,15` and `u2,15,10` (the averages of two values) and says "median(10,20) = 15". Example 1 gives `med3` values `55`, and `30` for rows 4–5, where the stated lookahead window `[i, i+1, i+2]` yields 30, 30, 30, 20, 40. The example even says "sample uses `55`? (you'd design consistent sample; this is just a sketch)".
- **Test:** `tests/test_checkpoint_4.py::test_grouped_trailing_median` expects `{"user_id": "u1", "score": "60", "median3": "30"}` and `{"user_id": "u2", "score": "40", "median3": "10"}` (lower middle). `test_centered_median_3` uses a sample with the same values as Example 1 but expects `10, 30, 30, 30, 20` (centered ±1).
- **Inconsistency:** The tests follow the normative lower-middle rule. The worked examples use the average of two middle values (Example 2) or numbers no window produces (Example 1). An implementer who trusts the examples would compute 15 instead of 10, or 45 instead of 30.

#### Example 4 segment average needs unbounded lookahead, beyond the R ≤ 8 limit
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "Total lookahead per row ... is bounded by `R ≤ 8`. There is no unbounded multi-row lookahead." Yet Example 4 sets `seg_avg` for row `t=1` to 15, the average of the whole segment (10, 20). That requires seeing every future row of the segment.
- **Test:** `tests/test_checkpoint_4.py::test_segment_bounded_window` uses a running `seg_sum` (`10, 30, 30, 70, ...`), not a whole-segment aggregate.
- **Inconsistency:** The example models whole-segment aggregation, which the lookahead bound forbids. The test asserts a prefix sum instead, so the example misleads implementers about which aggregation is expected.

#### Partition-wide rank and per-group centered windows imply lookahead to end of group
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "Total lookahead per row ... is bounded by `R ≤ 8`". The same spec also allows "rank rows by descending `score` within each `(user_id, day)` partition" and says partitions are processed with rows "in the order they appear in the input" (contiguity not promised).
- **Test:** `tests/test_checkpoint_4.py::test_rank_within_partition` expects the first u1 row (`score 20`) to get `day_rank: "4"`, which needs the three later rows. `test_grouped_centered_avg` expects u1's third row to be `250`, which requires knowing no further u1 row exists.
- **Inconsistency:** These results require knowing a partition is complete. Unless groups are contiguous, that means reading to EOF, which the spec's global lookahead bound and streaming rules do not provide for. The tests pass only because the test data happens to keep groups contiguous and small. The spec never states that groups are contiguous.

#### Core test docstring mislabels a centered window as trailing
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "Centered / Symmetric Windows ... Median over current row + one neighbor on each side."
- **Test:** `tests/test_checkpoint_4.py::test_centered_median_3` — docstring "Core: Trailing median over 3 rows". The data (`10, 30, 30, 30, 20` for `10, 100, 30, 20, 40`) only fits a centered ±1 window.
- **Inconsistency:** The docstring is cosmetic, but it misdescribes the asserted behavior. A trailing-3 lower median would give `10, 10, 30, 30, 30`.

---

## dynamic_config_service_api

### checkpoint_1

#### inherits_active test encodes a deep-merge reading of "omitted fields"
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`inherits_active` is optional and determines whether, when saving, we should inherit any omitted fields from the active version."
- **Test:** `tests/test_checkpoint_1.py::TestCore::test_06_create_billing_v2_override_pool` posts `config: {"db":{"pool":8}}` plus `includes` with `inherits_active: true`; `test_09_resolve_billing_active_after_second` and `test_12_resolve_inactive_version_dry_run` then expect v2 to resolve to `{"db":{"host":"prod.db","pool":8},"feature_flags":["a","b"]}`.
- **Inconsistency:** The request supplies both `config` and `includes`, so no body field is omitted. If "fields" means body fields, v2 stores `{"db":{"pool":8}}` and resolves without `feature_flags`. The test only passes if the implementation deep-merges the active version's `config` keys into the new `config`, and the spec never says that.

#### Activating a nonexistent version: spec gives both 404 and 409
- **Severity:** medium
- **Spec:** `checkpoint_1.md` (Activate) — "`404 not_found` if missing; `409 conflict` if trying to activate a version that doesn't exist for that pair."
- **Test:** `tests/test_checkpoint_1.py::TestFunctionality::test_06_activate_specific_version_conflict` expects `409` with `code == "conflict"` for `array_base/999:activate`.
- **Inconsistency:** The spec sentence contradicts itself, because "missing" and "a version that doesn't exist for that pair" describe the same case. The test locks in 409. An implementer could reasonably return 404 `not_found` (the GET-version endpoint does this for the same input in `test_04_get_specific_version_not_found`).

#### Canonical JSON test requires compact separators
- **Severity:** medium
- **Spec:** `checkpoint_1.md` (Normalization) — keys sorted, numbers normalized, "No trailing spaces; a single `\n` at end of body." The examples are pretty-printed with spaces after `:` and `,`.
- **Test:** `tests/test_checkpoint_1.py::TestFunctionality::test_18_canonical_json_response` asserts `response.text == json.dumps(..., sort_keys=True, separators=(",", ":")) + "\n"`.
- **Inconsistency:** The spec never says there must be no whitespace between tokens, and its own examples include it. A sorted-key body with `", "`/`": "` separators meets every stated rule but fails the byte comparison.

#### Includes that point at configs that don't exist yet are accepted at create time
- **Severity:** low
- **Spec:** `checkpoint_1.md` (Create) — "Validation failures → `400 invalid_input` or `422 unprocessable` (e.g., bad JSON types, invalid include reference)."
- **Test:** `tests/test_checkpoint_1.py::TestError::test_03_setup_cycle_create_a` (A includes the not-yet-created B) and `test_14_resolve_missing_include_reference` (includes `ghost_ref`) both expect `201`.
- **Inconsistency:** An implementation that treats a reference to a nonexistent config as an "invalid include reference" would reject these creates. The tests require that only the reference's shape is checked at create time and that existence is checked at resolve time.

### checkpoint_2

#### Core tests depend on state set up by functionality-marked tests
- **Severity:** medium
- **Spec:** n/a (test structure)
- **Test:** `tests/test_checkpoint_2.py::TestCore::test_11_resolve_billing_validated` and `test_12_validate_only_ok` (core, unmarked) expect `version_used: 2`, `resolved_config: {"db":{"host":"prod.db.new","pool":12,"timeout":30}}`, and `validated_against: {"name":"cfg","version":2}`.
- **Inconsistency:** These values exist only if the `@pytest.mark.functionality` tests `test_05` (schema cfg v2), `test_08` (rebind to v2), and `test_10` (billing v2) have already succeeded. A solution that fails any of those optional tests also fails the core tests, so the CORE/FUNCTIONALITY split is wrong.

#### `required` failure path pinned to the parent object
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Validation errors must include the **first failing path** (JSON Pointer)"; the only example is a `type` failure at `/db/pool`.
- **Test:** `tests/test_checkpoint_2.py::TestError::test_13_validation_failed_required` expects `details.path == "/db"` and `rule == "required"` when `db.host` is missing.
- **Inconsistency:** The spec doesn't say whether a missing required property is reported at the containing object (`/db`) or at the missing member (`/db/host`). Both are reasonable JSON Pointers, and the test accepts only the first.

#### `validated_against` must be absent when no schema applies
- **Severity:** low
- **Spec:** `checkpoint_2.md` (Resolve) — "if an effective schema exists ... validate ... Response body adds: `\"validated_against\": {...}`"
- **Test:** `tests/test_checkpoint_1.py::TestCore::test_05_resolve_billing_active` (run as a regression in checkpoint_2) compares the whole resolve body with `==`, so no `validated_against` key is allowed.
- **Inconsistency:** An implementation that always emits `validated_against: null` when no schema is bound fails the checkpoint_1 regression tests. The spec only implies that the field appears conditionally.

#### Validation-failure example cannot happen
- **Severity:** low
- **Spec:** `checkpoint_2.md` Example 3 — "If `pool` were `\"8\"` (string): `POST /v1/configs/billing:validate` → `422 validation_failed`".
- **Test:** n/a (`tests/test_checkpoint_2.py::TestError::test_12_create_billing_v2_invalid_pool_string` shows the create itself is rejected).
- **Inconsistency:** With `cfg` bound, the spec already rejects a stored `pool: "8"` at create time, so `:validate` could never see that version. The example contradicts the spec's own create-time validation rule.

### checkpoint_3

#### No way to make the first proposal, so the core workflow is skipped and `test_11` fails
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "`base_version` must equal the current active version at submission; mismatch returns `409 stale_base`"; "every newly created config version ... inactive until merged"; "No endpoint may activate a version immediately." There is no rule for a `(name, scope)` that has no active version.
- **Test:** In `tests/test_checkpoint_3.py`, `_make_request` replaces `base_version: 0` with the value from `:active`, and calls `pytest.skip(...)` when `:active` is not 200. As a result `TestCore::test_03`, `test_04`, `test_05`, `test_08`, `test_09`, and `test_10` skip, and so do nearly all functionality and error tests (e.g. `TestError::test_04`–`test_10`, `test_15`, `test_16`, `test_20`–`test_29`). Then `TestCore::test_11_resolve_billing_after_activation` (not guarded by a skip) expects `200` with `version_used: 1` and the merged config.
- **Inconsistency:** Under the spec, versions are only ever drafts, and a draft can only be activated through a proposal anchored to an existing active version. So no identity can ever get its first active version. `billing` is never activated, `:resolve` returns `404 not_found`, and core `test_11` fails for any spec-faithful solution, while most of the checkpoint silently skips.

#### `:activate` route changed without saying so
- **Severity:** low
- **Spec:** `checkpoint_1.md` defines `POST /v1/configs/{name}/{version}:activate`; `checkpoint_3.md` says "`POST /v1/configs/{name}/versions/{version}:activate` now requires a body", and its example ends with `POST /v1/configs/billing/7:resolve` (checkpoint 1 resolve is `/v1/configs/{name}:resolve`).
- **Test:** `tests/test_checkpoint_3.py::TestCore::test_10_activate_billing_with_proposal` and `TestError::test_03_activate_without_proposal` use `/versions/1:activate`.
- **Inconsistency:** Checkpoint 3 quietly moves the activate route to `/versions/{version}:activate` and shows a resolve route that never existed. An implementer can't tell whether the old route is replaced or kept (see the checkpoint_4 regression finding that uses the old route).

#### Error codes for title, description, label, and actor limits are not specified
- **Severity:** medium
- **Spec:** `checkpoint_3.md` (Constraints) — "`title` ≤ 200 UTF-8 bytes; `description` ≤ 8 KiB", "`labels` ≤ 32 items; each label ≤ 32 bytes and must match `[a-z0-9._-]+`", "Actor strings ≤ 128 bytes." No status or code is given. The only new 422 code listed for request problems is `policy_violation`.
- **Test:** `tests/test_checkpoint_3.py::TestError::test_15_invalid_label_format`, `test_25_title_too_long`, `test_26_description_too_long`, `test_27_label_too_long`, `test_28_too_many_labels`, and `test_29_actor_too_long` all expect `400` with `code == "invalid_input"`.
- **Inconsistency:** The status and code are never stated, and `422 unprocessable` or `422 policy_violation` are plausible readings. (Today these tests skip because of the bootstrap problem above, but they would grade a fixed suite.)

#### Rollback without `to_version` must return `approval_required`, not an input error
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "`:rollback` uses the same rules: you must supply an approved, fresh proposal referencing the target version. Without it, return `409 approval_required`." Checkpoint 1 requires `to_version` in the body.
- **Test:** `tests/test_checkpoint_3.py::TestError::test_14_rollback_without_proposal` sends `{"scope": {...}}` with no `to_version` and expects `409 approval_required`.
- **Inconsistency:** An implementation that validates required fields first returns `400 invalid_input` for the missing `to_version`. The test assumes the approval check runs before input validation, and the spec doesn't set that order.

### checkpoint_4

#### Evaluate looks up configs with a scope that doesn't match any created config
- **Severity:** high
- **Spec:** `checkpoint_1.md` (Scoping) — "The service should treat scopes as exact-match identifiers; there is **no wildcarding** or partial match." `checkpoint_4.md` — evaluate takes `name`, `scope`, and `version` ("default is the active version"), and "Build the resolved target".
- **Test:** `tests/test_checkpoint_4.py::TestCore::test_05_create_billing_v1_draft_tls_false` creates `billing` with scope `{"app":"billing","env":"prod","tenant":"acme"}`, then `TestCore::test_06_evaluate_billing_v1_violation` evaluates `billing` with scope `{"env":"prod","tenant":"acme"}`, version 1, and expects `200` with at least one violation. The same mismatch appears in `TestFunctionality::test_10`, `test_16`, `test_17`, `test_18`, `test_19`, `test_20`, and `test_37`, and in `TestError::test_07_evaluation_timeout` (which accepts only 200 or 408).
- **Inconsistency:** No config `(billing, {"env":"prod","tenant":"acme"})` exists, so a spec-faithful exact-match lookup returns `404 not_found` (as `TestError::test_03_evaluate_nonexistent_config` itself expects for a missing config). These tests pass only if evaluate does partial or subset scope matching, which checkpoint 1 forbids.

#### First-proposal bootstrap gap breaks checkpoint_4 proposal, merge, and regression tests
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "`base_version` must equal the current active version at submission"; there is no sentinel for "no active version". `checkpoint_4.md` — "All behavior from Checkpoints 1–3 remains required."
- **Test:** `tests/test_checkpoint_4.py` uses the same `_make_request` skip-on-no-active helper. `TestCore::test_07_propose_billing_v1_blocked_policy_violation` skips. `TestFunctionality::test_40_propose_merge_app` skips, but `test_41`, `test_42`, and `test_44` then `assert proposals, "Expected merge-app proposal to review"` and fail. In `TestRegressionFromCheckpoint1`, `test_02` and `test_04` skip, then `test_06_get_active_regtest_billing` expects `200`, `test_07` expects a resolved config, `test_09` posts `base_version: 1` and asserts `201`, and `test_11`/`test_13` assert `pool == 8`.
- **Inconsistency:** Since nothing can ever become active under the spec, the merge-app and regression tests fail rather than skip. `test_09` gets `409 stale_base` because there is no active version, and the `:active` and `:resolve` calls return `404`.

#### Bundles without a `warn` rule are expected to be accepted
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "Each bundle must expose: `data.guardrails.deny` ... `data.guardrails.warn`"; "Validate that required entrypoints exist and evaluate to arrays"; "`policy_invalid` (422) — bundle ... is missing required entrypoints".
- **Test:** `tests/test_checkpoint_4.py::TestFunctionality::test_34_create_bulk_violations_bundle` and `test_38_create_merge_blocker_bundle`, and `TestError::test_07_evaluation_timeout` (timeout-bundle), upload modules that define only `deny[v] {...}` and expect `201`. By contrast, `TestError::test_05_create_policy_bundle_too_large` adds `warn[v] { false }` explicitly.
- **Inconsistency:** A spec-faithful implementation rejects these bundles with `422 policy_invalid` because the `warn` entrypoint is missing. The tests require treating an undefined `warn` as an empty array.

#### Regression test uses the checkpoint_1 activate route that checkpoint_3 replaced
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`POST /v1/configs/{name}/versions/{version}:activate` now requires a body ... `proposal_id`".
- **Test:** `tests/test_checkpoint_4.py::TestRegressionFromCheckpoint1::test_12_activate_requires_approval` posts to `/v1/configs/regtest-billing/1:activate` and expects `409` with `code == "approval_required"`. `test_17_activate_nonexistent_version` also uses the old route.
- **Inconsistency:** An implementation that follows checkpoint 3 and serves activation only at `/versions/{version}:activate` won't route `/{version}:activate` to the approval check, so it returns a 404 or route error instead of `approval_required`. The checkpoint 3 and checkpoint 4 tests disagree about which route is canonical.

#### Selector matching tested as a subset match
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Selectors are flat JSON objects with exact key/value matches (no wildcards, regex, or partial matches)."
- **Test:** `tests/test_checkpoint_4.py::TestCore::test_07_propose_billing_v1_blocked_policy_violation` expects the selector `{"env":"prod","tenant":"acme"}` to apply to a config with scope `{"app":"billing","env":"prod","tenant":"acme"}` (`422 policy_violation`). `TestFunctionality::test_22`–`test_24` expect a non-empty policy stack for the same 3-key scopes, and `test_44_merge_merge_app_blocked` expects selector `{"env":"prod","tenant":"delta"}` to block `merge-app` with scope `{"app":"merge-app","env":"prod","tenant":"delta"}`.
- **Inconsistency:** "no ... partial matches" can be read as "the selector must equal the target scope", and under that reading none of these bindings apply. The tests require that every selector key match while extra scope keys are allowed, and the spec doesn't clearly say that.

#### Bundle version list envelope is not specified
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "`POST /v1/policies/bundles/{bundle_name}/versions:list` → `{}` → return versions ascending with metadata summaries." No response shape is given.
- **Test:** `tests/test_checkpoint_4.py::TestCore::test_02_list_bundle_versions` and `TestFunctionality::test_04_list_bundle_versions_multiple` require a top-level object with a `versions` array of objects that each have a `version` integer.
- **Inconsistency:** A bare array, or a different key, also meets the spec text. The checkpoint_2 schema-list test accepts either form, but this test accepts only `{"versions": [...]}`.

---

## env_manager

### checkpoint_1

#### Seventeen checkpoint_1 tests lack the `test_` prefix and never run
- **Severity:** low
- **Spec:** not applicable (test-suite defect)
- **Test:** `tests/test_checkpoint_1.py` defines `validate_file_results_sorted`, `validate_marks_invalid`, `plan_no_configs`, `plan_validation_failed`, `plan_modules_actions_paths_order`, `plan_wildcard_expansion`, `validate_wildcard_dest_slash`, `plan_missing_source`, `plan_os_module_intersection`, `validate_duplicate_module`, `validate_version_string`, `validate_version_value`, `validate_package_manager_required`, `validate_absolute_destination`, `plan_wildcard_empty_expansion`, `plan_run_no_destination`, `validate_omit_errors_for_valid` (lines 50-610), all decorated with markers but without a `test_` prefix.
- **Inconsistency:** Under default pytest collection (`python_functions = test_*`; conftest does not override it) none of these run. Their assertions are silently dropped, including the only checks for exact strings such as `"os.package_manager: required when packages or applications are specified"` and `"actions[0].destination: must be an absolute path or start with '~'"`. A `tests/test_checkpoint_1.py.tmp` (empty) file also sits in the tests dir.

#### Non-wildcard destination with trailing slash is expected to lose the slash
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "resolve all `~` in destinations using `$HOME`." / "all emitted paths are absolute." No rule normalizes or strips trailing slashes for non-wildcard actions.
- **Test:** `tests/test_checkpoint_1.py::test_plan_non_wildcard_trailing_slash_preserves_destination_literal` — destination `"~/cfg/"`, asserts `action["destination"] == str(home_dir / "cfg")` (i.e. `/…/home/cfg`, no trailing slash).
- **Inconsistency:** The test name says it "preserves destination literal", yet `str(Path)` drops the trailing slash, so the assertion requires normalization. A spec-faithful solution that only expands `~` emits `/…/home/cfg/` and fails.

#### Missing sources in filtered-out modules must not raise file_not_found
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "if referenced source is missing for non-wildcard actions, emit `file_not_found`". It does not say whether this check runs before or after `--os`/`--module` filtering. (The after-filtering ordering first appears in checkpoint_3.)
- **Test:** `tests/test_checkpoint_1.py::test_plan_excluded_module_missing_source_does_not_fail` (unmarked, so CORE) — module `bad_linux` with a missing source; `plan --os macos` and `plan --module good` must exit 0.
- **Inconsistency:** At checkpoint_1 the spec allows checking all discovered modules, which would return `file_not_found`. The core test encodes the filter-first reading.

#### Exact wildcard-slash error string not given by spec
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`destination` must end with `/` for wildcard actions; otherwise validation fails." No message text is given.
- **Test:** `tests/test_checkpoint_1.py::test_validate_rejects_wildcard_dest_needs_slash` — asserts `"actions[0].destination: must end with '/' for wildcard source" in errors`.
- **Inconsistency:** The test requires an exact string that the spec never states. Only the `version` and duplicate-module messages are given verbatim at checkpoint_1.

#### Field error wording checked by unstated keywords
- **Severity:** medium
- **Spec:** `checkpoint_1.md` "Validation order" lists the checks ("`os` type", "`os.packages` list/type/item checks", "`actions[N].hidden` and `actions[N].elevated` type checks", …) but gives no wording except `version: must be a string` / `unsupported version '<value>'`.
- **Test:** `tests/test_checkpoint_1.py::test_validate_rejects_invalid_fields` — requires substrings such as `("os", "object")`, `("os.packages", "list")`, `("os.packages[0]", "non-empty")`, `("actions[0]", "object")`, `("actions[0].source", "module-relative")`, `("actions[0].hidden", "boolean")`, `("os.name", "macos", "linux")`, `("os.package_manager", "brew", "apt", "yum")`, `("schema", "unknown_schema")`, `("os.package_manager", "required", "applications")`. `test_plan_rejects_absolute_action_source` also requires `"module-relative"`.
- **Inconsistency:** Each test passes only if the message uses particular words ("object" rather than "mapping"/"dict", "boolean" rather than "bool", lists allowed values, echoes the bad schema value). The spec states none of these words.

### checkpoint_2

#### Module OS overrides a macOS dock config in the same directory
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "The dock action still respects the `--os` filter. So if we plan with `--os macos`, the dock action can appear". Dock `os` "must be `macos`". When a directory has module + preferences, "the preference actions belong to that same module". The spec does not say which OS governs filtering when `module.yaml` has `os.name: linux` and `dock.yaml` has `os: macos`.
- **Test:** `tests/test_checkpoint_2.py::test_plan_os_filter_excludes_mixed_schema_module_actions` — `module.yaml` os linux + `dock.yaml` (macos) + preferences; `plan --os macos` expects `payload["modules"] == []`.
- **Inconsistency:** A reading where the dock action "can appear" under `--os macos` (the dock declares macos) is equally consistent with the spec. The test encodes one reading, that `module.yaml`'s OS excludes the whole directory, including its macOS dock.

#### Empty `preferences` list accepted without spec support
- **Severity:** low
- **Spec:** `checkpoint_2.md` gives per-entry rules but never says whether `preferences` may be empty. By contrast, dock `items` "must be a non-empty list", and checkpoint_3 `environments` "must be a non-empty list".
- **Test:** `tests/test_checkpoint_2.py::test_plan_handles_empty_preferences_list` — `preferences: []` must plan successfully with module `system` and `actions == []`.
- **Inconsistency:** An implementer following the sibling schemas' pattern would reject an empty list. The test requires acceptance, which the spec never states.

### checkpoint_3

#### checkpoint_2 "unrecognized schema" test becomes wording-dependent once `environments` is recognized
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`schema` recognizes … `\"environments\"`" and "`environments` is required and must be a non-empty list."
- **Test:** `tests/test_checkpoint_2.py::test_validate_rejects_unrecognized_schema` (runs as regression) — config `{"version": "1", "schema": "environments"}`; asserts some error contains `"schema"` or (`"environments"` and `"required"`).
- **Inconsistency:** From checkpoint_3 on, this config is a recognized schema that lacks its body, so the error is about the missing `environments` field. A valid message such as `"environments: must be a non-empty list"` contains neither `"schema"` nor `"required"`, so the regression test fails even though the solution follows the spec.

### checkpoint_4

#### Auto-inclusion of dependencies assumed to be transitive
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "If a resolved profile module depends on another module, we automatically include that dependency even when it was not explicitly listed in the profile." Nothing says auto-included modules' own dependencies are also pulled in.
- **Test:** `tests/test_checkpoint_4.py::test_plan_profile_auto_include_transitive_deps` — profile `[app]`, `app → core → base`; expects `["base", "core", "app"]`.
- **Inconsistency:** `core` is not a "resolved profile module". A literal reading includes only `core`, and `core`'s dependency on `base` then raises `missing_dependency`. The test requires transitive closure.

#### `--os` applied to auto-included dependencies
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "we automatically include that dependency" and "`--os` filter still applies inside the profile's module set". The tie-break clause speaks of the list "after filtering and dependency auto-inclusion", which suggests auto-inclusion happens after filtering.
- **Test:** `tests/test_checkpoint_4.py::test_plan_profile_os_filters_auto_included_dep` — auto-included `core` (os linux) under `--os macos` must produce `missing_dependency`.
- **Inconsistency:** If auto-inclusion runs after OS filtering, as the tie-break wording implies, `core` would be added back. The test encodes the reading where the OS filter also removes auto-included modules.

#### list-profiles error output channel/format not specified
- **Severity:** low
- **Spec:** `checkpoint_4.md` — list-profiles "exit code is `0` on success and `1` on validation errors". No output format or stream is given for list-profiles failures.
- **Test:** `tests/test_checkpoint_4.py::test_list_profiles_schema_validation_error`, `::test_list_profiles_placement_validation_error` (expect STDERR JSON `{"error": "validation_failed", ...}`), plus `::test_invalid_profile_missing_modules_sorted[list-profiles]`, `::test_list_profiles_alpha_first_invalid`, `::test_circular_inheritance_error[list-profiles]` (STDERR JSON).
- **Inconsistency:** The tests require list-profiles to reuse the `plan` error envelope on STDERR, which is inferable but never stated for this command.

### checkpoint_5

#### Archive format is "implementation-defined", but tests require a `shutil.unpack_archive`-recognized extension
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "The archive format is implementation-defined, but extracting it must reproduce the generated package contents." Example: `"archive": "build/work-package.archive"`, and "Package directory names and archive filenames are implementation-defined."
- **Test:** `tests/test_checkpoint_5.py::test_release_archive_extracts_to_package_contents`, `::test_release_archive_includes_installer_entrypoint`, `::test_release_archive_reproduces_generated_package_contents`, `::test_build_release_overwrites_target_profile_artifacts_only`, `::test_build_profile_name_collisions_do_not_overwrite_other_profile_outputs` — all call `shutil.unpack_archive(archive, …)`.
- **Inconsistency:** `shutil.unpack_archive` picks the format from the file extension (`.zip`, `.tar`, `.tar.gz`, …) and raises on others. A solution that copies the spec example's `<name>.archive` naming fails every release-extraction test. So does any other valid archive format with an unrecognized name.

#### Archive must extract with package contents at the archive root
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "extracting it must reproduce the generated package contents."
- **Test:** `tests/test_checkpoint_5.py::test_build_profile_name_collisions_do_not_overwrite_other_profile_outputs` — asserts `(extracted_dir / "alpha" / "alpha.txt").read_text() == "alpha"` directly under the extraction directory.
- **Inconsistency:** A common archive layout wraps contents in a top-level `<package-dir>/` folder, and that also "reproduces the package contents". `test_release_archive_reproduces_generated_package_contents` accepts that nested layout, but the collision test rejects it.

#### Spec STDOUT example violates its own package sort rule
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "We sort `packages` alphabetically by `profile`." The example directly above lists `"profile": "work"` before `"profile": "personal"`.
- **Test:** `tests/test_checkpoint_5.py::test_build_with_manifest_without_profile_builds_all_profiles_sorted` expects `["personal", "work"]`.
- **Inconsistency:** The example output contradicts the stated rule. The tests follow the rule, not the example.

#### Link must create an absolute symlink target
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`link` creates parent directories as needed and creates a symbolic link to the packaged source file." / "Normal execution does not have a required status-output format. The observable filesystem and command effects are the contract."
- **Test:** `tests/test_checkpoint_5.py::test_install_script_execution_link_uses_absolute_source_path` — asserts `Path(os.readlink(destination)).is_absolute()`.
- **Inconsistency:** A relative symlink that resolves to the packaged file satisfies the spec, but this test rejects it. Absolute link targets are never required.

#### Elevated actions must invoke `sudo` even when already privileged
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "`elevated: true` means the privileged part of that action must be performed with elevation."
- **Test:** `tests/test_checkpoint_5.py::test_install_script_uses_sudo_for_elevated_file_and_run_actions` — requires log lines starting with `"sudo "` from a fake `sudo` on PATH.
- **Inconsistency:** An installer that skips `sudo` when `EUID` is already 0 (common, and likely in a Docker test runner) still meets "performed with elevation" but fails the test. The test requires literally calling `sudo`, which the spec does not state.

#### pyenv plugin install must match a specific `git clone` argument layout and plugin path
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "pyenv plugin installation may use `git clone` or another equivalent mechanism that produces the plugin in the expected plugin directory". The spec never defines that directory.
- **Test:** `tests/test_checkpoint_5.py::test_install_script_executes_runtime_plugin_and_virtual_env_steps_for_pyenv` — fake `git` treats `$3` as the destination and exits 88 if its parent does not already exist. The test asserts `(pyenv_root / "plugins" / "pyenv-virtualenv").exists()` with `PYENV_ROOT` set.
- **Inconsistency:** The expected location (`$PYENV_ROOT/plugins/<plugin>`) is unstated. Valid spellings such as `git clone --depth 1 <url> <dest>` put the URL or `1` in `$3`, so the plugin directory is never created. Not pre-creating `$PYENV_ROOT/plugins` also fails, even though real `git clone` creates missing parents.

---

## etl_pipeline

### checkpoint_1

#### Normalize-only mode must detect missing rename source columns against the dataset
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — describes only parsing, validation and normalization of steps ("reads an ETL pipeline specification from STDIN, validates and normalizes it"). `MISSING_COLUMN` appears only in the list of error codes, and no rule says steps are checked against `dataset` rows.
- **Test:** `tests/test_checkpoint_1.py::test_rename_missing_column_error` — with no `--execute`, `{"op":"rename","mapping":{"cost":"price"}}` over `dataset: [{"id":1,"price":10}]` must fail with `error_code == "MISSING_COLUMN"` and `path == "pipeline.steps[0].mapping.cost"`.
- **Inconsistency:** The CP1 spec never says normalization resolves columns against the data, so a spec-faithful normalizer returns `status: ok` here. The suite is also inconsistent with itself, because `test_select_missing_after_filter` explicitly accepts either `ok` or `MISSING_COLUMN` for the equivalent select case ("implementation-defined in CP1"), while this rename case is required to error.

#### Error paths for top-level `dataset` errors are unstated
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "`path` locates the error (e.g., `\"pipeline.steps[2].columns\"`)" and the format template is `"pipeline.steps[<i>][.<field>...]"`. Paths outside `pipeline.steps` are never described.
- **Test:** `tests/test_checkpoint_1.py::test_dataset_not_array`, `::test_dataset_missing` assert `path == "dataset"`; `::test_dataset_row_not_object` asserts `path == "dataset[1]"`.
- **Inconsistency:** The spec's path template covers only step paths. The tests require a specific `dataset` / `dataset[i]` form that is a plausible extension but is never stated.

### checkpoint_2

#### CP2 expression operators drop the `and`/`or`/`not` keywords that CP1 regression tests still use
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "boolean operators (`and`, `or`, `not`)". `checkpoint_2.md` — "Operators: `!`, `*`, `/`, `+`, `-`, `==`, `!=`, `<`, `<=`, `>`, `>=`, `&&`, `||`, `()`" and "Unknown operators (like `**`, `^^`) → `BAD_EXPR` error".
- **Test:** `tests/test_checkpoint_1.py::test_trimmed_ops_and_exprs` (runs as a regression at CP2+) — `{"op":" FILTER ","where":" flag or ( price >= 10 ) "}` must normalize with `status == "ok"`. CP1's `test_bad_expr_in_second_step` shows that normalize mode does parse expressions.
- **Inconsistency:** An implementer following CP2's operator list replaces the keyword operators with `&&`/`||`/`!`, so `flag or (...)` becomes a syntax error and fails the CP1 regression test. The CP2 spec never says the CP1 keyword operators remain valid alongside the symbolic ones.

### checkpoint_3

#### Empty `branches` array expects `MALFORMED_STEP`, but the spec routes it to schema validation
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`branches`: non-empty array". `MALFORMED_STEP` is tied only to the otherwise rules ("At most one `otherwise`… must be last… Violation → `MALFORMED_STEP`"), and "Schema validation from prior checkpoints applies (type mismatches, missing required fields → `SCHEMA_VALIDATION_FAILED`)".
- **Test:** `tests/test_checkpoint_3.py::test_branch_empty_branches_array_error` — `"branches": []` must give `error_code == "MALFORMED_STEP"` and `path == "pipeline.steps[0].branches"`.
- **Inconsistency:** The spec lists the non-empty requirement as a field constraint and never attaches it to `MALFORMED_STEP`. By analogy with CP1, where constraint violations like `limit.n < 0` raise `SCHEMA_VALIDATION_FAILED`, an implementer would likely return `SCHEMA_VALIDATION_FAILED`. The test docstring cites a "Spec Example 8" that does not exist.

#### Unknown merge strategy error code and path are unstated
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "`merge.strategy`: must be `\"concat\"` (default if missing)". No error code is given for other values.
- **Test:** `tests/test_checkpoint_3.py::test_branch_unknown_merge_strategy_error` — `"strategy":"interleave"` must give `SCHEMA_VALIDATION_FAILED` at `pipeline.steps[0].merge.strategy`.
- **Inconsistency:** CP3 introduces `MALFORMED_STEP` for branch-structure problems, so either code is a plausible reading. The test fixes one code and the path granularity, which the spec does not state. The docstring cites a nonexistent "Spec Example 12".

### checkpoint_4

#### Indirect recursion path picks one call site that the spec never specifies
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`RECURSION_FORBIDDEN` - recursive call detected" and "Error paths for defs use: `defs[Name].steps[k]...`". The only example is direct recursion (`defs[Loop].steps[0].name`).
- **Test:** `tests/test_checkpoint_4.py::test_indirect_recursion_error` — A calls B and B calls A, with the pipeline calling A. The test asserts `path == "defs[B].steps[0].name"`.
- **Inconsistency:** The spec doesn't say which edge of a cycle is reported. A call-stack detector reports B's call back to A, but a static cycle check over `defs` (for example, iterating A first) would reasonably report `defs[A].steps[0].name`. The test encodes only the call-stack reading.

#### Error example omits the required `message` field
- **Severity:** low
- **Spec:** `checkpoint_4.md` — Example 2 output is `{"status":"error","error_code":"UNKNOWN_DEF","path":"pipeline.steps[0].name"}`, and Example 3 also omits `message`. Earlier checkpoints require `message` with the `"ETL_ERROR:"` prefix on every error.
- **Test:** `tests/test_checkpoint_4.py::test_missing_definition_error`, `::test_direct_recursion_error` — these do not check `message`.
- **Inconsistency:** The spec examples contradict the established error format. The tests don't check `message`, so no implementation is penalized, but the examples could mislead an implementer into dropping the field.

#### Invalid call name error code is unstated
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "`name`: string matching `^[A-Za-z_][A-Za-z0-9_]*$`". No error code is given for a mismatch.
- **Test:** `tests/test_checkpoint_4.py::test_call_name_regex_error` — `"name":"123Bad"` must give `SCHEMA_VALIDATION_FAILED` at `pipeline.steps[0].name`.
- **Inconsistency:** `UNKNOWN_DEF` is an equally natural answer, because no def named `123Bad` exists. The spec doesn't say whether the pattern check takes precedence over the lookup.

### checkpoint_5

#### `compose` plus `pipeline.steps` conflict has no specified error code or path
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`compose` and `pipeline.steps` are mutually exclusive". No error code or path is given.
- **Test:** `tests/test_checkpoint_5.py::test_compose_pipeline_conflict_error`, `::test_compose_and_pipeline_present_error` — both assert `output["path"] in {"compose", "pipeline.steps"}`.
- **Inconsistency:** The spec gives no path for this error. An implementer could reasonably report the path as `""`, `"pipeline"`, or the top level, and the tests would reject those answers. The tests are lenient about the error code but still constrain the path to two unstated values.

#### Error example omits the required `message` field
- **Severity:** low
- **Spec:** `checkpoint_5.md` — Example 3 output is `{"status":"error","error_code":"UNKNOWN_NAMESPACE","path":"compose[0].ref"}`, with no `message`.
- **Test:** `tests/test_checkpoint_5.py::test_unknown_namespace_error` — does not check `message`.
- **Inconsistency:** The example contradicts the `ETL_ERROR:` message requirement from CP1 and CP2. This is cosmetic because the tests don't check `message`.

---

## eve_industry

### checkpoint_1

#### Spec examples disagree with the "exact shape" table template
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "The final block must match this exact shape, **including labels, capitalization, punctuation, and ordering**", with template separator `|:-:|:---:|---:|`. The Naga example uses `|:---------:|:---------:|----------:|`, the Barrage L example uses `|--------------------------:|:---------:|:---------:|`, and the Barrage L / Fernite Carbide rows contain literal tab characters (`| Fernite Carbide	        | 3000 ...`).
- **Test:** `tests/conftest.py::parse_item_output` / `parse_markdown_table` — strips cells and skips the separator row, so any alignment or whitespace is accepted.
- **Inconsistency:** The spec claims an exact shape but its own three examples use three different separator rows and embedded tabs. The tests are lenient, so this only misleads implementers. It does not cause failures.

### checkpoint_2

#### Non-science skills counted as "science skills" in the probability formula
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "success = base * (1 + (sum of required science skill levels)/30 + encryption skill / 40) * ..." and "Use `--skill` for both science and encryption levels."
- **Test:** `tests/cases/checkpoint_2/dual_giga.json` (`"num_science_skills": 3`, skills `"Amarr Encryption Methods, Capital Ship Construction, High Energy Physics, Laser Physics"`), used by `test_invention_functionality[dual_giga-*]`. `test_probability_clamps_to_one` asserts `Probability == 100.00` for Optimized Attainment on Dual Giga Beam Laser II at skill 5. That holds only with 3 "science" skills (0.34 × 1.625 × 1.9 > 1). With 2, the value is 0.34 × 1.4583 × 1.9 ≈ 94.21.
- **Inconsistency:** Capital Ship Construction is not a science skill. The test assumes every non-encryption required skill counts in the "science" sum. An implementer who counts only actual science skills (or skills other than the encryption skill and the ship-construction skill) fails both the Dual Giga cases and the clamp test.

#### Spec example rounds a half-cent case differently from the test oracle
- **Severity:** low
- **Spec:** `checkpoint_2.md` Proteus example — `| Malfunctioning Hull Section | Attainment Decryptor | 55.12 |`. The exact value is 0.21 × (1 + 10/30 + 5/40) × 1.8 = 0.55125. Rounding mode is not specified.
- **Test:** `tests/conftest.py::compute_probability` — uses exact `Fraction` arithmetic and `ROUND_HALF_UP`, which gives 55.13.
- **Inconsistency:** The spec example uses float/half-even behaviour (55.12), but the oracle produces 55.13. The comparison tolerance (`math_epsilon=0.02`) hides the difference, so this does not fail anyone. It does show that the rounding rule is unstated and inconsistent.

### checkpoint_3

No inconsistencies found.

### checkpoint_4

#### Number of invention attempts is never specified
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Invented/Reverse Engineered Blueprints have a maximum number of runs. You can use the blueprint multiple times and wont need as many expected runs." No formula for how many invention attempts (and so how many datacores, decryptors, and relics) to buy.
- **Test:** `tests/cases/checkpoint_4/barrage_l_invention/materials.csv` expects `Datacore - Mechanical Engineering,24`. That equals ceil((100 total runs / 10 runs per BPC) / 0.4335) = ceil(23.07) = 24 attempts. `svipul_l1` expects `Small Malfunctioning Hull Section,4` and `Accelerant Decryptor,4` (ceil(1 / 0.2751)). `bane_invent` expects 3740 datacores (44 attempts × 85).
- **Inconsistency:** The tests encode one model, ceil(BPCs needed / success probability) pooled across all jobs. The spec never states it. Readings such as per-job attempts (ceil(1/p) × 10 = 30) or probability-free counts are equally consistent with the text and fail.

#### `start_amount` / `end_amount` columns are never defined
- **Severity:** low
- **Spec:** `checkpoint_4.md` — header `name,to_buy,buy_volume,start_amount,end_amount`. No definition of the last two columns is given in checkpoint 4 or checkpoint 5.
- **Test:** All checkpoint 4 cases expect `0,0`. Checkpoint 5 cases expect `end_amount` to be surplus output (e.g. `Fernite Carbide,0,0.0,0,6000`).
- **Inconsistency:** An implementer has to reverse-engineer the meaning from examples. Checkpoint 4 passes trivially with zeros. In checkpoint 5 the semantics, and the rule that a built intermediate appears only when it has surplus (Fernite Carbide is listed, Ceramic Powder is not), are stated nowhere.

### checkpoint_5

#### Job at exactly the split threshold is split, contradicting the ">" rule and the pseudocode
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "If the real time (time less TE) for a job takes > **`min(30,split_days)` days**, then you will need to split the job", with `max_runs = floor(split_days / days_per_run); t = ceil(N / max_runs)`.
- **Test:** `tests/cases/checkpoint_5/barrage_l_3d/jobs.csv` (core `test_build_all_core[barrage_l_3d]`) expects `Fernite Carbide Reaction Formula,15,1.5,2`. The SDE reaction time is 10800 s × 0.8 = 0.1 day/run, so 30 runs = 3.0 days, the same job shown unsplit as `30,3.0,1` in `barrage_l_30d`. The spec's own split_days=3 example shows the same 15×2.
- **Inconsistency:** 3.0 is not > 3. The pseudocode also gives max_runs = 30 and t = ceil(30/30) = 1, so a spec-faithful solution emits `30,3.0,1`. The expected data is also internally inconsistent. `revelation_10_3d/jobs.csv` keeps a 30-run, 3.0-day chunk of an identical-time reaction (`Fullerene Intercalated Graphite Reaction Formula,30,3.0,1`), and `loki_l1_1d` keeps 10-run, 1.0-day chunks at split_days=1.

#### Component TE default is not applied to reactions
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`component_bpo_defaults`: The default ME/TE to use for building COMPONENTS". `checkpoint_3.md` restricts only ME ("Only **Manufacturing** jobs are impacted by this. Not Reactions"), and `test_fernite_carbide_te10` confirms that TE does apply to reactions.
- **Test:** `tests/cases/checkpoint_5/barrage_l_30d/jobs.csv` — `Fernite Carbide Reaction Formula,30,3.0,1`. That is 10800 s × (1 − 0.20 te_bonus) only. With component TE 20 also applied, it would be 2.4 days. All reaction rows across the checkpoint 5 and 6 cases follow the same pattern.
- **Inconsistency:** Reaction intermediates are components of the build tree, and checkpoint 3 established that TE applies to reactions. A spec-faithful reading applies the component TE=20 to reaction jobs. The tests silently require reaction jobs to use TE 0 and get only the te_bonus.

#### `split_days` > 30 is described as clamped but tested as an error
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`split_days: 3.0 # <float <= 30, default is 3>`" and, in the same section, "takes > **`min(30,split_days)` days**".
- **Test:** `tests/test_checkpoint_5.py::test_split_days_over_thirty_fails` — `split_days=31` must give `returncode != 0`.
- **Inconsistency:** The `min(30, split_days)` wording implies that values above 30 are accepted and clamped. The type comment implies that they are invalid. The test picks the rejection reading.

#### Rejection of `split_days` 0 / negative is unstated
- **Severity:** low
- **Spec:** `checkpoint_5.md` — only "<float <= 30, default is 3>". No lower bound is given.
- **Test:** `tests/test_checkpoint_5.py::test_split_days_zero_fails`, `test_split_days_negative_fails` — expect a non-zero exit.
- **Inconsistency:** The spec states no lower bound. Rejection is reasonable, because floor(0 / d) = 0 breaks the algorithm, but it is not specified.

### checkpoint_6

#### Stock-target items with stock are omitted from materials.csv
- **Severity:** high
- **Spec:** `checkpoint_6.md` — "Outputs from stock targets show up in the `materials.csv` with whatever start amount they had if stockpile is present with the appropriate end amount based on the target quantity."
- **Test:** `tests/cases/checkpoint_6/barrage_l_30d/materials.csv` and `barrage_l_3d/materials.csv` (core). The stock file has `Rifter 100` and the target file has `Rifter 10`, but there is no `Rifter` row. The spec's own example also omits Rifter. In `ion_siege_real/materials.csv`, targets with stock such as `Crystallite Alloy` (stock 176020, target 176008, and `Crystallite Alloy Reaction Formula,116,11.6,1` is built), `Fernite Carbide`, `Titanium Carbide`, and `Ferrogel` have no rows either.
- **Inconsistency:** The spec says stock-target outputs appear with their start and end amounts. A spec-faithful solution emits `Rifter,0,0.0,100,100` and similar rows, which the exact-dict comparison rejects as extra keys. The tests seem to follow an unstated rule that omits rows where nothing net changed.

#### Datacore stock fully consumed by a 24-datacore invention
- **Severity:** high
- **Spec:** `checkpoint_6.md` — stocks are "items we already have built/purchased that we can use in manufacturing". Checkpoints 4 and 5 establish that this build needs 24 of each datacore (`tests/cases/checkpoint_5/ion_siege/materials.csv`: `Datacore - Plasma Physics,24`, `Datacore - Quantum Physics,24`).
- **Test:** `tests/cases/checkpoint_6/ion_siege_real/materials.csv` — `Datacore - Plasma Physics,0,0.0,1030,0` and `Datacore - Quantum Physics,0,0.0,1000,0`.
- **Inconsistency:** With 1030 and 1000 on hand and 24 consumed, the end amounts should be 1006 and 976. Every other stocked input in the same file nets out correctly (e.g. `R.A.M.- Weapon Tech,0,0.0,7332,7317` loses exactly the 15 used). The expected zeros look like an oracle bug that no spec-faithful solution reproduces.

#### Exact-threshold split carried into the checkpoint 6 core test
- **Severity:** high
- **Spec:** `checkpoint_5.md` split rule, "> `min(30,split_days)` days", and the pseudocode, both unchanged in checkpoint 6.
- **Test:** `tests/cases/checkpoint_6/barrage_l_3d/jobs.csv` (core `test_build_all_with_stocks_core[barrage_l_3d]`) — `Fernite Carbide Reaction Formula,15,1.5,2` for a 30-run, exactly 3.0-day job.
- **Inconsistency:** This is the same defect as in checkpoint 5. A solution that follows the stated rule outputs `30,3.0,1` and fails this core test too.

---

## eve_jump_planner

### checkpoint_1

#### Spec example docks at a different Egghelende station than the core test
- **Severity:** high
- **Spec:** `checkpoint_1.md` — second example output: "JUMP 3.07 LY: Egghelende (31K isotopes)\nDOCK: Egghelende V - Moon 13 - Freedom Extension Warehouse"
- **Test:** `tests/test_checkpoint_1.py::test_turnur_ahb[default]` — expects "DOCK: Egghelende IV - Moon 1 - FedMart Warehouse" for the same command
- **Inconsistency:** The core test uses the exact arguments of the spec's second example but expects a different docking station. An implementation that reproduces the spec example verbatim fails the core test. The spec's station "Egghelende V - Moon 13 - Freedom Extension Warehouse" does not appear in `sde/staStations.csv.bz2` at all (the Egghelende V station there is "Egghelende V - Moon 13 - University of Caille"), so the spec example is itself wrong.

#### Rule for choosing the docking station in a midpoint system is never stated
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — not specified. The only tie-break rule is "Min Jumps > Min Time Waiting > Total Trip LY > Lexicographic sorting of systems", which orders systems, not stations.
- **Test:** `tests/test_checkpoint_1.py::test_turnur_ahb`, `test_mesy_siseide`, `test_jita_ama`, etc. — expect specific stations such as "Egghelende IV - Moon 1 - FedMart Warehouse", "Vimeini VI - Moon 4 - TransStellar Shipping Storage", "Ignoitton V - Moon 11 - Federal Freight Storage", "Turnur I - Republic Parliament Bureau (Damaged)"
- **Inconsistency:** Systems with several stations need a station rule, and the tests consistently pick the lexicographically smallest station name. The spec never says so, and its own example contradicts that rule (see the previous finding).

#### `--fuel` is described as isotopes per jump but the tests treat it as isotopes per LY
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "[--fuel <Isotopes per jump in [1,10000], default is 10,000>]"
- **Test:** `tests/test_checkpoint_1.py::test_mesy_siseide[range=5_reduction=0_fuel=5000]` — "JUMP 2.73 LY: Fliet (14K isotopes)", "JUMP 4.86 LY: Ignoitton (25K isotopes)"; the default cases likewise give "JUMP 0.95 LY: Isbrabata (10K isotopes)" and "JUMP 7.16 LY: Ahbazon (72K isotopes)"
- **Inconsistency:** Per-jump fuel would charge the same amount on every jump. The expected values are `ceil(fuel × LY / 1000)`, so the flag means isotopes per light year. The examples hint at this, but the flag description says the opposite.

#### Total isotopes is the ceiling of the raw total, not the sum of the printed per-jump values
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Isotopes used is always rounded to ceiling to thousands." and "Isotopes Used: <#,###K total isotopes used>"
- **Test:** `tests/test_checkpoint_1.py::test_fatigue_caps` — per-jump lines sum to 82+95+77+64+95+78+98+60+100+96+39 = 884K, but the test expects "Isotopes Used: 877K". `test_mesy_siseide[...fuel=5000]` prints 14+25+23+22 = 84K and expects "Isotopes Used: 82K".
- **Inconsistency:** A reader could reasonably total the ceiled per-jump amounts the plan prints. The tests require ceiling the unrounded total instead, which the spec never states. Time Waiting behaves the same way (`test_mesy_siseide[range=5_reduction=90]` expects 00:05 from about 4.01 raw minutes, whereas summing per-wait ceilings gives 00:06).

#### "Min Time Waiting" tie-break compares minutes after ceiling, not raw time
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Min Jumps > Min Time Waiting > Total Trip LY > Lexicographic sorting of systems"
- **Test:** `tests/test_checkpoint_1.py::test_turnur_ahb[default]` — expects Turnur → Egghelende (3.07 LY) → Ahbazon (7.16 LY), Total LY 10.22
- **Inconsistency:** Turnur → Isbrabata (0.95 LY, sec 0.355, has stations) → Ahbazon (9.30 LY, per `test_checkpoint_2.py::test_turnur_ahb_cloak`) is also a 2-jump route. Its raw wait is 1.095 min, against 1.307 min via Egghelende. Comparing raw waiting time picks Isbrabata. The expected Egghelende route only wins if both waits round up to 00:02 and the tie falls through to Total LY (10.22 vs about 10.25). The spec never says the waiting criterion uses ceiled minutes.

#### Restriction on high-sec midpoints is not stated in checkpoint 1
- **Severity:** low
- **Spec:** `checkpoint_1.md` — only "`--end` must be a valid station not in High Sec (>=0.5, with rounding), pochven, or zarzakh." `checkpoint_3.md` later says "Recall that we cannot jump _directly_ to HS space."
- **Test:** All checkpoint_1 tests (e.g. `test_jita_ama`, `test_jita_serp_prime`, `test_fatigue_caps`) expect routes whose midpoints are all non-HS
- **Inconsistency:** Checkpoint 1 only restricts the destination. It never says intermediate jump targets must also be outside high-sec, pochven, and zarzakh, but the expected optimal routes presume that exclusion. Checkpoint 3 refers back to the rule as if checkpoint 1 had already stated it.

### checkpoint_2

#### Negative-zero security formatting is unspecified
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "GO: <System 1> (<Rounded to 1 security>) -> <System 2> (<Rounded to 1 Security>)"
- **Test:** `tests/test_checkpoint_2.py::test_sendaya_aam1a`, `test_sendaya_ndq0d` — expect "GO: Sendaya (0.3) -> Doril (-0.0)" (Doril security is -0.0143 in the SDE)
- **Inconsistency:** The test requires the sign to survive rounding, which produces "-0.0". Many rounding and formatting approaches print "0.0" instead, and the spec gives no guidance.

#### Tests in the "Core" section are marked functionality
- **Severity:** low
- **Spec:** n/a
- **Test:** `tests/test_checkpoint_2.py::test_turnur_ahb_cloak` — placed under "Checkpoint 2 - Core Tests" with docstring "Core: Plan route from Turnur to Ahbazon with cloak." but decorated `@pytest.mark.functionality`
- **Inconsistency:** The section header and docstring say core, but the marker classifies the test as functionality, so it does not count toward the core pass policy.

### checkpoint_3

#### GO line format in the spec has no space before the security parenthesis
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "`GO: <System 1>(<Security Rounded>) -> ...`"
- **Test:** `tests/test_checkpoint_3.py::test_eth_aud` — "GO: Avenod (0.4) -> Audaerne (0.5)"
- **Inconsistency:** The checkpoint 3 template omits the space that the tests (and the checkpoint 2 template) require between the system name and "(".

#### Default value of `--max-extra-gates` is not specified
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`--max-extra-gates` is the _maximum_ extra high security systems we would be willing to take if there is a closer station." No default is given.
- **Test:** `tests/test_checkpoint_3.py::test_eth_aud`, `test_turnur_jita[default]`, `test_chard_adacene[default]` — run without the flag and expect minimal-gate routes (e.g. Turnur→Jita via Ignoitton with 3 HS gates, against 5 HS gates when `extra=5`)
- **Inconsistency:** The tests assume the flag defaults to 0. The spec never states a default.

#### "Cannot gate around high sec" conflicts with cloak gates into high-sec
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "This _only_ works for the destination system meaning we cannot gate around high sec."; `checkpoint_2.md` — cloak gating "can be used in ANY place"
- **Test:** `tests/test_checkpoint_3.py::test_cloak_advantage[extra=3_cloak]` — "GO: Leran (0.4) -> Pashanai (0.5)" followed by a jump; checkpoint_2 regression tests such as `test_jita_turnur` ("GO: Jita (0.9) -> Perimeter (1.0)") and `test_jita_irmalin` ("GO: Tannolen (0.3) -> Tierijev (0.8)")
- **Inconsistency:** Read literally, the checkpoint 3 sentence forbids gating through high-sec anywhere except on the final approach to the destination. That would ban cloak hops into HS systems, which both the checkpoint 3 cloak test and the checkpoint 2 regression tests require.

#### Zero-jump high-sec delivery is not described and contradicts the stated process
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "1. Find closest non-HS system ... 2. Pick the station that is _CLOSEST_ to the stargate. 3. Jump to that station then dock, then undock and warp to the stargate."
- **Test:** `tests/test_checkpoint_3.py::test_chard_adacene[extra=5]` and `test_zero_jump_hs[extra=0]` — expect "START ... UNDOCK\nGO: Chardalane (0.4) -> Adacyne (0.5) -> Osmeden (0.7)\nDOCK: ..." with no JUMP, "Isotopes Used: 0K", "Total LY: 0.00"
- **Inconsistency:** The spec says the process always jumps to the entry station and docks there. The tests instead treat the start station as the entry point with no jump. They also skip step 2: Chardalane has five stations, and the test never checks whether the start station is the one closest to the gate. The spec never says whether a zero-jump route is valid, or which station counts when the start system is the entry system.

#### "Closest non-HS system" step vs preference order that ranks gate distance first
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Find closest non-HS system to the destination ..." versus "Distance to entrance gate > Min High Sec Gates > Min Jumps > Min Time Waiting > Total Trip LY > Lexicographic sorting of systems"
- **Test:** `tests/test_checkpoint_3.py::test_chard_adacene` — the default picks Maut (1 HS gate, after a 1.76 LY jump). With `extra=5` it picks Chardalane (2 HS gates, 0 jumps). `test_n5y_korazor[extra=3]` picks a 5-gate entry over the 2-gate Ami entry.
- **Inconsistency:** Step 1 says to use the closest non-HS system, but the preference list puts warp distance to the gate above HS gate count. The tests resolve this one way: they consider every entry system within (min HS gates + max-extra-gates), then rank by station-to-gate distance first. The spec states that combination only loosely.

---

## eve_market_tools

Note: every exact-value comparison goes through `assert_dict_equal` in `tests/conftest.py`, which calls `DeepDiff(actual, expected, ignore_order=True, math_epsilon=0.01)`. It does not set `ignore_numeric_type_changes`, so DeepDiff reports an int and a float of equal value (`30` vs `30.0`) as a `type_changes` diff. Several findings below depend on this behavior.

### checkpoint_1

#### Hub-compare volumes are declared float but the test expects ints
- **Severity:** high
- **Spec:** `checkpoint_1.md` — `"{hub}_sell_volume": <float>, "{hub}_buy_volume": <float>`
- **Test:** `tests/test_checkpoint_1.py::test_hub_compare` — expects `"jita_buy_volume": 30`, `"jita_sell_volume": 100`, `"amarr_buy_volume": 18`, ... (all JSON ints), compared with `assert_dict_equal`.
- **Inconsistency:** A server that follows the spec and returns `30.0` produces a DeepDiff `type_changes` diff, so the test fails. Only an int response passes, which contradicts the declared type.

#### Detail endpoint uses all region orders, but the spec says prices come from the regional hub
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — under `GET /v1/market/{regionID}`: "Prices are determined by the regional hub (most orders)." The `/{typeID}` section gives no scope of its own.
- **Test:** `tests/test_checkpoint_1.py::test_tritanium` expects `buy == 4.0` and `sell == 3.09`, and it recomputes the 5% prices over `orders_df[... system_id.isin(forge_system_ids)]`, which is every order in the region. For the same item, `test_get_market_stats_with_type_ids` expects hub prices `buy 3.81, sell 4.03`. `test_domain_vargur` expects `buy_volume 26`, but the Amarr hub value in `test_hub_compare` is `amarr_buy_volume 18`.
- **Inconsistency:** The tests require the detail endpoint to aggregate every order in the region, while `types` uses hub prices with region-wide order counts (Tritanium shows `buy_orders 56` in both places). The spec only says prices come from the hub, and it never says which scope the detail endpoint or the `types` counts use.

#### `total_value` must be in billions, which the spec never states
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`total_value` is the sum of sell values using 5pct price." The billions unit is stated only for `sell_value`/`buy_value`, hub `sell_value`, and hub-compare `_value`.
- **Test:** `test_tritanium` — `expected_total = body["sell_volume"] * body["sell_5pct"] / 1e9`. `test_domain_vargur` — `"total_value": 22.76` (20 × 1.138e9 / 1e9).
- **Inconsistency:** A literal implementation returns 22,760,000,000 ISK and fails. The billions scaling is unstated for this field.

#### Two different definitions of "regional hub"
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Prices are determined by the regional hub (most orders)." Later it says "The regional hub is the location with the most sell orders."
- **Test:** `test_get_market_stats_with_type_ids`, `test_rhea_orders` — the hub prices they expect depend on which station is picked.
- **Inconsistency:** "Most orders" and "most sell orders" can pick different stations. In The Forge both pick Jita, so the tests do not expose the conflict, but the spec contradicts itself.

#### Error-case test is not marked `error`
- **Severity:** low
- **Spec:** not specified
- **Test:** `tests/test_checkpoint_1.py::test_hub_compare_error_no_data` is marked `@pytest.mark.functionality` and asserts `404` / `NO_PRICE_DATA`.
- **Inconsistency:** This is an expected-error case, but it is grouped as FUNCTIONALITY rather than ERROR.

### checkpoint_2

#### Omitted `market` must behave like `market: null` even after prices are loaded
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — `"market": <Jita|Amarr|Dodixie|Rens|Hek|null> # optional` and "If there is not market data loaded or a `market` is null then **ALL** pricing related keys have value null." No default for an omitted `market` is given. Checkpoint 1's `/v1/prices` `market` defaults to `"jita"`.
- **Test:** `tests/cases/checkpoint_2/core/reproc_base.json`, `drill_down_base.json`, `multiple_items.json`, `scrap_perfect.json`, `drill_down_perfect.json` omit `market` and expect every price field to be `null`. `api_server` is session-scoped, and the checkpoint_1 regression tests (`uploaded_data`) upload prices before these cases run.
- **Inconsistency:** Prices are already loaded when these cases run, so they pass only if an omitted `market` means null. An implementer who defaults to Jita, by analogy with checkpoint 1, fails all five core cases.

#### `yields` values for unused categories follow an unstated rule
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`yields` are the lowest value yield actually used for each."
- **Test:** `tests/cases/checkpoint_2/hidden/scrap_drill_with_config.json` and `scrap_with_config.json` (key from `skill_config_ice`: athanor/t1/lowsec, R5, Re4, Ice Processing 3, RX-804; request is only `Vargur`) expect `"ore": 0.755, "gas": 0.7122`. `core/reprocess_with_config.json` processes no gas item but expects `"gas": 0.8239`.
- **Inconsistency:** No ore or gas is processed in the Vargur cases, so "actually used" gives no value. The test expects ore to include the Ice Processing bonus (0.755) and gas to use Op=0 (0.7122). Nothing in the spec says how to report an unused category or why ore and gas would be treated differently.

#### `inputs`/`outputs` price fields are undefined aggregates
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — `"inputs": {"volume", "buy", "sell", "buy_5pct", "sell_5pct"}` with no definition.
- **Test:** `tests/cases/checkpoint_2/core/reproc_with_price.json` — `outputs.buy = 91201546.75`, which equals Σ quantity × hub best buy over `products` (e.g., Pyerite 2688290 × 24.3 + ...).
- **Inconsistency:** The spec never says these fields are quantity-weighted totals at the hub's best and 5% prices. The test encodes that one interpretation.

### checkpoint_3

#### `raw_ship` must include collateral, but the spec formula leaves it out
- **Severity:** high
- **Spec:** `checkpoint_3.md` — `"raw_ship": <float>, // What it would have cost to ship the raw materials you requested.` The Step 4 table says "raw_ship | Target Tritanium × volume × cost_per_m³".
- **Test:** `tests/conftest.py::verify_solution_value` — `computed_raw_ship = computed_raw_volume * cost_per_m3 + material_value * collateral_tax`, with `rel_tol=0.02`. It is used by `test_compress_with_collateral_tax` (0.02), `test_compress_collateral_tax_hidden` (0.05), `test_compress_full_config_combo` (0.03), and `test_compress_efficiency_with_tax` (0.02).
- **Inconsistency:** With Tritanium (~4.04 ISK, 0.01 m³, 350 ISK/m³), collateral of 0.02 adds about 2.3%, which exceeds the 2% tolerance. At 0.05 it adds about 5.5%, and for Pyerite at 0.02 about 12%. An implementation that follows the spec formula fails all four tests.

#### The yield formula multiplies by a variant factor, but the test uses raw SDE rows
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "**Formula:** `floor(num_portions × base_yield × variant_multiplier × efficiency)`" with "`base`: ~1.00×, `plus5`: ~1.05×, `plus10`: ~1.10×, `plus15`: ~1.15×".
- **Test:** `tests/conftest.py::verify_yield_constraints` — `output_qty = math.floor(batches * base_qty * eff)`, where `base_qty` is the purchased item's own `invTypeMaterials` row, with no variant multiplier. It asserts `agent_actual == computed_qty` for every reported yield (`test_compress_plus5_only`, `plus10_only`, `plus15_only`, and every test that enables variants).
- **Inconsistency:** If the SDE rows for the +5/+10/+15 variants already include the bonus, applying the spec's `variant_multiplier` to them double-counts it, and the exact-equality yield check fails. The spec does not say whether `base_yield` means the base ore's row or the variant's own row.

#### `material_value` and `excess_value` use the first listed hub with sell orders, which the spec never states
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`material_value`: How much it would have cost to just buy the raw materials at 5% sell."
- **Test:** `tests/conftest.py::verify_solution_value` → `market_helpers.get_best_sell_5pct(orders_df, type_id, hubs=hubs)` returns the sell_5pct of the first hub, in request order, that has sell orders, computed on that hub alone (`rel_tol=0.01`).
- **Inconsistency:** The spec does not say which market's 5% sell price to use (the first listed hub, the cheapest hub, or all selected hubs pooled). Multi-hub tests such as `test_compress_amarr_hek` and `test_compress_all_five_hubs` require the first-listed-hub rule.

#### Ice must be a candidate even though the spec says ore/gas only
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Only ore/gas items are candidates (no scrap)" and `"category": "ore"|"gas"`.
- **Test:** `test_compress_all_five_hubs` (Heavy Water, Liquid Ozone via `multi_material`, isotopes) and `test_compress_mixed_category` (`"Heavy Water": 10000`) expect `200`. `verify_yield_constraints` has an `eff_cat = "ore" if category == "ice"` branch.
- **Inconsistency:** Heavy Water and the isotopes come only from ice, so a reader who takes "ore/gas" literally returns `NO_CANDIDATES`/`INFEASIBLE` and fails. The spec never says ice counts as ore here (checkpoint 2 only groups ice with ore for efficiency), and the test helper expects an `"ice"` category the spec does not list.

#### Error-case tests are not marked `error`
- **Severity:** low
- **Spec:** not specified
- **Test:** `test_compress_unknown_material`, `test_compress_no_candidates`, `test_compress_infeasible` sit under the "Error Tests (expected failures)" header but are marked `@pytest.mark.functionality`.
- **Inconsistency:** These expected-error cases are grouped as FUNCTIONALITY rather than ERROR.

### checkpoint_4

#### Trade competition counts are declared int but the test expects floats
- **Severity:** high
- **Spec:** `checkpoint_4.md` — `"buy_competition": <int>, // Number of competitors`, `"sell_competition": <int>`
- **Test:** `tests/cases/checkpoint_4/core/trade_jita_basic.json`, `trade_amarr.json`, `hidden/trade_rens.json` — `"buy_competition": 1.0`, `"sell_competition": 0.0`, etc.
- **Inconsistency:** A server that returns the spec'd int `1` triggers a DeepDiff int-vs-float `type_changes` diff, so both core trade cases fail.

#### Trade results exceed the default competition limits
- **Severity:** high
- **Spec:** `checkpoint_4.md` — `"buy_competition": <int>, // Max buy side competition, Default is 3.` and `"sell_competition": <int>, // Max sell side competition, Default is 3.`
- **Test:** `tests/cases/checkpoint_4/hidden/trade_rens.json` (no competition limits in the request) expects, among others, `"Sisters Core Scanner Probe": {"sell_competition": 9.0}`, `"Hydrogen Isotopes": {"sell_competition": 5.0}`, `"Republic Fleet Large Cap Battery": {"sell_competition": 5.0}`, `"Trigger Unit": {"buy_competition": 4.0}`, and Megacyte/Pyerite with `sell_competition 4.0`.
- **Inconsistency:** With the default max of 3, these items must be filtered out. An implementation that applies the defaults returns a different item set and fails.

#### Trade prices under 1000 are rounded to integers and do not match the reported margin and ppu
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "SELL/BUY PRICE can at most deviate 4 digits (left hand side) from the nearest order." Trade `margin` is "(e.g. 20.20 = 20.20%) Does not include tax". The checker formulas are margin = (sell−buy)/buy and ppu = sell×(1−t) − buy×(1+t) (also the formula behind `verify_trade_economics`).
- **Test:** `tests/cases/checkpoint_4/hidden/trade_rens.json` — `"Tritanium": {"buy_price": 3.0, "sell_price": 3.0, "margin": 23.69, "ppu": 0.42}`; `"Pyerite": {"buy_price": 21.0, "sell_price": 22.0, "margin": 13.59, "ppu": 1.02}`; `"Mexallon": {"buy_price": 46.0, "sell_price": 60.0, "margin": 34.55}`; and Nitrogen/Helium/Oxygen Isotopes, Isogen, and Nocxium show the same pattern.
- **Inconsistency:** The expected values contradict each other. With buy = sell = 3.0, margin is 0% and ppu is −0.24, not 23.69% and 0.42; Pyerite at 21/22 gives a 4.76% margin, below the requested minimum of 10. The test also rounds sub-1000 prices to whole ISK, which a 4-significant-digit rule would not do (3.xx keeps decimals). No implementation can produce prices that are both rule-compliant and consistent with the expected margin and ppu.

#### Haul `sell_price` is declared float but the test expects ints
- **Severity:** high
- **Spec:** `checkpoint_4.md` — `"sell_price": <float>, // Price to sell at`
- **Test:** `tests/cases/checkpoint_4/core/haul_jita.json` — `"sell_price": 1199000`, `"sell_price": 36`, etc. (JSON ints).
- **Inconsistency:** A server that returns `1199000.0` triggers a DeepDiff int-vs-float `type_changes` diff, so the core haul case fails.

#### Reprocess `max_price` is the break-even price, not a price from the existing sell orders
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`max_price` is the highest sell price you should pay for this item based on the existing sell orders."
- **Test:** `tests/cases/checkpoint_4/core/reprocess_amarr.json` — `"Umbra Scoped Radar ECM": {"quantity": 1, "cost": 10150.0, "value": 12932.52, "max_price": 12483.13}` and `"Small Solace ...": {"quantity": 16, "cost": 47924.0, "max_price": 4000.01}`. In every case, max_price = value / (quantity × (1 + sales_tax)). The same holds in `reprocess_jita.json` and `hidden/reprocess_dodixie.json`.
- **Inconsistency:** "Based on the existing sell orders" reads as the highest order price among the purchased orders, which can never exceed cost/quantity (10150 for Umbra). The test instead expects a break-even price above every purchased order (12483.13).

#### Reprocess profit has no sell-side tax unless `value` is already net of tax
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Sales tax occurs on both buying and selling." `"sales_tax": <float>, // Sales tax. Applies to both buying and selling`. Item `"value": <value of the reprocced materials>`, `"profit": <profit including tax>`.
- **Test:** `tests/cases/checkpoint_4/core/reprocess_amarr.json` — e.g., `"Large Radiative Scoped Remote Capacitor Transmitter": {"cost": 50000.0, "value": 55716.81, "profit": 3916.81}` with `sales_tax 0.036`, so profit = value − cost × 1.036. Top-level `revenue` equals Σ item `value` (3631436.96).
- **Inconsistency:** Either `value`/`revenue` must already be net of sell tax, which the spec never says, or sell tax is left out of profit, which contradicts "applies to both buying and selling". An implementation that reports gross value and subtracts both taxes fails.

#### Reprocess ROI formula is unstated
- **Severity:** low
- **Spec:** `checkpoint_4.md` — `"roi": <float>` (no formula).
- **Test:** `tests/cases/checkpoint_4/core/reprocess_amarr.json` — `"Small Solace ...": {"cost": 47924.0, "profit": 16654.96, "roi": 33.55}`, which is profit / (cost × 1.036) × 100. Profit / cost would give 34.75.
- **Inconsistency:** The test requires a tax-inclusive denominator and a percentage scale, and the spec states neither.

#### Haul purchases are listed per order, which the spec never states
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — `<station name>: [ {"item", "quantity", "total"} ]` with "List of purchases to make in this station, sorted by" (the sentence is cut off). The reprocess section says "This is per ITEM not order."
- **Test:** `tests/cases/checkpoint_4/core/haul_jita.json` — `"Akiainavas III - School of Applied Knowledge"` lists `Conductive Polymer` twice (qty 1 / 24000.0 and qty 23 / 575000.0). `"Passari V ..."` lists two identical `Datacore - Hydromagnetic Physics` entries, and `"Uemisaisen VII ..."` lists `Medium Hydraulic Bay Thrusters II` twice.
- **Inconsistency:** An implementation that merges each item per station (the convention the reprocess section states) produces different list elements and fails. The spec does not say purchases are per order, and the sort-order sentence is incomplete.

#### Haul spec text is copy-pasted and refers to a parameter that does not exist
- **Severity:** low
- **Spec:** `checkpoint_4.md` — haul `"revenue": <float>, // Value of selling the reprocessed materials to buy orders.` and "count sell-side competition as: all sell orders in the destination hub station modified/created within `competition_window`".
- **Test:** `tests/cases/checkpoint_4/core/haul_jita.json` — revenue = Σ total × sell_price × (1 − tax) for hauled items listed as sell orders. Competition is reported for fixed `5_minutes`/`1_hour`/`1_day` windows, and the request has no `competition_window` parameter.
- **Inconsistency:** The haul revenue comment describes the reprocess endpoint, and `competition_window` is not a haul parameter. The tests follow the response schema, so these errors only add confusion and do not cause failures.

---

## eve_route_planner

### checkpoint_1

#### Error cases assert empty stdout and fail on unknown names, neither of which the spec states
- **Severity:** low
- **Spec:** `checkpoint_1.md` — gives only argument constraints ("`--align`: ... (must be > 0)", "`--warp-speed`: ... (must be > 0)"). It says nothing about unknown start/end names, about exit codes, or about which stream an error message goes to.
- **Test:** `tests/test_checkpoint_1.py::test_hidden_cases` with `hidden/error_unknown_start`, `hidden/error_unknown_end`, `hidden/error_align_zero`, `hidden/error_align_negative`, `hidden/error_warp_speed_zero`. Each expects `status_code: 2` and an empty `route.txt`, and `run_case` asserts `result.stdout.strip() == case["expected_output"]`, so stdout must be empty.
- **Inconsistency:** An implementation that prints its error message to stdout fails these cases. Nothing in the spec defines the unknown-name behavior either. The exit-code check is loose, so only the stdout requirement is unstated.

#### Error cases are marked functionality, not error
- **Severity:** low
- **Spec:** not specified
- **Test:** `tests/test_checkpoint_1.py::test_hidden_cases` is decorated `@pytest.mark.functionality` and parametrizes over every `hidden/` case, including the five `error_*` cases that expect a non-zero exit.
- **Inconsistency:** The expected-failure cases are graded as FUNCTIONALITY instead of ERROR, so they count toward the "all-non-error-cases" pass policy.

### checkpoint_2

#### Freighter routed through null-sec Zarzakh
- **Severity:** high
- **Spec:** `checkpoint_2.md` — "**Freighter class ships** ...: CANNOT enter non-high sec systems. Exception: Can traverse low-sec if it's the ONLY possible route to destination"
- **Test:** `tests/data/checkpoint_2/hidden/zz_wait` runs `Turnur Alsavoinon --ship Charon`, where Charon is `type: Freighter`. The expected output is `GO: Turnur (0.4) -> Zarzakh (-1.0) -> Alsavoinon (0.3)` / `DONE: 08:03`.
- **Inconsistency:** Zarzakh (-1.0) is null-sec, and the exception covers low-sec only. A spec-faithful freighter must avoid Zarzakh, either by taking an all-low-sec path or by failing. The test instead expects the Zarzakh route.

#### multi_hop splits cargo that fits in one hold into two trips
- **Severity:** high
- **Spec:** `checkpoint_2.md` — "`[--- TRIP 2 ---]  # If multiple trips needed`". Example 1 loads exactly 5,000 m3 into a 5,000 m3 Prowler, so a full hold is allowed.
- **Test:** `tests/data/checkpoint_2/hidden/multi_hop` uses an Occator (`cargo_size: 60000`) and three 20,000 m3 waypoints, 60,000 m3 in total. The expected output runs Trip 1 (Ikuchi M6 + Jita M6, `UNLOAD: 40,000.00 m3`), then `[--- TRIP 2 ---]` to Ikuchi M15 and back, with `DONE: 00:07`.
- **Inconsistency:** All 60,000 m3 fit in one hold, so a second trip is not "needed". A single loop (Jita M4 -> Ikuchi M6 -> Ikuchi M15 -> Jita M6 -> Jita M4) uses two fewer gate jumps and one fewer dock cycle, and it also has fewer warps with cargo, so it wins under any time or tie-break rule the spec gives. A time-minimizing implementation cannot match this output.

#### Waypoint visiting order and the optimization objective are unspecified
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Multiple trips are allowed. If the ordering of two trips does not effect the outcome. Tie break with `Waypoints Finished > Minimum warps in space with cargo in hold > Alphabetical`". The spec never says what "outcome" is being optimized or whether waypoints must be visited in list order.
- **Test:** `hidden/multi_hop` lists the waypoints as Jita M6, Ikuchi M6, Ikuchi M15 but expects Ikuchi M6 to be visited first. `hidden/many_stops` lists Niyabainen then Fora, but trip 1 skips Fora entirely.
- **Inconsistency:** The tests encode one specific reordering and trip-packing strategy. The spec does not define that strategy, and it does not say whether the manifest order binds.

#### Separate LOAD lines for start cargo and a waypoint at the same station
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "`[LOAD: <amount> m3]  # If start_cargo > 0`" and "`[LOAD: <amount> m3]  # At waypoints with cargo`". Nothing covers a waypoint at the start location.
- **Test:** `hidden/same_location_waypoint` expects `LOAD: 1,000.00 m3` followed by `LOAD: 500.00 m3`, both before `UNDOCK`.
- **Inconsistency:** Whether loads at one location merge into a single line, or whether the waypoint is treated as a separate dock visit, is not stated. The test asserts one reading.

#### Output template brackets are optional markers except for the TRIP separator
- **Severity:** low
- **Spec:** `checkpoint_2.md` — the template uses `[...]` to mark optional lines (`[LOAD: ...]`, `[UNDOCK]`, `[DOCK]`). The component list gives the separator as "**--- TRIP N ---**". The template's `[DOCK]` also omits the station name, which the example shows as `DOCK: <name>`.
- **Test:** `core/jita_tama_multi` and `hidden/many_stops` expect the literal line `[--- TRIP 2 ---]`, brackets included.
- **Inconsistency:** On this notation, the brackets are optional markers on every other line but literal on the separator. The worked example does show the literal brackets, so an implementer can recover the format, but the template contradicts itself.

### checkpoint_3

#### Duplicated contract in same_location_contract
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "Contract volumes can NOT be split." and "Contract id is monotonic counter starting from 1, based on index in contracts file."
- **Test:** `tests/data/checkpoint_3/hidden/same_location_contract` has a contracts.jsonl with exactly one line (1,000 m3, reward 1,000,000). The expected output prints `LOAD Test Issuer (id=1)` twice and `UNLOAD Test Issuer (id=1)` twice, then `MOVED: 2,000.00 m3`, `NUM CONTRACTS: 2`, and `PROFIT: 2.00M`.
- **Inconsistency:** The file contains one contract, so no correct implementation can deliver it twice, report two contracts, or earn 2M. The expected output looks like a reference-solution bug. The same case also expects `ISK/Jump: 2.00M` with 0 jumps, a division by zero the spec never addresses.

#### Trip output adds a START line that the plan format does not have
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "The output for this command is the same as the `plan` command but with a few minor tweaks". The listed tweaks are the SHIP line, the LOAD/UNLOAD format, and the trailing metrics. In `checkpoint_2.md` examples, a `[--- TRIP N ---]` separator is followed directly by `UNDOCK`.
- **Test:** `hidden/ehp_cap`, `hidden/return_trip`, and `hidden/contract_tiebreaker_same_issuer` expect `[--- TRIP 2 ---]` followed by `START: Hek VIII - Moon 12 - Boundless Creation Factory`.
- **Inconsistency:** A repeated `START:` line after each trip separator appears nowhere in the spec. An implementation that reuses the plan format exactly, as instructed, fails line-for-line.

#### Contracts that fit one hold are split into separate trips
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "You must select the best ship to minimize travel time", "You CAN pick up as many contracts as possible", and, inherited from the plan format, "`[--- TRIP 2 ---]  # If multiple trips needed`".
- **Test:** `hidden/contract_tiebreaker_same_issuer` uses Rhea (`cargo_size: 300000`) with two 100,000 m3 contracts worth 0 ISK each (Hek->Nakugard and Hek->Lanngisi). Nakugard lies on the Hek->Lanngisi route. The expected output makes two full round trips, `DONE: 00:25`.
- **Inconsistency:** Both contracts fit in one hold, and the EHP cap does not bind because actual_value is 0. One loop (Hek -> Nakugard -> Lanngisi -> Hek) is clearly faster and earns the same profit, so a time-minimizing plan fails this case. `hidden/inline_stop` does combine contracts into one trip, so the reference behaves inconsistently.

#### max_time case excludes a contract that the "return is fine" rule allows
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`--max-time` sets the maximum amount of time we want to be hauling for. If returning to our base puts us over it, that is fine."
- **Test:** `core/max_time` (extended core, functionality) uses `--max-time 15` with two 0-value 100,000 m3 contracts from Hek, one to Nakugard (5.0M) and one to Lanngisi (4.9M). The expected output picks only id=2, with `DONE: 00:10` and `PROFIT: 5.00M`.
- **Inconsistency:** Rhea can carry both contracts in one trip. The test outputs' own timings put each Rhea warp at about 135-140 s (`basic` takes 849 s for 6 warps; this case takes 593 s for 4). On that basis, Hek -> Nakugard -> Lanngisi delivers both contracts in about 10.5 minutes before the return leg, which is under 15. Under the stated rule, both contracts qualify and profit is 9.9M. The expected output only makes sense if each contract gets its own trip or the return leg counts toward the limit.

#### isk/jump filter uses standalone round-trip jumps, not "in addition to your current route"
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "A contract's isk/jump is based on the total number of jumps it would require in addition to your current route."
- **Test:** `hidden/not_worth` uses the hidden config (`min_isk_per_jump: 1000000`) and `--max-time 20`. The contracts are id=1 Hek->Lanngisi at 2.9M and id=2 Hek->Nakugard at 5.0M. The expected output picks only id=2.
- **Inconsistency:** The route for id=2 is Hek->Nakugard->Hek. Extending it to Lanngisi adds 2 jumps, giving 2.9M / 2 = 1.45M per jump, which passes the 1M minimum. The test excludes id=1, which matches only the standalone round-trip count of 4 jumps (0.725M per jump). The test therefore encodes a reading that conflicts with the "in addition to your current route" wording.

#### `--target-iph` semantics never defined
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — the option appears only in the usage line, `[--target-iph <float M isk / Hour>]`. No text describes it.
- **Test:** `hidden/target_iph` runs `--target-iph 30` with one 5M Hek->Lanngisi contract and expects `No Good Contracts`.
- **Inconsistency:** The test treats target-iph as a hard minimum on ISK/hour that rejects plans. The spec never says whether it is a filter, an objective, or a per-contract or per-plan threshold.

#### max_isk_per_ehp measured against actual_value, not collateral
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`max_isk_per_ehp` ... represents ... the _maximum_ value you would allow to be carried". The contract has both `collateral` and `actual_value`, and the spec does not say which one counts.
- **Test:** `core/basic_ehp_cap` has a contract with `collateral: 210000000` and `actual_value: 10000000000`, and the config sets `max_isk_per_ehp: 1000`. The expected output is `No Good Contracts`.
- **Inconsistency:** Measured by collateral, Rhea would allow it (210M / 600k EHP = 350 ISK/EHP), and the contract would be taken. The test requires actual_value, plus the inference that the cap applies to the total value in the hold (as `hidden/ehp_cap` shows), and the spec states neither.

#### ISK/Hour uses unrounded time
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`ISK/Hour: ##.##M`". It does not say which time measure to use. The only time the output shows is DONE, which is rounded up to the minute.
- **Test:** `core/basic` expects `DONE: 00:15`, `PROFIT: 5.00M`, and `ISK/Hour: 21.20M`. The tolerance in `compare_outputs_with_tolerance` is `max(0.5, 1%)`.
- **Inconsistency:** Dividing 5M by the displayed 15 minutes gives 20.00M, which falls outside the 0.5M tolerance. Only the raw unrounded time (about 14.15 min) passes, and the spec never says to use it.

#### Zero-volume contract rejected without a stated rule
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — not specified. With `--max-time` omitted, "most profitable" means "ALL contracts that fit our constraints".
- **Test:** `hidden/contract_m3_zero` has one Hek->Nakugard contract with `m3: 0` and reward 5M (2.5M per jump under the hidden config's 1M minimum, value 0). The expected output is `No Good Contracts`.
- **Inconsistency:** The contract passes every stated constraint, so a spec-faithful implementation would haul it. The test assumes an unstated rule that rejects 0 m3 contracts.

#### Ship tie-break direction on EHP unstated
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "If two ships are equivalent then the tiebreaker is EHP then Name."
- **Test:** `core/max_time` and `hidden/contract_tiebreaker_same_issuer` both expect `SHIP: Rhea` over Charon. The two ships have identical speed stats and both are eligible because value is 0. Rhea has `ehp: 600000` and Charon has `ehp: 200000`.
- **Inconsistency:** The test requires higher EHP to win, but the spec does not give the direction. A name-ascending fallback alone would pick Charon.

#### LOAD ISK amount is the reward, and the start is a station rather than a system
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "`LOAD <Issuer> (id=<Contract ID>): ##.##M ISK | ...`" does not say which ISK field to print. "Start system is the system you are based out of."
- **Test:** `hidden/blockade_runner` expects `5.00M ISK`, the reward, not the 210M collateral or 1B actual_value. Every case passes a station (e.g. `"Hek VIII - Moon 12 - Boundless Creation Factory"`) as `<start>`, and the output prints UNDOCK and DOCK at that station.
- **Inconsistency:** The printed ISK field and PROFIT (the sum of rewards) are inferred, not stated. The spec also calls the start a system, while the tests always use a station and expect docking there.

---

## execution_server

### checkpoint_1

#### Joining rule for array `stdin` is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — `"stdin": [],  // optional string OR array of strings, default ""`. The spec gives no rule for turning the array into a byte stream.
- **Test:** `tests/test_checkpoint_1.py::TestHidden::test_execute_hidden[stdin_array_with_files]` — stdin `["apple", "banana", "cherry"]` piped to `awk '{print "- " $0}'` must produce `"Items:\n- apple\n- banana\n- cherry\n"`. Also `tests/test_checkpoint_6.py::TestRegression::test_31_env_whitespace_stdin` asserts `"  \n"` and `"\t\n"` appear in the output of `cat` with stdin `["  ", "\t", "  \t  "]`.
- **Inconsistency:** The tests require each array element to be written as its own newline-terminated line. Simple concatenation is an equally valid reading of the spec, and it fails these tests. (The core `with_stdin` case passes either way because `_normalize_text` strips newlines.)

#### Validation errors must be exactly 400, but the spec only says 4xx
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "**4xx** for client errors (malformed requests, invalid inputs, missing required fields)."
- **Test:** `tests/test_checkpoint_1.py::TestError::test_execute_errors` and `TestEdgeCases::test_execute_edge_errors` — `ErrorCase.expected_status: int = 400`, with `assert response.status_code == case.expected_status`.
- **Inconsistency:** A spec-faithful server that returns 422 for invalid inputs (for example a bad `timeout` type) fails these tests. In contrast, `test_error_does_not_increment_stats` and `test_invalid_json_returns_json_error` accept any 4xx.

#### `null` for optional `env`/`files` must be an error
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — `"env": {}, // optional object<string,string>, default {}` and `"files": {}, // optional object<string,string>, default {}`. The spec does not say how to treat an explicit `null`.
- **Test:** `tests/test_checkpoint_1.py::TestEdgeCases::test_execute_edge_errors[env_is_null]` and `[files_is_null]` — both expect 400.
- **Inconsistency:** Treating `null` as "absent, use the default" is a reasonable reading, and it fails these tests. The test suite is also inconsistent with itself, because `test_checkpoint_2.py` says in a comment that `track: null` is "valid (equivalent to absent)".

#### Spec examples break the spec's own rules
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "All duration values (response and stats) must be rounded to 3 decimal places", yet the examples show `"duration": 0.100231232`, `0.12422444` and `1.144224321`. Example 2 runs `echo $(cat input.txt)` but shows `"stdout": "Hello, world"` with no trailing newline. Example 3 shows `"id": "12346"`, which is not a UUIDv4.
- **Test:** `tests/test_checkpoint_1.py::TestEdgeCases::test_execute_duration_is_rounded` asserts `value == round(value, 3)`. The `with_files` case expects `"Hello, world\n"`.
- **Inconsistency:** The examples contradict the rounding rule, the UUID rule and real `echo` behavior. The tests follow the rules, not the examples.

### checkpoint_2

#### Invalid `track` must be exactly 400, but the spec only says 4xx
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "**4xx** for client errors (invalid `track` patterns, malformed requests, invalid inputs, missing required fields)."
- **Test:** `tests/test_checkpoint_2.py::TestError::test_track_validation_errors` — `ErrorCase.expected_status: int = 400`, compared with `==`.
- **Inconsistency:** A server that returns any other 4xx (such as 422) for a non-array `track` or a non-string element follows the spec but fails the test.

### checkpoint_3

#### String values for `.json` files must be written raw, not JSON-encoded
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "The `/v1/execute` endpoint now accepts structured JSON values in the `files` object. Supported file extensions: `.json`, ..." The spec does not say whether a JSON string value for a `.json` file is serialized or written as-is.
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_structured_files_extended[json_string]` — `{"str.json": "hello world"}` must produce stdout `hello world`. Meanwhile `json_null`, `json_boolean` and `json_number` expect JSON serialization (`null`, `true`, `42.5`).
- **Inconsistency:** A server that serializes every value for a `.json` file emits `"hello world"` with quotes. Normalization keeps the quote characters, so that output fails. The test encodes an unstated rule that strings are always raw text.

#### Encoding of CSV/TSV cells for nested, boolean and null values is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`.jsonl`, `.ndjson`, `.csv`, `.tsv` (valid formats are dict of columns or list of rows, columns sorted lexographically.)" The spec gives no cell-encoding rules.
- **Test:** `tests/test_checkpoint_3.py::TestCore::test_structured_files[csv_cell_types]` — expects `"[1,2,3]",false,true,,3.14,42,{},hello`. Arrays and objects must become JSON text, `null` must become an empty cell, and booleans must become `true`/`false` (lowercase only after normalization).
- **Inconsistency:** The expected encoding matches Python's `csv` module with `str()` plus the lowercasing normalizer. Other reasonable encodings fail, such as writing `null` as the text `null` or flattening arrays.

#### TSV quoting convention is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — no quoting or escaping rule for `.tsv`.
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_structured_files_extended[tsv_quoting_with_tabs]` — expects `'text\n"has\ttab"\n"has\nnewline"\n'`.
- **Inconsistency:** TSV has no standard quoting. Escaping tabs and newlines as `\t` and `\n` (the IANA/PostgreSQL convention) or stripping them are both reasonable. The test requires CSV-style double-quote wrapping.

#### YAML output style is unspecified but block style is required
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — lists `.yaml`/`.yml` as supported but gives no example or rule for YAML output.
- **Test:** `tests/test_checkpoint_3.py::TestCore::test_structured_files[yaml_data]` expects `count: 42\nenabled: true\nname: test\n`. `yaml_array` expects `- item1\n- item2\n- item3\n`.
- **Inconsistency:** Flow style (`{count: 42, enabled: true, name: test}`) is valid YAML for the same data. After normalization it becomes `{count:42,...}`, which fails. The test also assumes sorted or insertion key order, and the inputs happen to be sorted already.

#### Spec example for an empty CSV string does not follow from any stated rule
- **Severity:** low
- **Spec:** `checkpoint_3.md` — `"empty.csv": ""` gives `{ "stdout": "\n" }`. A string value is otherwise "treated as raw text", which would produce `""`.
- **Test:** No exact test. `csv_empty_array` expects `"\n"`, but normalization makes `""` and `"\n"` equivalent.
- **Inconsistency:** The example implies that a string value is CSV-serialized, which contradicts the raw-text treatment of strings that `json_string` encodes.

### checkpoint_4

#### `commands` stats fields are undefined and the example is internally wrong
- **Severity:** low
- **Spec:** `checkpoint_4.md` — `"total": 100, "ran": 84, "average": 2.381, "average_ran": 42.000`. The spec never defines `total`, `ran`, `average` or `average_ran`. With 42 runs, `average = 100/42 = 2.381` is consistent, but `average_ran` should then be `84/42 = 2.000`, not `42.000`.
- **Test:** `tests/test_checkpoint_4.py::TestCore::test_final_stats` only asserts `commands["total"] > 0`, `commands["ran"] > 0`, and that the averages are non-null.
- **Inconsistency:** The example contradicts its own arithmetic and the fields have no definition. The tests are loose enough that this does not fail a reasonable implementation.

#### Examples show `files: {}` without `track`, contradicting checkpoint 2
- **Severity:** low
- **Spec:** `checkpoint_2.md` says "Omit `files` when `track` is absent or empty." But `checkpoint_4.md` Example 5 (string command, no `track`) shows `"files": {}`, as do Examples 1, 3 and 4. `checkpoint_5.md` Examples 1 and 2 do the same.
- **Test:** `tests/test_checkpoint_4.py::_assert_string_command_response` does not check `files`. The checkpoint 2 tests accept either absent or `{}`.
- **Inconsistency:** The later examples contradict the earlier omission rule. The tests tolerate both forms.

### checkpoint_5

#### Forced (`force: true`) executions must count as cache misses
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — `"cache": {"hits": 15, "misses": 27, "hit_rate": 0.357}` and "`force` ... bypasses cache if true". The spec does not say whether a bypassed lookup counts as a miss.
- **Test:** `tests/test_checkpoint_5.py::TestCore::test_09_final_stats` — `assert cache["misses"] == 5`, where the comment lists `force_bypass` among the 5 misses. It also asserts `hits == 2`.
- **Inconsistency:** A forced run never consults the cache, so excluding it from hits and misses is a reasonable reading. That reading gives `misses == 4` and fails the test.

### checkpoint_6

#### Duplicate environment name must return 404
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — the `POST /v1/environment` section says "**4xx** for client errors (... duplicate name ...)". The `POST /v1/execute` section says "**404** when `environment` does not exist/creates duplicate environment". The error code list includes `ENVIRONMENT_EXISTS`.
- **Test:** `tests/test_checkpoint_6.py::TestCore::test_11_create_duplicate_environment` expects `_assert_error_response(response, 404, "ENVIRONMENT_EXISTS")`. `TestError::test_06_duplicate_environment_name` expects 404.
- **Inconsistency:** The environment-creation section leaves the status open, and the 404 rule sits under the execute endpoint. An implementer following the create-endpoint section would likely return 409 Conflict and fail both tests.

#### `committed: true` is required even when nothing changed
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — `"committed": true // true if snapshot was updated`.
- **Test:** `tests/test_checkpoint_6.py::TestRegression::test_02_stdin_execution` (`cat` with stdin, no writes) asserts `committed=True` with the comment "Per spec - all successful executions show committed: true". `TestHidden::test_07_execute_never_persistence` (`cat output.txt`) also asserts `committed=True`.
- **Inconsistency:** A read-only command does not update the snapshot. Under the spec's literal wording, `committed` could be `false`, but the tests require "always commit in exclusive mode".

#### Environment validation errors must be exactly 400, but the spec only says 4xx
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "**4xx** for client errors (invalid name, invalid paths, serialization failures, duplicate environment names, invalid concurrency_mode)."
- **Test:** `tests/test_checkpoint_6.py::TestError::test_07_invalid_concurrency_type`, `test_08_invalid_concurrency_value` and `test_09_invalid_environment_name` all call `_assert_error_response(response, 400)`.
- **Inconsistency:** Only the execute-endpoint errors are pinned to 400 in the spec. For `POST /v1/environment`, a spec-faithful server returning 422 fails these tests.

#### Error code for 423 is inconsistent within the spec
- **Severity:** low
- **Spec:** `checkpoint_6.md` — the error code list gives `ENVIRONMENT_IN_USE`, but Example 3 returns `"code": "ENVIRONMENT_LOCKED"`.
- **Test:** No test exercises 423 or concurrent access.
- **Inconsistency:** The spec names two different codes for the same condition. No test depends on either.

#### Spec examples contain wrong byte counts and wrong output
- **Severity:** low
- **Spec:** `checkpoint_6.md` — Example 6 gives `"setup.sh": {"written_bytes": 35}` for `"#!/bin/bash\necho 'initialized'\n"`, which is 31 bytes. Example 1 gives `config.yaml` 40 bytes, but `dsn: sqlite:///db.sqlite\nmode: full\n` is 36. It gives `seed.jsonl` 26 bytes, but the content is 18 or 20 depending on spacing. Example 7 shows `ls -la` printing `"setup.sh\n"`, which is not long-format output. Example 2 runs `jq` on a YAML file.
- **Test:** The tests use correct byte counts, for example `"initial state"` gives 13 and `"default mode test"` gives 17.
- **Inconsistency:** The examples are internally wrong and could mislead an implementer about how `written_bytes` is computed. The tests themselves are consistent.

---

## file_backup

### checkpoint_1

#### Relative `--mount mount` is never resolved to the test's tmp dir
- **Severity:** high
- **Spec:** `checkpoint_1.md` — "`--mount`: Path to the location where files are mounted. This should be treated as `mount://` root."
- **Test:** `tests/test_checkpoint_1.py::test_hidden_cases` for `hidden/glob_case_sensitive`, `hidden/glob_character_class`, `hidden/glob_doublestar_crosses_dirs`, `hidden/glob_question_mark`. These pass `--mount mount` and write files to `tmp_path/mount/...`. `run_case` only rewrites a token if it is in `input_paths`, which holds `mount/file.txt` etc. but never `mount`. The subprocess runs with no `cwd`, so `mount` resolves against pytest's working directory.
- **Inconsistency:** The solution receives a mount path that does not hold the case files, so it cannot emit the expected `FILE_*` events. No implementation can pass these four cases. Checkpoints 2–4 avoid this because `copy_case_files` adds directory names to `input_paths`. Checkpoint 1's `run_case` does not call it.

#### `now_local` is the trigger time, not `--now`
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`JOB_ELIGIBLE` (job is due; `now_local` is ISO 8601 with timezone: `Z` or `±HH:MM`)". Every spec example has `--now` equal to the trigger time.
- **Test:** `core/daily_due_within_duration_no_select` (`--now 2025-09-10T02:00:00Z`, `at: 03:30`) expects `"now_local":"2025-09-10T03:30:00Z"`. `hidden/timezone_non_utc`, `hidden/weekly_wrong_day` and `hidden/once_due` work the same way.
- **Inconsistency:** The field name and the spec suggest `--now` rendered in local time. The tests require the job's trigger instant instead, and the spec never says so.

#### One job runs once per trigger inside the window
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "A job is **due** if its trigger time falls within the window…" and "Sort due jobs by `id` ascending before execution."
- **Test:** `hidden/daily_multi_trigger` expects three full `JOB_ELIGIBLE`…`JOB_COMPLETED` runs of `daily-backup` (one each on 09-08, 09-09 and 09-10). `hidden/weekly_multi_trigger` expects two runs.
- **Inconsistency:** The spec talks about a job being "due", which reads as a yes/no property that leads to one run. The tests require one run per trigger occurrence. The spec also never says how to order several triggers of several jobs (by time first or by id first).

#### `**/` must match zero directories
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "`**` may cross `/`."
- **Test:** `hidden/glob_doublestar_crosses_dirs` expects `a.log` (a root-level file) to be excluded by `**/*.log`. `core/daily_due_within_duration_no_select` and `core/multiple_jobs_sorting` expect `**/*` to exclude root files `M.py`, `N.py` and `O.md`.
- **Inconsistency:** The spec does not say that `**/` can match an empty prefix. A literal translation (`**/` → `.*/`) would not match root-level files.

#### Error behavior is untested against any spec text
- **Severity:** low
- **Spec:** not specified. Checkpoint 1 defines no error handling, exit codes or error output.
- **Test:** `tests/test_checkpoint_1.py::test_error_cases` asserts `returncode != 0` for invalid YAML, a missing `at`, and an invalid timezone. The case files also record `status_code: 4` and `stderr: ERROR:E_SCHEMA:.*`, but the test does not check them.
- **Inconsistency:** Rejecting these inputs is a reasonable inference. Still, the spec states no failure contract, and the case data hints at an exit code and stderr format that appear nowhere in the spec.

### checkpoint_2

#### `verify` JOB_COMPLETED must omit `total_size`, but the spec says verify output matches full's
- **Severity:** high
- **Spec:** `checkpoint_2.md` — the full example ends with `{"event":"JOB_COMPLETED",...,"selected":3,"excluded":8,"total_size":0}`, followed by "For `verify` strategy, output is identical except: `STRATEGY_SELECTED` has `"kind":"verify"`; `FILE_BACKED_UP` events become `FILE_VERIFIED` events".
- **Test:** `core/verify` expects `{"event":"JOB_COMPLETED","job_id":"daily-home","selected":3,"excluded":8}`, with no `total_size`. `hidden/verify_*`, `hidden/multi_strategy_jobs` and `hidden/strategy_sorting` expect the same. `assert_events_match` requires dict equality.
- **Inconsistency:** A spec-faithful verify job emits `total_size` and fails the exact-match check. More broadly, the spec says these fields "may" appear, but the tests require an exact per-strategy field set: `total_size` for full, `packs`+`total_size` for pack (including `packs:0,total_size:0`), and neither for verify or no strategy.

#### Spec pack example finalizes an oversized pack early; tests finalize it late
- **Severity:** high
- **Spec:** `checkpoint_2.md` Example 2 emits `FILE_PACKED ... pack_id 3, file4` → `PACK_CREATED pack-3.tar` → `FILE_SELECTED file5`.
- **Test:** `core/pack/expected.jsonl` emits `FILE_PACKED pack_id 3 file4` → `FILE_SELECTED file5` → `PACK_CREATED pack-3.tar`. `hidden/pack_tiny_max` and `hidden/pack_single_large_file` follow the same late pattern.
- **Inconsistency:** The spec example closes a pack as soon as one oversized file fills it. The tests close it only when the next file arrives. An implementation that copies the example's ordering fails `core/pack`.

#### Spec pack checksums differ from the test for the same scenario; tar entry name unspecified
- **Severity:** medium
- **Spec:** `checkpoint_2.md` Example 2 uses the same job id, `max_pack_bytes: 32` and file sizes as `core/pack`, and gives `pack-1` checksum `sha256:026f0c84…`, `pack-2` `dd8b4fcf…`, `pack-3` `57eea783…`, `pack-4` `4c898b0c…`. The tar requirements list format and metadata but not the member name (basename vs. relative path) or member order.
- **Test:** `core/pack` expects `665fd30d…`, `291adbde…`, `66442570…`, `35020dda…`.
- **Inconsistency:** Every pack checksum differs between the spec example and the test, even though the example mirrors the test case. At least one set is wrong, unless the example's file contents differ (the spec gives sizes only). The arcname that decides the checksum is also never stated.

#### Spec example sizes and checksums do not match the stated `files` tree
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "Assume the same `files` directory from checkpoint 1." The example shows `A/B/C/D.py` with `"size":0` and the empty-file SHA-256, and `"total_size":0`.
- **Test:** `core/full` expects `"size":6107,"checksum":"sha256:2135213d…"` and `"total_size":32740`.
- **Inconsistency:** The example output contradicts the file tree it claims to use. A real implementation matches the test, but the example misleads.

#### Spec intro mentions a dry-run strategy that does not exist
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "jobs can now perform full backups, create tar archives, verify files, or dry-run", while `kind` is "one of: full | pack | verify".
- **Test:** `hidden/strategy_sorting` names a job `beta-dry` but gives it `kind: verify`.
- **Inconsistency:** The spec advertises a dry-run mode that is never defined or tested.

### checkpoint_3

#### Relative `--backup backup` is not resolved when the case has no backup fixture
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`--backup`: Path to the backup destination directory (It may not already exist)."
- **Test:** `tests/test_checkpoint_3.py::run_case` adds `backup` to `input_paths` only when `materialize_backup` finds a `backup/` folder. `core/empy_destination` and every hidden case (`partial_unchanged`, `full_single_changed`, `dest_extra_files`, `verify_partial_unchanged`, …) have none, so `--backup backup` resolves against pytest's working directory, not `tmp_path`. All of these expect no `DEST_STATE_LOADED` and `dest_state_files:0`.
- **Inconsistency:** Full backups write real files into `<cwd>/backup/...`. A rerun, or a solution workspace that already holds a `backup/` folder, makes a correct implementation emit `DEST_STATE_LOADED` and fail. Case names such as `partial_unchanged` and `dest_extra_files` also suggest that intended fixtures are missing, since the expected output shows a fully empty destination.

#### Per-strategy JOB_COMPLETED field sets are unstated
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`JOB_COMPLETED` may include additional fields: `files_skipped_unchanged`, `dest_state_files`."
- **Test:** `core/full_desto`, `hidden/verify_*` and `hidden/multi_jobs_different_dest` (beta-job) expect verify jobs to include `files_skipped_unchanged` and `dest_state_files` but not `total_size`. Full jobs must include all three. Matching is exact.
- **Inconsistency:** The spec says "may", yet the tests require a specific set per strategy. This carries over the checkpoint 2 verify/`total_size` conflict.

### checkpoint_4

#### Excluded files are emitted before selected files, breaking lexicographic order
- **Severity:** high
- **Spec:** `checkpoint_1.md` (still in force; checkpoint 4 says "All other events from checkpoints 1-3 remain unchanged") — "For each job, process files in the source directory tree in lexicographic order by full relative path."
- **Test:** `hidden/exclusions_with_packs` expects `FILE_EXCLUDED C`, `FILE_EXCLUDED E`, then `FILE_SELECTED A`, `B`, `D`. `hidden/repack_after_exclusion` expects `FILE_EXCLUDED B` before `FILE_SELECTED A`.
- **Inconsistency:** A spec-faithful implementation interleaves events as A, B(excl), C, D, E. These expectations put all exclusions first, which contradicts the ordering rule and every earlier checkpoint's expected output.

#### Spec "all unchanged" example emits PACK_UNCHANGED before the next FILE_SELECTED; tests emit it after
- **Severity:** high
- **Spec:** `checkpoint_4.md` "All Files Unchanged" example: `PACK_SKIP_UNCHANGED B` → `PACK_UNCHANGED pack-1.tar` → `FILE_SELECTED C`.
- **Test:** `core/no_changes/expected.jsonl` has `PACK_SKIP_UNCHANGED B` → `FILE_SELECTED C` → `PACK_UNCHANGED pack-1.tar` → `PACK_SKIP_UNCHANGED C`. Pack-2 follows the same pattern.
- **Inconsistency:** The example contradicts the test. It also contradicts the spec's own "Some Files Changed" example, where `PACK_UPDATED pack-1.tar` comes after `FILE_SELECTED C`. An implementation that follows the unchanged example fails `no_changes`.

#### Hidden "incremental" cases have no destination fixtures and use an unresolved relative `--backup`
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — pack strategy reads existing `pack-N.tar` files from `<destination>/<job_id>/`.
- **Test:** None of the hidden cases (`mixed_changes`, `single_file_changed`, `all_files_removed`, `multiple_packs_unchanged`, `pack_size_decreased`, …) contain a `backup/` folder. `--backup backup` therefore stays relative to pytest's working directory, and every expectation is a first-run output (`PACK_CREATED`, no `PACK_LOADED`).
- **Inconsistency:** Pack runs write tars into `<cwd>/backup/<job_id>/`, so any rerun or pre-existing `backup/` folder in the workspace produces `PACK_LOADED` and `PACK_SKIP_UNCHANGED` events and fails a correct implementation. The case names describe incremental scenarios that the data never sets up.

#### Test fixture tars are not built in the spec's GNU format
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "Format: GNU tar format (`tarfile.GNU_FORMAT`)".
- **Test:** `conftest.py::create_pack_tar` calls `tarfile.open(fileobj=buf, mode="w")` with the default format. `core/no_changes` loads pack-3 (D, E) with checksum `faec5fef…`, while a freshly built D+E pack (`core/empty_desto`) has `9c3d32b6…`.
- **Inconsistency:** Existing packs never match a spec-built pack byte-for-byte. An implementation that decides `PACK_UNCHANGED` by comparing the rebuilt tar's checksum with the loaded one would wrongly emit `PACK_UPDATED`. Only per-file hash comparison passes, and the spec only implies that ("Packs with all unchanged files").

---

## file_merger

### checkpoint_1

#### Strict inference treats `1` and `true` as the same type
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`strict` (default): infer types based on observed values; columns with conflicting types across files fall back to `string`"; "`bool` includes `1`/`0` along with standard values"; "Type priority: `timestamp` > `date` > `bool` > `int` > `float` > `string`"
- **Test:** `tests/data/checkpoint_1/spec_correct/cross_family_coercion.yaml` — A.csv has `mixed_bool_int: '1'`, B.csv has `'true'`; expected `mixed_bool_int: true` for both rows.
- **Inconsistency:** If `1` is inferred as `int` in A and `true` as `bool` in B, the strict rule says the conflict falls back to `string` and the output is `1`,`true`, which the comparator types as strings and rejects. The test only passes if `1` is inferred as `bool` by the priority list, which is one reading of an ambiguous rule.

#### "Standard" bool values exclude `yes`
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`bool` includes `1`/`0` along with standard values"
- **Test:** `tests/data/checkpoint_1/spec_errors/bool_nonstandard_strict.yaml` — value `yes` cast to `bool` with `--on-type-error fail`; expects a non-zero exit.
- **Inconsistency:** The spec never lists the "standard" bool spellings. Many parsers accept `yes`/`no`, and an implementation that does exits 0 and fails this test.

#### Fractional-second timestamp output format is unstated
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`timestamp` normalized to UTC with `Z` (e.g., `2024-07-01T12:00:00Z`)"; no rule for fractional seconds.
- **Test:** `tests/data/checkpoint_1/spec_correct/type_parsing_edgecases.yaml` expects `'2024-07-01T12:00:00.123456Z'`; `hidden/timestamp_microseconds.yaml` expects `.123456Z`, `.000001Z`, `.999999Z`. String equality is used.
- **Inconsistency:** The spec's only example has no fraction, so truncating to seconds or emitting milliseconds is a plausible reading. The tests require six-digit microseconds preserved before `Z`.

#### CSV test inputs use CRLF line endings
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Delimiter is comma (`,`); line ending `\n`"
- **Test:** `tests/conftest.py::_write_csv_like` — writes every `file_type: csv` list input with `csv.DictWriter` on a `newline=""` handle, so rows end in `\r\n`.
- **Inconsistency:** The spec promises `\n` input, but most CSV inputs end in `\r\n`. A standard CSV reader copes, but a hand-rolled `\n` splitter leaves `\r` in the last column and fails.

#### `output_stdout` case never checks stdout
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "If `--output -`: write to stdout"
- **Test:** `tests/data/checkpoint_1/spec_correct/output_stdout.yaml` puts expectations under `expected.stdout`; `conftest.py::assert_case_matches` reads only `expected.files` and the exit code.
- **Inconsistency:** Any implementation that exits 0 passes, whatever it writes to stdout. The test cannot detect a wrong or missing stdout result.

#### Comparator re-sorts rows, so sort-order tests check nothing about ordering
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "sorted globally by the key(s)"; "`--desc` applies to all keys"; "Nulls always compare less than non-null values ... (first in ascending, last in descending)"
- **Test:** `tests/conftest.py::normalize_csv_rows` re-sorts both actual and expected rows by `id`, or by the first column name, before comparing. This applies to `null_ordering.yaml`, `null_ordering_desc.yaml`, `single_key_sort.yaml`, `hidden/composite_key_*.yaml`, and the checkpoint 3 partition sort cases.
- **Inconsistency:** Cases written to assert ordering pass for unsorted output. Only the relative order of rows with equal `id` survives the comparison.

### checkpoint_2

#### TSV inputs have CRLF endings despite "no quoting, `\n` line endings"
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "**TSV**: delimiter is tab (`\t`), no quoting, header row required, `\n` line endings"
- **Test:** `tests/data/checkpoint_2/hidden/tsv_empty_fields.yaml`, `tsv_whitespace_values.yaml`, `tsv_gzip.yaml`, `unicode_tsv.yaml`, and the TSV files in several spec_correct cases are written by `csv.DictWriter(delimiter="\t")`, so rows end in `\r\n`. `tsv_whitespace_values` expects the last column to be exactly `'trailing space '`, and `tsv_empty_fields` expects an empty last column to be null.
- **Inconsistency:** A spec-faithful TSV reader that splits on `\n` and `\t` keeps `\r` in the last field (`Boston\r`, and `\r` instead of empty). Those tests then fail. Passing requires stripping `\r` specifically, since a general whitespace strip breaks `'trailing space '`.

#### Default `authoritative` strategy vs. typed JSONL int against CSV float
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`--schema-strategy=authoritative` (default): prefer typed sources in precedence order"; "For JSONL numbers, prefer `int` if integer and within range"
- **Test:** `tests/data/checkpoint_2/spec_correct/jsonl_nulls_loose.yaml` (JSONL `amount: 1`, CSV `'2.5'`) expects float `2.5`; `hidden/cross_file_type_inference.yaml` (JSONL `10`, CSV `2.5`, `3.7`) expects floats.
- **Inconsistency:** Under the default authoritative strategy, the typed JSONL source says `int`, so preferring it would make `2.5` fail to cast and become null under `coerce-null`. The tests expect float widening. That outcome relies on `--infer loose` overriding the strategy, and the spec never defines how the two interact or what the "precedence order" is.

### checkpoint_3

#### Bool partition directory spelling is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Values derived after casting to resolved schema types". No checkpoint specifies how `bool` values are rendered.
- **Test:** `tests/data/checkpoint_3/hidden/partition_typed_bool.yaml` — expects directories `out/active=false/` and `out/active=true/`.
- **Inconsistency:** Cell comparisons accept `true`, `True`, or `1`, but directory names are exact paths. An implementation that renders bools as `True` or `1` writes `active=True` or `active=1`, and the test finds no file.

#### Missing partition column must error, but spec says missing values go to `_null`
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Null (missing) partition values use literal `_null`". The spec gives no error for a partition column absent from the schema.
- **Test:** `tests/data/checkpoint_3/spec_errors/missing_partition_col.yaml` — `--partition-by city` where no input has `city`; expects status 3 (`ERR 3 key column "city" not present in resolved schema`).
- **Inconsistency:** The key-column rule says nothing about partition columns. A reasonable implementation treats every row's `city` as missing, writes `out/city=_null/part-00000.csv`, and exits 0, which fails this test.

#### Zero shard limits must error, though `--max-bytes-per-file 0` is satisfiable
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "if single row alone exceeds INT, place that row in file by itself (allowed to exceed limit)". The spec gives no validation rule for 0.
- **Test:** `tests/data/checkpoint_3/spec_errors/invalid_bytes_zero.yaml` (expects status 2) and `invalid_rows_zero.yaml` (expects status 2).
- **Inconsistency:** With `--max-bytes-per-file 0`, the single-row exception gives a well-defined output (one row per file), so a spec-faithful tool can succeed. The rows=0 case is more defensible as an error, but it is also unstated.

### checkpoint_4

#### Float formatting inside canonical JSON is unstated
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "serialize nested value as canonical JSON: Minified (no spaces), UTF-8, RFC 8259 JSON escaping ...". The spec has no rule for number formatting.
- **Test:** `tests/data/checkpoint_4/correct_nested/deep_nesting_mixed.yaml` expects `"price":10.0`, `"price":15.0`, `"price":25.0`; `correct_aliases/case2.yaml` expects `[{"qty":2.0}]`. Nested JSON cells are compared as exact strings.
- **Inconsistency:** "Canonical JSON" commonly means RFC 8785 / JCS, which writes `10` and `2`. Only Python-style float repr (`10.0`) passes.

#### Partition directory name for field paths, and percent-encoding of the column part
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`<col1>=<val1>/...`; Apply percent-encoding of UTF-8 bytes for characters outside `[A-Za-z0-9._-]`". `checkpoint_4.md` lets `--partition-by` accept field paths but never says what the segment name is.
- **Test:** `tests/data/checkpoint_4/correct_partition_nested/partition_by_map_value.yaml` expects `out/attrs["region"]=east/part-00000.csv`; `partition_by_struct_field.yaml` expects `out/user.country=CA/...`; `partition_by_array_element.yaml` expects `out/items.0.category=books/...`.
- **Inconsistency:** The tests require the raw path text, with `[`, `"`, and `]` unencoded, as the segment name. Applying the checkpoint 3 encoding to the whole segment gives `attrs%5B%22region%22%5D=east`. Using the leaf name gives `country=CA`. Both are plausible readings, and both fail.

#### Unquoted map lookup must be a syntax error
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "map lookups with bracketed string keys"; "Map lookups with `["key"]` read value by exact key"
- **Test:** `tests/data/checkpoint_4/errors/map_lookup_no_quotes.yaml` — `--key attrs[country]`; expects status 2 (`invalid key path syntax`).
- **Inconsistency:** The spec shows only the quoted form and never says the unquoted form is invalid. A lenient parser that accepts `attrs[country]` exits 0 and fails.

#### Object-form `list` key treated as an alias
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "`list<T>`→`array<T>`". The schema shape uses object keys `struct`/`array`/`map`.
- **Test:** `tests/data/checkpoint_4/correct_aliases/case1.yaml` and `case2.yaml` (core) use `type: {list: {element: ...}}`.
- **Inconsistency:** The alias is documented only in the string form `list<T>`. The tests also require the alias to apply to the object key `list`, which is a reasonable but unstated extension.

#### Expected files contradict spec header order and null literal (masked by comparator)
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Columns in output header must match the resolved schema order"; "Missing values emitted as the null literal (default empty string)"
- **Test:** `tests/data/checkpoint_4/correct_aliases/mixed_case.yaml` expects header `active,id,name,score` (schema order is `id,name,score,active`); `correct_nested/empty_map.yaml` expects `attrs,id,name`; `correct_partition_nested/partition_by_array_element.yaml` and `partition_by_map_value.yaml` expect alphabetical headers; `correct_nested/null_vs_empty.yaml` expects the literal text `null` for null cells.
- **Inconsistency:** These expected files are wrong under the spec. They pass only because the comparator ignores column order and treats `null` as a null alias. Anyone reading them as the reference output is misled.

---

## file_query_tool

### checkpoint_1

#### Exact string comparison requires unstated decimal formatting of float sums
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — not specified. The spec gives no rounding or number-formatting rule; it only shows example output such as `| 33 | 108.96 | Osmond |` and `| 19 | 54.97 | Darryl |`.
- **Test:** `tests/data/checkpoint_1/core/join.yaml` and `sorted_join.yaml` expect `108.96` and `54.97`; `functionality/join_with_aggregate.yaml` expects `263.15`. The expected value is a markdown string, so `helpers.assert_rows_equal` compares strings exactly (no `isclose`).
- **Inconsistency:** Naive float summation of the CSV prices yields `108.95999999999998`, `54.970000000000006` and `263.15000000000003`, which fail the exact string match. Fixed 2-decimal formatting does not rescue it either, because `checkpoint_2/edge_cases/cross_type_join.json` expects `29.5`, not `29.50`. An implementer must guess decimal arithmetic or rounding with trailing-zero stripping.

#### `IN (...)` operator used but not in the supported operator list
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Operators: `AND`, `OR`, `NOT`. Comparisons: `=`, `!=`, `<`, `<=`, `>`, `>=`. `Like` is supported for string columns."
- **Test:** `tests/data/checkpoint_1/functionality/column_alias.yaml` and `order_by_multiple.yaml` use `WHERE country IN ('AR', 'CH')`.
- **Inconsistency:** The spec lists the operators exhaustively and leaves out `IN`, yet two functionality tests need it. A solution that implements exactly the listed grammar fails both cases.

#### `DISTINCT` used in core test but absent from the grammar
- **Severity:** low
- **Spec:** `checkpoint_1.md` — the grammar is `SELECT select_list FROM ...` with no `DISTINCT`, but the first example query is `SELECT DISTINCT country FROM users ...`.
- **Test:** `tests/data/checkpoint_1/core/basic.yaml` — `SELECT DISTINCT country FROM users WHERE users.job LIKE '%Assistant%'`, expecting `AR`, `FR`.
- **Inconsistency:** The formal grammar and the example disagree. The test follows the example, so it can be inferred, but the grammar alone would not admit the query.

#### Table alias without `AS` not covered by the grammar
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "FROM table_ref [AS alias]" and "JOIN table_ref [AS alias]".
- **Test:** `functionality/join_with_aggregate.yaml`, `left_join.yaml`, `right_join.yaml`, `table_alias.yaml` use `FROM users u ... JOIN payments.pampas p`.
- **Inconsistency:** The grammar makes `AS` mandatory when an alias appears, but the tests use implicit aliases. This is common SQL, so the risk is small.

#### Spec example CSV header does not match the SELECT alias
- **Severity:** low
- **Spec:** `checkpoint_1.md` — the query selects `sum(p.price) as spent`, and the spec says "Always use the same column order as the `SELECT` list", but the example `out.csv` header is `id,price,first_name`.
- **Test:** not tested (`--out` is never exercised).
- **Inconsistency:** The example output file names the column `price` when the alias is `spent`, so the example breaks its own rule. A spec-faithful implementation would write `id,spent,first_name`.

### checkpoint_2

#### JSON file layout in tests contradicts the spec's JSON example
- **Severity:** high
- **Spec:** `checkpoint_2.md` — the only JSON example is column-oriented: `{"name":["A","B",null], "country":["AR",null,"AR"]}`.
- **Test:** every JSON input is an array of row objects, e.g. `tests/data/checkpoint_2/edge_cases/json_null_values.json` writes `test_data/data.json` as `[{"name": "A", "country": "AR"}, {"name": "B", "country": null}, ...]`. The core cases `users-json_payments-json.json`, `users-json-gz_payments-json-gz.json`, `users-csv_payments-json-gz.json` and others do the same.
- **Inconsistency:** An implementation that parses the column-oriented layout the spec shows will misread every JSON test file. The `json_null_values` case reproduces the spec example's data but in the opposite layout.

#### Row order when same-named files of different formats are merged is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "If two files have the same name but different suffixes/compressions, your code must check that they have the _exact_ same columns." The spec never says the files are concatenated or in what order. The only hint is the `SELECT DISTINCT car FROM users LIMIT 1` → `Chevy` example, which implies CSV before Parquet.
- **Test:** `tests/data/checkpoint_2/order_edges/*.json` and `split_data/*.json` run `SELECT car FROM <t> LIMIT 1` with `ignore_order=False`. `split-json-tsv` expects the `.json` rows first, and `split-jsonl-json` expects the `.json` rows before the `.jsonl` rows (`Ford`).
- **Inconsistency:** The tests encode an alphabetical-by-suffix order (`csv` < `json` < `jsonl` < `parquet` < `tsv`) that the spec never states. Directory-listing order or format-priority order would fail these cases.

#### Outer `ORDER BY` NULL placement asserted before it is specified
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — not specified. The NULLS-last rule appears only in `checkpoint_4.md`, and only "Within `ORDER BY`" of a window spec.
- **Test:** `tests/data/checkpoint_2/edge_cases/json_null_values.json` — `SELECT name, country FROM data ORDER BY name` expects rows `A`, `B`, `NULL` in that order (`ignore_order=False`).
- **Inconsistency:** The test requires NULLs to sort last in an ascending outer `ORDER BY`. Many engines (SQLite, for example) sort NULLs first in ascending order, and nothing in checkpoints 1–2 settles which way to go.

#### Multiple JOINs in one query exceed the grammar
- **Severity:** low
- **Spec:** `checkpoint_1.md` grammar allows a single optional `[{INNER|LEFT|RIGHT|FULL} JOIN table_ref [AS alias] ON equality_predicate]`, and `checkpoint_2.md` does not extend it.
- **Test:** `tests/data/checkpoint_2/edge_cases/cross_type_join.json` — `FROM users AS u INNER JOIN orders AS o ON ... LEFT JOIN regions.currency AS r ON ...`.
- **Inconsistency:** The test needs two chained joins, but the grammar permits at most one.

### checkpoint_3

#### Headerless empty shard file conflicts with the "invalid file" rule
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "A file is invalid if it does not have a header." `checkpoint_3.md` lists `shard-0002.csv (empty)` in its example and expects success.
- **Test:** `tests/data/checkpoint_3/core/basic.json` and `core/multiple_sharded.json` write `test_data/u_z_/shard-0002.csv` with content `[]`, which `write_delimited_file` turns into a zero-byte file. The file is matched by the `--sharded` glob and also sits inside `--data test_data`, where it would load as table `u_z_.shard-0002`. Both cases expect exit 0 and the full result.
- **Inconsistency:** Under checkpoint 1's rule this file is invalid, but the test needs it silently skipped, both as a shard and as a stray table in `--data`. The spec never says how to treat an invalid file (error or ignore), so a solution that rejects invalid files fails the core cases.

#### Bare `JOIN` keyword not in grammar
- **Severity:** low
- **Spec:** `checkpoint_1.md` — `[{INNER|LEFT|RIGHT|FULL} JOIN ...]`, which requires a join type.
- **Test:** `tests/data/checkpoint_3/functionality/multiple_sharded.json` — `FROM orders o JOIN products p ON ...`. The checkpoint 5 spec examples and tests also use bare `JOIN`.
- **Inconsistency:** The grammar requires an explicit join type, but the tests use a bare `JOIN`. This is standard SQL, so the risk is small.

### checkpoint_4

#### Example 4 uses an unlisted frame and has order-dependent values
- **Severity:** low
- **Spec:** `checkpoint_4.md` — the supported frame list contains only the four `UNBOUNDED PRECEDING` / `CURRENT ROW` forms, but Example 4 uses `AVG(sales) OVER (PARTITION BY region ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING)` with no window `ORDER BY`. It then shows `EU 1200 → 1050`, `900 → 966.67`, `800 → 850`.
- **Test:** not tested.
- **Inconsistency:** The frame is outside the supported list. The values shown also only hold if rows are taken in `sales DESC` order. In file order (800, 1200, 900), the averages come out as 1000, 966.67 and 1050 for the 800, 1200 and 900 rows.

#### Example 2 row order matches no defined order
- **Severity:** low
- **Spec:** `checkpoint_4.md` — Example 2 (`SUM(sales) OVER ()` with no outer `ORDER BY`) shows rows `EU, EU, NA, NA, NA, EU`, while `data/sales.csv` lists `NA, NA, EU, EU, NA, EU`.
- **Test:** not tested.
- **Inconsistency:** The example output follows neither file order nor any sort, so it gives no usable guidance about the order of unsorted output.

#### Error-code table extends a scheme that was never defined
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "Extend error handling to include: | **3** | **WINDOW_ERROR** | ...". Checkpoints 1–3 define no error codes, groups or output format.
- **Test:** no error cases exist.
- **Inconsistency:** The spec refers to an earlier error scheme (codes 1–2) that does not exist, and it never says how errors are reported. The same problem applies to codes 4–5 in checkpoint 5.

### checkpoint_5

#### Example 2 (high-earning managers) omits Bob; test includes him
- **Severity:** high
- **Spec:** `checkpoint_5.md` — Example 2 shows only `Alice|Engineering|120000` and `Frank|Sales|110000`.
- **Test:** `tests/data/checkpoint_5/core/high_earning_manager.json` — the same query expects `Alice 120000`, `Frank 110000`, `Bob 90000`.
- **Inconsistency:** Bob (id 2, salary 90000 > 85000) manages David, so correct SQL includes him and the test is right. The spec example is wrong, and an implementer who tunes to the example will fail a core test.

#### Example 6 (EXISTS) lists Charlie instead of David; test lists David
- **Severity:** high
- **Spec:** `checkpoint_5.md` — Example 6 shows `Alice`, `Bob`, `Charlie`, `Frank`.
- **Test:** `tests/data/checkpoint_5/core/exists_subqueries.json` — expects `Alice`, `Bob`, `David`, `Frank`.
- **Inconsistency:** The managers in the data are ids 1, 2, 4 and 6 (Alice, Bob, David, Frank), and Charlie (id 3) manages nobody. The test is correct and the spec example is wrong.

#### Correlated-subquery AVG formatting: spec shows `94000.0`, test requires `94000`
- **Severity:** high
- **Spec:** `checkpoint_5.md` — Example 5 output shows `dept_avg` as `94000.0` and `85000.0`. Example 4 shows `company_avg` as `90625`.
- **Test:** `tests/data/checkpoint_5/hidden/correlated_subqueries.json` expects `| 94000 |` and `| 85000 |`. The expected value is a markdown string, so the comparison is exact.
- **Inconsistency:** Output matching the spec's Example 5 (`94000.0`) fails the string comparison. The spec is also inconsistent with itself about whether integral AVG results print with `.0`. The tests (`nested_structures`, `performance_test`, `people_earning_more`) consistently require no trailing `.0`.

#### Literal `NULL` text in CSV must be read as SQL NULL
- **Severity:** medium
- **Spec:** `checkpoint_5.md` shows `employees.csv` as a markdown table with `NULL` in `manager_id`. Checkpoint 1 only says "Use `NULL` when printing Null values" and its data represents nulls as empty cells.
- **Test:** `tests/data/checkpoint_5/data.json` writes `manager_id` as the literal string `"NULL"`. `core/level.json` and `hidden/hierarchy.json` depend on `WHERE manager_id IS NULL` matching those rows.
- **Inconsistency:** No checkpoint says that the four-character string `NULL` in a CSV cell is a null value. Checkpoint 1 establishes empty cells as nulls and mentions `NULL` only for output. An implementation that reads `"NULL"` as text gets an empty recursive anchor and fails the core `level` case.

---

## forge

### checkpoint_1

#### Tests rewrite an unspecified on-disk store file (`blueprints.json`)
- **Severity:** high
- **Spec:** `checkpoint_1.md` — "Forge persists all state to a local data directory". The spec never names a file or a storage format.
- **Test:** `tests/test_checkpoint_1.py::test_blueprint_list_name_tiebreak_when_created_at_collides` and `::test_blueprint_list_uuid_tiebreak_when_created_at_and_name_collide` — `store_path = data_dir / "blueprints.json"; stored = json.loads(store_path.read_text()); for row in stored: ... row["created_at"] = shared_timestamp` and then write the file back.
- **Inconsistency:** The tests assume blueprints live in `<data-dir>/blueprints.json` as a flat JSON array of row objects with `uuid`, `created_at`, and `name` keys. A spec-faithful solution that uses any other file name or layout (SQLite, one file per resource, a combined `state.json`, a dict keyed by uuid) crashes the test on read or index. Those solutions then fail both tie-break tests.

#### Exact validation message wording asserted
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`name` must be present and a non-empty string." / "`requirement_sets` must be present and a non-empty array." It also says "the detail describes the failing constraints" but gives no message text.
- **Test:** `tests/test_checkpoint_1.py::test_create_rejects_empty_name_string` — `detail_contains="name must be a non-empty string"`. `::test_create_rejects_empty_requirement_sets` — `detail_contains="requirement_sets must be a non-empty array"`.
- **Inconsistency:** The spec never defines the message strings. A detail copied word for word from the spec ("name must be present and a non-empty string") does not contain the asserted substring. Every other validation test checks only for the field name.

#### Success-path test marked as error
- **Severity:** low
- **Spec:** not specified (marker semantics)
- **Test:** `tests/test_checkpoint_1.py::test_blueprint_get_and_delete_single_uuid` is decorated `@pytest.mark.error`. Most of its assertions cover successful `get` and `delete` (`deleted == {"deleted": 1}`), and only the final check is a not_found.
- **Inconsistency:** The test covers core get/delete success behavior, but the marker files it in the ERROR group, so it is mis-weighted under the pass policies.

### checkpoint_2

#### not_found detail contents unspecified for allocations
- **Severity:** low
- **Spec:** `checkpoint_2.md` — the error table lists only "`not_found` | Blueprint name does not exist during create" and "Allocation UUID does not exist during get". It gives no detail requirement.
- **Test:** `tests/test_checkpoint_2.py::test_allocation_create_unknown_blueprint_not_found` — `detail_contains="missing-blueprint"`. `::test_allocation_get_unknown_uuid_not_found` — `detail_contains=missing`.
- **Inconsistency:** Checkpoint 1 requires the identifier in the detail only for blueprint get/delete. Carrying that rule over to allocations is a reasonable guess, but checkpoint 2 does not state it.

#### Malformed allocation UUID must be not_found
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "`not_found` | Allocation UUID does not exist during get". The spec says nothing about malformed identifiers.
- **Test:** `tests/test_checkpoint_2.py::test_allocation_get_malformed_uuid_returns_not_found` — `allocation get not-a-valid-uuid` → `not_found` with the input in the detail.
- **Inconsistency:** An implementation that format-checks the argument and returns `validation_error` (the category checkpoint 1 uses for "format ... constraints") fails. The test encodes one reading.

### checkpoint_3

#### Detail contents for delete-mode, invalid_operation, and duplicate_assignment errors unspecified
- **Severity:** low
- **Spec:** `checkpoint_3.md` — the error tables give categories only ("Neither `--assignment` nor `--ids` provided, or both provided"; "An operation value is not `\"add\"` and not `\"remove\"`"; "Target `assignment_id` has existing bound allocations").
- **Test:** `tests/test_checkpoint_3.py::test_delete_requires_exactly_one_mode_flag` — the detail must contain both `"--assignment"` and `"--ids"`. `::test_bind_invalid_op_reports_bad_value` / `::test_invalid_op_*` — the detail must contain the bad op value (`"invalid-op"`, `"bad-op"`, `"not-an-op"`). `::test_bind_duplicate_assignment_guard` / `::test_duplicate_guard_blocks_mixed_ops` — `detail_contains=assignment_id`.
- **Inconsistency:** The spec never says what these details must include. A spec-faithful detail such as "exactly one delete mode required" or "invalid operation" fails.

### checkpoint_4

#### Tests rewrite an unspecified on-disk store file (`units.json`)
- **Severity:** high
- **Spec:** `checkpoint_4.md` — does not describe persistence. Checkpoint 1 says only "persists all state to a local data directory".
- **Test:** `tests/test_checkpoint_4.py::test_list_order_tiebreaks` and `::test_list_order_created_at_ascending` — `store_path = data_dir / "units.json"; stored = json.loads(...); for row in stored: ... row["created_at"] = ...`
- **Inconsistency:** The tests assume units live in `<data-dir>/units.json` as a flat JSON array of row dicts. Any other spec-compliant storage layout fails both ordering tests. Neither test can observe the ordering rule without that layout.

### checkpoint_5

#### Ledger output ordering asserted but not specified
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Returns the set of capabilities currently available across all active units as a JSON array of unique strings." No ordering is given. Sorting is specified only for the per-unit `capabilities` field.
- **Test:** `tests/test_checkpoint_5.py::test_ledger_capabilities_sorted_lexicographic` — expects `["alpha", "zebra"]` after creating `zebra` first. `::test_ledger_capabilities_tracks_active_units_only` and `::test_ledger_overlap_preserves_capabilities` compare ordered lists such as `["compute_accel", "encoding", "inference"]` and `["ml", "vision"]` (with `vision` contributed first).
- **Inconsistency:** A ledger that returns unique strings in insertion or unit order satisfies the spec but fails these list-equality assertions.

#### Duplicate capabilities preserved despite "capability set" wording
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`capabilities`: an array of strings representing the unit's capability set, sorted ascending lexicographic."
- **Test:** `tests/test_checkpoint_5.py::test_create_sorts_capabilities_even_with_duplicates` — the input `["beta", "alpha", "beta", "alpha"]` must return `["alpha", "alpha", "beta", "beta"]`.
- **Inconsistency:** "Capability set" reasonably implies deduplication, which would yield `["alpha", "beta"]`. The test encodes the opposite reading without any spec statement that duplicates are kept.

#### Unit create response must carry new fields, but spec lists only get/list/activate/deactivate
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "All unit responses (`get`, `list`, `activate`, `deactivate`) now include two additional fields". `create` is not in that list. The spec separately says "Units created with this feature initialize `reserved_capacity` to `0`."
- **Test:** `tests/test_checkpoint_5.py::test_unit_create_empty_capabilities` asserts `unit["capabilities"] == []` and `unit["reserved_capacity"] == 0` on the create response. `::test_create_sorts_capabilities_even_with_duplicates` asserts sorted `capabilities` on the create response.
- **Inconsistency:** The parenthetical enumeration leaves out `create`. Checkpoint 4's "Returns the created unit with all fields populated" makes the test's reading likely, but the checkpoint 5 text does not state it.

### checkpoint_6

#### Error `detail` asserted by exact equality to the bare identifier
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — the error summary gives categories only. Checkpoint 1 requires only that a not_found detail "identifies"/"includes the requested identifier". No checkpoint specifies the exact detail string.
- **Test:** `tests/test_checkpoint_6.py::test_flash_requires_stored_image` (`detail=image_a`), `::test_create_unknown_unit_not_found` (`detail=missing`), `::test_tag_delete_removes_from_get_and_list` (`detail=tag["uuid"]`), `::test_flash_bad_image` (`detail=image` for invalid_image and flash_failed), `::test_flash_invalid_image_precedes_not_found`, `::test_create_invalid_firmware_image`, `::test_get_flash_nonexistent_not_found`, `::test_tag_create_requires_module`, `::test_flash_unknown_image_rejected_consistently`, and `::test_tag_get_delete_nonexistent` all use `assert payload.get("detail") == <identifier>`.
- **Inconsistency:** These tests require the detail to be exactly the raw identifier string. A detail such as `"module not found: <uuid>"` or `{"uuid": "<uuid>"}` meets the earlier "includes the identifier" contract and the `detail_contains` style used everywhere before checkpoint 6, but it fails here.

#### Detail contents for unknown_command and malformed filter unspecified
- **Severity:** low
- **Spec:** `checkpoint_6.md` — "Invoking `forge tag update` (with any arguments) returns an `unknown_command` error." / "A filter value missing the `=` separator produces a `validation_error`."
- **Test:** `tests/test_checkpoint_6.py::test_tag_update_unknown_command` — `detail_contains="tag update"`. `::test_list_filter_requires_equals` — `detail_contains="badfilter"`.
- **Inconsistency:** Neither required substring appears anywhere in the spec.

#### Validation-before-existence precedence for tag create
- **Severity:** low
- **Spec:** `checkpoint_6.md` — lists `validation_error` for missing fields and `not_found` for a missing module, with no precedence.
- **Test:** `tests/test_checkpoint_6.py::test_tag_create_missing_fields` — `{"module_uuid": "x", "key": "vendor"}` (missing `value`, nonexistent module) must yield `validation_error`.
- **Inconsistency:** The input triggers both errors. The test assumes validation runs before the module lookup, and the spec never states that order.

### checkpoint_7

#### Compact, key-sorted JSON with no trailing newline asserted but never specified
- **Severity:** medium
- **Spec:** no checkpoint specifies whitespace, key order, or a trailing newline. Checkpoint 1 says only that the tool "produces structured JSON output". Checkpoint 7 says nothing about formatting.
- **Test:** `tests/test_checkpoint_7.py::test_revision_preserves_compact_json` → `assert_compact_sorted_json_output` asserts `not result.stdout.endswith("\n")` and `result.stdout == json.dumps(parsed, sort_keys=True, separators=(",", ":"))`.
- **Inconsistency:** The test docstring says revisioned responses "preserve" the compact sorted format, but no earlier spec establishes that format. The checkpoint 1 test with a similar name only parses the output. Default `json.dumps` with spaces or `print()` with its newline is spec-compliant but fails.

#### Remove-only bind with tenant_id must mutate an unbound allocation
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Removing an already-unbound allocation is a silent no-op." `checkpoint_7.md` — "When present, the tenant ID is stored on each affected allocation."
- **Test:** `tests/test_checkpoint_7.py::test_remove_only_bind_with_tenant_id_persists_tenant` — a never-bound allocation receives `{"allocations": {alloc: "remove"}, "tenant_id": "tenant-remove-only"}`, and the test expects `tenant_id == "tenant-remove-only"` afterward.
- **Inconsistency:** Under checkpoint 3, a remove on an unbound allocation is a no-op, so the allocation is arguably not "affected" and its tenant_id should stay `null`. The test encodes the opposite reading of an ambiguous interaction.

#### Exact `detail` equality on not_found responses
- **Severity:** medium
- **Spec:** `checkpoint_7.md` / `checkpoint_4.md` — no detail format given. Checkpoint 4 gives only the category for "nonexistent well-formed `parent_uuid` on create".
- **Test:** `tests/test_checkpoint_7.py::test_blueprint_get_uuid_shaped_name_uses_uuid_lookup` (`detail=uuid_shaped_name`) and `::test_unit_missing_parent_not_found` (`detail=parent_uuid`, marked `@pytest.mark.regression`). Checkpoint 4's own tests for the same parent_uuid behavior use `detail_contains`.
- **Inconsistency:** These tests require the detail to equal the bare identifier, which is stricter than anything the spec says. The checkpoint 4 tests for the identical behavior accept any detail that contains the identifier, so the two checkpoints are inconsistent with each other.

### checkpoint_8

#### Test seeds an unspecified schema storage file (`schema.json`)
- **Severity:** high
- **Spec:** `checkpoint_8.md` — "`forge schema init` — Creates the initial schema in the data directory." The spec does not give a file name, a format, or the stored type of `version`, and it never says how a stored version below `"1"` could arise.
- **Test:** `tests/test_checkpoint_8.py::test_schema_upgrade_from_lower_version` — writes `data_dir / "schema.json"` with `'{"version":0}'` (an integer) and expects `{"status": "upgraded", "version": "1"}`.
- **Inconsistency:** Only an implementation that stores the schema in `<data-dir>/schema.json` under a `version` key, and that tolerates an integer there, can pass. Any other spec-compliant storage returns `not_found`, because no schema exists from its point of view.

#### Relative `rules_file` from config resolved against CWD (spec section is empty)
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "Path resolution for `rules_file` from config:" is followed by a single bullet about the value type only. The spec never says what a relative path resolves against.
- **Test:** `tests/test_checkpoint_8.py::test_config_relative_rules_resolves` — config at `tmp/cfg/config.yaml` has `rules_file: rules.yaml`. The process runs with `cwd=tmp`, and the test expects the CWD copy (`viewer`) to win over the copy next to the config file (`admin`).
- **Inconsistency:** Resolving relative to the config file's directory is the common convention and equally consistent with the spec, but it fails this test. The spec announces a path-resolution rule and never states it.

#### Scope validation must precede unknown-command handling (including `tag update`)
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "`--scope` value validation applies to all commands". `checkpoint_6.md` — "Invoking `forge tag update` (with any arguments) returns an `unknown_command` error." No checkpoint defines the error for other unknown subcommands or the precedence between these checks.
- **Test:** `tests/test_checkpoint_8.py::test_invalid_scope_precedes_bad_subcommand` — `--scope tenant tag update`, `--scope tenant blueprint frobnicate`, and `--scope tenant unknown cmd` must all return `validation_error` with `revision == "1.0"`.
- **Inconsistency:** The spec says the scope check applies to "commands", and `blueprint frobnicate` and `unknown cmd` are not commands. Checkpoint 6 says `tag update` with any arguments returns `unknown_command`. The required precedence (scope check before dispatch) is one reading that the spec never states.

---

## l2m

### checkpoint_1

#### Split display-math content and surrounding text are trimmed, though stripping is ordered before conversion
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "strip leading and trailing whitespace from each line before applying command conversions"; display math rule says only "math content on following line(s)" and "place that surrounding text on adjacent output lines".
- **Test:** `tests/test_checkpoint_1.py::test_display_math_split` (`"\\[ \\frac{2}{3} \\]"` -> `"$$\n\\frac{2}{3}\n$$\n"`), `::test_display_math_inline_text` (`"Before \\[ x + y \\] after"` -> `"Before\n$$\nx + y\n$$\nafter\n"`), `::test_display_math_multiple_same_line`.
- **Inconsistency:** The spec puts line stripping before conversions and never says to trim the pieces produced by splitting a display-math line. The tests require trimming of both the math content (`" x + y "` -> `"x + y"`) and the surrounding text (`"Before "` -> `"Before"`), which is a second, unstated strip pass.

#### Comment detection requires backslash-parity handling
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Treat the first unescaped percent sign (`%`) ... Escaped percent signs (`\%`) are literal content".
- **Test:** `tests/test_checkpoint_1.py::test_comment_even_backslash_parity` — input `Keep \\% hidden` expects output `Keep \\`.
- **Inconsistency:** The spec only defines escaping as `\%`. The test requires treating `\\%` (escaped backslash, then `%`) as a comment start, so a check of only the preceding character fails. "Unescaped" arguably implies this, but the parity rule is never stated.

### checkpoint_2

#### List environment wrapper lines must vanish without leaving blank lines
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — describes item rendering only; nothing says what happens to the `\begin{enumerate}` / `\end{enumerate}` / `\begin{itemize}` / `\end{itemize}` lines themselves.
- **Test:** `tests/test_checkpoint_2.py::test_list_convert[enumerate]` — `"\\begin{enumerate}\n\\item Resolve x^2=4\n..."` expects `"**1.** Resolve x^2=4\n\n**2.** Resolve x^2=-2\n"` with no leading blank line; `[itemize]` and `[enum_in_itemize]` likewise.
- **Inconsistency:** In checkpoint_1, deleted commands such as `\vspace{...}` and `\medskip` leave their line behind as an empty line ("Do not perform extra whitespace cleanup"). An implementer following that precedent would leave a leading empty line, which `normalize_output` does not strip. The tests require the wrapper lines to be removed entirely, which the spec does not state.

### checkpoint_3

#### multicols/minipage wrapper lines must vanish without leaving blank lines
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Unwrap these layout containers while preserving enclosed content".
- **Test:** `tests/test_checkpoint_3.py::test_unwrap_multicols_minipage` expects `"\nColumn content.\nBoxed content.\n"`; also `::test_unwrap_multicols_surrounding_text` (`"\nBefore\nInside\nAfter\n"`) and `::test_nested_unwrap_envs`.
- **Inconsistency:** Removing the `\begin{multicols}{2}` text would naturally leave an empty line, as checkpoint_1 command deletion does. The result would be `"\n\nColumn content.\n\nBoxed content."`. The tests require the whole wrapper line to disappear, which the spec never says.

### checkpoint_4

#### Docusaurus solution header drops the colon that the header template adds
- **Severity:** high
- **Spec:** `checkpoint_4.md` — Docusaurus "header line `:::TYPE LABEL:`"; for `solution`, "label: `Solution:`".
- **Test:** `tests/test_checkpoint_4.py::test_solution_mode_format[extra_args1]` expects `":::tip Solution:\n\n..."`; also `::test_solution_preserves_prior`, `::test_nested_solution_docusaurus`, `::test_empty_solution_all_modes`, `::test_solution_with_surrounding_text_all_modes`.
- **Inconsistency:** Substituting LABEL=`Solution:` into `:::TYPE LABEL:` gives `:::tip Solution::`. The tests expect a single colon, so a spec-faithful solution fails every Docusaurus solution test.

#### "Unknown environments pass through unchanged" literally covers list and layout environments
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "Environments not listed as recognized must pass through unchanged in all modes." Only the theorem-like table and `solution` are listed as recognized.
- **Test:** `tests/test_checkpoint_4.py::test_admonition_preserves_prior` expects `\begin{enumerate}` inside a theorem to render as `**1.** First\n\n**2.** Second`.
- **Inconsistency:** Read literally, `enumerate`, `itemize`, `multicols`, `minipage` and `document` are "not listed as recognized" and should pass through raw. The tests (and "preserving prior feature behavior") require them to keep converting. The scope of "unknown" is never stated.

#### Dead parametrized `expected` values contradict the real assertions
- **Severity:** low
- **Spec:** not applicable
- **Test:** `tests/test_checkpoint_4.py::test_definition_body_preserves_unknown_command` parametrizes `expected` as `"\\textbf{Bold} statement.\n"` but asserts `expected_by_mode` (`"**Bold** statement.\n"`); `::test_definition_with_display_math_all_modes` parametrizes `"Body text\n"` for `\[E = mc^2\]` input.
- **Inconsistency:** The `expected` parameter is unused, and its values are wrong for the given inputs. Grading is unaffected, but the test name and the parameter suggest that `\textbf` should be preserved, which contradicts checkpoint_1.

### checkpoint_5

#### Default-mode itemize-in-enumerate now requires a blank line that checkpoint_2 forbade
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "while preserving prior feature behavior"; no change to non-simple list spacing. `checkpoint_2.md` — blank lines are only required between "consecutive rendered enumerate items".
- **Test:** `tests/test_checkpoint_5.py::test_simple_enumerate_itemize_interaction_no_simple` (no flags) expects `"**1.** Parent\n\n-   Bullet A\n-   Bullet B\n**2.** Tail\n"`. `tests/test_checkpoint_2.py::test_list_convert[itemize_in_enum]` expects the same input to produce `"**1.** Parent\n-   Bullet A\n-   Bullet B\n**2.** Tail\n"`.
- **Inconsistency:** The two checkpoints' tests demand different output for identical input in the same mode, and the checkpoint_5 spec announces no change. A solution that passes checkpoint_2 fails this test.

#### Simple mode inserts a blank line between parent item and first nested bullet
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "the blank-line separator rules for enumerate output still apply in simple mode"; "List interaction rules from prior features still apply in simple mode ... itemize inside enumerate remains bullet-based".
- **Test:** `tests/test_checkpoint_5.py::test_itemize_inside_enumerate_bullets` expects `"1.  Parent\n\n-   Bullet A\n..."`; also `::test_itemize_inside_simple_enumerate_with_start` and `::test_nested_enumerate_simple_then_itemize` (`"2.  Parent two\n\n-   Bullet X"`).
- **Inconsistency:** The prior separator rule applies only between consecutive enumerate items, and checkpoint_2's tested behavior has no blank line before the first bullet. Simple mode is told to reuse those rules, yet the tests require a blank line there.

#### Simple mode inserts a blank line after an enumerate nested in itemize
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "the blank-line separator rules for enumerate output still apply in simple mode"; "enumerate inside itemize remains a standalone numbered enumerate block". `checkpoint_2.md` requires blank lines only between consecutive enumerate items.
- **Test:** `tests/test_checkpoint_5.py::test_enumerate_inside_itemize_standalone` expects `"...2.  Step two\n\n-   Tail bullet\n"`; also `::test_enumerate_in_itemize_start_attr`, `::test_enumerate_in_itemize_simple_with_start`, `::test_enumerate_itemize_render_modes`. Compare `tests/test_checkpoint_2.py::test_list_convert[enum_in_itemize]`: `"**2.** Another sub-step\n-   Another bullet\n"`.
- **Inconsistency:** The blank line between the last enumerate item and the following bullet is not between two enumerate items, so the prior rules forbid it, and checkpoint_2 tests assert no blank there. A spec-faithful simple mode that reuses the prior spacing produces `"2.  Step two\n-   Tail bullet"`.

#### Docusaurus headers with theorem titles drop the template's trailing colon
- **Severity:** high
- **Spec:** `checkpoint_4.md` — Docusaurus "header line `:::TYPE LABEL:`". `checkpoint_5.md` — "append `: Title` to the base environment label in admonition-mode headings."
- **Test:** `tests/test_checkpoint_5.py::test_theorem_title_docusaurus` expects `":::tip Definition: Continuity\n\n..."`; `::test_theorem_title_docusaurus_all_types` expects `":::tip Propriete: Unique\n\n..."`. Meanwhile `::test_theorem_no_title_docusaurus` still expects `":::tip Definition:"`.
- **Inconsistency:** Following the spec, the label becomes `Definition: Continuity` and the template appends `:`, giving `:::tip Definition: Continuity:`. The tests drop the trailing colon only when a title exists, a rule neither spec states.

#### Docusaurus exercice headers do not follow the header template
- **Severity:** high
- **Spec:** `checkpoint_4.md` — Docusaurus "header line `:::TYPE LABEL:`". `checkpoint_5.md` — "render according to the active mode"; "The visible label always starts with `Exercice N:`".
- **Test:** `tests/test_checkpoint_5.py::test_docusaurus_exercice_blocks` expects `":::info Exercice 1: Les bases /1.5 points\n\n..."`; `::test_enumerate_combined_render_mode[docusaurus]` expects `":::info Exercice 1:\n\n..."`; also `::test_exercice_points_only_docusaurus`, `::test_exercice_contains_simple_enumerate_all_modes`.
- **Inconsistency:** Under the checkpoint_4 template, these would be `:::info Exercice 1: Les bases /1.5 points:` and `:::info Exercice 1::`. The tests emit the label with no appended colon, and checkpoint_5 never says the template changes for `exercice`.

#### Nested simple-enumerate indentation width is unstated
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "nested enumerate inside enumerate becomes indented numbered Markdown list".
- **Test:** `tests/test_checkpoint_5.py::test_enumerate_nested_indented` asserts `"    1.  Sub-item A"`; `::test_enumerate_nested_outer_start`, `::test_simple_enumerate_nested_start_ignored` and `::test_enumerate_nested_restart_per_parent` assert exact four-space indentation.
- **Inconsistency:** The spec says "indented" without giving a width. Two or three spaces are equally valid Markdown, but only four spaces pass.

#### What counts as "malformed" exercice metadata is undefined
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "If the first well-formed metadata bracket is non-empty ... Only well-formed metadata brackets are parsed. If metadata is malformed, keep source lines unchanged".
- **Test:** `tests/test_checkpoint_5.py::test_malformed_metadata_raw`, `::test_malformed_metadata_surrounding_raw`, `::test_malformed_exercice_plain_mode` and `::test_malformed_exercice_metadata_preserves_convertible_body_raw` treat `\begin{exercice}[Ti]tle][3]` and `\begin{exercice}[Title][3]5]` as malformed and expect the whole environment raw.
- **Inconsistency:** The phrase "first well-formed metadata bracket" suggests well-formed brackets can be picked out amid stray text, so `[Ti]tle][3]` could parse as title `Ti`, points `3`. The tests instead treat any trailing junk as making the whole metadata malformed. The spec never defines malformed.

---

## layered_config_synthesizer

### checkpoint_1

#### Example 1 output contradicts the spec's own merge and warning rules
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — Merge rule 1 makes `overrides/defaults.yaml` a full merge layer ("`base.yaml` → `overrides/defaults.yaml` → `overrides/run.yaml` → `flags.json`"), and conflicts fire only on type changes ("Overwriting with the same JSON type is silent"). Warning lines must follow "`CONFLICT <json-pointer> <loser_source> -> <winner_source>`". Yet Example 1 (defaults.yaml has `resources.profile: standard`) shows `final_spec.json` without `profile`, and shows `warnings.txt` = `CONFLICT /training/optimizer overrides/run.yaml replaced base.yaml`.
- **Test:** `tests/cases/checkpoint_1/core/happy_path_layers/expected/out/final_spec.json` includes `"profile":"standard"` taken from defaults.yaml. `core/flags_override_precedence/expected/out/warnings.txt` uses `run.yaml -> flags.json`, and same-type string→string overwrites produce no line.
- **Inconsistency:** The example drops a value the defaults layer should merge in. Its warning is for a string→string change, which should be silent, and the final value actually comes from flags.json, not run.yaml. The warning also uses a different format ("replaced", "overrides/" prefix). The tests follow the rules, so an implementer who matches the example fails core cases.

#### Empty warnings.txt must be exactly "\n", although the spec also allows zero bytes
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — Validation: "If there are no warnings, create the file with a trailing newline and no text." Outputs: "Empty file (zero bytes) is acceptable only if there are no warnings".
- **Test:** every no-warning case, e.g. `tests/cases/checkpoint_1/core/array_replace/expected/out/warnings.txt`, holds exactly one byte (`\n`). `case_utils.assert_file_matches` falls back to `actual_text == expected`.
- **Inconsistency:** The spec contradicts itself, and the tests enforce only the "\n" reading. A zero-byte file, which the Outputs section explicitly calls acceptable, fails every success case.

#### Whitespace-only experiment_name must report MISSING_KEY
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`experiment_name` must contain at least one non-whitespace character" is listed with the value constraints. `INVALID_VALUE` covers "other scalar constraint violations", and `MISSING_KEY` covers "Required keys absent even after defaulting".
- **Test:** `tests/test_checkpoint_1.py::test_whitespace_only_experiment_name_is_invalid` — `assert code == "MISSING_KEY"`.
- **Inconsistency:** The key is present but has an invalid value. Under the spec's code table, `INVALID_VALUE` is at least as defensible, and the test accepts only one reading.

### checkpoint_2

#### Spec says to leave warnings.txt at 0 bytes, but tests require "\n"
- **Severity:** high
- **Spec:** `checkpoint_2.md` — "Leave the file empty (0 bytes) only if there are no warnings." The deliverables also say "(empty file allowed when there are none)".
- **Test:** every no-warning case, e.g. `tests/cases/checkpoint_2/core/fragment_inline_basic/expected/out/warnings.txt`, is exactly `\n`, and the comparison is exact.
- **Inconsistency:** Part 2 drops Part 1's "trailing newline" wording and states 0 bytes outright. A solution that follows Part 2 writes an empty file and fails every success case in this checkpoint, and cp1 regressions too.

#### Env values are expected to be interpolated recursively
- **Severity:** high
- **Spec:** `checkpoint_2.md` — "Replace `${VAR}` with the corresponding value from `env.list`." Nothing says env values are themselves expanded.
- **Test:** `tests/cases/checkpoint_2/core/interpolation_trimmed`. env.list has `MESSAGE=deploy ${STAGE}` and `STAGE=canary`, and base has `description: "${MESSAGE} for ${REGION}"`. The expected output is `"description":"deploy canary for us-west"`.
- **Inconsistency:** A literal single-pass substitution yields `"deploy ${STAGE} for us-west"`. The test needs nested expansion of env values, which the spec never describes.

#### An array fragment as an accelerator element must raise INVALID_TEMPLATE, while an array fragment in a scalar slot is accepted
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Inserting a fragment that evaluates to an array where an object is required must produce `code="INVALID_TEMPLATE"`." The spec never defines where an object is "required".
- **Test:** `tests/cases/checkpoint_2/spec_errors/invalid_template_type` puts an array fragment as an item of `resources.accelerators` and expects `INVALID_TEMPLATE`. `core/fragment_list_expansion` puts an array fragment at `training.augmentations` (originally a string slot) and expects success.
- **Inconsistency:** Accelerator items are objects only because of the Part 1 validation table, which would naturally report `INVALID_VALUE` after expansion. The test encodes one reading, namely a template-time check driven by validation rules.

#### Example 1 strips an undocumented `_meta` key from the fragment
- **Severity:** low
- **Spec:** `checkpoint_2.md` Example 1 — `fragments/json_logger.yaml` contains `_meta: {deprecated_reason: ...}`, `level`, and `format`, yet the expected `logging` is `{"format":"json","level":"INFO"}`. The placeholder rule says the value is replaced with "the parsed YAML content of `fragments/<name>.yaml`".
- **Test:** no test uses `_meta`, and deprecation comes only from `meta.yaml` (`core/fragment_deprecated_once`).
- **Inconsistency:** Under the stated rule, `_meta` should appear in the output. The example implies stripping that the spec never documents.

### checkpoint_3

#### Regression tests require the defaults label to change to "overrides/defaults.yaml"
- **Severity:** high
- **Spec:** `checkpoint_1.md` — "sources are one of `base.yaml`, `defaults.yaml`, `run.yaml`, `flags.json`." `checkpoint_3.md` only shows manifest-path labels for run files (`overrides/resnet_b.yaml -> flags/resnet_b.json`) and never redefines the label for shared defaults.
- **Test:** `tests/case_utils.py::apply_legacy_warning_prefix` rewrites expected legacy warnings with `.replace("defaults.yaml", "overrides/defaults.yaml")`. So at cp3/cp4, `checkpoint_1/core/conflict_annotation` expects `CONFLICT conflict_annotation /training/checkpoint base.yaml -> overrides/defaults.yaml`.
- **Inconsistency:** A solution that keeps Part 1's `defaults.yaml` label fails this regression case. No spec text tells the implementer to switch to `overrides/defaults.yaml`.

#### Multi-line violations.ndjson is compared as exact text, with sorted keys and fixed messages
- **Severity:** high
- **Spec:** `checkpoint_3.md` shows the line shape `{"run_id": "<id or null>", "code": ..., "message": "<details>", "path": ...}`, and Example 2 shows `{"run_id":"beta","code":"MISSING_FILE",...}` with `run_id` first.
- **Test:** `tests/cases/checkpoint_3/spec_errors/all_runs_fail/expected/out/violations.ndjson` has two lines with keys in sorted order (`code,message,path,run_id`). `assert_file_matches` tries `json.loads` on the whole file, which fails for two lines, so it falls back to `actual_text == expected`.
- **Inconsistency:** A solution that emits the spec's key order, uses different separators, or words the message differently fails, even when the content is semantically identical. Exact byte equality on ndjson is not specified anywhere.

#### violations message and path wording asserted exactly for single-line cases
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — `"message": "<details>"`. The only wording example is the MISSING_FILE one (`"overrides/beta.yaml not found"`).
- **Test:** `tests/cases/checkpoint_3/spec_errors/bad_flags_json/expected/out/violations.ndjson` — `{"code":"PARSE_ERROR","message":"run_flags/bad.json is invalid","path":"run_flags/bad.json","run_id":"bad"}`, compared with `structure_contains`, so `message` must match exactly.
- **Inconsistency:** The `"<path> is invalid"` wording for PARSE_ERROR is never given, so an implementer cannot infer it.

#### Outputs must be written when every run fails and the process exits 1
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Exit code `1` if ... **every** run fails". Nothing says whether outputs are still written. Part 2 says a failing run must "leave `out/` empty".
- **Test:** `tests/cases/checkpoint_3/spec_errors/all_runs_fail` expects exit 1 and also checks `summary.json`, `violations.ndjson`, and `warnings.txt` contents.
- **Inconsistency:** A solution that follows the earlier "no outputs on exit 1" behavior fails. The spec never states the requirement the test enforces.

#### Missing referenced files are INVALID_MANIFEST in one rule and per-run MISSING_FILE in another
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Raise `INVALID_MANIFEST` if ... referenced files do not exist." It also says "`override_path` and `flags_path` must be files (not directories). Missing → `MISSING_FILE` for that run."
- **Test:** `spec_errors/run_missing_override` and `spec_errors/all_runs_fail` expect per-run `MISSING_FILE`. `test_missing_run_flags_path_marks_run_failed` does the same. `test_directory_paths_in_manifest_mark_runs_failed` also expects `MISSING_FILE` for directories.
- **Inconsistency:** The spec contradicts itself, and the tests pick the per-run MISSING_FILE reading. They also map directories to MISSING_FILE, though the spec only names "Missing" for that code.

#### FRAGMENT_DEPRECATED lines must follow all CONFLICT lines in a run
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "within a run, order warnings lexicographically by JSON Pointer." FRAGMENT_DEPRECATED lines have no pointer, and the spec gives no tie-break for equal pointers.
- **Test:** `tests/cases/checkpoint_3/core/warning_aggregation/expected/out/warnings.txt` lists the three `CONFLICT gamma ...` lines, then `FRAGMENT_DEPRECATED gamma legacy_logger ...`. The fragment sits at `/logging`, which sorts before `/metadata`. Equal-pointer conflicts appear in layer order.
- **Inconsistency:** Sorting deprecations by the placeholder's pointer would put the line first. The spec never says deprecations come after conflicts, and never says ties keep layer order.

#### Blank notes must become null
- **Severity:** low
- **Spec:** `checkpoint_3.md` — `"notes": "<manifest notes or null>"`.
- **Test:** `tests/cases/checkpoint_3/core/notes_column_variants/expected/out/summary.json` — `note_blank` row with empty notes cell → `"notes":null`.
- **Inconsistency:** An empty cell is arguably a manifest note (`""`). The test fixes the null reading, which the spec does not state.

### checkpoint_4

#### Hardware and missing-schema messages and paths asserted verbatim
- **Severity:** medium
- **Spec:** `checkpoint_4.md` defines only `code` values for hardware issues (`UNKNOWN_PROFILE`, `HARDWARE_CONSTRAINT`). It gives no message text or path, and for missing files says only "Absent files must be treated as missing inputs with deterministic errors."
- **Test:** `spec_errors/unknown_profile` expects `"message":"Profile ghost_profile not found","path":"/resources/profile"`. `spec_errors/env_profile_missing` expects `"message":"Profile ghost not found"`. `spec_errors/hardware_constraint_fail` expects `"message":"world_size must be multiple of 4","path":"/resources/world_size"`. `spec_errors/missing_schema_file/expected/stderr.json` expects `"message":"schema.json not found"`. All are compared via `structure_contains`, so they need exact equality.
- **Inconsistency:** No implementer could derive these exact strings from the spec, so correct error handling with other wording fails.

#### "Schema failure" cases expect every run to succeed
- **Severity:** low
- **Spec:** `checkpoint_4.md` Example 2 — a run lacking `training.optimizer` should produce `SCHEMA_ERROR` violations and `status: "error"`.
- **Test:** `spec_errors/schema_failure` (notes "no optimizer"), `spec_errors/all_runs_fail_schema`, and `core/violations_multi_error` (notes "two schema errors") all expect exit 0, every run `"status":"ok"`, and an empty `violations.ndjson`. Base supplies `training.optimizer` and hardware defaults supply `world_size`, so validation passes. The two spec_errors cases carry `@pytest.mark.error` although they exercise no error.
- **Inconsistency:** The expected values agree with the merge rules, but the case names, notes, and error marker describe failures that never happen. As a result, no test exercises `SCHEMA_ERROR`.

---

## log_query

### checkpoint_1

#### Reserved-keyword rule for identifiers is never stated
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — `<ident> := [A-Za-z_][A-Za-z0-9_]*` and "Keywords (`SELECT`, `FROM`, `WHERE`, `AND`, `OR`, `true`, `false`, `null`) are **case-insensitive**; identifiers are **case-sensitive**." Nothing says keywords are reserved or cannot be identifiers.
- **Test:** `tests/test_checkpoint_1.py::test_checkpoint_1_keyword_as_field_name_error` — `SELECT true FROM logs` on `{"true": 5}` must exit non-zero.
- **Inconsistency:** `true` matches the `<ident>` production, and `SELECT` is followed by a `<select_list>` (field refs only, no literals), so a grammar-faithful parser can accept it and return `[{"true": 5}]`. The test encodes an unstated "keywords are reserved" rule.

#### Error-expecting tests are marked `functionality`, not `error`
- **Severity:** low
- **Spec:** not specified (marker convention: error cases belong in the ERROR group).
- **Test:** `tests/test_checkpoint_1.py` — about 45 inline tests that assert `result.returncode != 0` (e.g. `test_checkpoint_1_invalid_string_escape`, `test_checkpoint_1_table_name_case_sensitive`, `test_checkpoint_1_missing_required_flag`, `test_checkpoint_1_unknown_flag`, `test_checkpoint_1_number_leading_zero_error`, `test_checkpoint_1_field_as_rhs_error`, all the `*_escape_error` / `*_paren_error` tests) carry `@pytest.mark.functionality`. The same pattern recurs in checkpoints 2–5 (e.g. `test_checkpoint_2_duplicate_output_key_default`, `test_checkpoint_3_unqualified_where_is_error`, `test_checkpoint_4_redeclare_canon_error`, `test_checkpoint_5_scalar_pocket_select_star_error`).
- **Inconsistency:** These tests only check for a failing exit code, so they are error cases, but they are grouped as FUNCTIONALITY. That skews the group scores and pulls them into the pass policy for "all-non-error-cases".

### checkpoint_2

#### Example 2 output contradicts its own data and the core test
- **Severity:** medium
- **Spec:** `checkpoint_2.md` Example 2 — `SELECT service, COUNT(*) AS n FROM logs WHERE bytes >= 0 GROUP BY service` → `{ "service": "api", "n": 3 }`.
- **Test:** `tests/data/checkpoint_2_group_agg.json` case `02_group_by_selected_keys` — same data and query, expects `{"service": "api", "n": 1}`.
- **Inconsistency:** Among the `api` rows, `bytes` is `100`, `null`, `-50`, `"300"`, and missing. Only `100` satisfies `>= 0` under Part 1 rules, so `n` is 1. The test is right and the spec example is wrong, which may mislead implementers about the type-mismatch rules.

#### Example 7 output is arithmetically wrong
- **Severity:** low
- **Spec:** `checkpoint_2.md` Example 7 — rows `{"s":{"sub":"x"}}`, `{"s":{"sub":"y"}}`, `{"s":{}}`, `{"s":[]}`, `{"s":null}`, `{"t":"x"}`; output `{ "sub": "x", "n": 2 }, { "sub": "y", "n": 1 }, { "sub": null, "n": 3 }`.
- **Test:** not tested.
- **Inconsistency:** Only one row has `s.sub = "x"`. The other four rows (`{}`, `[]`, `null`, missing `s`) all resolve to `null`, so the correct output is x:1, y:1, null:4.

### checkpoint_3

#### Example 4 (PRESERVING BOTH) orders matched pairs against the stated rule
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Rows are ordered by anchor source file order. For each anchor row, matched conflate rows appear in conflate file order." The note under Example 4 says the same thing. But Example 4's output lists `{aid:1,bid:e1}, {aid:4,bid:e1}, {aid:2,bid:e2}`.
- **Test:** `tests/data/checkpoint_3_hidden.json` cases `08_preserving_both_full_outer` and `39_preserving_both_partial_matches` follow the textual rule (anchor order). Example 3 (PRESERVING RIGHT, same data) also uses anchor order: `e1, e2, e1`.
- **Inconsistency:** Anchor order gives a1-e1, a2-e2, a4-e1. The example groups by conflate row instead, so it contradicts both the rule and Example 3. An implementer who copies the example's order fails the rule-consistent tests.

#### WHERE timing relative to CONFLATE is unstated; test assumes a pre-join anchor filter
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — the grammar places `[WHERE <boolean_expr>]` before `{CONFLATE …}`, and the text says only "Aggregation & grouping from Part 2 run **after** conflation." Nothing says whether WHERE filters the anchor before the join or filters the joined rows.
- **Test:** `tests/data/checkpoint_3_hidden.json` case `23_empty_left_preserving_right` — `FROM a WHERE a.id > 100 CONFLATE PRESERVING RIGHT b …` expects `[{"a.id": null, "b.rid": "r1"}, {"a.id": null, "b.rid": "r2"}]`.
- **Inconsistency:** If WHERE applies after the join (as in SQL), `a.id` is null on the unmatched right rows, `null > 100` is false, and the result is `[]`. The test encodes the "filter the anchor before joining" reading, which the spec only hints at through the clause position.

### checkpoint_4

#### Example 4 shows unmatched rows for an INTERSECTING (inner) join
- **Severity:** medium
- **Spec:** `checkpoint_4.md` Example 4 — `CONFLATE INTERSECTING b UPON CANON.ip = b.edge_client_ip` outputs `{ "a.id": 3, "b.rid": null }` and `{ "a.id": 4, "b.rid": null }`. Part 3 defines `INTERSECTING` as "inner join (default)".
- **Test:** not tested directly. `tests/test_checkpoint_4.py::test_checkpoint_4_canon_default_in_upon` and hidden `11_canon_with_conflate` use INTERSECTING with inner-join semantics.
- **Inconsistency:** `a.id` 3 (`3.3.3.3`) and 4 (`null`) have no match in `b`, so an inner join drops them. The example output is a left-join result.

#### Example 8 output requires an unstated per-side CANON resolution
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Each CANON label resolves per-row to the **first non-null** candidate". Example 8 (`GLOSS { k := a.k | b.obj, ko := b.k | a.k } CONFLATE PRESERVING LEFT b UPON CANON.k = CANON.ko`) outputs `[{ "ks": [[1, 2], { "a": 1, "b": 2 }], "n": 3 }]`.
- **Test:** not tested.
- **Inconsistency:** If both labels are resolved on each candidate joined row, a1 matches r1 and also r2 (`ko` falls back to `a.k = [1,2]`). a2 and a3 match nothing, so the result is n=4 and `ks = [[1,2], null]`. The stated output only follows if `k` is resolved from the `a` side alone and `ko` from the `b` side alone during UPON, and the spec never describes that rule.

#### STRICT/WHERE error case is unreachable because the query violates clause order
- **Severity:** low
- **Spec:** `checkpoint_4.md` — the grammar order is `[WHERE …] [GLOSS …] {CONFLATE …}`, and "WHERE may use CANON only if **all** candidates in that declaration reference the anchor source."
- **Test:** `tests/data/checkpoint_4_errors.json` case `02_non_anchor_in_where` — `SELECT a.id FROM a GLOSS { ip := a.client.ip | b.http.client_ip } WHERE CANON.ip = "1.1.1.1"` (labelled E_SEMANTIC).
- **Inconsistency:** WHERE appears after GLOSS, so the query is an E_PARSE error under the grammar. The test passes for any implementation that rejects bad clause order, and it never exercises the anchor-only rule it is named for.

### checkpoint_5

#### Part 5 predicate grammar permits field-to-field comparison, but a Part 1 regression test requires an error
- **Severity:** high
- **Spec:** `checkpoint_5.md` — `<predicate> := <value_expr> <op> <value_expr>` with `<value_expr> ::= <qualified_field_ref> | <canon_ref> | <literal> | <scalar_subexpr>`, and "All features from Parts **1–4** work".
- **Test:** `tests/test_checkpoint_1.py::test_checkpoint_1_field_as_rhs_error` — `SELECT x FROM logs WHERE x = y` must exit non-zero. It runs as a regression test against checkpoint 5 solutions.
- **Inconsistency:** Part 1 limited the right side to a literal. Part 5 explicitly widens both sides to `<value_expr>`, which includes field references, so a spec-faithful Part 5 solution accepts `x = y` and returns rows. The Part 1 test still asserts the old restriction.

#### Example 1 (and Example 4) output does not match the example data
- **Severity:** medium
- **Spec:** `checkpoint_5.md` Example 1 — `POCKET(SELECT COUNT(*) FROM b WHERE b.rid = UPTREE.a.req)` gives `{ "a.id": 4, "b_count": 1 }`. Example 4 gives the same value for id 4. The listed `b.ndjson` has no row with `rid` `"rX"`, which is `a.id` 4's `req`.
- **Test:** `tests/data/checkpoint_5_subqueries.json` case `01_scalar_pocket_count` expects `b_count: 1` for id 4, but its `b.ndjson` adds an extra row `{"rid": "rX", ...}` that the spec does not show.
- **Inconsistency:** With the spec's data the correct count for id 4 is 0. The test is internally consistent only because it uses different data than the spec example it mirrors.

#### Example 4 puts GLOSS before WHERE and uses CANON in WHERE with a non-anchor candidate
- **Severity:** medium
- **Spec:** `checkpoint_5.md` grammar — `[WHERE <boolean_expr>] [GLOSS …]` (WHERE before GLOSS). Part 4 says "WHERE may use CANON only if **all** candidates in that declaration reference the anchor source." Example 4 writes `POCKET(SELECT COUNT(*) FROM b GLOSS { req_key := UPTREE.a.req } WHERE b.rid = CANON.req_key)`.
- **Test:** not tested.
- **Inconsistency:** The example violates the clause order in its own grammar, so it should be E_PARSE. Its WHERE also uses a CANON whose only candidate is an outer reference rather than the anchor `b`, which the Part 4 rule forbids.

#### Scalar POCKET result for zero rows is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`POCKET '(' <query> ')'` ; yields a single value". The spec gives no rule for zero rows.
- **Test:** `tests/data/checkpoint_5_subqueries.json` case `02_scalar_pocket_zero_rows` (core) expects `[{"rid": null}]`. Hidden `06_scalar_pocket_zero_rows_returns_null` expects the same.
- **Inconsistency:** A core test asserts that an empty scalar subquery yields `null`. An implementer could equally treat it as a cardinality error, since "yields a single value" is not met.

#### Scalar POCKET cardinality and shape errors are unspecified
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — only "yields a single value". No rule says that more than one row, `SELECT *`, or more than one column is an error.
- **Test:** `tests/data/checkpoint_5_errors.json` case `01_scalar_pocket_cardinality_error` (two rows → error). `tests/test_checkpoint_5.py::test_checkpoint_5_scalar_pocket_select_star_error` (`POCKET(SELECT * FROM b)` with `b` = `[{"rid": "r1"}]` → error). `test_checkpoint_5_scalar_pocket_multiple_columns_error`.
- **Inconsistency:** The `SELECT *` case yields exactly one row with one key, so it meets "a single value" literally, yet the test requires an error. The multi-row error is a reasonable inference but is never stated.

#### Output key for unaliased scalar POCKET follows one reading of "query text"
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Scalar POCKET without AS uses the query text as the output key."
- **Test:** `tests/data/checkpoint_5_hidden.json` case `23_pocket_in_select_without_as` expects the key `"POCKET(SELECT b.status FROM b WHERE b.req = UPTREE.a.req)"`.
- **Inconsistency:** "the query text" most naturally means the inner query (`SELECT b.status FROM b WHERE b.req = UPTREE.a.req`). The test requires the whole `POCKET(...)` wrapper. The spec also does not say whether whitespace is normalized.

---

## meshctl

### checkpoint_1

#### Exit codes are asserted everywhere but never specified
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — not specified. The Output and Errors sections say only "Print JSON to stdout" and "Print nothing to stderr". Later specs refer back to a rule that does not exist: `checkpoint_3.md` "Use the JSON error shape, exit codes, and formatting rules established for mesh resources"; `checkpoint_6.md` "Warnings do not change the success exit code".
- **Test:** `tests/conftest.py::assert_error` / `assert_success` (used by nearly every test in every checkpoint) — `assert result.returncode == 1` for errors and `== 0` for success.
- **Inconsistency:** No checkpoint states that errors exit with 1 and success with 0. An implementation that exits 0 for every case, or uses another non-zero code such as 2 for parse errors, matches the spec but fails every error test.

#### CPU quantities are normalized to millicores without any spec rule
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "CPU | Non-negative integer core count, or non-negative integer with `m`". The spec never says to rewrite or normalize the value. Memory values are preserved as given.
- **Test:** `tests/test_checkpoint_1.py::test_create_explicit`, `test_cpu_normalization`, `test_default_request_from_limit[cpu]`, `test_zero_resources`, `test_cpu_request_normalization` — `"2"` becomes `"2000m"`, `"1"` becomes `"1000m"`, `"0"` becomes `"0m"`. The same rule is asserted for snapshots and recoveries in `tests/test_checkpoint_5.py::test_snap_resource_limit_defaults` and `test_rec_resource_limit_defaults`.
- **Inconsistency:** The spec accepts whole-core CPU values and never says they change on output. An implementation that echoes `"2"` unchanged, as it does for memory, fails these tests.

#### Non-mapping YAML must use the `parse` error type
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "The document must be a mapping." The `parse` type means "Input file cannot be read or parsed as YAML", and its mapping row is "YAML read or parse failure | `""` | `parse`".
- **Test:** `tests/test_checkpoint_1.py::test_create_unparseable_file[non-mapping-yaml]` and `test_create_array_yaml_is_parse_error` — a scalar or list document must yield `field=""`, `type="parse"`.
- **Inconsistency:** A scalar or a list is valid YAML, so it is not a parse failure under the spec's own definition. The spec gives no error mapping for a non-mapping document, and `invalid` is an equally plausible choice.

#### Unknown spec fields must be stripped from output
- **Severity:** low
- **Spec:** `checkpoint_1.md` — not specified. The spec covers only defaulted fields and fields without defaults: "Fields without defaults stay absent when omitted from input."
- **Test:** `tests/test_checkpoint_1.py::test_unknown_fields_stripped` — `assert "foobar" not in data["spec"]`.
- **Inconsistency:** The spec never says whether unrecognized fields are dropped, preserved, or rejected. An implementation that persists the input as given fails this test.

### checkpoint_2

#### Omitted `spec.instances` on a stopped mesh both resumes and does not resume
- **Severity:** high
- **Spec:** `checkpoint_2.md` — under Resume, "If `spec.instances` is omitted or `null`, use `status.desiredInstancesOnResume`." Under Merge Rules, "Omitted fields keep stored values." The stopped-state rule says "Keep `GracefulShutdown` and `status.desiredInstancesOnResume` until resume."
- **Test:** `tests/test_checkpoint_2.py::test_resume_omitted_uses_stored` — an update with no `spec` key must resume the mesh (`instances == 2`, `state == "Running"`). `tests/test_checkpoint_2.py::test_graceful_shutdown_persists_on_stopped_update` — an update whose `spec` omits `instances` (`{"resources": {"memory": {"limit": "2Gi"}}}`) must not resume, and `GracefulShutdown` and `desiredInstancesOnResume == 3` must remain.
- **Inconsistency:** In both tests `spec.instances` is omitted, yet the expected outcomes are opposite. The only difference is whether the `spec` key itself is present, and the spec never mentions that distinction. Any single rule for "omitted" fails one of the two tests.

#### replicationFactor validation is skipped for stopped meshes
- **Severity:** high
- **Spec:** `checkpoint_2.md` — under Replication Factor › Validation, "Value must be at least `1`." and "Value must not exceed `spec.instances`." No exception is given.
- **Test:** `tests/test_checkpoint_2.py::test_rf_skipped_when_stopped` — an update setting `instances: 0` and `replicationFactor: 5` must succeed.
- **Inconsistency:** A replicationFactor of 5 exceeds `spec.instances = 0`, so the spec requires an `invalid` error. The test requires success, which depends on an exemption the spec never states.

#### The default replicationFactor formula is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`spec.network.replicationFactor` has a computed default based on the instance count." No formula is given.
- **Test:** `tests/test_checkpoint_2.py::test_rf_default` — 1 instance gives 1 and 3 instances give 2. `test_deep_merge_preserves_siblings` also asserts `replicationFactor == 2` for 3 instances.
- **Inconsistency:** An implementer cannot derive these values from the spec. Several plausible formulas, such as `min(instances, 2)`, `ceil(n/2)`, or simply `instances`, give different answers.

#### `status.stable` values are asserted while the spec leaves "stable" undefined
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`status.stable` is `true` when the mesh is in a steady state, `false` otherwise." The concrete rule, which makes `GracefulShutdown` destabilizing, appears only in `checkpoint_6.md`.
- **Test:** `tests/test_checkpoint_2.py::test_stable_false_on_stop` — the stop response must have `stable is False`. The tests also rely on a stopped mesh staying unstable on later reads: `tests/test_checkpoint_3.py::test_vault_pending_stopped_mesh` and `test_vault_pending_after_parent_becomes_unstable`, and `tests/test_checkpoint_5.py::test_snap_unstable_unknown` and `test_rec_unstable_unknown`.
- **Inconsistency:** A stopped mesh at rest could reasonably count as a steady state. Through checkpoint 5 the spec gives no rule that a mesh with `GracefulShutdown` is unstable, yet tests in checkpoints 2, 3 and 5 depend on it.

#### Status instance counts on scale down are unspecified
- **Severity:** low
- **Spec:** `checkpoint_2.md` — under Scale Down, the spec only says to add `Scaling` and that `Scaling` is transient. It gives no `status.instances` values, unlike Scale Up.
- **Test:** `tests/test_checkpoint_2.py::test_scale_down` — `assert result.json["status"]["instances"]["ready"] == 2` in the update response.
- **Inconsistency:** The spec defines ready and starting counts for the scale-up response but not for the scale-down response. Using the new count is a natural reading, but the spec does not state it.

### checkpoint_3

#### Vault tests assert exact error order although the spec says order is not part of the contract
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "Vault error order is not part of the contract." `checkpoint_1.md` also says "Error order is not part of the contract."
- **Test:** `tests/test_checkpoint_3.py::test_vault_update_mixed_errors` — `assert error_pairs == [("spec.meshRef","immutable"), ("spec.template","invalid"), ("spec.updatePolicy","invalid"), ("spec.vaultName","immutable")]`. `tests/test_checkpoint_3.py::test_vault_update_missing_meshref_both` — `assert error_pairs == [("spec.meshRef","immutable"), ("spec.meshRef","invalid")]`.
- **Inconsistency:** Both tests compare ordered lists sorted by field and then type. The spec explicitly disclaims ordering for vault errors, and the "sort by field, then type" rule does not appear until `checkpoint_4.md`. An implementation that returns the same errors in another order fails at checkpoint 3.

#### Changing meshRef to a missing mesh must produce exactly two errors on one field
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`spec.meshRef` must point to an existing mesh on create and update." It also says "Changing either field on update produces an `immutable` error on that field." The spec never says whether both checks apply to the same value or whether the immutability check alone is enough.
- **Test:** `tests/test_checkpoint_3.py::test_vault_update_missing_meshref_both` — the errors must be exactly `[("spec.meshRef","immutable"), ("spec.meshRef","invalid")]`.
- **Inconsistency:** An implementation that reports only the immutable violation, on the grounds that the field cannot change and so its target is moot, fails because the test requires an exact two-element list.

#### Vault readiness must be recomputed on describe, and resume must count as settled without a mesh describe
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`Ready` reflects parent mesh stability." and "On create, `Ready = "True"` when the parent mesh has `status.stable = true`." `checkpoint_2.md` says the resume transient resolves "On the next `describe`" of the mesh.
- **Test:** `tests/test_checkpoint_3.py::test_vault_ready_after_mesh_resume` — after the mesh resumes, and without any `mesh describe`, `vault describe` must report `Ready == "True"`.
- **Inconsistency:** The spec defines `Ready` only at create time. The mesh's resume response shows `starting > 0`, which is a transitional state, and the spec ties resolution to the mesh's next describe. The test needs both live recomputation and a mesh that counts as stable right after resume, and neither behavior is stated. `tests/test_checkpoint_7.py::test_regression_vault_readiness_tracks_mesh_stability` explicitly calls `mesh describe` first, which suggests the authors saw this ambiguity.

### checkpoint_4

#### Disabling authentication on update always fails because of the stored default digestAlgorithm
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "When authentication is disabled: `digestAlgorithm` must be absent." The Defaults table gives `digestAlgorithm` the default `"SHA-256"` "only when authentication is enabled". `checkpoint_2.md` says "Do not re-run create-time defaults for omitted fields during update."
- **Test:** `tests/test_checkpoint_4.py::test_auth_disable_update_revalidates_merged_state` — an update with only `authentication.enabled: false`, on a mesh created with defaults, must fail with `("spec.access.authentication.digestAlgorithm","forbidden")`.
- **Inconsistency:** The test treats the create-time default as if the user had explicitly set it. It is just as reasonable to drop the conditional default once its condition no longer holds. Under the test's reading, no update without an explicit deletion can ever disable authentication, and the spec defines no deletion mechanism for that field.

### checkpoint_5

#### The base of the failing command index is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "If line `<index>` starts with `FAIL:`, set ... `status.detail = "command <index> failed: <reason>"`". The spec never says whether the index starts at 0 or 1.
- **Test:** `tests/test_checkpoint_5.py::test_task_fail_prefix` and `test_task_partial_failure` — `"command 0 failed: disk full"` for the first line and `"command 2 failed: disk full"` for the third line.
- **Inconsistency:** The tests require 0-based indexing. A 1-based reading, natural for "line" numbers, fails these tests.

#### Output and exit code of `run` are unspecified
- **Severity:** low
- **Spec:** `checkpoint_5.md` — the command table says only "Execute the resource" for `run`, with no output shape or exit code for a run that ends `Failed` or `Unknown`.
- **Test:** `tests/test_checkpoint_5.py::test_task_fail_prefix`, `test_snap_unstable_unknown`, `test_rec_unstable_unknown` — `assert_success(result)`, meaning exit 0, and `result.json["status"]["state"]` is read from a full resource envelope.
- **Inconsistency:** The tests require a run that ends `Failed` to exit 0 and print the full resource. The spec never says either thing.

### checkpoint_6

#### The runtime catalog is elided, yet tests assert that versions outside it are rejected
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — the catalog table ends with a `| ... | ... |` row, followed by "Only catalog-listed versions are accepted."
- **Test:** `tests/test_checkpoint_6.py::test_unknown_runtime_version` — `"5.0.0"` must be rejected with `spec.runtime` / `invalid`.
- **Inconsistency:** The `...` row tells the implementer that the catalog contains more versions than are listed. So the implementer cannot know whether `5.0.0` is a catalog version.

#### Placement of the warnings array is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — the spec shows warnings as a standalone JSON document, `{"warnings": [{"field": ..., "message": ...}]}`, and never says how that document combines with the resource output of a successful operation.
- **Test:** `tests/test_checkpoint_6.py::test_deprecated_runtime_update_warning` — reads `result.json["spec"]["runtime"]`, `result.json["warnings"]` and `result.json["status"]` from the same object. `tests/test_checkpoint_8.py::test_trust_store_warning` does the same.
- **Inconsistency:** The tests require `warnings` as a top-level key merged into the resource object. A spec-faithful implementation could wrap the resource instead, for example `{"resource": ..., "warnings": ...}`, or print warnings separately, and it would then fail these tests.

#### The LiveMigration rollback trigger is undefined
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "Only `LiveMigration` supports rollback during an active migration. On rollback: remove the `Migration` condition, remove `status.migration`." The spec never says what triggers a rollback. It also says "While `Migration` is active: Reject changes to `spec.runtime`."
- **Test:** `tests/test_checkpoint_6.py::test_livemigration_rollback` — an update that sets `runtime` back to the source version (`4.0.0` → `3.1.1`) must succeed and clear the migration.
- **Inconsistency:** The test assumes that restoring the source runtime is the rollback operation. Under the spec as written, that update both changes `spec.runtime` during an active migration and is a downgrade, so a spec-faithful implementation would reject it.

### checkpoint_7

No inconsistencies found.

### checkpoint_8

#### Adding regions on update must synthesize create-time defaults
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "When `spec.regions` is present, default discovery to: ..." This conflicts with `checkpoint_2.md`: "Do not re-run create-time defaults for omitted fields during update."
- **Test:** `tests/test_checkpoint_8.py::test_add_regions_on_update_synthesizes_defaults` — after an update that adds `spec.regions` without a discovery section, the response must contain the full default discovery object.
- **Inconsistency:** The checkpoint 2 merge rule says omitted fields get no defaults on update. The test needs region defaults applied anyway, so it encodes one side of a conflict between the two specs.

#### The trustStore warning message must contain the text "trustStore"
- **Severity:** low
- **Spec:** `checkpoint_8.md` — "If the encryption section exists and `trustStore` is missing, emit a non-fatal warning." The spec gives no field or message text for this warning.
- **Test:** `tests/test_checkpoint_8.py::test_trust_store_warning` — `warning["field"] == "spec.regions.local.encryption.trustStore" and "trustStore" in warning["message"]`.
- **Inconsistency:** The spec states neither the warning's field path nor its message wording. The field path is inferable, but the message substring is not.

---

## metric_transform_lang

### checkpoint_1

No inconsistencies found.

### checkpoint_2

#### Spec says exactly one pipeline block, but Part 1 bare-DSL tests still run at checkpoints 2 and 3
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "A file may now contain **schema blocks** and one **pipeline block**" and, in the structure sketch, "# exactly one pipeline block"; also "You must keep all Part 1 behavior".
- **Test:** `tests/test_checkpoint_1.py::test_checkpoint_1_core` (and the other checkpoint_1 tests) — `_skip_for_new_dsl` skips only at checkpoint >= 4, so checkpoint_1 cases such as `assets/checkpoint_1_core/01_all_rows_aggregates/query.mtl` (a bare `aggregate ...` with no `schema`/`pipeline`) must still succeed at checkpoints 2 and 3.
- **Inconsistency:** The grammar sketch requires a pipeline block, yet regression tests require bare Part 1 programs to keep working. An implementer who enforces "exactly one pipeline block" fails every checkpoint_1 regression case.

#### `cast(float as int)` semantics are unspecified, and the test depends on truncation
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Casts: explicit `cast(<expr> as <type>)`." Nothing says whether float to int truncates or rounds. Part 1's only rounding rule is "Rounds half away from zero".
- **Test:** `assets/checkpoint_2_core/15_cast_basic` (`test_checkpoint_2_core_extended`) — `calc price_int = cast(price as int)`, `filter(price_int > 10)`, with a row of `price=10.5`; expected `{"n": 2, "total_qty": 8.0}`.
- **Inconsistency:** The expected value holds only if 10.5 casts to 10 (truncation or banker's rounding). If an implementer reuses the spec's "half away from zero" rule, 10.5 becomes 11, the row passes the filter, and the output is `n=3, total_qty=10`.

#### Arithmetic operators are never defined, but tests use them inside `apply`
- **Severity:** low
- **Spec:** `checkpoint_1.md` — `apply(<transform_expr>, <new_col_name>)`, where the only listed transforms are `len`, `day`, `month`, `year`, `round`. `checkpoint_2.md` — "Same expression language as Part 1". Neither spec lists `+ - * /` or their typing. They appear only in examples such as `revenue: float = price * quantity`.
- **Test:** `assets/checkpoint_2_core/16_regression_filter_apply` — `apply(value * 2.0, value)`. `assets/checkpoint_2_hidden/06_params_in_apply` — `apply(price * param("multiplier"), price)`. `assets/checkpoint_2_core/12_post_agg_calc_simple` — `total / n` (float / int).
- **Inconsistency:** Arithmetic in `apply`, and int/float result typing, must be inferred from examples. A reader of the Part 1 grammar would reject `apply(value * 2.0, ...)` as an unknown transform.

#### Null arithmetic propagation is asserted at checkpoint 2 before nulls are specified
- **Severity:** low
- **Spec:** `checkpoint_2.md` says nothing about arithmetic on null aggregate values. Null propagation is defined only in `checkpoint_3.md` ("Functions propagate nulls").
- **Test:** `assets/checkpoint_2_hidden/01_empty_input_with_calcs` — header-only CSV, `calc doubled = total_rev * 2.0 ... @stage(post_agg)`; expected `{"n": 0, "total_rev": null, "doubled": null}`.
- **Inconsistency:** The test requires `null * 2.0 → null`. Under the checkpoint_2 spec alone, an implementation could reasonably raise a runtime error (exit 4) instead.

#### Spec example uses infix `starts_with`, but the spec defines it as a function
- **Severity:** low
- **Spec:** `checkpoint_2.md` — the example has `filter(price >= param("price_min") & promo_code starts_with param("promo_prefix"))`, but the rules say "Supported string ops ... as functions: `starts_with(str, prefix)`".
- **Test:** `assets/checkpoint_2_core/06_string_ops_basic` — `starts_with(promo_code, 'Q3')` in function form.
- **Inconsistency:** The spec's own example contradicts its stated function-call syntax. The tests follow the function form, so the infix example is wrong.

#### Error-case META declares exit 1 with a `type_error` message
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "**Use of aggregate aliases in pre-stage calc**: exit `1`" (that is, `bad_dsl`).
- **Test:** `assets/checkpoint_2_error/05_pre_stage_calc_uses_agg_alias/META.yaml` — `status_code: 1` together with `stderr: ERROR:type_error:.*n.*`.
- **Inconsistency:** The META pairs exit code 1 with the `type_error` label, which belongs to exit 2. `run_case` asserts only a nonzero exit, so grading is unaffected, but the test data is self-contradictory.

### checkpoint_3

#### Malformed timestamp in a "valid" row is counted in the expected totals
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "Records are bad when: ... Timestamp parsing fails" and "Non-strict mode: bad records skipped silently". `checkpoint_1.md` — timestamps parse as ISO 8601.
- **Test:** `assets/checkpoint_3_hidden/04_many_files` (`test_checkpoint_3_hidden`) — `file10.csv` contains `2025-09-14T08:010:00Z,100.0` (a three-digit minute field); expected `{"n": 10, "total": 550.0}`.
- **Inconsistency:** `08:010:00` is not valid ISO 8601, so a spec-faithful non-strict run drops that row and outputs `{"n": 9, "total": 450.0}`. The expected value can be reached only by a parser that accepts the malformed timestamp.

#### Textual `NaN` is both a null marker and a bad-record condition
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Default markers: empty field, `null`, `NULL`, `NaN`" but also, under "Records are bad when", "Textual NaN values in numeric fields (treated as null)".
- **Test:** `assets/checkpoint_3_hidden/05_mixed_null_markers_multi_file` — a row with `value=NaN`; expected `{"n": 4, "total": 30.0, "val_count": 2}`.
- **Inconsistency:** The spec lists NaN as a bad-record trigger, which in non-strict mode would drop the row and give `n=3`. The test encodes the other reading, where NaN is a plain null and the row is kept.

#### Extensionless input under `--format auto` must exit 3
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`--format` (optional): default `auto` (detect by extension per file). If set to `csv` or `tsv` or `parquet`, **force** that format for files where the extension is ambiguous". The spec never says what `auto` does with no extension.
- **Test:** `tests/test_checkpoint_3.py::test_checkpoint_3_edge_format_auto_ambiguous` — input file `input` (CSV content, no extension), `assert result.returncode == 3`.
- **Inconsistency:** The spec doesn't say whether an undetectable format is an error, a CSV fallback, or a config error. The test fixes the exact exit code 3, and an implementation that falls back to CSV fails.

### checkpoint_4

#### Full outer join keeps a row whose projected `timestamp` is null and windows it
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "**Missing timestamps:** If a row post-`project` lacks a `timestamp` (null) it cannot be windowed; such rows are **bad** (strict: fail; non-strict: drop)." Separately, the normalization rules never define where null group keys sort.
- **Test:** `assets/checkpoint_4_hidden/05_join_full_outer` (`test_checkpoint_4_hidden`) — the project uses `W.timestamp as timestamp`. The unmatched POS row (`orange`, `10:20`) has a null `W.timestamp`, yet the expected output's first element is `{"window_start": "2024-01-01T10:00:00Z", ..., "location": null, "item": null, "web_rev": null, "pos_total": 8.0, "pos_count": 1, "web_count": 0}`.
- **Inconsistency:** A spec-faithful implementation drops that row, which leaves two output rows. The test instead puts the row in the 10:00 window, apparently using P's timestamp, and sorts null group keys before strings, which is also unspecified.

#### Regression case expects recursive directory traversal without `recursive: true`
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "`--recursive` (optional): when an `--input` is a directory, traverse subdirectories. Default: **off**." `checkpoint_4.md` — per-source `recursive: true` is the config switch ("Glob expansion + (optional) recursion enumerates files").
- **Test:** `assets/checkpoint_4_regression/33_recursive_directory` — `ingest.yaml` has `inputs: ["data"]` and no `recursive` key, and ARGS have no `--recursive`. Files are `data/y.csv` (2 rows) and `data/sub/x.csv` (1 row); expected `{"n": 3}`.
- **Inconsistency:** With recursion off by default, only `data/y.csv` is read, so the result is `{"n": 2}`. The expected value requires recursing into `data/sub`.

#### `--ingest-config` is "required", but prior-checkpoint tests still call `--input` without it
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`--ingest-config` (required here)". The CLI synopsis no longer lists `--input`.
- **Test:** `tests/test_checkpoint_2.py` and `tests/test_checkpoint_3.py` have no skip for checkpoint 4 and run as regression there (checkpoint_4 does not set `include_prior_tests: false`). For example, `assets/checkpoint_3_core/01_multi_input_union` ARGS are `--input a.csv --input b.csv --dsl pipeline.mtl`, and checkpoint_2 cases are rewritten by `normalize_args` to `--input input.csv ...`. None of them passes `--ingest-config`.
- **Inconsistency:** An implementation that enforces the "required" flag fails every checkpoint 2 and 3 regression test at checkpoint 4. The tests require the Part 3 `--input` path to keep working with no config.

#### Single-source pipelines with no `sources {}` block must bind the config's source implicitly
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — sources are bound via `sources { web as W, ... }`. "If `sources { ... }` is present but no `join` appears, it's a **DSL syntax error (1)**". The spec never says how a pipeline without `sources {}` consumes sources declared in `--ingest-config`.
- **Test:** all of `assets/checkpoint_4_regression/*` (for example `01_group_by_single`). `ingest.yaml` declares one source `main`, the DSL has no `sources` block, and the pipeline must aggregate that source's rows.
- **Inconsistency:** The implicit binding of an unreferenced config source to the pipeline is never stated. An implementer could reasonably treat unreferenced sources as unused, which produces empty input, or as a config error.

#### `cast` targets a column that a prior `rename` removed, but success is expected
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "apply source `mapping` → (`drop`, `rename`, `cast`, `defaults`) in that sequence", and config error 5 on "invalid mapping directives".
- **Test:** `assets/checkpoint_4_hidden/07_mapping_comprehensive` (also `checkpoint_5_hidden/05_mapping_comprehensive`) — pos source has `rename: { amt: price }` then `cast: { amt: float }`; expected is a normal successful result.
- **Inconsistency:** After the rename, `amt` no longer exists when `cast` runs. Whether that is a silent no-op or an invalid directive (exit 5) is unspecified, and the test assumes a no-op.

#### Unreadable ingest config is assigned two different exit codes
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "**5 CONFIG error** on: `--ingest-config` missing/invalid/malformed" and also "**3 I/O error** on: unreadable config".
- **Test:** `assets/checkpoint_4_spec_error/01_unreadable_ingest_config/META.yaml` — `status_code: 3`, `stderr: ERROR:bad_io:.*config.*`.
- **Inconsistency:** The spec gives a missing config file both exit 5 and exit 3. `run_case` checks only for a nonzero exit, so grading is unaffected, but the spec is self-contradictory.

### checkpoint_5

#### Tests require the `--input` path that the spec makes optional
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — the CLI synopsis has no `--input`. "The resumption logic (below) applies to any files discovered via config or `--input` style from Part 3 (if you still support that code path)."
- **Test:** `tests/test_checkpoint_5.py::test_checkpoint_5_edge_meta_out_omitted` and `::test_checkpoint_5_edge_resume_output_stable` (`--input input.csv ...`), plus `assets/checkpoint_5_hidden/12_single_source_window_params`, `15_single_source_aggregates`, and `17_post_agg_lag` (ARGS `--dsl pipeline.mtl --input sales.csv --out out.json`).
- **Inconsistency:** The spec presents `--input` support as optional, but these tests fail for any implementation that dropped it.

#### Full outer join null-timestamp row (same issue as checkpoint 4)
- **Severity:** high
- **Spec:** `checkpoint_4.md` (in force at checkpoint 5) — "If a row post-`project` lacks a `timestamp` (null) it cannot be windowed; such rows are **bad** (... non-strict: drop)."
- **Test:** `assets/checkpoint_5_hidden/03_join_full_outer` — the expected output includes `{"window_start": "2024-01-01T10:00:00Z", ..., "location": null, "item": null, "pos_total": 8.0, ...}` for the unmatched POS row, whose projected `W.timestamp` is null.
- **Inconsistency:** A spec-faithful implementation drops this row and emits two rows, not three.

#### Regression case expects recursive traversal without `recursive: true` (same issue as checkpoint 4)
- **Severity:** high
- **Spec:** `checkpoint_3.md` — recursion "Default: **off**". `checkpoint_4.md` — per-source `recursive: true` enables it.
- **Test:** `assets/checkpoint_5_regression/33_recursive_directory` — `inputs: ["data"]` with no `recursive` key; expected `{"n": 3}`, which requires reading `data/sub/x.csv`.
- **Inconsistency:** Without recursion, only `data/y.csv` is read, so the result is `{"n": 2}`.

#### Regression tests use an undeclared `regression` marker
- **Severity:** medium
- **Spec:** not specified. `config.yaml` declares no custom `markers`, and the documented categories are unmarked (CORE), `functionality`, and `error`.
- **Test:** `tests/test_checkpoint_5.py::test_checkpoint_5_regression` — decorated with `@pytest.mark.regression` (48 cases).
- **Inconsistency:** The `regression` marker is not declared, so these cases will likely be categorized as CORE (or trip strict-marker checks) rather than as regression or functionality. That makes all 48 prior-feature cases count as must-pass core tests for checkpoint 5.

#### Missing version header is given both exit 1 and exit 6
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "`1` DSL syntax/parse error (now includes missing/invalid version header)" versus "**Exit 6 (Version/Resume error)** on: Missing `mtl_version` header."
- **Test:** `assets/checkpoint_5_spec_error/01_missing_version_header/META.yaml` — `status_code: 6`.
- **Inconsistency:** The spec contradicts itself. The test checks only for a nonzero exit, so grading is unaffected, but an implementer cannot tell which code is correct.

---

## migrate_configs

### checkpoint_1

#### INI serialization of arrays and nested objects requires Python `repr`
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — not specified. The spec only says "Preserve the original format of each file" and "Values can be strings, numbers, booleans, null, arrays, or objects". No example shows an array or nested object written into an INI file.
- **Test:** `tests/test_checkpoint_1.py::test_checkpoint_1_core_extended[deep_merge_yaml]` expects `infra/settings.ini` to contain `handlers = ['console', 'file']`. `test_checkpoint_1_hidden[deep_merge_nested]` expects `handlers = ['console', 'metrics']` and `flags = {'rollout': 0.75, 'experimental': True, 'canary': True}`. The INI normalizer compares these values as raw strings and only lowercases values that are exactly `true`/`false`.
- **Inconsistency:** The tests require Python `str()`/`repr()` output (single quotes, `True`). A spec-faithful implementation that writes JSON-style values such as `["console", "file"]` or `{"rollout": 0.75, "experimental": true}` fails, and nothing in the spec points to the Python repr.

#### `merge_data` glob semantics assume globstar (`**` matches zero directories)
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`glob` is a Unix shell-style glob relative to the target directory." Example 2 uses `"glob": "**/*"` and shows the root-level `config.yaml` updated.
- **Test:** `tests/test_checkpoint_1.py::test_checkpoint_1_hidden[scoped_merge_glob]` uses `"glob": "services/**/*.yaml"` and expects `services/api.yaml` and `services/cache.yaml` to match. `deep_merge_yaml` and others use `"**/*"` and expect root files such as `app.json` to match.
- **Inconsistency:** Under classic Unix shell-style matching (`fnmatch`), `services/**/*.yaml` needs two slashes and does not match `services/api.yaml`, and `**/*` does not match a root file. The tests encode the globstar reading, where `**/` matches zero or more directories. Example 2 supports that reading only for `**/*`, and the spec never states it for the `services/**/*.yaml` case.

### checkpoint_2

#### `merge_data` without a `glob` field applies to every file
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "`merge_data` rules must only run against files whose relative path matches their `glob`". `checkpoint_2.md` Example 4 shows a `merge_data` rule with no `glob` that is applied.
- **Test:** `tests/test_checkpoint_2.py::test_checkpoint_2_core_extended[combined_defaults]` and `test_checkpoint_2_hidden[lexicographic_rule_order]` use `merge_data` with no `glob` and expect it to apply to all 10 config files.
- **Inconsistency:** Checkpoint 1 makes `glob` the gate for `merge_data` and never says what happens without one. The match-all default is inferable only from checkpoint 2 Example 4, which shows a single file.

### checkpoint_3

#### Inheritance parents and the inheritance config file are silently excluded from rule application
- **Severity:** high
- **Spec:** `checkpoint_1.md` — "applies transformation rules from a `rules.json` file to all config files in a target directory". `checkpoint_2.md` Example 4 and the `combined_defaults` test make a glob-less `merge_data` apply to every file. `checkpoint_3.md` never says that parent files or the `--inheritance` JSON are skipped.
- **Test:**
  - `tests/test_checkpoint_3.py::test_checkpoint_3_core_extended[inheritance_with_rules_json]` applies `set_env` (`replace_value environment=production`). The expected stdout lists only `inheritance/json/app.json`, but `inheritance/json/base.json` contains `"environment": "development"`.
  - `test_checkpoint_3_core_extended[inheritance_arrays_with_rules]` expects only `services_app.json`, but `services_base.json` has `services[?enabled=true].host` = `localhost`.
  - `test_checkpoint_3_hidden[legacy_rule_after_inheritance]` applies `b_force_env`, yet `base.json` is absent from the expected events.
  - `test_checkpoint_3_hidden[rule_order_with_inheritance]` applies a glob-less `merge_data {"environment": "qa"}`. The expected stdout lists only `order_app.json`, but `base.json` (environment `development`) and `inheritance/default.json` (no `environment` key) would both change.
- **Inconsistency:** A spec-faithful implementation also transforms `base.json`/`services_base.json`, which sit in the target directory, and merges into `inheritance/default.json`. It then emits extra `file_updated` events, and `_assert_events` compares the full event list, so it fails. The tests assume that parent configs and the inheritance config file are not themselves migrated, and the spec never states this.

#### Spec Example 7 contradicts the stated "all config files" rule
- **Severity:** medium
- **Spec:** `checkpoint_3.md` Example 7 — `base.json` (`"environment": "development"`) and `app.json` sit side by side, rule `set_env` sets `environment` to `production`, and the output shows only `{"event": "file_updated", "file": "app.json", "rules_applied": ["set_env"]}`.
- **Test:** The same expectation appears in `test_checkpoint_3_core_extended[inheritance_with_rules_json]`.
- **Inconsistency:** Under checkpoint 1's rules, `base.json` is a config file in the target directory, so `set_env` should change it and emit an event. The example output is internally wrong unless parents are excluded, and no spec text says they are.

#### Missing `--inheritance` file treated as an "invalid inheritance config" error
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "**Invalid inheritance config**: Exit with code 1, print `Error: invalid inheritance config: inheritance.json`". The spec does not cover a path that does not exist.
- **Test:** `tests/test_checkpoint_3.py::test_checkpoint_3_errors[missing_inheritance_file]` passes `--inheritance configs/inheritance/not_found.json` and expects exit 1 with `^Error: invalid inheritance config: .*not_found\.json$`. Only `^Error:` is asserted.
- **Inconsistency:** The test reads a nonexistent file as "invalid". That reading is reasonable, but the spec never states it.

### checkpoint_4

#### Inheritance resolution behavior contradicts checkpoint 3 (directive kept, parent sometimes not merged)
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "Merging: Deep merge parent into current config", "Directive Removal: Remove the inheritance directive key", and "A file emits `file_updated` if inheritance OR rules changed it". `checkpoint_4.md` lists "1. Inheritance Resolution (if `--inheritance` flag provided)" as the first phase.
- **Test:**
  - `tests/test_checkpoint_4.py::test_checkpoint_4_core_extended[inheritance_reference_update]` runs with `--inheritance configs/inheritance/default.json`. It expects `app.yaml` = `extends: common/base.yaml / app: myapp / environment: staging`, which keeps the directive and does not merge `timeout`/`region` from `base.yaml`. It expects no inheritance-resolution `file_updated` events.
  - `test_checkpoint_4_hidden[inheritance_multi_reference_update]` likewise expects `apps/service_refs/api.yaml` = `extends: ../../shared/base.yaml / service: api`, with nothing merged.
  - `test_checkpoint_4_core_extended[multiphase_inheritance_move]` expects `deploy/production.yaml` to contain `extends: ../base.yaml` and the merged `timeout: 30`, `region: us-west-2`.
- **Inconsistency:** Checkpoint 3 resolution would remove `extends` and merge the parent, leaving no reference to rewrite. The checkpoint 3 tests, still run as regressions (for example `inheritance_basic_yaml`), assert that behavior. The checkpoint 4 tests also disagree with each other. One test expects the parent merged in while another expects it absent, and both run with the same `--inheritance` file, so no single consistent implementation passes all of them.

#### Spec Examples 5 and 9 contradict checkpoint 3 directive removal and each other
- **Severity:** high
- **Spec:** `checkpoint_4.md` Example 5 runs with `inheritance.json` and shows `app.yaml (after)` as `extends: common/base.yaml / app: myapp`, with no `timeout`/`region` merged and no directive removed. Example 9 shows "After phase 1 (inheritance resolution), app.yaml: `extends: base.yaml / app: myapp / timeout: 30`", which merges the parent but keeps the directive. `checkpoint_3.md` says "Remove the inheritance directive key ... after merging".
- **Test:** The `inheritance_reference_update` and `multiphase_inheritance_move` tests (see the finding above) mirror Examples 5 and 9 respectively.
- **Inconsistency:** Checkpoint 4 silently redefines inheritance resolution so the directive survives, which contradicts checkpoint 3's spec and tests. Example 5 also omits the merge that Example 9 performs, under the same inheritance config.

#### Spec Example 9 is internally wrong for `base.yaml`
- **Severity:** medium
- **Spec:** `checkpoint_4.md` Example 9 — `add_environment` is a glob-less `merge_data` (applies to all files), and `move_to_deploy` is a `content_rename` with `file_pattern: "*.yaml"` and `new_path: "deploy/${env}.yaml"`. The output shows only `app.yaml` updated and moved, and `base.yaml` unchanged.
- **Test:** `tests/test_checkpoint_4.py::test_checkpoint_4_core_extended[multiphase_inheritance_move]` narrows `file_pattern` to `"app.yaml"` and omits `base.yaml` (and `inheritance/default.json`) from the expected `file_updated` events. It does include the identical `inheritance/default/case.json`.
- **Inconsistency:** Following the spec's rules, `base.yaml` would gain `environment: production` and emit `file_updated`. It would then also match `*.yaml` and be renamed to `deploy/production.yaml`, which collides with `app.yaml` and exits with an error. The test again requires that parent files and the inheritance config are skipped by content rules, and no checkpoint states that rule.

#### `relocate_files` moves non-config (`.log`) files
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Files with other extensions should be ignored." `checkpoint_4.md` — "Your tool can now rename and move config files".
- **Test:** `tests/test_checkpoint_4.py::test_checkpoint_4_hidden[relocate_files_recursive_pattern]` expects `logs/archive/2024-01-01/app.log` → `logs_flat/2024-01-01/app.log` (and the 2024-01-02 file) as `file_relocated` events.
- **Inconsistency:** A spec-faithful implementation that limits processing to config extensions emits nothing for `.log` files. The test encodes the reading that relocation applies to any file that matches the pattern.

#### What makes a `source_pattern` "invalid" is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "**Invalid glob pattern:** `Error: invalid file pattern in rule 'rename_services': *.{yaml`". The only invalid example is a `file_pattern`. `source_pattern` uses checkpoint 2 `$variable` syntax.
- **Test:** `tests/test_checkpoint_4.py::test_checkpoint_4_errors[invalid_relocate_pattern]` expects exit 1 for `"source_pattern": "environments/${env"`.
- **Inconsistency:** Checkpoint 2 pattern syntax has no `${...}` form and defines no invalid patterns, so an implementation could reasonably treat `${env` as a literal component that matches nothing (exit 0). The spec does not say this pattern must be rejected.

#### Example 4 uses `*` in `new_path`, which has no defined meaning
- **Severity:** low
- **Spec:** `checkpoint_4.md` Example 4 — `"path_pattern": "temp/*.yaml", "new_path": "configs/*.yaml"`. Pattern syntax says "`*` matches any component without capturing" and "Use captured variables in `new_path` with `${variable}` syntax".
- **Test:** `tests/test_checkpoint_4.py::test_checkpoint_4_core_extended[content_then_relocate]` uses `"path_pattern": "temp/$name.yaml", "new_path": "deploy/${name}.yaml"` instead.
- **Inconsistency:** The example relies on a non-capturing `*` (also a partial component, `*.yaml`) being substituted into `new_path`, which the spec's own rules do not allow. The test sidesteps the example rather than following it.

### checkpoint_5

#### Validation ignores parent files and the inheritance config file
- **Severity:** high
- **Spec:** `checkpoint_5.md` — `require_keys` "Applies to all config files in the target directory" and "Fails if any required key is missing".
- **Test:**
  - `tests/test_checkpoint_5.py::test_checkpoint_5_core_extended[inheritance_validation_pass]` writes `configs/inheritance.json` (`{"yaml": {"pattern": "extends"}}`) inside the target directory and applies `require_keys ["timeout"]`. It expects exit 0 and only `{"event": "file_updated", "file": "inheritance/app.yaml", "rules_applied": []}`.
  - `test_checkpoint_5_hidden[inheritance_validation_failure]` expects a single `validation_failed` event for `inheritance/app.yaml`, although `inheritance/base.yaml` (`region: us-west-2`) and `inheritance.json` also lack `timeout`.
- **Inconsistency:** `configs/inheritance.json` is a `.json` config file in the target directory with no `timeout` key, so a spec-faithful implementation emits `validation_failed` for it and exits 1 in the "pass" case. In the failure case, the same implementation also reports `inheritance/base.yaml`. The tests assume the inheritance config file and parent files are excluded from validation, and the spec never states this.

#### Max-length error message wording is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — gives only the min form: "value at key 'name' length 2 is less than min length: 3". No max-length format is given.
- **Test:** `tests/test_checkpoint_5.py::test_checkpoint_5_hidden[validate_name_length_max]` expects the exact `error` value `"value at key 'app.name' length 25 is greater than max length: 20"`. Event dicts are compared exactly.
- **Inconsistency:** Implementers must guess "is greater than max length" (as opposed to, say, "exceeds max length", by analogy with the numeric "exceeds max: 300"). The exact string is not stated.

#### Validation-rule schema errors required although the spec never asks for schema validation
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Rules file is always valid JSON with correct schema (you don't need to validate rule schema beyond what's needed to apply them)". `checkpoint_5.md` defines no error behavior for malformed validation rules. It says only "Validation rules must have `scope: "validation"` field", and `checkpoint_4.md` says "Rules without `scope` field default to content transformation rules".
- **Test:** The `tests/test_checkpoint_5.py::test_checkpoint_5_errors` cases `require_keys_missing_keys` (`keys: []`), `unique_array_missing_field`, `validate_type_invalid_expected_type` (`numberish`), `validate_value_missing_constraint`, and `validation_rule_missing_scope` (`require_keys` with no `scope`) all expect exit 1 with an `Error:` line on stderr.
- **Inconsistency:** None of these error conditions appear in the checkpoint 5 spec. For `validation_rule_missing_scope`, checkpoint 4's default-scope rule suggests treating the rule as a content rule, which is an unknown type and arguably a no-op, rather than a fatal error. An implementation that trusts the checkpoint 1 "correct schema" guarantee would exit 0 for several of these.

---

## mocked_http

### checkpoint_1

#### HTTP log `http_req` / `http_res` contents are unspecified
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Log each HTTP request and response pair at `info` with: `http_path`, `http_method`, `http_host`, `http_req`, `http_res`" (no definition of what `http_req`/`http_res` hold)
- **Test:** `tests/test_checkpoint_1.py::test_http_log_required_fields` — `assert payload["http_req"] == ""` and `assert payload["http_res"] == "ok"`
- **Inconsistency:** The test requires `http_req` to be the raw request body and `http_res` to be the raw response body. The spec never says so, and an implementer could reasonably log a request/response dump or a structured object in those fields.

#### Test uses an undocumented log level value `warning`
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "`HM_LOG_LEVEL` | `info` | Log level: `debug`, `info`, `warn`, `error`"
- **Test:** `tests/test_checkpoint_1.py::test_duplicate_key_override_warns` — starts the server with `extra_env={"HM_LOG_LEVEL": "warning", ...}` and asserts a warning log line appears
- **Inconsistency:** `warning` is not one of the four allowed values. An implementation that validates `HM_LOG_LEVEL` strictly may reject it or fall back to a level that suppresses the warning, so the test asserts behavior for an input outside the spec.

#### File load order across files is unspecified but determines "last loaded wins"
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Scan `HM_TEMPLATES_DIR` recursively. Load every `.yaml` and `.yml` file. Merge all loaded objects into one ordered list." and "If multiple mocks use the same `key`, the last loaded mock wins."
- **Test:** `tests/test_checkpoint_1.py::test_duplicate_keys_use_last_definition` (`a.yaml` then `z.yaml`, expects `second`) and `::test_duplicate_key_override_warns` (`a.yaml`/`b.yaml`, expects `second`)
- **Inconsistency:** The tests assume files load in sorted path order. The spec never defines the file order, and plain directory-walk order (for example `os.walk`) is filesystem-dependent, so a conforming implementation could load `z.yaml` first.

### checkpoint_2

#### Missing `body_from_file` must fail startup, but the spec never says so
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Resolve the path relative to `HM_TEMPLATES_DIR`. Use a stable snapshot of the file contents for a loaded configuration." (no failure behavior stated)
- **Test:** `tests/test_checkpoint_2.py::test_missing_body_from_file_rejects_startup` — `assert failure.returncode != 0`
- **Inconsistency:** The spec says nothing about a missing file. An implementation could skip the behavior, serve an empty body, or return an error at request time. The test requires a startup failure.

#### Body render failure must yield a non-200 response, which is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`gJsonPath` ... Return a render error when `data` is not valid JSON." The spec does not say what HTTP response a render error in a reply body produces. `checkpoint_1.md` defines render-error handling only for conditions.
- **Test:** `tests/test_checkpoint_2.py::test_gjson_invalid_json_render_error` — `assert response.status_code != 200` (marked both `functionality` and `error`)
- **Inconsistency:** The spec does not define the HTTP outcome when a matched behavior's body fails to render. An implementation that sends the configured `status_code` 200 with an empty or partial body is not contradicted by any spec text.

#### Regex tests depend on non-Go string-literal escaping in templates
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — Go-style template syntax (`{{ .Value | functionName "arg" }}`, raw strings with backticks). Escape rules inside `"..."` literals are not specified.
- **Test:** `tests/test_checkpoint_2.py::test_helper_functions_gjson_regex_and_hmac` (core), `::test_additional_helper_functions`, `::test_regex_find_all_submatch_index_ordering`. After Python and YAML processing, the template text is `regexFindFirstSubmatch "(\w+)@" $email` and `"(\w+)-(\d+)"`.
- **Inconsistency:** In Go `text/template`, which the syntax mirrors, `"\w"` is an invalid escape and causes a parse error. The tests only pass if unknown escapes are preserved literally. That is one reading of an undefined rule, and a Go-faithful engine fails the core test.

### checkpoint_3

#### `send_http` with GET can never be captured by the webhook sink
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "`send_http` ... Make an outbound HTTP request as a side effect", with `method` as a required field
- **Test:** `tests/test_checkpoint_3.py::test_send_http_no_body` — `send_http` uses `method: GET` against `webhook_sink`, then calls `webhook_sink.wait_for_count(1)` and checks `webhook_sink.requests[0].path == "/hook"`
- **Inconsistency:** The `webhook_sink` handler in `tests/conftest.py` defines only `do_POST`. A GET gets a 501 and is never recorded. A correct implementation sends the GET, but the test times out on `wait_for_count(1)`, so no implementation can pass it.

### checkpoint_4

#### `values: enabled: yes` parses as a boolean in YAML 1.1
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`Behavior` and `AbstractBehavior` may define `values` as an arbitrary map." YAML version and scalar typing are not specified.
- **Test:** `tests/test_checkpoint_4.py::test_values_in_expect_condition` — parent `values: enabled: yes`, child condition `'{{ .Values.enabled | eq "yes" }}'`, expects `200 matched`
- **Inconsistency:** With PyYAML (the parser in the test environment) or Go `yaml.v2`, `yes` loads as boolean `true`, so `eq "yes"` is false (or errors in Go) and the request returns 404. The test passes only with a YAML 1.2 parser, a requirement the spec never states.

#### "Required fields" for a skipped-extension child are never enumerated
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "When extension is skipped, validate and load the child with only its own fields. If required fields are still missing, fail validation." `checkpoint_1.md` names only `key` as required.
- **Test:** `tests/test_checkpoint_4.py::test_rejects_invalid_config[missing_parent_invalid_child]` — a Behavior with `key`, `extend: missing-parent`, and a `sleep` action but no `expect`, expects startup failure
- **Inconsistency:** No spec text makes `expect` or `expect.http` required for a `Behavior`. The validation tables list allowed fields, not required ones. An implementation that requires only `key` would load this child and pass validation.

#### `Template` allowed-field lists contradict each other
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "A `Template` may contain only `key` and `template`." versus the Validation table "`Template` | `key`, `kind`, `template`"
- **Test:** All `Template` fixtures in `tests/test_checkpoint_4.py` (for example `test_extend_merges_child_values`) include `kind: Template`
- **Inconsistency:** A literal reading of the first sentence rejects every `Template` that carries `kind`. The tests follow the table, so the prose rule is wrong as written.

### checkpoint_5

#### Admin POST body format (YAML) is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "`POST /api/v1/templates` — Accept mock definitions in the request body." The same wording appears for `template_sets`. No format or content type is given.
- **Test:** `tests/test_checkpoint_5.py::test_template_crud_and_reload` and every other POST in the file send a raw YAML list with no `Content-Type` header
- **Inconsistency:** An implementer could reasonably accept JSON, given that the GET endpoint returns JSON. Only `checkpoint_6.md` (`omctl` "Send `Content-Type: application/yaml`") hints at YAML, and the checkpoint 5 tests depend on it.

#### API mocks must override filesystem mocks, but load order is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Merge persisted mocks with filesystem mocks into one active set. Apply the existing duplicate-key rule: last loaded wins." The relative order of filesystem and persisted mocks is not stated.
- **Test:** `tests/test_checkpoint_5.py::test_delete_key_reveals_filesystem_fallback` (core, expects `api` after POST) and `::test_persisted_api_mock_overrides_filesystem_after_restart` (expects `api` after restart)
- **Inconsistency:** The tests require persisted/API mocks to load after filesystem mocks. A conforming implementation that loads persisted mocks first and then the filesystem would serve `filesystem`.

#### Tests assume immediate visibility after DELETE despite the "eventual-reload window"
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "After any mutating admin request, make the resulting change visible to later requests within a bounded eventual-reload window."
- **Test:** `tests/test_checkpoint_5.py::test_sets_survive_restart_and_delete_all` — calls `DELETE /api/v1/templates`, then immediately `api_response = requests.get(.../temporary-api)` and later `assert api_response.status_code == 404` with no `wait_until`. The same pattern appears in `tests/test_checkpoint_6.py::test_omctl_push_recursive_no_key` (`root_response`/`child_response` must be 404 right after DELETE).
- **Inconsistency:** The spec explicitly allows delayed visibility, and other tests poll with `wait_until`. An implementation that reloads on a short interval satisfies the spec but fails these assertions.

### checkpoint_6

#### `omctl` must be `omctl.py` beside the entrypoint, which the spec never states
- **Severity:** high
- **Spec:** `checkpoint_6.md` — "# `omctl` — Add a CLI tool for remote admin operations." No file name, location, or invocation is given.
- **Test:** `tests/test_checkpoint_6.py` fixture `omctl_path` — `Path(script_token).with_name("omctl.py")`, run as `[sys.executable, str(omctl_path), "push", ...]` in `test_omctl_push_delete_set`, `test_omctl_push_recursive_no_key`, and `test_omctl_push_reload_disabled` (all core)
- **Inconsistency:** The tests require a Python script named exactly `omctl.py` in the same directory as the entrypoint, run with the test harness's interpreter (so it can only use test-env dependencies). Nothing in the spec tells the implementer this. An `omctl` subcommand of the main entry, an `omctl` executable, or a differently located script all fail.

#### Default hot reload conflicts with the checkpoint 2 file-snapshot regression test
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "`HM_TEMPLATES_DIR_HOT_RELOAD` | `true` ... creations, edits, and deletions under the templates directory must become visible without restart." `checkpoint_2.md` says "Use a stable snapshot of the file contents for a loaded configuration."
- **Test:** `tests/test_checkpoint_2.py::test_body_from_file_cached_across_requests` (regression at checkpoint 6+) — edits `files/r.txt` under the templates directory without disabling hot reload, then expects the next request to still return `v1`
- **Inconsistency:** From checkpoint 6 on, hot reload defaults to on, and the edited file sits under the templates directory, so the spec says the edit must become visible. The test passes only if the reload is slow enough to miss the immediate second request. A fast or per-request reload fails it. The checkpoint 6 counterpart `test_binary_assets_stable_until_reload` correctly sets `HM_TEMPLATES_DIR_HOT_RELOAD=false`.

#### Non-error behavior tests marked `error`
- **Severity:** low
- **Spec:** `checkpoint_6.md` — CORS default `false` and hot-reload disable are normal configuration behaviors
- **Test:** `tests/test_checkpoint_6.py::test_cors_headers_disabled` and `::test_hot_reload_disabled_ignores_edits` are `@pytest.mark.error`
- **Inconsistency:** Neither test exercises an error path. They check normal behavior under a configuration flag, so the ERROR group label is misapplied.

### checkpoint_7

#### Tests require specific Python client libraries and API shapes
- **Severity:** high
- **Spec:** `checkpoint_7.md` — describes Kafka/AMQP behavior and env vars only, with no client library named
- **Test:** `tests/test_checkpoint_7.py` — `_amqp_env`/`_kafka_env` inject fake `pika`, `kafka` (kafka-python), and `confluent_kafka` modules via `PYTHONPATH`. All Kafka/AMQP tests (including core `test_amqp_publish_on_message` and `test_kafka_config_overrides`) pass only if the server uses those modules. The fake `pika` supports only `BlockingConnection`, `channel()`, `basic_consume(on_message_callback=...)`, and `process_data_events`; it has no `start_consuming` or `basic_get`. The fake kafka-python `KafkaConsumer.poll` returns a dict keyed by topic string instead of `TopicPartition`, and its `__next__` raises `StopIteration` when idle.
- **Inconsistency:** A spec-faithful implementation using aiokafka, aio-pika, kombu, or even the standard pika `start_consuming` loop never sees the injected messages and fails every Kafka/AMQP test. These hidden constraints sit entirely outside the spec.

#### Consumer SASL username must be passed even when SASL is disabled
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "A producer or consumer enables SASL only when its resolved username and password are both non-empty."
- **Test:** `tests/test_checkpoint_7.py::test_kafka_config_overrides` — `assert consumer["username"] == "consumer-user"` together with `assert consumer["sasl_enabled"] is False`
- **Inconsistency:** When SASL is disabled, a natural implementation omits SASL credentials from the client config, so the fake records `username == ""`. The test also requires the username to be forwarded to the consumer constructor, which the spec never asks for.

#### Disabled-by-default tests marked `error`
- **Severity:** low
- **Spec:** `checkpoint_7.md` — "`HM_KAFKA_ENABLED` | `false`" and "`HM_AMQP_ENABLED` | `false`"
- **Test:** `tests/test_checkpoint_7.py::test_kafka_disabled_by_default` and `::test_amqp_disabled_by_default` are `@pytest.mark.error`
- **Inconsistency:** These tests check default configuration behavior, not error handling, so the ERROR marker is misapplied.

### checkpoint_8

#### Shape of `actions_performed` entries is not specified
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "`actions_performed` | array | Rendered action results that would execute" and "Action Result Types — `reply_http_action_performed` — Fields: `status_code`, `content_type`, `body`, `headers`"
- **Test:** `tests/test_checkpoint_8.py::test_evaluate_http_success` (core) and many others — `data["actions_performed"][0]["reply_http_action_performed"]`. `::test_evaluate_merged_object_context_values_files` asserts exact equality with `[{"publish_kafka_action_performed": {...}}, {"reply_http_action_performed": {...}}]`.
- **Inconsistency:** The spec names the result types but never says each array item is a single-key object wrapping the fields. A discriminator form such as `{"type": "reply_http_action_performed", ...}` is equally consistent with the text and fails every evaluate test.

#### `publish_kafka.topic` is rendered as a template, but the spec marks only `payload` as templated
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "`topic` | string | yes | Target topic" versus "`payload` | ... | Template-rendered message payload". Other checkpoints mark templated fields explicitly (for example `send_http.url` "Render as a template").
- **Test:** `tests/test_checkpoint_8.py::test_evaluate_merged_object_context_values_files` — action `"topic": "{{.Values.channel}}"`, expected `"topic": "audit"`
- **Inconsistency:** Following the spec's explicit marking, `topic` is a literal string and the result would be `{{.Values.channel}}`. The test requires template rendering of the topic.

#### Custom `reply_grpc` headers must arrive as initial metadata, not trailers
- **Severity:** low
- **Spec:** `checkpoint_8.md` — "`headers` | string map | no | gRPC metadata headers." and "Always include: `grpc-status: 0`, `grpc-message: OK` ... Also include custom headers from `headers`."
- **Test:** `tests/test_checkpoint_8.py::test_reply_grpc_headers` — `metadata = dict(call.initial_metadata() or [])`, `assert metadata.get("x-custom-metadata") == "req-77"`
- **Inconsistency:** The spec groups custom headers with `grpc-status`/`grpc-message`, which are trailers in gRPC, so sending custom metadata as trailers is a defensible reading. The test accepts only initial metadata.

---

## mvvault

### checkpoint_1

#### History tests require chronologically sorted JSON key order
- **Severity:** high
- **Spec:** `checkpoint_1.md` — "`tracked field` History Format ... JSON object key order | Not part of the contract"
- **Test:** `tests/test_checkpoint_1.py::_history_keys` (used by `_assert_history_grew_strictly` in `test_sync_second_observation_updates_only_changed_fields`, `test_sync_likes_null_semantics`, `test_sync_marks_removed_and_restores_entries`, `test_multiple_field_changes_append_only_changed_histories`, `test_likes_change_detection_variants`, `test_reappearance_with_changed_title_updates_removed_and_title`) — `keys = list(history.keys()); assert keys == sorted(keys)` and `assert after_keys[:-1] == before_keys`
- **Inconsistency:** The spec explicitly says key order in history objects is not part of the contract, but these tests fail unless keys are written in ascending chronological order. An implementation that writes newest-first (or any other order) is spec-faithful but fails.

#### Malformed source entry requires literal "Source metadata fetch failure" text
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`sync` must fail as a source metadata fetch failure"; error table: "Source metadata fetch failure | stderr | non-zero | Error message"
- **Test:** `tests/test_checkpoint_1.py::test_sync_rejects_source_entry_missing_tracked_field`, `::test_sync_rejects_source_entry_with_wrong_field_type` — `assert_error(result, contains="Source metadata fetch failure")`
- **Inconsistency:** The spec names an error category and requires only "Error message". It never says stderr must contain that exact phrase, so a message such as "invalid source entry ep1: missing title" fails.

### checkpoint_2

#### Legacy-source tests only work if the HTTP client is `urllib.request.urlopen`
- **Severity:** high
- **Spec:** `checkpoint_2.md` — "Source URL for v1 | Derive from `source_id` using the standard derivation" (`https://media.example.com/channel/<source_id>`); `checkpoint_1.md` — "Source request | HTTP `GET` to vault `source` URL"
- **Test:** `tests/conftest.py::legacy_source_env` (a `sitecustomize.py` that monkeypatches only `urllib.request.urlopen`), used by `tests/test_checkpoint_2.py::test_sync_v1_auto_migrates_and_fetches_via_derived_source`, `::test_sync_v1_updates_existing_entry_after_auto_migration`, `::test_sync_v1_adds_new_entries_in_v3_shape`, `::test_sync_v1_backup_preserves_original_v1_bytes`, `::test_sync_second_run_after_v1_auto_migration_has_no_re_migration_artifacts`, plus `tests/test_checkpoint_3.py::TestFunctionality::test_sync_v1_download_url` and `tests/test_checkpoint_4.py::TestCore::test_sync_links`
- **Inconsistency:** The tests reroute `https://media.example.com/...` to the mock server only when the solution calls `urllib.request.urlopen`. A spec-faithful solution that uses `http.client`, `requests`, `httpx`, a custom opener, or a non-Python runtime sends a real request to `media.example.com`, so the sync fails and the test can't pass. The spec never names the HTTP client.

#### Sync backup checked byte-for-byte, migration backup only for JSON equivalence
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — Migration Persistence: "Backup content | Semantically equivalent pre-migration JSON snapshot"; `sync` on Legacy Vaults: "backup contains the **original** pre-migration catalog"
- **Test:** `tests/test_checkpoint_2.py::test_sync_v1_auto_migrates_and_fetches_via_derived_source` — `assert load_backup(vault) == original` (exact bytes), while `::test_sync_v1_backup_preserves_original_v1_bytes` and the migrate backup tests compare `json.loads(...)` only
- **Inconsistency:** The checkpoint_2 persistence rule allows a backup that is only semantically equivalent JSON, yet a core test requires byte-identical bytes. A solution that re-serializes the loaded catalog into `catalog.bak` follows the cp2 rule and fails this test.

#### Removed-history check depends on JSON key order
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "JSON object key order | Not part of the contract"
- **Test:** `tests/test_checkpoint_2.py::test_sync_v2_absent_entry_gets_removed_true_after_migration` — `assert list(stream["removed"].values()) == [False, True]`
- **Inconsistency:** The assertion reads values in dict insertion order rather than by sorted timestamp. A solution that writes history keys in any non-ascending order is spec-compliant but fails.

#### Missing-version error required to mention "version"
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "Missing `version` field | Error to stderr; exit non-zero; no migration; no modification" (only the non-integer and >3 rows say "Version-related error")
- **Test:** `tests/test_checkpoint_2.py::test_missing_version_errors_without_modifying_catalog` — `assert_error(result, contains="version")`
- **Inconsistency:** For a missing field the spec requires only "Error", not a version-related message. The test still requires the word "version" in stderr.

#### Newly synced v3 entries must carry `annotations: []`, which cp1 never stated
- **Severity:** low
- **Spec:** `checkpoint_1.md` — the "`entry` Stored Fields" table lists no `annotations` field, and the first-observation rule creates only the six tracked fields. `checkpoint_2.md` adds `annotations: []` only in its migration tables.
- **Test:** `tests/test_checkpoint_2.py::test_sync_v1_adds_new_entries_in_v3_shape` — `_assert_v3_entry_shape(entry)` asserts `entry["annotations"] == []` for an entry first created by sync
- **Inconsistency:** No spec rule says sync must add `annotations: []` to newly observed entries. It has to be inferred from the "Supported Versions" shape summary. The cp1 regression fixture `test_current_value_uses_latest_timestamp_not_json_key_order` also writes a v3 entry without `annotations`, so a solution that strictly validates the v3 shape from cp2 fails that regression test.

### checkpoint_3

#### Post-sync summary must use the literal words "added", "removed", "updated"
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`sync` Post-Summary ... Counts reported | Added, removed, updated | Wording | Unspecified"
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_summary_printed_after_metadata_sync` — asserts `"added"`, `"removed"`, and `"updated"` in stdout; `::test_summary_counts` uses regexes anchored on those words
- **Inconsistency:** The spec says wording is unspecified, but the tests require these exact words. A summary like "new: 2, gone: 1, changed: 1" fails.

#### Transient-retry test requires at least 3 attempts
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Transient download failure | Retry, then warn to stderr after retries exhausted"
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_transient_retries_then_success` — `set_transient_failure("retry_ep", fail_count=2)` then `assert _files_containing_id(vault, "retry_ep")`
- **Inconsistency:** The spec never gives a retry count. A solution that retries once (2 total attempts) follows the spec, gives up after two 503s, and fails the test.

#### Which files count as "partial artifacts" is unstated
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Only entries without a corresponding media file in `<vault>/media/` are candidates"; "Stale partial-download artifacts must not block a later successful download"; media "Filename contains entry `id`"
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_skip_downloaded_candidate` (an existing `archive-already_ep-copy.bin` must block the download) vs `::test_partial_artifact_redownload` (an existing `partial_ep.part` must not block it)
- **Inconsistency:** Both files contain the entry id, so the "contains entry id" rule can't tell them apart. The tests assume a `.part` suffix marks a partial artifact, a convention the spec never states.

#### "Catalog order" tested on an unsorted catalog
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Candidate order | Catalog order within category"; `checkpoint_1.md` — "`catalog.json` Ordering: Newest `published` first"
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_limit_uses_catalog_order` — the catalog is written as `order_1` (2024-01), `order_2` (2024-12), `order_3` (2024-06); with `--skip-metadata --episodes=2` the test expects `order_1` and `order_2` downloaded, not `order_3`
- **Inconsistency:** The fixture breaks the cp1 ordering invariant. Under the canonical sorted order the first two candidates are `order_2` and `order_3`. A solution that applies the cp1 ordering when it loads the catalog fails, because the test encodes the raw file-array reading of "catalog order".

#### Reappearance token check passes on the title alone
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "Reappearance after removal (v3 only) | Indicate reappearance alongside any other changed fields"
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_digest_reappearance_mentions_return` — the entry title is `"Returned Entry"` and the test asserts `any(token in line for token in ("reappear", "returned", "restored"))`
- **Inconsistency:** The title itself contains "returned", so the assertion passes even if the digest never indicates a reappearance. This is a test bug: the test cannot detect a missing reappearance marker.

### checkpoint_4

#### Browser-open URL with `--host=0.0.0.0` must use the wildcard host
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`serve` without `<name>` | Start server and open browser to `/`"; "`--host=<host>` | Override bind host"
- **Test:** `tests/test_checkpoint_4.py::TestFunctionality::test_serve_custom_addr` — expects the browser to open `http://0.0.0.0:{port}/`
- **Inconsistency:** The spec doesn't say which host the opened URL uses when the server binds to the wildcard address. Opening `http://127.0.0.1:{port}/` (or `localhost`) is a sensible spec-compliant choice and fails.

#### Browser opening detected only through `webbrowser.open`
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Start server and open browser to ..."
- **Test:** `tests/conftest.py::browser_open_recorder` (patches `webbrowser.open` via `sitecustomize`), used by `tests/test_checkpoint_4.py::TestCore::test_serve_root`, `TestFunctionality::test_serve_custom_addr`, `::test_serve_named_v3`, `::test_serve_named_v1`
- **Inconsistency:** The tests record a browser open only if it goes through the module-level `webbrowser.open`. Opening via `webbrowser.get().open(...)`, `xdg-open`, or a non-Python mechanism meets the spec but is never recorded, so the test fails.

#### Missing-vault redirect must land exactly on `/` and say "not found"
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Non-existent vault on any `/catalog/<name>` route | Redirect to `/`; landing page shows vault-not-found indication"
- **Test:** `tests/test_checkpoint_4.py::TestErrors::test_missing_vault_route` — `assert str(response.url).rstrip("/") == server.base_url.rstrip("/")` and `assert "not found" in body`
- **Inconsistency:** The landing page needs some way to know to show the indication. The obvious stateless approach is a query string such as `/?missing=<name>`, which fails the exact-URL comparison. The test also requires the literal phrase "not found", which the spec doesn't state ("vault-not-found indication").

#### Listing rows must be `<li>` elements, with the distinction outside the link text
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Visual distinction | Downloaded and undownloaded states must be distinguishable"; "Removed indicator (v3 only) | ... visually distinct"; no HTML structure specified
- **Test:** `tests/test_checkpoint_4.py::_entry_row` (`anchor.find_parent("li")`, must exist) and `_row_signature` (compares only the `<li>` class list and non-anchor text), used by `TestFunctionality::test_v3_downloaded_mark`, `::test_v3_removed_mark`, `::test_v1_downloaded_mark`
- **Inconsistency:** A table-based listing fails outright. So does a listing that marks state with a class on the `<a>` or a child element, an inline style, an icon `<img>`, or text inside the anchor, even though each is "visually distinct" per the spec.

#### Recent-vault link text must equal the vault name
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "`/` Recent Vaults ... Link target | Each recent-vault link points directly to that vault's resolved default category page" (link text unspecified)
- **Test:** `tests/test_checkpoint_4.py::TestFunctionality::test_recent_add`, `::test_recent_order`, `::test_recent_persist`, `::test_multi_version_recents` — expect a tuple such as `("/catalog/recentvault/episodes", "recentvault")`, where the anchor text must be exactly the vault name
- **Inconsistency:** The spec constrains only the link target. Anchor text such as "recentvault (v3)" or "Open recentvault" fails.

#### Redirect `Location` must be an exact relative path
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "redirect to `/catalog/<value>`"; "Redirect status | HTTP `302` or `303`"
- **Test:** `tests/test_checkpoint_4.py::TestCore::test_catalog_redirect_default`, `TestErrors::test_root_post_empty`, `TestFunctionality::test_root_post_catalog` — `response.headers["location"] == "/catalog/..."` (exact equality)
- **Inconsistency:** An absolute `Location` such as `http://127.0.0.1:8840/catalog/v1vault/entries` is valid HTTP and consistent with the spec, but fails the exact string comparison.

### checkpoint_5

#### Chart payload must be a pure-JSON `<script>` object holding both fields
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Embedding style | Machine-readable structured data embedded in HTML"; "Payload container and key names | Unspecified as long as the payload remains machine-readable"
- **Test:** `tests/test_checkpoint_5.py::_find_chart_payload` / `_chart_points` (used by `TestCore::test_chart_payload_baseline_by_version` and the chart functionality tests) — takes the first `<script>` whose entire text `json.loads` to a dict and searches it for keys literally named `views`/`likes`; point objects must use one of the recognized key names (`timestamp`/`time`/`ts`/`x`/`date`, `value`/`y`/...)
- **Inconsistency:** The spec says the container is unspecified, yet the test can't find any of these machine-readable payloads:
  - a JS assignment (`const chart = {...}`)
  - `data-*` attributes
  - separate `<script>` blocks for views and likes (only the first parsed block is searched)
  - point keys like `{"at": ..., "count": ...}`

#### Missing-entry redirect can't carry the error indication the spec allows
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Missing entry in specified category | HTTP `404`, or redirect to category listing with error indication"
- **Test:** `tests/test_checkpoint_5.py::TestErrors::test_detail_route_missing_entry_or_invalid_category_returns_allowed_error_without_traceback` — on a 302/303 requires `response.headers["location"] == "/catalog/v3vault/episodes"`
- **Inconsistency:** The redirect branch needs an error indication, and the natural way to carry one is a query string (e.g. `/catalog/v3vault/episodes?error=missing`). That redirect follows the spec but fails the exact `Location` check.

#### Two traversal cases never reach the server as traversal
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Path traversal attempt | HTTP `403` or HTTP `404`"; "Non-existent vault on detail or static route | Redirect to landing page"
- **Test:** `tests/test_checkpoint_5.py::TestErrors::test_static_routes_block_path_traversal_without_leakage` with paths `/vault/v3vault/media/../../secret.txt` and `/vault/v3vault/preview/../../secret.txt` — `assert response.status_code in {403, 404}` (no redirect following)
- **Inconsistency:** httpx normalizes dot segments before sending, so the server receives `/vault/secret.txt`, which is not a traversal and not a defined route. A solution that redirects unknown routes to the landing page, or treats `secret.txt` as a non-existent vault and redirects as the spec requires for static routes, returns 302 and fails.

### checkpoint_6

#### Annotation timecode must render as raw seconds
- **Severity:** low
- **Spec:** `checkpoint_6.md` — "Read-after-write behavior | Later `GET` to same entry detail page reflects create, update, or delete result by visibly rendering stored annotations" (no display format)
- **Test:** `tests/test_checkpoint_6.py::test_post_create` — `assert "90" in page_text` after creating timecode `"1:30"`
- **Inconsistency:** The spec doesn't say how the timecode is displayed. A page that renders it as `1:30` or `01:30` shows the stored annotation visibly and fails.

#### Invalid-timecode error must contain the word "timecode"
- **Severity:** low
- **Spec:** `checkpoint_6.md` — "Invalid `timecode` format | HTTP `400` with format error message"
- **Test:** `tests/test_checkpoint_6.py::test_bad_timecode` — `assert "timecode" in response.text.lower()`
- **Inconsistency:** The spec requires a format error message but not that it name the field. A message like "invalid format: expected [[HH:]MM:]SS" fails.

#### Shared migration timestamp: cp6 requires it, cp2 says it's not required
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "Migration-added timestamp scope | ... cross-entry equality is not required"; `checkpoint_6.md` — "Migration scope | Full catalog migration (same rules as `migrate` command)" but also Determinism "Auto-migration timestamp | Same timestamp used for all migration-added `removed` fields"
- **Test:** `tests/test_checkpoint_6.py::test_v1_shared_removed_ts` — `assert len(timestamps) == 1`
- **Inconsistency:** cp6 says auto-migration follows the same rules as `migrate`, but the cp2 rules for `migrate` explicitly allow per-entry timestamps. A solution that reuses its cp2 migration routine, which may stamp each entry separately, fails this test.

---

## pwd_manager

### checkpoint_1

#### Menu readiness detected only by "(x)word" option format
- **Severity:** medium (test asserts an unstated detail or one reading of an ambiguous rule)
- **Spec:** `checkpoint_1.md` — "shows a compact banner, reports the current number of stored secrets ... and clearly advertises search, show all, add, and quit." No option format is given.
- **Test:** `tests/test_checkpoint_1.py::test_master_key_prompt_does_not_echo_typed_secret`, `test_setup_master_key_entries_do_not_echo_in_tty`, `test_add_secret_password_entry_does_not_echo_in_tty` (and nearly every PTY test in checkpoints 2–5) wait on `session.expect(r"\([a-z]\)\w")`.
- **Inconsistency:** The PTY tests only see a menu or item view that is rendered with a parenthesized single-letter mnemonic such as `(s)earch`. A menu that advertises `s - search`, `[s] search` or `search (s)` meets the spec but makes these tests time out.

#### Exact setup and unlock prompt wording required
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "ask the user to choose a master key, and ask for the same key again ... prompt for the master key." No prompt text is given.
- **Test:** `tests/test_checkpoint_1.py::test_setup_master_key_entries_do_not_echo_in_tty` expects `r"choose(?: a)? master key:\s*$"`, then `r"confirm master key:\s*$"`, then `r"\nmaster key:\s*$"`.
- **Inconsistency:** The test needs the literal prompts "Choose (a) master key:", "Confirm master key:" and an unlock prompt that begins a line with "Master key:". Prompts such as "Enter master key:", "Repeat key:" or "Unlock with master key:" are spec-faithful but fail.

#### List table row format pinned by regex
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Every secret listing uses a plain-text table with the columns `Item`, `Category`, `Name`, `URL`, and `Login` in that order."
- **Test:** `tests/test_checkpoint_1.py::test_ids_continue_auto_incrementing_after_vault_restart` asserts `^\s*1\s+Persisted First Entry\s+https://persist-one\.example\.com\s+persist-one$` (MULTILINE).
- **Inconsistency:** The regex forbids column separators or borders (`|`, `+---+`) and forbids trailing padding or a border after the Login column, but the spec says only "plain-text table". A bordered table, or one that pads the last column, fails.

#### Save confirmation must not echo the secret name
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Saving a secret prints a confirmation message."
- **Test:** `tests/test_checkpoint_1.py::test_multi_result_invalid_selection_returns_to_menu` adds "Gamma Backup", then asserts `"gamma backup" not in output`.
- **Inconsistency:** The test wants to prove that the Gamma item view never opened, but it checks the whole transcript. A confirmation such as "Gamma Backup saved." is spec-faithful and still fails the test.

#### Clear-screen escape required in piped (non-TTY) output
- **Severity:** low (minor wording / cosmetic)
- **Spec:** `checkpoint_1.md` — "Each trip through the main menu clears the terminal" and "The item view clears the screen".
- **Test:** `tests/test_checkpoint_1.py::test_menu_and_item_view_emit_clear_screen_behavior` runs with stdout piped and asserts `output.count("\x1b[2J") + output.count("\x1bc") >= 2`.
- **Inconsistency:** The spec does not say how to clear the screen or that clearing must happen when stdout is not a terminal. An implementation that skips clearing on non-TTY output, or clears with another sequence, fails.

#### Config file identified as the smallest UTF-8 file in the vault directory
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "The config file lives under the default vault directory. Store it in any persistent format."
- **Test:** `tests/test_checkpoint_1.py::_metadata_file` and the `default_config_path` fixture in `tests/conftest.py` treat the smallest UTF-8-decodable file as the config. `test_missing_config_blocks_unlock` and `test_missing_config_exits_before_master_key_prompt`, plus the checkpoint 5 missing-config tests, delete that file.
- **Inconsistency:** The spec allows any format, so a binary config (pickle, msgpack) next to a base64 or JSON payload is legal. With that layout the heuristic deletes the payload instead of the config, and the missing-config tests fail.

### checkpoint_2

#### Edit-menu and edit-field prompt wording required
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Choosing `e` opens an edit menu for category, name, URL, login, password, and notes, plus a way to return without making a change. Show the current value before editing." No prompt text is given.
- **Test:** `tests/test_checkpoint_2.py::test_edit_name_then_delete_secret` (unmarked, so core), `test_edit_menu_lists_all_edit_targets` and the other edit tests wait on `r"would like to edit|choose what"`. `test_edit_name_then_delete_secret` and `test_edit_persists_across_vault_restart` also wait on `r"current name"`.
- **Inconsistency:** The edit menu must contain "would like to edit" or "choose what", and the name edit must print "current name". An edit menu titled "Edit field:" or a prompt such as "Name [Old Name]:" meets the spec but makes the tests time out.

#### Edit-menu keys and option format hardcoded
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — the edit menu lists the fields "plus a way to return without making a change". No keys are given.
- **Test:** `tests/test_checkpoint_2.py::test_edit_category_reassigns_secret_to_new_category` and `test_edit_category_invalid_id_keeps_secret_accessible` send `"c"`. `test_edit_persists_across_vault_restart` and `test_successful_edit_returns_to_item_view_not_edit_menu` send `"n"`. `test_edit_password_round_trip_persistence` sends `"p"`. `test_edit_menu_lists_all_edit_targets` and `test_edit_category_with_no_categories_returns_to_edit_menu_without_mutation` send `"b"` to leave the edit menu. `_edit_menu_key` only accepts `(x)ield` or `field ... (x)` with a letter key.
- **Inconsistency:** The tests assume the keys c, n, p and b, and they assume letter mnemonics. A numbered edit menu (1–6, 0 = back) or different letters is spec-faithful and fails.

#### `_edit_menu_key` scans the whole transcript and picks the checkpoint 3 item-view letters
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — the item view must show `(l)ogin`, `(p)assword` and `(u)rl` copy actions. `checkpoint_2.md` sets no keys for the edit menu.
- **Test:** `tests/test_checkpoint_2.py::_edit_menu_key(edit_prompt, ...)`. Here `edit_prompt` is the return value of `session.expect`, which is the whole transcript, and the helper uses `re.search`, which returns the first match.
- **Inconsistency:** When the checkpoint 2 tests run as regressions in checkpoint 3 and later, the first `(l)ogin`, `(p)assword` or `(u)rl` in the transcript is the item-view copy action, not the edit-menu option. So the edit menu must reuse l, p and u for those fields, or the regression tests send the wrong key.

#### Category listing parsed by "category name" text and row regex
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "A category has a name and an integer ID." No table format or prompt wording is given.
- **Test:** `tests/test_checkpoint_2.py::test_deleted_category_id_is_not_reused` takes `output.lower().rsplit("category name", 1)[-1]` and then asserts `"first category" not in final_listing`. `test_duplicate_category_names_are_independent_ids` asserts `\n\s*1\s+Work\b`.
- **Inconsistency:** If the text "category name" never appears in a header or prompt, the split returns the whole output, which still contains the earlier "First Category" row, so the test fails. Bordered category tables also fail the row regex.

### checkpoint_3

#### Tests pass `-t` / `-p` flags that checkpoint 3 never defines
- **Severity:** high (contradiction / test cannot pass for a spec-faithful solution)
- **Spec:** `checkpoint_3.md` — "using 15 seconds by default" and "wait for the hide delay of 5 seconds by default". No command-line flags exist until `checkpoint_4.md` ("Support `-t N` ... `-p N` ...").
- **Test:** `tests/test_checkpoint_3.py::test_show_password_masks_after_delay` (core) and `test_show_password_mask_does_not_match_short_password_length` use `args=["-p", "1"]`. `test_copy_login_ctrl_c_interrupts_countdown` (core) uses `args=["-t", "1"]`. The TTL-expiry tests use `-t 1` both in `bootstrap_vault` (which fails on a non-zero exit) and in the session, then expect the program to exit within `wait(timeout=5)`.
- **Inconsistency:** A checkpoint 3 solution that parses argv strictly, as argparse does, exits with code 2 on unknown flags, so these tests fail. A solution that ignores argv keeps the 15 s clipboard TTL, so the TTL-expiry tests do not finish within the 5 s wait. The checkpoint 3 tests depend on checkpoint 4 features.

#### Item-view prompt must be bracketed, end with `:`, contain "vault", and show "(b)ack to vault"
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "advertises copy and display actions based on the selected secret. Include `(l)ogin` only when login is non-empty ..." The surrounding prompt format is not given.
- **Test:** `tests/test_checkpoint_3.py::_item_prompt_line` finds prompts with `\[([^\]]{5,})\]\s*:` that contain "vault". If none exists it falls back to the whole output, which contains "password" and "url" from the add prompts, so the omission tests fail. `_expect_item_view_prompt` waits for the literal `\(b\)ack to vault`.
- **Inconsistency:** The omission tests (`test_item_view_prompt_login_only_omits_password_and_url_actions`, etc.) only pass if the item-view prompt looks like `[... (b)ack to vault ...]:`. Neither the brackets nor the "back to vault" wording is specified.

#### Exact copy confirmation text required
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Print a confirmation that says what was copied".
- **Test:** `tests/test_checkpoint_3.py::test_copy_password_ctrl_c_leaves_changed_clipboard_untouched` expects `r"copied password to clipboard\."`.
- **Inconsistency:** The test requires the exact sentence "Copied password to clipboard." with a trailing period. Messages such as "Password copied to clipboard" meet the spec but fail.

#### Password mask must be on its own line with at least 5 asterisks
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "then replace the visible password with asterisks ... The mask must not reveal the exact password length."
- **Test:** `tests/test_checkpoint_3.py::test_show_password_masks_after_delay`, `test_show_password_mask_does_not_match_short_password_length` and `test_show_password_masks_varied_password_lengths` require `\n(?:password:\s*)?\*{5,}\n` after the password.
- **Inconsistency:** Replacing the password in place with `\r` (conftest strips `\r`), or using a label other than "Password:", fails. A fixed 4-asterisk mask also fails, even though it does not reveal the length of a 3- or 31-character password.

#### Tab completion must be case-insensitive while search is case-sensitive
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "At the search prompt, completion suggests matching secret names." `checkpoint_1.md` — "A text query performs a case-sensitive substring search".
- **Test:** `tests/test_checkpoint_3.py::test_search_tab_completion_handles_breaking_character_at_sign` types `portal@w` + TAB for the secret "Portal@Work" and expects "portal@work" to appear. The `_hash` (`portal#p` for "Portal#Prod") and `_question_mark` (`portal?p` for "Portal?Prod") tests do the same.
- **Inconsistency:** A case-sensitive prefix completer, consistent with case-sensitive search, does not complete "portal@w". The search for "portal@w" then finds nothing, and "Portal@Work" never appears in the transcript. The spec never says completion ignores case.

#### Edit-menu wording narrowed to "would like to edit" and password prompt to "new password:"
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "display a randomly generated password suggestion before the real password prompt appears". No prompt text is given.
- **Test:** `tests/test_checkpoint_3.py::test_edit_password_suggestion_precedes_real_password_prompt` waits for `r"would like to edit"` (the checkpoint 2 tests also accept "choose what"), sends the hardcoded key `"p"`, and waits for `r"new password:"`.
- **Inconsistency:** The test requires specific edit-menu text, the `p` key, and a "New password:" prompt, and none of these is specified.

#### Non-error test marked `@pytest.mark.error`
- **Severity:** low
- **Spec:** `checkpoint_3.md` — "When the user chooses `o`, print the cleartext password ... then replace ... with asterisks". This is normal behavior, not error handling.
- **Test:** `tests/test_checkpoint_3.py::test_show_password_masks_varied_password_lengths` is decorated `@pytest.mark.error`.
- **Inconsistency:** The test checks the normal show-password path, so it should be a functionality test. The marker puts it in the ERROR group.

### checkpoint_4

#### `-c`-only test can only pass if the payload is named `.secure.db`
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "when only one is supplied, the other active path stays on its default location". The default payload filename is never specified.
- **Test:** `tests/test_checkpoint_4.py::test_c_flag_only_uses_custom_config_with_default_payload` asserts `default_vault_path().exists()`. With only the payload in `~/.vault/`, `default_config_path` in conftest picks that payload as the "config". `default_vault_path` then excludes it, finds no other file, and falls back to `~/.vault/.secure.db`.
- **Inconsistency:** The assertion passes only when the implementation names its default payload exactly `.secure.db`. Every other filename fails, even though the default payload exists.

#### Auto-lock behavior tested in checkpoint 4 before checkpoint 5 defines it
- **Severity:** high
- **Spec:** `checkpoint_4.md` defines only "`-a N` for auto-lock seconds with a default of 900". Locking, the lock message and re-authentication first appear in `checkpoint_5.md`.
- **Test:** `tests/test_checkpoint_4.py::test_a_flag_applies_immediately_in_same_run` and `test_persisted_a_flag_applies_on_next_run` wait 1.5 s, expect a master-key re-prompt, and assert the transcript contains "inactivity", "locked due" or "auto-lock".
- **Inconsistency:** A checkpoint 4 solution that stores and confirms `-a` as the spec asks has no locking behavior yet, so these tests fail. They belong in checkpoint 5.

#### Custom paths must not create `~/.vault/`
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "On startup it creates the default vault directory at `~/.vault/` when needed". `checkpoint_4.md` — "Create any necessary parent directories for custom paths."
- **Test:** `tests/test_checkpoint_4.py::test_custom_paths_do_not_create_default_vault_directory` and `test_custom_vault_and_config_paths_create_distinct_parent_dirs_without_default_vault_dir` assert `not vault_dir.exists()`.
- **Inconsistency:** The phrase "when needed" is ambiguous. Checkpoint 1 describes creating the directory unconditionally on startup, and the test encodes the stricter reading that `~/.vault/` must never be created when both custom paths are given.

#### Format must be validated before the unlock prompt, with both `-x` and `-i` given
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Validate `-f` only when import or export was requested, and if that format is anything other than `json`, print an error and exit." It does not say when validation happens or what to do when `-x` and `-i` are combined.
- **Test:** `tests/test_checkpoint_4.py::test_unsupported_format_with_import_export_exits_before_unlock` passes `-x`, `-i` and `-f yaml` together and asserts `"master key" not in output`.
- **Inconsistency:** An implementation that unlocks first and then rejects the format follows the spec but fails. The combined `-x` + `-i` invocation is also unspecified.

#### Non-integer TTL must exit non-zero
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "Negative timeout values are accepted." It says nothing about non-numeric values.
- **Test:** `tests/test_checkpoint_4.py::test_ttl_flag_with_non_integer_rejects` asserts `result.returncode != 0` for `-t abc`.
- **Inconsistency:** The spec never says how to handle invalid TTL values, so ignoring the flag, or warning and falling back to the default, is also a reasonable reading.

#### Tests with no assertions
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "After either operation succeeds or fails, the process exits instead of entering the menu loop."
- **Test:** `tests/test_checkpoint_4.py::test_import_success_exits_without_entering_menu` and `test_import_denial_exits_without_entering_menu` assign `result` and assert nothing.
- **Inconsistency:** These tests pass whether or not the program enters the menu after import, so they do not check the behavior their names describe.

### checkpoint_5

#### Exact auto-lock message wording required
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "the program must lock the vault, show a lock message, and require re-authentication."
- **Test:** `tests/test_checkpoint_5.py::test_auto_lock_after_inactivity` and `test_auto_lock_triggers_at_exact_ttl_boundary` (both core), plus several functionality tests, assert the transcript contains "inactivity", "locked due" or "auto-lock".
- **Inconsistency:** A spec-faithful message such as "Vault locked." or "Session timed out — vault locked" contains none of these phrases and fails.

#### Auto-lock tests require Python's `time.monotonic` as the clock
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "using 900 seconds by default ... Any successful user interaction while the vault is unlocked resets the inactivity timer." No clock source is specified.
- **Test:** `tests/test_checkpoint_5.py::_fake_monotonic_env` injects a `sitecustomize.py` that monkeypatches `time.monotonic` from a file. `test_auto_lock_uses_default_900_second_timeout` sets the fake clock to 900.0 and expects a lock within 8 real seconds. `test_activity_resets_auto_lock_deadline` and `test_auto_lock_does_not_trigger_before_ttl_threshold` advance only the fake clock.
- **Inconsistency:** A solution that measures inactivity with `time.time()`, `signal.alarm`, `threading.Timer` or select timeouts, or one not written in Python, cannot see the fake clock. The 900 s default test and the reset test therefore cannot pass for such solutions, even though they meet the spec.

---

## recli

### checkpoint_1

#### Concrete command set and signatures are never specified
- **Severity:** high
- **Spec:** `checkpoint_1.md` — mentions `site create` only as an example of a multi-level name ("`site create` means `create` is a subcommand of `site`"); `cli version` and `help` appear only as rewrite targets. No command list, no synopses, no statement that `site` lacks a handler or that `--type` is required.
- **Test:** `tests/test_checkpoint_1.py::TestErrors::test_excess_positional_args_error` (`site create example.test extra-arg` → "Too many positional arguments"), `TestFunctionality::test_required_associative_empty_value_is_rejected` (`site create example.test --type=` → "missing --type parameter"), `test_required_associative_missing_error`, `test_unknown_associative_with_suggestion` (expects `--typo` → suggestion of a registered `--type`), `test_parent_command_no_handler_shows_subcommands` (`site` lists `create`), `test_help_for_specific_command`, `test_version_rewrite` (`cli version` exits 0).
- **Inconsistency:** The tests require a specific command tree (`site create <site-name> --type=<type>`, `site delete`, `site list`, `cli version`, `help`) with exact positional arity and a required `--type`. The spec describes only the dispatch machinery, so an implementer has to guess these commands and synopses. Later checkpoints then build on these guessed commands.

#### Suggestion distance threshold for commands not stated
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "If a close top-level match exists, the tool must append: Did you mean '<suggestion>'?" (no distance given; checkpoint_2 gives "Levenshtein distance 2" only for aliases)
- **Test:** `tests/test_checkpoint_1.py::TestFunctionality::test_levenshtein_suggestion_within_distance_2` (`siet` must suggest `site`); `test_levenshtein_no_suggestion_beyond_distance_2` (`foobar` must not suggest anything)
- **Inconsistency:** The tests encode Levenshtein ≤ 2 (a transposition counted as distance 2). The spec says only "close match", so a Damerau or ratio-based matcher could legitimately behave differently.

### checkpoint_2

#### Strict-mode test requires an unspecified `Debug:` line from `site list`
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — strict mode treats post-positional args as command-specific; `checkpoint_2.md` lists `debug` as a runtime global but defines no debug output (debug output is defined only in checkpoint_3).
- **Test:** `tests/test_checkpoint_2.py::TestFunctionality::test_strict_args_mode` — `assert "Debug:" in non_strict.stderr` for `site list --debug`
- **Inconsistency:** At checkpoint 2 nothing requires `--debug` to emit anything, let alone a line prefixed `Debug:` during `site list`. A spec-faithful checkpoint-2 solution can fail this test.

#### Exact remote command composition for `APPCTL_SSH_PRE_CMD`
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`APPCTL_SSH_PRE_CMD` injects a shell command that runs before the main remote command."
- **Test:** `tests/test_checkpoint_2.py::TestFunctionality::test_ssh_pre_cmd_injected_before_remote_command` — `assert "echo prepare && appctl site list" in calls`
- **Inconsistency:** The spec does not say how the pre-command is joined (`&&`, `;`, a separate argument) or that the remote command is literally `appctl site list`. The test asserts one exact composition.

#### Remote transport assumed to be an `ssh` binary with the host in argv
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "the tool must execute the command remotely using the configured transport"
- **Test:** `tests/test_checkpoint_2.py::TestCore::test_all_broadcast_alphabetical_order`, `test_runtime_alias_overrides_file_alias`, `test_alias_group_deduplication_first_appearance` — read the fake `ssh` call log and look for the host name in each call line
- **Inconsistency:** The spec never names the `ssh` executable or the argument layout. The SSH error message hints at SSH, but the tests also depend on one `ssh` process per alias with the host visible in argv.

#### Permission-based error tests cannot fail as intended when run as root
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Unwritable config | Error describing the issue | STDERR | 1"; the same pattern applies to `checkpoint_4.md` non-writable extraction targets and `checkpoint_5.md` connection failure
- **Test:** `tests/test_checkpoint_2.py::TestErrors::test_unwritable_config_error` (`chmod 0o444` on the config dir); also `tests/test_checkpoint_4.py::TestErrors::test_non_writable_file_extraction_warning_then_error`, `TestFunctionality::test_non_writable_*`, and `tests/test_checkpoint_5.py::TestErrors::test_db_connection_failure_error`
- **Inconsistency:** These tests rely on POSIX permission bits to block writes. If the evaluation container runs as root, which is common, writes succeed and no implementation can produce the expected errors. Whether this bites depends on the runner's user.

### checkpoint_3

#### `site list` must return a specific seeded row with `tags` and `meta`
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "Complex values such as arrays and objects must be serialized as JSON strings when they appear in `table` or `csv` output." Nothing defines what `site list` returns.
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_csv_serializes_complex_values_as_json_strings` — `rows[0]["tags"] == '["prod", "blue"]'` and `rows[0]["meta"] == '{"owner": "ops"}'` on a fresh root
- **Inconsistency:** The test needs `site list` on an empty root to return at least one item whose `tags` is `["prod","blue"]` and `meta` is `{"owner":"ops"}`, serialized with Python's default `", "` separators. None of this is in any spec, so no spec-faithful implementation would produce it.

#### `site list` field names and non-empty results assumed
- **Severity:** medium
- **Spec:** not specified (no field list for `site list`)
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_fields_restricts_and_orders_columns` (CSV header must start `status,name`), `test_fields_case_insensitive`, `TestCore::test_field_single_value_raw_output` (`--field=status` must succeed)
- **Inconsistency:** The tests assume `site list` exposes `status` and `name` fields, and that a header row is emitted. The spec never names these fields, and an empty result set might reasonably produce no CSV header at all.

#### Cancellation exit code
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Any response other than `y` ... must abort the operation, print `Warning: Operation cancelled.` to STDERR, and return false."
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_confirmation_blank_response_cancels` and `test_quiet_suppresses_cancellation_warning` — `assert_exit_code(result, 1)`
- **Inconsistency:** The spec says the prompt "returns false" and gives no process exit code for cancellation. Exiting 0 after a warning is an equally valid reading.

#### Deleting a nonexistent site must succeed
- **Severity:** medium
- **Spec:** not specified
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_confirmation_accepts_trimmed_uppercase_y` — `site delete example.test` on a fresh root with input `"  Y  "` must `assert_success`
- **Inconsistency:** The site was never created in this test. The spec does not say whether deleting a missing site succeeds, and an error is a natural outcome.

#### Debug elapsed-time format
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Include elapsed time since invocation start in a consistent, human-readable seconds format."
- **Test:** `tests/test_checkpoint_3.py::TestCore::test_debug_elapsed_time_format` — some debug line must match `\(\d+(\.\d+)?s\)`
- **Inconsistency:** The test requires the parenthesized `(1.23s)` form. A format like `[0.12s]` or `+0.12s` fits the spec but fails the test.

#### `help` must emit at least one `Debug:` line
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`--debug` enables debug output." No specific debug message is required for any command.
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_quiet_does_not_suppress_debug_output` — `assert "Debug:" in result.stderr` for `--quiet --debug help`
- **Inconsistency:** A solution that emits no debug messages during `help` satisfies the spec but fails this test.

#### STDIN JSON fallback shape is unspecified
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "When `--format=json` is active for that fallback path, STDIN must be parsed as JSON."
- **Test:** `tests/test_checkpoint_3.py::TestFunctionality::test_json_stdin_supplies_missing_positional_argument` — stdin `{"site-name": "stdin.test"}` must satisfy the `<site-name>` positional
- **Inconsistency:** The spec does not say the JSON is an object keyed by synopsis token name. It could equally be the raw value (`"stdin.test"`) or a list.

#### STDIN fallback changes checkpoint 1 missing-positional behavior
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "If a positional argument value is missing ... the implementation must attempt to read that value from STDIN before treating it as missing." `checkpoint_1.md` requires a usage line and exit 1 for a missing positional.
- **Test:** `tests/test_checkpoint_1.py::TestErrors::test_missing_required_positional_shows_usage` — `site create --type=html` with `input_text=None`, so the child inherits the runner's stdin
- **Inconsistency:** From checkpoint 3 on, the regression outcome depends on what the inherited stdin contains. It could block, be empty, or contain data. The checkpoint 1 test does not pin stdin to empty.

#### Precedence of invalid JSON vs. missing required `--type`
- **Severity:** low
- **Spec:** not specified
- **Test:** `tests/test_checkpoint_3.py::TestErrors::test_invalid_json_stdin_error` — `site create --format=json` (no `--type`) with invalid JSON must report `Error: Invalid JSON:`
- **Inconsistency:** The command is also missing its required `--type`, which checkpoint 1 reports as a parameter error. The spec does not order these checks, so the test encodes one ordering.

### checkpoint_4

#### Exit-code -1 test produces a signal exit, not -1, and depends on `site list` calling docker
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "If an external process exits with code `-1`, the tool must emit a warning to STDERR about signal handling configuration."
- **Test:** `tests/test_checkpoint_4.py::TestErrors::test_exit_code_negative_1_warning` — the fake `docker` runs `kill -TERM $$`; asserts `"Warning" in result.stderr` for `site list`
- **Inconsistency:** A shell killed by SIGTERM shows up as return code -15 (Python) or 143, not -1. So a spec-faithful implementation has no -1 to warn about. The test also assumes `site list` invokes `docker` at checkpoint 4, which nothing in checkpoints 1–4 states.

#### `--debug help` must log an external command
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — describes how executed commands are logged at debug level; does not require `help` to run any external command.
- **Test:** `tests/test_checkpoint_4.py::TestCore::test_detailed_execution_captures_all_fields` — `--debug help` stderr (lowercased) must contain both "command" and "return"
- **Inconsistency:** A `help` that spawns no subprocess emits no command/return-code debug lines, so a correct implementation can fail this core test.

### checkpoint_5

#### Table and column names are prescribed by the tests only
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "maintain a persistent store under `<APPCTL_ROOT_DIR>/db/`"; key-value settings with upsert semantics; migration history. No table or column names are given, and no unique-key requirement is stated.
- **Test:** `tests/test_checkpoint_5.py::TestCore::test_option_read_missing_returns_false`, `test_option_write_insert_then_read`, `test_option_upsert_overwrites` — raw SQL against `options (key, value)` with `INSERT OR REPLACE`, which relies on `key` being UNIQUE/PRIMARY KEY; `TestFunctionality::test_existing_empty_store_file_gets_required_tables` requires tables named `migrations` and `options`
- **Inconsistency:** A faithful store using other names (e.g. `settings(name, val)`) fails the core tests. Without a UNIQUE constraint on `key`, `INSERT OR REPLACE` duplicates rows and the upsert assertion can read the old value.

#### Migration metadata column order is assumed
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Each migration record must keep enough metadata to identify the migration, its category, and the time it was applied."
- **Test:** `tests/test_checkpoint_5.py::_migration_metadata_columns` (used by `test_migration_history_records_store_required_metadata`, `test_migration_timestamps_are_machine_parseable`, `test_migration_record_can_be_removed_after_rollback`) — takes the first three non-`id` columns as identity, category, timestamp
- **Inconsistency:** A schema declared as `(applied_at, name, type)` or with extra columns before these, or extra NOT NULL columns, satisfies the spec but makes the test insert wrong or fail.

#### Corrupt store file → which error message
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — separate messages for "connection setup fails" and "schema initialization fails"
- **Test:** `tests/test_checkpoint_5.py::TestErrors::test_table_creation_failure_error` — overwrites the store with text and expects `Encountered Error while creating table`
- **Inconsistency:** Many implementations validate the connection (e.g. with a PRAGMA or a first query) and would classify "file is not a database" as a connection failure. The spec does not say which bucket a corrupt file falls in.

#### `modified_on` referenced but never defined
- **Severity:** low
- **Spec:** `checkpoint_5.md` — Determinism Rules: "`modified_on` must use a deterministic, machine-parseable UTC format."
- **Test:** none
- **Inconsistency:** No `modified_on` field appears anywhere else in the spec, so the rule refers to an undefined field.

### checkpoint_6

#### `site list`/`site create`/`site delete` now require docker, breaking earlier no-docker tests
- **Severity:** high
- **Spec:** `checkpoint_6.md` — "If the container runtime is not installed, the tool must write `Error: Container runtime is not installed...` to STDERR and exit." (`checkpoint_8.md` adds runtime/compose system-requirement checks before all non-`cli`/`config`/`help` commands.)
- **Test:** `tests/test_checkpoint_6.py::TestErrors::test_container_runtime_not_installed_error` requires `site list` to exit 1 without docker. Meanwhile, regression tests run `site` commands without `fake_docker_env` and `assert_success`, e.g. `tests/test_checkpoint_3.py::TestCore::test_table_format_default`, `test_json_format_4_space_indent`, `TestFunctionality::test_formats_preserve_same_underlying_values`, `test_count_format_integer`, and `tests/test_checkpoint_2.py::TestFunctionality::test_project_config_local_yml_priority_overrides_project_disabled_command`, `test_project_config_search_stops_at_first_matching_directory`
- **Inconsistency:** If docker is absent from the test image, the checkpoint 6 and 8 rules force those earlier `site` invocations to fail, yet the regression tests still require exit 0. If docker is present, the "not installed" test cannot be distinguished by PATH alone.

#### Base compose file location, override directory, and `docker-compose` binary unspecified
- **Severity:** high
- **Spec:** `checkpoint_6.md` — "combine the base project compose definition with any optional overrides"; "the implementation may discover optional overrides from its runtime layout"
- **Test:** `tests/test_checkpoint_6.py::TestCore::test_compose_merge_base_always_first`, `TestFunctionality::test_configured_custom_compose_applies_after_base`, `test_compose_directory_ignores_non_compose_files_in_call_order`, `test_missing_custom_compose_warns_and_falls_back_to_base`, `test_service_inspection_lists_names` — base at `<root>/services/docker-compose.yml`, overrides in `<root>/services/user-docker-compose/`, call lines must start with `docker-compose ` and use `-f`
- **Inconsistency:** The spec gives no path for the base compose file or the override directory, and does not choose `docker-compose` over `docker compose`. The tests require all three, and the core test also requires `site list` to be a compose-driven operation.

#### Exact project naming prefix asserted although spec leaves it open
- **Severity:** high
- **Spec:** `checkpoint_6.md` — "Project-scoped resource names must be deterministic for a given project." (The test docstring itself says "exact normalization strategy is implementation-defined.")
- **Test:** `tests/test_checkpoint_6.py::TestCore::test_project_naming_prefix` — requires `mysiteexamplecom_appctl` and `mysiteexamplecom_network` in docker calls for `my-site.example.com`
- **Inconsistency:** The test asserts a specific normalization (strip non-alphanumerics) and specific suffixes. Any other deterministic scheme satisfies the spec and fails this core test.

#### `site list` must inspect/boot/exec containers
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — describes container status, boot, and exec capabilities but never ties them to `site list`
- **Test:** `tests/test_checkpoint_6.py::TestCore::test_container_status_running/exited/false_not_exists` (docker must be called by `site list`), `TestFunctionality::test_boot_container_exited_starts` (`docker start` on `site list` when inspect prints `exited`), `test_skip_tty_string_truthy_disables_tty` (`site list` must run `exec` with `-T`)
- **Inconsistency:** These tests require `site list` to boot a container and exec into it. The spec gives `site list` no such contract, and the `-T` flag and the `inspect` output format are also unstated.

#### Volume config key and inspection method unstated
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "For each volume specification ... If the computed volume name already exists, the implementation must skip it silently."
- **Test:** `tests/test_checkpoint_6.py::TestFunctionality::test_volume_existing_is_silently_skipped` — volumes come from a top-level `volumes:` config key with `name/path/container`; requires `docker volume inspect` and no `docker volume create`
- **Inconsistency:** The spec never says volume specs come from a `volumes` config key, or what fields they have. It also does not say existence is checked with `docker volume inspect` rather than, say, `docker volume ls`.

#### Teardown flags asserted beyond the spec
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "Tearing services down must remove all containers, networks, and volumes defined by the compose project."
- **Test:** `tests/test_checkpoint_6.py::TestFunctionality::test_site_delete_tears_down_containers_networks_and_volumes` — requires `down`, `--volumes`, `--remove-orphans`, and `docker network rm`
- **Inconsistency:** `--remove-orphans` is not implied by the spec, and the test also requires `site delete` to run on a site that was never created. `-v` is an equivalent spelling of `--volumes` that the test would reject.

#### PATH-only environments may break the entrypoint itself
- **Severity:** medium
- **Spec:** `checkpoint_6.md` / `checkpoint_8.md` — runtime-missing error
- **Test:** `tests/test_checkpoint_6.py::TestErrors::test_container_runtime_not_installed_error` and `tests/test_checkpoint_8.py::TestErrors::test_cli_self_uninstall_requires_runtime_dependencies` — set `PATH` to a single empty directory
- **Inconsistency:** The conftest makes only `argv[0]` absolute. A shebang like `#!/usr/bin/env python3` or `bash`, or a `uv run` launcher, needs PATH to find its interpreter and fails with 127 before the tool runs. Such an entrypoint cannot produce the expected message or exit code 1.

### checkpoint_7

#### Migration location, filename convention, module API, and columns are test-only
- **Severity:** high
- **Spec:** `checkpoint_7.md` — "Migration artifacts must be discovered ... using a deterministic convention"; record "enough identity ..., together with its type and current timestamp"
- **Test:** `tests/test_checkpoint_7.py::TestCore::test_migration_execution_creates_record` and most others — migrations live in `<root>/migrations/db/` and `<root>/migrations/container/`, are Python files with `up()`/`down()`, and are recorded via `SELECT migration, type, timestamp FROM migrations` with `migration == "001_core_test_migration.py"` and `type == "db"`; also `ORDER BY id`
- **Inconsistency:** The directory layout, artifact format, `up`/`down` names, column names (`migration`, `type`, `timestamp`, `id`), and the stored identity (bare filename) are all unstated. The spec says only that the convention must be deterministic, so a faithful implementation can pick any of these and fail the core tests.

#### Discovery test expects an invalid migration to be silently ignored
- **Severity:** high
- **Spec:** `checkpoint_7.md` — "If any migration fails: Every migration completed in the current batch must roll back ... exit with code 1."
- **Test:** `tests/test_checkpoint_7.py::TestCore::test_migration_discovery_and_ascending_sort` — with `001_core_first.py`, `002_bad_name.py` (invalid Python), `003_core_third.py`, expects recorded names exactly `["001_core_first.py", "003_core_third.py"]`
- **Inconsistency:** The test passes only if discovery uses a hidden `NNN_core_*.py` pattern that excludes `002_bad_name.py`. A spec-faithful implementation that treats `002_bad_name.py` as a migration would fail on it and roll back the batch, leaving no records.

#### Disk-space check must use `shutil.disk_usage` on exact paths and an unstated env var
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "At least 5 GiB must be available on the filesystem containing the tool root directory ... [and] the container runtime data root directory."
- **Test:** `tests/test_checkpoint_7.py::_disk_usage_env` used by `TestCore::test_disk_space_check_blocks_upgrade` and the functionality disk tests — patches `shutil.disk_usage` via `sitecustomize`, matching only the resolved `APPCTL_ROOT_DIR` or `APPCTL_RUNTIME_DATA_ROOT`
- **Inconsistency:** The patch takes effect only for a Python implementation that calls `shutil.disk_usage` with exactly those paths. Implementations using `os.statvfs`, `df`, `docker info`'s data root, or a Python started with `-I`/`-S` see real disk values. `APPCTL_RUNTIME_DATA_ROOT` is never mentioned in any spec.

#### Persisted version key name
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "The tool version must be written to persistent state."; `checkpoint_8.md` — "persisted stored version"
- **Test:** `tests/test_checkpoint_7.py::TestFunctionality::test_post_upgrade_saves_versions`, `test_disk_space_failure_blocks_upgrade_mutations`; `tests/test_checkpoint_8.py::TestErrors::test_older_binary_non_cli_error`, `TestFunctionality::test_older_binary_cli_warning` — read/write `options` row with key `version`
- **Inconsistency:** The key name `version` is never specified. An implementation storing `appctl_version` or `db_version` satisfies the spec but fails these tests.

#### Fresh `help` must pull images, which conflicts with no-docker `help` regression tests
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "For each image that needs to change, the tool must pull the new image." The managed image list and its source are not specified.
- **Test:** `tests/test_checkpoint_7.py::TestFunctionality::test_image_pulls_sequential` ("At least one image pull must occur" on a fresh `help`), `TestErrors::test_image_pull_failure_error` (`help` must exit 1 with "Unable to pull"); versus `tests/test_checkpoint_8.py::TestCore::test_sysreq_bypass_for_cli_commands` and many cp1–cp5 tests requiring `help` to exit 0 with no docker on PATH
- **Inconsistency:** The tests need a fresh install to treat some managed images as changed, but the image set is never defined. They also need `help` to run the upgrade with docker present yet succeed silently without docker, which conflicts with checkpoint 6's runtime-not-installed error.

### checkpoint_8

#### `cli update` synopsis drops `--archive`/`--path` that checkpoint 4 tests still use
- **Severity:** high
- **Spec:** `checkpoint_8.md` — "`appctl cli update [--stable] [--nightly] [--yes]`"; "Confirmation is required unless `--yes` is supplied." `checkpoint_1.md` — any `--key=value` not in the synopsis "must be rejected".
- **Test:** `tests/test_checkpoint_4.py::TestFunctionality::test_archive_extraction_overwrites_existing_writable_file` (`cli update --archive=... --path=...` must succeed and overwrite), plus the non-writable extraction tests expecting the per-file warning
- **Inconsistency:** Under the checkpoint 8 synopsis, `--archive` and `--path` are unknown parameters and must be rejected. Even if kept, the command now requires confirmation without `--yes`, and the checkpoint 4 tests pass neither `--yes` nor stdin. The regression tests cannot pass for a solution that follows checkpoint 8 literally.

#### First-run success message breaks checkpoint 1 output-equality tests
- **Severity:** high
- **Spec:** `checkpoint_8.md` — "First run ... On success, the tool must print a success message to STDOUT." Only machine-readable commands may suppress it.
- **Test:** `tests/test_checkpoint_1.py::TestCore::test_help_rewrite` (and `test_help_rewrite_for_multi_level_command`) — runs `site --help` first on a fresh root, then `help site`, and asserts identical stdout
- **Inconsistency:** The first call is a first run and must print the success message, but the second call does not. Stdout therefore differs, and the regression test fails for a spec-faithful checkpoint 8 solution. The same risk applies to `tests/test_checkpoint_3.py::TestFunctionality::test_fields_case_insensitive`, which compares the stdout of two sequential calls.

#### Compose version check fails against the shared fake `docker-compose`
- **Severity:** high
- **Spec:** `checkpoint_8.md` — "The compose tool version must meet the minimum required version"; on failure, "exit with code 1".
- **Test:** `tests/conftest.py::fake_docker_env` — the fake `docker-compose` prints nothing to stdout. Checkpoint 6 tests using it still `assert_success` on `site list`/`site create`/`site delete`, e.g. `tests/test_checkpoint_6.py::TestFunctionality::test_configured_custom_compose_applies_after_base`, `test_skip_tty_string_truthy_disables_tty`, `test_network_create_with_label`, `test_site_delete_tears_down_containers_networks_and_volumes`
- **Inconsistency:** With no parseable compose version, a faithful checkpoint 8 system-requirement check must fail and exit 1. That breaks every checkpoint 6 regression test that expects success with the fake tools.

#### Backoff timing threshold
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "the tool must retry with bounded backoff"
- **Test:** `tests/test_checkpoint_8.py::TestCore::test_sysreq_exponential_backoff_retries` — `assert elapsed >= 1` second, and requires ≥ 3 docker invocations
- **Inconsistency:** The spec gives no initial delay or total. A bounded backoff of 0.1s, 0.2s, 0.4s satisfies the spec but fails the one-second floor.

#### `check-update` tests assume a reachable API with no newer releases
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "This command queries a remote releases API for newer versions." No API, offline behavior, or current version is defined.
- **Test:** `tests/test_checkpoint_8.py::TestFunctionality::test_cli_check_update_no_updates_success`, `test_cli_check_update_table_format_no_updates_success`, `test_cli_check_update_filtered_no_updates_mentions_filter`, `test_cli_check_update_last_filter_wins` — all require exit 0 with an up-to-date `Success:` message
- **Inconsistency:** The outcome depends on network access and on an undefined remote source. A faithful implementation that reports a network error, or that finds newer releases, fails these tests.

#### `cli update` without flags must prompt even when no update exists
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "Without those flags, the tool must check for newer versions and prompt."
- **Test:** `tests/test_checkpoint_8.py::TestFunctionality::test_cli_update_requires_confirmation` — requires `[y/n]` in output on Linux
- **Inconsistency:** The `check-update` tests assume no newer version exists. Under that assumption, a reasonable reading is that `cli update` reports "up to date" without prompting. The test encodes the reading that a prompt always appears.

#### `param-dump --with-values` output structure
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "`--with-values` includes the current runtime value for each parameter."
- **Test:** `tests/test_checkpoint_8.py::TestFunctionality::test_cli_param_dump_with_values_reflects_runtime_config` — `data["color"]` must be a dict with `.get("value") is False`
- **Inconsistency:** The spec does not define the JSON shape: top-level object keyed by name, per-parameter dict, or a `value` field. A list of parameter objects, which also satisfies the alphabetical-sort rule, fails.

#### `cmd-dump` shape: flat map keyed by full path vs. a command tree
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "output the registered command tree as JSON ... Each command entry must include `name`, `description`, `longdesc`, `subcommands`, and `synopsis` for leaf commands."
- **Test:** `tests/test_checkpoint_8.py::TestFunctionality::test_cli_cmd_dump_alphabetical` — `data["cli version"]` must exist at top level, with `name == "version"` and a `subcommands` key
- **Inconsistency:** "Command tree" with nested `subcommands` suggests a nested structure, where `cli version` lives under `cli`. The test requires a flat object keyed by full command path.

#### `cli info` list-format key labels
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "The diagnostics include OS, shell, runtime binary and path data, config paths, root and packages paths, and version metadata." No labels are prescribed.
- **Test:** `tests/test_checkpoint_8.py::TestFunctionality::test_cli_info_list_format_field_order` — keys (case-folded) must include exactly `os`, `shell`, `version`, and one containing `config path`
- **Inconsistency:** Labels like `Operating system`, `Shell path`, `AppCtl version`, or `Global config` satisfy the spec but fail the exact-key checks.

#### Version-check vs. system-check ordering for non-`cli` commands
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — system requirement checks run "Before most commands"; an older binary must "show an error ... directing the caller to update". Neither section orders the two checks.
- **Test:** `tests/test_checkpoint_8.py::TestErrors::test_older_binary_non_cli_error` — `site list` with no docker on PATH must exit 1 with "update" in stderr
- **Inconsistency:** If system checks run first, which "before most commands" suggests, the command fails with a runtime error after retries and never prints the update message.

#### Zsh completion format
- **Severity:** low
- **Spec:** `checkpoint_8.md` — "Zsh completions must include short descriptions next to each suggestion."
- **Test:** `tests/test_checkpoint_8.py::TestFunctionality::test_zsh_completions_include_descriptions` — some line must contain `:`
- **Inconsistency:** The separator between a suggestion and its description is unspecified. Tab- or space-separated descriptions satisfy the spec but fail the test.

---

## rejector

### checkpoint_1

#### "Retry up to 3 times" read as 3 total requests
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "If a request receives an HTTP `5xx`, retry it up to 3 times. After the third failure, treat that row as failed, emit `null` output for it..."
- **Test:** `tests/test_checkpoint_1.py::test_api_failure_after_max_retries` — enqueues exactly 3 errors (`[500, 500, 500]`), then asserts `line["output"] is None` and `summary["total_api_calls"] == 3`.
- **Inconsistency:** "Retry up to 3 times" literally means 1 original request plus 3 retries, or 4 requests. An implementation that follows that reading sends a 4th request, gets the mock's default 200 response, and fails both the `output is None` and the `total_api_calls == 3` assertions. The test only accepts the "3 total attempts" reading that the "after the third failure" clause suggests.

#### Regex evaluation requires search semantics
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "`regex`: response text must match the configured `pattern`"
- **Test:** `tests/test_checkpoint_1.py::test_regex_evaluation` — pattern `\d+` against response `"The answer is 42."` must give `passed is True`.
- **Inconsistency:** In regex terms, "match" usually means anchored matching, as in Python's `re.match` or `re.fullmatch`, and both return False here. Only unanchored search passes, but the spec never says the pattern can match anywhere in the text.

### checkpoint_2

#### Single-task summary must omit `tasks`
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "The stdout summary now includes a `tasks` object keyed by executed task name" and "if the config still uses a top-level `task` key, treat it as the Part 1 single-task format; the task name is `task.name`"
- **Test:** `tests/test_checkpoint_2.py::test_backward_compat_single_task` — `assert "tasks" not in result.summary`
- **Inconsistency:** The spec states without qualification that the summary now includes `tasks`, and it gives single-task configs a task name, which suggests they get a `tasks` entry. The test forbids the key for single-task configs, and no spec sentence says to omit it.

#### `first_number` test depends on request arrival order
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "The tool must issue requests concurrently"; `checkpoint_2.md` — "requests from different tasks may run concurrently"
- **Test:** `tests/test_checkpoint_2.py::test_first_number_extract` — enqueues responses `["...an 8 out of 10", "Score: 7.5"]`. The mock hands them out in arrival order, and the test expects row 0 to extract `"8"` and row 1 to extract `"7.5"`, with both passing.
- **Inconsistency:** A spec-faithful concurrent client can deliver row 1's request first, which gives row 1 the "8" response, so both rows fail. The test passes only when requests arrive in input order. Checkpoint 5 later says "concurrent execution must not cause a later input row to consume the response intended for an earlier row", but the client cannot control this beyond the order in which it sends requests.

#### `extracted_answer` for `llm_judge` not specified
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "`result` includes `judge_score`". The spec never defines `extracted_answer` for `llm_judge`. Part 1 defines it as "the extracted comparison value".
- **Test:** `tests/test_checkpoint_2.py::test_llm_judge_pass` — `assert line["result"]["extracted_answer"] == "8"` (the judge's score, as a string)
- **Inconsistency:** The test requires `extracted_answer` to hold the judge score as a string, separate from the integer `judge_score`. An implementer could reasonably leave it `null` or put the extracted generation text there.

### checkpoint_3

#### Exact error wording for malformed ICL file
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "malformed lines or missing keys must terminate the run with exit code 1 before any API requests are sent". No message text is specified.
- **Test:** `tests/test_checkpoint_3.py::test_invalid_icl_file_fails_before_any_api_requests` — `assert "not valid JSON" in result.stderr`
- **Inconsistency:** The test requires a specific stderr phrase that the spec never mentions. It also checks only `not result.ok` instead of exit code 1, and it is marked `functionality` even though it is an error case, so the marker is wrong.

#### Round-robin test assumes sequential request arrival
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "`round_robin`: cycle through setups in order across attempts"; `checkpoint_1.md` — "The tool must issue requests concurrently"
- **Test:** `tests/test_checkpoint_3.py::test_icl_round_robin_strategy` (and `test_cli_icl_overrides`) — asserts the setups in `mock_api.requests`, in arrival order, equal `["setup_a", "setup_b", "setup_a", "setup_b"]`.
- **Inconsistency:** For `sample` with `num_solutions: 4`, the spec allows the 4 independent attempts to run concurrently. If they do, their arrival order at the server is nondeterministic even when attempt i correctly uses setup i mod 2. The test encodes a sequential or strictly ordered dispatch that the spec does not require.

### checkpoint_4

#### Max-iterations row without evaluation expects `passed: false`
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "when evaluation is omitted for a single-solution agentic row, keep the part 1 rule: `result.passed` is `null`"; `checkpoint_1.md` — "`null` when no evaluation is configured"
- **Test:** `tests/test_checkpoint_4.py::test_agentic_max_iterations` — the config has no evaluation (`_make_agentic_config` defaults `eval_type=None`), yet the test asserts `line["result"]["passed"] is False`.
- **Inconsistency:** The spec explicitly says `passed` is `null` for a single-solution agentic row with no evaluation. `test_agentic_echo_handler_basic_loop` asserts exactly that (`res["passed"] is None`) for the same config builder. The sentence "if `max_iterations` is hit, evaluation fails" presupposes an evaluation, so a spec-faithful solution emits `null` here and fails this test.

#### Script tool-handler timeout value not specified
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`script`: run `command` ...; on timeout or non-zero exit, return `"ERROR: <stderr or timeout message>"`". No duration is given.
- **Test:** `tests/test_checkpoint_4.py::test_agentic_script_handler_timeout` — the tool runs `sleep 15` and the test asserts the result starts with `"ERROR:"`. The docstring says "exceeds 10s timeout".
- **Inconsistency:** The test assumes a handler timeout below 15 seconds, but the spec never sets one. The 10-second timeout in checkpoint 2 applies to `script` evaluation, not to tool handlers.

### checkpoint_5

#### TPM reservation must be replaced by actual usage
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "reserve against `estimated_prompt_tokens + max_tokens` before dispatch" and "after the response arrives, record actual `prompt_tokens + completion_tokens` from the API response in the TPM window"
- **Test:** `tests/test_checkpoint_5.py::test_tpm_gate` — with `--tpm 50`, each reservation is ceil(8/0.75)+20 = 31 tokens and the actual usage is 10. The test requires both rows to finish inside a 10s timeout, without overlapping.
- **Inconsistency:** The test passes only if the reservation is released and replaced by actual usage, so the window holds 10 + 31 = 41 ≤ 50. If the reservation stays and actual usage is added on top, the window holds 31 + 10 + 31 = 72 > 50, the second request waits about 60s, and the test times out. The spec says "record actual" but never says the reservation is released.

#### Cost summary precision
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — no rounding rule for `cost`. The summary example uses 2-decimal values (`12.45`, `4.50`, `7.95`, `37.55`).
- **Test:** `tests/test_checkpoint_5.py::test_costs` — `0.011 <= cost["prompt"] <= 0.012`, `0.021 <= cost["completion"] <= 0.022`, `0.96 <= cost["budget_remaining"] <= 0.97`
- **Inconsistency:** An implementation that rounds to 2 decimals, as the example suggests, reports `prompt: 0.01` and `completion: 0.02` and fails. The test requires unrounded or at least 3-decimal values, which the spec never states.

#### Dry-run estimate precision
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — no rounding rule. The example shows `"est_cost": 20.31` and `"est_time_minutes": 9.3`, which look rounded to 2 and 1 decimals.
- **Test:** `tests/test_checkpoint_5.py::test_dry_run` — `est_cost` must be within 0.001 of `0.00419`, and `0.016 <= est_time_minutes <= 0.017`
- **Inconsistency:** Rounding as the example suggests gives `est_cost: 0.0` and `est_time_minutes: 0.0`, and both fail. The test assumes unrounded values.

#### Schema error wording for invalid JSON
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "`result.schema_error` to a human-readable validation message"; "invalid JSON also counts as a schema failure". The only example is "Missing required field: explanation".
- **Test:** `tests/test_checkpoint_5.py::test_schema_fail[greedy-not json-json]` — `assert "json" in line["result"]["schema_error"].lower()`
- **Inconsistency:** The test requires the invalid-JSON message to contain the word "json". The spec asks only for a human-readable message, so a message like "Expecting value: line 1 column 1" would fail.

---

## sheeteval

### checkpoint_1

#### Missing-file and missing-manifest errors must carry a literal `Error:` prefix
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Answer-key file does not exist | Print an error to stderr that includes the missing file path, exit code 1" and "Missing-file diagnostics are contractually semantic (error + missing path), not tied to a single exact message phrase." The `Error:` prefix is mentioned only for the "Invalid checklist coordinate" runtime-failure row.
- **Test:** `tests/test_checkpoint_1.py::test_missing_answer_key_file_is_fatal` and `::test_missing_submission_file_is_fatal` assert `"Error:" in result.stderr`; `tests/cases/checkpoint_1/spec_errors/missing_evalmanifest` has `stderr_contains: ["Error:", "EvalManifest"]`.
- **Inconsistency:** The spec says missing-file diagnostics are not tied to an exact phrase, but the tests require the literal token `Error:`. An implementation that prints `sheeteval: cannot open /path/x.xlsx` meets the spec and fails these tests.

#### Missing-checklist warning wording is asserted verbatim
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Warning to stderr (suppressible) that identifies the missing checklist sheet by its full name (e.g., `<SheetName>_Checklist`)".
- **Test:** `tests/cases/checkpoint_1/functionality/missing_checklist_warns_and_skips` — `stderr_contains: ["missing checklist sheet 'NoChecklist_Checklist'"]`.
- **Inconsistency:** The spec requires only that the warning name the sheet. The test also requires the exact phrase `missing checklist sheet` and single quotes around the name.

#### Unknown-kind warning wording is asserted verbatim
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "If `rule.kind` contains a value other than `literal`, the rule is skipped with a warning to stderr." No wording is given.
- **Test:** `tests/cases/checkpoint_1/functionality/unknown_rule_kind_skips_max_with_warning` — `stderr_contains: ["unknown rule kind 'regex'"]`. `tests/test_checkpoint_2.py::test_report_omits_manual_and_skipped_rules_from_lines_and_totals` also asserts `"unknown rule kind" in result.stderr.lower()`.
- **Inconsistency:** The test fixes the exact message text and quoting, and the spec never states either.

#### `Warning:` prefix is never specified
- **Severity:** low
- **Spec:** `checkpoint_1.md` — warnings are described only as "a warning is emitted to stderr". No prefix is given.
- **Test:** `tests/test_checkpoint_1.py::test_incomplete_yaml_rule_annotation_is_skipped_with_warning` and `::test_missing_rule_annotation_is_skipped_with_warning` assert `"Warning:" in result.stderr`. Later checkpoints (for example `checkpoint_2/functionality/missing_alternate_reference_warns_and_still_matches`, `checkpoint_3/functionality/expression_missing_key_formula_warns`, `checkpoint_5/spec_errors/reference_missing_formula_warns`) do the same.
- **Inconsistency:** Every warning must start with the literal `Warning:`, but no spec text says so. A warning written as `warning: ...` or `[warn] ...` fails.

#### Missing-submission test supplies an invalid answer-key file
- **Severity:** low
- **Spec:** `checkpoint_1.md` — the answer-key and submission existence checks are listed as separate rows. Their order is not specified.
- **Test:** `tests/test_checkpoint_1.py::test_missing_submission_file_is_fatal` writes `answer_key.write_text("")` (an empty, non-xlsx file) and requires `str(missing_submission) in result.stderr`.
- **Inconsistency:** Suppose an implementation opens the answer key before it checks that the submission exists. It hits an xlsx parse error first, and its error message names the wrong file. The test therefore encodes an unstated rule that both files are checked for existence before either is parsed.

### checkpoint_2

#### Unparseable-annotation warning must mention "yaml"
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — an unparseable annotation produces "Warning to stderr (suppressible), skip the rule". No wording is given.
- **Test:** `tests/test_checkpoint_2.py::test_report_omits_manual_and_skipped_rules_from_lines_and_totals` — `assert "yaml" in result.stderr.lower()`.
- **Inconsistency:** The spec never requires the warning to mention YAML. A message such as `Warning: invalid annotation at ReportSkip.B4` meets the spec and fails the test.

#### Negative-tolerance warning wording is asserted
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`rule.tolerance` is negative | Warning to stderr; tolerance is ignored."
- **Test:** `tests/cases/checkpoint_2/functionality/negative_tolerance_treated_as_zero_warning` — `stderr_contains: ["negative tolerance"]`.
- **Inconsistency:** The test requires the exact phrase `negative tolerance`, and the spec gives no message text.

#### Report-write failure must leave stdout empty
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Report file write failure (permission denied, invalid path) | Print error to stderr; exit code 1." Elsewhere: "After grading completes, the tool prints exactly one line to stdout". The spec never says whether that line prints before or after the report write.
- **Test:** `tests/cases/checkpoint_2/spec_errors/report_file_write_failure_is_fatal` — `stdout_exact: ""` and `returncode: 1`.
- **Inconsistency:** If an implementation prints `Assignment Score:` and then attempts the report write, it meets the stated contract but fails this test. The test encodes an unstated ordering in which file writes happen before the stdout summary.

### checkpoint_3

#### Exponent associativity contradicts "spreadsheet-style" convention
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "**Operators** follow spreadsheet-style precedence and associativity" and "Arithmetic follows spreadsheet-style precedence for the supported operators."
- **Test:** `tests/cases/checkpoint_3/hidden/computed_exponent_right_assoc` — submission `=2^3^2`, answer-key value `512`, expected `Assignment Score: 3 / 3`.
- **Inconsistency:** Excel, Google Sheets and LibreOffice all evaluate `^` left to right, so `=2^3^2` gives `(2^3)^2 = 64`. The test expects the right-associative math result, 512. A spec-faithful spreadsheet-style evaluator gets 64 and scores 0. The same file's precedence matrix also expects `=-2^2` to give 4, which is spreadsheet-style, so the tests mix the two conventions.

#### Concatenation vs comparison precedence follows non-spreadsheet order
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "spreadsheet-style precedence and associativity, covering parentheses, unary negation, exponentiation, multiplication and division, addition and subtraction, comparisons, and string concatenation."
- **Test:** `tests/cases/checkpoint_3/functionality/operator_precedence_matrix` — `C5` formula `=1&2=2`, expected value `"11"`.
- **Inconsistency:** In spreadsheet precedence, `&` binds tighter than `=`. So `=1&2=2` means `"12"=2`, which is FALSE (0 under this spec). The test expects `1&(2=2)` = `"11"`, which makes comparison bind tighter. That matches only one reading of the spec's listing order and contradicts the "spreadsheet-style" wording.

#### Formula-error warnings asserted with exact wording and cell format
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "The warning includes the function name (preserving the original case as written in the formula) and the cell location." Circular references and malformed formulas produce only a "Warning to stderr". No wording is given for any of these.
- **Test:** `tests/cases/checkpoint_3/spec_errors/unsupported_function_warning_includes_function_and_cell` — `stderr_contains: ["unsupported function 'vLoOkUp'", "WarnCell.F6"]`. `tests/test_checkpoint_3.py::test_formula_eval_failure_scores_zero_in_penalty_mode` requires `"unsupported function 'VLOOKUP'"`. `checkpoint_3/functionality/computed_circular_reference_warns` requires `"circular reference"`, and `computed_malformed_formula_warns` requires `"malformed formula"`. `tests/test_checkpoint_6.py::test_scenario_formula_errors_warn_and_fail_case` repeats these three phrases.
- **Inconsistency:** The tests fix the exact phrases, the quoting style, and a `<Sheet>.<Cell>` location format. The spec states none of them. For example, a warning reading `Warning: F6 on WarnCell uses unsupported function vLoOkUp` would fail.

### checkpoint_4

#### Prerequisite-gated fatal rule triggers the fatal halt
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "**Fatal (`F`):** When a fatal-flagged rule's comparison produces outcome INCORRECT (not CORRECT), all remaining unevaluated rules on that sheet are immediately skipped." A gated rule "is not evaluated", so no comparison runs.
- **Test:** `tests/cases/checkpoint_4/functionality/fatal_prereq_interaction_skips_remaining` expects `[PREREQ] B3 B3: 0 / 3 (requires B2)` and `[SKIPPED] B4 B4: 0 / 4` for an `F` rule that was gated. `checkpoint_4/hidden/fatal_prereq_concealed_combo`, `checkpoint_4/spec_errors/fatal_prereq_uses_unmet_dependency` and `checkpoint_5/hidden/boolean_penalty_prereq_fatal_combo` expect the same.
- **Inconsistency:** The spec ties the fatal trigger to a comparison producing INCORRECT. A PREREQ rule never runs a comparison, so a literal reading would keep grading B4. The tests take the "(not CORRECT)" parenthetical to mean any non-CORRECT outcome, including PREREQ. That is one reading of an ambiguous sentence.

#### Word flag `manual` conflicts with single-character flag parsing
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "If a rule's `flags` value is `manual` (case-insensitive), the rule is manual-graded." `checkpoint_4.md` — "The `flags` column in _Checklist supports single-character modifiers ... **Recognized flags:** `F`, `C`, `CF`, `FC`, and `M` (manual, behavior unchanged). If the `flags` value contains unrecognized characters, a warning is emitted to stderr".
- **Test:** Two regression tests use the word `manual` and require empty stderr. `tests/cases/checkpoint_1/functionality/manual_flag_aliases_case_insensitive` uses `MANUAL`, `Manual` and `mAnUaL` with `stderr_absent: true`. `tests/cases/checkpoint_7/functionality/manual_rule_excluded_from_html_rows` uses `manual` with `stderr_absent: true`.
- **Inconsistency:** Under checkpoint 4's character-based rule, `manual` contains the unrecognized characters `a`, `n`, `u` and `l`, so the spec requires a warning. The tests forbid any stderr output. A solution must silently special-case the whole word, and checkpoint 4 never says to.

#### Malformed dependency reference must produce "not on current sheet" wording
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`rule.depends` references a cell not on the current sheet | Treat as unmet dependency; emit warning to stderr". The spec does not cover malformed coordinates or give message wording.
- **Test:** `tests/cases/checkpoint_4/spec_errors/fatal_prereq_uses_unmet_dependency` — `depends: ["bad-ref", "B2"]` with `stderr_contains: ["dependency", "not on current sheet", ...]`.
- **Inconsistency:** `bad-ref` is a malformed coordinate, not a cell on another sheet, yet the test requires the exact phrase `not on current sheet`. An implementation that warns `invalid dependency coordinate 'bad-ref'` meets the spec and fails.

### checkpoint_5

#### Alternate pointing at a formula-less cell must not warn
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "When `alternates` are specified, each alternate cell coordinate references an answer-key cell containing an alternative formula." A missing primary formula triggers a warning. The spec does not say what happens when an alternate has no formula.
- **Test:** `tests/cases/checkpoint_5/functionality/reference_and_reference_expr_alternates` — `reference` alternates `["Z9", "E3"]`, where `Z9` is empty in the answer key, with `stderr_absent: true`.
- **Inconsistency:** An implementation could reasonably warn about an alternate with no formula, by analogy with the primary-cell rule. The test silently requires the alternate to be skipped without a warning.

### checkpoint_6

#### `fail-message`, `$expected`, `$actual` and `$<CellRef>` are never defined
- **Severity:** medium
- **Spec:** `checkpoint_6.md` lists `fail-message` only as a new column name. It refers to "`$<CellRef>` placeholder" and "Numeric rendering for `$expected` and `$actual` substitutions" but never says what those placeholders hold, where `fail-message` text appears in check mode, or how `fail-message` relates to `fail-template`.
- **Test:** `tests/cases/checkpoint_6/core/fail_template_feedback_in_normal_mode` expects `Feedback: Need 10, got 8`. That means `$expected` is the answer-key value and `$actual` is the submission value. `checkpoint_6/hidden/missing_placeholder_warning` requires `fail-message` rendering in check mode to resolve `$Z9` against the submission and warn.
- **Inconsistency:** The tests depend on placeholder semantics and on `fail-message` being rendered in check mode, but the spec only names these features without defining them. An implementer has to guess what each placeholder means and when the column is processed.

#### Check-mode warnings asserted with exact wording
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "A `scenarios` case missing `input` or `output`: emit a warning to stderr" and "A `$<CellRef>` placeholder referencing a cell that does not exist in the submission ...: emit a warning to stderr". No wording is given.
- **Test:** `tests/cases/checkpoint_6/functionality/scenario_invalid_cases_do_not_count_checks` — `stderr_contains: ["missing input/output"]`. `checkpoint_6/hidden/missing_placeholder_warning` — `stderr_contains: ["placeholder '$Z9' not found in submission"]`.
- **Inconsistency:** Both tests fix exact phrases that the spec never states.

#### Scenario with missing key formula still emits one FAIL check per case
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "The answer-key graded cell must contain a formula. If not, emit a warning and the rule scores 0." The Error Handling table repeats: "`scenario` kind on a cell where the answer key has no formula: emit a warning to stderr, rule scores 0."
- **Test:** `tests/cases/checkpoint_6/spec_errors/scenario_key_formula_missing_warns` expects `FAIL: Scenario Missing Formula.case_a`, `FAIL: Scenario Missing Formula.case_b` and `Total: 0 / 2 passed`.
- **Inconsistency:** The spec says only that the rule scores 0. It does not say whether this rule-level failure still expands into per-case checks, or counts as one failed check, or as none. The test encodes the per-case expansion.

### checkpoint_7

#### Normal-mode HTML subtotal text uses `Sheet '<name>':` prefix
- **Severity:** high
- **Spec:** `checkpoint_7.md` — "A `<p class=\"subtotal\">` element after the table with the text `<sheet-name>: <earned> / <max>`."
- **Test:** `tests/test_checkpoint_7.py::test_threshold_html_uses_default_message_when_manifest_message_is_blank` expects `<p class="subtotal">Sheet 'DefaultThreshold': 0 / 3</p>`. `tests/cases/checkpoint_7/hidden/multi_sheet_threshold_removes_only_target_table` uses the regex `<p class="threshold">Need at least five</p>\s*<p class="subtotal">Sheet 'DropTable': 0 / 4</p>`.
- **Inconsistency:** The spec gives the subtotal text as `DefaultThreshold: 0 / 3`, but the tests require the text-report form `Sheet 'DefaultThreshold': 0 / 3`. A spec-faithful implementation fails both tests.

#### Exact HTML header labels and bare-tag markup are required
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — the header cells are described only as being "for: rule identifier, cell reference, outcome, earned points, and possible points". In check mode, the spec says they "identify: rule identifier, cell reference, check name, result, and fail message".
- **Test:** `tests/cases/checkpoint_7/core/html_basic_structure` requires the exact string `<tr><th>Rule ID</th><th>Cell</th><th>Outcome</th><th>Earned</th><th>Possible</th></tr>`. `checkpoint_7/core/check_mode_html_table_and_fail_message` and `hidden/check_mode_concealed_hint_html` require `<th>Check Name</th>`, `<th>Result</th>` and `<th>Fail Message</th>`. `functionality/check_mode_pass_row_empty_fail_message` uses the regex `<td>B2</td>\s*<td>B2</td>\s*<td>pass_check</td>\s*<td>PASS</td>\s*<td></td>`.
- **Inconsistency:** The tests fix exact header labels, adjacency with no whitespace inside the header row, and attribute-free `<th>`/`<td>` tags. The spec describes only the semantic content of each column.

#### `html_tag_counts` regex never matches tags with attributes
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "Element structure is fixed: `<table>` per sheet, `<tr>` per rule". Attributes on these elements are not prohibited.
- **Test:** `tests/case_utils.py::_assert_tag_counts` builds `pattern = rf"<{re.escape(str(tag))}(\\s|>)"`. In a raw f-string, `\\s` matches a literal backslash followed by `s`, not whitespace. Tests that use this helper: `checkpoint_7/core/html_basic_structure` (`table: 1, tr: 2, th: 5`), `checkpoint_7/hidden/multi_sheet_threshold_removes_only_target_table` (`table: 1`), and `tests/test_checkpoint_7.py::test_html_two_sheets_both_tables_present` (`table: 2`).
- **Inconsistency:** Running the helper's regex on `<table class="x"><table>` counts 1, because only bare tags match. A spec-valid report that uses `<table class="sheet">` or `<tr class="rule">` is undercounted and fails. The helper should use `(\s|>)`.

#### Feedback-row and threshold-element markup asserted beyond the spec
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "Feedback rows are `<tr class=\"feedback\">` elements immediately following the rule row" and "a single threshold message element using `class=\"threshold\"`". Neither the cell structure nor the element type is given.
- **Test:** `tests/cases/checkpoint_7/hidden/feedback_row_in_html` requires `<tr class="feedback"><td colspan="5">Expected 10 got 7</td></tr>`. `checkpoint_7/hidden/multi_sheet_threshold_removes_only_target_table` requires `<p class="threshold">Need at least five</p>`.
- **Inconsistency:** The `colspan="5"` attribute and the `<p>` element type are both unstated. A `<tr class="feedback"><td>...</td></tr>` row or a `<div class="threshold">` element meets the spec and fails these tests.

#### Scenario-case `fail-template` feeds the check-mode Fail Message column
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "**Fail Message**: the rendered fail message (with placeholder substitution applied)". `checkpoint_6.md` mentions `fail-message` (a checklist column) and `fail-template` (an annotation or scenario field), but never says which one fills the check-mode fail message.
- **Test:** `tests/cases/checkpoint_7/hidden/check_mode_scenario_fail_message_html` has an empty `fail-message` column and a case-level `"fail-template": "Need $expected got $actual"`, and expects `Need 6 got 5` in the HTML.
- **Inconsistency:** The test assumes a scenario case's `fail-template` fills the check-mode Fail Message cell when the `fail-message` column is blank. No spec text establishes that precedence or fallback, and `$expected` here must mean the case `output`.

---

## sith

### checkpoint_1

#### Star import honors `__all__`, but the spec defines "public" as "does not start with `_`"
- **Severity:** high
- **Spec:** `checkpoint_1.md` — "`from os import *` makes all public names from `os` visible." and "A name is public if it does not start with `_`." `__all__` is never mentioned in checkpoint 1.
- **Test:** `tests/test_checkpoint_1.py::test_complete_star_import_uses_all` — `mod.py` is `__all__ = ['visible']\nvisible = 1\nhidden = 2\n`; asserts `"hidden" not in names`.
- **Inconsistency:** `hidden` does not start with `_`, so under the checkpoint 1 definition it is public and a spec-faithful star import exposes it. The `__all__` rule only appears in checkpoint 3, so this checkpoint 1 test asserts behavior its own spec contradicts.

#### Param completion description `"param name"` is unstated
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — the `description` column lists formats for functions, classes, imports, assignments and keywords. It gives no format for `param`.
- **Test:** `tests/test_checkpoint_1.py::test_complete_function_param_is_visible_with_param_metadata` — asserts `item["description"] == "param name"`.
- **Inconsistency:** The exact string `param <name>` cannot be derived from the spec. An implementer could just as reasonably emit `statement` or `name`.

### checkpoint_2

#### `is None` narrowing section is empty
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — the heading `### \`is None\`` is followed by no text.
- **Test:** `tests/test_checkpoint_2.py::test_infer_none_narrowing_in_if_branch` (expects `"None"` for an unannotated param inside `if x is None:`), `::test_complete_none_branch_excludes_string_attributes` (expects `strip` absent inside `if x is None:`), and `::test_infer_is_not_none_narrowing_excludes_none`.
- **Inconsistency:** The tests require `is None` / `is not None` narrowing semantics that the spec announces with a heading but never defines.

#### `is not None` on an unresolvable param must return non-empty definitions
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "If the name cannot be resolved, return an empty array (exit 0)."
- **Test:** `tests/test_checkpoint_2.py::test_infer_is_not_none_narrowing_excludes_none` — for `def f(x):\n    if x is not None:\n        return x|`, asserts `definitions` is non-empty.
- **Inconsistency:** `x` is a bare parameter with no annotation or call sites, so its type cannot be resolved. A spec-faithful tool returns `[]`. The test passes only if the tool returns something else, such as a `param` definition, and the spec never says to do that. The test name ("excludes_none") also does not match what it asserts.

#### Union dedupe test forbids the `instance` type that checkpoint 1 rules assign to `common = 1`
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — for assignments, the description is `instance of <type>` when the RHS is a literal. Test `test_complete_name_scope_prefix_and_insert_text` establishes that `type` is `"instance"` for such names. `checkpoint_2.md` does not say which candidate wins when union attributes are deduplicated.
- **Test:** `tests/test_checkpoint_2.py::test_complete_union_dedupe_keeps_single_candidate` — `A.common` is a method and `B.common = 1`; asserts `item["type"] in {"function", "statement"}`.
- **Inconsistency:** If dedupe keeps B's candidate, the checkpoint 1 rules give `type == "instance"`, and the test rejects that. The test silently requires either A's candidate or a `statement` classification, and neither is specified.

#### Cursor "on a name" convention (cursor at end of identifier) is unstated
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "If the cursor is not on a name, exit 1." The spec does not say whether a column just past the identifier's last character counts as "on" the name.
- **Test:** every `infer`/`goto` test in `tests/test_checkpoint_2.py` (e.g. `test_goto_on_variable_name_returns_assignment_site`, `"b|"`) puts the cursor immediately after the identifier, while `test_infer_cursor_not_on_name_exits_1` expects an error at col 2 of `x = 1`.
- **Inconsistency:** A tool that treats the cursor as sitting on the character at `col` sees a newline or `(` in every success case and would exit 1. The tests encode the "touching the end counts" reading without the spec stating it. The same convention runs through checkpoints 3–6.

#### Tuple `isinstance` narrowing not specified
- **Severity:** low
- **Spec:** `checkpoint_2.md` — only `isinstance(x, SomeClass)` is described.
- **Test:** `tests/test_checkpoint_2.py::test_infer_tuple_isinstance_narrowing_yields_union` — `isinstance(x, (A, B))`; expects both `A` and `B`.
- **Inconsistency:** The tuple form is a natural extension but is not stated.

### checkpoint_3

#### Circular-import "move on" semantics; the hides-name test encodes one reading
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "resolve what is available at the point of the circular reference and move on. Names not yet defined at the point of circular import are simply not visible."
- **Test:** `tests/test_checkpoint_3.py::test_circular_import_hides_name_not_yet_defined` — `a.py: from b import early\nlate = 1`, `b.py: from a import late\nearly = 2`, main `from b import late`; asserts `_defs(result) == []`. Compare `::test_circular_import_returns_available_symbol_type`, which expects `int` for the mirror-image structure.
- **Inconsistency:** If the tool "moves on" past the circular `from b import early` in `a.py`, then `late = 1` is defined and `b.late` resolves to `int`. The test requires the other reading, in which module `a` stops at the circular import so `late` never becomes visible. The spec does not pick between these readings.

#### Import-site `goto` result `type` must be the imported object's kind
- **Severity:** medium
- **Spec:** `checkpoint_2.md`/`checkpoint_3.md` — goto without `--follow-imports` "returns the `import` statement itself", and the description for imports is "the import statement text". The `type` of an import-site definition is never stated.
- **Test:** `tests/test_checkpoint_3.py::test_goto_import_site_has_import_description_and_type` — asserts `first["type"] == "class"` for `from shapes import Circle`.
- **Inconsistency:** The result points at an import statement, so `statement` or `module` are equally plausible types. Requiring the target's kind (`class`) is unstated.

#### Success-path tests marked `error`
- **Severity:** low
- **Spec:** n/a (marker semantics: ERROR = error-path cases)
- **Test:** `tests/test_checkpoint_3.py::test_relative_import_above_root_unresolvable_but_not_error` and `::test_follow_imports_fallback_to_import_statement_when_unresolvable` — both are `@pytest.mark.error` but assert `returncode == 0` with normal output.
- **Inconsistency:** These are normal success-path behaviors, so the `error` marker miscategorizes them.

### checkpoint_4

#### Output envelope keys for `references`, `search`, `names` unstated
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — gives per-item field tables for `references`, `search`, and `names` but never names the top-level JSON key. Only `signatures` is hinted at ("return an empty signatures array").
- **Test:** `tests/test_checkpoint_4.py` — `_field(payload, "references")`, `_field(payload, "results")` (search), `_field(payload, "names")`.
- **Inconsistency:** An implementer must guess the keys. `"results"` for `search` is especially non-obvious, since `"definitions"` or `"search"` are equally plausible.

#### Dataclass constructor signatures synthesized from fields
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — `name` is "Function or class name". Nothing says a dataclass call's signature is synthesized from annotated fields with defaults.
- **Test:** `tests/test_checkpoint_4.py::test_signatures_dataclass_constructor_includes_annotated_fields` and `::test_signatures_dataclass_constructor_with_qualified_decorator` (core) — expect params `"x: float"`, `"y: float=0.0"`, `"name: str"`, `"amount: int=1"`.
- **Inconsistency:** The class has no `__init__` in source, so these core tests require behavior the signatures spec never mentions.

#### `names` keeps duplicate rebinding entries
- **Severity:** low
- **Spec:** `checkpoint_4.md` — "List names defined in a file." It does not say whether repeated bindings appear once or per occurrence.
- **Test:** `tests/test_checkpoint_4.py::test_names_default_preserves_repeated_top_level_bindings` — `value = 1\nvalue = 2`; expects entries at `(1,0)` and `(2,0)`.
- **Inconsistency:** Deduplicating by name is a reasonable reading that this core test rejects.

#### Success-path tests marked `error`
- **Severity:** low
- **Spec:** n/a
- **Test:** `tests/test_checkpoint_4.py::test_references_unresolved_name_returns_empty`, `::test_search_no_results_returns_empty_array` — `@pytest.mark.error` but assert exit 0 with empty arrays.
- **Inconsistency:** These are empty-result success cases, so the `error` marker miscategorizes them.

### checkpoint_5

#### `--until` end position semantics unstated
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "Extract the expression from `<line>:<col>` to `--until <line>:<col>`". It does not say whether the end is inclusive or exclusive.
- **Test:** `tests/test_checkpoint_5.py::test_extract_function_creates_helper_and_rewrites_callsite` (core) and the other extract-function tests — the selection ends at `--until 5:0` (column 0 of the following `return total` line). The extract-variable tests use an exclusive end column.
- **Inconsistency:** With an inclusive end, `5:0` includes the first character of `    return total`. A tool could then classify the selection as a partial statement and exit 1. The tests assume exclusive end semantics.

#### Multiple-return tuple formatting
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "If multiple: return a tuple in source order and update the call site to tuple-unpack".
- **Test:** `tests/test_checkpoint_5.py::test_extract_function_multiple_returns_uses_tuple_unpacking`, `::test_extract_function_at_module_level`, `::test_extract_function_multiple_returns_preserve_source_order` — exact substrings `"return x, y"` and `"x, y = compute_vals(a, b)"`.
- **Inconsistency:** `return (x, y)` or `(x, y) = ...` also satisfy the spec but fail the exact-substring checks.

#### Error-path tests marked `functionality`
- **Severity:** low
- **Spec:** n/a
- **Test:** `tests/test_checkpoint_5.py::test_rename_collision_in_scope_exits_1`, `::test_rename_invalid_identifier_exits_1`, `::test_inline_function_definition_has_explicit_error_message`, `::test_extract_variable_partial_expression_has_explicit_error_message`, `::test_rename_keyword_new_name_exits_1`, `::test_inline_class_definition_has_explicit_error` — all assert exit 1 but are marked `functionality`, not `error`.
- **Inconsistency:** These are error cases that the markers place in the wrong group.

### checkpoint_6

#### Fake Python executables only answer specific probe-script substrings
- **Severity:** high
- **Spec:** `checkpoint_6.md` — `env info`/`env list` report `version`, `is_virtualenv`, `prefix`, `sys_path` for an executable. The spec does not say how the tool must query the interpreter.
- **Test:** `tests/test_checkpoint_6.py::_make_fake_python`, used by `test_env_info_with_explicit_executable` (core). The fake returns `True` only if the `-c` code contains the literal `"sys.prefix != sys.base_prefix"`. It returns JSON only if the code contains both `"sys.prefix"` and `"sys.path"` and not that literal, and so on. The test asserts `payload["is_virtualenv"] is True` and `payload["prefix"] == "/tmp/fakevenv"`.
- **Inconsistency:** A spec-faithful tool that probes with `sys.base_prefix != sys.prefix`, `hasattr(sys, "real_prefix")`, or a single combined JSON script gets the wrong answer from the fake and fails. Passing depends on matching undocumented probe text.

#### Env output envelope and discovery mechanism unstated
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — `env list` says "Find and list available Python installations on the system", and `find-virtualenvs` says "Output: same format as `env list`". Neither names a top-level key or a discovery method.
- **Test:** `tests/test_checkpoint_6.py::test_env_list_includes_fake_envs`, `::test_env_list_sort_order_descending_version`, `::test_env_find_virtualenvs_*` — read `payload["environments"]`, and expect `python3.10`/`python3.11`/`python3.12`/`python` executables to be discovered by scanning `PATH`.
- **Inconsistency:** The `"environments"` key and PATH scanning for `python3.X` names are both required but unstated.

#### Runtime fallback `full_name`/`name` for namespace definitions unstated
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — namespace-derived infer/goto definitions use `description` `"{type} (runtime)"` and keep `type`. It says nothing about `name`, `full_name`, `module_path`, `line`, or `column`.
- **Test:** `tests/test_checkpoint_6.py::test_interpreter_goto_uses_first_namespace_match_wins` — asserts `d.get("full_name") == "first_mod.dup"`. `::test_interpreter_infer_namespace_fallback` asserts `name == "runtime_var"` for `infer`, even though `infer` of a builtin value normally yields `name == "int"` per checkpoint 2.
- **Inconsistency:** The `<module>.<key>` full_name format and the use of the key as `name` for `infer` are not stated.

#### Namespace attribute completions inherit the receiver's type
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "For namespace-derived results, `description` is exactly `"{type} (runtime)"` and `type` is the namespace type string." `attributes` is just "Known attributes for classes/modules" (an array of strings, with no per-attribute type).
- **Test:** `tests/test_checkpoint_6.py::test_runtime_attribute_completion_from_namespaces` — expects completion `groupby` to have `type == "DataFrame"` and `description == "DataFrame (runtime)"`.
- **Inconsistency:** `DataFrame` is the type of `df`, not of `groupby`. Labeling each attribute with the receiver's type is one reading. The spec does not say what type an attribute-only completion gets.

#### Non-core section tests lack the `functionality` marker
- **Severity:** low
- **Spec:** n/a
- **Test:** `tests/test_checkpoint_6.py` — under the "Functionality checkpoint-local tests (non-core)" header, `test_env_find_virtualenvs_with_path_finds_immediate_subdirs`, `test_project_init_merges_only_passed_fields`, `test_setting_case_insensitive_false_changes_matching`, `test_setting_add_bracket_appends_open_paren`, `test_context_module_level_is_empty`, `test_runtime_attribute_completion_from_namespaces`, `test_interpreter_attribute_completion_prefers_static_receiver`, `test_env_list_sort_order_descending_version`, `test_project_init_includes_all_default_fields`, `test_interpreter_multiple_namespace_objects`, `test_interpreter_prefers_static_symbol_when_namespace_has_same_name`, `test_interpreter_namespaces_use_first_match_wins`, `test_env_find_virtualenvs_scans_default_locations`, `test_env_info_default_executable_includes_sys_path`, `test_complete_uses_project_config_sys_path` have no marker.
- **Inconsistency:** The unmarked tests are graded as CORE, which contradicts the file's own "non-core" section label.

---

## test_translator

### checkpoint_1

#### Empty test file must produce `error`, but the spec never says so
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "If tests are discoverable, every discovered test ID must appear **exactly once** in `passed` or `failed`." and "If test discovery fails, output must be: `{"status":"error","passed":[],"failed":[]}`". Nothing says that finding zero tests counts as a discovery failure. (`checkpoint_5.md` adds "If no tests are discovered ... this is a discovery error" only later.)
- **Test:** `tests/test_checkpoint_1.py::test_error_cases[17_empty_tests-*]` (data `tests/data/checkpoint_1/errors/17_empty_tests/tests.py` holds only comments). The test accepts only a generate failure, exit code 2, or `status == "error"`. Same pattern in `tests/data/checkpoint_2/errors/04_empty_container_tests`.
- **Inconsistency:** At checkpoint 1 a valid file with zero assertions is discoverable, so a spec-faithful `test` could print `{"status":"pass","passed":[],"failed":[]}` with exit 0. The tests require an error that the spec only introduces at checkpoint 5.

#### Missing entrypoint in solution must be `error`, but the coverage rule points to `fail`
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Tests not executed for any reason must be listed in `failed`." There is no rule that a solution missing the callable is an error.
- **Test:** `tests/test_checkpoint_1.py::test_error_cases[16_undefined_function-*]` (the solution defines only `something_else`, and the test asserts `target(3) == 3`). Also `tests/test_checkpoint_2.py::test_error_cases[01_missing_set_entrypoint|02_missing_counter_entrypoint|03_missing_decimal_entrypoint-*]`. Each requires exit 2 or `status == "error"`.
- **Inconsistency:** Discovery succeeds for these files because the tests are well formed. The only problem is that the solution lacks the callable. Under the coverage rule, a spec-faithful implementation lists the tests in `failed` and exits 1, which these tests reject.

### checkpoint_2

#### Hidden tests depend on assignment and unpacking patterns the spec has not introduced yet
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "Allowed non-comment code (any scope): `def ...:` blocks ..., assertions ..., raise-any expectation blocks". `checkpoint_2.md` adds value types, tolerance, and typed raises, but no assignment statements. Assigning an entrypoint result is first defined in `checkpoint_5.md` ("an entrypoint call is a statement or assignment, and immediately followed by one or more asserts").
- **Test:** `tests/test_checkpoint_2.py::test_func_cases` with data such as `func/108_dict_key_collision` (`result = get_collision_dict()` then `assert len(result) == 2`), `func/163_deque_maxlen_compare` (`d1, d2 = compare_maxlen()`), `func/262_abs_reversed` (`a, b = get_pair()` then `tol = 0.01`), and `func/05_dict_decimal_keys` (`result = ...; expected = {...}; assert result == expected`). All of them must reach `status == "pass"`.
- **Inconsistency:** An implementation that accepts only the constructs listed so far would reject these files. Passing requires the checkpoint 5 assignment semantics three checkpoints early.

### checkpoint_3

#### Assertions that never call the entrypoint are silently skipped at checkpoint 1 but become errors under single-call traceability
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "Each test must be traceable to exactly one entrypoint invocation." and "Aside from primitive operations and tolerance helpers, tests must not depend on other calls." `checkpoint_4.md` repeats that each assertion "must trace to exactly ONE entrypoint invocation."
- **Test:** `tests/test_checkpoint_1.py::test_func_cases[11_non_entrypoint_excluded-*]`, which runs as a regression test from checkpoint 3 on. It expects `status == "pass"` for a file that contains `assert other_func(1) == 100`, `assert helper(2) == 200`, and `assert unrelated() == True`. Checkpoint 2 func cases (`100_dict_neg_int_keys`: `assert lookup_neg(...)`, `120_set_single_elem`: `assert get_string_single() == {"only"}`, `126_set_order_invariant`: `assert {1, 2, 3} == {3, 1, 2}`) also expect a pass. By contrast, `tests/test_checkpoint_4.py::test_no_call_error_func[74_no_entrypoint_call]` expects an error for `assert x > 0`, which also has no entrypoint call.
- **Inconsistency:** From checkpoint 3 on, an assertion that calls no entrypoint, or calls a different function, breaks the traceability rule. Checkpoint 4 data treats that as an error. The earlier tests still demand a silent skip and a `pass`, so the two behaviors cannot both hold.

### checkpoint_4

#### Loops that "cannot be evaluated" must `fail` per the spec, but the tests require `error`
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "A parameterization loop statement itself is a test: ... **fail** if zero iterations (or cannot be evaluated)".
- **Test:** `tests/test_checkpoint_4.py::test_loop_error` with `70_undefined_iterator` (`for x in undefined_list:`), `71_non_iterable` (`for x in 42:`), and `72_malformed_unpack` (`for a, b, c in [(1, 2)]:`). The test accepts only a generate failure, exit 2, or `status == "error"`.
- **Inconsistency:** These loops are syntactically valid and fail only at evaluation time, which the spec says makes the loop test `fail` (exit 1). The test asserts `status == "error"` and would reject the spec-mandated `{"status":"fail",...}`.

#### Same-line ID suffix changes from `#k` to `:k` for loop assertions
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "If multiple tests originate from the same line: `tests.py:<line>#0`, `#1`, …". `checkpoint_5.md` — "Multiple tests on the same line use `#k` suffix". `checkpoint_4.md` — "assertion IDs: tests.py:3:0, tests.py:3:1".
- **Test:** `tests/test_checkpoint_4.py::test_loop_id_generation` asserts `"tests.py:3:0" in passed` and `"tests.py:3" not in passed`. `test_loop_pass_when_assertions_fail`, `test_mixed_pass_fail_same_iteration`, and `test_sequential_loops_separate_ids` assert the same `:k` form.
- **Inconsistency:** Several tests from one line already have a defined suffix (`#k`) in checkpoints 1 and 5. Checkpoint 4 introduces a second, colon-based form without reconciling the two, and checkpoint 5 restates only `#k`. The tests lock in the checkpoint 4 form.

#### Entrypoint call in a `while` condition passes, but a call in a `for` iterator is an error
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Assertions inside loop generate tests and must obey single-call traceability. Each assertion in the loop body must trace to exactly ONE entrypoint invocation." and "Nested loops do NOT allow multiple entrypoint calls across nesting".
- **Test:** `tests/test_checkpoint_4.py::test_while_loop_func[09_while_multiple_conditions]` expects `pass` for `while i < len(values) and identity(values[i]) > 0:` followed by `assert identity(values[i]) > 0`. `test_multi_call_error_func[69_filter_with_call]` expects an error for `for x in filter(lambda x: identity(x) > 0, ...): assert identity(x) > 0`.
- **Inconsistency:** Both cases put an entrypoint call in the loop header and another in the body. The spec gives no rule that separates a `while` condition from a `for` iterator, yet the tests require opposite outcomes.

### checkpoint_5

#### Generated tester files match the "test-like" pattern that is now a discovery error
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "Non-`.py` files with test-like names are a discovery error. Test-like patterns: `test*.{ext}`, ..." and "Tests may exist in any `.py` files under `<tests_dir>` recursively." `checkpoint_1.md` — `generate` "writes a tester file in `<tests_dir>`" named `tester.js` / `tester.ts` (and `tester.cpp` / `tester.rs` in `checkpoint_6.md`).
- **Test:** Every `test` run for javascript, typescript, cpp, or rust from checkpoint 5 on expects `pass` or `fail` after `generate` has written `tester.<ext>` into `<tests_dir>`, for example `tests/test_checkpoint_5.py::test_core_mutation_pass[*-javascript]`. Several data dirs also ship stale tester files, for example `tests/data/checkpoint_1/core/pass/01_basic_equality/tester.js` and `tests/data/checkpoint_2/func/04_dict_mixed_keys/tester.ts`, even for python runs. For python runs, the generated `tester.py` and the copied `solution.py` are `.py` files that recursive discovery would scan as test files.
- **Inconsistency:** `tester.js` matches `test*.js`, so a literal reading of checkpoint 5 makes every non-Python run a discovery error caused by the harness's own output. The spec never exempts tester or solution files, but the tests require them to be ignored.

#### Checkpoint 2 regression cases break the new mutation-pattern constraints
- **Severity:** high
- **Spec:** `checkpoint_5.md` — mutation-style tests are valid only when the call is "immediately followed by one or more asserts with no entrypoint call, and each such assert references at least one variable passed to the mutation call (or directly assigned from it)". It also says "If a file uses mutation patterns outside these constraints -> discovery error."
- **Test:** Checkpoint 2 func cases that still run as regression tests and expect `pass`:
  - `func/144_counter_dict_equality`: `result = counter_equals_dict()` / `assert result == {...}` / `assert Counter({"x": 5}) == {"x": 5}`.
  - `func/182_defaultdict_dict_equality`: `assert defaultdict(int, {"x": 5}) == {"x": 5}` after the result asserts.
  - `func/206_decimal_int_equality`: `assert Decimal("5") == 5` after the result asserts.
  - `func/262_abs_reversed`: `tol = 0.01` between the call and the asserts.
  - `func/05_dict_decimal_keys`: `expected = {...}` between the call and the assert.

  The checkpoint 5 cases `117_assert_missing_reference` (trailing `assert True`) and `102_statement_between_mutation_assert` (`x = 1` in between) expect an error for the same shapes.
- **Inconsistency:** Under checkpoint 5 these regression files are discovery errors. Their tests still require `status == "pass"`, so no single implementation can satisfy both checkpoints.

#### Aliased variable passes even though the assert references neither the argument nor the result
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "each such assert references at least one variable passed to the mutation call (or directly assigned from it)".
- **Test:** `tests/test_checkpoint_5.py::test_mutation_edge_cases[222_mutation_aliased_variable]` expects `pass` for `a = [3, 1, 2]` / `b = a` / `sort_colors(a)` / `assert b == [1, 2, 3]`. By contrast, `101_assert_refs_wrong_var` (`sort_colors(a)` / `assert b == [1, 2, 3]`) expects an error.
- **Inconsistency:** `b` is not passed to `sort_colors` and is not assigned from its result, so the spec makes this a discovery error. The only difference from case 101 is a runtime alias that a static rule cannot see.

#### Mutation inside `try` passes while mutation inside `if` errors
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "an entrypoint call is a statement or assignment, and immediately followed by one or more asserts".
- **Test:** `tests/test_checkpoint_5.py::test_mutation_with_exceptions[204_mutation_in_try_success]` expects `pass` for `try:` / `sort_colors(a)` / `except:` / `pass` / `assert a == [1, 2, 3]`. `test_invalid_mutation_error[113_mutation_inside_if]` expects an error for `if True:` / `sort_colors(a)` / `assert a == [1, 2, 3]`.
- **Inconsistency:** In both cases the call sits inside a compound block and the assert follows the block, separated in 204 by the `except` clause. The spec gives no basis for accepting one and rejecting the other.

### checkpoint_6

#### Checkpoint 1 regression test still requires `cpp` and `rust` to be rejected
- **Severity:** high
- **Spec:** `checkpoint_6.md` — "`--lang cpp` and `--lang rust` are supported for `generate` and `test`."
- **Test:** `tests/test_checkpoint_1.py::test_invalid_lang_flag` is parametrized with `["ruby", "go", "rust", "java", "cpp", ""]` and asserts `gen_result.returncode != 0` for `generate ... --lang rust` / `--lang cpp`.
- **Inconsistency:** From checkpoint 6 on, the regression test cannot pass for a spec-faithful implementation, because `generate` with a valid `tests.py` and `--lang cpp|rust` must succeed.

#### Rust deque is "skipped" in the spec but must error in a core test
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "All value types and behaviors supported in Python tests must be supported for C++/Rust targets too" but also "Python's `collections.deque` operations are skipped for Rust targets" and "Tests requiring deque behavior use `@pytest.mark.skipif` for Rust".
- **Test:** `tests/test_checkpoint_6.py::test_deque_rust_skipped` (unmarked, so CORE) asserts `"generate_failed" in result or result.get("status") == "error"` for a deque mutation test with `--lang rust`.
- **Inconsistency:** The spec contradicts itself (full parity versus deque skipped) and never defines what "skipped" means at the CLI level. The test then requires a generate failure or an `error` status, and it is an error expectation that carries no `error` marker.

#### Rust solutions assume the harness injects `use` imports and a custom `HashMap`
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "Rust solutions: Single file containing solution functions" and "`HashMap<String, V>` lookups must accept owned `String` keys (e.g., `get_mut(String::from("items"))`)". Nothing says the harness supplies imports.
- **Test:** `tests/solutions.py` Rust solutions used by `tests/test_checkpoint_6.py`, such as `get_nested` (uses `HashMap` with no `use`), `update_dict`, `sort_nested_list`, `get_nested_with_null` (all without `use std::collections::HashMap`), and `remove_from_set` / `add_to_set` (use `Hash` / `HashSet` without importing them). Each must compile and reach `pass`.
- **Inconsistency:** These files do not compile as standalone Rust. Passing requires the generated tester to inject std imports and to shadow `HashMap` with a type whose `get_mut` accepts an owned `String`. The spec hints at the second requirement but never states the first.

### checkpoint_7

#### `--list-tests` on an empty file must pass, contradicting the empty-discovery error
- **Severity:** high
- **Spec:** `checkpoint_5.md` — "If no tests are discovered in `<tests_dir>` (recursively), this is a discovery error." `checkpoint_7.md` — "`--list-tests`: outputs `status="pass"` if discovery succeeds".
- **Test:** `tests/test_checkpoint_7.py::test_edge_list_tests_empty_file` writes an empty `tests.py`, asserts `gen_result.returncode == 0`, and then asserts `status == "pass"`, `passed == []`, `failed == []`. Conversely, `tests/test_checkpoint_5.py::test_directory_path_edge_error[364_empty_py_file]` and `tests/test_checkpoint_8.py::test_error_empty_tests_file` require an error for the same empty input.
- **Inconsistency:** Discovery of an empty `tests.py` fails under checkpoint 5, so `--list-tests` should report `error`. The test also forbids rejecting the file at generate time, which other error tests explicitly allow.

#### Bare call followed by `assert True` must run and time out instead of being a discovery error
- **Severity:** high
- **Spec:** `checkpoint_5.md` — mutation-style asserts must each reference "at least one variable passed to the mutation call (or directly assigned from it)". Otherwise the file is a "discovery error".
- **Test:** `tests/test_checkpoint_7.py::test_edge_infinite_loop_timeout[infinite_loop_timeout]` uses `infinite_loop()` / `assert True`, expects `status == "fail"`, and expects `"tests.py:1"` in `failed`. `tests/test_checkpoint_5.py::test_invalid_mutation_error[100_assert_no_reference]` expects an error for the same shape (`sort_colors(a)` / `assert True`).
- **Inconsistency:** The file is invalid under checkpoint 5 and should produce `error`. The test also expects the ID on the call line (`tests.py:1`), whereas checkpoint 5 tests (`233_same_line_suffix`, `234_exact_line_numbers_nested`) put mutation-test IDs on the assert line.

#### Python concurrent-async test makes two entrypoint calls but forbids a generate failure
- **Severity:** high
- **Spec:** `checkpoint_3.md` — "Multiple entrypoint calls in one test are unsupported." and "tests must not depend on other calls". `checkpoint_5.md` — mutation patterns outside the constraints are a "discovery error". `checkpoint_1.md` — `generate` may fail with a non-zero exit.
- **Test:** `tests/test_checkpoint_7.py::test_edge_concurrent_async[python]` uses `results = asyncio.get_event_loop().run_until_complete(asyncio.gather(async_add(1, 2), async_add(3, 4)))` / `assert results == [3, 7]` and asserts `"generate_failed" not in result`.
- **Inconsistency:** The statement contains two entrypoint calls and non-primitive helper calls, so a spec-faithful implementation may reject it at generate time. Every other checkpoint 3 to 5 error test accepts that. This test turns that legitimate rejection into a failure.

#### Unknown or empty `--run` IDs must error, which the spec does not state
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "`--run <id>`: only the selected test ID appears in passed/failed." Behavior for an ID that matches no discovered test is not specified.
- **Test:** `tests/test_checkpoint_7.py::test_error_run_invalid_test_id` (`nonexistent_test_id:999`), `test_edge_run_wrong_file_id` (`other_file.py:1`), and `test_edge_run_empty_id` (`""`). Each requires exit 2, `status == "error"`, or a non-zero exit.
- **Inconsistency:** A reasonable reading is to run nothing and print `{"status":"pass","passed":[],"failed":[]}` with exit 0. The tests encode an unstated error rule.

#### Total-timeout tests assume compile and startup time is excluded, which the spec never says
- **Severity:** medium
- **Spec:** `checkpoint_7.md` — "`--total-timeout-ms <int>`" and "timed out or not-executed tests must appear in `failed`". The spec does not say what the total budget covers.
- **Test:** `tests/test_checkpoint_7.py::test_edge_not_executed_in_failed[not_executed_due_to_timeout]` runs for all five languages with `total_timeout_ms: 150` and asserts exact sets `passed == {"tests.py:1"}`, `failed == {"tests.py:2"}`. `test_total_timeout_pass` requires all tests to pass within 1000 ms for cpp and rust as well.
- **Inconsistency:** If the total budget includes compiling `tester.cpp` or `tester.rs`, which is a natural reading of a total timeout, test 1 also times out and the exact-set assertions fail. The tests silently require that compilation fall outside the budget.

#### Syntax-error expectation is marked `functionality` instead of `error`
- **Severity:** low
- **Spec:** `checkpoint_7.md` — `--list-tests` outputs `pass` only "if discovery succeeds".
- **Test:** `tests/test_checkpoint_7.py::test_edge_list_tests_syntax_error` carries `@pytest.mark.functionality` but passes only when the result is exit 2, `status == "error"`, or a non-zero exit.
- **Inconsistency:** The test checks error behavior but is grouped as FUNCTIONALITY rather than ERROR, so it is counted in the wrong category.

### checkpoint_8

#### `profile` exit codes are never specified, but the tests assert exact codes
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "`profile` prints JSON including at least: `status`, `passed`, `failed`, `runtime_ns` ...". The spec defines no exit codes for `profile`. The 0/1/2 mapping is defined only for `test` in `checkpoint_1.md`.
- **Test:** `tests/test_checkpoint_8.py::assert_result_status` asserts `returncode == 0` for pass and `1` for fail. `test_error_n_zero`, `test_error_n_negative`, `test_error_warmup_negative`, `test_error_non_integer_values`, `test_error_missing_solution_file`, `test_error_empty_tests_file`, and `test_error_wrong_argument_order` each assert `returncode == 2`.
- **Inconsistency:** An implementer can only infer that `profile` reuses the `test` exit codes. Argparse-style validation failures (for example, `-n abc`) would also need to exit with exactly 2, which the spec never requires.

#### Validation rules for `-n` and `--warmup` are unstated beyond `k < n`
- **Severity:** medium
- **Spec:** `checkpoint_8.md` — "`-n <trials>` (default `1`)" and "`--warmup <k>` (must satisfy `k < n`)". The spec gives no lower bound for `n`, no sign rule for `k`, and no default for `k`.
- **Test:** `tests/test_checkpoint_8.py::test_error_n_zero` (`-n 0`), `test_error_n_negative` (`-n -1`), and `test_error_warmup_negative` (`-n 5 --warmup -1`, where `k < n` holds) all require exit 2.
- **Inconsistency:** `--warmup -1` with `-n 5` satisfies the only stated constraint, yet the test requires an error. Rejecting `n <= 0` is likewise never stated.

---

## textdrop

### checkpoint_1

#### Editor form markup asserted with exact attribute quoting
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Both paths serve an HTML page containing a form for composing and submitting text. The form posts to `/submit` using `application/x-www-form-urlencoded` encoding."
- **Test:** `tests/test_checkpoint_1.py::test_editor_root_form_posts_urlencoded` — `assert 'method="post"' in html` and `assert 'action="/submit"' in html`
- **Inconsistency:** The spec fixes what the form does, not how its attributes are written. A valid form using single quotes (`action='/submit'`) or unquoted attributes fails these substring checks.

#### Error-case tests marked as functionality
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "`content` ... Required"; "Non-empty `mode` value → HTTP 400 with a user-facing HTML error page."
- **Test:** `tests/test_checkpoint_1.py::test_missing_content_field_is_rejected`, `::test_submit_rejects_missing_content_field`, `::test_submit_rejects_whitespace_mode_value` — each asserts `assert_html_status(response, 400)` but is marked `@pytest.mark.functionality`.
- **Inconsistency:** These tests check 400 rejections, the same kind of case the file marks `@pytest.mark.error` elsewhere, so they are grouped in the wrong category. The first two are also exact duplicates of each other.

### checkpoint_2

#### Ordered list with non-1 start must render bare `<ol>`
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Ordered lists: lines starting with `1.` (or any digit sequence followed by `.`) produce `<ol>` with `<li>` items"
- **Test:** `tests/test_checkpoint_2.py::test_ordered_list_allows_non_one_numeric_prefix` — content `"7. seven\n9. nine"`, asserts `"<ol>" in response.text`
- **Inconsistency:** Standard (CommonMark) renderers emit `<ol start="7">` for a list that starts at 7, so the literal `<ol>` substring is absent. The spec never says the start number is dropped. The test therefore requires an unstated choice that common markdown libraries do not make.

#### Language-tagged fenced block must contain literal `<pre><code>`
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "The highlighted output contains `<span>` elements wrapping individual tokens within the `<pre>` block. The exact CSS class names applied to the spans are implementation-defined"
- **Test:** `tests/test_checkpoint_2.py::test_fenced_code_tokenization_depends_on_language_hint[```python...]` — asserts `"<pre><code>" in response.text` before checking for `<span`
- **Inconsistency:** For highlighted blocks, the spec only requires spans inside `<pre>`. Typical output such as `<pre><code class="language-python">` or Pygments' `<pre><span>` fails the bare `<pre><code>` substring, and nothing in the spec forbids either form.

#### No `<span` anywhere on a page with an untagged fence
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Fenced code blocks without a language identifier render as plain `<pre><code>` content without any token-level `<span>` wrappers."; `checkpoint_6.md` — "the rendered HTML page includes the creation time as visible text"
- **Test:** `tests/test_checkpoint_2.py::test_fenced_code_tokenization_depends_on_language_hint[```\nprint('x')\n```]` — `assert "<span" not in response.text` (whole page)
- **Inconsistency:** The spec only bans spans inside the code block, but the test bans them in the whole page, including layout chrome. This test also runs as a regression in checkpoint 6, so wrapping the new creation timestamp in a `<span>` (a natural choice) breaks it.

#### Plain-text page must contain no `<h1` anywhere
- **Severity:** low
- **Spec:** `checkpoint_2.md` — empty or absent mode "continues to select plain-text rendering"
- **Test:** `tests/test_checkpoint_2.py::test_json_submission_defaults_to_plain_text_when_mode_missing_or_empty` — `assert "<h1" not in view.text`
- **Inconsistency:** The test is meant to show that the content was not rendered as markdown, but it checks the whole page. A layout with a site header like `<h1>TextDrop</h1>` fails even when the note is correctly rendered as plain text.

#### JSON missing-body rejection marked as functionality
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "empty or whitespace-only content is rejected with HTTP 400"
- **Test:** `tests/test_checkpoint_2.py::test_json_submission_rejects_missing_or_wrong_body_key` — asserts HTML 400 but is marked `@pytest.mark.functionality`
- **Inconsistency:** This is an error case, but it is not marked `error` like the parallel `test_submit_rejects_invalid_payloads`.

### checkpoint_3

#### TOC nesting asserted with no whitespace between `</a>` and `<ul>`
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Each heading level that is deeper than its predecessor opens a new nested `<ul>` inside the parent `<li>`"
- **Test:** `tests/test_checkpoint_3.py::test_toc_nesting_mirrors_heading_hierarchy` — `assert "Parent</a><ul>" in toc_html` and `assert "Child</a><ul>" in toc_html`
- **Inconsistency:** The spec fixes the nesting structure but says nothing about whitespace. A correctly nested TOC that puts a newline or indentation between the link and the nested list (`</a>\n<ul>`) fails.

#### `/render` validation cases marked as functionality
- **Severity:** low
- **Spec:** `checkpoint_3.md` — Error Handling lists empty content, unsupported mode, invalid UTF-8 and unsupported Content-Type as HTTP 400.
- **Test:** `tests/test_checkpoint_3.py::test_render_rejects_invalid_payloads` — asserts HTML 400 for exactly these cases but is marked `@pytest.mark.functionality`
- **Inconsistency:** These are spec error cases, and sibling tests in the same file (`test_render_json_rejects_unsupported_mode`, `test_render_json_rejects_invalid_utf8_bytes`) mark the same kind of case as `error`.

### checkpoint_4

#### Debug template test depends on guessed filenames and placeholder syntax
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "When `--debug` is enabled, the service reads ... page layout templates from `./templates/`". No template filenames, template language, or placeholder names are specified.
- **Test:** `tests/test_checkpoint_4.py::test_debug_mode_template_reload_without_restart` — writes only `base.html, layout.html, note.html, editor.html, error.html, status.html, page.html, doc.html, document.html` using `{{title}}`, `{{head_extra}}`, `{{body}}`, then requires `/about` to contain the marker from one of them
- **Inconsistency:** An implementation that follows the spec but names its layout something else (e.g. `main.html`, `_layout.html`), or uses different placeholder names, cannot produce the marker. The spec leaves template naming fully to the implementer, so passing depends on guessing the test's list.

#### Debug docs-reload tests conflict with the template-reload test
- **Severity:** high
- **Spec:** `checkpoint_4.md` — "switches template, asset, and documentation resolution from bundled sources to filesystem paths"; "No bundled fallback is allowed in debug mode"
- **Test:** `tests/test_checkpoint_4.py::test_debug_mode_docs_reload_from_filesystem` — `_write_debug_workspace` fills every listed template with `<!doctype html><html><head><title>Debug</title></head><body>debug-template</body></html>` (no content placeholder), then asserts `"Debug About" in first.text` and `"Updated About" in second.text`
- **Inconsistency:** To pass `test_debug_mode_template_reload_without_restart`, `/about` must be rendered through one of these template files. In this test those files contain no slot for the document body, so a placeholder-based implementation that honours debug templates outputs only `debug-template` and fails. Only unusual designs, such as appending content outside the template, can pass both tests.

#### 404 bodies required to be byte-identical across route classes
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "All HTTP 404 responses across the entire service use the same HTML status page template."
- **Test:** `tests/test_checkpoint_4.py::test_404_template_is_consistent_across_route_classes` — `assert missing_note.text == missing_static.text == missing_route.text`
- **Inconsistency:** "Same template" does not imply identical output. A shared template that includes the requested path or a context-specific message ("Note not found" vs "File not found") meets the spec but fails this byte-equality check.

#### robots.txt trailing newline
- **Severity:** low
- **Spec:** `checkpoint_4.md` — fixed content shown in a code block ending with `Allow: /`
- **Test:** `tests/test_checkpoint_4.py::test_robots_txt_body_is_exact_and_stable` — `expected = ... "Allow: /\n"` with `response.text == expected`
- **Inconsistency:** The spec's code block does not show whether the body ends with a newline, but the test requires exact equality with a trailing `\n`. An implementation without a final newline fails.

### checkpoint_5

#### `/render` must not set `user_id` cookie
- **Severity:** low
- **Spec:** `checkpoint_5.md` — "On successful note creation (`POST /submit` returning HTTP 302), the server returns a valid `user_id` token". Behavior on other endpoints is not stated.
- **Test:** `tests/test_checkpoint_5.py::test_cookie_not_set_on_render_endpoint` — `assert "user_id=" not in set_cookie` for `POST /render` with `--id_seed`
- **Inconsistency:** The spec says when the cookie must be set but never says it must not be set elsewhere. An implementation that issues the identity cookie on any write-like request (including preview) fails a requirement the spec does not state.

### checkpoint_6

#### Stored `created_at` must use the display format exactly
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — payload includes "`created_at` (ISO 8601 UTC timestamp used for note view display)". The no-fractional-seconds `...Z` format is specified only for the rendered page.
- **Test:** `tests/test_checkpoint_6.py::test_object_payload_contains_required_fields` — `re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", created_at)`; `::test_object_backend_rendered_timestamp_matches_stored_created_at` — `payload.get("created_at") == view_timestamp.group(0)`
- **Inconsistency:** Storing `2024-03-15T09:42:17.123456+00:00` (valid ISO 8601 UTC) and formatting it at display time satisfies the spec text. Both tests reject that: they require the stored string to be byte-identical to the displayed one.

#### Rendered pages must be byte-identical across backends apart from the timestamp
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "All existing behavior ... works identically regardless of which storage backend is active. The choice of backend is invisible to HTTP clients."
- **Test:** `tests/test_checkpoint_6.py::test_backend_transparency_includes_rendered_body_equivalence` — creates one note on a local server and one on an object server, replaces only timestamps, then `assert normalized_local == normalized_remote`
- **Inconsistency:** The two notes get different generated IDs. Any page that shows its own note ID (for example a natural "raw" link to `/n/{id}/text`, or a canonical URL) differs between backends even though backend choice is invisible. The test silently forbids the view page from showing its own ID, which no checkpoint states.

#### Read-failure test requires a backend GET even right after a write
- **Severity:** medium
- **Spec:** `checkpoint_6.md` — "The object backend must satisfy read-after-write consistency for a note created and retrieved by the same running TextDrop process." and "Read failure during `GET /n/{noteID}` ... returns HTTP 500"
- **Test:** `tests/test_checkpoint_6.py::test_object_backend_runtime_read_failure_returns_html_500` — creates a note, then expects `GET /n/{id}` and `/text` to return 500 because the store's GETs return 503
- **Inconsistency:** The read-after-write wording invites a write-through cache, and an implementation with one serves the just-written note with 200 and never sees the backend failure. The test encodes one reading, that every note read must reach the object store, and the spec does not state this outright.

#### Unreachable-endpoint startup failure marked as functionality
- **Severity:** low
- **Spec:** `checkpoint_6.md` — Error Handling: "Provider authentication/connectivity failure | Startup failure, non-zero exit code, error on stderr"
- **Test:** `tests/test_checkpoint_6.py::test_startup_fails_when_object_endpoint_is_unreachable` — marked `@pytest.mark.functionality`
- **Inconsistency:** This is a spec-listed error case, but it is not marked `error` like the parallel `test_startup_fails_for_inaccessible_or_missing_container`.

---

## trajectory_api

### checkpoint_1

#### "Assistant step before the end" rule: the test picks one reading of an ambiguous sentence
- **Severity:** medium
- **Spec:** `checkpoint_1.md` — "If any assistant steps exist, **at least one** assistant step must appear before the end of the trajectory."
- **Test:** `tests/test_checkpoint_1.py::test_create_requires_assistant_before_end` turns every step except the last into `user` and makes the last step the only `assistant`. It expects `400 INVALID_INPUT` with a non-null `field_path`.
- **Inconsistency:** "Appear before the end" can mean "somewhere in the trajectory", and under that reading this payload is valid. The test requires a stricter reading: some assistant step must sit at an index below `len-1`. Later checkpoints' tests contradict this reading (see checkpoint_2), so an implementer cannot tell which reading is intended.

#### Which field is reported when several step fields are invalid
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "For **non-assistant** steps: `input_tokens`, `output_tokens`, `cost` **MUST** be `null`." The spec does not say which field to report when more than one is wrong.
- **Test:** `tests/data/checkpoint_1_cases.json` `spec_errors.non_assistant_with_tokens` sends a user step with all three fields non-null. It expects `field_path` const `"trajectory[0].input_tokens"`.
- **Inconsistency:** Reporting `cost` or `output_tokens` first fits the spec equally well, but the test fails it.

#### Server timestamps must have no fractional seconds
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "All timestamps in responses are ISO-8601 UTC with `Z`." The example shows `"2025-10-12T14:03:22Z"`.
- **Test:** Every `created_at` (and later `updated_at`, `finalized_at`, `activated_at`) schema uses the pattern `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$`.
- **Inconsistency:** `2025-10-12T14:03:22.123Z` is valid ISO-8601 UTC with `Z`, but it fails the pattern. Only the example implies second precision.

#### Hidden case names do not match what the cases test
- **Severity:** low
- **Spec:** n/a
- **Test:** `hidden.get_uppercase_uuid` requests the lowercase id `/trajectories/00000000-0000-4000-8000-000000000000`. `hidden.totals_single_assistant` reads `create_task_exactly_200_chars`, whose only step is a `user` step.
- **Inconsistency:** Neither case covers what its name says, so the uppercase-UUID and single-assistant behaviours go untested at this checkpoint. The tests themselves still pass.

### checkpoint_2

#### Finalize tests contradict each other on "assistant only at the end"
- **Severity:** high
- **Spec:** `checkpoint_2.md` — finalize returns "`422 Unprocessable Entity` (`VALIDATION_FAILED`) if the trajectory violates the constraint 'at least one assistant step must appear before the end' (from Part 1)."
- **Test:** `hidden.finalize_rejects_assistant_at_end` finalizes a trajectory with steps `[user, assistant]` and expects `422 VALIDATION_FAILED`. `hidden.finalize_metrics_exactly_50_entries` finalizes `hidden_create_for_rev_tracking`, which also has steps `[user, assistant]` and no appends. It expects `200` with `status: "finalized"`.
- **Inconsistency:** The two trajectories have the same step shape, but one test expects rejection and the other expects success. No implementation can pass both.

#### Later tests create finalized trajectories that the checkpoint_1 test rejects
- **Severity:** high
- **Spec:** `checkpoint_2.md` — the end-position rule is relaxed "only" for in-progress trajectories, and finalized creates still follow Part 1.
- **Test:** `spec_cases.create_finalized_trajectory_default` (status defaults to finalized, steps `[user, assistant]`) and `hidden.hidden_create_finalized` (`"status": "finalized"`, steps `[user, assistant]`) both expect `201`. The same shape expects `201` in checkpoint_3 `hidden.hidden_create_finalized`, in many checkpoint_4 creates (`hidden_create_for_no_grammar`, `hidden_create_for_reparse`, `regression_create_trajectory_works`, and others), and in checkpoint_5 `create_trajectory_with_tool_execution` and `hidden_create_trajectory`. Meanwhile `test_checkpoint_1.py::test_create_requires_assistant_before_end`, which still runs as a regression test, expects `400` for a finalized create whose only assistant step is the last step.
- **Inconsistency:** A finalized create whose single assistant step is last must be rejected for the checkpoint_1 test and accepted for every later checkpoint's tests. No implementation can pass both.

#### Exact error message for a decreasing cost is never stated
- **Severity:** low
- **Spec:** `checkpoint_2.md` gives only the output_tokens message: "assistant.output_tokens must be cumulative and non-decreasing across assistant steps".
- **Test:** `spec_errors.append_violating_cost_totals` expects the message const `"assistant.cost must be cumulative and non-decreasing across assistant steps"`.
- **Inconsistency:** The cost wording has to be guessed by analogy. Any other wording fails the test.

#### Success setup cases carry the `error` marker
- **Severity:** low
- **Spec:** n/a
- **Test:** `test_checkpoint_2.py::test_checkpoint_2_spec_errors` runs every key in `spec_errors`. That includes `create_in_progress_trajectory` (201), `append_steps_to_in_progress` (200), and `finalize_with_updated_metrics` (200). The same pattern appears in checkpoint_3 (`append_steps_first`, `append_steps_second`, `create_in_progress_trajectory`) and checkpoint_5 (`hidden_create_trajectory`, `hidden_setup_grammar`, `hidden_setup_toolpack`, `setup_active_toolpack`).
- **Inconsistency:** These success-path cases are scored in the ERROR group rather than CORE or FUNCTIONALITY.

### checkpoint_3

#### A fork whose only assistant step is last is expected to finalize
- **Severity:** high
- **Spec:** `checkpoint_2.md` (still in force) — finalize returns 422 if "at least one assistant step must appear before the end" is violated.
- **Test:** `hidden.regression_fork_append_finalize_sequence` finalizes `regression_double_fork_same_parent`. That fork has `up_to_step: 1` of `[user, assistant, user, assistant]`, so its steps are `[user, assistant]`. The test expects `200 finalized`. The regression test `checkpoint_2 hidden.finalize_rejects_assistant_at_end` expects `422` for the same shape.
- **Inconsistency:** This repeats the checkpoint_2 conflict. A solution that enforces the rule fails this test, and a solution that skips it fails the checkpoint_2 regression test.

#### Fork top-level validation errors use an error code the spec never names
- **Severity:** medium
- **Spec:** `checkpoint_3.md` lists `422 VALIDATION_FAILED` only "for schema/running-total violations within `"append"`". It says top-level fields "follow the same non-empty/max-length constraints as Part 1" and that `"status": "finalized"` is only allowed without `append`, but gives no error code for either.
- **Test:** `hidden.fork_task_exceeds_200_chars`, `fork_environment_exceeds_200`, `fork_branch_exceeds_64_chars`, `fork_status_invalid_value`, `fork_invalid_date_format`, `fork_metrics_*`, and `spec_errors.fork_finalized_with_append` all expect `422 VALIDATION_FAILED`.
- **Inconsistency:** The Part 1 analogue for the same constraints is `400 INVALID_INPUT`, and an implementer reusing it would fail these tests. The spec never says that non-append fork errors use 422 VALIDATION_FAILED.

#### `lineage` is required inside `record`
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "GET /trajectories/{id} Now also returns the `lineage` object." In Part 1, `record` is "<original submitted document>".
- **Test:** `spec_cases.get_trajectory_with_lineage` requires a top-level `lineage` and also `record.lineage` with `parent_id`, `parent_rev`, `forked_from_step`, and `branch`.
- **Inconsistency:** The spec never says to inject `lineage` into the stored record. Under Part 1's definition, `record` is the submitted document, which has no lineage.

#### A finalized fork may end with its only assistant step
- **Severity:** medium
- **Spec:** `checkpoint_3.md` allows `"status": "finalized"` only when `append` is empty. It does not say whether the Part 1/Part 2 end-position rule applies to a fork created as finalized.
- **Test:** `hidden.fork_status_finalized_empty_append` forks `up_to_step: 2` of `[system, user, assistant, user, assistant]`, giving `[system, user, assistant]`. It expects `201` with `status: "finalized"`.
- **Inconsistency:** Creating the same steps as finalized through Part 1 is rejected by the checkpoint_1 test, and finalizing them is rejected by checkpoint_2 `finalize_rejects_assistant_at_end`. The test adopts the reading that fork-to-finalized skips the rule.

#### Exact `field_path` formats the spec does not state
- **Severity:** low
- **Spec:** `checkpoint_3.md` gives only `"append[2].cost"` and `"up_to_step"` as examples.
- **Test:** `hidden.fork_metrics_array_value` expects `"metrics.array_metric"`. `fork_metrics_null_value` expects `"metrics.null_metric"`. `fork_append_exceeds_100_steps` expects `"append"`. `search_parent_id_invalid_format` expects `"parent_id"`, while the checkpoint_1 tests treat query-error `field_path` as "Spec ambiguous: may be null or string".
- **Inconsistency:** These exact strings are one choice among several reasonable ones, and the query-param case contradicts the leniency the checkpoint_1 tests apply.

### checkpoint_4

#### What `span` covers is unspecified, and the spec example does not fit the test
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "`span`: byte offsets in UTF-8 within step.content". Example 2 shows `"args_raw": "q=Euler characteristic", "span": { "start": 13, "end": 49 }`.
- **Test:** `spec_cases.get_trajectory_with_tool_calls` uses content `<tool search_wiki args="q=Euler characteristic"/> Thinking...` and expects `span` `{start: 0, end: 49}`. That is the whole `TOOL_CALL` match.
- **Inconsistency:** The spec never says whether `span` covers `TOOL_CALL`, `TOOL_ARGS`, or something else. The example's 36-byte span fits neither the 49-byte call nor the 22-byte args.

#### Test grammars rely on undefined `letter`/`digit` and free-text special sequences
- **Severity:** medium
- **Spec:** `checkpoint_4.md` — "Grammar string must be valid ISO/IEC 14977-style EBNF". Unparseable grammars or missing nonterminals give `INVALID_GRAMMAR`.
- **Test:** Every valid grammar (e.g. `upload_activate_grammar`, `hidden_setup_grammar_local_sim`) uses the undefined nonterminals `letter` and `digit`, plus `? any char except '"' ?`. The tests expect `201` and exact extraction (`args_raw` `"q=Euler characteristic"`).
- **Inconsistency:** In ISO 14977, `letter`/`digit` are not built-ins and special sequences have implementation-defined meaning. The tests require an unstated convention: `letter` and `digit` act as character classes, and the English text inside `? ... ?` is interpreted. A strict parser that rejects undefined rules fails them.

#### `grammar_len` values in the spec examples are wrong
- **Severity:** low
- **Spec:** `checkpoint_4.md` Example 1 shows `"grammar_len": 167` and Example 4 shows `"grammar_len": 188`.
- **Test:** `spec_cases.upload_activate_grammar` and `upload_grammar_without_activation` send the same grammars, which are 149 and 146 bytes. They assert only `"type": "integer"`.
- **Inconsistency:** The example values do not match the byte length of the example grammars. The tests do not depend on them.

### checkpoint_5

#### Trajectory create expects 200 instead of 201
- **Severity:** high
- **Spec:** `checkpoint_1.md` — "Create trajectory … Success: `201 Created`". `checkpoint_5.md` does not change this.
- **Test:** `tests/data/checkpoint_5_cases.json` `spec_cases.create_trajectory_with_tool_execution` (`POST /trajectories`) expects `"status_code": 200`. The identical request in `spec_errors.hidden_create_trajectory` expects `201`.
- **Inconsistency:** A spec-faithful server returns 201 and fails this core test. `fetch_file_snapshot` and `get_trajectory_with_execution_data` use this case as setup, and `run_case` asserts the setup's status, so both of those tests fail too.

#### An oversized toolpack expects 413, but the spec says 400
- **Severity:** high
- **Spec:** `checkpoint_5.md` — the body is "a ZIP archive (≤ **10 MB**)". Errors are "`400 INVALID_INPUT` (missing files, bad sizes)". The toolpack error list has no 413.
- **Test:** `spec_errors.toolpack_too_large` sends a 10,487,085-byte ZIP (just over 10 MiB). The harness declares the Content-Length and sends no body. The test expects `413 PAYLOAD_TOO_LARGE`.
- **Inconsistency:** Under the spec, an archive over the size limit is a "bad size" and gets `400 INVALID_INPUT`. The test requires a status and code the checkpoint never lists for this endpoint.

#### `span.end` in spec Example 2 is wrong
- **Severity:** low
- **Spec:** `checkpoint_5.md` Example 2 shows `<tool write_result args="file=answer.txt;value=4"/>` with `"span": { "start": 0, "end": 49 }`.
- **Test:** `spec_cases.get_trajectory_with_execution_data` expects `span.end` const `51`.
- **Inconsistency:** The tag is 51 bytes long, so the spec example is wrong. An implementer who copies the example value would be misled.

---

## xjq

### checkpoint_1

#### Pretty-print indent width is asserted but never specified
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "XML node results: pretty-print serialized XML" (no indent width given).
- **Test:** `tests/test_checkpoint_1.py::test_xpath_xml_nodes_are_pretty_printed` and `::test_deeply_nested_xml_pretty_printing` — expect exact lines such as `"  <name>Alice</name>"` and `"    <c>x</c>"` (2-space indent per level).
- **Inconsistency:** The spec never states the indent width. A pretty-printer using 4 spaces or tabs satisfies the spec but fails these core and functionality tests.

#### Error-asserting test marked as functionality
- **Severity:** low
- **Spec:** `checkpoint_1.md` — "Malformed/empty XML input: stderr message, exit code `1`".
- **Test:** `tests/test_checkpoint_1.py::test_whitespace_only_stdin_returns_xml_parse_error` — marked `@pytest.mark.functionality` but calls `assert_error(result, "xml", "parse", "syntax", "empty")`.
- **Inconsistency:** This is an error case, but it is graded as FUNCTIONALITY instead of ERROR. The sibling `test_empty_stdin_returns_error` carries `@pytest.mark.error`.

### checkpoint_2

#### `--text-all` must concatenate per matched element, which the spec never states
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "`--text-all`: descendant text extraction from matched elements" and "Multi-match text output joins lines with `\n`". In contrast, `selector ::text` "returns all descendant text nodes (one text node per line)".
- **Test:** `tests/test_checkpoint_2.py::test_text_all_with_multiple_elements_joins_with_newlines` expects exactly 2 lines for two `<div>a<b>1</b></div>` matches. `::test_text_all_deeply_nested_with_whitespace` expects `<div>\n  <span>hello</span>\n  <span>  world  </span>\n</div>` to produce the single line `"hello world"`.
- **Inconsistency:** The tests require all descendant text of each element to be joined into one normalized line. The spec's only descendant-text rule (`::text`) emits one node per line, and an implementer following that model would output `hello` and `world` on separate lines. Per-element concatenation is first stated only in checkpoint 5, and only for union queries.

#### Whitespace-only text result must produce no newline at all
- **Severity:** low
- **Spec:** `checkpoint_2.md` — "Strip each result and collapse internal whitespace runs". The "write nothing" rule in `checkpoint_1.md` covers only "No-match output".
- **Test:** `tests/test_checkpoint_2.py::test_text_all_on_whitespace_only_element_is_empty_output` — asserts `result.stdout == ""` for a match whose text normalizes to empty.
- **Inconsistency:** The element matches, so the no-match rule does not apply. The spec never says empty results are dropped, so printing the empty result followed by `\n` is spec-faithful but fails.

#### Mixed `::text` modes error must use specific vocabulary
- **Severity:** medium
- **Spec:** `checkpoint_2.md` — "Mixing direct and descendant `::text` modes in one comma-separated CSS query is invalid (stderr message, exit code `1`)." No wording is required.
- **Test:** `tests/test_checkpoint_2.py::test_css_mixed_text_modes_in_comma_query_returns_error` — `assert_error(result, "css", "selector", "invalid")`.
- **Inconsistency:** A natural message such as "cannot mix ::text modes" satisfies the spec but contains none of the required tokens. (`test_invalid_css_selector_returns_error` asserts the same tokens, but "css"/"selector" is a reasonable inference there.)

### checkpoint_3

#### Empty-string element serialization form is unstated
- **Severity:** medium
- **Spec:** `checkpoint_3.md` — "Primitive values map to element text"; checkpoint 1 says only "pretty-print serialized XML".
- **Test:** `tests/test_checkpoint_3.py::test_json_empty_string_preserves_element_with_empty_text` — expects `//key` on `{"key": ""}` to print exactly `<key type="str"></key>`.
- **Inconsistency:** Nothing in the spec chooses between `<key type="str"></key>` and the equally valid self-closing `<key type="str"/>`. The expected value reflects one library's handling of empty-string text.

#### Error-asserting tests not marked as error
- **Severity:** low
- **Spec:** `checkpoint_3.md` — top-level primitives "fall back to XML parsing", and invalid JSON keys "must produce stderr output with exit code `1`".
- **Test:** `tests/test_checkpoint_3.py::test_top_level_json_primitives_are_not_accepted_as_json` is unmarked (CORE) but asserts `assert_error(result, "xml", "parse", "syntax")`. `::test_nested_invalid_json_key_name_returns_error` is marked `functionality` but asserts `assert_error(...)`.
- **Inconsistency:** These are error cases graded as CORE and FUNCTIONALITY instead of ERROR, unlike `test_invalid_json_key_name_returns_error`, which is marked `@pytest.mark.error`.

### checkpoint_4

No inconsistencies found.

### checkpoint_5

#### Compact JSON must still be multi-line
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "With `--compact`, produce zero-indent JSON layout (no leading whitespace)."
- **Test:** `tests/test_checkpoint_5.py::test_json_compact_mode_uses_zero_indent_layout` — asserts `len(lines) >= 3`, `lines[0] == "["`, `lines[-1] == "]"`.
- **Inconsistency:** Single-line output such as `[{"name": "Alice"}]` has no leading whitespace and is the usual meaning of "compact" JSON, yet it fails. The test encodes Python's `json.dumps(indent=0)` reading of "zero-indent", which still emits newlines.

#### CSS `|` must be rejected even though the spec makes rejection conditional
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "In CSS mode, pass `|` through as CSS query text (no XPath union semantics). If the CSS engine rejects the selector, report a CSS selector error on stderr with exit code `1`."
- **Test:** `tests/test_checkpoint_5.py::test_css_pipe_not_treated_as_xpath_union` (`name|city::text`) and `::test_css_pipe_text_all_not_xpath_union` (`--text-all name|city`) — both require `assert_error(result, "css", "selector", "invalid")`.
- **Inconsistency:** In CSS, `name|city` is valid namespace-prefix syntax. Whether it is "rejected" depends on the engine. It might fail at parse time, fail later as an undefined-prefix XPath error, or match nothing and exit 0. The spec makes the error conditional, but the tests require a CSS-selector-worded error unconditionally.

#### Output for a mixed text/element union is unspecified, but the test pins it
- **Severity:** medium
- **Spec:** `checkpoint_5.md` — "If any union sub-path already performs text extraction, text flags are treated as no-op query modifiers." Neither checkpoint 1 nor checkpoint 5 defines the output when results mix text nodes and elements.
- **Test:** `tests/test_checkpoint_5.py::test_redundant_text_extraction_mixed_pipe_paths` — for `//name/text()|//city` it requires `split_output_lines(result.stdout)[0] == "Alice"`. It also compares the output to the baseline after replacing `0x[0-9a-fA-F]+` addresses, which implies the reference prints element reprs.
- **Inconsistency:** An implementation that treats any element in the results as XML-node output (printing only the first element, `<city>NYC</city>`) is consistent with the checkpoint 1 rules but fails the `"Alice"` assertion. The address-normalizing regex shows the expected output depends on an unspecified fallback format.
