# A14 evidence: source file inventory, files of other topics, tests and pointers to intent

**Status:** APPROVED — evidence for the A14 STUDY, approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3); passed, with the STUDY, by ChatGPT's step-5 review (25-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A14 opening commit was verified (D-74). The tables of sections 1 to 3 were made by a read-only counting script; "Lines cited" and "Where" of section 2 come from the citations of the other evidence files. Approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged.
**Purpose and scope:** The eight files that the Master System Investigation Index gives to A14, with sizes from tool output (question group 1 of the A14 opening direction); the files of other topics whose fragments were read, with owner and reason; the tests as pointers to intent; what was not opened; the legacy texts that can serve as sources of intended behaviour. Nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 24-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with text searches, counting scripts that read the files as text, and read-only `git` commands. Every search excluded `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` (D-07); none of them was opened. Nothing was written, run, imported, tested or installed, and nothing outside was contacted.
**Related documents:** `A14_SEND_PATH_AND_SETTINGS_2026-12-24.md` (section 0: labels, prefixes, short names); the A14 STUDY (`A14_STUDY_2026-12-24.md`); the other A14 evidence files; the Decision Register, D-07, D-12, D-21 and D-74; the Master System Investigation Index, entry A14 and Appendix A.

## 0. Conventions

- Labels, statement prefixes and short names are those of the send-path file (NS), section 0. A blob is the first 8 characters of the git blob ID, a SHA-256 value its first 16. All lines are at `970aabf3`.

## 1. The eight files of A14

- FI-S001 FACT: counted by a read-only script on 24-Dec-2026: newline characters, bytes, functions with methods, and classes from the syntax tree of the text. Totals: 8 files, 2,671 lines, 111,571 bytes, 74 functions, 12 classes. "Last change" is the last commit that touched the file, by `git log`. All eight have the mode 100644.

| Short name | File | Lines | Bytes | Functions | Classes | Last change | Blob | SHA-256 (16) | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| INI | `alerts/__init__.py` | 1 | 17 | 0 | 0 | 17-Apr-2026 `bcf03b51` | `2abf0f10` | `416f9e269ff50332` | package marker: one comment line | S1 item |
| TN | `alerts/telegram_notifier.py` | 914 | 36,732 | 22 | 4 | 27-Jul-2026 `264dd5bf` | `21af5745` | `041c8186383bae3a` | the notifier: tiers, requests, retries, limiter, failed-alerts log, e-mail route, text of a message | NS |
| CRT | `alerts/critical.py` | 199 | 7,282 | 5 | 0 | 20-Jun-2026 `3dd72b07` | `8436d1f2` | `d3379a4751a97bd3` | writes, lists, reads and renames alert files | SW |
| DEL | `alerts/delivery.py` | 125 | 5,960 | 2 | 0 | 09-Aug-2026 `58035bfb` | `69d85f30` | `d586e48fa4ebdf9f` | a send whose result is always recorded | NS, CS |
| CRA | `alerts/cron_alerts.py` | 117 | 5,253 | 2 | 0 | 09-Sep-2026 `28469888` | `66ce4b6b` | `da8cc62dcfc73a48` | alert policy at the end of a scheduled job | CM |
| MSN | `alerts/mis_squareoff_notifier.py` | 431 | 18,564 | 19 | 6 | 28-Aug-2026 `22a143f6` | `4d2c6810` | `5da5f28d0ca293b7` | e-mail and Telegram notices for the MIS square-off, self-tests | CM |
| AW | `scripts/alert_watcher.py` | 839 | 36,023 | 24 | 2 | 09-Sep-2026 `28469888` | `fa81fc72` | `fc424bca9aaffc05` | the watcher: sends alert files by e-mail, Telegram way, state files | SW |
| AWU | `deploy/systemd/alert-watcher.service` | 45 | 1,740 | 0 | 0 | 16-Jul-2026 `27945413` | `5ebf7bc2` | `0753055e838738ee` | the unit that keeps the watcher running | SW |

- FI-S002 FACT: the index entry A14 names five files in `alerts/`, the unit file and one script; these are seven of the eight. The eighth, `alerts/__init__.py`, holds one comment line and no code. No index entry names it: it is recorded as a package marker without an owner and is left to S1 (D-74, A1). The folder `alerts/` holds no other file at the baseline. All eight were read in full.
- FI-S003 FACT, imports from the project: TN takes CRT, one JSON class of LOG, and TMA; CRT takes TMA; DEL takes nothing; CRA takes LOG and ACR, and inside functions `core/cron_registry.py` and TN; MSN takes MST, while its clock and its two channels are given to it by MAIN; AW takes CRT, DEL, CFL, TMA and ACR, and TN inside its Telegram way.
- FI-S004 FACT, names that sound alike and are not A14's: the unit `deploy/systemd/trading-watchman.service` and `scripts/gemini_watchman.py`, the canary and the liveness probe (A15); `deploy/systemd/cron-watchdog.service` and `scripts/cron_watchdog.py`, a timer unit and a job that watch other jobs (A17's unit, A16's script); `core/logger.py`, the log set-up of the trading program (A15).
- FI-S005 FACT, use: each of the seven files other than INI has a user in the production code: TN by MAIN, the jobs, CRA and AW; CRT by TN, AW and 16 direct callers; DEL at seven places; CRA by the timer of ten jobs; MSN by MAIN; AW by AWU (NS-S003, NS-S062; CS-S002; CM-S002, CM-S021; SW-S050). No text in the eight files calls one of them replaced or out of use (word search: "deprecat", "obsolete", "superseded", "legacy"); "legacy" stands only for one form of naming the target in TN (NS-S005).

## 2. Files of other topics: the fragments read and why

- FI-S010 FACT: the table lists the 90 program, settings, unit and database files of other topics that the NS, SW, CM, CS and SR files cite by line. No file changes its owner. "Lines cited" joins ranges with at most seven lines between them. Owners are those of the index and its Appendix A. "Where" names the evidence file, with its section.

| File | Lines | Blob | Owner | Lines cited | Why it matters for A14 | Where |
|---|---|---|---|---|---|---|
| `broker/clock_skew_probe.py` | 141 | `749d3905` | A04 | L135-137 | says that the second step is a Telegram message | SR 5 |
| `broker/token_monitor.py` | 235 | `15102f24` | A04 | L199-203 | alert call sites | CS 2.2, 4, 5, 7 |
| `capital/fund_manager.py` | 2,583 | `6f61618a` | A09 | L1010-1034, L2490-2503 | a callback that MAIN does not give | CS 5 |
| `capital/kill_switch.py` (KSW) | 2,151 | `3eb2ece0` | A13 | L572-637, L690-754, L909-926, L1412, L1460, L1491-1519 | alert call sites | NS 7; CS 2.2, 4, 5, 7; SR 8 |
| `capital/strategy_governor.py` | 196 | `d17193c5` | A09 | L175-181 | alert call sites | CS 2.2, 3 |
| `config/cron_registry.yaml` (REG) | 767 | `42ff6381` | A16 | L8-21, L82-96, L212-229 | which jobs are critical or alert on their own | NS 8; SW 6, 7; SR 1 |
| `config/system_config.yaml` (SYC) | 753 | `bf742ae5` | A02 | L59, L90-96, L361, L387, L396-409, L419-447 | the alert settings and the MIS times | NS 3, 6; CM 2; CS 4; SR 3, 8 |
| `core/account_registry.py` (ACR) | 360 | `d2bdc836` | A01 | L277-299 | the account label in subjects | SW 3 |
| `core/config_loader.py` (CFL) | 2,516 | `8635bca7` | A02 | L217, L884-949, L963-968, L998-1003, L1108-1123, L2441-2516 | classes of the alert settings | NS 8; SW 2, 5, 7, 9; SR 5 |
| `core/effect_telemetry.py` | 320 | `2e982794` | A15 | L212 | alert call site | CS 2.2 |
| `core/evidence_contract.py` | 700 | `29fb84bc` | A15 | L342-354 | alert call sites | CS 2.2, 3 |
| `core/logger.py` (LOG) | 472 | `8b79114a` | A15 | L179-219, L399-421 | log files; hands nothing to the alert code | NS 4; SR 1, 4 |
| `core/schema.sql` (SCH) | 1,654 | `b46d7489` | A03 | L861-878 | the table `telegram_alerts` | SR 2 |
| `core/state_store.py` | 3,355 | `11866117` | A03 | L345 | alert call site | CS 2.2, 6 |
| `core/time_authority.py` (TMA) | 395 | `a29c4f07` | A01 | L68, L128, L245-246 | the clock's steps and their missing alert | SR 5 |
| `data/live_feed.py` | 790 | `10ebd00e` | A05 | L129, L398, L458, L484-496 | alert call sites | NS 7; CS 2.2, 3, 4, 9; SR 8 |
| `deploy/cron/trading-system.cron` (CRON) | 151 | `f8399b40` | A16 | L16-31, L48-49 | removal of traces; folder and variables of the jobs | SW 6; SR 1 |
| `deploy/token_watcher.sh` | 191 | `000a3769` | A04 | L73-98 | alert call sites | NS 1; CS 1, 2.5, 7 |
| `main.py` (MAIN) | 4,293 | `445fb0d8` | A01 | L227-232, L264-285, L347-351, L674, L704, L782, L832, L926, L1434, L1459, L1527-1556, L2098-2150, L2178, L2617-2642, L2668, L3323-3327, L3343-3357, L3376-3378, L4039 | makes the notifier, wires its users, own holiday message, alert sites | NS 1, 2, 4, 6, 7; CM 2, 4; CS 1, 4, 5, 6, 7; SR 8 |
| `ops/control_tower/cli.py` | 64 | `8f490d97` | A15 | L1-8, L48-57 | the operator's mark on a finding | CS 5 |
| `ops/control_tower/reporter.py` | 165 | `18ab774e` | A15 | L25-37, L55 | alert call sites | CS 2.5, 5 |
| `ops/control_tower/runner.py` | 137 | `4fac8c1f` | A15 | L92 | its log set-up writes no fields | NS 4 |
| `ops_dashboard/backend/api/system.py` | 141 | `893c1ac7` | A15 | L70-99, L125-141 | the alerts page's data | SR 1, 2, 3 |
| `ops_dashboard/backend/config/gui_config.yaml` | 109 | `e33333dd` | A15 | L52-59 | lists the watcher's unit | SW 6; SR 3 |
| `ops_dashboard/backend/readers/host_reader.py` | 369 | `8cd463f1` | A15 | L356-369 | lists the alert files | SW 7; SR 3 |
| `ops_dashboard/backend/readers/log_reader.py` | 232 | `348dc119` | A15 | L30-57, L128-175 | reads log files for the pages | SR 3 |
| `ops_dashboard/backend/services/controls.py` | 403 | `fe4885a0` | A15 | L293, L327-329 | shows a setting that does not exist | SR 3 |
| `ops_dashboard/backend/services/live_activity.py` | 1,228 | `ceeb30c7` | A15 | L444-474, L536, L812-843, L1149 | reads the table and the failed-alerts log | SR 2 |
| `ops_dashboard/backend/services/operations.py` | 145 | `fc3c56df` | A15 | L53 | shows a setting that does not exist | SR 3 |
| `ops_dashboard/backend/services/system_health.py` | 1,124 | `b15f5dff` | A15 | L716-734 | counts alert files | SR 2 |
| `ops_dashboard/frontend/templates/alerts.html` | 40 | `7ca75c06` | A15 | L18-29 | what the alerts page shows | SR 2 |
| `ops_dashboard/frontend/templates/controls.html` | 676 | `ca1841c4` | A15 | L163-164 | what the controls page shows | SR 3 |
| `orders/breakeven_manager.py` | 419 | `947a6667` | A11 | L365 | alert call site | CS 2.3 |
| `orders/cnc_gtt_monitor.py` | 753 | `b08eaaae` | A11 | L332, L353, L443, L536, L618, L727, L747 | alert call sites | CS 2.3, 4, 5 |
| `orders/eod_squareoff.py` | 1,887 | `54f6cd62` | A12 | L382-387, L682, L703, L1802, L1866 | alert call sites | CS 2.3, 4 |
| `orders/mis_autosquareoff.py` (MIS) | 1,324 | `d654fd9a` | A12 | L330-331, L354-355, L372-374, L406-407, L1250-1256, L1308-1322 | the producer of MSN's notices | CM 2, 3, 4; CS 2.3, 3 |
| `orders/order_placer.py` (OPL) | 4,706 | `e3a60290` | A10 | L742-750, L861, L1174, L1756, L1906-1910, L1978, L2416, L4002-4010, L4110, L4136, L4372, L4427 | alert call sites | NS 7; CS 2.3, 3, 4, 5, 7; SR 8 |
| `orders/order_reconciler.py` (ORR) | 4,621 | `beef3e15` | A12 | L525, L612, L801, L1441, L1454, L1581, L1855, L1968, L2161, L2192, L2513, L2931, L3131, L3597, L3924, L3962, L4545, L4609 | alert call sites | NS 2; CS 2.3, 4, 5, 7 |
| `orders/shadow_tracker.py` | 896 | `85072254` | A11 | L737 | alert call site | CS 2.3 |
| `orders/sl_breach_monitor.py` | 295 | `01c29e77` | A11 | L185 | alert call site | CS 2.3 |
| `orders/structure_exit_manager.py` | 672 | `6e4c58d8` | A11 | L333 | alert call site | CS 2.3 |
| `orders/tgt_retry_manager.py` | 394 | `7603537d` | A11 | L195, L389 | alert call sites | CS 2.3, 7 |
| `reports/daily_report.py` | 1,946 | `ad40268a` | A15 | L1918 | alert call site | CS 2.5 |
| `reports/daily_trade_review.py` | 2,924 | `c448b797` | A15 | L2695-2706, L2770-2775 | a sheet about alerts that is rebuilt from trades | SR 4 |
| `requirements.txt` | 15 | `3b26e2f5` | A17 | L9 | the version of the request library | NS 3 |
| `scripts/approve_ssh_keys.py` | 144 | `37bebfa6` | A17 | L57-67 | alert call sites | CS 2.4, 7 |
| `scripts/auto_refresh_token.py` | 420 | `57c71f49` | A04 | L288 | alert call site | CS 2.4 |
| `scripts/backup_restore_drill.py` | 377 | `fe12a5ef` | A03 | L62 | names the table `telegram_alerts` in a list of expected tables | SR 2 |
| `scripts/backup_retention.py` | 310 | `1b541332` | A03 | L240 | alert call site | CS 2.4 |
| `scripts/capture_metrics_baseline.py` | 359 | `e926cc4a` | A15 | L304 | alert call site | CS 2.4 |
| `scripts/check_cron_drift.py` | 244 | `ef206bb1` | A16 | L206-208 | alert call sites | NS 1; CS 2.4 |
| `scripts/compute_strategy_metrics.py` | 352 | `c081a0a8` | A07 | L8-9, L218-219, L322, L341 | alert call sites | CM 1; CS 2.4, 3, 9 |
| `scripts/copy_gate.py` | 364 | `e2aad00a` | A17 | L286-299, L355 | alert call sites | NS 4; CS 2.4, 6, 7 |
| `scripts/cron_officer.py` (OFF) | 952 | `40532012` | A16 | L154-170, L208-266, L588-617, L637, L656-670, L682-745, L764, L800-804, L845-850 | alert call sites | NS 2; SW 4, 5; CS 2.4, 3, 6; SR 4 |
| `scripts/cron_watchdog.py` | 77 | `adb771fa` | A16 | L60, L72 | alert call sites | CS 2.4, 6, 7 |
| `scripts/deploy_assert.py` | 99 | `a9bde5f8` | A17 | L70-75 | names the marker of the watcher | SW 4; SR 4 |
| `scripts/disk_monitor.py` | 212 | `054168b0` | A15 | L32-34, L77-87, L104-154, L174 | alert call site; removes old files of `logs/` | CS 2.4; SR 1 |
| `scripts/eod_broker_reconcile.py` | 478 | `266cac23` | A12 | L416-418 | alert call sites | CS 2.4 |
| `scripts/eod_cleanup.py` | 324 | `ab658108` | A12 | L313 | a job whose end goes to CRA | CM 1 |
| `scripts/eod_verify.py` | 261 | `36d774ad` | A12 | L225 | alert call site | CS 2.4 |
| `scripts/fetch_daily_candles.py` | 346 | `4a149615` | A05 | L335 | a job whose end goes to CRA | CM 1 |
| `scripts/fetch_fno_ban.py` | 378 | `8416cd9c` | A05 | L268, L367 | alert call sites | CM 1; CS 2.4 |
| `scripts/forward_shadow_record.py` | 306 | `6c57c0e1` | A18 | L275 | alert call site | CS 2.4, 6 |
| `scripts/gemini_data_integrity_check.py` | 393 | `c3954120` | A15 | L247 | alert call site | CS 2.4 |
| `scripts/gemini_log_review.py` | 341 | `6332cfac` | A15 | L251, L269, L284 | alert call sites; reads A14's log records | NS 2; CS 2.4, 6; SR 8 |
| `scripts/gemini_premarket_brief.py` | 309 | `f1d617c9` | A15 | L174 | alert call site | CS 2.4 |
| `scripts/gemini_trade_coach.py` | 307 | `6d42f71d` | A15 | L205 | alert call site | CS 2.4 |
| `scripts/gemini_watchman.py` | 388 | `4e905435` | A15 | L252 | alert call site; reads A14's log records | CS 2.4 |
| `scripts/gemini_weekly_patterns.py` | 209 | `8f1f5b03` | A15 | L131 | alert call site | CS 2.4 |
| `scripts/generate_screened_stocks_csv.py` | 357 | `3e6b5896` | A15 | L341 | a job whose end goes to CRA | CM 1 |
| `scripts/liveness_probe.py` | 313 | `35be05bf` | A15 | L242-243, L276-286 | alert call sites | CS 2.4, 6, 7 |
| `scripts/monitoring_canary.py` | 354 | `b2c1c768` | A15 | L75-122, L198-218, L270-271, L297-306, L332 | tests the watcher; own alert site | NS 8; SW 4, 6, 7; CM 1; CS 2.4, 6, 7; SR 4 |
| `scripts/output_retention.py` | 315 | `e11baf33` | A03 | L96-115 | removal of the watcher's logs | SW 7; SR 1 |
| `scripts/preflight/checks/config_integrity.py` | 247 | `bff5d236` | A20 | L27-63 | checks two alert settings | NS 8; SR 4 |
| `scripts/preflight/checks/recovery.py` | 134 | `b14bdc8e` | A20 | L91-108 | counts pending alert files | SW 7; SR 4 |
| `scripts/preflight/checks/services.py` | 94 | `f73a2630` | A20 | L85-94 | checks the state of the watcher's unit | SW 6; SR 4 |
| `scripts/preflight/deliver.py` | 99 | `a34d1879` | A20 | L78-87 | alert call sites | SW 5; CS 2.4, 6 |
| `scripts/preflight/report.py` | 421 | `e1b2b1f9` | A20 | L99-105 | the severity words of the pre-flight report | NS 2 |
| `scripts/premarket_healthcheck.py` | 252 | `c81fc21e` | A20 | L235-246 | alert call sites | CS 2.4, 7 |
| `scripts/reconcile_pnl.py` | 397 | `5d7ee4e8` | A12 | L259 | alert call site | CS 2.4 |
| `scripts/reconcile_positions.py` | 454 | `a790550c` | A12 | L308, L443-449 | alert call sites | CM 1; CS 2.4, 5 |
| `scripts/reconstruct_excursions.py` | 538 | `056a1577` | A15 | L402, L505 | alert call sites | CS 2.4, 6 |
| `scripts/refresh_instruments.py` | 446 | `2002a24b` | A05 | L275-280, L410, L435 | alert call sites | CM 1; CS 2.4, 3, 9 |
| `scripts/request_copy.py` | 137 | `cfa08823` | A17 | L58, L75, L91, L110 | alert call sites | CS 2.4 |
| `scripts/security_monitor.py` | 1,403 | `42ebed04` | A17 | L1205-1219, L1347 | alert call sites | NS 4; CS 2.4, 6, 7 |
| `scripts/strategy_registry_officer.py` | 305 | `c013518b` | A07 | L201, L210-213, L295 | alert call sites | CM 1; CS 2.4, 6 |
| `scripts/system_manager.py` | 1,355 | `04e776e6` | A15 | L480-486, L926-932 | counts pending files; own alert site | SW 7; CS 2.4, 6 |
| `scripts/trade_journal.py` | 180 | `59309f9a` | A15 | L169 | a job whose end goes to CRA | CM 1 |
| `signals/signal_processor.py` | 2,703 | `7fab0a02` | A06 | L545, L1225-1227 | alert call sites | CS 2.3, 3, 4, 7 |
| `utils/cron_heartbeat.py` (HBT) | 209 | `f6819c0d` | A16 | L127, L140-173 | calls CRA at the end of a job; carries no result back | CM 1; CS 1, 2.5 |

- FI-S011 FACT: files that A14's programs write or read when they are run, none of which is in the repository: the alert files and their renamed forms in `data_store`; the watcher's lock, attempt counters, mail state and "degraded" marker in the same folder; `logs/failed_alerts.log`; the watcher's dated log; the program's own log files (NS, SW and SR files).

## 3. Tests: pointers to intent only (A19)

- FI-S020 FACT: a word search (names of A14's modules, classes and functions, "alert-watcher", the file name of an alert file, "failed_alerts") finds 44 test files. The 20 of the table are about A14's code or about the content and severity of a message; the others only name it. None was run. Their words can show an intention; a test proves nothing about a run on the machine, and their quality is A19's. The number of test functions is a count of `def test_`.

| File | Lines | Test functions | What it is about |
|---|---|---|---|
| `tests/unit/test_telegram_notifier.py` | 990 | 65 | TN against its locks TG1 to TG12 |
| `tests/unit/test_critical.py` | 424 | 31 | CRT against its locks CR1 to CR10 |
| `tests/unit/test_alert_watcher.py` | 883 | 40 | AW against its locks AW1 to AW11 |
| `tests/integration/test_alerts_pipeline.py` | 211 | 4 | from a CRITICAL send to the renamed file |
| `tests/unit/test_alert_delivery_contract.py` | 249 | 12 | DEL and its first two users |
| `tests/unit/test_alert_delivery_phase1.py` | 205 | 9 | the live feed and the held-back exit as users of DEL |
| `tests/unit/test_alert_delivery_phase2.py` | 221 | 11 | AW's Telegram way as a user of DEL |
| `tests/unit/test_alert_send_audit_trail.py` | 150 | 7 | the audit line of a send |
| `tests/unit/test_cron_alerts.py` | 158 | 17 | CRA and its call in HBT |
| `tests/unit/test_fix131_telegram_rate_limit.py` | 215 | 10 | limiter, retries, failed-alerts log, the table `telegram_alerts` |
| `tests/unit/test_fix132_email_fallback.py` | 247 | 7 | the e-mail route of TN |
| `tests/unit/test_ma2_alert_send_deadline.py` | 426 | 18 | the limit for one whole send |
| `tests/unit/test_mis_squareoff_notifier.py` | 501 | 23 | MSN; its head still names times from before 03-Sep-2026 |
| `tests/unit/test_main.py` | 1,293 | 81 | the wiring; the messages for a holiday and for invalid strategy files, among others |
| `tests/unit/test_s4_webhook_degrade.py` | 115 | 4 | the alert file when the webhook does not answer |
| `tests/unit/test_scheduled_report_severity.py` | 144 | 6 | reports by schedule must name their severity |
| `tests/unit/test_scheduled_kill_severity.py` | 202 | 8 | severity of the soft kills by schedule |
| `tests/unit/test_kill_alerts_delivery_carveout.py` | 252 | 11 | the words of two messages at 15:15 |
| `tests/unit/test_sentinel_isolation.py` | 49 | 3 | tests write no alert file into the real folder |
| `tests/unit/test_sentinel_retention_scope.py` | 79 | 3 | the removal takes `.delivered` files only |

- FI-S021 FACT: the heads of `test_telegram_notifier.py`, `test_alert_watcher.py` and `test_alerts_pipeline.py` say that all requests and mails are replaced by stand-ins. `tests/conftest.py` L359-402 redirects the folder of the alert files for all tests, because a full test run on the machine had sent test alerts by e-mail as real ones (HISTORICAL; its own text).

## 4. Not opened, and the limit of the evidence

- FI-S030 FACT: not opened and not searched: `config/accounts.csv`, `.env*` files, `*.local.yaml`, token files, and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` (D-07). TN, AW and MAIN take the bot token, the chat identifiers and the mail password from environment variables; names and places are recorded, no value.
- FI-S031 FACT: addresses, account labels and a key's fingerprint stand in some files that were read (SYC L452, L460-462; CRT L77; `config/security.yaml`; several legacy texts and commit messages). They are replaced by placeholders or left out. Whether logs or texts hold credential values was not examined (D-07; the direction, part D).
- FI-S032 FACT: the repository holds no log, no alert file, no failed-alerts log and no mail of the old system. What is known of them comes from dated legacy texts (HISTORICAL; SR file, section 7).
- FI-U01 UNKNOWN / NOT ESTABLISHED: everything that only the machine, the mail account or the Telegram account could show: values set, files present, sends made, messages received, states of units, packages installed.

## 5. Sources of intended behaviour for the AUDIT (pointers; not evaluated)

- FI-S040 FACT, decisions: `docs/locked_decisions.yaml` G8 (L146-156) and the module locks CR1-CR10 (L1721-1861), TG1-TG12 (L1867-2034) and AW1-AW11 (L2040-2202).
- FI-S041 FACT, build instruction of the first three modules: `docs/web_claude/01_module_instructions/module_24_alerts_trio.txt` (483 lines); for the channels, `docs/web_claude/04_post_build_ops/task2b_telegram_whitelist.txt` (102 lines).
- FI-S042 FACT, texts in A14's own files: TN L1-44, L187-228, L245, L270-299, L348-374; CRT L1-48; DEL L1-90; CRA L1-31; MSN L1-148; AW L1-60, L487-509, L715-724; AWU L1-8, L19-23, L28-33; and the comments of the settings (SYC L379-485).
- FI-S043 FACT, commit messages, among them `8e884db1`, `a9ccaef2`, `72b4ab01`, `40a37b27`, `1af61249`, `8a7de237`, `c0cf3ee6`, `afefccb6`, `488e7e3f` and `264dd5bf` (TN); `eaa99b64`, `34c2993f`, `c405c308`, `5311fe66` and `f62db55d` (AW); `27945413` (AWU); `58035bfb` and `37336bc5` (DEL); `75d5e997` and `ffdeffea` (CRA); `22a143f6` (MSN); `28469888` (account label).
- FI-S044 FACT, legacy texts: `docs/CONFIG_GUIDE.md` L441-475, L718-722, L748-750; `docs/expected_alarms.md`; `docs/monitoring_prevention_checklist.md`; `docs/v2_design_spec.md` L73, L77, L220-221, L243, L262-264, L513-514, L647-670, L717-739; `docs/SYSTEM_MAP.md` and `PATHS.md` (alert entries); `DEPLOYMENT.md` L24, L70-95, L110-117; the audit notes named in the SR file, section 7. Where two of them differ, the AUDIT weighs them; this file does not.
