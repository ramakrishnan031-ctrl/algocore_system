# S1 — Repository and complete file map

**Status:** APPROVED — synthesis deliverable S1 (Document 04, section 14), approved by Rama on 2026-12-29 (Decision Register, D-83), after ChatGPT's review.
**Date:** 2026-12-29
**Revision history:** First version, 2026-12-28: written by Claude after the closure of A19. Revision 1, 2026-12-28, after ChatGPT's review of the first version: the file-type column of the map is renamed and its labels for `.gitkeep`, `.gitignore` and `.gitattributes` are neutral (sections 3 and 4); check K25 added; the status of point S1-4 updated. No path, count, class or owner changed. Final version, 2026-12-29: the points S1-1 to S1-3 and S1-5 carry Rama's decisions (D-82) in place of "OPEN FOR RAMA", here, in three rows of the map and in the program; the suggestion on S1-1 to S1-3 is taken out, because Rama decided otherwise; the file names have no revision mark (Document 07, section 5). No path, count, class or owner changed.
**Purpose and scope:** The complete map of the tracked files of the legacy repository at the fixed baseline: every path once, with the owner that the Master System Investigation Index gives it, the `scripts/` crosswalk, and the reconciliation of the counts. It re-bases the old file map (SRC-41) from `e7bf477` to `970aabf`. It is a map only: it moves no ownership, changes no topic record, finding or index entry, and says nothing on how a file behaves.
**Source:** trading-system-prod-snapshot, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; Source Inventory, SRC-10), its list of files only; the Master System Investigation Index; the approved records of the 19 closed topics; the Source Inventory; the old file map `02_REPOSITORY_AND_FILE_MAP.md` (SRC-41).
**Related documents:** Documents 04, 07 and 08; the Master System Investigation Index, rules 1, 7, 8, 11 and 12, section 4 and Appendix A; the Decision Register, D-07, D-12, D-21, D-74 (A1), D-77, D-79, D-80, D-82 and D-83 (the approval of S1).

The map itself is the table `S1_COMPLETE_FILE_MAP_2026-12-29.csv`, one row for each path. This document explains it, adds it up and lists the points that it raised.

## 1. Result in short

- FACT: the baseline holds 1,438 tracked files. All of them are in the map, each once.
- 949 have a topic owner: 928 in the 19 closed topics and 21 in A18, which is SKIPPED / NOT EXAMINED (D-79).
- 482 are the legacy project's own documents, which the index gives to no topic (rule 11). 4 package markers stand in S1 only.
- 3 package markers are named by no index entry. Their owner is UNKNOWN / NOT ESTABLISHED and stays so by Rama's decision (D-82, D2; section 8).
- Appendix A of the index agrees with the baseline: the same 88 files under `scripts/`, the same counts.
- The old map names every Python file of the baseline, and 23 more that the baseline does not hold (section 7).

## 2. Method

1. The paths come from Git's own list of the baseline commit (`git ls-tree -r`), not from a folder on disk. No legacy file was opened for S1, and nothing was run. All entries are ordinary files; there is no link and no submodule.
2. A program gives each path one class, in this order: a file that an index entry names; for `scripts/`, Appendix A; the index's own rules for package markers (section 4, S1) and for legacy documents (rule 11); then a folder that an index entry gives as a whole. A folder never overrides a named file (rule 1). A path that nothing names is UNKNOWN / NOT ESTABLISHED; its folder name is not taken as proof of an owner.
3. The program checks that every file and folder it gives to a topic stands in the "Paths" line of that index entry or in Appendix A, and compares the result with the approved source inventories of the 19 closed topics, Appendix A, the Source Inventory and the old map. All 25 checks pass.

## 3. Limits

- That a file exists at the baseline says nothing about its use. Whether it was installed, started or used in production is UNKNOWN / NOT ESTABLISHED unless a topic record says otherwise.
- The type column is derived from the file name only. No file was opened, so no content, format or purpose is verified by it. The purpose of the 29 `.gitkeep` files is not established. The function of a script is the text of Appendix A: preliminary, from the script's own documentation, not verified behaviour (rule 12). For the other files, the topic's own source inventory gives their role.
- Files that Git does not track are not in the map. The runtime folders `data_store/` and `logs/` hold no tracked file.
- The examination column repeats what the topic records say. S1 itself examined no file.

## 4. How to read the map

| Column | Meaning |
|---|---|
| `no`, `path` | Running number and path, in Git's order |
| `git_mode`, `git_object_id` | From Git's list; the object id fixes the content. Withheld for the three D-07 paths |
| `filename-derived type (not content-verified)` | A label from the file name or its ending. It does not say that the content has that format |
| `class` | The owning topic, or `S1 only`, `HISTORICAL source (no topic owner)`, or `UNKNOWN / NOT ESTABLISHED` |
| `basis` | Why: a file or a folder in the index entry, Appendix A, index section 4 or rule 11, or no entry |
| `examination` | What the topic records say was done with the file |
| `note` | Package marker, or another point. "Empty file" stands only where Git's object id is that of an empty file: 33 files, 28 of the 29 `.gitkeep` files among them. `reports/output/.gitkeep` is not empty |

## 5. Counts and ownership

### 5.1 By class

| Class | Subject | Files | of them in `scripts/` | Status |
|---|---|---:|---:|---|
| A01 | Orchestration, startup, runtime, shutdown | 15 | 2 | closed |
| A02 | Configuration and effective settings | 58 | 1 | closed |
| A03 | Database, persistence, migrations, backups | 11 | 6 | closed |
| A04 | Broker interface, authentication, broker state | 18 | 3 | closed |
| A05 | Market data, instruments, reference data | 8 | 4 | closed |
| A06 | Signal intake and webhook lifecycle | 4 | 1 | closed |
| A07 | Strategies, screening, trade decision | 13 | 3 | closed |
| A08 | Technical analysis, support and resistance, retest | 16 | 3 | closed |
| A09 | Entry price, sizing, risk, capital | 9 | 0 | closed |
| A10 | Order creation, placement, entry protocols | 6 | 0 | closed |
| A11 | Position management, protection, exits | 9 | 0 | closed |
| A12 | End of day, square-off, closure, reconciliation | 13 | 6 | closed |
| A13 | Kill switch, circuit breakers, recovery | 3 | 1 | closed |
| A14 | Alerts and notifications | 7 | 1 | closed |
| A15 | Reports, logs, monitoring, evidence | 230 | 17 | closed |
| A16 | Scheduler, cron registry, job control | 9 | 5 | closed |
| A17 | Deployment, environment, security, dependencies | 31 | 6 | closed |
| A18 | V3, shadow and allocation extensions | 21 | 3 | SKIPPED / NOT EXAMINED (D-79) |
| A19 | Testing, test infrastructure, validation | 447 | 4 | closed |
| A20 | Pre-flight orchestration and readiness checks | 21 | 21 | closed |
| **With a topic owner** | | **949** | **87** | 928 closed, 21 skipped |
| S1 only | package markers | 4 | 1 | listed here only |
| HISTORICAL source (no topic owner) | the legacy project's own documents (rule 11): `docs/` 474, eight single files | 482 | 0 | not topics |
| UNKNOWN / NOT ESTABLISHED | package markers without an index entry | 3 | 0 | no owner (D-82, D2) |
| **All tracked files** | | **1,438** | **88** | |

### 5.2 By examination

These are the statements of the topic records. A closed topic without a separate line here records the depth of its reading in its own STUDY and AUDIT.

| Examination | Topics | Files |
|---|---|---:|
| closed topic: depth in its record | A01 to A14, A16, A17, A20 | 249 |
| closed topic: in the STUDY; set aside from the AUDIT (D-77) | A15 | 202 |
| closed topic: listed, not read (D-80) | A19 | 202 |
| closed topic: read in full | A19 | 157 |
| closed topic: set aside, not opened (D-77, D-79, D-80) | A19 | 34 |
| closed topic: read in part | A19 | 30 |
| closed topic: in the STUDY; audited in full | A15 | 26 |
| closed topic: read at places | A19 | 24 |
| closed topic: in the STUDY; audited in part | A15 | 2 |
| SKIPPED / NOT EXAMINED (D-79) | A18 | 21 |
| NOT OPENED for S1 (D-07) | A02 (2), HISTORICAL (1) | 3 |
| not examined as a whole; cited where a topic needed it | HISTORICAL | 481 |
| listed in S1 only | S1 only | 4 |
| no owner; see the S1 document, section 8 | UNKNOWN / NOT ESTABLISHED | 3 |
| **Total** | | **1,438** |

Skipped, set aside, listed only and D-07 files are counted as tracked files, never as inspected ones.

### 5.3 By folder

| Folder | Files | Classes |
|---|---:|---|
| (repository root) | 13 | A01 1, A02 1, A17 3, A19 1, HISTORICAL 7 |
| `alerts/` | 6 | A14 5, UNKNOWN 1 |
| `allocation/` | 5 | A18 5 |
| `broker/` | 13 | A04 12, UNKNOWN 1 |
| `capital/` | 10 | A09 8, A13 1, S1 only 1 |
| `config/` | 51 | A02 50, A16 1 |
| `core/` | 29 | A01 8, A02 4, A03 5, A05 2, A07 1, A12 3, A15 5, A16 1 |
| `data/` | 3 | A05 2, S1 only 1 |
| `deploy/` | 29 | A04 3, A13 1, A14 1, A15 1, A16 1, A17 22 |
| `docs/` | 474 | HISTORICAL 474 |
| `ops/` | 14 | A15 14 |
| `ops_dashboard/` | 183 | A15 183 |
| `orders/` | 21 | A09 1, A10 6, A11 9, A12 4, S1 only 1 |
| `regime/` | 4 | A18 4 |
| `reports/` | 10 | A15 10 |
| `screening/` | 7 | A07 6, A08 1 |
| `scripts/` | 88 | A01 2, A02 1, A03 6, A04 3, A05 4, A06 1, A07 3, A08 3, A12 6, A13 1, A14 1, A15 17, A16 5, A17 6, A18 3, A19 4, A20 21, S1 only 1 |
| `signals/` | 4 | A06 3, UNKNOWN 1 |
| `sr_detector/` | 12 | A08 12 |
| `strategies/` | 5 | A02 2, A07 3 |
| `tasks/` | 1 | HISTORICAL 1 |
| `tests/` | 442 | A19 442 |
| `utils/` | 5 | A01 4, A16 1 |
| `v3_chain/` | 9 | A18 9 |
| **Total** | **1,438** | 23 folders and the root |

The counts of the 23 folders are those of the Source Inventory (SRC-11 to SRC-33).

### 5.4 Points behind the counts

- **Package markers.** As the index says (section 4, S1): `scripts/__init__.py` and the empty markers of `capital/`, `data/` and `orders/` are in S1 only; `core/__init__.py` and `utils/__init__.py` stay with A01, `strategies/__init__.py` and `screening/__init__.py` with A07, all four provisionally. No folder moves with them. Markers inside a folder that an entry gives as a whole (`ops/`, `reports/`, `regime/` and others) follow that folder.
- **A19.** The map counts 447 files for A19; A19's own records count 448. The difference is `requirements-dev.txt`: the entries of A17 and A19 both name it, and the A19 entry says that the declaration is A17's. It is counted once, under A17; A19 studied it too. `ops_dashboard/tests/` (49 files) belongs to A15's folder and is not in A19's count.
- **Named in more than one entry.** `main.py` (A01), `config/cron_registry.yaml` (A16) and `deploy/token_watcher.sh` (A04) are also mentioned in the "Paths" lines of other topics, for call sites or the boundary. They stay with their owners (rules 1 and 8).
- **D-07.** Three tracked paths fall under D-07: `.env.example` and `config/accounts.csv` (A02) and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` (legacy documents). They are listed by path only and were not opened for S1. What A02 did with its two files stands in A02's record.
- **A18.** Its 21 files stay with A18 in the index and are shown as SKIPPED / NOT EXAMINED: `allocation/` 5, `regime/` 4, `v3_chain/` 9 and three scripts. Skipped is no finding and no statement that they are free of defects (D-79).

## 6. `scripts/` crosswalk

The 88 files under `scripts/` at the baseline against Appendix A of the index: the same files, each once, with the same owners. The function and the declared invocation are Appendix A's words. Source: D = module docstring, H = header comment, N = file name only (INTERPRETATION, low confidence). A declared invocation does not prove that a script ran; a dash does not prove that it was unused (rule 12).

| File (under `scripts/`) | Owner | Function, as Appendix A gives it | Source | Declared invocation |
|---|---|---|---|---|
| `__init__.py` | S1 only | package marker | N | — |
| `agy_runner.py` | A15 | shared runner for the AI model CLI, with fallback and quota checks | D | — |
| `alert_watcher.py` | A14 | email the alert sentinel files written by alerts/critical.py | D | unit: alert-watcher |
| `approve_ssh_keys.py` | A17 | audited SSH-key re-baseline for the security monitor | D | — |
| `auto_refresh_token.py` | A04 | headless Zerodha token refresh using TOTP | D | cron: 08:15 Mon-Fri |
| `backfill_closure_source_w8.py` | A12 | one-shot backfill of trades.closure_source | D | — |
| `backup_evidence.py` | A03 | back up the forward-evidence files | D | cron: 01:10 daily |
| `backup_restore_drill.py` | A03 | monthly drill: restore the latest backup to a temporary DB, verify | D | cron: 03:00 1st of month |
| `backup_retention.py` | A03 | by name only: retention of backup files | N | cron: 02:00 daily |
| `capture_metrics_baseline.py` | A15 | system health metrics every 5 minutes; daily summary | D | cron: every 5 min 09:00-15:55 Mon-Fri; 16:16 Mon-Fri |
| `check_cron_drift.py` | A16 | heartbeat-miss and crontab drift check | D | cron: 18:00 Mon-Fri |
| `check_tz.sh` | A01 | operator self-check that the shell's IST time is trustworthy | H | — |
| `check_vm_state.py` | A15 | read-only VM state diagnostics | D | — |
| `clear_kill_switch.py` | A13 | clear the kill switch in the DB without starting trading | D | — |
| `compute_strategy_metrics.py` | A07 | end-of-day strategy metrics; may set a strategy to PAPER_ONLY | D | cron: 16:15 Mon-Fri |
| `copy_gate.py` | A17 | policy engine for VM-to-PC file copying | D | — |
| `copy_token_to_vm.bat` | A04 | atomic copy of the broker token to the VM | H | — |
| `cron_officer.py` | A16 | cron-job briefing, end-of-day execution report and alerts | D | cron: 09:20 daily; 18:50 Mon-Fri |
| `cron_report_render.py` | A16 | rendering of the cron officer's reports | D | — |
| `cron_watchdog.py` | A16 | checks that the cron officer and drift check ran | D | unit: cron-watchdog |
| `db_retention.py` | A03 | delete DB rows older than per-table retention windows | D | cron: 02:30 Mon-Sat; 02:30 Sunday |
| `deploy_assert.py` | A17 | lightweight pre-deploy assertion | D | — |
| `deploy_preflight.py` | A17 | by name only: pre-deploy checks | N | — |
| `disk_monitor.py` | A15 | disk-space check with alerts and log clean-up | D | cron: hourly |
| `eod_broker_reconcile.py` | A12 | broker-authoritative end-of-day reconcile | D | cron: 15:58 Mon-Fri |
| `eod_cleanup.py` | A12 | end-of-day cleanup of stale signals, orders and state rows | D | cron: 15:50 Mon-Fri |
| `eod_verify.py` | A12 | end-of-day check of positions, orders and P&L | D | cron: 15:55 Mon-Fri |
| `fetch_daily_candles.py` | A05 | after the close, fetch 1-minute candles for the daily report | D | cron: 15:40 Mon-Fri |
| `fetch_fno_ban.py` | A05 | fetch the NSE F&O ban list into the DB | D | cron: 08:35 Mon-Fri |
| `find_symbol_aliases.py` | A05 | find Zerodha matches for Chartink symbols that failed | D | — |
| `forward_shadow_record.py` | A18 | research recorder of scored signals and simulated outcomes | D | cron: 18:15 Mon-Fri |
| `gemini_data_integrity_check.py` | A15 | compare stored candles with Zerodha's; AI review | D | cron: 17:00 Mon-Fri |
| `gemini_log_review.py` | A15 | after the close, AI review of the day's warning logs | D | cron: 16:20 Mon-Fri |
| `gemini_premarket_brief.py` | A15 | pre-market AI briefing sent to Telegram | D | cron: 08:55 Mon-Fri |
| `gemini_trade_coach.py` | A15 | AI grading of the day's closed trades | D | cron: 16:40 Mon-Fri |
| `gemini_watchman.py` | A15 | live AI log watchman and flow trace in market hours | D | unit: trading-watchman |
| `gemini_weekly_patterns.py` | A15 | weekly AI review for recurring patterns | D | cron: 18:00 Sunday |
| `generate_crontab.py` | A16 | generate the crontab from config/cron_registry.yaml | D | — |
| `generate_screened_stocks_csv.py` | A15 | daily CSV of traded and rejected symbols | D | cron: 16:01 Mon-Fri |
| `healthcheck_server.py` | A15 | HTTP health endpoint for external uptime monitoring | D | main.py import (L91) |
| `ist_now.sh` | A01 | operator IST clock from the app's single time source | H | — |
| `liveness_probe.py` | A15 | alarm if the trading service is down in market hours | D | cron: every 5 min 09:00-15:55 Mon-Fri |
| `load_test_signals.py` | A19 | load test of the signal queue with synthetic webhooks | D | — |
| `monitoring_canary.py` | A15 | daily self-test of the alerting and monitoring paths | D | cron: 08:20 daily |
| `output_retention.py` | A03 | by name only: retention of output files | N | cron: 02:10 daily |
| `preflight/__init__.py` | A20 | package: daily multi-phase pre-market readiness check | D | — |
| `preflight/autofix.py` | A20 | whitelisted safe auto-fixes | D | — |
| `preflight/base.py` | A20 | the check contract shared by every check | D | — |
| `preflight/checks/__init__.py` | A20 | check groups, one module per group | D | — |
| `preflight/checks/broker.py` | A20 | group 4: broker connectivity | D | — |
| `preflight/checks/config_integrity.py` | A20 | group 6: configuration integrity | D | — |
| `preflight/checks/config_sanity.py` | A20 | configuration sanity auditor checks | D | — |
| `preflight/checks/database.py` | A20 | group 3: database and schema | D | — |
| `preflight/checks/engine.py` | A20 | group 8: engine readiness (phase B) | D | — |
| `preflight/checks/recovery.py` | A20 | group 9: logs and audit hygiene | D | — |
| `preflight/checks/security.py` | A20 | group 7: security (phase A) | D | — |
| `preflight/checks/services.py` | A20 | group 2: OS and support services | D | — |
| `preflight/checks/signals.py` | A20 | group 10: signal warm-up (phase C) | D | — |
| `preflight/checks/state.py` | A20 | group 5: state integrity | D | — |
| `preflight/checks/vm_health.py` | A20 | group 1: VM health | D | — |
| `preflight/deliver.py` | A20 | send the pre-flight report by email and Telegram | D | — |
| `preflight/orchestrator.py` | A20 | entry point: runs a phase's checks and safe fixes | D | cron: 08:30 Mon-Fri; 09:14 Mon-Fri; 09:15 Mon-Fri |
| `preflight/report.py` | A20 | result model and renderers | D | — |
| `preflight/sentinel.py` | A20 | the 'ready today?' status file | D | — |
| `preflight/startup_hook.py` | A20 | after a restart, run a missed phase on demand | D | main.py import (L4088) |
| `preflight_scanner_check.py` | A06 | operator check that the Chartink scanner URLs are reachable | D | — |
| `premarket_healthcheck.py` | A20 | deprecated predecessor of pre-flight phase A | D | — |
| `reconcile_pnl.py` | A12 | compare broker and system P&L; alert on variance | D | — |
| `reconcile_positions.py` | A12 | compare broker and system open positions | D | cron: 15:45 Mon-Fri |
| `reconstruct_excursions.py` | A15 | after the close, per-trade MFE/MAE reconstruction | D | cron: 15:50 Mon-Fri |
| `refresh_instruments.py` | A05 | build instruments.csv from NSE and Kite sources | D | cron: 09:00 Mon-Fri |
| `replay_signals.py` | A19 | read-only replay of past signals through current logic | D | — |
| `request_copy.py` | A17 | unlock VM-to-PC copying for 15 minutes, with an audit trail | D | — |
| `revert_temp_config.py` | A02 | find TEMP markers in config YAML; revert them on confirmation | D | — |
| `security_monitor.py` | A17 | alert-only VM security watcher | D | unit: security-watcher |
| `sr_corp_action_spotcheck.py` | A08 | one-time check whether historical candles are split-adjusted | D | — |
| `sr_detector_backfill.py` | A08 | end-of-day backfill of trade outcomes into S&R results | D | cron: 15:58 Mon-Fri |
| `sr_level_export.py` | A08 | read-only export of detected S&R levels for manual comparison | D | — |
| `strategy_registry_officer.py` | A07 | daily upkeep of the strategy-direction registry | D | cron: 16:22 Mon-Fri |
| `strategy_status.py` | A07 | per-strategy 'will it trade today?' table | D | — |
| `system_manager.py` | A15 | daily cross-checks across the whole system | D | cron: 18:45 Mon-Fri |
| `t2_cnc_gtt_realtest.py` | A19 | real-API proof for CNC GTT, market hours only | D | — |
| `test_webhook.py` | A19 | standalone webhook test that bypasses the holiday guard | D | — |
| `trade_journal.py` | A15 | daily trade-journal entries from closed trades | D | cron: 16:10 Mon-Fri |
| `v3_hardgate_parity_recompute.py` | A18 | offline V3 parity recompute over a DB backup | D | — |
| `v3_shadow_soak_report.py` | A18 | read-only V3 shadow-soak reports | D | — |
| `wal_checkpoint.py` | A03 | passive WAL checkpoint on the trading DB | D | cron: 16:00 Mon-Fri |
| `zerodha_login.py` | A04 | browser-assisted Zerodha login; saves the session token | D | main.py import (L106, L1875) |

Files per owner: A01 2, A02 1, A03 6, A04 3, A05 4, A06 1, A07 3, A08 3, A12 6, A13 1, A14 1, A15 17, A16 5, A17 6, A18 3, A19 4, A20 21, S1 only 1. Total 88. A09, A10 and A11 own none. The three scripts of A18 are SKIPPED / NOT EXAMINED.

## 7. Reconciliation with the old map (SRC-41)

The old map describes a testing tree at `e7bf477` with changes that were not committed. That commit is not in the legacy repository's clone, so the two trees cannot be compared file by file; the old map was used as text. It stays unchanged as a HISTORICAL record (Document 08, section 9).

| Point | Old map | Baseline | Result |
|---|---:|---:|---|
| Python files | 757 (200 described, 557 only listed) | 734 | all 734 are named in the old map; 23 are only in the old map |
| All files | 1,465 | 1,438 | the counts are on different bases: files in a folder against files tracked by Git |
| Other files | 708 | 704 | the old map does not list them: which ones differ is UNKNOWN / NOT ESTABLISHED |

The 23 Python files that only the old map names: the 12 files of a folder `sr_shadow/`; `sr_shadow_evaluate` and `sr_shadow_mutation_check` in `scripts/`; and nine files in `tests/unit/`: `sr_shadow_testkit`, `test_force_qty_override_17sep` and seven `test_sr_shadow_*` files. They are not part of the baseline and have no owner here. For every folder, the old count less these files is the baseline's count.

Line counts: of the 200 modules that the old map describes, 161 have the same number of lines in the approved topic inventories, 35 have no figure there to compare (11 of them are not in the baseline), and four differ:

| File | Old map | Baseline (topic inventory) |
|---|---:|---:|
| `capital/position_sizer.py` | 877 | 822 |
| `core/config_loader.py` | 2,611 | 2,516 |
| `main.py` | 4,329 | 4,293 |
| `signals/signal_processor.py` | 2,756 | 2,703 |

Equal line counts do not prove equal content. The descriptions and line numbers of the old map are not taken over; the topic records are the source for what a file does.

## 8. Points raised by S1

| No. | Point | Status |
|---|---|---|
| S1-1 | `alerts/__init__.py`: no index entry names it. It holds one comment line. D-74 (A1) gave it no owner and left its place in the map to S1; A14 read it. | UNKNOWN / NOT ESTABLISHED (owner); stays without an owner by Rama's decision of 28-Dec-2026 (D-82, D2) |
| S1-2 | `broker/__init__.py`: no index entry names it. It holds one comment line. A04's inventory records it for S1 and proposes no change of ownership; A04 read it. | UNKNOWN / NOT ESTABLISHED (owner); stays without an owner by Rama's decision of 28-Dec-2026 (D-82, D2) |
| S1-3 | `signals/__init__.py`: no index entry names it. It is empty. A06's approved records and the Topic Completion Register list it with A06's files. | UNKNOWN / NOT ESTABLISHED (owner in the index); stays without an owner by Rama's decision of 28-Dec-2026 (D-82, D2) |
| S1-4 | The class for the 482 legacy documents, "HISTORICAL source (no topic owner)", is S1's wording for index rule 11. It creates no owner. | reviewed by ChatGPT on 28-Dec-2026: the label stays |
| S1-5 | Document 07 named no folder and no file names for S1 to S5. | settled: Rama's decision D-82 (D1); Document 07, section 5 |

## 9. Evidence, and how to check it

| File | What it holds |
|---|---|
| `S1_COMPLETE_FILE_MAP_2026-12-29.csv` | the map: 1,438 rows |
| `evidence/S1_INVENTORY_PROGRAM_2026-12-29.txt` | the program (Python, standard library only), with every rule it uses |
| `evidence/S1_CHECK_RESULTS_2026-12-29.txt` | the output of the program: the 25 checks, totals and lists |

- The list of paths: `git ls-tree -r --name-only --full-tree 970aabf3c78d777d9d34549e021f7c8e756c7bdb` gives 1,438 lines. SHA-256 of that output: `1eb763942570dab60704f7ac75fb3864121f2a934213e3898fe0118dad4e0699`. The column `path` of the map, one path per line, gives the same value.
- One file: `git ls-tree 970aabf3c78d777d9d34549e021f7c8e756c7bdb -- <path>` gives the mode and the object id of its row.
- All of it: `python3 -I S1_INVENTORY_PROGRAM_2026-12-29.txt <clone of the legacy repository> <algocore_system> <output folder>`.
