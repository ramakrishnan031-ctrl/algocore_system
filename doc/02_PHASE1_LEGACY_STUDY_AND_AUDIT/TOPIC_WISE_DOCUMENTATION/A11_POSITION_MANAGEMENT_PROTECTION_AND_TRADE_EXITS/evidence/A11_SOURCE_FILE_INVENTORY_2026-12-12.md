# A11 evidence: the legacy source files cited by the A11 STUDY fieldwork, with the coverage matrices

**Status:** APPROVED — evidence for the A11 STUDY, approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60)
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: built at assembly (D-52 D4) from the file references in the seven assembled A11 evidence files (P1 to P7, each holding its part's draft text, its check's notes and the E4 corrections): every legacy path cited, resolved against `git ls-tree -r --name-only 970aabf` of the baseline clone (a bare file name was resolved only where exactly one tracked file has it), with line counts and bytes from `git show 970aabf:<path>`; the owner of each file from the Master System Investigation Index; ledger table L3 (FH-01 to FH-38) from the inherited-handoff ledger, Revision 3; coverage matrix A over the 140 functions and methods of the part plan's annex 1 and coverage matrix B over FH-01 to FH-38. No part statement is carried here; entries are numbered INV-S01 onward. Second version, 2026-12-13, at Claude's independent final check after the assembly check (Round 10, run 16); each change is marked with its point in Claude's Round 10 final check record (F-nn): the owner of regime/runner.py is A18 (index L219), not A07 (F-07); 21 statement IDs whose only in-range line belongs to another file are removed from 17 rows of matrix A, with the STUDY sections that they alone supported (F-08); INV-S08 is unchanged (140 functions, 140 covered). Approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60): status marked APPROVED; content unchanged.
**Purpose and scope:** Identifies the legacy files the A11 STUDY cites, which A11 parts cite each and which topic owns each, the A10-owned protective and exit code that A11 studies under D-52 D1 (ledger table L3), and where each function of the nine A11 files and each L3 row is studied. Files cited only as intent sources (docs/, PATHS.md) are legacy documents, not instructions.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 12-Dec-2026 from the local read-only clone with `git ls-tree` and `git show` only; the listing excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `1c164c94082b37d2eb473807416bcba953c5b878` (written `1c164c9`), read only: the Master System Investigation Index (`doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md`).
**Related documents:** the A11 STUDY (`A11_STUDY_2026-12-12.md`); the seven A11 part evidence files (listed in the STUDY, section 20); `A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md`; the Decision Register, D-07, D-17, D-21, D-25, D-48 B1/B2, D-49, D-52 (D1 to D5); the Master System Investigation Index, entries A01 to A20 and Appendix A.

## 0. Conventions

- Line counts are `wc -l` of the file content at commit 970aabf (newline count); bytes are the blob size. Parts: P1 to
  P7 (the seven evidence files). A part counts as citing a file if its evidence file (the draft text, the check's notes
  or an E4 correction) names the file in full, by unique bare name or by the part's own abbreviation followed by a line
  reference (the abbreviations are those of each evidence file's section 0).
- Owners: the topic whose Paths line in the index names the file or its folder (the most specific entry wins), or the
  Appendix A row for a `scripts/` file, with the index line. Legacy documents (docs/, PATHS.md and the others of index
  rule 11) have no owning topic.
- Coverage matrix A counts a statement as studying a function if its final text (not its Check line, Resolution line or
  draft wording) names the function (the qualified name, a name unique among the 140, or the name in its own file's
  sub-section), or cites a line inside the function's range in its file; the part's own statements and P7's are
  searched. Coverage matrix B lists a statement if it names the row ID, a function the row names, or, for a row that
  names no function, a line inside the row's range. Statements that study a row's code under a section heading that
  names the row are covered by that section as well. STUDY sections: P1 to P6 map to STUDY sections 3 to 8 (sub-section
  n of a part is STUDY sub-section n of its section); P7 maps to STUDY sections 9 to 19 (STUDY section 20 lists the
  evidence files).
- Every repository-wide listing excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`;
  none was opened.
- Labels: every INV entry is FACT (static listing); nothing was run, imported or tested.

## 1. The nine A11 paths of the index (entry A11)

- **INV-S01** | FACT | The nine paths named by the Master System Investigation Index, entry A11 (index L147), all present at the baseline:

| Path | Lines | Bytes | Part studying it (plan annex 1) | Parts citing |
|---|---|---|---|---|
| `orders/smart_tgt_manager.py` | 896 | 37594 | P3 | P1, P3, P4, P7 |
| `orders/breakeven_manager.py` | 419 | 17990 | P3 | P1, P3, P4, P7 |
| `orders/sl_breach_monitor.py` | 295 | 11540 | P3 | P3, P4, P7 |
| `orders/structure_exit_manager.py` | 672 | 30091 | P4 | P2, P3, P4, P6, P7 |
| `orders/tgt_retry_manager.py` | 394 | 16997 | P2 | P2, P7 |
| `orders/slippage_recorder.py` | 299 | 15827 | P6 | P1, P4, P5, P6, P7 |
| `orders/shadow_tracker.py` | 896 | 36064 | P6 | P4, P5, P6, P7 |
| `orders/cnc_gtt.py` | 262 | 12434 | P5 | P3, P5, P7 |
| `orders/cnc_gtt_monitor.py` | 753 | 41052 | P5 | P4, P5, P6, P7 |

- **INV-S02** | FACT | Total of the nine A11 paths: 4886 lines (the plan's annex 1 gives 4,886) and 219589 bytes.

## 2. The protective and exit code in A10's files (D-52 D1; ledger table L3, Revision 3)

- **INV-S03** | FACT | Ledger table L3 rows FH-01 to FH-35 are studied by A11 and FH-36 to FH-38 are cited only; the files stay A10's (FH-36 and FH-38 also name A09's helpers). Each row's code and line ranges are copied from ledger Revision 3, section 4 (row text, A10 source and part as the ledger gives them; double spaces separate the ledger's columns):

| Row | Code (lines), as in the ledger | A10 source | Part |
|---|---|---|---|
| FH-01 | Receiving side of the six protective calls: OP:1882/1890 (partial- terminated handler), OP:2072/2080 (status-change fallback), OP:2157/2165 (_handle_entry_fill); arguments trade_id, fill_entry, qty_filled, avg_fill_price, reason; return values unread | P5-S001 to P5-S005 | P1 |
| FH-02 | Fill dispatcher split OP:1767-1786 (non-ENTRY legs to _handle_exit_fill) | P5-S006 | P4 |
| FH-03 | New: the exit-leg branches of A10's handlers: a partially terminated SL/TGT/EOD leg is logged and skipped (OP:1817-1830); a CANCELLED/REJECTED/FAILED/EXPIRED exit leg is logged and skipped (OP:1948-1959; docstring OP:1931-1933) | A10 STUDY 5.3, 5.2 (entry side only) | P4 |
| FH-04 | New: OM._on_order_status_changed (OM:148-171) as it applies to exit-leg orders rows (A10 studied it for the entry lifecycle) | A10 STUDY 5.5 (entry side only) | P4 (studied: exit legs, D-52 D1) |
| FH-05 | Manager registrations after the handoff in _handle_entry_fill: BreakevenManager OP:2172-2199; SmartTgtManager OP:2201-2240 | P5-S004 | P1, P3 |
| FH-06 | OP._place_limit_triple_exits OP:2825-3126 | P5-S009 | P1 |
| FH-07 | OP._place_co_tgt_exit OP:3128-3328 | P5-S009 | P1 |
| FH-08 | FEE.place_deferred_exits FEE:121-211 (DELIVERY branch FEE:151-177 to cnc_gtt.place_for_fill; its comment FEE:146-150) | P5-S007, P5-S009 | P1; P5 (DELIVERY) |
| FH-09 | CO.place_exits CO:169-255 (with CO._exit_side CO:61-62) | P5-S009 | P1 |
| FH-10 | LIM.place_exits LIM:270-525 (with nested _partial_sl_only LIM:433; LIM._exit_side LIM:135-137) | P5-S009 | P1 |
| FH-11 | LIM.ExitLegsResult LIM:73-109; TgtOnlyResult LIM:112-128 | P5-S009 | P1; P2 |
| FH-12 | LIM._circuit_limits LIM:252-268 (callers LIM:319, 557) | P5-S009 | P1; P2 |
| FH-13 | OP._persist_sl_only_protected OP:2554-2658 | P5-S009 | P1 |
| FH-14 | OP._verify_exits_placed OP:4213-4385 (callers OP:3120, 3322, 3763) | P5-S009 | P1; P2 |
| FH-15 | OP._exit_price_mismatch OP:4182-4193; OP._explained_by_clamp OP:4195-4211 | P5-S009 | P1 |
| FH-16 | OM.record_exits_verification OM:272-287 | P5-S009 | P1 |
| FH-17 | OP._cancel_broker_orders OP:4576-4635, its seven exit-side calls: OP:2608, 3038, 3267 (P1 functions) and OP:2753, 2776, 3698, 3856 (P2 functions); the entry-side call OP:4442 stays A10's | P5-S011, P2-S079 | P1; P2 |
| FH-18 | OP.retry_tgt_for_trade OP:2660-2823 | P5-S008, P5-S009 | P2 |
| FH-19 | FEE.place_deferred_tgt_only FEE:213-236 | P5-S009 | P2 |
| FH-20 | LIM.place_tgt_only LIM:527-622 | P5-S009 | P2 |
| FH-21 | OP._ExitRetryParams OP:453-472 and the exit-retry state: map and lock OP:650-651, _live_feed and _ltp_callback_registered OP:652-653, _EXIT_RETRY_TTL_SEC OP:450 | P5-S009, P5-S012 | P2 |
| FH-22 | OP._add_to_exit_retry OP:3361-3429 | P5-S009 | P2 |
| FH-23 | OP._on_ltp_tick_for_retry OP:3431-3489 | P5-S009 | P2 |
| FH-24 | OP._retry_limit_triple_exits OP:3491-3778 | P5-S009 | P2 |
| FH-25 | OP._is_ltp_validation_error OP:3330-3359 | P5-S009 | P2 |
| FH-26 | OP._fire_hard_kill_for_unprotected_position OP:3780-3815 (13 callers); the kill switch itself is A13's | P5-S009 | P2 (call and consequence only) |
| FH-27 | OP._mark_trade_exiting OP:3817-3829 | P5-S009 | P2 |
| FH-28 | OP._cancel_trade_resting_exits OP:3831-3858 | P5-S009 | P2 |
| FH-29 | OP._emergency_market_exit OP:3860-4024, with OP._fetch_ltp OP:4036-4064 and OP._tick_for OP:4026-4034 at its calls OP:3901-3902 | P5-S009 | P2 |
| FH-30 | OP._handle_exit_fill OP:2275-2528 | P5-S009 | P4 |
| FH-31 | OP._format_exit_alert OP:2243-2273 | P5-S009 | P4 |
| FH-32 | OP._cancel_oco_siblings OP:4468-4566 (with OP._resolve_adapter OP:4568-4574 at OP:4501) | P5-S009 | P4 |
| FH-33 | OM.close_trade OM:508-707 (only non-test caller OP:2370) | P5-S009 | P4 |
| FH-34 | OP._finalize_cnc_gtt OP:2530-2552 | P5-S009 | P5 |
| FH-35 | OrderPlacer maps and settings used by the exit paths: _LEG_TO_EXIT_REASON OP:415-419, _PROTOCOL_TO_PRODUCT OP:425-428, _TERMINAL_ORDER_STATUSES OP:435-437, smart_tgt_manager and config, breakeven_manager, emergency_exit_buffer_pct | P5-S012 | where used (P1, P2, P4) |
| FH-36 | The carve-out calls, CITED ONLY from A10 STUDY 5.9 and A10 AL-20 (not re-studied; A09's formulas not re-audited): clamp_exit_into_band LIM:324, 346, 560; calc_tgt_price OP:2872, 3166, 3565, 2715; _resolve_fill_rr OP:4153-4178 at OP:2720, 2877, 3171, 3570 | P5-S013; D-49 carve-out (ii) | P1 (LIM:324, 346; OP:2872, 3166); P2 (LIM:560; OP:3565, 2715) |
| FH-37 | OP.rehydrate_fill_map OP:773-839 (A10's): its SL, TGT and EOD rows are the restart source of exit-leg events | A10 STUDY 8.2 | P7 (cited) |
| FH-38 | New (Revision 1), CITED ONLY: the entry-path branches that touch the SL and TGT legs, studied by A10 as entry-side work; A11 points to them and does not study them again. OP.place OP:1563-1731 (fill-map and order-monitor registration; its SL and TGT blocks OP:1623-1650 and OP:1652-1675 run only when the protocol returns their ids, and both protocols return them empty at the baseline); OP._persist_entry_orders OP:4677-4701 (the SL and TGT order rows, "normally empty here; kept for safety"); LIM.execute LIM:239-248 and CO.execute CO:156-165 (the EntryResult returned with empty SL and TGT ids, deferred to place_exits); CO.execute CO:123-133 (the CO entry call with its built-in SL bracket, trigger_price=sl_price) | P2-S060, P2-S063, P2-S064 (place); P2-S086 (persist); P2-S008, P2-S030, P2-S042 (returns); P2-S027, P2-S032 (CO entry call) | P1 (cited, all of it; A3, B5); P3 (cited, CO:123-133: the SL that SmartTgtManager._modify_co_sl modifies; C9) |

## 3. Every other legacy file cited

- **INV-S04** | FACT | 98 further tracked legacy files are cited by the seven evidence files (in full, by unique bare name or by the part's abbreviation), each with its owner from the Master System Investigation Index (the topic's Paths line or the Appendix A row, with the index line):

| Path | Lines | Bytes | Owner (index line) | Parts citing |
|---|---|---|---|---|
| `PATHS.md` | 655 | 260805 | none: a legacy document, a cross-cutting historical source (index rule 11) (index L22) | P5, P6 |
| `alerts/critical.py` | 199 | 7282 | A14 (index L174) | P1, P3 |
| `alerts/delivery.py` | 125 | 5960 | A14 (index L174) | P2 |
| `alerts/telegram_notifier.py` | 914 | 36732 | A14 (index L174) | P5, P7 |
| `broker/cost_calculator.py` | 353 | 15635 | A04 (index L84) | P4, P5, P7 |
| `broker/order_monitor.py` | 1351 | 61408 | A04 (index L84) | P1, P2, P4, P5, P6, P7 |
| `broker/order_state_machine.py` | 231 | 10261 | A04 (index L84) | P3, P4 |
| `broker/position_helpers.py` | 101 | 4530 | A04 (index L84) | P2, P7 |
| `broker/product_resolver.py` | 175 | 7759 | A04 (index L84) | P2, P5, P7 |
| `broker/rate_limiter.py` | 272 | 12393 | A04 (index L84) | P1, P2, P3, P4, P5, P6, P7 |
| `broker/slippage_engine.py` | 186 | 7890 | A04 (index L84) | P3, P4, P7 |
| `broker/zerodha_adapter.py` | 2520 | 115374 | A04 (index L84) | P1, P2, P3, P4, P5, P6, P7 |
| `capital/fund_manager.py` | 2583 | 118545 | A09 (index L129) | P4, P5, P6, P7 |
| `capital/kill_switch.py` | 2151 | 108965 | A13 (index L165) | P2, P4, P5, P6, P7 |
| `capital/shadow_engine.py` | 271 | 9162 | A09 (index L129) | P3, P7 |
| `config/accounts.csv` | not opened (D-07) | not opened (D-07) | A02 (index L66) | P1, P2, P3, P4, P5, P6, P7 |
| `config/expected_managers.yaml` | 386 | 22155 | A02 (index L66) | P3, P4, P5, P6 |
| `config/scan_webhook_map.yaml` | 84 | 3067 | A02 (index L66) | P5 |
| `config/slippage_model.yaml` | 17 | 605 | A02 (index L66) | P6 |
| `config/strategies/pb01_breakout_retest.yaml` | 79 | 3051 | A02 (index L66) | P5 |
| `config/strategies/positional_momentum_long.yaml` | 55 | 1310 | A02 (index L66) | P5, P7 |
| `config/strategies/positional_sector_rotation.yaml` | 55 | 1315 | A02 (index L66) | P5, P7 |
| `config/strategies/positional_swing_long.yaml` | 55 | 1291 | A02 (index L66) | P5, P7 |
| `config/strategy_direction_registry.yaml` | 154 | 5745 | A02 (index L66) | P5 |
| `config/system_config.yaml` | 753 | 55901 | A02 (index L66) | P1, P2, P3, P4, P5, P6, P7 |
| `core/closure_source.py` | 113 | 7099 | A12 (index L156) | P4, P7 |
| `core/config_auditor.py` | 858 | 45055 | A02 (index L66) | P3, P4, P5 |
| `core/config_loader.py` | 2516 | 127242 | A02 (index L66) | P1, P2, P3, P4, P5, P6, P7 |
| `core/constants.py` | 42 | 2175 | A01 (index L57) | P1, P2, P3, P4, P5 |
| `core/effect_telemetry.py` | 320 | 12924 | A15 (index L183) | P2, P3, P4, P6, P7 |
| `core/events.py` | 365 | 15023 | A01 (index L57) | P1, P4, P5, P6, P7 |
| `core/evidence_artefact_manifest.txt` | 110 | 2650 | A15 (index L183) | P3 |
| `core/evidence_contract.py` | 700 | 35426 | A15 (index L183) | P3 |
| `core/exceptions.py` | 422 | 18013 | A01 (index L57) | P1, P2, P3, P4, P5, P6, P7 |
| `core/ids.py` | 124 | 5731 | A01 (index L57) | P1, P3, P4 |
| `core/instrument_cache.py` | 297 | 12293 | A05 (index L93) | P2, P3, P5, P7 |
| `core/logger.py` | 472 | 21078 | A15 (index L183) | P1, P3, P4, P7 |
| `core/market_windows.py` | 333 | 13938 | A01 (index L57) | P2, P6 |
| `core/migrations.py` | 444 | 21663 | A03 (index L75) | P2, P3, P5, P6 |
| `core/schema.sql` | 1654 | 104053 | A03 (index L75) | P1, P2, P3, P4, P5, P6, P7 |
| `core/state_store.py` | 3355 | 153466 | A03 (index L75) | P1, P2, P3, P4, P5, P6, P7 |
| `core/time_authority.py` | 395 | 16646 | A01 (index L57) | P2, P6 |
| `data/candle_store.py` | 368 | 15247 | A05 (index L93) | P3, P4, P7 |
| `data/live_feed.py` | 790 | 34774 | A05 (index L93) | P2, P3, P5, P6, P7 |
| `deploy/cron/trading-system.cron` | 151 | 15842 | A16 (index L192) | P3 |
| `docs/SYSTEM_MAP.md` | 2065 | 705794 | none: a legacy document, a cross-cutting historical source (index rule 11) (index L22) | P1, P5, P7 |
| `docs/audit/check1_product_skip_step1_05aug2026.md` | 450 | 32747 | none: a legacy document, a cross-cutting historical source (index rule 11) (index L22) | P5 |
| `docs/audit/flip_push_plan_04aug2026.md` | 296 | 17683 | none: a legacy document, a cross-cutting historical source (index rule 11) (index L22) | P5 |
| `docs/incident/2026-09-03_naked_position_ANANTRAJ.md` | 450 | 25461 | none: a legacy document, a cross-cutting historical source (index rule 11) (index L22) | P1 |
| `docs/phase_c_cutover_runbook.md` | 144 | 9190 | none: a legacy document, a cross-cutting historical source (index rule 11) (index L22) | P6 |
| `docs/report_data_contract.md` | 438 | 42795 | none: a legacy document, a cross-cutting historical source (index rule 11) (index L22) | P6 |
| `main.py` | 4293 | 208758 | A01 (index L57) | P1, P2, P3, P4, P5, P6, P7 |
| `ops/control_tower/freshness.py` | 119 | 5241 | A15 (index L183) | P6, P7 |
| `ops_dashboard/backend/api/analytics.py` | 240 | 10761 | A15 (index L183) | P6 |
| `ops_dashboard/backend/readers/db_reader.py` | 4205 | 201593 | A15 (index L183) | P5, P6, P7 |
| `ops_dashboard/backend/services/audit.py` | 732 | 35091 | A15 (index L183) | P3 |
| `ops_dashboard/backend/services/capacity.py` | 327 | 17755 | A15 (index L183) | P1, P3, P7 |
| `ops_dashboard/backend/services/config_view.py` | 973 | 50600 | A15 (index L183) | P3, P6, P7 |
| `ops_dashboard/backend/services/execution_analytics.py` | 929 | 48142 | A15 (index L183) | P6 |
| `ops_dashboard/backend/services/slippage_analytics.py` | 638 | 32034 | A15 (index L183) | P6 |
| `ops_dashboard/backend/services/system_logs.py` | 632 | 28559 | A15 (index L183) | P3 |
| `ops_dashboard/frontend/templates/execution.html` | 903 | 46529 | A15 (index L183) | P6 |
| `ops_dashboard/frontend/templates/trade_explorer.html` | 1146 | 61718 | A15 (index L183) | P6 |
| `orders/closure_classifier.py` | 162 | 7122 | A12 (index L156) | P7 |
| `orders/eod_squareoff.py` | 1887 | 85123 | A12 (index L156) | P4, P6, P7 |
| `orders/full_entry_engine.py` | 236 | 9338 | A10 (index L138) | P1, P2, P4, P5, P7 |
| `orders/mis_autosquareoff.py` | 1324 | 66453 | A12 (index L156) | P7 |
| `orders/order_manager.py` | 769 | 34485 | A10 (index L138) | P1, P2, P3, P4, P5, P6, P7 |
| `orders/order_placer.py` | 4706 | 219497 | A10 (index L138) | P1, P2, P3, P4, P5, P6, P7 |
| `orders/order_protocol_co.py` | 255 | 10872 | A10 (index L138) | P1, P2, P3, P4, P7 |
| `orders/order_protocol_limit.py` | 622 | 28685 | A10 (index L138) | P1, P2, P4, P5, P7 |
| `orders/order_reconciler.py` | 4621 | 229305 | A12 (index L156) | P1, P2, P3, P4, P5, P6, P7 |
| `orders/price_math.py` | 377 | 14798 | A09 (index L129) | P1, P2, P3, P4, P5, P6, P7 |
| `regime/runner.py` | 118 | 4433 | A18 (index L219) | P2, P7 |
| `reports/daily_report.py` | 1946 | 84776 | A15 (index L183) | P6, P7 |
| `reports/daily_trade_review.py` | 2924 | 151981 | A15 (index L183) | P1, P5, P6, P7 |
| `screening/entry_gate.py` | 537 | 21303 | A07 (index L111) | P7 |
| `screening/retest_monitor.py` | 441 | 19889 | A08 (index L120) | P4 |
| `scripts/alert_watcher.py` | 839 | 36023 | A14 (index L316) | P1, P3, P7 |
| `scripts/backfill_closure_source_w8.py` | 320 | 15526 | A12 (index L309) | P5, P7 |
| `scripts/backup_restore_drill.py` | 377 | 11374 | A03 (index L290) | P6, P7 |
| `scripts/check_vm_state.py` | 202 | 8276 | A15 (index L319) | P4, P7 |
| `scripts/eod_cleanup.py` | 324 | 12698 | A12 (index L311) | P3, P4, P7 |
| `scripts/fetch_fno_ban.py` | 378 | 14028 | A05 (index L299) | P7 |
| `scripts/healthcheck_server.py` | 326 | 14364 | A15 (index L328) | P2 |
| `scripts/preflight/checks/state.py` | 161 | 5858 | A20 (index L358) | P1, P7 |
| `scripts/reconstruct_excursions.py` | 538 | 24912 | A15 (index L331) | P6, P7 |
| `scripts/t2_cnc_gtt_realtest.py` | 606 | 32894 | A19 (index L371) | P5, P7 |
| `signals/signal_processor.py` | 2703 | 139403 | A06 (index L102) | P1, P3, P4, P5, P6 |
| `sr_detector/flags.py` | 186 | 8028 | A08 (index L120) | P4 |
| `sr_detector/models.py` | 207 | 8872 | A08 (index L120) | P4 |
| `sr_detector/retest_confirm.py` | 137 | 5459 | A08 (index L120) | P4, P7 |
| `sr_detector/zone_builder.py` | 224 | 8860 | A08 (index L120) | P4 |
| `sr_detector/zone_cache.py` | 76 | 2723 | A08 (index L120) | P4 |
| `strategies/control.py` | 117 | 5552 | A07 (index L111) | P5 |
| `strategies/loader.py` | 213 | 9811 | A02 (index L66) | P5 |
| `strategies/schema.py` | 375 | 14263 | A02 (index L66) | P1, P3, P6, P7 |
| `utils/holiday_guard.py` | 131 | 4445 | A01 (index L57) | P2 |

- **INV-S05** | FACT | Total: 107 legacy files (9 A11 paths + 98 others). Files for which the index names no owning topic (legacy documents, index rule 11): `PATHS.md`, `docs/SYSTEM_MAP.md`, `docs/audit/check1_product_skip_step1_05aug2026.md`, `docs/audit/flip_push_plan_04aug2026.md`, `docs/incident/2026-09-03_naked_position_ANANTRAJ.md`, `docs/phase_c_cutover_runbook.md`, `docs/report_data_contract.md`.

- **INV-S06** | FACT | Names in the evidence files that do not resolve to exactly one tracked file at the baseline (listed as written, with the parts that write them):

  - `capacity.py` (P1, P3): matches 2 tracked files; the same parts also cite `ops_dashboard/backend/services/capacity.py` in full
  - `models.py` (P4): matches 4 tracked files; the same parts also cite `sr_detector/models.py` in full
  - `orders/order_monitor.py` (P6): no tracked file of that path; written only where EV-P6 records that the draft's abbreviation line is not carried (Round 6 record, section 5)
  - `reports/daily_review.py` (P6): no tracked file of that path; quoted inside a code comment as a retired file (EV-P6)

## 4. Coverage matrix A: the 140 functions and methods of plan annex 1

- **INV-S07** | FACT | Each function or method of the nine A11 files (plan annex 1; classes are listed there for orientation and are not counted), with the part that studies it, the statements of that part and of P7 that study it (a statement counts if it names the function, or cites a line inside its range in its file), and the STUDY sections that summarise those statements:

| # | File | Function or method (lines) | Part | Statements | STUDY sections |
|---|---|---|---|---|---|
| 1 | STM | `SmartTgtManager.__init__` (L86-151) | P3 | P3-S001, P3-S002, P3-S007, P3-S016, P3-S034, P3-S048, P3-S050, P3-S052, P3-S094, P3-S096, P3-S103, P7-S006, P7-S019, P7-S022, P7-S064, P7-S065, P7-S069, P7-S072, P7-S075, P7-S080, P7-S083, P7-S106, P7-S112, P7-S113 | 5.1, 5.2, 5.7, 5.8, 9.1, 9.2, 9.3, 10, 11, 12, 14, 15 |
| 2 | STM | `SmartTgtManager.set_instrument_cache` (L153-155) | P3 | P3-S001, P3-S050 | 5.1, 5.2 |
| 3 | STM | `SmartTgtManager.start` (L161-204) | P3 | P3-S005, P3-S007, P3-S011, P3-S012, P3-S014, P3-S016, P3-S017, P3-S018, P3-S025, P3-S028, P3-S043, P3-S050, P3-M04, P3-S105, P7-S006, P7-S019, P7-S039, P7-S054, P7-S065, P7-S080, P7-S082, P7-S113 | 5.1, 5.2, 5.8, 9.1, 9.2, 9.4, 9.6, 10, 12, 15 |
| 4 | STM | `SmartTgtManager.stop` (L206-226) | P3 | P3-S006, P3-S026, P3-S027, P3-S050, P3-S099, P3-M01, P7-S019 | 5.1, 5.2, 5.8, 9.2 |
| 5 | STM | `SmartTgtManager.disable` (L228-231) | P3 | P3-S028, P3-S050, P3-M04 | 5.2, 5.8 |
| 6 | STM | `SmartTgtManager.register_trade` (L237-300) | P3 | P3-S011, P3-S012, P3-S014, P3-S015, P3-S016, P3-S022, P3-S023, P3-S028, P3-S046, P3-S050, P3-S099, P3-M04, P3-S105, P7-S019, P7-S034, P7-S064, P7-S065 | 5.1, 5.2, 5.8, 9.2, 9.4, 10 |
| 7 | STM | `SmartTgtManager.unregister_trade` (L302-318) | P3 | P3-S024, P3-S028, P3-S050, P3-S051, P3-M04, P3-M01, P7-S019 | 5.2, 5.8, 9.2 |
| 8 | STM | `SmartTgtManager.tracked_trade_ids` (L320-323) | P3 | P3-S028, P3-S050 | 5.2 |
| 9 | STM | `SmartTgtManager.size` (L325-328) | P3 | P3-S028, P3-S050 | 5.2 |
| 10 | STM | `SmartTgtManager.on_reconnect` (L334-352) | P3 | P3-S003, P3-S028, P3-S044, P3-S047, P3-S050, P3-S098, P3-M04, P7-S072 | 5.1, 5.2, 5.8, 11 |
| 11 | STM | `SmartTgtManager._on_candle_close` (L358-373) | P3 | P3-S014, P3-S028, P3-S030, P3-S050, P3-S098, P3-M04, P3-S103, P3-S105, P7-S072 | 5.1, 5.2, 5.8, 11 |
| 12 | STM | `SmartTgtManager._process_candle` (L379-423) | P3 | P3-S028, P3-S030, P3-S034, P3-S035, P3-S050, P3-S094, P3-S098, P3-S105 | 5.2, 5.7, 5.8 |
| 13 | STM | `SmartTgtManager._submit_modify` (L425-458) | P3 | P3-S028, P3-S030, P3-S045, P3-S048, P3-S050, P3-S098, P3-S099, P3-S105 | 5.2, 5.8 |
| 14 | STM | `SmartTgtManager._drain_modify` (L460-478) | P3 | P3-S028, P3-S048, P3-S050, P3-S098, P3-S099, P3-S105, P7-S072, P7-S091 | 5.2, 5.8, 11, 13 |
| 15 | STM | `SmartTgtManager._flush_inflight` (L480-492) | P3 | P3-S026, P3-S048, P3-S050, P3-S099 | 5.2, 5.8 |
| 16 | STM | `SmartTgtManager._compute_target_sl` (L494-530) | P3 | P3-S028, P3-S031, P3-S032, P3-S033, P3-S035, P3-S036, P3-S045, P3-S050, P3-M02, P7-S064, P7-S065, P7-S067, P7-S123 | 5.2, 5.8, 10, 19 |
| 17 | STM | `SmartTgtManager._modify_co_sl` (L536-697) | P3 | P3-S022, P3-S024, P3-S025, P3-S027, P3-S028, P3-S030, P3-S032, P3-S033, P3-S036, P3-S037, P3-S038, P3-S039, P3-S040, P3-S041, P3-S042, P3-S043, P3-S045, P3-S048, P3-S049, P3-S050, P3-S084, P3-S085, P3-S089, P3-S091, P3-S094, P3-S098, P3-S099, P3-S105, P3-S110, P7-S024, P7-S072, P7-S112, P7-S123 | 5.2, 5.5, 5.6, 5.7, 5.8, 5.9, 9.3, 11, 15, 19 |
| 18 | STM | `SmartTgtManager._is_terminal_order_error` (L699-725) | P3 | P3-S039, P3-S050, P3-S064 | 5.2, 5.3 |
| 19 | STM | `SmartTgtManager._round_sl_to_tick` (L727-765) | P3 | P3-S041, P3-S042, P3-S050, P7-S097, P7-S100, P7-S102, P7-S113 | 5.2, 9.7, 15 |
| 20 | STM | `SmartTgtManager._maybe_fire_critical` (L767-783) | P3 | P3-S036, P3-S038, P3-S039, P3-S043, P3-S050, P3-S052, P3-S094 | 5.2, 5.7 |
| 21 | STM | `SmartTgtManager._recompute_on_reconnect` (L789-828) | P3 | P3-S014, P3-S044, P3-S045, P3-S050, P3-S098 | 5.1, 5.2, 5.8 |
| 22 | STM | `SmartTgtManager._startup_ltp_check` (L834-896) | P3 | P3-S017, P3-S019, P3-S020, P3-S050, P3-S052, P7-S080, P7-S082, P7-S100, P7-S112, P7-S113 | 5.2, 9.7, 12, 15 |
| 23 | BEM | `BreakevenManager.__init__` (L72-98) | P3 | P3-S053, P3-S064, P3-S106, P7-S019, P7-S112, P7-S114 | 5.3, 5.8, 9.2, 15 |
| 24 | BEM | `BreakevenManager.set_instrument_cache` (L100-102) | P3 | P3-S053 | 5.3 |
| 25 | BEM | `BreakevenManager._tick_for` (L104-112) | P3 | P3-S063, P3-S107, P3-S108, P7-S097 | 5.3, 5.8, 9.7 |
| 26 | BEM | `BreakevenManager.register_trade` (L116-157) | P3 | P3-S054, P3-S055, P3-S061, P3-S068, P3-S108 | 5.3, 5.8 |
| 27 | BEM | `BreakevenManager.unregister_trade` (L159-166) | P3 | P3-S057 | 5.3 |
| 28 | BEM | `BreakevenManager.on_candle_close` (L168-180) | P3 | P3-S007, P3-S058, P3-S063, P3-S065, P3-S101, P3-S106 | 5.1, 5.3, 5.8 |
| 29 | BEM | `BreakevenManager.tracked_ids` (L182-184) | P3 | P3-S057 | 5.3 |
| 30 | BEM | `BreakevenManager._process_trade` (L188-242) | P3 | P3-S054, P3-S056, P3-S058, P3-S060, P3-S062, P3-S086, P3-S101, P3-S106, P3-S108 | 5.3, 5.5, 5.8 |
| 31 | BEM | `BreakevenManager._compute_partial_lock_sl` (L244-252) | P3 | P3-S054, P3-S056, P3-S060, P7-S064, P7-S067, P7-S113, P7-S114 | 5.3, 10, 15 |
| 32 | BEM | `BreakevenManager._advance_sl` (L254-385) | P3 | P3-S054, P3-S057, P3-S060, P3-S063, P3-S064, P3-S065, P3-S086, P3-S101, P3-S106, P3-S114, P7-S098, P7-S112, P7-S115 | 5.3, 5.5, 5.8, 5.10, 9.7, 15 |
| 33 | BEM | `BreakevenManager._get_sl_broker_order_id` (L387-419) | P3 | P3-S015, P3-S063, P3-S066, P3-S068, P7-S111, P7-S114, P7-S121 | 5.1, 5.3, 15, 19 |
| 34 | SBM | `SlBreachMonitor.__init__` (L42-67) | P3 | P3-S015, P3-S070, P3-S082, P3-S087, P7-S019 | 5.1, 5.4, 5.5, 9.2 |
| 35 | SBM | `SlBreachMonitor.set_token_map` (L69-70) | P3 | P3-S008, P3-S071, P7-S124 | 5.1, 5.4, 19 |
| 36 | SBM | `SlBreachMonitor._tick_for` (L72-80) | P3 | P3-S077, P3-S107, P3-S108, P7-S097 | 5.4, 5.8, 9.7 |
| 37 | SBM | `SlBreachMonitor.on_tick` (L82-100) | P3 | P3-S008, P3-S071, P3-S072, P3-S076, P3-S101, P3-S108 | 5.1, 5.4, 5.8 |
| 38 | SBM | `SlBreachMonitor._check_breaches` (L102-131) | P3 | P3-S071, P3-S072, P3-S075, P3-S076, P3-S079, P3-S082, P3-S101, P3-S106, P3-S107, P3-S108 | 5.4, 5.8 |
| 39 | SBM | `SlBreachMonitor._get_exposed_trades` (L133-159) | P3 | P3-S073, P3-S076, P3-S083, P3-S088, P3-S106, P7-S111, P7-S114 | 5.4, 5.5, 5.8, 15 |
| 40 | SBM | `SlBreachMonitor._fire_emergency_exit` (L161-248) | P3 | P3-S075, P3-S077, P3-S078, P3-S079, P3-S080, P3-S082, P3-S101, P7-S098, P7-S112, P7-S115 | 5.4, 5.8, 9.7, 15 |
| 41 | SBM | `SlBreachMonitor._update_trade_exit` (L250-288) | P3 | P3-S077, P3-S080, P7-S009, P7-S012, P7-S014, P7-S111, P7-S114, P7-S122 | 5.4, 9.2, 15, 19 |
| 42 | SBM | `SlBreachMonitor.fired_count` (L291-292) | P3 | P3-S082 | 5.4 |
| 43 | SBM | `SlBreachMonitor.reset_fired` (L294-295) | P3 | P3-S082 | 5.4 |
| 44 | SEM | `StructureExitManager.__init__` (L97-140) | P4 | P4-S012, P4-S013, P4-S014, P4-S017, P4-S055, P4-S057, P4-S058, P4-S064, P4-S159, P4-S160, P4-S161, P4-S162, P4-S163, P4-S164, P4-S165, P4-S166, P4-S168, P4-S170, P4-S186, P4-S189, P7-S019, P7-S064, P7-S065, P7-S112, P7-S113, P7-S114 | 6.1, 6.3, 6.10, 6.11, 6.13, 6.14, 9.2, 10, 14, 15 |
| 45 | SEM | `StructureExitManager.start` (L144-161) | P4 | P4-S015, P4-S017, P4-S058, P4-S183, P4-S189, P7-S009 | 6.1, 6.3, 6.12, 6.14, 9.2 |
| 46 | SEM | `StructureExitManager.stop` (L163-171) | P4 | P4-S015, P4-S017, P4-S183, P4-S189 | 6.1, 6.12, 6.14 |
| 47 | SEM | `StructureExitManager.on_1m_close` (L175-185) | P4 | P4-S016, P4-S017, P4-S020, P4-S065, P4-S169 | 6.1, 6.2, 6.3, 6.11 |
| 48 | SEM | `StructureExitManager._process_close` (L187-225) | P4 | P4-S017, P4-S020, P4-S021, P4-S032, P4-S054, P4-S058, P4-S065, P4-S148, P4-S174, P4-S177, P4-S183, P4-S186 | 6.1, 6.2, 6.3, 6.9, 6.11, 6.12, 6.13 |
| 49 | SEM | `StructureExitManager._find_open_limit_triple_trade` (L229-254) | P4 | P4-S017, P4-S022, P4-S058, P4-S074, P4-S090 | 6.1, 6.2, 6.3, 6.4 |
| 50 | SEM | `StructureExitManager._select_zone` (L256-277) | P4 | P4-S017, P4-S024, P4-S025 | 6.1, 6.2 |
| 51 | SEM | `StructureExitManager._is_confirmed_break` (L281-298) | P4 | P4-S017, P4-S021, P4-S024, P4-S028, P4-S032, P4-S054, P4-S159, P4-S162, P4-S183, P4-S186, P7-S064, P7-S067, P7-S113, P7-S114 | 6.1, 6.2, 6.3, 6.10, 6.12, 6.13, 10, 15 |
| 52 | SEM | `StructureExitManager._exit_on_break` (L300-347) | P4 | P4-S017, P4-S021, P4-S024, P4-S033, P4-S143, P4-S147, P4-S148, P4-S183, P4-S186, P4-S189, P7-S009, P7-S024 | 6.1, 6.2, 6.8, 6.9, 6.12, 6.13, 6.14, 9.2, 9.3 |
| 53 | SEM | `StructureExitManager._mark_exiting` (L349-363) | P4 | P4-S017, P4-S033, P4-S035, P4-S058, P4-S140, P4-S143, P4-S146, P4-S148, P4-S150, P4-S186, P4-S188, P4-S189, P7-S009, P7-S021, P7-S024, P7-S044, P7-S055, P7-S111, P7-S113, P7-S114 | 6.1, 6.2, 6.3, 6.8, 6.9, 6.13, 6.14, 9.2, 9.3, 9.5, 9.6, 15 |
| 54 | SEM | `StructureExitManager._cancel_trade_resting_exits` (L365-410) | P4 | P4-S017, P4-S033, P4-S037, P4-M02, P4-S070, P4-S140, P4-S143, P4-S148, P4-S150, P4-S186, P4-S188, P4-S189, P7-S014, P7-S023, P7-S045, P7-S055, P7-S111, P7-S112, P7-S114 | 6.1, 6.2, 6.3, 6.8, 6.9, 6.13, 6.14, 9.2, 9.3, 9.5, 9.6, 15 |
| 55 | SEM | `StructureExitManager._flatten_one` (L412-510) | P4 | P4-S017, P4-S033, P4-S040, P4-S044, P4-S046, P4-S051, P4-S143, P4-S147, P4-S159, P4-S166, P4-S168, P4-S185, P4-S186, P4-S187, P4-S188, P4-S189, P4-S191, P7-S014, P7-S024, P7-S035, P7-S064, P7-S098, P7-S111, P7-S112, P7-S114, P7-S115, P7-S126 | 6.1, 6.2, 6.8, 6.9, 6.10, 6.13, 6.14, 9.2, 9.3, 9.4, 9.7, 10, 15, 19 |
| 56 | SEM | `StructureExitManager._trail_sl` (L514-598) | P4 | P4-S017, P4-S021, P4-S024, P4-S054, P4-S055, P4-S058, P4-S065, P4-S070, P4-S148, P4-S150, P4-S159, P4-S161, P4-S166, P4-S170, P4-S180, P4-S183, P4-S186, P4-S189, P7-S064, P7-S067, P7-S098, P7-S112, P7-S113, P7-S114, P7-S115 | 6.1, 6.2, 6.3, 6.9, 6.10, 6.11, 6.12, 6.13, 6.14, 9.7, 10, 15 |
| 57 | SEM | `StructureExitManager._get_sl_leg` (L602-618) | P4 | P4-S017, P4-S059, P4-S070, P4-S185, P4-S186, P4-S189, P7-S111, P7-S114 | 6.1, 6.3, 6.13, 6.14, 15 |
| 58 | SEM | `StructureExitManager._broker_mis_qty` (L620-632) | P4 | P4-S017, P4-S040, P4-S041, P4-S185, P4-S186, P7-S112 | 6.1, 6.2, 6.13, 15 |
| 59 | SEM | `StructureExitManager._ltp` (L634-645) | P4 | P4-S017, P4-S040, P4-S053, P4-S062, P4-S070, P7-S100, P7-S112 | 6.1, 6.2, 6.3, 9.7, 15 |
| 60 | SEM | `StructureExitManager._tick_for` (L647-656) | P4 | P4-S017, P4-S057, P4-S069, P4-S150, P4-S159, P4-S180, P7-S097 | 6.1, 6.3, 6.9, 6.10, 6.11, 9.7 |
| 61 | SEM | `StructureExitManager._candle_ts` (L658-665) | P4 | P4-S017, P4-S183, P4-S186 | 6.1, 6.12, 6.13 |
| 62 | SEM | `StructureExitManager._now_iso` (L667-672) | P4 | P4-S017, P4-S035, P4-S148, P4-S185, P4-S186 | 6.1, 6.2, 6.9, 6.13 |
| 63 | TRM | `TGTRetryManager.__init__` (L53-98) | P2 | P2-S001, P2-S003, P2-S004, P2-S184, P2-S190, P7-S019, P7-S022, P7-S039, P7-S064, P7-S065, P7-S069, P7-S072, P7-S079, P7-S113 | 4.1, 4.8, 4.9, 9.2, 9.3, 9.4, 10, 11, 15 |
| 64 | TRM | `TGTRetryManager.start` (L102-120) | P2 | P2-S001, P2-S004, P2-S006, P2-S009, P2-S170, P2-S187, P7-S006, P7-S072, P7-S080, P7-S082, P7-S083, P7-S106 | 4.1, 4.7, 4.9, 9.1, 11, 12, 14 |
| 65 | TRM | `TGTRetryManager.stop` (L122-127) | P2 | P2-S001, P2-S004, P2-S008 | 4.1 |
| 66 | TRM | `TGTRetryManager._loop` (L129-138) | P2 | P2-S001, P2-S004, P2-S006, P2-S007, P2-S009, P2-S010, P2-S018, P2-S022, P2-S026, P2-S027, P2-S040, P2-S044, P2-S170, P7-S091 | 4.1, 4.7, 13 |
| 67 | TRM | `TGTRetryManager._record_cycle_success` (L142-162) | P2 | P2-S001, P2-S004, P2-S007, P2-S022, P2-S043, P2-S044, P7-S039, P7-S079 | 4.1, 9.4, 11 |
| 68 | TRM | `TGTRetryManager._record_cycle_failure` (L164-181) | P2 | P2-S001, P2-S004, P2-S007, P2-S042, P2-S044, P7-S039, P7-S079, P7-S091 | 4.1, 9.4, 11, 13 |
| 69 | TRM | `TGTRetryManager._crash_alert_due` (L183-192) | P2 | P2-S001, P2-S004, P2-S042 | 4.1 |
| 70 | TRM | `TGTRetryManager._fire_crash_alert` (L194-214) | P2 | P2-S001, P2-S004, P2-S042, P2-S044, P7-S093 | 4.1, 13 |
| 71 | TRM | `TGTRetryManager.health_snapshot` (L216-240) | P2 | P2-S001, P2-S004, P2-S022, P2-S045, P2-S187, P7-S079 | 4.1, 4.9, 11 |
| 72 | TRM | `TGTRetryManager._backoff_for` (L244-246) | P2 | P2-S001, P2-S004, P2-S025, P7-S049, P7-S064 | 4.1, 9.5, 10 |
| 73 | TRM | `TGTRetryManager._is_due` (L248-258) | P2 | P2-S001, P2-S004, P2-S019, P2-S023, P2-S025, P2-S026, P2-S041, P7-S049, P7-S090, P7-S091 | 4.1, 9.5, 13 |
| 74 | TRM | `TGTRetryManager.run_once` (L260-267) | P2 | P2-S001, P2-S004, P2-S007, P2-S010, P2-S039, P2-S040, P2-S043, P2-S044, P2-S046, P2-S190, P7-S034, P7-S072, P7-S077, P7-S091 | 4.1, 4.9, 9.4, 11, 13 |
| 75 | TRM | `TGTRetryManager._run_once_locked` (L269-324) | P2 | P2-S001, P2-S004, P2-S011, P2-S014, P2-S017, P2-S018, P2-S019, P2-S021, P2-S022, P2-S023, P2-S026, P2-S028, P2-S029, P2-S035, P2-S039, P2-S040, P2-S043, P2-S044, P2-S047, P2-S065, P2-S070, P2-S125, P2-S170, P2-S171, P2-S172, P2-S193, P2-S208, P7-S006, P7-S014, P7-S034, P7-S072, P7-S091, P7-S101, P7-S106, P7-S114 | 4.1, 4.2, 4.4, 4.7, 4.9, 4.12, 9.1, 9.2, 9.4, 9.7, 11, 13, 14, 15 |
| 76 | TRM | `TGTRetryManager._apply_outcome` (L326-383) | P2 | P2-S001, P2-S004, P2-S024, P2-S027, P2-S028, P2-S030, P2-S033, P2-S034, P2-S035, P2-S040, P2-S041, P2-S044, P2-S046, P2-S073, P2-S176, P2-S193, P7-S012, P7-S034, P7-S049, P7-S091 | 4.1, 4.2, 4.7, 4.9, 9.2, 9.4, 9.5, 13 |
| 77 | TRM | `TGTRetryManager._notify` (L385-394) | P2 | P2-S001, P2-S004, P2-S044, P7-S093, P7-S106 | 4.1, 13, 14 |
| 78 | SR | `_is_long` (L40-41) | P6 | P6-S001, P6-S023, P6-S039 | 8.1, 8.2 |
| 79 | SR | `adverse_entry_slip` (L44-47) | P6 | P6-S001, P6-S023, P6-S032, P6-S039, P6-S086 | 8.1, 8.2, 8.5 |
| 80 | SR | `adverse_sl_slip` (L50-54) | P6 | P6-S001, P6-S033, P6-S086 | 8.1, 8.2, 8.5 |
| 81 | SR | `favorable_tgt_slip` (L57-61) | P6 | P6-S001, P6-S033, P6-S086 | 8.1, 8.2, 8.5 |
| 82 | SR | `calc_rr_damage_pct` (L64-73) | P6 | P6-S001, P6-S035, P6-S086 | 8.1, 8.2, 8.5 |
| 83 | SR | `get_price_band` (L76-92) | P6 | P6-S001, P6-S031, P6-S036, P6-S084, P6-S085, P6-S088, P6-S109, P6-S112, P6-S140, P7-S064, P7-S106 | 8.1, 8.2, 8.5, 8.8, 8.13, 10, 14 |
| 84 | SR | `SlippageRecorder.__init__` (L103-114) | P6 | P6-S001, P6-S009, P6-S010, P6-S073, P6-S080, P6-S098, P6-S109, P6-S111, P6-S117, P6-S118, P7-S006, P7-S016, P7-S038, P7-S064, P7-S065, P7-S072, P7-S073, P7-S080, P7-S113 | 8.1, 8.4, 8.7, 8.8, 8.9, 9.1, 9.2, 9.4, 10, 11, 12, 15 |
| 85 | SR | `SlippageRecorder._on_order_filled` (L117-152) | P6 | P6-S001, P6-S009, P6-S017, P6-S018, P6-S022, P6-S023, P6-S024, P6-S025, P6-S028, P6-S073, P6-S075, P6-S080, P6-S089, P6-S090, P6-S091, P6-S096, P6-M02, P6-S116, P6-S121, P6-S125, P6-S129, P6-S139, P7-S009, P7-S028, P7-S046, P7-S054, P7-S072, P7-S091, P7-S106 | 8.1, 8.2, 8.4, 8.6, 8.9, 8.12, 9.2, 9.3, 9.5, 9.6, 11, 13, 14 |
| 86 | SR | `SlippageRecorder._record_context` (L154-182) | P6 | P6-S001, P6-S025, P6-S026, P6-S027, P6-S028, P6-S089, P6-S091, P6-M02, P6-S121, P6-S125, P6-S134, P6-S139, P7-S054, P7-S100, P7-S101, P7-S112, P7-S113 | 8.1, 8.2, 8.6, 8.9, 8.11, 8.12, 9.6, 9.7, 15 |
| 87 | SR | `SlippageRecorder._on_position_closed` (L185-192) | P6 | P6-S001, P6-S009, P6-S029, P6-S075, P6-S089, P6-S091, P6-M02, P6-S109, P6-S115, P6-S121, P6-S139, P7-S034, P7-S054, P7-S074, P7-S106 | 8.1, 8.2, 8.4, 8.6, 8.8, 8.9, 8.12, 9.4, 9.6, 11, 14 |
| 88 | SR | `SlippageRecorder.build_trade_slippage_row` (L195-244) | P6 | P6-S001, P6-S031, P6-S032, P6-S033, P6-S034, P6-S035, P6-S086, P6-S090, P6-S109, P6-S115, P6-S125, P6-S139 | 8.1, 8.2, 8.5, 8.6, 8.8, 8.9, 8.12 |
| 89 | SR | `SlippageRecorder.build_trade_slippage_row._pct` (L220-221) | P6 | P6-S001, P6-S031, P6-S034, P7-S067, P7-S113, P7-S114 | 8.1, 8.2, 10, 15 |
| 90 | SR | `SlippageRecorder._enrich_order` (L247-286) | P6 | P6-S001, P6-S019, P6-S020, P6-S096, P6-S121, P6-S139, P7-S111 | 8.1, 8.2, 8.6, 8.9, 8.12, 15 |
| 91 | SR | `SlippageRecorder._fetch_trade` (L288-299) | P6 | P6-S001, P6-S030, P6-S121, P6-S139, P7-S054, P7-S111 | 8.1, 8.2, 8.9, 8.12, 9.6, 15 |
| 92 | ST | `ShadowTracker.__init__` (L119-195) | P6 | P6-S002, P6-S003, P6-S004, P6-S005, P6-M01, P6-S040, P6-S041, P6-S063, P6-S066, P6-S070, P6-S080, P6-S097, P6-S099, P6-S106, P6-S107, P6-S108, P6-S110, P6-S113, P6-S117, P6-S119, P6-S132, P6-S138, P7-S006, P7-S019, P7-S064, P7-S065, P7-S072, P7-S073, P7-S080, P7-S091 | 8.1, 8.3, 8.4, 8.7, 8.8, 8.9, 8.10, 8.12, 9.1, 9.2, 10, 11, 12, 13 |
| 93 | ST | `ShadowTracker.set_instrument_cache` (L199-201) | P6 | P6-S002, P6-S005, P6-S041, P6-S097 | 8.1, 8.3, 8.7 |
| 94 | ST | `ShadowTracker.is_tracking` (L203-219) | P6 | P6-S002, P6-S013, P6-S041, P6-S081, P6-S083, P6-S086, P6-S088, P6-S097, P6-S100, P6-S106, P6-S116, P6-S119, P6-S120, P6-S123, P7-S006 | 8.1, 8.3, 8.5, 8.7, 8.8, 8.9, 9.1 |
| 95 | ST | `ShadowTracker.on_tick` (L221-265) | P6 | P6-S002, P6-S005, P6-S007, P6-S013, P6-S041, P6-S049, P6-S056, P6-S060, P6-S092, P6-S093, P6-S097, P6-S106, P6-S119, P6-S138, P7-S006 | 8.1, 8.3, 8.6, 8.7, 8.8, 8.9, 8.12, 9.1 |
| 96 | ST | `ShadowTracker._on_position_closed` (L269-413) | P6 | P6-S002, P6-S004, P6-S013, P6-S041, P6-S042, P6-S043, P6-S044, P6-S046, P6-S047, P6-S048, P6-S063, P6-S066, P6-S075, P6-S089, P6-S091, P6-S097, P6-S105, P6-S106, P6-S107, P6-S108, P6-M03, P6-S123, P6-S138, P6-S139, P6-S140, P7-S006, P7-S106, P7-S111 | 8.1, 8.3, 8.4, 8.6, 8.7, 8.8, 8.9, 8.12, 8.13, 9.1, 14, 15 |
| 97 | ST | `ShadowTracker._on_eod_complete` (L415-461) | P6 | P6-S002, P6-S004, P6-M01, P6-S013, P6-S041, P6-S053, P6-S056, P6-S060, P6-S061, P6-S062, P6-S063, P6-S078, P6-S080, P6-S081, P6-S092, P6-S093, P6-S097, P6-S106, P6-S116, P6-M03, P6-S119, P6-S123, P6-S138, P7-S006 | 8.1, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9, 8.12, 9.1 |
| 98 | ST | `ShadowTracker._start_simulated_inning` (L465-532) | P6 | P6-S002, P6-S013, P6-S041, P6-S047, P6-S048, P6-S053, P6-S054, P6-S055, P6-S059, P6-S070, P6-S081, P6-S089, P6-S091, P6-S092, P6-S097, P6-M03, P6-S119, P6-S123, P6-S126, P6-S132, P7-S106 | 8.1, 8.3, 8.5, 8.6, 8.7, 8.9, 8.10, 14 |
| 99 | ST | `ShadowTracker._close_inning` (L534-644) | P6 | P6-S002, P6-S013, P6-S041, P6-S053, P6-S056, P6-S057, P6-S058, P6-S059, P6-S060, P6-S062, P6-S063, P6-S081, P6-S083, P6-S086, P6-S089, P6-S091, P6-S093, P6-S097, P6-S105, P6-S107, P6-S108, P6-S114, P6-S119, P6-S123, P6-S126, P6-S138, P7-S106, P7-S111 | 8.1, 8.3, 8.5, 8.6, 8.7, 8.8, 8.9, 8.12, 14, 15 |
| 100 | ST | `ShadowTracker._compute_sl_tgt` (L648-685) | P6 | P6-S002, P6-S013, P6-S041, P6-S055, P6-S065, P6-S066, P6-S067, P6-S068, P6-S110, P6-S126, P6-S128, P6-S138 | 8.1, 8.3, 8.8, 8.9, 8.12 |
| 101 | ST | `ShadowTracker._send_alert` (L689-747) | P6 | P6-S002, P6-S013, P6-S041, P6-S046, P6-S069, P6-S110, P6-S113, P6-M03, P6-S123, P6-S126, P6-S140, P7-S111 | 8.1, 8.3, 8.8, 8.9, 8.13, 15 |
| 102 | ST | `ShadowTracker._now` (L751-755) | P6 | P6-S002, P6-S041, P6-S071, P6-S072, P6-S113 | 8.1, 8.3, 8.8 |
| 103 | ST | `ShadowTracker._today_ist` (L757-761) | P6 | P6-S002, P6-S041, P6-S071, P6-S113, P6-S123 | 8.1, 8.3, 8.8, 8.9 |
| 104 | ST | `_check_hit` (L768-800) | P6 | P6-S002, P6-S049, P6-S050, P6-S051, P6-S092, P6-S126, P6-S128, P6-S129, P6-S138 | 8.1, 8.3, 8.6, 8.9, 8.12 |
| 105 | ST | `_calc_pnl` (L803-810) | P6 | P6-S002, P6-S044, P6-S045, P6-S056, P6-S126, P6-S128 | 8.1, 8.3, 8.9 |
| 106 | ST | `_derive_sl_tgt_from_strategy` (L813-861) | P6 | P6-S002, P6-S065, P6-S066, P6-S067, P6-S068, P6-S138, P6-S140 | 8.1, 8.3, 8.12, 8.13 |
| 107 | ST | `_parse_ts` (L864-881) | P6 | P6-S002, P6-S043, P6-S045, P6-S048, P6-S071, P6-S072, P6-S123, P6-S128 | 8.1, 8.3, 8.9 |
| 108 | ST | `_make_naive` (L884-896) | P6 | P6-S002, P6-S045, P6-S056 | 8.1, 8.3 |
| 109 | CG | `CncGttPlacer.__init__` (L58-85) | P5 | P5-S002, P5-S003, P5-S020, P5-S030, P5-S088, P5-S095, P5-S096, P5-S099, P5-S102, P5-S103, P5-S104, P5-S105, P5-S106, P5-S115, P5-S118, P7-S019, P7-S022, P7-S064, P7-S065, P7-S072, P7-S097, P7-S113 | 7.1, 7.2, 7.6, 7.7, 7.8, 7.9, 7.10, 7.11, 7.13, 9.2, 9.3, 9.7, 10, 11, 15 |
| 110 | CG | `CncGttPlacer.gtt_for` (L87-89) | P5 | P5-S030, P5-S031, P5-S088, P5-S105, P5-S114, P5-S115, P7-S051 | 7.2, 7.6, 7.10, 7.11, 9.5 |
| 111 | CG | `CncGttPlacer.forget` (L91-96) | P5 | P5-S030, P5-S031, P5-S063, P5-S071, P5-S073, P5-S088, P5-S092, P5-S105, P5-S114, P5-S115, P5-S118, P7-S019, P7-S051 | 7.2, 7.5, 7.6, 7.7, 7.10, 7.11, 7.13, 9.2, 9.5 |
| 112 | CG | `CncGttPlacer.place_for_fill` (L98-164) | P5 | P5-S003, P5-S015, P5-S016, P5-S017, P5-S018, P5-S019, P5-S020, P5-S021, P5-S022, P5-S024, P5-S025, P5-S026, P5-S027, P5-S028, P5-S030, P5-S031, P5-S032, P5-S034, P5-S058, P5-S073, P5-S074, P5-S081, P5-S088, P5-S091, P5-S098, P5-S099, P5-S100, P5-S102, P5-S105, P5-S106, P5-S109, P5-S110, P5-S111, P5-S112, P5-S114, P5-S115, P5-S118, P7-S006, P7-S017, P7-S019, P7-S024, P7-S031, P7-S034, P7-S035, P7-S051, P7-S054, P7-S064, P7-S072, P7-S098, P7-S101, P7-S105, P7-S106, P7-S112, P7-S115 | 7.1, 7.2, 7.3, 7.4, 7.6, 7.7, 7.8, 7.9, 7.10, 7.11, 7.13, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 10, 11, 14, 15 |
| 113 | CG | `CncGttPlacer.hydrate_from_store` (L166-187) | P5 | P5-S004, P5-S030, P5-S031, P5-S088, P5-S091, P5-S097, P5-S101, P5-S105, P5-S108, P5-S110, P5-S114, P5-S115, P7-S006, P7-S018, P7-S019, P7-S034, P7-S080, P7-S082, P7-S113 | 7.1, 7.2, 7.6, 7.7, 7.8, 7.10, 7.11, 9.1, 9.2, 9.4, 12, 15 |
| 114 | CG | `CncGttPlacer._persist_state` (L190-227) | P5 | P5-S015, P5-S026, P5-S027, P5-S028, P5-S059, P5-S073, P5-S081, P5-S088, P5-S090, P5-S091, P5-S092, P5-S105, P5-S108, P5-S110, P5-S115, P5-S118, P7-S017, P7-S024, P7-S044, P7-S055 | 7.1, 7.2, 7.4, 7.6, 7.7, 7.10, 7.11, 7.13, 9.2, 9.3, 9.5, 9.6 |
| 115 | CG | `CncGttPlacer._safe_tick` (L229-234) | P5 | P5-S017, P5-S027, P5-S088, P5-S104, P5-S105, P5-S108, P5-S115, P7-S097, P7-S112 | 7.2, 7.6, 7.9, 7.10, 7.11, 9.7, 15 |
| 116 | CG | `CncGttPlacer._fresh_ltp` (L236-248) | P5 | P5-S021, P5-S027, P5-S037, P5-S088, P5-S105, P5-S108, P5-S109, P5-S112, P5-S115, P5-S118, P7-S054, P7-S100, P7-S101, P7-S102, P7-S112 | 7.2, 7.3, 7.6, 7.10, 7.11, 7.13, 9.6, 9.7, 15 |
| 117 | CG | `CncGttPlacer._validate_trigger_distance` (L250-262) | P5 | P5-S022, P5-S023, P5-S027, P5-S037, P5-S088, P5-S105, P5-S112, P5-S113, P5-S115, P5-S118, P7-S054, P7-S067, P7-S101 | 7.2, 7.3, 7.6, 7.10, 7.11, 7.13, 9.6, 9.7, 10 |
| 118 | CGM | `CncGttMonitor.__init__` (L58-105) | P5 | P5-S005, P5-S006, P5-S064, P5-S076, P5-S082, P5-S095, P5-S096, P5-S099, P5-S102, P5-S103, P5-S104, P5-S105, P5-S106, P7-S019, P7-S022, P7-S024, P7-S034, P7-S072, P7-S087 | 7.1, 7.5, 7.6, 7.7, 7.8, 7.9, 7.10, 9.2, 9.3, 9.4, 11, 12 |
| 119 | CGM | `CncGttMonitor.reconcile` (L108-156) | P5 | P5-S007, P5-S028, P5-S029, P5-S043, P5-S044, P5-S045, P5-S046, P5-S052, P5-S060, P5-S061, P5-S077, P5-S079, P5-M03, P5-S083, P5-S087, P5-S088, P5-M04, P5-S103, P5-S104, P5-S105, P5-S106, P5-S109, P5-S118, P7-S018, P7-S044, P7-S054, P7-S060, P7-S072, P7-S076, P7-S091, P7-S094, P7-S095 | 7.1, 7.2, 7.4, 7.6, 7.8, 7.9, 7.10, 7.13, 9.2, 9.5, 9.6, 11, 13 |
| 120 | CGM | `CncGttMonitor.adopt_orphan_gtts` (L159-253) | P5 | P5-S007, P5-S059, P5-S078, P5-S079, P5-S081, P5-S082, P5-M03, P5-S090, P5-S095, P5-S096, P5-S103, P5-S105, P5-S106, P5-S108, P5-S109, P5-S118, P5-S123, P7-S017, P7-S024, P7-S044, P7-S054, P7-S055, P7-S072, P7-S091, P7-S094, P7-S095, P7-S111, P7-S112, P7-S114, P7-S130 | 7.1, 7.4, 7.6, 7.7, 7.8, 7.9, 7.10, 7.13, 7.14, 9.2, 9.3, 9.5, 9.6, 11, 13, 15, 19 |
| 121 | CGM | `CncGttMonitor._reconstruct_from_broker_gtt` (L256-282) | P5 | P5-S079, P5-M03, P5-S103, P5-S105, P5-S108, P5-S111, P5-S113, P5-S117, P7-S090, P7-S091, P7-S095, P7-S101, P7-S133 | 7.6, 7.9, 7.10, 7.13, 9.7, 13, 19 |
| 122 | CGM | `CncGttMonitor._delivery_open_trades_by_symbol` (L284-302) | P5 | P5-S080, P5-S103, P5-S105, P5-S108, P5-S118 | 7.6, 7.9, 7.10, 7.13 |
| 123 | CGM | `CncGttMonitor._warn_adopt_once` (L304-311) | P5 | P5-S082, P5-S088, P5-S105, P5-S106, P5-S123 | 7.6, 7.10, 7.14 |
| 124 | CGM | `CncGttMonitor._orphan_sweep_and_cap` (L314-358) | P5 | P5-S044, P5-S045, P5-S052, P5-S059, P5-S077, P5-S079, P5-M03, P5-S083, P5-S085, P5-S088, P5-S103, P5-S105, P5-S109, P5-S111, P5-S118, P5-S123, P7-S111, P7-S114, P7-S130 | 7.4, 7.6, 7.9, 7.10, 7.13, 7.14, 15, 19 |
| 125 | CGM | `CncGttMonitor._announce_paper_carry_blind_spot` (L362-432) | P5 | P5-S044, P5-S065, P5-S088, P5-S105, P5-S106 | 7.4, 7.5, 7.6, 7.10 |
| 126 | CGM | `CncGttMonitor._gather` (L434-483) | P5 | P5-S044, P5-S046, P5-S047, P5-S048, P5-S049, P5-S088, P5-S096, P5-S103, P5-S105, P5-S108, P5-S109, P5-S111, P5-S117, P5-S118, P7-S054, P7-S080, P7-S091, P7-S112 | 7.4, 7.6, 7.8, 7.9, 7.10, 7.13, 9.6, 12, 13, 15 |
| 127 | CGM | `CncGttMonitor._handle_row` (L486-541) | P5 | P5-S015, P5-S024, P5-S044, P5-S045, P5-S050, P5-S051, P5-S052, P5-S053, P5-S054, P5-S055, P5-S056, P5-S057, P5-S058, P5-S059, P5-S060, P5-S062, P5-S075, P5-S076, P5-S085, P5-S088, P5-S090, P5-S092, P5-S093, P5-S099, P5-S101, P5-S103, P5-S105, P5-S111, P5-S112, P5-S113, P5-S117, P5-S118, P7-S017, P7-S018, P7-S034, P7-S059, P7-S060, P7-S087, P7-S091, P7-S111, P7-S114 | 7.1, 7.2, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 7.10, 7.13, 9.2, 9.4, 9.6, 12, 13, 15 |
| 128 | CGM | `CncGttMonitor._finalize_gtt_exit` (L544-613) | P5 | P5-S030, P5-S045, P5-S051, P5-S053, P5-S056, P5-S059, P5-S062, P5-S063, P5-S064, P5-S065, P5-S067, P5-S068, P5-S069, P5-S070, P5-S071, P5-S081, P5-S088, P5-S090, P5-S091, P5-S092, P5-S103, P5-S104, P5-S105, P5-S108, P5-S111, P5-S117, P5-S118, P7-S009, P7-S012, P7-S017, P7-S019, P7-S022, P7-S024, P7-S034, P7-S055, P7-S056, P7-S061, P7-S074, P7-S091, P7-S101, P7-S106, P7-S111 | 7.2, 7.4, 7.5, 7.6, 7.7, 7.9, 7.10, 7.13, 9.2, 9.3, 9.4, 9.6, 9.7, 11, 13, 14, 15 |
| 129 | CGM | `CncGttMonitor._reprotect` (L615-621) | P5 | P5-S053, P5-S059, P5-S072, P5-S075, P5-S088, P5-S105, P5-S118, P7-S017, P7-S059 | 7.4, 7.6, 7.10, 7.13, 9.2, 9.6 |
| 130 | CGM | `CncGttMonitor._recreate` (L623-650) | P5 | P5-S014, P5-S016, P5-S018, P5-S027, P5-S030, P5-S057, P5-S059, P5-S072, P5-S073, P5-S074, P5-S075, P5-S077, P5-S081, P5-S088, P5-S090, P5-S092, P5-S093, P5-S105, P5-S108, P5-S109, P5-S112, P5-S117, P5-S118, P7-S017, P7-S019, P7-S024, P7-S034, P7-S055, P7-S097 | 7.1, 7.2, 7.4, 7.6, 7.7, 7.10, 7.13, 9.2, 9.3, 9.4, 9.6, 9.7 |
| 131 | CGM | `CncGttMonitor._qty_mismatch` (L652-666) | P5 | P5-S045, P5-S055, P5-S060, P5-S085, P5-S086, P5-S088, P5-S090, P5-S093, P5-S105, P5-S118, P7-S017, P7-S034 | 7.4, 7.6, 7.7, 7.10, 7.13, 9.2, 9.4 |
| 132 | CGM | `CncGttMonitor._queue_preopen` (L668-673) | P5 | P5-S057, P5-S076, P5-S095, P5-S105, P5-S106, P5-S112, P7-S019, P7-S051 | 7.4, 7.6, 7.7, 7.10, 9.2, 9.5 |
| 133 | CGM | `CncGttMonitor._drain_preopen` (L675-689) | P5 | P5-S044, P5-S059, P5-S075, P5-S077, P5-S095, P5-S105, P5-S106, P5-S109, P5-S118, P7-S017, P7-S019, P7-S051 | 7.4, 7.6, 7.7, 7.10, 7.13, 9.2, 9.5 |
| 134 | CGM | `CncGttMonitor._resolve_exit_price` (L692-712) | P5 | P5-S065, P5-S103, P5-S105, P5-S108, P5-S111, P5-S117, P5-S118, P7-S054, P7-S055, P7-S100, P7-S101, P7-S102, P7-S112 | 7.5, 7.9, 7.10, 7.13, 9.6, 9.7, 15 |
| 135 | CGM | `CncGttMonitor._safe_delete_gtt` (L714-718) | P5 | P5-S056, P5-S083, P5-S085, P5-S086, P5-S105, P5-S108, P7-S112 | 7.4, 7.6, 7.10, 15 |
| 136 | CGM | `CncGttMonitor._soft_kill` (L720-728) | P5 | P5-S044, P5-S061, P5-S087, P5-S088, P5-S105, P5-S108, P5-S118, P5-S119, P7-S106 | 7.4, 7.6, 7.10, 7.13, 7.14, 14 |
| 137 | CGM | `CncGttMonitor._forensic_log` (L730-734) | P5 | P5-S089, P5-S105 | 7.6, 7.10 |
| 138 | CGM | `CncGttMonitor._forensic_log_gtt` (L736-740) | P5 | P5-S079, P5-M03, P5-S089, P5-S103, P5-S105, P7-S091 | 7.6, 7.9, 7.10, 13 |
| 139 | CGM | `CncGttMonitor._alert` (L742-750) | P5 | P5-S088, P5-S105, P5-S107, P5-S108, P5-S119, P7-S106 | 7.6, 7.10, 7.14, 14 |
| 140 | CGM | `CncGttMonitor._now` (L752-753) | P5 | P5-S089, P5-S105 | 7.6, 7.10 |

- **INV-S08** | FACT | Functions counted: 140. Covered by at least one statement: 140. Not covered: 0.

## 5. Coverage matrix B: ledger table L3 rows FH-01 to FH-38

- **INV-S09** | FACT | Each L3 row with its part (ledger Revision 3; plan annex 2), the statements that cite it by its row ID, and the STUDY sections:

| Row | Part (ledger Revision 3) | Statements citing the row | STUDY sections |
|---|---|---|---|
| FH-01 | P1 | P1-S004, P1-S005, P1-S006, P1-S008, P1-S010, P1-S013, P1-S014, P1-S016, P1-S019, P1-S020, P1-S022, P1-S025, P1-S030, P5-S014 | 3.1, 3.2, 7.1 |
| FH-02 | P4 | P4-S050, P4-S076, P4-S078, P4-S090, P4-S170, P4-S189 | 6.2, 6.4, 6.11, 6.14 |
| FH-03 | P4 | P1-S005, P1-S006, P1-S164, P4-S081, P4-S082, P4-S084, P4-S089, P4-S090, P4-S187, P4-S189 | 3.1, 3.12, 6.4, 6.13, 6.14 |
| FH-04 | P4 (studied: exit legs, D-52 D1) | P1-S157, P4-S082, P4-S084, P4-S189, P4-S192, P7-S127 | 3.8, 6.4, 6.14, 19 |
| FH-05 | P1, P3 | P1-S004, P1-S014, P1-S022, P1-S025, P1-S026, P1-S027, P1-S028, P1-S029, P1-S030, P1-S120, P1-S123, P1-S124, P1-M03, P1-S143, P1-S154, P1-S160, P3-S004, P3-S007, P3-S011, P3-S014, P3-S022, P3-S023, P3-S055, P3-S056, P3-S088, P3-S094, P3-S095, P3-S097, P3-S105, P3-S106, P5-S042 | 3.1, 3.2, 3.7, 3.10, 3.12, 5.1, 5.2, 5.3, 5.5, 5.7, 5.8, 7.3 |
| FH-06 | P1 | P1-S058, P1-S080, P1-S082, P1-S084, P1-S108, P1-S148, P1-S159, P2-S081 | 3.3, 3.4, 3.5, 3.10, 3.11, 4.3 |
| FH-07 | P1 | P1-S055, P1-S082, P1-S084, P1-S108, P1-S144, P1-S148, P4-S125 | 3.3, 3.4, 3.5, 3.10, 6.6 |
| FH-08 | P1; P5 (DELIVERY) | P1-S013, P1-S033, P1-S035, P1-S050, P1-S061, P1-S062, P1-S164, P2-M02, P2-S103, P4-S095, P5-S009, P5-S014, P5-S034, P5-S035, P5-S114, P5-S119 | 3.1, 3.3, 3.12, 4.2, 4.3, 6.5, 7.1, 7.3, 7.11, 7.14 |
| FH-09 | P1 | P1-S037, P1-S061, P1-S064, P1-S068, P1-S070, P1-S078, P1-S079, P1-S081, P1-S083, P1-S139, P1-S146, P1-S159 | 3.3, 3.9, 3.10, 3.11 |
| FH-10 | P1 | P1-S037, P1-S061, P1-S064, P1-S068, P1-S070, P1-S077, P1-S078, P1-S079, P1-S081, P1-S082, P1-S083, P1-S139, P1-S146, P1-S159, P2-S103, P2-M04 | 3.3, 3.9, 3.10, 3.11, 4.3 |
| FH-11 | P1; P2 | P1-S067, P1-S080, P1-S082, P2-S064, P2-S115, P5-S033 | 3.3, 4.2, 4.3, 7.3 |
| FH-12 | P1; P2 | P1-S071, P1-S083, P1-S131, P1-S159, P2-S058, P2-S059 | 3.3, 3.8, 3.11, 4.2 |
| FH-13 | P1 | P1-S039, P1-S082, P1-S108, P1-S131, P1-S148, P1-S159, P2-S024 | 3.3, 3.5, 3.8, 3.10, 3.11, 4.1 |
| FH-14 | P1; P2 | P1-S033, P1-S045, P1-S057, P1-S097, P2-S117 | 3.3, 3.4, 4.3 |
| FH-15 | P1 | P1-S097, P2-S117 | 3.4, 4.3 |
| FH-16 | P1 | P1-S039, P1-S091, P1-S098, P1-S099, P1-S131, P1-S162, P2-S117, P5-S040 | 3.3, 3.4, 3.8, 3.12, 4.3, 7.3 |
| FH-17 | P1; P2 | P1-S042, P1-S055, P1-S088, P1-S103, P1-S110, P1-S144, P1-S159, P2-S068, P2-S071, P2-S112, P2-S131, P2-S133, P2-S159, P2-M05, P2-S208 | 3.3, 3.4, 3.5, 3.10, 3.11, 4.2, 4.3, 4.4, 4.6, 4.9, 4.12 |
| FH-18 | P2 | P2-S009, P2-S028, P2-S029, P2-S035, P2-S047, P2-S065, P2-M02, P2-S070, P2-S073, P2-S101, P2-S102, P2-M04, P2-S125, P2-S162, P2-S166, P2-S170, P2-S171, P2-S172, P2-S173, P2-S181, P2-S193, P2-S198, P2-S202, P2-S205, P2-S208 | 4.1, 4.2, 4.3, 4.4, 4.6, 4.7, 4.8, 4.9, 4.10, 4.11, 4.12 |
| FH-19 | P2 | P2-S056, P2-S057, P2-M02 | 4.2 |
| FH-20 | P2 | P2-S057, P2-S058, P2-S064, P2-S065, P2-S066, P2-M02, P2-M05, P2-S202, P2-S208 | 4.2, 4.9, 4.10, 4.12 |
| FH-21 | P2 | P2-S077, P2-S078, P2-S083, P2-S090, P2-S177, P2-S184 | 4.3, 4.7, 4.8 |
| FH-22 | P2 | P1-S036, P2-S079, P2-S081, P2-S083, P2-S092, P2-S172, P5-S036 | 3.3, 4.3, 4.7, 7.3 |
| FH-23 | P2 | P2-S079, P2-S086, P2-S090, P2-S092, P2-S094, P2-S097, P2-M01, P2-S125, P2-S170, P2-S187, P2-S189 | 4.3, 4.4, 4.7, 4.9 |
| FH-24 | P2 | P2-S047, P2-S079, P2-S081, P2-S087, P2-S095, P2-S097, P2-M01, P2-M04, P2-S120, P2-S125, P2-S170, P2-M05, P5-S039 | 4.2, 4.3, 4.4, 4.7, 4.9, 7.3 |
| FH-25 | P2 | P1-S036, P2-S080, P2-S088 | 3.3, 4.3 |
| FH-26 | P2 (call and consequence only) | P1-S036, P1-S058, P1-S137, P2-S105, P2-S112, P2-S119, P2-S134, P5-S036, P5-S119, P5-S120 | 3.3, 3.8, 4.3, 4.4, 4.5, 7.3, 7.14 |
| FH-27 | P2 | P2-S127, P2-S128, P2-S142, P2-S153 | 4.4, 4.5 |
| FH-28 | P2 | P1-S037, P2-M04, P2-S131, P2-S162, P2-S179 | 3.3, 4.3, 4.4, 4.6, 4.8 |
| FH-29 | P2 | P1-S036, P1-S037, P1-S122, P1-S131, P2-S105, P2-M04, P2-S123, P2-S125, P2-S129, P2-S133, P2-S134, P2-S143, P2-S144, P2-S145, P2-M05, P2-S199, P5-S036, P5-S037, P5-S120 | 3.3, 3.7, 3.8, 4.3, 4.4, 4.5, 4.9, 7.3, 7.14 |
| FH-30 | P4 | P4-S077, P4-S078, P4-S080, P4-S087, P4-S092, P4-S123, P4-S131, P4-S136, P4-S175, P5-S042, P5-S120 | 6.4, 6.5, 6.6, 6.7, 6.8, 6.11, 7.3, 7.14 |
| FH-31 | P4 | P4-S110 | 6.5 |
| FH-32 | P4 | P4-S118, P4-S119, P4-S120, P4-S187 | 6.6, 6.13 |
| FH-33 | P4 | P4-S087, P4-S093, P4-S101, P4-S103, P4-S104, P4-S107, P4-S118, P4-S136, P4-S146, P4-S155, P4-S168, P4-S180, P4-S182, P4-S187, P4-S189, P5-S042, P5-S070, P5-S120 | 6.4, 6.5, 6.6, 6.8, 6.10, 6.11, 6.13, 6.14, 7.3, 7.5, 7.14 |
| FH-34 | P5 | P1-S038, P2-S109, P4-S095, P5-S036, P5-S039, P5-S040, P5-S091, P5-S114, P5-S118, P5-S119, P5-S120 | 3.3, 4.3, 6.5, 7.3, 7.7, 7.11, 7.13, 7.14 |
| FH-35 | where used (P1, P2, P4) | P1-S094, P1-S118, P1-S119, P1-S164, P2-S051, P2-S132, P2-S155, P2-S179, P2-S180, P2-S208, P4-S092, P4-S094, P4-S155, P4-S156, P4-S157, P4-S158 | 3.4, 3.7, 3.12, 4.2, 4.4, 4.5, 4.8, 4.12, 6.5, 6.10 |
| FH-36 | P1 (LIM:324, 346; OP:2872, 3166); P2 (LIM:560; OP:3565, 2715) | P1-S033, P1-S034, P1-S049, P1-S072, P1-S081, P1-M04, P1-S125, P1-S132, P1-S136, P1-S138, P1-S153, P1-S160, P2-S054, P2-S060, P2-S103, P2-S184, P2-S195, P2-S196, P2-S202, P2-S203, P2-S209, P4-S189, P5-S014, P5-M02, P5-S018, P5-S119, P6-S037, P6-S096, P7-S106 | 3.3, 3.7, 3.8, 3.9, 3.10, 3.12, 4.2, 4.3, 4.8, 4.9, 4.10, 4.13, 6.14, 7.1, 7.2, 7.14, 8.2, 8.6, 14 |
| FH-37 | P7 (cited) | P1-S117, P1-S127, P1-S129, P1-S161, P2-S177, P2-S192, P2-S209, P4-S050, P4-S077, P4-S173, P4-S175, P4-S185, P4-S189, P4-S190, P6-M02, P6-S103, P6-S137, P6-S141, P7-S004, P7-S006, P7-S019, P7-S034, P7-S037, P7-S046, P7-S055, P7-S056, P7-S060, P7-S080, P7-S087, P7-S088, P7-S106, P7-S110, P7-S114, P7-S126 | 3.6, 3.8, 3.12, 4.7, 4.9, 4.13, 6.2, 6.4, 6.11, 6.13, 6.14, 8.6, 8.7, 8.12, 8.13, 9.1, 9.2, 9.4, 9.5, 9.6, 12, 14, 15, 19 |
| FH-38 | P1 (cited, all of it; A3, B5); P3 (cited, CO:123-133: the SL that SmartTgtManager._modify_co_sl modifies; C9) | P1-S012, P1-S024, P1-S049, P1-S068, P1-S127, P1-S136, P1-S139, P1-S140, P1-S141, P1-S142, P1-S160, P1-S164, P3-S037, P4-S077, P4-M03, P4-S189, P7-S019, P7-S106 | 3.1, 3.3, 3.8, 3.9, 3.12, 5.2, 6.4, 6.14, 9.2, 14 |

- **INV-S10** | FACT | Rows: 38. Cited by at least one statement: 38. Not cited by ID: none.
