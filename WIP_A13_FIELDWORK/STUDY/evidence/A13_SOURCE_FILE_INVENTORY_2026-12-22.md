# A13 evidence: source file inventory and intent sources

**Status:** DRAFT — evidence for the A13 STUDY; not yet checked by the independent helpers.
**Date:** 2026-12-22
**Revision history:** First version, 2026-12-22: written by Claude from static reading of the baseline (D-65 D1, method M2).
**Purpose and scope:** The inventory of the three A13 files named by the Master System Investigation Index (entry A13 and Appendix A), with sizes counted from tool output; the files outside A13 that the A13 evidence reads at the interface, with their owning topics; the tests named for the kill path; the files not opened; and the intent sources found during the STUDY (the AUDIT compiles the full list). Statement IDs INV-S001 onward.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 22-Dec-2026 from the local read-only clone with grep, sed and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed.
**Related documents:** the A13 STUDY (`A13_STUDY_2026-12-22.md`); the other A13 evidence files; the Decision Register, D-07, D-12, D-21, D-25, D-28 and D-65; the Master System Investigation Index, entry A13, section 1 (rule 11) and Appendix A.

## 0. Conventions

- Labels and boundaries as in `A13_KILL_SWITCH_STATE_AND_HARD_KILL_FLATTEN_2026-12-22.md`, section 0. Counts are tool output of a read-only script; the counting step is named with each count.
- Statement prefixes: KL (kill switch and flatten), BR (breakers, callbacks, enforcement points), HR (halt, resume, restart), HO (prior-topic handoffs), INV (this file).

## 1. The A13 files

- INV-S001 FACT (count step C1, 22-Dec-2026, HEAD confirmed): newline-terminated lines, bytes, lines that start a function or a class, and the git blob ID. Totals: 3 files, 2,278 lines, 113,638 bytes, 39 definitions, 4 classes.

| File | Lines | Bytes | defs | classes | Blob (8) | Role | Evidence |
|---|---|---|---|---|---|---|---|
| `capital/kill_switch.py` | 2151 | 108965 | 38 | 4 | `3eb2ece0` | the kill switch: state, breaker counter, clears, `resume`, flatten worker | KL; BR; HR |
| `deploy/resume.sh` | 41 | 1681 | — | — | `7954c2d8` | stop, clear, start: the operator's resume | HR |
| `scripts/clear_kill_switch.py` | 86 | 2992 | 1 | 0 | `471f7dca` | clears the stored kill, used by `resume.sh` | HR |

- INV-S002 FACT: the index entry also names "the `main.py` failure callbacks" and the restart contract of `deploy/token_watcher.sh`. D-65 (D3) lists the callbacks: `_make_critical_failure_cb`, `_make_force_close_cb`, `_make_api_failure_hard_kill_cb`, `_make_daily_loss_cb`, `_make_orphan_cb`, `_on_critical_skew` inside `_init_time_authority` and the token-expiry callback given to `TokenMonitor` (seven failure callbacks), with the logger `_log_kill_switch_event`.
- INV-S003 FACT: the three files and the seven callbacks and the logger were read in full for the STUDY.

## 2. Files outside A13 read at the interface (D-65 D3)

- INV-S010 FACT (count step C1): 34 files, read for the trigger, the call, the check or the value named; the owner is the topic whose index entry or Appendix A row lists the path. The ownership does not move.

| File | Lines | Blob (8) | Owner (index) | What A13 reads | Statements |
|---|---|---|---|---|---|
| `main.py` | 4293 | `445fb0d8` | A01 (orchestration); A13 (the failure callbacks, D-65 D3) | the seven callbacks, the event logger, the two clears and the gate at the start, the check after the first reconcile, the drain | BR-S012 to BR-S025; HR-S001 to HR-S014 |
| `utils/startup_checks.py` | 1692 | `61ff6767` | A01 | the startup scenario | HR-S003, HR-S004, HR-S011 |
| `deploy/token_watcher.sh` | 191 | `000a3769` | A04 (A13 cites the restart contract) | the exit-code branches and the restart limit | HR-S030 to HR-S033 |
| `deploy/systemd/trading-system.service` | 49 | `3d97c92c` | A17 | restart rules and stop signal | HR-S026, HR-S029 |
| `broker/order_monitor.py` | 1351 | `c4f4aaa5` | A04 | its two failure counters, the force close, the orphan calls | BR-S006 to BR-S010, BR-S020 |
| `broker/token_monitor.py` | 235 | `15102f24` | A04 | the expiry callback | BR-S021 |
| `broker/clock_skew_probe.py` | 141 | `749d3905` | A04 | a failed probe | BR-S013 |
| `broker/rate_limiter.py` | 272 | `b2f688e7` | A04 | the absence of a kill step; waits as failures | BR-S005, BR-S038 |
| `broker/position_helpers.py` | 101 | `0e9646da` | A04 | the net quantity of a symbol | KL-S047, KL-S048 |
| `core/time_authority.py` | 395 | `a29c4f07` | A01 | the skew window and its threshold | BR-S013 |
| `core/constants.py` | 42 | `e99bd776` | A01 | the status and product sets that the flatten uses | KL-S043, KL-S046 |
| `core/state_store.py` | 3355 | `11866117` | A03 | transactions, busy timeout, connections | KL-S018, KL-S019; HR-S009 |
| `core/schema.sql` | 1654 | `b46d7489` | A03 | the `kill_switch_state` table | KL-S003 |
| `core/config_loader.py` | 2516 | `8635bca7` | A02 | the start window's upper bound | HR-S027 |
| `config/system_config.yaml` | 753 | `bf742ae5` | A02 | the thresholds and switches in use | BR-S003, BR-S004 |
| `data/live_feed.py` | 790 | `10ebd00e` | A05 | its three critical reasons and unwired kill calls | BR-S014 to BR-S016 |
| `signals/signal_processor.py` | 2703 | `7fab0a02` | A06 (the screening part: A07) | the 16 counter calls and six kill checks | BR-S002, BR-S029 |
| `signals/webhook_receiver.py` | 1207 | `0f15a0ab` | A06 | the refusal under a kill | BR-S029 |
| `capital/risk_engine.py` | 839 | `27af699b` | A09 | the first pre-trade check | BR-S029 |
| `capital/fund_manager.py` | 2583 | `6f61618a` | A09 | two hard-kill calls and the daily-loss call | BR-S012, BR-S018, BR-S026; HR-S014 |
| `capital/drift_handler.py` | 260 | `9d83afff` | A09 | the drift ladder | BR-S011, BR-S043 |
| `capital/strategy_governor.py` | 196 | `d17193c5` | A09 | the per-strategy pause (no kill) | BR-S005 |
| `orders/order_placer.py` | 4706 | `e3a60290` | A10; A11 (the exit side) | two hard-kill calls, the last-mile check, the rejection path | BR-S018, BR-S027, BR-S030 |
| `orders/cnc_gtt_monitor.py` | 753 | `b08eaaae` | A11 | the soft kill for a double GTT | BR-S019 |
| `orders/tgt_retry_manager.py` | 394 | `7603537d` | A11 | the kill check of the retry sweep | BR-S031 |
| `orders/order_reconciler.py` | 4621 | `beef3e15` | A12 | two soft kills, two exit-side checks, CHECK5, G3, the stuck-EXITING check | BR-S017, BR-S019, BR-S032, BR-S041, BR-S043 |
| `orders/eod_squareoff.py` | 1887 | `54f6cd62` | A12 | its own kill and resume | KL-S029; BR-S012; HR-S028 |
| `scripts/reconcile_pnl.py` | 397 | `5d7ee4e8` | A12 | its soft kill | BR-S028 |
| `scripts/system_manager.py` | 1355 | `04e776e6` | A15 | its soft kill at 18:45 | BR-S028; HR-S015, HR-S016 |
| `scripts/healthcheck_server.py` | 326 | `c094b5eb` | A15 | the state shown on `/health` and `/metrics` | BR-S039; HR-S044 |
| `scripts/liveness_probe.py` | 313 | `35be05bf` | A15 | a kill as a reason to stay quiet | HR-S044 |
| `scripts/check_vm_state.py` | 202 | `b9f362ae` | A15 | reads the row | HR-S044 |
| `scripts/preflight/checks/state.py` | 161 | `a46d28d9` | A20 | the kill check of the pre-flight | HR-S044 |
| `deploy/cron/trading-system.cron` | 151 | `f8399b40` | A16 | the time of the System Manager run | BR-S028 |

## 3. Tests named for the kill path

- INV-S020 FACT (count step C2): 17 tracked test files have "kill", "resume", "breaker", "flatten" or "drift_handler" in their path, 5,102 lines together (lines in brackets): `crash_test/test_kill_switch_edges.py` (113); `integration/test_hard_kill_flatten_chain.py` (166); `integration/test_q9_killswitch_lastmile_wired.py` (226); `unit/test_a3_entry_kill_recheck.py` (228); `unit/test_clear_kill_switch.py` (68); `unit/test_drift_handler.py` (477); `unit/test_fix128_circuit_breaker.py` (385); `unit/test_h4_killswitch_retry_rederive.py` (141); `unit/test_h5_killswitch_sweep_product.py` (112); `unit/test_kill_alerts_delivery_carveout.py` (252); `unit/test_kill_persist_timing.py` (226); `unit/test_kill_switch.py` (1311); `unit/test_kill_switch_product_filter.py` (209); `unit/test_mc8_async_hardkill.py` (801); `unit/test_mo1_flatten_quote_key.py` (94); `unit/test_p1_killswitch_cancel_resting.py` (91); `unit/test_scheduled_kill_severity.py` (202). They were listed, not run; the AUDIT reads them as intent sources.
- INV-S021 HISTORICAL: `docs/audit/kill_drill_03aug2026.md` section 2 notes that `tests/unit/test_kill_switch_product_filter.py` replaces the net-quantity helper with a stub that returns the local quantity, so it cannot show the mixed-symbol case of KL-S048.

## 4. Files not opened

- INV-S030 FACT: not opened: `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07). `data_store/` and `logs/` are not in the clone, so no kill row, event row or log line of the production system survives in the baseline: every runtime statement is UNKNOWN / NOT ESTABLISHED or rests on a legacy document (HISTORICAL).

## 5. Intent sources found during the STUDY (pointers; the AUDIT compiles the list)

- INV-S040 FACT (count step C2): 189 tracked files under `docs/` name the kill switch or one of its two modes. The STUDY read the ones below in the parts that concern A13; the AUDIT's intent-sources file covers the rest.

| Source | What it states for A13 | Statements |
|---|---|---|
| `docs/locked_decisions.yaml` (G5a to G5c, G7, OP-LM1, EOD4) | start scenarios, who clears which kill, the 429 ladder, the last-mile check, the resume after end of day | HR-S045, HR-S048 |
| `docs/v2_design_spec.md`, section 4.2 | a clear per cause | HR-S045 |
| `docs/web_claude/01_module_instructions/module_18_kill_switch.txt` | the module's rules KS1 to KS13 | HR-S047 |
| `capital/kill_switch.py`, header and docstrings | the same rules with later notes; the prior-day clear | KL-S055, HR-S046 |
| `docs/SYSTEM_MAP.md`, change log 2026-06-20 | every prior-day kill clears at the next start | HR-S046 |
| `docs/decisions/11_absolute_kill_ladder.md` | the drift thresholds kept; kills counted in the logs | HR-S049, KL-U04 |
| `docs/audit/q4_hard_kill_delivery_decision_30jul2026.md` | a HARD_KILL spares delivery | HR-S049 |
| `docs/audit/mc8_async_hardkill_16jul2026.md`, `docs/audit/mc4_killswitch_lock_16jul2026.md`, `docs/audit/kill_persist_busy_timeout_25jul2026.md` | the flatten's thread; the lock around the write | HR-S049, KL-S018 |
| `docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md` | the kill kept after an exit rejection | HR-S049 |
| `docs/audit/kill_drill_03aug2026.md` | the flatten with a mocked adapter, one case failed | KL-S048, KL-U04 |
| `docs/audit/f2_dropped_and_halt_reality_25jul2026.md`, `docs/audit/morning_verify_16jul2026.md` | the operator halt that was dropped; one pause made by hand | BR-S023 |
| `docs/03_daily_operations_runbook.md`, `docs/05_incident_response.md`, `docs/RUNBOOK.md`, `docs/expected_alarms.md`, `docs/disaster_recovery.md` | the operator's steps | HR-S032, HR-S046, BR-S023 |

- INV-S041 FACT: `docs/disaster_recovery.md` L159-170 gives the same rule as the runbooks: a previous-day kill clears itself; a same-day kill needs `deploy/resume.sh`, with `--force` for HARD_KILL "confirm root cause first".
