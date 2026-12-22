# A12 evidence: source file inventory and intent sources

**Status:** APPROVED — evidence for the A12 STUDY, approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64). Checked by an independent helper (helper B; D-62); passed by ChatGPT's step-5 review (21-Dec-2026).
**Date:** 2026-12-21
**Revision history:** First version, 2026-12-21: written by Claude from static reading of the baseline (D-61 D1, method M2). Revision 1, 2026-12-21: corrected after the independent check (helper B, findings B-023 to B-027 and B-044 as they concern this file); each finding was re-verified before it was applied; the counts were re-derived by the checker with no difference; the commit IDs are written with 8 characters. At the commit, 2026-12-21: the Status line brought up to date for ChatGPT's step-5 review, which passed Revision 1 with no further change to its content, and for D-62; no statement changed. Approved by Rama on 2026-12-22 with the A12 topic package (Decision Register, D-64): status marked APPROVED; content unchanged.
**Purpose and scope:** The inventory of the 13 A12 files named by the Master System Investigation Index (entry A12 and Appendix A), with sizes counted from tool output; the files outside A12 that the A12 evidence reads at the interface, with their owning topics; the files not opened; and the intent sources found during the STUDY (the AUDIT compiles the full intent-source list). Statement IDs INV-S001 onward.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 21-Dec-2026 from the local read-only clone with Read, grep, sed and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed. Project records: algocore_system `main` at `0d819dcec6f03fea1e6adb5a56dc632675e055bb` (written `0d819dce`), read only.
**Related documents:** the A12 STUDY (`A12_STUDY_2026-12-21.md`); the other A12 evidence files; the Decision Register, D-07, D-12, D-21, D-25, D-28 and D-61; the Master System Investigation Index, entry A12, section 1 (rule 11) and Appendix A; the Operational Workflows document, workflow 7.

## 0. Conventions

- Labels and boundaries as in `A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md`, section 0. Counts are tool output (lesson L-04): the counting step and its result are named with each count.
- Statement prefixes of the evidence files: EM (in-process close), RC (reconciler and closure classification), SN (scripts, report chain, force close, next session), HO (prior-topic handoffs), INV (this file).

## 1. The 13 A12 files

- INV-S001 FACT (count step C1): a read-only counting script run on 21-Dec-2026 against the clone at `970aabf3` (HEAD confirmed by `git rev-parse HEAD`) counted, per file, newline-terminated lines, bytes, lines whose stripped text starts with `def ` or `async def `, lines starting with `class `, and the git blob ID from `git ls-tree`. Its output is the table below; totals: 13 files, 10,660 lines, 499,529 bytes, 175 defs, 18 classes.

| File | Lines | Bytes | defs | classes | Blob (8) | Role | Evidence |
|---|---|---|---|---|---|---|---|
| `orders/eod_squareoff.py` | 1887 | 85123 | 28 | 2 | `54f6cd62` | end-of-day square-off at 15:17, `fire_now`, restart recovery, daily summary | EM |
| `orders/mis_autosquareoff.py` | 1324 | 66453 | 27 | 4 | `d654fd9a` | MIS auto-square-off passes at 15:03 and 15:06 | EM |
| `orders/order_reconciler.py` | 4621 | 229305 | 62 | 3 | `beef3e15` | periodic reconciliation, CHECK1 to CHECK9, G5b, G3, stale-order sweep | RC |
| `orders/closure_classifier.py` | 162 | 7122 | 3 | 3 | `034cb79b` | closure-source verdict from own-leg evidence | RC |
| `core/mis_squareoff_timing.py` | 159 | 7053 | 3 | 2 | `22c1e1ad` | MIS check times from the cutoff and offsets | EM |
| `core/mis_blocklist.py` | 160 | 6651 | 8 | 1 | `1f91fedf` | learned MIS blocklist with TTL | EM |
| `core/closure_source.py` | 113 | 7099 | 0 | 0 | `a40338c2` | closure vocabulary constants | RC |
| `scripts/backfill_closure_source_w8.py` | 320 | 15526 | 7 | 0 | `dd2fa853` | one-shot backfill of `trades.closure_source` | SN |
| `scripts/eod_broker_reconcile.py` | 478 | 22502 | 11 | 3 | `266cac23` | broker reconcile at 15:58 (shadow) | SN |
| `scripts/eod_cleanup.py` | 324 | 12698 | 9 | 0 | `ab658108` | end-of-day cleanup at 15:50 | SN |
| `scripts/eod_verify.py` | 261 | 10518 | 5 | 0 | `36d774ad` | local end-of-day verification at 15:55 | SN |
| `scripts/reconcile_pnl.py` | 397 | 14106 | 4 | 0 | `5d7ee4e8` | broker versus system P&L (not scheduled) | SN |
| `scripts/reconcile_positions.py` | 454 | 15373 | 8 | 0 | `a790550c` | broker versus system positions at 15:45 | SN |

- INV-S002 FACT: the index's A12 entry lists the seven module files and "6 files (Appendix A), the end-of-day and reconciliation scripts (functional logic only)"; Appendix A gives the same six scripts with the owner A12 and the schedules "cron: 15:58", "15:50", "15:55" and "15:45 Mon-Fri" and "—" for the backfill and `reconcile_pnl.py` (index L152-159, L309-314). The schedules agree with SN-S001 and SN-S003.
- INV-S003 FACT: every one of the 13 files was read in full or by every function for the STUDY; the function map used for the reading lists 175 definitions, the same count as INV-S001.

## 2. Files outside A12 read at the interface (D-61 D3)

- INV-S010 FACT: the A12 evidence cites these files at the interface only; the owner is the topic whose index entry lists the path (index section 1, rule 11, for `docs/`).

| File | Owner (index) | What the A12 evidence reads | Statements |
|---|---|---|---|
| `main.py` | A01 (orchestration, wiring, boot order, self-exit); A13 (the failure callbacks, the force-close callback included, the startup kill clears and HALT) | wiring of the square-offs, reconciler and force close; boot order; kill clears; self-exit | EM-S010 to EM-S013, EM-S036, EM-S065; RC-S003; SN-S080, SN-S082, SN-S110, SN-S113 |
| `core/events.py`, `core/constants.py`, `core/market_windows.py` | A01 | events published, constants, market-window tests | EM-S038; RC-S043; SN-S011 |
| `config/system_config.yaml`, `core/config_loader.py` | A02 | values and defaults of the settings used | EM-S001 to EM-S005; SN-S023, SN-S051, SN-S080 |
| `core/state_store.py`, `core/schema.sql` | A03 | the queries and tables used by the close | EM-S044 to EM-S048; RC-S017; SN-S016, SN-S042, SN-S054 |
| `broker/zerodha_adapter.py`, `broker/order_monitor.py` | A04 | order fields, position reads, polling, the 15:15 cancel | EM-S043, EM-S049; SN-S081, SN-S090 |
| `deploy/token_watcher.sh` | A04 (A13 cites the restart contract) | the exit-code contract | SN-S112 |
| `screening/secondary_screener.py` | A07 | the reader of the MIS blocklist | EM-S073 |
| `capital/drift_handler.py` | A09 | escalation of capital-drift events | RC-S043, RC-S061 |
| `orders/order_placer.py`, `orders/order_manager.py` | A10 | the blocklist writer, `close_trade`, broker-error text | EM-S073; RC-S024; SN-S092, SN-S096 |
| `capital/kill_switch.py` | A13 | scheduled kill reasons, startup clears | SN-S083, SN-S110 |
| `alerts/telegram_notifier.py`, `alerts/mis_squareoff_notifier.py` | A14 | alert tiers and the MIS notifier | EM-S012; SN-S014 |
| `config/cron_registry.yaml`, `deploy/cron/trading-system.cron`, `utils/cron_heartbeat.py` | A16 | the four scheduled jobs, heartbeat wrapper | SN-S001 to SN-S004 |
| `scripts/backup_restore_drill.py` | A03 | named only as the one script reading `eod_squareoff_log` | SN-S006 |
| `docs/closure_source_contract.md` | cross-cutting historical source (index section 1, rule 11) | the closure vocabulary contract | INV-S021 to INV-S023 |

## 3. Files not opened

- INV-S015 FACT: not opened: `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07). The runtime database, logs and data files named in the code (`data_store/...`, `logs/`) are not in the repository (`data_store/` and `logs/` are absent from the clone; `git ls-files`), so no live runtime record of the close exists in the baseline. `reports/` (A15) is tracked with 10 files: report code and three paper-mode crash-test reports in `reports/crash_test/` of June 2026 (SN-S085), which are HISTORICAL, paper mode and earlier code, outside the live-only scope. Other repositories were not opened (D-12).

## 4. Intent sources found during the STUDY (pointers; the AUDIT compiles the list)

- INV-S020 FACT: module and function docstrings and comments in the 13 files state intended behaviour and are cited where read (for example EM-S004, EM-S042, RC-S009, SN-S003, SN-S014, SN-S034, SN-S050, SN-S073). The paper-mode crash-test reports in `reports/crash_test/` state expected results of the close and are an intent source too (SN-S085; HISTORICAL).
- INV-S021 FACT: `docs/closure_source_contract.md` (123 lines, "Created: 2026-07-26") calls itself the canonical contract and, with `core/closure_source.py`, "the ONLY two places these values may appear" (L1-10); it sets the first principle "Suppress the CRITICAL only on POSITIVE evidence ... NEVER on absence of evidence" (L14-20), two axes `closure_source` and `exit_mechanism` (L27-37), the values and their writers (L41-51), a four-row precedence ladder (L66-95), the contradiction rule (L99-109) and what the vocabulary does not do, including not consulting `holdings()` (L113-123). A11 cited it as IS-312 and IS-465.
- INV-S022 FACT: the contract's "written by" column names the `order_placer` exit path for OWN_SL and OWN_TGT, `eod_squareoff` for OWN_EOD and `kill_switch` for OWN_KILL (L45-48); in the code, OWN_SL, OWN_TGT and OWN_EOD are derived from the exit reason inside `OrderManager.close_trade` (`orders/order_manager.py` L99-109, applied at L628) and by CHECK1's classifier (RC-S017), `orders/eod_squareoff.py` and `capital/kill_switch.py` contain no `closure_source` text, and no non-test code passes `closure_source=OWN_KILL` (search of `*.py` outside `tests/`: the only matches are in `tests/unit/test_w8_closure_source_writer.py`).
- INV-S023 INTERPRETATION: the contract and the code agree on the vocabulary and on CHECK1 as the writer of EXTERNAL_UNATTRIBUTED, and differ on the named writers of the OWN values (INV-S022); OWN_KILL has no production writer at `970aabf3`.
- INV-S024 FACT: the pre-phase Operational Workflows document, workflow 7, describes the close from the docstrings, including "at 15:17 the end-of-day square-off cancels pending intraday entries and exits intraday positions with MARKET orders" (Operational Workflows, section 2.7); the configured EOD protocol is LIMIT_THEN_MARKET (EM-S051).
- INV-S025 FACT (count step C2): a case-insensitive search of the project's records for "square-off", "squareoff", "square off", "reconcil", "eod_verify", "end-of-day" and "end of day" counts matching lines in the existing legacy technical records `02_REPOSITORY_AND_FILE_MAP.md` (183), `03_STARTUP_RUNTIME_AND_SCHEDULER.md` (26), `01_SYSTEM_OVERVIEW.md` (13), `03A_CRON_REGISTRY_TABLE.md` (4) and `LEGACY_SYSTEM_MANUAL_INDEX.md` (2), and in the pre-phase Operational Workflows (19) and Whole System Overview (8). These are orientation material, not evidence of runtime behaviour; the AUDIT's intent-source list decides their use.
