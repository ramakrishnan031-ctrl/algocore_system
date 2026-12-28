# A19 STUDY evidence: the inventory of the 448 files and the coverage ledger

**Status:** APPROVED — evidence for the A19 STUDY, approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81). Checked by Claude against its sources in a separate pass (the STUDY, section 1.5, with its limits); no independent helper checked it (D-80, D4); passed, with the STUDY, by ChatGPT's step-5 review (28-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A19 opening commit was verified (D-80). Revision 1, 2026-12-28: corrected after ChatGPT's review: set-aside tests by name only, the filter of D-07 first, the figures made again (FI-S005 to S007). Approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81): status marked APPROVED; content unchanged.
**Purpose:** What the 448 files of A19 are, what a program can say about them without running them, and which of them were read. IDs: FI; S a statement, U an UNKNOWN.
**Source:** the committed files at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, read as text through `git show`. The program is kept beside this file: `A19_INVENTORY_PROGRAM_2026-12-27.txt`. All counts are Claude's own results; nobody has reproduced them.
**Related documents:** `A19_STUDY_2026-12-27.md`; `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md` (all test names); the other evidence files of A19.

## 1. Method and limits

- FI-S001: the program lists the files with `git ls-tree`. Of 414 files it reads the text with `git show` and, for Python files, builds the syntax tree with Python's own `ast` module. Of the other 34, the set-aside files (FI-S005), it takes names only. It imports, installs and runs nothing of the old system. Lines are counted as line ends in the committed file.
- FI-S002: a "test function" is a function `test*` at the top of a file named `test_*.py`, or a method `test*` of a class `Test*` in such a file, as pytest's own defaults collect them (RN-S003). Those defaults also take files named `*_test.py`, and so does the program's rule; no file of that name is among the 448. A "case" is one set of values of a parameter list that stands as a literal in the file.
- FI-S003, what the program cannot see: tests made while running, parameter lists that are calculated (28 lists), modules reached through another module, what a patch does at run time, and what a helper in another file checks. A test counts as "without a check" when neither its body nor a helper of the same file holds an `assert`, a `pytest.raises` or a similar call; it can still fail when the code raises an error.
- FI-S004: that a file names a production module proves nothing about what it checks. Conclusions on assertions stand only in the files on tests that were read.
- FI-S005, tests set aside (D-80, D3): 34 unit test files, 14 of A18 and 20 of the parts of D-77 (section 5). Taken from them: the file name, the number of lines and the names of the tests with their lines, by a search of git for the lines that begin a test. Their text is not loaded and not parsed; imports, patches, mocks, assertions, helpers, parameter lists, skips and marks are neither recorded nor used. Every figure of this file beyond files, lines and test names is therefore a figure of the other 414 files, and says so.
- FI-S006, files that D-07 prohibits: the program takes them out of the list of paths before it loads any file: `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` in every folder, and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt`. Of the 1,438 paths of the baseline three are taken out, by name: `.env.example`, `config/accounts.csv` and that text file. None of them is among the 448 files. The program has one place that loads a text; it refuses the files of D-07, of A18, of D-77 and the 34 set-aside tests.
- FI-S007, what changed on 28-Dec-2026 (Revision 1, after ChatGPT's review): the first version of the program had parsed the 34 set-aside files like the others and had applied the rule of D-07 to production files only, after the test files were loaded. No path of D-07 was among those it loaded (compared by path). It had also looked up names in production files of D-77 (`reports/` and scripts), but in none of A18 and none of `ops_dashboard/`; the present one opens none of them. Its output is discarded and the figures were made again. One thing remains of it: the list of the set-aside files, which was made from the production files that the test files named. It is now a fixed list of file names in the program. Added to it: `test_gemini_data_integrity_check.py`, because D-77 sets a part of the tested program aside. The searches for a name behind TF-029, TF-082, TF-113 and TF-117 were repeated without the set-aside files; the results are the same.

## 2. Totals

| Group | Files | Lines | Test functions | Cases, where countable, without the set-aside files |
|---|---|---|---|---|
| 1 Runner, requirements, shared set-up | 5 | 1,137 | 0 | 0 |
| 2 A19 scripts | 4 | 1,194 | 0 | 0 |
| 3 Crash-test tools | 33 | 6,810 | 24 | 27 |
| 4 Crash-test scenarios | 31 | 1,666 | 0 | 0 |
| 5 Integration tests | 15 | 6,163 | 103 | 105 |
| 6 Unit tests | 354 | 127,909 | 5,752 | 5,333 |
| 7 `tests/core/` | 1 | 238 | 17 | 17 |
| 8 Data files | 5 | 17 | 0 | 0 |
| **All** | 448 | 145,134 | 5,896 | 5,482 |

- FI-S010 FACT: pytest finds 5,896 test functions by name: 5,752 in `tests/unit/`, 103 in `tests/integration/`, 24 in `tests/crash_test/` and 17 in `tests/core/`. `ops_dashboard/tests/` (49 files, 20,153 lines) is excluded from A19 and is not in any figure.
- FI-S011 FACT, without the set-aside files: no test function has the same name twice in one file, none is empty, none is asynchronous, and none is marked as expected to fail. No import and no patch names a production module or a member that does not exist, as far as names stand in the text (the files of A18, of D-77 and of D-07 were not opened for this; there only the existence of the file was checked).
- FI-S012 FACT, skipped tests, without the set-aside files: one file as a whole when no `bash` is there (`test_fix065_market_hours_guard.py`, 10 tests); three tests by a mark (`test_config_snapshotter.py` 164 without the folder `config/`; `test_zerodha_login.py` 163 and 199 on Windows); seven calls of `pytest.skip` in three files, for the operating system or a missing live database (`test_ct_harness_safety.py` 122, 127, 142, 149, 239; `test_backup_retention.py` 128; `test_output_retention.py` 182).
- FI-S013 FACT, tests without a check, without the set-aside files: 111 have none in their own body; for 39 of them a helper of the same file checks; 72 have none at all. Most of the 72 are named as "does not raise" or "is a no-op", so they fail only on an error. One test holds nothing but `assert True` (`test_phase18_batch1.py` 22). 17 tests use `assert False` as a forced failure after a call that should raise.
- FI-S014 FACT, means used (how often, in how many files; the suite without the crash scenarios and the set-aside files): the real data store 400 in 114; a database opened directly 33 in 15; `patch` 428 in 46; `Mock` or `MagicMock` objects 1,409 in 102; of these with a `spec`, so that only real names are accepted 153 in 15; `monkeypatch.setattr` 229 in 48; hand-made stand-in classes 181 in 86; `SimpleNamespace` objects 241 in 61; checks on the text of a source file 51 in 26; another process started 36 in 20; threads 48 in 32; a real wait (`sleep`) 111 in 36; the real clock read 403 in 114. The figures count uses, not tests, where a file uses a means several times.
- FI-S015 FACT, without the set-aside files: three pairs of tests have the same body: `test_fix134_ws_reconnect.py` 34 and 150; `test_healthcheck_server.py` 113 and 240; `test_quality_scorer.py` 179 and 316.
- FI-S016 FACT, not collected by pytest: `test_double_release` inside a function (`tests/crash_test/test_fund_manager_edges.py` 103), and the five `test_*.py` files of the crash-test folder that hold only a `main()` (CR-S020).
- FI-S017 FACT, hand-run lists, without the set-aside files: some unit test files end with a list of tests for a run by hand. In seven files the lists name 13 tests that do not exist (`test_events.py`, `test_fix128_circuit_breaker.py`, `test_fix132_healthcheck.py`, `test_fix133_dynamic_sizing.py`, `test_order_placer.py`, `test_order_reconciler.py`, `test_webhook_receiver.py`). pytest does not use these lists.
- FI-S018 FACT: of the 197 production Python files outside A18, D-77 and `ops_dashboard/`, 24 are named in an import, a patch or a path in the code by no test file of A19, the set-aside files not counted; apart from package markers: `core/evidence_contract.py`, `ops/control_tower/cli.py`, `ops/control_tower/runner.py`, `ops/control_tower/status.py`, `scripts/approve_ssh_keys.py`, `scripts/backup_evidence.py`, `scripts/backup_restore_drill.py`, `scripts/cron_watchdog.py`, `scripts/disk_monitor.py`, `scripts/find_symbol_aliases.py`, `scripts/request_copy.py`, `scripts/sr_corp_action_spotcheck.py`, `sr_detector/detector.py`. Whether a set-aside test names one of them was not looked at. This is no list of untested files: a file can be reached through its package or through another file (two tests get `sr_detector/detector.py` through `sr_detector`), two of the names occur in other words (`cron_watchdog` in a list of `tests/conftest.py`, `request_copy.py` in the head of `test_copy_gate.py`), and being named is no proof of being tested.
- FI-S019 FACT: 34 unit test files with 601 test functions and 11,122 lines are set aside: 14 of A18 (226 test functions) and 20 of D-77 (375) (section 5).
- FI-U001 UNKNOWN / NOT ESTABLISHED: how much of the production code the tests run (no measurement of coverage is in the baseline), and how many of the tests passed at the baseline.

## 3. Which files were read

| Group | Full | In part | Places | Listed | Names only |
|---|---|---|---|---|---|
| 1 Runner, requirements, shared set-up | 5 | 0 | 0 | 0 | 0 |
| 2 A19 scripts | 4 | 0 | 0 | 0 | 0 |
| 3 Crash-test tools | 33 | 0 | 0 | 0 | 0 |
| 4 Crash-test scenarios | 31 | 0 | 0 | 0 | 0 |
| 5 Integration tests | 15 | 0 | 0 | 0 | 0 |
| 6 Unit tests | 65 | 30 | 24 | 201 | 34 |
| 7 `tests/core/` | 0 | 0 | 0 | 1 | 0 |
| 8 Data files | 5 | 0 | 0 | 0 | 0 |
| **All** | 158 | 30 | 24 | 202 | 34 |

- FI-S020: "full" = the whole file; "n of m" = that many test functions with their helpers; "places" = single places read for an inherited item (`A19_INHERITED_ITEMS_2026-12-27.md`), or for the tests that were known to fail (RN-S009), added after the manifest for these reasons; "listed" = by program only; "names only" = set aside, FI-S005.
- FI-S021: nothing said about read tests holds for the listed ones. In six files read in part single places were read besides, for the same reasons: `test_main.py`, `test_startup_checks.py`, `test_eod_squareoff.py`, `test_migrations.py`, `test_signal_processor.py`, `test_order_placer.py`.
- FI-S022: `test_fix133_trade_journal.py` and `test_gemini_premarket_brief.py` are set aside and count as names only; they had been read by mistake (UT-S020). Nothing of their contents is used, here or in another file.

## 4. The ledger

"Checks 0" = tests without a check of their own or of a helper in the file. A dash: not taken, because the file is set aside. The production modules that a file names stand in `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md`.

### Group 1: Runner, requirements, shared set-up (5 files)

| File | Lines | Read |
|---|---|---|
| `requirements-dev.txt` | 27 | full |
| `run_tests.py` | 21 | full |
| `tests/conftest.py` | 487 | full |
| `tests/integration/conftest.py` | 414 | full |
| `tests/integration/sim_kite.py` | 188 | full |

### Group 2: A19 scripts (4 files)

| File | Lines | Read |
|---|---|---|
| `scripts/load_test_signals.py` | 332 | full |
| `scripts/replay_signals.py` | 243 | full |
| `scripts/t2_cnc_gtt_realtest.py` | 606 | full |
| `scripts/test_webhook.py` | 13 | full |

### Group 3: Crash-test tools (33 files)

Folder: `tests/crash_test/`

| File | Lines | Tests | Cases | Checks 0 | Read |
|---|---|---|---|---|---|
| `__init__.py` | 1 | 0 | 0 | 0 | full |
| `cleanup.py` | 287 | 0 | 0 | 0 | full |
| `crash_test_reporter.py` | 251 | 0 | 0 | 0 | full |
| `ct140_eod_failure.py` | 120 | 0 | 0 | 0 | full |
| `ct143_afternoon_inject.py` | 59 | 0 | 0 | 0 | full |
| `ct143_verify.py` | 127 | 0 | 0 | 0 | full |
| `ct145_rapid_crash.py` | 110 | 0 | 0 | 0 | full |
| `ct156_158_forensics.sh` | 35 | 0 | 0 | 0 | full |
| `ct_day2_isolated.py` | 274 | 0 | 0 | 0 | full |
| `ct_day3_isolated.py` | 412 | 0 | 0 | 0 | full |
| `ct_day3_isolated_batch2.py` | 343 | 0 | 0 | 0 | full |
| `ct_utils.py` | 386 | 0 | 0 | 0 | full |
| `exactly_once_verifier.py` | 206 | 0 | 0 | 0 | full |
| `forensic_reconstructor.py` | 298 | 0 | 0 | 0 | full |
| `idempotency_tester.py` | 194 | 0 | 0 | 0 | full |
| `invariant_checker.py` | 429 | 0 | 0 | 0 | full |
| `network_controller.py` | 257 | 0 | 0 | 0 | full |
| `resource_monitor.py` | 399 | 0 | 0 | 0 | full |
| `revert_temp_configs.sh` | 32 | 0 | 0 | 0 | full |
| `scenario_runner.py` | 409 | 0 | 0 | 0 | full |
| `signal_injector.py` | 247 | 0 | 0 | 0 | full |
| `state_inspector.py` | 245 | 0 | 0 | 0 | full |
| `state_machine_validator.py` | 276 | 0 | 0 | 0 | full |
| `test_capital_invariant_violation.py` | 98 | 0 | 0 | 0 | full |
| `test_ct_guard_invariant.py` | 197 | 5 | 5 | 0 | full |
| `test_ct_harness_safety.py` | 273 | 16 | 16 | 0 | full |
| `test_double_release.py` | 100 | 0 | 0 | 0 | full |
| `test_fund_manager_edges.py` | 134 | 0 | 0 | 0 | full |
| `test_kill_switch_edges.py` | 113 | 0 | 0 | 0 | full |
| `test_position_sizer_edges.py` | 113 | 0 | 0 | 0 | full |
| `test_ramcoind_oversell_prevented.py` | 175 | 3 | 6 | 0 | full |
| `vm_investigate.py` | 144 | 0 | 0 | 0 | full |
| `vm_investigate2.py` | 66 | 0 | 0 | 0 | full |

### Group 4: Crash-test scenarios (31 files)

Folder: `tests/crash_test/scenarios/`

| File | Lines | Read |
|---|---|---|
| `ct001.yaml` | 46 | full |
| `ct002.yaml` | 76 | full |
| `ct003.yaml` | 46 | full |
| `ct004.yaml` | 48 | full |
| `ct005.yaml` | 44 | full |
| `ct006.yaml` | 72 | full |
| `ct007.yaml` | 50 | full |
| `ct019.yaml` | 57 | full |
| `ct020.yaml` | 48 | full |
| `ct021.yaml` | 53 | full |
| `ct022.yaml` | 48 | full |
| `ct035.yaml` | 65 | full |
| `ct036.yaml` | 53 | full |
| `ct047.yaml` | 52 | full |
| `ct048.yaml` | 48 | full |
| `ct093.yaml` | 56 | full |
| `ct096.yaml` | 60 | full |
| `ct100.yaml` | 56 | full |
| `ct103.yaml` | 54 | full |
| `ct105.yaml` | 53 | full |
| `ct114.yaml` | 58 | full |
| `ct116.yaml` | 57 | full |
| `ct117.yaml` | 58 | full |
| `ct118.yaml` | 59 | full |
| `ct120.yaml` | 50 | full |
| `ct126.yaml` | 51 | full |
| `ct127.yaml` | 49 | full |
| `ct130.yaml` | 48 | full |
| `ct132.yaml` | 53 | full |
| `ct133.yaml` | 58 | full |
| `ct135.yaml` | 40 | full |

### Group 5: Integration tests (15 files)

Folder: `tests/integration/`

| File | Lines | Tests | Cases | Checks 0 | Read |
|---|---|---|---|---|---|
| `__init__.py` | 1 | 0 | 0 | 0 | full |
| `test_alerts_pipeline.py` | 211 | 4 | 4 | 0 | full |
| `test_emergency_exit_chain.py` | 224 | 1 | 1 | 0 | full |
| `test_end_to_end_smoke.py` | 799 | 11 | 11 | 0 | full |
| `test_fix190_incident_replay.py` | 104 | 3 | 3 | 0 | full |
| `test_full_signal_flow.py` | 633 | 7 | 7 | 0 | full |
| `test_hard_kill_flatten_chain.py` | 166 | 1 | 1 | 0 | full |
| `test_hardening_scenarios.py` | 328 | 5 | 5 | 0 | full |
| `test_q9_capital_invariant_wired.py` | 419 | 6 | 6 | 0 | full |
| `test_q9_consecutive_losses_wired.py` | 411 | 13 | 13 | 0 | full |
| `test_q9_daily_loss_limit_wired.py` | 375 | 1 | 1 | 0 | full |
| `test_q9_killswitch_lastmile_wired.py` | 226 | 3 | 3 | 0 | full |
| `test_q9_live_seed_mc1_wired.py` | 615 | 14 | 14 | 0 | full |
| `test_q9_post_restart_capital_wired.py` | 700 | 13 | 13 | 0 | full |
| `test_q9_sizing_floors_caps_wired.py` | 951 | 21 | 23 | 0 | full |

### Group 6: Unit tests (354 files)

Folder: `tests/unit/`

| File | Lines | Tests | Cases | Checks 0 | Read |
|---|---|---|---|---|---|
| `test_a1e1_orphan_recovery.py` | 131 | 12 | 12 | 0 | full |
| `test_a1e1_recovery_matrix.py` | 596 | 21 | 21 | 0 | 16 of 21 |
| `test_a3_entry_kill_recheck.py` | 228 | 4 | 5 | 0 | listed |
| `test_account_registry.py` | 449 | 28 | 28 | 0 | 9 of 28 |
| `test_agy_runner.py` | 157 | 17 | – | – | names only |
| `test_alert_delivery_contract.py` | 249 | 12 | 14 | 0 | full |
| `test_alert_delivery_phase1.py` | 205 | 9 | 11 | 0 | listed |
| `test_alert_delivery_phase2.py` | 221 | 11 | 11 | 0 | listed |
| `test_alert_direction_eod_29jun.py` | 161 | 9 | 9 | 0 | places |
| `test_alert_send_audit_trail.py` | 150 | 7 | 7 | 0 | listed |
| `test_alert_watcher.py` | 883 | 40 | 40 | 2 | listed |
| `test_auth_recovery.py` | 34 | 3 | 10 | 0 | full |
| `test_b1_consumer_health_unblocked.py` | 183 | 6 | 6 | 0 | listed |
| `test_b1_reconciler_mtm.py` | 148 | 6 | 6 | 0 | full |
| `test_backfill_closure_source_w8.py` | 247 | 13 | 13 | 0 | listed |
| `test_backup_retention.py` | 245 | 15 | 15 | 0 | full |
| `test_c2_webhook_lockdown.py` | 91 | 8 | 8 | 0 | listed |
| `test_c6_auth_collapse.py` | 612 | 29 | 29 | 0 | listed |
| `test_candle_math.py` | 506 | 46 | 46 | 0 | listed |
| `test_candle_store.py` | 627 | 30 | 30 | 0 | listed |
| `test_capture_metrics_baseline.py` | 365 | 27 | 27 | 0 | listed |
| `test_check1_acceptance_rows.py` | 280 | 10 | 16 | 0 | listed |
| `test_check1_classified_close.py` | 259 | 10 | 10 | 0 | listed |
| `test_check1_deferral.py` | 309 | 9 | 9 | 0 | listed |
| `test_check_cron_drift_content.py` | 151 | 6 | 6 | 0 | listed |
| `test_check_vm_state_reset_removed.py` | 134 | 5 | 5 | 0 | full |
| `test_clear_kill_switch.py` | 68 | 6 | 6 | 0 | listed |
| `test_clock_skew_probe.py` | 310 | 11 | 11 | 1 | listed |
| `test_closure_classifier.py` | 192 | 18 | 19 | 0 | listed |
| `test_closure_source_contract.py` | 173 | 12 | 12+ | 0 | places |
| `test_cnc_gtt_adoption_fix183.py` | 290 | 12 | 12 | 0 | full |
| `test_cnc_gtt_monitor.py` | 305 | 13 | 13 | 0 | full |
| `test_cnc_gtt_slice25_p1.py` | 207 | 9 | 9 | 0 | listed |
| `test_cnc_gtt_slice25_p2.py` | 157 | 5 | 5 | 0 | listed |
| `test_cnc_gtt_step4_wiring.py` | 112 | 4 | 4 | 0 | listed |
| `test_config_auditor.py` | 629 | 57 | 57 | 0 | 13 of 57 |
| `test_config_loader.py` | 1419 | 47 | 47 | 0 | listed |
| `test_config_snapshotter.py` | 258 | 14 | 14 | 0 | full |
| `test_control_tower_phase1a.py` | 207 | 9 | 9 | 0 | listed |
| `test_control_tower_phase1b.py` | 216 | 10 | 10 | 0 | listed |
| `test_control_tower_phase1c.py` | 147 | 7 | 7 | 0 | listed |
| `test_control_tower_phase1d.py` | 174 | 8 | – | – | names only |
| `test_copy_gate.py` | 212 | 17 | 26 | 0 | listed |
| `test_cost_calculator.py` | 503 | 23 | 23 | 0 | places |
| `test_critical.py` | 424 | 31 | 31 | 0 | listed |
| `test_cron_alerts.py` | 158 | 17 | 17 | 1 | listed |
| `test_cron_heartbeat_contract.py` | 99 | 2 | 2 | 0 | listed |
| `test_cron_officer.py` | 234 | 16 | – | – | names only |
| `test_cron_officer_phase3.py` | 174 | 12 | 12 | 0 | listed |
| `test_cron_officer_preflight_banner.py` | 71 | 8 | 8 | 0 | listed |
| `test_cron_officer_revision.py` | 347 | 25 | 25 | 0 | listed |
| `test_cron_officer_security.py` | 35 | 3 | 3 | 0 | listed |
| `test_cron_registry.py` | 298 | 25 | 25 | 0 | places |
| `test_daily_report.py` | 1650 | 66 | – | – | names only |
| `test_daily_stats.py` | 62 | 5 | 5 | 0 | listed |
| `test_daily_symbol_stats.py` | 63 | 4 | 4 | 0 | listed |
| `test_daily_trade_review.py` | 1249 | 53 | – | – | names only |
| `test_db_retention.py` | 155 | 8 | 8 | 0 | full |
| `test_delivery_config_independence.py` | 570 | 21 | 33+ | 1 | listed |
| `test_delivery_config_inventory.py` | 247 | 6 | 8 | 0 | listed |
| `test_deploy_assert.py` | 31 | 3 | 3 | 0 | listed |
| `test_diary4_tier_multiplier.py` | 259 | 19 | 21 | 0 | listed |
| `test_drift_handler.py` | 477 | 14 | 14 | 0 | listed |
| `test_e1_report_config_dir.py` | 111 | 5 | – | – | names only |
| `test_e2_breakeven_sl_column.py` | 119 | 7 | 9 | 0 | listed |
| `test_e2_capital_tightening.py` | 434 | 10 | 10 | 0 | listed |
| `test_e3_hygiene.py` | 801 | 9 | 9 | 0 | listed |
| `test_e4_event_loop_safety.py` | 736 | 16 | 16 | 0 | listed |
| `test_e4_w10_pnl_contract.py` | 598 | 20 | 20 | 0 | 10 of 20 |
| `test_e5_cleanup.py` | 253 | 5 | 5 | 0 | listed |
| `test_effect_telemetry.py` | 224 | 12 | 12 | 0 | listed |
| `test_emergency_exit_tag_fix.py` | 124 | 6 | 6 | 0 | full |
| `test_entry_gate.py` | 1331 | 55 | 55 | 0 | 13 of 55 |
| `test_entry_throttle.py` | 167 | 13 | 13 | 0 | places |
| `test_eod_broker_reconcile.py` | 181 | 17 | 17 | 0 | listed |
| `test_eod_lifecycle_pipeline_aware.py` | 571 | 23 | – | – | names only |
| `test_eod_squareoff.py` | 2157 | 68 | 68 | 1 | 39 of 68 |
| `test_eod_verify_honest.py` | 142 | 6 | 6 | 0 | listed |
| `test_events.py` | 574 | 28 | 28 | 3 | listed |
| `test_evidence_contract.py` | 1632 | 84 | – | – | names only |
| `test_exceptions.py` | 366 | 18 | 18 | 0 | listed |
| `test_exit_alert_sign.py` | 67 | 7 | 7 | 0 | listed |
| `test_f1_disk_config_floor.py` | 25 | 1 | 1 | 0 | listed |
| `test_f2_functional_status.py` | 74 | 4 | 4 | 0 | listed |
| `test_f3_cron_drift_markers.py` | 64 | 2 | 2 | 0 | listed |
| `test_f4_hygiene.py` | 17 | 1 | 1 | 0 | listed |
| `test_f6_leg_held_qty_predicate.py` | 146 | 8 | 8 | 0 | full |
| `test_fetch_daily_candles_indices.py` | 149 | 7 | 7 | 0 | listed |
| `test_fix062_token_invalidation.py` | 242 | 7 | 7 | 0 | full |
| `test_fix063_two_pass_eod.py` | 254 | 3 | 3 | 0 | full |
| `test_fix064_flag_based_reconnect.py` | 416 | 9 | 9 | 0 | listed |
| `test_fix065_market_hours_guard.py` | 135 | 10 | 21 | 0 | full (added) |
| `test_fix066_entry_offset_margin.py` | 284 | 5 | 5 | 0 | listed |
| `test_fix067_ms1_fresh_anchor.py` | 249 | 7 | 7 | 0 | full |
| `test_fix068_timeout_recovery.py` | 214 | 7 | 7 | 0 | full |
| `test_fix073_eod_entry_cutoff.py` | 371 | 5 | 5 | 0 | full |
| `test_fix074_numeric_cast.py` | 345 | 9 | 9 | 0 | listed |
| `test_fix075_price_drift.py` | 511 | 6 | 6 | 0 | listed |
| `test_fix128_circuit_breaker.py` | 385 | 12 | 12 | 1 | full |
| `test_fix128_daily_loss_sequence.py` | 223 | 8 | 8 | 0 | listed |
| `test_fix128_pnl_reconciliation.py` | 340 | 13 | 13 | 0 | listed |
| `test_fix128_token_monitor.py` | 236 | 12 | 12 | 0 | full |
| `test_fix129_cold_start_safety.py` | 160 | 8 | 8 | 0 | full |
| `test_fix129_graceful_shutdown.py` | 178 | 6 | 6 | 0 | full |
| `test_fix129_ntp_check.py` | 228 | 9 | 9 | 0 | listed |
| `test_fix129_order_state_validation.py` | 164 | 5 | 5 | 1 | listed |
| `test_fix129_rejection_handling.py` | 309 | 5 | 5 | 0 | full |
| `test_fix130_eod_pre_alert.py` | 170 | 5 | 5 | 1 | listed |
| `test_fix130_latency_tracking.py` | 222 | 4 | 4 | 0 | listed |
| `test_fix130_partial_fill.py` | 196 | 5 | 5 | 0 | full |
| `test_fix130_sl_gap_buffer.py` | 194 | 6 | 6 | 0 | listed |
| `test_fix130_strategy_governor.py` | 274 | 9 | 9 | 0 | full |
| `test_fix131_broker_costs.py` | 155 | 7 | 7 | 0 | listed |
| `test_fix131_config_drift.py` | 129 | 4 | 4 | 0 | full |
| `test_fix131_telegram_rate_limit.py` | 215 | 10 | 10 | 0 | listed |
| `test_fix131_wal_checkpoint.py` | 95 | 5 | 5 | 0 | listed |
| `test_fix132_breakeven_manager.py` | 311 | 10 | 10 | 0 | listed |
| `test_fix132_email_fallback.py` | 247 | 7 | 7 | 0 | listed |
| `test_fix132_healthcheck.py` | 217 | 9 | 9 | 0 | listed |
| `test_fix133_angelone_stub.py` | 90 | 7 | 7 | 0 | listed |
| `test_fix133_dynamic_sizing.py` | 129 | 5 | 5 | 0 | places |
| `test_fix133_entry_windows.py` | 69 | 2 | 2 | 0 | listed |
| `test_fix133_metrics.py` | 156 | 4 | 4 | 0 | listed |
| `test_fix133_multi_account.py` | 100 | 3 | 3 | 0 | listed |
| `test_fix133_replay_signals.py` | 207 | 5 | 5 | 0 | listed |
| `test_fix133_trade_journal.py` | 153 | 5 | – | – | names only |
| `test_fix134_backpressure.py` | 402 | 22 | 22 | 0 | listed |
| `test_fix134_instrument_validation.py` | 157 | 16 | 16 | 2 | listed |
| `test_fix134_liquidity_check.py` | 244 | 24 | 24 | 0 | full |
| `test_fix134_reconcile_positions.py` | 326 | 25 | 25 | 0 | listed |
| `test_fix134_sl_breach.py` | 296 | 25 | 25 | 0 | listed |
| `test_fix134_strategy_metrics.py` | 270 | 17 | 17 | 0 | places |
| `test_fix134_ws_reconnect.py` | 156 | 14 | 14 | 0 | listed |
| `test_fix135_auto_token.py` | 277 | 20 | 20 | 0 | places |
| `test_fix135_eod_cleanup.py` | 346 | 14 | 14 | 0 | full |
| `test_fix135_fno_ban.py` | 394 | 32 | 32 | 0 | places |
| `test_fix135_shadow_engine.py` | 279 | 17 | 17 | 1 | listed |
| `test_fix135_strategy_config_validation.py` | 82 | 6 | 6 | 0 | full |
| `test_fix135_strategy_position_cap.py` | 150 | 11 | 11 | 0 | listed |
| `test_fix135_tick_volume.py` | 125 | 10 | 10 | 0 | listed |
| `test_fix136_batch9.py` | 468 | 39 | – | – | names only |
| `test_fix137_batch10.py` | 205 | 12 | – | – | names only |
| `test_fix140_price_movement_cancel.py` | 366 | 22 | 22 | 0 | listed |
| `test_fix142_final_cleanup.py` | 336 | 21 | – | – | names only |
| `test_fix148_broker_gaps.py` | 771 | 18 | 18 | 0 | listed |
| `test_fix164_market_open_margin_sync.py` | 285 | 8 | 8 | 0 | listed |
| `test_fix180.py` | 209 | 17 | 17 | 1 | listed |
| `test_fix181.py` | 593 | 44 | 44 | 0 | places |
| `test_fix190_exit_safety.py` | 157 | 10 | 10 | 0 | full |
| `test_fix1_carried_position_rehydrate.py` | 530 | 10 | 14 | 0 | full |
| `test_forward_shadow.py` | 80 | 5 | – | – | names only |
| `test_forward_shadow_empty_day.py` | 153 | 4 | – | – | names only |
| `test_fund_manager.py` | 2512 | 85 | 85 | 1 | 27 of 85 |
| `test_gate8_sector_toctou.py` | 139 | 3 | 3 | 0 | full |
| `test_gemini_data_integrity_check.py` | 383 | 28 | – | – | names only |
| `test_gemini_log_review_hardening.py` | 109 | 6 | – | – | names only |
| `test_gemini_premarket_brief.py` | 297 | 25 | – | – | names only |
| `test_gemini_trade_coach.py` | 211 | 18 | – | – | names only |
| `test_gemini_weekly_patterns.py` | 162 | 17 | – | – | names only |
| `test_generate_crontab.py` | 158 | 5 | 5 | 0 | listed |
| `test_generate_screened_csv_readonly.py` | 116 | 3 | – | – | names only |
| `test_gui_secret_key.py` | 100 | 6 | – | – | names only |
| `test_h11_invalidate_token_path.py` | 169 | 3 | 3 | 0 | full |
| `test_h12_paper_positions_signed.py` | 224 | 5 | 5 | 0 | listed |
| `test_h13_token_monitor_relatch.py` | 166 | 4 | 4 | 0 | full |
| `test_h1_cancel_resting_exits.py` | 120 | 2 | 2 | 0 | full |
| `test_h2_exiting_close_release.py` | 168 | 2 | 2 | 0 | full |
| `test_h3_exit_retry_guard.py` | 195 | 4 | 4 | 0 | full |
| `test_h4_killswitch_retry_rederive.py` | 141 | 3 | 3 | 0 | full |
| `test_h5_killswitch_sweep_product.py` | 112 | 4 | 4 | 0 | full |
| `test_h7_strategy_cap_toctou.py` | 247 | 7 | 7 | 2 | full |
| `test_h8_shadow_tracker_strategy_column.py` | 122 | 2 | 2 | 0 | listed |
| `test_h9_candle_offbyone_landmine.py` | 164 | 6 | 6 | 0 | listed |
| `test_hard_gate.py` | 221 | 18 | 18 | 0 | 10 of 18 |
| `test_healthcheck_server.py` | 255 | 23 | 23 | 0 | listed |
| `test_holiday_calendar_reminder.py` | 408 | 22 | 22 | 0 | listed |
| `test_holiday_guard.py` | 155 | 10 | 10 | 0 | listed |
| `test_ids.py` | 407 | 39 | 39 | 0 | listed |
| `test_instance_lock.py` | 378 | 20 | 20 | 2 | 10 of 20 |
| `test_instrument_cache.py` | 436 | 28 | 28 | 0 | listed |
| `test_instrument_cache_integration.py` | 393 | 14 | 14 | 0 | listed |
| `test_integration_screened_csv_15jul.py` | 108 | 1 | – | – | names only |
| `test_interactive_startup.py` | 317 | 19 | 19 | 2 | full |
| `test_invariant.py` | 729 | 34 | 34 | 12 | listed |
| `test_kill_alerts_delivery_carveout.py` | 252 | 11 | 12 | 0 | listed |
| `test_kill_persist_timing.py` | 226 | 5 | 6 | 0 | listed |
| `test_kill_switch.py` | 1311 | 48 | 48 | 0 | 35 of 48 |
| `test_kill_switch_product_filter.py` | 209 | 9 | 9 | 0 | full |
| `test_ledger2d_co_bracket.py` | 402 | 14 | 14 | 0 | listed |
| `test_live_feed.py` | 969 | 40 | 40 | 0 | listed |
| `test_liveness_probe.py` | 299 | 17 | 21 | 0 | full |
| `test_load_test_signals.py` | 172 | 20 | 20 | 0 | listed |
| `test_logger.py` | 968 | 39 | 39 | 0 | listed |
| `test_ma2_alert_send_deadline.py` | 426 | 18 | 18 | 0 | listed |
| `test_main.py` | 1293 | 81 | 81 | 3 | 22 of 81 |
| `test_market_regime.py` | 268 | 13 | – | – | names only |
| `test_market_windows.py` | 475 | 36 | 36 | 0 | listed |
| `test_mc1_live_seed_rehydrate.py` | 452 | 11 | 11 | 0 | listed |
| `test_mc3_per_bucket_invariant.py` | 250 | 5 | 5 | 0 | listed |
| `test_mc5_commit_adopted_cas.py` | 261 | 5 | 5 | 0 | listed |
| `test_mc6_zero_multiplier_skip.py` | 152 | 7 | 7 | 0 | places |
| `test_mc7_release_committed_margin.py` | 266 | 6 | 6 | 0 | listed |
| `test_mc8_async_hardkill.py` | 801 | 27 | 27 | 1 | 15 of 27 |
| `test_migration_guard.py` | 115 | 6 | 6 | 0 | full |
| `test_migrations.py` | 534 | 15 | 36 | 1 | 5 of 15 |
| `test_mis_autosquareoff.py` | 849 | 48 | 62 | 0 | 23 of 48 |
| `test_mis_blocklist.py` | 270 | 24 | 25 | 0 | full |
| `test_mis_market_protection.py` | 617 | 27 | 40 | 0 | 13 of 27 |
| `test_mis_squareoff_notifier.py` | 501 | 23 | 26 | 0 | 9 of 23 |
| `test_mis_squareoff_restore_and_settle.py` | 585 | 29 | 33 | 0 | full |
| `test_mo1_flatten_quote_key.py` | 94 | 2 | 2 | 0 | full |
| `test_mo2_check4_partial_capital.py` | 322 | 7 | 7 | 0 | listed |
| `test_monitoring_canary.py` | 171 | 18 | 18 | 0 | listed |
| `test_ms3_step_timeout_bounds_caller.py` | 185 | 8 | 8 | 1 | full |
| `test_n907_forward_shadow_encoding.py` | 145 | 8 | – | – | names only |
| `test_ni11_c2_has_a_delivery_arm.py` | 94 | 4 | 4 | 0 | listed |
| `test_ni14_status_follows_severity.py` | 201 | 17 | 17 | 0 | listed |
| `test_ni15_baseline_survives_none.py` | 151 | 6 | 6 | 0 | listed |
| `test_ni17_qty_cap_guards_the_output.py` | 100 | 4 | 4 | 0 | listed |
| `test_ni18_constraint_reports_multiplier.py` | 105 | 4 | 6 | 0 | places |
| `test_ni19_segment_split_is_partial_by_design.py` | 84 | 4 | 4 | 0 | listed |
| `test_ni3_delivery_count_caps_are_live.py` | 119 | 4 | 4+ | 0 | listed |
| `test_ni4_delivery_count_caps_required.py` | 129 | 7 | 7+ | 1 | listed |
| `test_ni5_position_sizer_policy_required.py` | 172 | 6 | 6+ | 0 | listed |
| `test_ni6_config_hash_change_is_expected.py` | 93 | 3 | 3 | 0 | listed |
| `test_ni9_delivery_count_caps_required.py` | 90 | 4 | 4 | 0 | listed |
| `test_no_outbound_network_from_tests.py` | 122 | 6 | 6 | 0 | full |
| `test_no_real_data_store_from_tests.py` | 92 | 9 | 9 | 2 | full |
| `test_nocil_clamp_fix.py` | 296 | 11 | 14 | 0 | full |
| `test_nocil_prefill.py` | 89 | 8 | 8 | 0 | listed |
| `test_one_trade_per_symbol_direction.py` | 241 | 19 | 23 | 1 | full |
| `test_order_manager.py` | 359 | 10 | 10 | 0 | full |
| `test_order_monitor.py` | 1578 | 49 | 49 | 1 | 17 of 49 |
| `test_order_placer.py` | 5139 | 126 | 126 | 0 | 47 of 126 |
| `test_order_placer_fix061.py` | 436 | 9 | 9 | 0 | listed |
| `test_order_placer_sector.py` | 82 | 6 | 6 | 0 | listed |
| `test_order_reconciler.py` | 3702 | 97 | 97 | 0 | 36 of 97 |
| `test_order_state_machine.py` | 443 | 22 | 22 | 0 | listed |
| `test_output_retention.py` | 219 | 13 | 13 | 0 | listed |
| `test_p0_live_day1_fixes.py` | 527 | 25 | 25 | 0 | listed |
| `test_p1_killswitch_cancel_resting.py` | 91 | 2 | 2 | 0 | full |
| `test_paper_carry_blind_spot.py` | 220 | 9 | 9 | 0 | listed |
| `test_paper_gtt_triggers.py` | 222 | 17 | 17 | 1 | listed |
| `test_paper_product_fidelity.py` | 311 | 9 | 11 | 0 | listed |
| `test_pb01_registration.py` | 100 | 6 | 6 | 0 | listed |
| `test_phase17_batch2.py` | 80 | 2 | 2 | 0 | places |
| `test_phase17_batch3.py` | 125 | 4 | 4 | 2 | listed |
| `test_phase18_batch1.py` | 237 | 13 | 13 | 0 | places |
| `test_phase18_batch2.py` | 380 | 9 | 9 | 0 | listed |
| `test_phase19_batch1.py` | 223 | 6 | 6 | 0 | listed |
| `test_phase19_batch2.py` | 201 | 5 | 5 | 0 | listed |
| `test_phase19_batch3.py` | 247 | 7 | 7 | 0 | places |
| `test_phase21_batch1.py` | 155 | 3 | 3 | 0 | listed |
| `test_phase3_delivery_caps_conditional_capital.py` | 241 | 11 | 17 | 0 | full |
| `test_phase4_trade_type_gate.py` | 145 | 9 | 9 | 1 | listed |
| `test_portfolio_allocator.py` | 292 | 19 | – | – | names only |
| `test_position_sizer.py` | 1170 | 47 | 47 | 0 | places |
| `test_position_sizer_delivery_contract.py` | 114 | 5 | 5 | 0 | listed |
| `test_preflight.py` | 441 | 36 | 36 | 0 | listed |
| `test_preflight_broker.py` | 234 | 19 | 19 | 0 | listed |
| `test_preflight_config_rest.py` | 51 | 7 | 7 | 0 | listed |
| `test_preflight_deliver.py` | 72 | 6 | 6 | 0 | listed |
| `test_preflight_engine.py` | 298 | 17 | 17 | 0 | listed |
| `test_preflight_groups.py` | 122 | 11 | 11 | 0 | listed |
| `test_preflight_parity.py` | 116 | 9 | 9 | 0 | listed |
| `test_preflight_render.py` | 126 | 14 | 14 | 0 | listed |
| `test_preflight_scanner.py` | 408 | 21 | 21 | 0 | places |
| `test_preflight_signals.py` | 78 | 5 | 5 | 0 | listed |
| `test_preflight_startup_hook.py` | 63 | 6 | 6 | 0 | listed |
| `test_preflight_state_security.py` | 143 | 11 | 11 | 0 | listed |
| `test_price_math.py` | 287 | 21 | 21 | 0 | 8 of 21 |
| `test_product_resolver.py` | 270 | 13 | 13 | 0 | listed |
| `test_quality_scorer.py` | 332 | 21 | 21 | 0 | places |
| `test_ramcoind_dup_exit_fix.py` | 542 | 24 | 24 | 0 | full |
| `test_rate_limiter.py` | 498 | 21 | 21 | 1 | listed |
| `test_real_artifact_dir_guard.py` | 129 | 11 | 11 | 0 | full |
| `test_reconciler_co_refusal.py` | 233 | 12 | – | – | names only |
| `test_reconciler_product_filter.py` | 257 | 13 | 16+ | 0 | full |
| `test_reconstruct_excursions.py` | 321 | 15 | 15 | 0 | listed |
| `test_refresh_instruments.py` | 255 | 17 | 17 | 0 | listed |
| `test_refresh_instruments_assert.py` | 49 | 5 | 5 | 0 | listed |
| `test_registry_seed_state_split.py` | 274 | 11 | 11 | 0 | listed |
| `test_revert_temp_config.py` | 159 | 12 | 12 | 0 | listed |
| `test_risk_engine.py` | 1516 | 49 | 49 | 0 | 23 of 49 |
| `test_s1_market_day_guard.py` | 192 | 10 | 10 | 0 | places |
| `test_s4_webhook_degrade.py` | 115 | 4 | 4 | 0 | listed |
| `test_s5_benign_functional.py` | 97 | 7 | 12 | 0 | listed |
| `test_scheduled_kill_severity.py` | 202 | 8 | 8+ | 0 | listed |
| `test_scheduled_report_severity.py` | 144 | 6 | 6 | 0 | listed |
| `test_schema_version_failfast.py` | 111 | 3 | 3 | 0 | listed |
| `test_secondary_screener.py` | 600 | 24 | 24 | 0 | 4 of 24 |
| `test_secret_scan.py` | 150 | 15 | 15 | 0 | listed |
| `test_security_monitor.py` | 463 | 36 | 42 | 0 | listed |
| `test_security_monitor_realert.py` | 340 | 22 | 22 | 0 | listed |
| `test_sentinel_isolation.py` | 49 | 3 | 3 | 0 | full |
| `test_sentinel_retention_scope.py` | 79 | 3 | 3 | 0 | listed |
| `test_service_window_config.py` | 239 | 17 | 21 | 0 | listed |
| `test_shadow_tracker.py` | 1612 | 53 | 53 | 3 | listed |
| `test_signal_alert_capital_vocabulary.py` | 155 | 8 | 8 | 0 | listed |
| `test_signal_processor.py` | 2500 | 79 | 79 | 0 | 19 of 79 |
| `test_signal_status_classification.py` | 212 | 17 | – | – | names only |
| `test_slice1_rr_aftercheck.py` | 642 | 24 | 24 | 0 | listed |
| `test_slice2_strategy_control.py` | 428 | 32 | 32 | 4 | listed |
| `test_slippage_control.py` | 294 | 34 | 34 | 0 | listed |
| `test_slippage_engine.py` | 398 | 25 | 25 | 0 | listed |
| `test_slippage_recorder.py` | 295 | 18 | 25 | 1 | listed |
| `test_smart_tgt_manager.py` | 1981 | 66 | 66 | 0 | listed |
| `test_sr_anchors.py` | 253 | 12 | 12 | 0 | places |
| `test_sr_detector_backfill.py` | 126 | 6 | 6 | 0 | places |
| `test_sr_detector_fetch.py` | 108 | 6 | 6 | 0 | places |
| `test_sr_detector_observer.py` | 246 | 9 | 9 | 2 | listed |
| `test_sr_detector_units.py` | 199 | 17 | 17 | 0 | full |
| `test_sr_level_export.py` | 86 | 4 | 4 | 0 | places |
| `test_sr_v2_continue.py` | 246 | 7 | 7 | 0 | listed |
| `test_sr_v2_divert.py` | 256 | 18 | 18 | 0 | listed |
| `test_sr_v2_market_path.py` | 123 | 5 | 5 | 0 | listed |
| `test_sr_v2_monitor.py` | 206 | 9 | 9 | 0 | full |
| `test_sr_v2_retest_confirm.py` | 171 | 20 | 20 | 0 | listed |
| `test_sr_v2_zone_cache.py` | 118 | 7 | 7 | 0 | full |
| `test_startup_checks.py` | 1606 | 67 | 67 | 0 | 24 of 67 |
| `test_state_store.py` | 2366 | 84 | 84 | 0 | 24 of 84 |
| `test_step_executor.py` | 647 | 51 | 51 | 0 | 12 of 51 |
| `test_strategies.py` | 685 | 37 | 37 | 6 | 14 of 37 |
| `test_strategy_direction_routing.py` | 35 | 3 | 3 | 0 | listed |
| `test_strategy_registry_officer.py` | 137 | 12 | 12 | 0 | places |
| `test_structure_exit_manager.py` | 565 | 23 | 23 | 0 | listed |
| `test_system_manager.py` | 364 | 22 | 22 | 0 | listed |
| `test_system_manager_deployed_tree.py` | 161 | 11 | 11 | 0 | listed |
| `test_system_manager_security.py` | 98 | 7 | 7 | 0 | listed |
| `test_t2_broker_error_classification.py` | 157 | 9 | 9 | 0 | listed |
| `test_t2_ensure_flat.py` | 238 | 13 | 13 | 0 | listed |
| `test_t2_limit_paths.py` | 196 | 7 | 7 | 0 | listed |
| `test_t4_deploy_preflight.py` | 121 | 9 | 9 | 0 | listed |
| `test_telegram_notifier.py` | 990 | 65 | 65 | 0 | listed |
| `test_terminal_state_write_guard.py` | 418 | 16 | 16+ | 0 | full |
| `test_tgt_retry.py` | 641 | 25 | 25 | 0 | 16 of 25 |
| `test_tick2_pipeline_scoped_daily_gate.py` | 300 | 16 | 17 | 0 | full |
| `test_tick_failsafe_snap.py` | 158 | 12 | 13 | 0 | full |
| `test_time_authority.py` | 458 | 22 | 22 | 0 | listed |
| `test_time_authority_sweep.py` | 164 | 5 | 5 | 0 | listed |
| `test_unit3a_leverage_validation.py` | 304 | 19 | 30+ | 0 | listed |
| `test_v3_chain.py` | 301 | 20 | – | – | names only |
| `test_v3_eod_route.py` | 129 | 5 | 5 | 0 | listed |
| `test_v3_hardgate_parity.py` | 119 | 8 | – | – | names only |
| `test_v3_pb01_e2e.py` | 117 | 1 | – | – | names only |
| `test_v3_pb01_entry.py` | 242 | 9 | – | – | names only |
| `test_v3_pb01_gates_score.py` | 211 | 18 | – | – | names only |
| `test_v3_pb01_runner.py` | 159 | 5 | – | – | names only |
| `test_v3_strategy_taxonomy.py` | 101 | 6 | 6 | 0 | listed |
| `test_v3_watchlist_capture.py` | 164 | 9 | – | – | names only |
| `test_w8_closure_source_writer.py` | 194 | 9 | 13 | 0 | listed |
| `test_webhook_receiver.py` | 2042 | 71 | 71 | 1 | 17 of 71 |
| `test_zerodha_adapter.py` | 2371 | 86 | 86 | 0 | 22 of 86 |
| `test_zerodha_login.py` | 265 | 14 | 14 | 0 | listed |

### Group 7: `tests/core/` (1 files)

| File | Lines | Tests | Cases | Checks 0 | Read |
|---|---|---|---|---|---|
| `tests/core/test_config_validator.py` | 238 | 17 | 17 | 4 | listed |

### Group 8: Data files (5 files)

| File | Lines | Read |
|---|---|---|
| `tests/fixtures/reference_data/index_members/fno_symbols.csv` | 3 | full |
| `tests/fixtures/reference_data/index_members/nifty_bank.csv` | 3 | full |
| `tests/fixtures/reference_data/index_members/nifty_it.csv` | 3 | full |
| `tests/fixtures/reference_data/index_members/nifty_private_bank.csv` | 2 | full |
| `tests/fixtures/reference_data/security_master_small.csv` | 6 | full |

"+" after the cases: at least one parameter list is calculated and not counted.

## 5. Tests of parts that Rama set aside

Listed by file and test name in `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md`; nothing else is taken from them (FI-S005). A18 is skipped (D-79); the parts of D-77 are the old dashboard, the old reports and the old AI programs.

| Unit test file | Set aside with | Lines | Tests |
|---|---|---|---|
| `test_eod_lifecycle_pipeline_aware.py` | A18 | 571 | 23 |
| `test_evidence_contract.py` | A18 | 1632 | 84 |
| `test_forward_shadow.py` | A18 | 80 | 5 |
| `test_forward_shadow_empty_day.py` | A18 | 153 | 4 |
| `test_market_regime.py` | A18 | 268 | 13 |
| `test_n907_forward_shadow_encoding.py` | A18 | 145 | 8 |
| `test_portfolio_allocator.py` | A18 | 292 | 19 |
| `test_v3_chain.py` | A18 | 301 | 20 |
| `test_v3_hardgate_parity.py` | A18 | 119 | 8 |
| `test_v3_pb01_e2e.py` | A18 | 117 | 1 |
| `test_v3_pb01_entry.py` | A18 | 242 | 9 |
| `test_v3_pb01_gates_score.py` | A18 | 211 | 18 |
| `test_v3_pb01_runner.py` | A18 | 159 | 5 |
| `test_v3_watchlist_capture.py` | A18 | 164 | 9 |
| `test_agy_runner.py` | D-77 | 157 | 17 |
| `test_control_tower_phase1d.py` | D-77 | 174 | 8 |
| `test_cron_officer.py` | D-77 | 234 | 16 |
| `test_daily_report.py` | D-77 | 1650 | 66 |
| `test_daily_trade_review.py` | D-77 | 1249 | 53 |
| `test_e1_report_config_dir.py` | D-77 | 111 | 5 |
| `test_fix133_trade_journal.py` | D-77 | 153 | 5 |
| `test_fix136_batch9.py` | D-77 | 468 | 39 |
| `test_fix137_batch10.py` | D-77 | 205 | 12 |
| `test_fix142_final_cleanup.py` | D-77 | 336 | 21 |
| `test_gemini_data_integrity_check.py` | D-77 | 383 | 28 |
| `test_gemini_log_review_hardening.py` | D-77 | 109 | 6 |
| `test_gemini_premarket_brief.py` | D-77 | 297 | 25 |
| `test_gemini_trade_coach.py` | D-77 | 211 | 18 |
| `test_gemini_weekly_patterns.py` | D-77 | 162 | 17 |
| `test_generate_screened_csv_readonly.py` | D-77 | 116 | 3 |
| `test_gui_secret_key.py` | D-77 | 100 | 6 |
| `test_integration_screened_csv_15jul.py` | D-77 | 108 | 1 |
| `test_reconciler_co_refusal.py` | D-77 | 233 | 12 |
| `test_signal_status_classification.py` | D-77 | 212 | 17 |
| **All 34** | | 11,122 | 601 |

Two test files that name a file of `reports/` are not in this list, because they test other parts and D-80 has them read: `tests/integration/test_full_signal_flow.py` (an integration test, read in full; IT-S015) and `test_reconciler_product_filter.py` (the reconciler; a file of the manifest, area 2). In the second, one test (219) compares a constant of `reports/daily_trade_review.py`; nothing here rests on it. The program opens no file of `reports/`.

Two files of the list, `test_fix133_trade_journal.py` and `test_gemini_premarket_brief.py`, had been read by mistake and were withdrawn (FI-S022). Some files of the list may also test parts that belong to other topics; they are kept to names all the same, and what they test there is UNKNOWN / NOT ESTABLISHED. Nothing is concluded on the parts set aside.
