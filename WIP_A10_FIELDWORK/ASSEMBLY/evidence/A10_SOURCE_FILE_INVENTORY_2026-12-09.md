# A10 evidence: the legacy source files cited by the A10 STUDY fieldwork

**Status:** DRAFT — evidence for the A10 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 09-Dec-2026; reviewed with the STUDY by ChatGPT at step 5 (Document 04, section 4, step 5): the first version, Revision 1 and Revision 2 not passed (M-01 to M-07), Revision 3 submitted for re-review on 2026-12-09; not approved by Rama
**Date:** 2026-12-09
**Revision history:** First version, 2026-12-09: built at assembly (D-49) from the file references in the four checked parts and their checks (P1, P2, P3 with the carve-out addendum, P5): every legacy path cited, resolved against `git ls-tree -r HEAD` of the baseline clone (a bare file name was resolved only where exactly one tracked file has that name; abbreviations such as OP, SP, OM, MON, LIM were resolved to the file each part defines), with its line count at the baseline (`git show 970aabf:<path> | wc -l`) and its size in bytes. No statement of the parts is carried here (this file holds INV entries only). Corrected at Claude's independent check, 09-Dec-2026 15:28 (IST): `AGENTS.md` removed from the cited-source table (cited by no statement; assembly check G-14); totals 81 others, 87 in all. Revision 2, 09-Dec-2026 16:29 (IST), after ChatGPT's step-5 re-review of 09-Dec-2026 (not passed; M-05, M-06): Status line only (M-05); nothing else changed. Revision 3, 09-Dec-2026 16:36 (IST), after ChatGPT's step-5 re-review of Revision 2, 09-Dec-2026 (not passed; M-07): Status line only; nothing else changed.
**Purpose and scope:** Identifies the legacy files the A10 STUDY cites, which A10 parts cite each, and which are the A10 paths of the Master System Investigation Index (entry A10). Files cited only as intent sources (docs/, config/expected_managers.yaml) are legacy documents, not instructions. Project records of algocore_system cited by the parts are not legacy files and are not listed.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 09-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `ac941714a5b32bc8b991731e3c9097c69e6ce814` (written `ac94171`), read only.
**Related documents:** the A10 STUDY (`A10_STUDY_2026-12-09.md`); the Decision Register, D-21 (baseline), D-25 (topic document names), D-28 (topic folder names), D-44 P4 (A09/A10 boundary), D-48 (A10 opening decisions: the inherited handoff list, boundaries B1 and B2, the working method) and D-49 (Q1 (b), the post-fill carve-out, the eleven inherited exit-code items, the STUDY assembly method); the Master System Investigation Index, entries A10, A11 and A12; the Topic Completion Register, entry A10; Documents 04, 06 (section 4.2), 07 and 08; the approved A01 to A09 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A10 evidence files (listed in the STUDY, section 13).

## 0. Conventions

- Line counts are `wc -l` of the file content at commit 970aabf (newline count); bytes are the blob size. Parts: P1, P2, P3, P3A (the
  carve-out addendum, evidence file 3 section 14), P5 (evidence files 4 and 5); a part counts as citing a file if its draft or its check
  names the file (in full, by unique bare name, or by the part's own abbreviation).
- Every repository-wide listing excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`; none was opened.
- Labels: every INV entry is FACT (static listing); nothing was run, imported or tested.

## 1. The A10 paths of the index (entry A10)

- **INV-S01** | FACT | The six A10 paths named by the Master System Investigation Index, entry A10, all present at the baseline:

| Path | Lines | Bytes | Parts citing |
|---|---|---|---|
| `orders/order_placer.py` | 4706 | 219497 | P1, P2, P3, P3A, P5 |
| `orders/order_manager.py` | 769 | 34485 | P1, P2, P3, P3A, P5 |
| `orders/order_protocol_co.py` | 255 | 10872 | P1, P2, P3, P3A, P5 |
| `orders/order_protocol_limit.py` | 622 | 28685 | P2, P3, P3A, P5 |
| `orders/entry_engine.py` | 119 | 5209 | P2, P5 |
| `orders/full_entry_engine.py` | 236 | 9338 | P1, P2, P3, P5 |

## 2. Every other legacy file cited

- **INV-S02** | FACT | 81 further legacy files are cited by the parts (call sites, interfaces, configuration, schema, tests read as evidence, and intent sources):

| Path | Lines | Bytes | Parts citing |
|---|---|---|---|
| `alerts/telegram_notifier.py` | 914 | 36732 | P3 |
| `allocation/models.py` | 103 | 3905 | P3 |
| `allocation/portfolio_allocator.py` | 336 | 16899 | P3 |
| `broker/cost_calculator.py` | 353 | 15635 | P5 |
| `broker/order_monitor.py` | 1351 | 61408 | P1, P2, P3, P5 |
| `broker/order_state_machine.py` | 231 | 10261 | P3 |
| `broker/zerodha_adapter.py` | 2520 | 115374 | P2, P3, P5 |
| `capital/fund_manager.py` | 2583 | 118545 | P1, P2, P3, P5 |
| `capital/kill_switch.py` | 2151 | 108965 | P1, P5 |
| `capital/position_sizer.py` | 822 | 43742 | P5 |
| `config/broker_limits.yaml` | 40 | 1361 | P1, P2, P5 |
| `config/expected_managers.yaml` | 386 | 22155 | P2, P5 |
| `config/strategies/first_pullback_long.yaml` | 54 | 1121 | P1 |
| `config/strategies/gap_fade_long.yaml` | 56 | 1285 | P1 |
| `config/strategies/gap_go_long.yaml` | 56 | 1265 | P1 |
| `config/strategies/pb01_breakout_retest.yaml` | 79 | 3051 | P2 |
| `config/strategies/positional_momentum_long.yaml` | 55 | 1310 | P1 |
| `config/strategies/positional_sector_rotation.yaml` | 55 | 1315 | P1 |
| `config/strategies/positional_swing_long.yaml` | 55 | 1291 | P1 |
| `config/system_config.yaml` | 753 | 55901 | P1, P2, P3, P5 |
| `core/config_auditor.py` | 858 | 45055 | P1 |
| `core/config_loader.py` | 2516 | 127242 | P1, P2, P3, P5 |
| `core/effect_telemetry.py` | 320 | 12924 | P2 |
| `core/events.py` | 365 | 15023 | P3, P5 |
| `core/exceptions.py` | 422 | 18013 | P1, P2, P3 |
| `core/ids.py` | 124 | 5731 | P2, P3 |
| `core/logger.py` | 472 | 21078 | P2 |
| `core/market_windows.py` | 333 | 13938 | P1, P5 |
| `core/mis_blocklist.py` | 160 | 6651 | P2 |
| `core/schema.sql` | 1654 | 104053 | P1, P2, P3, P5 |
| `core/state_store.py` | 3355 | 153466 | P2, P3, P5 |
| `data/live_feed.py` | 790 | 34774 | P5 |
| `docs/02_strategy_yaml_guide.md` | 157 | 5329 | P5 |
| `docs/CONFIG_GUIDE.md` | 818 | 43351 | P5 |
| `docs/MASTER_PENDING_28-Jul-2026.txt` | 743 | 55730 | P2, P5 |
| `docs/SYSTEM_MAP.md` | 2065 | 705794 | P5 |
| `docs/audit/audit_05jul2026.md` | 820 | 153084 | P3, P5 |
| `docs/audit/effect_telemetry_phaseB_build_01aug2026.md` | 166 | 13149 | P5 |
| `docs/audit/effect_verification_contract_01aug2026.md` | 323 | 28031 | P5 |
| `docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md` | 345 | 24660 | P5 |
| `docs/audit/full_system_audit_04july2026.md` | 274 | 38805 | P5 |
| `docs/audit/integrity_audit_2026.md` | 4593 | 368033 | P5 |
| `docs/audit/item4_partA_inventory_survey_05aug2026.md` | 559 | 49736 | P5 |
| `docs/audit/locked_contract_staleness_sweep_22jul2026.md` | 147 | 9955 | P5 |
| `docs/audit/secondary_filtration_execution_pipeline_audit.md` | 534 | 45203 | P5 |
| `docs/audit/system_security_audit_02jul2026.md` | 210 | 37581 | P5 |
| `docs/design/a2_timeout_retry_design_02jul2026.md` | 137 | 13066 | P5 |
| `docs/design/terminal_state_write_guard_design_07jul2026.md` | 220 | 20168 | P5 |
| `docs/locked_decisions.yaml` | 3074 | 167677 | P2, P5 |
| `docs/v3/V3_STEP7_ENTRY_ENGINE_GAPMAP.md` | 46 | 8507 | P5 |
| `docs/web_claude/01_module_instructions/module_14_order_monitor.txt` | 175 | 7154 | P5 |
| `docs/web_claude/01_module_instructions/module_15_fund_manager.txt` | 266 | 11285 | P5 |
| `docs/web_claude/01_module_instructions/module_21_order_placer.txt` | 212 | 9034 | P5 |
| `docs/web_claude/01_module_instructions/module_25_order_reconciler.txt` | 379 | 14793 | P5 |
| `docs/web_claude/01_module_instructions/module_30_signal_processor_wiring.txt` | 280 | 11362 | P5 |
| `docs/web_claude/01_module_instructions/module_32_smart_tgt_manager.txt` | 370 | 14259 | P5 |
| `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` | 3952 | 175224 | P5 |
| `main.py` | 4293 | 208758 | P1, P2, P3, P5 |
| `ops_dashboard/backend/readers/config_reader.py` | 336 | 14273 | P2 |
| `ops_dashboard/backend/readers/db_reader.py` | 4205 | 201593 | P5 |
| `ops_dashboard/backend/services/config_view.py` | 973 | 50600 | P1 |
| `ops_dashboard/backend/services/system_logs.py` | 632 | 28559 | P2 |
| `orders/breakeven_manager.py` | 419 | 17990 | P3, P5 |
| `orders/closure_classifier.py` | 162 | 7122 | P5 |
| `orders/cnc_gtt.py` | 262 | 12434 | P5 |
| `orders/eod_squareoff.py` | 1887 | 85123 | P2, P3, P5 |
| `orders/mis_autosquareoff.py` | 1324 | 66453 | P5 |
| `orders/order_reconciler.py` | 4621 | 229305 | P1, P2, P3, P5 |
| `orders/price_math.py` | 377 | 14798 | P1, P2, P3, P3A, P5 |
| `orders/slippage_recorder.py` | 299 | 15827 | P1, P5 |
| `orders/smart_tgt_manager.py` | 896 | 37594 | P3 |
| `orders/structure_exit_manager.py` | 672 | 30091 | P2, P5 |
| `orders/tgt_retry_manager.py` | 394 | 16997 | P5 |
| `screening/retest_monitor.py` | 441 | 19889 | P1, P5 |
| `screening/secondary_screener.py` | 705 | 35461 | P1, P3 |
| `screening/step_executor.py` | 423 | 17364 | P1 |
| `scripts/replay_signals.py` | 243 | 8290 | P3 |
| `scripts/t2_cnc_gtt_realtest.py` | 606 | 32894 | P2 |
| `signals/signal_processor.py` | 2703 | 139403 | P1, P2, P3, P5 |
| `strategies/schema.py` | 375 | 14263 | P1, P2, P5 |
| `tests/unit/test_tgt_retry.py` | 641 | 32158 | P2 |

- **INV-S03** | FACT | Total: 87 legacy files (6 A10 paths + 81 others).
- **INV-S04** | FACT | References not resolved to one tracked file: the bare name `locked_decisions.yaml` (P2, P5) matches two tracked files, `docs/locked_decisions.yaml` and `docs/web_claude/00_source_documents/locked_decisions.yaml`; the parts' line-cited references name `docs/locked_decisions.yaml` (listed above). `data_store/mis_blocklist.json` (P1) is not a tracked file at the baseline (a runtime data path named in the code; nothing to count). The glob `config/strategies/*.yaml` (P1, P2: 16 files) is cited as a set; only the strategy files named individually are listed.

Note (Claude's independent check, 09-Dec-2026): `AGENTS.md` (109 lines at the baseline) was removed from the cited-source table: no A10 statement cites it; it is named only in the security notes (STUDY section 1.9), as a legacy document read, never as instructions (assembly check G-14).
