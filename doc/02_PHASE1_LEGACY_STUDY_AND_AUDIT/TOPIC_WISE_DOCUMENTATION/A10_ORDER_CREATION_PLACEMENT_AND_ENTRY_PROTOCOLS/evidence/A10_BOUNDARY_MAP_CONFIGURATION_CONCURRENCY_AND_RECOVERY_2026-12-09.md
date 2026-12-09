# A10 evidence: boundary map, configuration, concurrency and restart recovery (part P5, sections 1-5 and 7-9)

**Status:** DRAFT — evidence for the A10 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 09-Dec-2026; reviewed with the STUDY by ChatGPT at step 5 (Document 04, section 4, step 5): the first version, Revision 1 and Revision 2 not passed (M-01 to M-07), Revision 3 submitted for re-review on 2026-12-09; not approved by Rama
**Date:** 2026-12-09
**Revision history:** First version, 2026-12-09: assembled from part P5 (sections 1-5 and 7-9) of the A10 fieldwork (D-48 helper-pair method; assembly under D-49). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs (D-49 assembly rule 1). 88 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 77 as written; 10 in corrected form, marked "(corrected at check: <check reference>)", with the draft wording kept below as "Draft wording:" (P5-S009, P5-S016, P5-S023, P5-S029, P5-S032, P5-S035, P5-S038, P5-S060, P5-S068, P5-S071); 1 marked "(superseded by D-49)" (P5-S090). 7 items that the check found missing are carried as statements under their own IDs in the section they belong to, marked "(added at check)" (P5-M01, P5-M02, P5-M03, P5-M04, P5-M05, P5-M06, P5-M07). Total: 95 statements. Nothing dropped, merged or renumbered. Statements P5-S054 to P5-S057 (part section 6) are carried in evidence file A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md. Revision 2, 09-Dec-2026 16:29 (IST), after ChatGPT's step-5 re-review of 09-Dec-2026 (not passed; M-05, M-06): Status line only (M-05); nothing else changed. Revision 3, 09-Dec-2026 16:36 (IST), after ChatGPT's step-5 re-review of Revision 2, 09-Dec-2026 (not passed; M-07): resolution annotations added to P5-M06, P5-S091 and P5-S092 (original wording kept); Status line updated; nothing else changed.
**Purpose and scope:** Part P5 of the A10 STUDY fieldwork, sections 1-5 and 7-9: the A11 handoff map (pointers and boundary facts only; nothing below the Q1 (b) handoff is studied); the A12 handoff map (pointers only); the configuration keys consumed by the A10 files (consumer side; A02 owns the definitions); locks, threads, callbacks and ordering across the A10 files; restart recovery (entry side); the A10 leads of direction section 5; the intent-source inventory for the AUDIT (question 24); UNKNOWNs and points for the AUDIT. Section 6 of the part (the 140-item inherited map, P5-S054 to P5-S057) is evidence file `A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md`. Direction questions 20, 23 and 24, and section 5.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 09-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `ac941714a5b32bc8b991731e3c9097c69e6ce814` (written `ac94171`), read only.
**Related documents:** the A10 STUDY (`A10_STUDY_2026-12-09.md`); the Decision Register, D-21 (baseline), D-25 (topic document names), D-28 (topic folder names), D-44 P4 (A09/A10 boundary), D-48 (A10 opening decisions: the inherited handoff list, boundaries B1 and B2, the working method) and D-49 (Q1 (b), the post-fill carve-out, the eleven inherited exit-code items, the STUDY assembly method); the Master System Investigation Index, entries A10, A11 and A12; the Topic Completion Register, entry A10; Documents 04, 06 (section 4.2), 07 and 08; the approved A01 to A09 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A10 evidence files (listed in the STUDY, section 13).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed.
- **Governing:** Decision Register D-48 (handoff list, B1, B2, working method) and D-49 (Q1 (b), the post-fill
  carve-out of plan section 3a, the eleven items of plan section 3b, the assembly method); D-44 P4; Master System
  Investigation Index entries A10, A11 and A12; the A10 investigation direction, Revision 1; the A10 STUDY part plan,
  Revision 2 (sections 3, 3a and 3b); the approved A01 to A09 RECONCILED TOPIC RECORDS; Document 08 (method).
- **Scope of this file:** part P5 sections 1-5 and 7-9 as above (plan section 4, P5).
- **Boundaries:** A10 = the entry order up to the accepted, working or filled entry order and its handoff. All protective
  stop-loss and target placement, including the first protective orders after an entry fill, is A11's (Q1 (b)); A10
  records the handoff point only, plus the caller-side facts at the seven clamp_exit_into_band / fill-time calc_tgt_price
  calls (plan section 3a). B1: broker/order_monitor.py and its mechanics are A04's; A10 records the entry-side consequences
  of cancelling an unfilled entry. B2: exit work in orders/order_placer.py is A11's, square-off and reconciliation A12's
  (pointers only). A09 owns prices, sizing, risk and capital formulas; A04 the adapter; A03 the database; A01 main.py; A06
  signals/signal_processor.py; A02 configuration definitions (call sites, keys read and code defaults only).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
  Line references are file:line at the baseline. Committed value, code-effective value and production-effective value are
  kept apart; production-effective values and runtime behaviour without surviving evidence are UNKNOWN / NOT ESTABLISHED
  (Document 06, section 4.2). Comments, docstrings and names are intent sources, not proof of behaviour.
- **Abbreviations:** OP = orders/order_placer.py, OM = orders/order_manager.py, FEE = orders/full_entry_engine.py, CO = orders/order_protocol_co.py, LIM = orders/order_protocol_limit.py, OR = orders/order_reconciler.py, SS = core/state_store.py, CL = core/config_loader.py, yaml = config/system_config.yaml, BL = config/broker_limits.yaml.
- **No classification:** statements describe facts; points for the AUDIT are listed separately and carry no ISSUE / MATCH /
  KNOWN DEFECT classification.
- **How the check is shown:** every draft statement is followed by a line "Check (<part> CHECK <section>): <verdict> — <note>"
  copied from the checker's verdict table. A corrected statement shows the corrected text, the marker "(corrected at check:
  <reference>)", the verdict line and "Draft wording:" with the writer's text (for tables and lists, only the changed lines).
  An item the check found missing carries its check ID (Pn-Mnn) and "(added at check: ...)".
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md` (SHA-256 `0e7e609ddb63d324966a3d3d7d0923418062e51154eb0c8ae69233830fb700db`) and its check `A10_P5_CHECK.md` (SHA-256 `238938c7af3b374b6e05c87a630dae53d0b21e3e7c0e12b6f474263ce5d46dc1`)

## 1. A11 handoff map (pointers and boundary facts only)

Rule (plan Revision 2 section 3, Rama's Q1 (b); section 3a): A10 records only the handoff point, the function called, the
arguments/state passed and the entry-side state before or after. Everything below the handoff is A11's. Descriptions in the
"does" column come from the function's name and the first line of its docstring and are labelled INTERPRETATION (intent text,
not proof of behaviour). Line ranges run from the def line to the last code line before the next def (static text read).
A11 index scope terms used in the "A11 item" column are those of Master System Investigation Index entry A11
(doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md L143-150): open-position
lifecycle; stop-loss and target management; breakeven; stop-loss breach handling; structure exits; retries; CNC GTT protection;
post-entry trade state. Abbreviations: OP = orders/order_placer.py, OM = orders/order_manager.py, FEE = orders/full_entry_engine.py,
CO = orders/order_protocol_co.py, LIM = orders/order_protocol_limit.py.

### 1.1 The handoff points in the entry flow (A10 side)
- P5-S001 FACT: Protective placement is invoked from exactly three A10 entry-side handlers, each with an if/elif on
  fill_entry.order_protocol: (a) _handle_entry_fill (OP:2089-2240) at OP:2157 (LIMIT_TRIPLE -> _place_limit_triple_exits) and OP:2165
  (CO_PLUS_TGT -> _place_co_tgt_exit), with qty_filled=int(event.filled_qty), avg_fill_price=float(event.avg_fill_price),
  reason="entry_fill" (OP:2156-2171); (b) _on_order_status_changed (OP:1914-2087) at OP:2072 / OP:2080, qty_filled=event.qty_filled,
  avg_fill_price=avg_price, reason=f"partial_terminated_{status.lower()}_fallback" (OP:2071-2086), followed by `return` (OP:2087);
  (c) _on_order_partially_terminated (OP:1788-1912) at OP:1882 / OP:1890, qty_filled=qty_filled, avg_fill_price=avg_price,
  reason=f"partial_terminated_{event.reason.lower()}" (OP:1881-1896). In all three the keyword arguments are trade_id, fill_entry
  (the whole _FillEntry row: trade_id, reservation_id, symbol, qty, leg, order_protocol, direction, side, sl_price, tgt_price, intent,
  tgt_risk_reward, OP:498-503), qty_filled, avg_fill_price and reason.
  Check (P5 CHECK A): CONFIRMED — Six call sites OP:1882/1890, 2072/2080, 2157/2165 and their keyword arguments and reason strings match; _FillEntry slots OP:498-503. The status-changed site sits inside that handler's qty_filled > 0 fallback branch (return at OP:2087).
- P5-S002 FACT: Entry-side state recorded before the handoff in each handler: the OrderManager.record_entry_fill call (OP:2139-2144;
  OP:2057-2062; OP:1867-1872) runs before the protective call, and its exception is logged and swallowed (OP:2145-2150; OP:2063-2068;
  OP:1873-1878), so the protective call is reached whether or not the trade row was set OPEN. The capital calls that precede it are
  P3's subject (A09 owns the methods).
  Check (P5 CHECK A): CONFIRMED — record_entry_fill OP:1867-1872 / 2057-2062 / 2139-2144, except blocks OP:1873-1878 / 2063-2068 / 2145-2150 log and continue.
- P5-S003 FACT: There is no `else` branch after the elif in any of the three sites (OP:2156-2171, OP:2071-2086, OP:1881-1896): a
  fill_entry.order_protocol other than "LIMIT_TRIPLE" or "CO_PLUS_TGT" invokes no protective placement and writes no log at that point.
  _FillEntry validates leg (OP:520-524) but not order_protocol (P1-S036). Whether such a value can arise: P2-S061 / P2-S137 (the row
  takes place()'s local protocol value).
  Check (P5 CHECK A): CONFIRMED — No else after the elif at any site; leg validated OP:520-524, order_protocol not validated.
- P5-S004 FACT: Entry-side work after the handoff in _handle_entry_fill: BreakevenManager registration (OP:2172-2199) and
  SmartTgtManager registration (OP:2201-2240). Both are A11 subjects (index scope "breakeven", "stop-loss and target management");
  A10 records only that they follow the protective call on the same thread and that their exceptions are logged and not re-raised
  (OP:2194-2199, OP:2234-2240). The partial-fill handler sends a "PARTIAL FILL" alert after the call with the text "SL placed for
  <qty> shares" (OP:1898-1912), whatever the protective call's outcome (the call returns nothing that the handler reads).
  Check (P5 CHECK A): CONFIRMED — Breakeven block OP:2172-2199, smart-tgt block OP:2201-2240, alert OP:1898-1912 with "SL placed for {qty_filled} shares". Pointer level only (no A11 study).
- P5-S005 FACT: The protective methods' return values are not read by any of the three handlers (each call is a bare statement:
  OP:1882, 1890, 2072, 2080, 2157, 2165). Protection failure is therefore handled inside the A11 methods (pointers below), not by the
  entry flow.
  Check (P5 CHECK A): CONFIRMED — All six calls are bare statements.
- P5-S006 FACT: The fill dispatcher _on_order_filled (OP:1767-1786) sends ENTRY-leg fills to _handle_entry_fill (OP:1783-1784) and every
  other leg to _handle_exit_fill (OP:1785-1786). This dispatch is the A10/A11 split point for OrderFilled events; the dispatcher is
  P3's subject, _handle_exit_fill A11's.
  Check (P5 CHECK A): CONFIRMED — OP:1767-1786; ENTRY -> OP:1783-1784, else OP:1785-1786.

### 1.2 Call chain below the handoff (pointers; static call lines)
- P5-S007 FACT (chain): handler -> OP._place_limit_triple_exits (OP:2825-3126) -> self._engine.place_deferred_exits (OP:2897) ->
  FEE.place_deferred_exits (FEE:121-211) -> LIM.place_exits (FEE:206). handler -> OP._place_co_tgt_exit (OP:3128-3328) ->
  self._engine.place_deferred_exits (OP:3191) -> FEE.place_deferred_exits -> CO.place_exits (FEE:200). FEE.place_deferred_exits
  first routes intent "DELIVERY" with a CNC GTT placer to self._cnc_gtt.place_for_fill (FEE:150-175; orders/cnc_gtt.py, A11) and
  raises ValueError for any protocol other than the two (FEE:177-185). The retry path OP._retry_limit_triple_exits calls the same
  engine method at OP:3575. The protocol files do not call back into order_placer.py (plan section 2): CO and LIM contain no import of
  or call into it; their mentions of OrderPlacer are docstrings and comments only (for example CO:184, LIM:188, LIM:287).
  Check (P5 CHECK A): CONFIRMED — OP:2897, 3191, 3575; FEE:150-175 DELIVERY branch (place_for_fill FEE:153); ValueError FEE:179-187 (raise at FEE:184; "177-185" is a near-enough range); FEE:200 CO, FEE:206 LIM. CO/LIM mentions of OrderPlacer are docstrings/comments only (CO:33, 41, 184, 220; LIM:8, 18, 45, 48, 106, 188, 287, 312, 450, 546); no import.
- P5-S008 FACT (target-retry chain): orders/tgt_retry_manager.py:313 (A11 file) and OP:3541 (inside _retry_limit_triple_exits) call
  OP.retry_tgt_for_trade (OP:2660-2823) -> self._engine.place_deferred_tgt_only (OP:2736) -> FEE.place_deferred_tgt_only (FEE:213-236)
  -> self._limit.place_tgt_only (FEE:232; LIM:527-622). Construction of TGTRetryManager with order_placer=order_placer: main.py:3143-3146
  (P1-M04).
  Check (P5 CHECK A): CONFIRMED — tgt_retry_manager.py:313, OP:3541, OP:2736, FEE:213-236, FEE:232, LIM:527-622, main.py:3143-3146.

### 1.3 Pointer table (A11; nothing below the handoff is studied in A10)
- P5-S009 FACT (table; columns: function | file:lines | non-test caller(s) | A11 index scope term | does, per name/docstring
  first line = INTERPRETATION):
  | OP._place_limit_triple_exits | OP:2825-3126 | OP:1882, 2072, 2157 | stop-loss and target management | "place SL + TGT for a
    LIMIT_TRIPLE trade AFTER" the entry fills ("Naked-short fix (2.1)") |
  | OP._place_co_tgt_exit | OP:3128-3328 | OP:1890, 2080, 2165 | stop-loss and target management | "Place TGT for CO_PLUS_TGT AFTER
    CO ENTRY fills" (FIX-016) |
  | FEE.place_deferred_exits | FEE:121-211 | OP:2897, 3191, 3575 | stop-loss and target management; CNC GTT protection | "Place exit
    legs AFTER ENTRY fill" |
  | FEE.place_deferred_tgt_only | FEE:213-236 | OP:2736 | retries | "place ONLY the TGT LIMIT leg (LIMIT_TRIPLE)" |
  | CO.CoPlusTgtProtocol.place_exits | CO:169-255 | FEE:200 | stop-loss and target management | "Place TGT LIMIT after CO entry fills" |
  | LIM.LimitTripleProtocol.place_exits | LIM:270-525 | FEE:206 | stop-loss and target management | "place SL + TGT on exit side at
    the ACTUAL filled qty" |
  | LIM.LimitTripleProtocol.place_tgt_only | LIM:527-622 | FEE:232 | retries | "place ONLY the TGT LIMIT leg for a trade" |
  | LIM.ExitLegsResult / TgtOnlyResult | LIM:74-109 / LIM:113-133 | returned by place_exits / place_tgt_only and FEE:165-177 | stop-loss
    and target management | result records of the exit placements |
  | LIM._circuit_limits | LIM:252-268 | LIM:319, LIM:557 (exit methods only) | stop-loss and target management | "best-effort (upper,
    lower) circuit limits from a quote" (FIX-190 Bug D) |
  | OP._persist_sl_only_protected | OP:2554-2658 | OP:2962 | stop-loss and target management | "persist + track an SL-only protected
    position" (FIX-190 Bug C) |
  | OP._verify_exits_placed | OP:4213-4385 | OP:3120, 3322, 3763 | stop-loss and target management | "verify the just-placed SL/TGT exits
    landed" (Slice 1 Part B) |
  | OP._exit_price_mismatch | OP:4182-4193 (staticmethod) | OP:4211, 4287, 4313 | stop-loss and target management | "True if a placed
    exit price differs materially from the intended one" |
  | OP._explained_by_clamp | OP:4195-4211 | OP:4288, 4314 | stop-loss and target management | "True iff a price mismatch ... is FULLY
    explained by a" clamp |
  | OP.retry_tgt_for_trade | OP:2660-2823 | tgt_retry_manager.py:313; OP:3541 | retries | "attempt to place the missing TGT" |
  | OP._handle_exit_fill | OP:2275-2528 | OP:1786 | open-position lifecycle; post-entry trade state | "Close the trade and release used
    capital on SL/TGT/EOD fill" (BL-7d + BL-10a) |
  | OP._format_exit_alert | OP:2243-2273 | OP:2408 | post-entry trade state | "Pure formatter for the real-time TGT/SL exit alert" |
  | OP._finalize_cnc_gtt | OP:2530-2552 | OP:2952, 3653 | CNC GTT protection | "finalize a DELIVERY (CNC) trade whose overnight protection
    is a" GTT |
  | OP._ExitRetryParams (dataclass) | OP:454-477 | constructed OP:3387; map OP:650 | retries | "Tracks exit orders awaiting first valid
    LTP for retry" (FIX-061) |
  | OP._add_to_exit_retry | OP:3361-3429 | OP:2912 | retries | "Add exit order to retry queue and subscribe to LiveFeed" |
  | OP._on_ltp_tick_for_retry | OP:3431-3489 | registered as a LiveFeed callback at OP:3408 | retries | "Callback for LiveFeed ticks to
    retry exit placement" |
  | OP._retry_limit_triple_exits | OP:3491-3778 | OP:3489 | retries | "Retry placing SL+TGT exits after receiving first valid LTP" |
  | OP._is_ltp_validation_error | OP:3330-3359 | OP:2911, 3590 | retries | "Detect LTP validation errors from broker" |
  | OP._fire_hard_kill_for_unprotected_position | OP:3780-3815 | OP:2579, 2611, 2944, 2988, 3042, 3101, 3219, 3229, 3268, 3305, 3626,
    3647, 3702 | stop-loss breach handling / protection failure (A13 owns the kill switch) | "Escalate: a position is live with broken
    exit protection" |
  | OP._mark_trade_exiting | OP:3817-3829 | OP:3894, 3960 | post-entry trade state | "mark a trade EXITING (best-effort)" (FIX-190 Bug A) |
  | OP._cancel_trade_resting_exits | OP:3831-3858 | OP:3879 | stop-loss and target management | "cancel a trade's resting SL/TGT at the
    broker before an" emergency exit (FIX-190 Bug E) |
  | OP._emergency_market_exit | OP:3860-4024 | OP:2940, 3622, 3643 | protection failure; open-position lifecycle | "Best-effort emergency
    MARKET exit when SL placement" fails (FIX-148) |
  | OP._cancel_oco_siblings | OP:4468-4566 | OP:2434 | stop-loss and target management | "cancel any open sibling exit legs after one side
    fills" (Audit #5) |
  | OM.record_exits_verification | OM:272-287 | OP:2547, 2970, 4348 | stop-loss and target management | "persist the SL/TGT placement
    after-check verdict" |
  | OM.close_trade | OM:508-707 | OP:2370 (only non-test caller) | open-position lifecycle; post-entry trade state | "Finalize a trade on
    exit fill" (BL-10a) |
  (corrected at check: P5 CHECK A, P5-S009 (minor))
  Check (P5 CHECK A): CORRECTED (minor) — Every def range and every non-test caller line re-checked by grep and confirmed (hard-kill: 13 callers exact; close_trade: OP:2370 is the only non-test call, other hits are comments/docstrings at broker/zerodha_adapter.py:45, ops_dashboard/backend/readers/db_reader.py:1881, OR:2381). One correction: the CNC GTT ExitLegsResult return in FEE is FEE:165-177, not "FEE:162-174". The _cancel_trade_resting_exits docstring says "before an emergency flatten" (the draft paraphrases "emergency exit" outside the quote; acceptable). All "does" texts are docstring first lines, labelled INTERPRETATION; no entry goes beyond a pointer.
  Draft wording (the lines changed at check; every other line as above):
  > | LIM.ExitLegsResult / TgtOnlyResult | LIM:74-109 / LIM:113-133 | returned by place_exits / place_tgt_only and FEE:162-174 | stop-loss
- P5-S010 FACT: Same-named methods in other classes are not calls into OrderPlacer: KillSwitch._mark_trade_exiting
  (capital/kill_switch.py:1521) and KillSwitch._cancel_trade_resting_exits (kill_switch.py:1598), and
  StructureExitManager._cancel_trade_resting_exits (orders/structure_exit_manager.py:365) are defined in their own classes and called as
  self.<name> there (kill_switch.py:1805, 1814, 1858, 1874, 1898, 2064, 2127; structure_exit_manager.py:325). Pointers for A13/A11.
  Check (P5 CHECK A): CONFIRMED — kill_switch.py:1521, 1598; structure_exit_manager.py:365; callers as listed (kill_switch.py:2123 is a comment).
- P5-S011 FACT (shared helper): OP._cancel_broker_orders (OP:4576-4635; signature `(self, broker_order_ids: List[str], reason: str)`,
  no default for reason, OP:4576-4580) has one entry-side caller, _handle_placement_failure at OP:4442 (P2 studies it), and seven
  exit-side callers (OP:2608, 2753, 2776, 3038, 3267, 3698, 3856; A11 pointers). The exit-side call at OP:3267 inside
  _place_co_tgt_exit passes one argument, `self._cancel_broker_orders(broker_ids_to_cancel)` (P2-S079; checked P2 CHECK D7): pointer
  to A11 only, not investigated here.
  Check (P5 CHECK A): CONFIRMED — Signature OP:4576-4580, entry caller OP:4442, seven exit callers; OP:3267 one-argument call. Pointer only.
- P5-S012 FACT (A11 pointers held by OrderPlacer state, P1-S034/S035/S127): _LEG_TO_EXIT_REASON (OP:415-419), _PROTOCOL_TO_PRODUCT
  (OP:425-428), _TERMINAL_ORDER_STATUSES (OP:435-437), _EXIT_RETRY_TTL_SEC 180.0 (OP:450), _pending_exit_retry map and lock (OP:650-651),
  _live_feed and _ltp_callback_registered (OP:652-653), smart_tgt_manager/config, breakeven_manager, emergency_exit_buffer_pct.
  Check (P5 CHECK A): CONFIRMED — OP:415-419, 425-428, 435-437, 450, 650-653.

### 1.4 EXCLUDED from this round (plan section 3a; P3 carve-out addendum)
- P5-S013 FACT (list only): clamp_exit_into_band calls at LIM:324, LIM:346, LIM:560 — EXCLUDED (P3 carve-out addendum).
  calc_tgt_price calls at OP:2872, OP:3166, OP:3565, OP:2715 — EXCLUDED (P3 carve-out addendum).
  Check (P5 CHECK A): CONFIRMED — List only, marked "EXCLUDED (P3 carve-out addendum)", nothing more (plan section 3a).

## 2. A12 handoff map (pointers only)

Rule: square-off and reconciliation work met in the A10 files is recorded as a factual pointer for A12 (Master System
Investigation Index entry A12, L152-159: end-of-day lifecycle, MIS auto-square-off, EOD square-off, closure classification, local
and broker reconciliation, residual positions, next-session handoff). Nothing below is studied for A12.

- P5-S014 FACT (timeout-recovery list: A10 writer, A12 reader): place() writes the trade into self._timeout_recovery_queue under
  self._timeout_recovery_lock on BrokerTimeoutError (OP:1457-1463; P2-S052), after setting the trade status "UNKNOWN_IN_FLIGHT"
  (OP:1449) and keeping the reservation (no release on this route; P1 CHECK D1, P2 CHECK M02 (c)). Public accessors: get_timeout_recovery_trades (OP:757-763, returns a
  list copy of the keys under the lock) and remove_from_timeout_recovery (OP:765-771, pop under the lock). The only non-test reader is
  orders/order_reconciler.py:4179 inside OrderReconciler._recover_in_flight_entries (order_reconciler.py:4169 onward), and the only
  remover is order_reconciler.py:4259-4261 (source "timeout"). The docstring of get_timeout_recovery_trades names the reader
  "order_reconciler during CHECK_UNKNOWN_IN_FLIGHT check" (OP:758-760); the reconciler comment says the unified prepass "Replaces the old
  post-G5b _check_unknown_in_flight" (order_reconciler.py:840-841). HISTORICAL/intent text only.
  Check (P5 CHECK A): CONFIRMED — OP:1449, 1457-1463; accessors OP:757-763, 765-771; OR:4179 (in _recover_in_flight_entries, def OR:4169), remover OR:4259-4261; OP:758-760; OR:840-841. Note: the UNKNOWN_IN_FLIGHT status write failure is itself logged and swallowed (OP:1450-1454) and the queue entry is still written.
- P5-S015 FACT (wiring of that reader): _recover_in_flight_entries runs only `if self._order_placer is not None`
  (order_reconciler.py:844-845); OrderReconciler takes order_placer as an optional keyword defaulting to None (order_reconciler.py:301,
  321); the only construction in main.py (main.py:3124-3139) passes no order_placer. INTERPRETATION: on the committed wiring the
  timeout-recovery list is written by A10 but never read, and the crash (orphaned-PENDING) feed of the same prepass
  (order_reconciler.py:4185, StateStore.get_orphaned_pending_trades) is not reached either, because the whole prepass is gated on the
  placer. This is the A10 side of A04 CS-08 (inherited; not reclassified). Production wiring: UNKNOWN / NOT ESTABLISHED.
  Check (P5 CHECK A): CONFIRMED — OR:844-845 gate; OR:301/321; the only OrderReconciler construction in non-test code is main.py:3124-3139 (OR:274 is a docstring usage example) and passes no order_placer; no setter exists (grep). Crash feed OR:4185-4186 inside the gated prepass. Label split (FACT + INTERPRETATION + production UNKNOWN) correct.
- P5-S016 FACT (second reconciler reach into OrderPlacer state): OrderReconciler._already_has_live_sl falls back to
  order_placer._fill_map, taking `getattr(op, "_fill_map_lock", None)` and reading the values under it, when broker_orders_fn is
  unwired and also when the broker_orders_fn call raises ("degrade to the fallback", order_reconciler.py:3443-3446) (order_reconciler.py:3425-3466). The attribute names match OrderPlacer's (OP:646-647). On the committed wiring
  broker_orders_fn is passed (main.py:3134) and order_placer is not (P5-S015), so this fallback is not reached. Pointer for A12.
  (corrected at check: P5 CHECK A, P5-S016 (minor))
  Check (P5 CHECK A): CORRECTED (minor) — The _fill_map fallback runs when broker_orders_fn is None AND also when the broker_orders_fn call raises ("degrade to the fallback", OR:3443-3446). Conclusion unchanged: order_placer is not passed, so `op is None` and the fallback is never reached on the committed wiring (OR:3449-3450).
  Draft wording:
  > - P5-S016 FACT (second reconciler reach into OrderPlacer state): OrderReconciler._already_has_live_sl falls back to
  > order_placer._fill_map, taking `getattr(op, "_fill_map_lock", None)` and reading the values under it, only when broker_orders_fn is
  > unwired (order_reconciler.py:3425-3466). The attribute names match OrderPlacer's (OP:646-647). On the committed wiring
  > broker_orders_fn is passed (main.py:3134) and order_placer is not (P5-S015), so this fallback is not reached. Pointer for A12.
- P5-S017 FACT (EOD leg in the A10 fill map): _VALID_LEGS includes "EOD" (OP:410-411); _LEG_TO_EXIT_REASON maps EOD to
  "EOD_SQUAREOFF" (OP:415-419); the module comment says EOD "is reserved for eod_squareoff-originated tracks; it is a valid value today
  even though eod_squareoff does not currently populate _fill_map" (OP:403-404). orders/eod_squareoff.py tracks its exit orders with
  OrderMonitor.track(..., leg="EOD") (eod_squareoff.py:1314-1323, 1570, 1681) and has no reference to OrderPlacer or its _fill_map
  (grep). rehydrate_fill_map does insert EOD-leg rows found in the orders table after a restart (OP:819), so a post-restart EOD fill
  would dispatch to _handle_exit_fill (OP:1785-1786; A11/A12 pointer). Whether EOD rows reach the orders table with leg "EOD" is A12's
  subject.
  Check (P5 CHECK A): CONFIRMED — OP:403-404, 410-411, 415-419, 819; eod_squareoff.py:1314-1323 (leg="EOD" at 1322), 1570, 1681; no OrderPlacer/_fill_map reference in eod_squareoff.py.
- P5-S018 FACT (MIS auto-square-off): orders/mis_autosquareoff.py:1022-1028 mentions "order_placer._fill_map" in a comment only; no code
  reference to OrderPlacer exists in that file (grep). Pointer for A12.
  Check (P5 CHECK A): CONFIRMED — mis_autosquareoff.py:1022-1028 comment only.
- P5-S019 FACT (closure): OM.close_trade (OM:508-707) writes trades.exit_reason (comment OM:89-92: "Shadow_tracker and the EOD reports consume this
  field; unknown values collapse to \"EOD\" in shadow_tracker's reason_map"); its only non-test caller is _handle_exit_fill (OP:2370). Closure classification (orders/closure_classifier.py)
  maps legs SL/TGT/EOD to sources (closure_classifier.py:33). A11/A12 pointers; not studied.
  Check (P5 CHECK A): CONFIRMED — OM:89-91 comment; OP:2370; closure_classifier.py:33.
- P5-S020 FACT (OrderManager use by the reconciler): OM's constructor comment says standalone instances "inside reconciler" pass bus=None
  (OM:136-139); OrderManager.insert_order is called from orders/order_reconciler.py:3095, 3339, 4584 (P2-S141). A12 pointers.
  Check (P5 CHECK A): CONFIRMED — OM:131-138 docstring (draft "136-139": the bus text spans OM:134-138); OR:3095, 3339, 4584.
- P5-S021 FACT (backstop comments in A10 code that name the reconciler): smart-tgt registration failure "reconciler + manual ops as
  backstop" (OP:2240); a failed entry-failure cancel leaves the reconciler as "backstop" (P2-S073; P2-S141); the timeout route relies on
  the in-flight recovery (P1-S128). Each is an intent statement; whether the reconciler covers the case is A12's subject and, at the
  committed wiring, depends on P5-S015.
  Check (P5 CHECK A): CONFIRMED — OP:2240 comment; other references are to P1/P2 statements.
- P5-S022 FACT (not A12): the FIX-073 EOD entry cut-off in place() (OP:1073-1097, P1-S066) is an entry-side decline (A10, P1). It
  rejects new entries after the cut-off; it does not square off anything.
  Check (P5 CHECK A): CONFIRMED — OP:1073-1097; MarketWindows call OP:1077 with now_ist().

## 3. Configuration consumed by the A10 files

Consumer side only (A02 owns definitions). Committed value, code-effective value and production-effective value are kept apart;
every production-effective value is UNKNOWN / NOT ESTABLISHED (no VM evidence read). Sources: P1 section 6 (P1-S087 to P1-S099) with
P1 CHECK corrections (S091), P2 section 9 (P2-S107 to P2-S112) with P2 CHECK corrections (S108), plus this part's own read of
orders/order_manager.py, orders/entry_engine.py, orders/full_entry_engine.py, orders/order_protocol_co.py and
orders/order_protocol_limit.py. Abbreviations: yaml = config/system_config.yaml; CL = core/config_loader.py; BL = config/broker_limits.yaml.

- P5-S023 FACT (consolidated table; columns: key | A10 reader (file:line) | A10 code default / fallback | schema default (CL) |
  committed value | main.py passes it? | statements):
  | entry_gate.slippage_buffer | OP:630, used OP:910/913 | 2.0 (OP:579) | required, none (CL:1803) | 2.0 (yaml:649) | yes,
    main.py:3074 | P1-S087 |
  | entry_gate.max_entry_slippage_pct | OP:670, used OP:388, 1119, 1124-1128 | 1.0 (OP:586) | 1.0 (CL:1804) | 1.0 (yaml:655) | yes,
    main.py:3075 | P1-S088 |
  | entry_gate.min_effective_rr | OP:685, used OP:938-945 | 0.0 (OP:592) | 1.0 (CL:1808) | 1.0 (yaml:659) | yes, main.py:3083 |
    P1-S089 |
  | entry_gate.slippage_control.* (enabled, mode, max_slippage_fraction, absolute_cap_rs, tiers, default_max_slippage_rs,
    also_apply_pct_check, hard_max_slippage_rs, overrides.*) | OP:673-677, 983-991, 1112-1121, 264-265, 345-361, 387 | object None ->
    legacy flat % guard; getattr fallbacks enabled False, mode "sl_fraction"/"", max_slippage_fraction 0.22, tiers [], overrides None,
    also_apply_pct_check True; other sub-keys read without fallback | CL:1765-1784 (enabled False, mode "sl_fraction", 0.22, 5.0, [],
    2.0, True, 10.0) | yaml:668-706 (enabled true, sl_fraction, 0.22, 5.00, 10.0, true, 2.00, four tiers, override maps all {}) | yes,
    main.py:3076 | P1-S090 |
  | slippage_bands | OP:680, used OP:989 | [] (OP:680) | default_factory = the six committed labels (CL:2027-2029; P1 CHECK S091) |
    six labels (yaml:712-718) | yes, main.py:3077 | P1-S091 |
  | broker_limits rate_limit_backoff.max_placer_retries | OP:626-628, used OP:1316 | RateLimitBackoffConfig() if None | 3, validator
    >= 0 (CL:2205, 2226-2233) | 3 (BL:38) | yes, main.py:3073 | P1-S092, P2-S107 |
  | risk.sector_unknown_alert_pct | OP:640, used OP:740 | 0.20 (OP:595) | 0.20 (CL:816; validator CL:876-880) | 0.20 (yaml:323) | yes,
    main.py:3086 | P1-S093 |
  | system.smart_tgt.enabled | OP:1746-1750 (alert wording only, getattr fallback False); OP:2204-2208 tests only that the config
    object is not None, not .enabled | none for the object (None, OP:576) | required, none (CL:1687) | true (yaml:642) | yes, main.py:3072
    (whole smart_tgt object) | P2-S108 (as corrected), P1-S095 |
  | system.smart_tgt.trigger_pct / step_pct | OP:2230-2231 (SmartTgtManager.register_trade arguments, after the protective handoff;
    A11 subject) | none (attribute read without fallback) | required, validator 0 < v < 1 (CL:1688-1689, 1693-1700) | 0.005 / 0.003
    (yaml:643-644) | yes, inside the smart_tgt object | this part |
  | system.capital.sl_limit_offset_pct | LIM:157 (constructor; stored LIM:167; exit legs only, A11) | DEFAULT_SL_LIMIT_OFFSET_PCT 0.005
    (orders/price_math.py:159) | 0.005, validator 0 <= v < 0.10 (CL:346, 357-362) | 0.005 (yaml:204) | yes, main.py:3021 (also to
    CncGttPlacer as gtt_tgt_limit_offset_pct, main.py:3030) | P2-S109 |
  | system.capital.emergency_exit_buffer_pct | OP:624, used OP:3905 (_emergency_market_exit, A11) | EMERGENCY_EXIT_BUFFER_PCT 0.01
    (price_math.py:124) | 0.01, validator (CL:351, 374-379) | 0.01 (yaml:206) | yes, main.py:3084 | P1-S095 |
  | system.mis_filter.ttl_days | not read by A10 code; used to build the MisLearnedBlocklist passed as mis_blocklist (main.py:3055-3059,
    3085) | n/a (OP: mis_blocklist None = inert) | 1, validator >= 1 (CL:443-449) | 1 (yaml:181) | yes (indirectly) | P1-S095, P2-M05 |
  | system.capital.gtt_sl_limit_offset_pct; system.delivery_enabled | not read by A10 code; passed to CncGttPlacer, which is passed into
    FullEntryEngine (main.py:3027-3045) and used only by place_deferred_exits' DELIVERY branch (FEE:150-175, A11) | n/a | 0.03 (CL:350);
    False (CL:2037) | 0.03 (yaml:205); true (yaml:155) | yes | this part (pointer) |
  | entry_gate.liquidity_check_enabled | no reader reaches OrderPlacer; constructor param OP:589, used OP:4075 | False (OP:589) | True
    (CL:1807) | true (yaml:658) | NO | P1-S045, S046, S094 |
  | entry_gate.max_spread_pct | no reader reaches OrderPlacer; constructor param, stored OP:683, read OP:4073, used OP:4097-4098 | 0.5 (OP:590) | 0.5 (CL:1805) | 0.5
    (yaml:656) | NO | P1-S046, S094 |
  | entry_gate.min_depth_qty | no reader reaches OrderPlacer; constructor param, stored OP:684, read OP:4074, used in the depth test of _check_liquidity | 500 (OP:591) | 500 (CL:1806) |
    500 (yaml:657) | NO | P1-S046, S094 |
  | risk.price_drift_threshold | no reader reaches OrderPlacer; constructor param OP:585, stored OP:668, read OP:1207 (`drift_threshold = self._price_drift_threshold`), compared OP:1209 (OP:1204 computes drift_pct and does not read the key) | 0.005 (OP:585) | 0.005
    (CL:807) | 0.005 (yaml:325) | NO | P1-S045, S046, S094 |
  | (no key) rr_ratio | OP:571, used OP:4389 (_compute_tgt) and as the fill-time fallback (P3) | 2.0 | n/a | n/a | NO | P1-S096 |
  | (no key) OrderPlacer.default_order_protocol | OP:572, OP:617, used OP:961 | "LIMIT_TRIPLE" | n/a | n/a | NO | P1-S055, P2-S110 |
  | (no key) FullEntryEngine.default_protocol | FEE:61 | "LIMIT_TRIPLE" | n/a | n/a | NO (main.py:3040-3045) | P2-S110 |
  | (no key) breakeven_manager | OP:577 | None | n/a | n/a | NO | P1-S096 |
  | strategy order_protocol | no strategy-attribute reader in the A10 files (P1-S099, P2-S018) | n/a | required, CO_PLUS_TGT or
    LIMIT_TRIPLE (strategies/schema.py:60, 161-166) | 13 of 16 files CO_PLUS_TGT, 3 LIMIT_TRIPLE | not passed by any caller | P1-S099,
    P2-S016 to S021 |
  | strategy trailing_sl_enabled, trailing_sl_breakeven_trigger_pct, trailing_sl_partial_lock_trigger_pct,
    trailing_sl_partial_lock_sl_pct | OP:2176-2190 via getattr(fill_entry, "strategy_obj", None) | getattr fallbacks None / False |
    False, 60.0, 80.0, 40.0 (strategies/schema.py:105-108) | no committed strategy file sets any trailing_sl_* key (grep of
    config/strategies/) | n/a | this part, P5-S024 |
  | strategy intent, direction, tgt_risk_reward, tgt_method, tgt_pct, pullback_wait_enabled | read by the A06 caller, not by A10 code
    (P1-S098) | getattr default None for tgt_risk_reward (SP:1459, 2265, 2560) | strategies/schema.py | per file | n/a | P1-S098 |
  (corrected at check: P5 CHECK A, P5-S023 (minor); D2)
  Check (P5 CHECK A): CORRECTED (minor) — Every committed value (yaml/BL lines), schema default (CL lines) and main.py wiring line re-checked and confirmed (main.py:3072-3077, 3083-3086; 3021, 3030; 3040-3045; 3055-3059). Corrections: (a) risk.price_drift_threshold is stored at OP:668 and read at OP:1207 (`drift_threshold = self._price_drift_threshold`), compared at OP:1209; OP:1204 computes drift_pct and does not read the key. (b) liquidity spread/depth are stored at OP:683-684 and read at OP:4073-4074 (used OP:4097-4098 and in the depth test). (c) slippage_bands schema default is CL:2027-2029 (confirmed). No production value stated as known.
  Draft wording (the lines changed at check; every other line as above):
  > | entry_gate.max_spread_pct | no reader reaches OrderPlacer; constructor param, used OP:4097-4098 | 0.5 (OP:590) | 0.5 (CL:1805) | 0.5
  > | entry_gate.min_depth_qty | no reader reaches OrderPlacer; constructor param, used in _check_liquidity | 500 (OP:591) | 500 (CL:1806) |
  > | risk.price_drift_threshold | no reader reaches OrderPlacer; constructor param OP:585, used OP:1204, 1209 | 0.005 (OP:585) | 0.005
- P5-S024 FACT (the trailing_sl_* guard): the BreakevenManager registration in _handle_entry_fill runs only when
  fill_entry.order_protocol == "LIMIT_TRIPLE", self._breakeven_manager is not None, getattr(fill_entry, "strategy_obj", None) is not
  None and the strategy's trailing_sl_enabled is true (OP:2174-2179). _FillEntry declares __slots__ without strategy_obj (OP:498-503) and
  no non-test code assigns or reads strategy_obj outside OP:2177-2183 (grep), so getattr returns None; in addition main.py does not pass
  breakeven_manager (P1-S045) and orders/breakeven_manager.py:395-397 states "main.py never constructs a BreakevenManager, so
  order_placer's reference is always None". INTERPRETATION: on the baseline code and wiring the guard cannot be satisfied by either
  condition. This is the A10 caller-side fact for the A02 lead (section 7); BreakevenManager behaviour is A11's.
  Check (P5 CHECK A): CONFIRMED — OP:2174-2179; __slots__ OP:498-503 (no strategy_obj, so the attribute cannot even be assigned); strategy_obj on a fill entry appears only at OP:2177-2183 in non-test code; breakeven_manager.py:395-397 quoted correctly; no committed strategy file sets trailing_sl_* (grep). FACT/INTERPRETATION split correct.
- P5-S025 FACT: orders/order_manager.py, orders/entry_engine.py and orders/order_protocol_co.py read no configuration key, environment
  variable or configuration file (grep for config, cfg, environ, getenv, yaml: no hits other than comments). orders/full_entry_engine.py
  has only the code default default_protocol (FEE:61). orders/order_protocol_limit.py reads only its constructor argument
  sl_limit_offset_pct (LIM:157, 167).
  Check (P5 CHECK A): CONFIRMED — Only hit is the CO:112 comment.
- P5-S026 FACT (summary of the wiring gap): of the OrderPlacer constructor parameters, seven are not passed by main.py:3061-3087
  (rr_ratio, default_order_protocol, breakeven_manager, price_drift_threshold, liquidity_check_enabled, liquidity_max_spread_pct,
  liquidity_min_depth_qty; P1 CHECK D5). Four of these have configuration keys (P1-S046); three have none (P1-S096). Code-effective
  values on the committed files: liquidity check off (committed true); drift threshold, spread and depth equal to the committed values only
  because the defaults coincide; protocol LIMIT_TRIPLE for every entry.
  Check (P5 CHECK A): CONFIRMED — Seven unpassed parameters (constructor OP:562-596 vs main.py:3061-3087).
- P5-S027 UNKNOWN / NOT ESTABLISHED: the production-effective value of every key in P5-S023, whether production ran the committed
  main.py wiring, and which strategy files were enabled in production.
  Check (P5 CHECK A): CONFIRMED — Correct UNKNOWN label.
- P5-M04 (configuration table, P5-S023): trading_hours.eod_entry_cutoff (committed "15:15", config/system_config.yaml:48; schema core/config_loader.py:90, required, validated L145-171) reaches A10 code indirectly through MarketWindows (main.py:2320-2329, eod_entry_cutoff at main.py:2326; passed as market_windows, main.py:3082) and is read at OP:1077 via is_past_eod_entry_cutoff (core/market_windows.py:177-190). Indirect keys of the same kind (mis_filter.ttl_days, gtt_sl_limit_offset_pct, delivery_enabled) are in the table; this one is not. FACT.
  (added at check: P5 CHECK section B)
- P5-M05 (configuration table, P5-S023): system.product_map (config/system_config.yaml:157) reaches A10 code through ProductResolver (main.py:2349; passed as product_resolver, main.py:3070) and decides the product written on the entry orders rows (OP:4661, P2-S089). Not in the table. FACT.
  (added at check: P5 CHECK section B)
- P5-M06 (configuration table, assembly): P3 section 10 (P3 draft L588-610) lists the order-monitor timeout keys whose entry-side consequences A10 records under B1 (fill_timeout_sec yaml:194, partial_fill_timeout_minutes yaml:739, force_close_time yaml:740, entry_gate.min_pending_rr). The consolidated table should take them in at assembly (P3 was not available to the writer). OPEN QUESTION for Claude (assembly).
  (added at check: P5 CHECK section B)
  Resolution at assembly (resolved, not open): the four keys (fill_timeout_sec, partial_fill_timeout_minutes, force_close_time,
  entry_gate.min_pending_rr) were added to the consolidated configuration table in the STUDY, section 7; their committed values were
  confirmed at the baseline by the assembly check (yaml:194, 739, 740, 660). Annotation added at Claude's independent check (ChatGPT's step-5 re-review of Revision 2, 09-Dec-2026 (not passed; M-07), M-07).

## 4. Concurrency across the A10 files

Static facts only; runtime interleavings are UNKNOWN / NOT ESTABLISHED throughout (no logs, thread dumps or VM evidence read).

### 4.1 Locks in the A10 files
- P5-S028 FACT: Three locks exist, all in OrderPlacer.__init__, all threading.Lock (non-reentrant), all in-memory:
  (a) _fill_map_lock (OP:647) guarding _fill_map (OP:646). Uses: rehydrate_fill_map OP:813 (whole insert loop); place() registration
  OP:1589, 1629, 1654 (inserts) and OP:1693 (cleanup pops); _on_order_filled OP:1775 (get, not pop); _on_order_partially_terminated
  OP:1810 (pop); _on_order_status_changed OP:1943 (pop); _handle_entry_fill OP:2099 (pop, result ignored); _handle_exit_fill OP:2295;
  A11 methods OP:2633, 2785, 3049, 3070, 3277, 3707, 3728, 3976. The lock is held only around the dict operation in every use; no
  broker call, DB call or other lock acquisition happens while it is held in the A10-side uses (OP:813-833 builds _FillEntry objects
  under it).
  (b) _timeout_recovery_lock (OP:659) guarding _timeout_recovery_queue (OP:658). Uses: get_timeout_recovery_trades OP:762,
  remove_from_timeout_recovery OP:770, place() BrokerTimeoutError route OP:1457.
  (c) _pending_exit_retry_lock (OP:651) guarding _pending_exit_retry (OP:650): A11 pointer (uses OP:3386, 3444, 3594).
  Check (P5 CHECK A): CONFIRMED — Lock lines OP:647, 651, 659; every acquisition site listed matches grep (OP:762, 770, 813, 1457, 1589, 1629, 1654, 1693, 1775, 1810, 1943, 2099, 2295, 2633, 2785, 3049, 3070, 3277, 3386, 3444, 3594, 3707, 3728, 3976). Held only around dict operations at the A10-side sites.
- P5-S029 FACT: orders/order_manager.py, orders/entry_engine.py, orders/full_entry_engine.py, orders/order_protocol_co.py and
  orders/order_protocol_limit.py define no lock and start no thread (grep for lock/thread: only the words "Locked Design Decisions" in
  module docstrings). OrderManager's multi-row atomicity relies on StateStore.transaction (A03; P2-S143); its docstrings forbid callers
  from wrapping insert_orders_atomic in an outer transaction block: "nested transactions are NOT supported -- callers must not wrap
  this method in their own transaction block" (OM:38-40, OM:355-356; StateStore.transaction docstring SS:517-519 "Nested
  transactions are NOT supported").
  (corrected at check: P5 CHECK A, P5-S029; D3)
  Check (P5 CHECK A): CORRECTED — No lock/thread in the five files (only "Locked Design Decisions"): confirmed. But OM:38-40 and OM:355-356 say the opposite of the draft: "nested transactions are NOT supported -- callers must not wrap this method in their own transaction block" (insert_orders_atomic; StateStore.transaction docstring SS:517-519 "Nested transactions are NOT supported"). Correct text: OrderManager's multi-row atomicity relies on StateStore.transaction (A03), and its docstrings forbid callers from wrapping insert_orders_atomic in an outer transaction block.
  Draft wording:
  > - P5-S029 FACT: orders/order_manager.py, orders/entry_engine.py, orders/full_entry_engine.py, orders/order_protocol_co.py and
  > orders/order_protocol_limit.py define no lock and start no thread (grep for lock/thread: only the words "Locked Design Decisions" in
  > module docstrings). OrderManager's multi-row atomicity relies on StateStore.transaction (A03; P2-S143); OM:40 and OM:356 state that
  > callers may wrap methods in their own transaction block.
- P5-S030 FACT: place() takes no lock of its own across its body (P1-M07); it takes _timeout_recovery_lock and _fill_map_lock only for
  the dict writes named above. The caller's approve+reserve atomicity uses fm.portfolio_lock on the caller side, released before place()
  is called (P1-M07; SP:1307, 2138, 2474). Unlocked shared state in OrderPlacer: the sector data-quality counters updated by
  _track_sector_dq (OP:730-755; P1-S123) and the _ltp_callback_registered flag (OP:653, set at OP:3407-3409 without a lock; A11 pointer).
  Check (P5 CHECK A): CONFIRMED — place() body takes only the two dict locks; _track_sector_dq OP:730-755 unlocked; flag OP:3407-3409 unlocked; caller lock SP:1307, 2138, 2474.
- P5-S031 FACT (intent text): OP8 "Thread-safe: _fill_map guarded by threading.Lock" (OP:30); the _on_order_filled docstring "Called
  from order_monitor's poll thread; must be thread-safe (OP8)" (OP:1771-1772); the _on_order_partially_terminated docstring
  "Idempotency: pops from _fill_map atomically, so OrderPartiallyTerminated and OrderFilled cannot double-process" (OP:1806-1807).
  Check (P5 CHECK A): CONFIRMED — OP:30, OP:1771-1772, OP:1806-1807 quoted correctly (intent text).

### 4.2 Thread and callback contexts that enter A10 code
- P5-S032 FACT (into place()): (1) the SignalProcessor worker pool "sp-worker", ThreadPoolExecutor(max_workers=worker_count)
  (signal_processor.py:310-313; worker_count from sp_cfg.worker_count, main.py:3590; route 1); (2) the two-worker "gate-release" pool
  (main.py:865-867; route 2); (3) the RetestMonitor poll thread (screening/retest_monitor.py: the on_confirm call into SignalProcessor.continue_from_retest is at L187, L189 is the error log;
  route 3; not constructed at the committed
  configuration, P1 CHECK D4); (4) the allocator worker calling admit_prepared (main.py:3644; route 1; shadow at the committed
  configuration). Source: P1-M07 and P1 CHECK D4. Several place() calls can therefore run at once for different signals.
  (corrected at check: P5 CHECK A, P5-S032 (minor))
  Check (P5 CHECK A): CORRECTED (minor) — signal_processor.py:310-313 and main.py:3590, main.py:865-867, main.py:3644 confirmed. The RetestMonitor file is screening/retest_monitor.py (the on_confirm call into SignalProcessor.continue_from_retest is at L187; L189 is the error log).
  Draft wording:
  > - P5-S032 FACT (into place()): (1) the SignalProcessor worker pool "sp-worker", ThreadPoolExecutor(max_workers=worker_count)
  > (signal_processor.py:310-313; worker_count from sp_cfg.worker_count, main.py:3590; route 1); (2) the two-worker "gate-release" pool
  > (main.py:865-867; route 2); (3) the RetestMonitor poll thread (retest_monitor.py:189; route 3; not constructed at the committed
  > configuration, P1 CHECK D4); (4) the allocator worker calling admit_prepared (main.py:3644; route 1; shadow at the committed
  > configuration). Source: P1-M07 and P1 CHECK D4. Several place() calls can therefore run at once for different signals.
- P5-S033 FACT (event-bus delivery into the handlers): OrderPlacer subscribes its three handlers without async_dispatch (OP:693, 697,
  700), and OrderManager subscribes _on_order_status_changed the same way when given a bus (OM:143-144; main.py:3049 passes event_bus). EventBus.publish invokes synchronous
  subscribers "in the caller's thread", in subscription order, calls every subscriber even if one raises, then raises
  EventDispatchError to the publisher if any failed (core/events.py:300-340; subscribe :268-297). In live mode the publishers of OrderFilled,
  OrderPartiallyTerminated and OrderStatusChanged are in broker/order_monitor.py (L1000, L1038, L1334); the monitor's poll thread is
  started at order_monitor.py:503-508 (loop L594). A paper-mode publisher of OrderFilled exists at broker/zerodha_adapter.py:2394
  (source_module "zerodha_adapter_paper"); not studied (live-only project). Whether every live publication happens on the poll thread
  is A04's subject: UNKNOWN / NOT ESTABLISHED here.
  Check (P5 CHECK A): CONFIRMED — OP:693, 697, 700; OM:143-144; main.py:3049; events.py subscribe L268, publish L300 to the EventDispatchError raise (~L339-340); publishers order_monitor.py:999-1000, 1037-1038, 1334 (in _handle_complete, _handle_terminal, _safe_transition); thread L508, loop L594; paper publisher zerodha_adapter.py:2393-2394. A non-test grep finds no other publisher of the three events. Thread question correctly left UNKNOWN (A04).
- P5-S034 FACT (consequence for the handoff): because the handlers are synchronous, the entry-fill work, the protective handoff
  (P5-S001) and the A11 protective methods below it (broker calls, retries, emergency exit, hard kill) all run on the publishing thread
  before publish() returns to the monitor. INTERPRETATION: the monitor's next poll step for other orders waits for that work. Duration at
  runtime: UNKNOWN / NOT ESTABLISHED.
  Check (P5 CHECK A): CONFIRMED — Follows from synchronous subscription; INTERPRETATION and UNKNOWN labels correct.
- P5-S035 FACT (subscription order for OrderStatusChanged): OrderManager is constructed at main.py:3046-3050 and OrderPlacer at
  main.py:3061-3087, so OrderManager's handler (orders-row status write, OM:148-173) is registered first and runs before
  OrderPlacer._on_order_status_changed for the same event (events.py subscribe appends; publish iterates in order). OM's handler swallows
  its own exceptions (OM:164-171, except at OM:164).
  (corrected at check: P5 CHECK A, P5-S035 (minor))
  Check (P5 CHECK A): CORRECTED (minor) — Order of construction confirmed. OM's handler swallows at OM:164-171 (except at OM:164), not "OM:169-173" (OM:173 is the next section comment).
  Draft wording:
  > - P5-S035 FACT (subscription order for OrderStatusChanged): OrderManager is constructed at main.py:3046-3050 and OrderPlacer at
  > main.py:3061-3087, so OrderManager's handler (orders-row status write, OM:148-173) is registered first and runs before
  > OrderPlacer._on_order_status_changed for the same event (events.py subscribe appends; publish iterates in order). OM's handler swallows
  > its own exceptions (OM:169-173).
- P5-S036 FACT (A11 contexts, pointers): the LiveFeed tick callback _on_ltp_tick_for_retry registered at OP:3408 (data/live_feed.py:211 register_callback; the calling
  thread is not studied);
  TGTRetryManager calling retry_tgt_for_trade (tgt_retry_manager.py:313; started main.py:3977); both take OrderPlacer locks
  (_pending_exit_retry_lock; _fill_map_lock at OP:2785). Not studied.
  Check (P5 CHECK A): CONFIRMED — OP:3408; live_feed.py:211; tgt_retry_manager.py:313; main.py:3977; OP:2785. Pointer only.
- P5-S037 FACT (A12 context, unwired): the OrderReconciler thread (started main.py:3961) would call get_timeout_recovery_trades /
  remove_from_timeout_recovery and read _fill_map under _fill_map_lock (order_reconciler.py:4179, 4261, 3449-3462) only if built with
  the placer; it is not (P5-S015, P5-S016).
  Check (P5 CHECK A): CONFIRMED — main.py:3961; OR:4179, 4261, 3449-3462.
- P5-S038 FACT (startup, main thread): rehydrate_fill_map runs at main.py:3955, after order_monitor.rehydrate_from_store (main.py:3952) and
  the synchronous reconcile_once (main.py:3880), and before order_monitor.start() (main.py:3960), order_reconciler.start() (3961),
  signal_processor.start() (3974) and tgt_retry_manager.start() (3977). INTERPRETATION: at the committed configuration no thread that can call place() is started before rehydrate_fill_map; with
  enforce mode or the V2 retest path on, the allocator worker and the RetestMonitor thread are started earlier (main.py:3651,
  3797); runtime UNKNOWN / NOT ESTABLISHED (live_feed.connect() at main.py:3947 precedes it, but the LiveFeed callback into OrderPlacer is registered only by the A11
  exit-retry path, OP:3408).
  (corrected at check: P5 CHECK A, P5-S038; P5-M07)
  Check (P5 CHECK A): CORRECTED — Order main.py:2815 -> 3880 -> 3952 -> 3955 -> 3960/3961/3974/3977 and live_feed.connect() at 3947 confirmed. But the INTERPRETATION "none of the A10-entering threads of P5-S032 to P5-S037 has been started" is true only at the committed configuration: in code, main.py starts portfolio_allocator (main.py:3651, whenever allocator_mode != "off"; committed "shadow", yaml:565, which per P1 CHECK D4 never places) and retest_monitor (main.py:3797, inside the V2 retest block; not constructed at the committed configuration per P1 CHECK D4) before main.py:3955. Correct wording: at the committed configuration no thread that can call place() is started before rehydrate_fill_map; with enforce mode or the V2 retest path on, the allocator worker and the RetestMonitor thread are started earlier (main.py:3651, 3797). Runtime UNKNOWN.
  Draft wording:
  > - P5-S038 FACT (startup, main thread): rehydrate_fill_map runs at main.py:3955, after order_monitor.rehydrate_from_store (main.py:3952) and
  > the synchronous reconcile_once (main.py:3880), and before order_monitor.start() (main.py:3960), order_reconciler.start() (3961),
  > signal_processor.start() (3974) and tgt_retry_manager.start() (3977). INTERPRETATION: none of the A10-entering threads of P5-S032 to P5-S037 has been started by main.py when the fill map is
  > rehydrated (live_feed.connect() at main.py:3947 precedes it, but the LiveFeed callback into OrderPlacer is registered only by the A11
  > exit-retry path, OP:3408).
- P5-M01 (concurrency, section 4.2; completeness of subscribers): a non-test grep of `.subscribe(` finds exactly two OrderStatusChanged subscribers (OM:144, OP:700), so P5-S035's order is complete and P3-S012's "other subscribers ... not inventoried" is answered: none. OrderFilled has a second, asynchronous subscriber, orders/slippage_recorder.py:113 (`async_dispatch=True`, own single-thread executor, submitted before the synchronous subscribers run, core/events.py:317-319); it is not A10 code (pointer), but it is another thread context that receives the same fill event. FACT.
  (added at check: P5 CHECK section B)
- P5-M07 (concurrency, P5-S038): see the CORRECTED verdict: portfolio_allocator.start() (main.py:3651) and retest_monitor.start() (main.py:3797) precede rehydrate_fill_map (main.py:3955) whenever those components are constructed. FACT; consequence at committed configuration: none (allocator "shadow" never places, retest not constructed; P1 CHECK D4).
  (added at check: P5 CHECK section B)

### 4.3 Where two contexts can touch the same trade, fill-map entry or reservation (code facts; interleaving UNKNOWN)
- P5-S039 FACT (place() thread vs poll thread, same entry order): place() inserts the _FillEntry before calling order_monitor.track()
  for each leg (OP-AR1, OP:163-168; P2-S060), so a fill can be discovered by the monitor only after the fill-map row exists. The module
  docstring states the residual "fill arrives before _fill_map populated" race is "NOT addressed" and "Not production-reachable" (OP-EF2d,
  OP:200-206). The orders row is inserted before the fill-map row and track() (P2-S091).
  Check (P5 CHECK A): CONFIRMED — OP:163-168 (OP-AR1), OP:200-206 (OP-EF2d), OP:1583-1609 insert-then-track.
- P5-S040 FACT (registration-failure cleanup vs fill): on an exception in the registration block, place() pops the fill-map rows it
  inserted, untracks tracked legs and calls _handle_placement_failure (cancel, trade FAILED, reservation release) on the place() thread
  (P2-S064; OP-EF2a OP:176-190). If the monitor had already delivered a fill for a tracked leg, _handle_entry_fill on the poll thread
  would have popped the row and run the entry-fill work (OP:2099-2100). The code has no shared flag or lock that orders these two paths
  beyond the per-operation _fill_map_lock. Occurrence: UNKNOWN / NOT ESTABLISHED (OP-EF2c calls the trigger "near-impossible", OP:196-199).
  Check (P5 CHECK A): CONFIRMED — OP-EF2a OP:176-188, cleanup OP:1689-1700, OP-EF2c OP:195-199; OP:2099-2100.
- P5-S041 FACT (get-then-pop in the fill dispatcher): _on_order_filled reads the row with .get() under the lock (OP:1775-1776) and
  releases the lock; _handle_entry_fill pops it later and ignores the pop result (OP:2099-2100), continuing with the row already read.
  _on_order_partially_terminated and _on_order_status_changed each pop and return when the pop yields None (OP:1810-1815, OP:1943-1946).
  INTERPRETATION: the "cannot double-process" text (OP:1806-1807) holds when these events are delivered one after another on one thread
  (the FIX-028 comment says OrderPartiallyTerminated is published before OrderStatusChanged, order_monitor.py:1027-1032); if an OrderFilled
  and another event for the same internal id were delivered concurrently on different threads, both could proceed. Runtime: UNKNOWN /
  NOT ESTABLISHED (depends on P5-S033's open point).
  Check (P5 CHECK A): CONFIRMED — OP:1775-1776, 2099-2100, 1810-1815, 1943-1946; order_monitor.py:1027-1032. Label split correct.
- P5-S042 FACT (reservation): the placer-side release (_handle_placement_failure, OP:4452) and the caller-side release run on the same
  thread one after the other (P1 CHECK D1); the entry-fill commit (P3 subject; A09 method) runs on the publishing thread. The only
  reservation hand-over between threads in A10 code is the BrokerTimeoutError route, where the reservation id is placed in the
  timeout-recovery queue for another component (OP:1457-1463) and that queue has no reader on the committed wiring (P5-S015).
  Check (P5 CHECK A): CONFIRMED — Release OP:4452; queue OP:1457-1463.
- P5-S043 FACT (trade row): the trade row is written by place() (PENDING_FILL, PENDING, FAILED/REJECTED*, UNKNOWN_IN_FLIGHT) on the
  place() thread and by record_entry_fill (OPEN) on the publishing thread; the terminal-status trigger in the schema blocks a change away
  from a terminal status (P1-M02; core/schema.sql:291-300). Which write wins if a fill is recorded for a trade that place() has just
  marked FAILED is decided by that trigger and by OM's SQL (A03; P3 for record_entry_fill's WHERE clause): not established here.
  Check (P5 CHECK A): CONFIRMED — Trigger core/schema.sql:291-300 (blocks change away from CLOSED, CLOSED_MANUAL, FAILED, CANCELLED, REJECTED*). Outcome left not established.
- P5-S044 UNKNOWN / NOT ESTABLISHED: any runtime interleaving of the contexts in 4.2, the number of sp-worker threads in production, and
  whether any of the races above occurred.
  Check (P5 CHECK A): CONFIRMED — UNKNOWN label correct.

## 5. Restart recovery (entry side)

Static facts only. No restart log, database snapshot or VM evidence was read: every statement about what happened after a real restart
is UNKNOWN / NOT ESTABLISHED. A03 owns the queries, A04 the monitor rehydration, A09 the capital rehydration, A12 the reconciler.

### 5.1 What A10 rebuilds at start
- P5-S045 FACT: The only A10 rebuild step is OrderPlacer.rehydrate_fill_map(store), called once from main.py:3955 (return value not
  used). It reads StateStore.get_open_orders_for_rehydration (core/state_store.py:1041-1078: orders rows with status in PENDING,
  SUBMITTED, OPEN, PARTIAL, TRIGGER_PENDING, joined to trades for symbol, order_protocol, direction), and under _fill_map_lock inserts
  one _FillEntry per row whose leg is SL, TGT or EOD and whose order_id is non-empty and not already present (OP:812-833). Key: the
  broker order id, used as the synthetic internal id because "the original ord_-prefixed id from new_order_id() is not persisted"
  (OP:784-788). Fields set: trade_id, reservation_id "" , symbol, qty (qty_requested), leg, order_protocol (upper-cased), direction; side,
  sl_price, tgt_price, intent and tgt_risk_reward take the constructor defaults (OP:824-832; constructor OP:505-541). A fetch failure is
  logged and returns 0 (OP:803-810); nothing else is retried.
  Check (P5 CHECK A): CONFIRMED — main.py:3955 (return unused); SS:1041-1078 status set and join confirmed; OP:812-833 insert loop, OP:784-788, OP:803-810, OP:505-541.
- P5-S046 FACT: ENTRY legs are skipped on purpose (OP:819-820). The docstring gives the reason: "their reservation_id is gone
  post-restart and capital state is reconstructed by fund_manager.rehydrate_from_open_trades. Re-entering ENTRY into _fill_map would
  route post-restart fills to _handle_entry_fill, which would call commit_to_used with an unknown reservation_id" (OP:790-795).
  Check (P5 CHECK A): CONFIRMED — OP:818-820 skip; docstring OP:790-795 quoted correctly.
- P5-S047 FACT (ordering at start; A01 call sites): fund_manager.rehydrate_from_open_trades (main.py:2815) -> order_reconciler.reconcile_once
  (main.py:3880) -> order_monitor.rehydrate_from_store (main.py:3952) -> order_placer.rehydrate_fill_map (main.py:3955) ->
  order_monitor.start (main.py:3960) -> signal_processor.start (main.py:3974). get_all_open_trades, which the capital rehydration reads
  (main.py:2789 comment), selects only trades with status OPEN or PARTIAL (state_store.py:1432-1465). A09/A03 pointer.
  Check (P5 CHECK A): CONFIRMED — main.py:2815, 3880, 3952, 3955, 3960, 3974; main.py:2789 comment; SS:1432-1465 OPEN/PARTIAL.

### 5.2 Entry-stage state that is not rebuilt (code facts)
- P5-S048 FACT: Held only in memory and not rebuilt: the ENTRY rows of _fill_map (with their reservation_id, intent, sl_price, tgt_price,
  tgt_risk_reward and the ord_ internal ids; P1-S040, P5-S046); the _timeout_recovery_queue (OP:658; no persistence and no rebuild code);
  the sector data-quality counters (OP:640-643, comment "reset on restart" OP:639); _pending_exit_retry and _ltp_callback_registered
  (A11). No A10 code persists or reloads any of these.
  Check (P5 CHECK A): CONFIRMED — OP:658 (no persistence), OP:639-643 counters, comment "reset on restart" at OP:639.
- P5-S049 FACT / INTERPRETATION (an entry order still working at the broker across a restart): OrderMonitor.rehydrate_from_store
  re-watches every non-terminal orders row, ENTRY legs included, passing leg=row["leg"] (broker/order_monitor.py:386-482; A04). If such an
  entry fills afterwards, OrderPlacer._on_order_filled finds no fill-map row and returns without action or log ("Not our trade (could be
  from another component or already handled)", OP:1778-1780). So after a restart A10 itself performs none of the entry-fill work for that
  order: no record_entry_fill (trade stays in its pre-fill status), no capital commit, and no protective handoff (P5-S001 is not reached).
  A terminal zero-fill status for the same order likewise finds no row in _on_order_status_changed and returns (OP:1943-1946), so
  _handle_placement_failure-style cleanup is not run by A10 either. OrderManager's handler still writes the orders-row status (OM:148-173).
  Which component, if any, then protects, records or releases such a trade is A12's/A04's/A09's subject (the reconciler's adoption path
  is gated on the placer, P5-S015).
  Check (P5 CHECK A): CONFIRMED — order_monitor.py:410-482 re-watches every non-terminal row with a broker id (no leg filter; leg=row["leg"] at L471); OP:1778-1780; OP:1943-1946; OM:148-171. Completeness note: an OrderPartiallyTerminated for such an entry also finds no row and returns (OP:1810-1815), so a post-restart partial fill-then-cancel likewise gets no A10 handling.
- P5-S050 FACT (trade statuses at a crash, by point in place(); A10 write order from P2-S091 and P1 CHECK D6): (a) after create_trade and
  before the PENDING write (OP:996-1065): trade PENDING_FILL, no broker call yet; (b) after the PENDING write and before the broker
  returns (OP:1065-1345+): trade PENDING, no orders row; (c) after the broker accepts and before the orders INSERT (OP:1345-1525): trade
  PENDING, broker order live, no orders row (P2-S092); (d) after the orders INSERT and before fill-map/track (OP:1525-1588): trade PENDING,
  orders row 'PENDING'; (e) after the BrokerTimeoutError route: trade UNKNOWN_IN_FLIGHT, queue entry lost at restart.
  Check (P5 CHECK A): CONFIRMED — create_trade OP:996, PENDING OP:1065, execute OP:1345, timeout route OP:1433-1464, _persist_entry_orders OP:1525 (orders rows inserted with status 'PENDING', OM:324/377), fill-map/track from OP:1588.
- P5-S051 FACT (which start-up reader sees each case): StateStore.get_orphaned_pending_trades selects trades with status 'PENDING' and no
  ENTRY orders row with a non-empty order_id (state_store.py:1080-1110), so it covers (b) and (c) only. Its readers are
  OrderMonitor._cleanup_orphaned_pending_trades, which since A-1/E-1 only logs a WARNING and changes nothing (order_monitor.py:340-389,
  docstring L346-356), and the reconciler prepass (order_reconciler.py:4185), which is not reached on the committed wiring (P5-S015).
  Case (d) appears in get_open_orders_for_rehydration (status 'PENDING' is in its set) and is re-watched by the monitor, with the
  consequence of P5-S049. Case (a) (PENDING_FILL) and case (e) (UNKNOWN_IN_FLIGHT) match neither query, and neither status is in
  get_all_open_trades' OPEN/PARTIAL set. INTERPRETATION: on the committed code and wiring no start-up path reads a PENDING_FILL or
  UNKNOWN_IN_FLIGHT trade; whether any later path does is outside A10's files.
  Check (P5 CHECK A): CONFIRMED — SS:1080-1110 predicate; order_monitor.py:340-389 detect-only (docstring L342-357); OR:4185-4186 gated.
- P5-S052 FACT: A10 has no start-up check that compares its trades rows with the broker's order book; it relies on the reconciler and the
  monitor (comments OP:2093-2096, 2240; P5-S021).
  Check (P5 CHECK A): CONFIRMED — OP:2093-2096, 2240.
- P5-M02 (restart, P5-S050 (e) / P5-S051): on the BrokerTimeoutError route the UNKNOWN_IN_FLIGHT write is best-effort; its failure is logged and swallowed (OP:1448-1454) and the queue entry is still written (OP:1457-1463). If that write failed, the trade stays PENDING with no orders row, so after a restart it IS matched by get_orphaned_pending_trades (SS:1080-1110), unlike case (e) as written. P3-S098 records this sub-case; P5 should too. FACT.
  (added at check: P5 CHECK section B)
- P5-M03 (restart, P5-S049): a post-restart OrderPartiallyTerminated for a re-watched ENTRY order also finds no fill-map row and returns (OP:1810-1815), so the partial fill-then-cancel case is likewise unhandled by A10 (P3-S019 states all three handlers). FACT.
  (added at check: P5 CHECK section B)

### 5.3 Evidence absent
- P5-S053 UNKNOWN / NOT ESTABLISHED: whether any production restart happened with an entry in states (a) to (e) or with a working entry
  order; what the reconciler, monitor and fund manager did with such trades; the number of rows rehydrate_fill_map inserted at any real
  start (its INFO log "order_placer.rehydrate_fill_map", OP:835-838, was not available); whether production ran the committed main.py
  start-up order.
  Check (P5 CHECK A): CONFIRMED — UNKNOWN label correct; log OP:835-838.

## 7. A10 leads of direction section 5

Direction Revision 1 section 5, lines 298-302 list four A10-specific leads. Each is answered below by pointing to where the A10-side
code facts are recorded; runtime answers stay UNKNOWN / NOT ESTABLISHED. Nothing here resolves an earlier topic's item.

- P5-S058 FACT (lead 1, A01: whether place() can decline an entry without raising, and which exceptions the placer lets through):
  answered as code facts in P1-S001, P1-S002, P1-S113 (place() declines only by raising; eight placer-side declines raise
  OrderRejectedError) and P2-S054, P2-S067, P2-M04 (no non-raising decline route; the submission loop catches exactly
  OrderRejectedError, BrokerRateLimit429Error, BrokerTimeoutError and BrokerError; ValueError and RateLimitAbortedError, and exceptions
  from the kill-switch check and invalidate_margin_cache, leave place() without failure handling). The production/runtime part remains
  open (UNKNOWN / NOT ESTABLISHED; P1-S111, P2-S120).
  Check (P5 CHECK A): CONFIRMED — P1-S001, S002, S113 (an OPEN QUESTION statement), P2-S054, S067 and P1-S111, P2-S120 exist with the cited content; P2-M04 is in the P2 CHECK.
- P5-S059 FACT (lead 2, A02: order_protocol has no non-test strategy-attribute reader; a trailing_sl_* guard may be unreachable):
  order_protocol: answered in P1-S055, P1-S099, P2-S016 to P2-S021, P2-S110 (no reader; every entry uses the OrderPlacer default
  "LIMIT_TRIPLE"; no caller passes a protocol). trailing_sl_*: answered in P5-S024 (the BreakevenManager registration in
  _handle_entry_fill needs breakeven_manager, which main.py does not pass, and fill_entry.strategy_obj, which _FillEntry's __slots__ do
  not include and no code sets; the guard cannot be satisfied on the baseline code and wiring). The handler sequence itself is P3's; the
  BreakevenManager is A11's. Runtime: UNKNOWN / NOT ESTABLISHED.
  Check (P5 CHECK A): CONFIRMED — References correct; trailing_sl_* answer rests on P5-S024 (confirmed).
- P5-S060 FACT (lead 3, A09: A10 owns the fill-time target formula, the post-fill clamp_exit_into_band use, the price-drift top-up
  trigger and the commit/release calls on fill events; verify from the A10 code and keep A09's method ownership): the price-drift
  top-up trigger is answered in P1-S072 to P1-S074 (P1 section 4.14; P1 CHECK D6 line-by-line order). The commit/release calls on
  fill events are at P3-S026 and P3-S028 (partial-termination handler), P3-S038 / P3-S039 (status-change fallback), P3-S044 (full
  fill) and P3-S035 (zero-fill release). The fill-time target formula (calc_tgt_price at OP:2872, OP:3166, OP:3565, OP:2715) and the
  post-fill clamp_exit_into_band use (LIM:324, LIM:346, LIM:560) are at P3A-S004 to S012 and P3A-S013 to S019 (P3 carve-out
  addendum, plan section 3a; caller-side facts only, A09's method ownership kept). The placement-failure release calls (not fill
  events) are in P1-S014, P1 CHECK D1, P2-S069, P2-S072.
  (corrected at check: P5 CHECK A, P5-S060 (now answerable); D6)
  Check (P5 CHECK A): CORRECTED (now answerable) — P1 references confirmed. The P3 draft and the carve-out addendum now exist: commit/release calls on fill events are at P3-S026 and P3-S028 (partial-termination handler), P3-S038/S039 (status-change fallback), P3-S044 (full fill), P3-S035 (zero-fill release); the fill-time target formula and the post-fill clamp use are at P3A-S004 to S012 and P3A-S013 to S019. Lead 3 can be closed as "answered at P1-S072 to S074, P3 and the addendum" at assembly (Claude), keeping A09's method ownership.
  Draft wording:
  > - P5-S060 FACT (lead 3, A09: A10 owns the fill-time target formula, the post-fill clamp_exit_into_band use, the price-drift top-up
  > trigger and the commit/release calls on fill events; verify from the A10 code and keep A09's method ownership): the price-drift
  > top-up trigger is answered in P1-S072 to P1-S074 (P1 section 4.14; P1 CHECK D6 line-by-line order). The fill-time target formula
  > (calc_tgt_price at OP:2872, OP:3166, OP:3565, OP:2715) and the post-fill clamp_exit_into_band use (LIM:324, LIM:346, LIM:560): EXCLUDED
  > (P3 carve-out addendum), per plan section 3a. The commit/release calls on fill events: P3 (in progress at the time of writing; P3
  > draft not read by this part). The placement-failure release calls (not fill events) are in P1-S014, P1 CHECK D1, P2-S069, P2-S072.
  > Remains open in this part until the P3 draft and the carve-out addendum exist.
- P5-S061 FACT (lead 4, A09's 19 UNKNOWN / NOT ESTABLISHED items and 66 OPEN entries carried forward): this part resolves none of them
  and changes no status; the A09 items handed to A10 keep their rows in section 6 with their original classification and treatment.
  Check (P5 CHECK A): CONFIRMED — No status changed.
- P5-S062 FACT (the Open Issues Register entries that name A10, direction lines 294-297): not A10 items; stay under their topics
  (P5-S057).
  Check (P5 CHECK A): CONFIRMED

## 8. Intent sources for the AUDIT (question 24)

Inventory only; no comparison with the code is made here. Every source is an intent statement (HISTORICAL where dated), not proof of
behaviour. Legacy paths are in trading-system-prod-snapshot at 970aabf; project records in algocore_system at ac94171.

### 8.1 Earlier approved records and Rama's recorded intent
- P5-S063 FACT: Decision Register D-48 (A10 handoff list, boundaries B1 and B2, helper-pair method) and D-44 P4 (A09 keeps
  clamp_exit_into_band's math and contract; A10 keeps the post-fill use and sequence) (doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/
  DECISION_REGISTER_2026-11-04.md; working copy DECISION_REGISTER_AT_ac94171.md (not kept, D-17)). Rama's Q1 (b) decision and the
  section 3a carve-out of 09-Dec-2026 (plan Revision 2, sections 3 and 3a; to be recorded with the STUDY commit). Master System
  Investigation Index entries A10, A11, A12 (MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md L134-159). The approved A01-A09 RECONCILED
  TOPIC RECORDS and AUDITs, whose A10 handoffs are mapped in section 6 (their item texts state what the owner expects A10 to establish,
  for example A03 Q-24 / R-14 "A10 (multiplicity)", A04 CG-06 "A10 (the normal path's derivation and default)", A05 IN-07).
  Check (P5 CHECK A): CONFIRMED — Index entries A10-A12 at L134-159; decision files exist.

### 8.2 Legacy design documents and decision files
- P5-S064 FACT: docs/locked_decisions.yaml: P8_P13 "Order architecture: CO + LIMIT TGT with fallback", order_protocol per strategy YAML
  with CO_PLUS_TGT default (L304-315); P11b "Entry order fill timeout" (L325-332: cancel and FAILED on timeout; "On partial fill at
  timeout: force-exit the filled portion"); OP-LM1 kill-switch last-mile check (L626), OP-LM2 reservation release on every placement
  failure path (L648), OP-LM3 empty broker_order_id treated as placement failure (L676), with the superseded LIMIT_TRIPLE SL/TGT scope
  note (L669-675) and the per-protocol failure table (L683-687); RC18 "G5b order placement via adapter.place_order(); no order_placer
  import" (L2374-2383, A12 side).
  Check (P5 CHECK A): CONFIRMED — locked_decisions.yaml L304-315 (P8_P13, "'CO_PLUS_TGT' default, 'LIMIT_TRIPLE' fallback"), L325-332 (P11b; the text continues "force-exit the filled portion at MARKET, mark trade as FULLY FAILED"), L626, L648, L669-675, L676, L683-687, L2374-2383 all confirmed.
- P5-S065 FACT: docs/web_claude/01_module_instructions/module_21_order_placer.txt (212 lines; OP1-OP15: purpose, constructor, API,
  last-mile kill switch, ordered pipeline "(lock; ordered)" at L54, broker response validation, entry order timeout, idempotency at
  L90, order row schema, trade id generation, event publication). Related module instructions: module_14_order_monitor.txt,
  module_15_fund_manager.txt, module_25_order_reconciler.txt, module_32_smart_tgt_manager.txt (other topics; cited for interfaces only).
  Check (P5 CHECK A): CONFIRMED — module_21 is 212 lines; L54 "OP5 — Pipeline (lock; ordered):"; L90 "OP8 — Idempotency:"; module_14/15/25/32 exist.
- P5-S066 FACT: docs/design/a2_timeout_retry_design_02jul2026.md (timeout / retry design) and docs/design/
  terminal_state_write_guard_design_07jul2026.md (the terminal-status guard the OP:1330-1332 comment relies on, P1-M02);
  docs/v3/V3_STEP7_ENTRY_ENGINE_GAPMAP.md (entry engine gap map, cited by docs/SYSTEM_MAP.md L274); docs/02_strategy_yaml_guide.md L15 and
  L124 (order_protocol "Order placement method", example CO_PLUS_TGT); docs/CONFIG_GUIDE.md L302 and L601 (order_protocol);
  docs/MASTER_PENDING_28-Jul-2026.txt L464 (protocol default cited at ":949", P2 CHECK D8); docs/SYSTEM_MAP.md L485 (orders/ package
  description).
  Check (P5 CHECK A): CONFIRMED — All files exist; SYSTEM_MAP L274, L485; strategy guide L15, L124; CONFIG_GUIDE L302, L601; MASTER_PENDING L464 cites ":949".
- P5-S067 FACT: config/expected_managers.yaml entries naming A10 code: L61 (signal_processor dispatch to order_placer.place()), L83-95
  (order_placer; LimitTripleProtocol effect point, "a LIMIT_TRIPLE entry sequence executed"), L190 (CoPlusTgt "starved — protocol never
  assigned (order_placer.py:949 unconditional default, X6)"), L199-204 (CoPlusTgtProtocol), L218 (tick feed "ENFORCES IA-P1-06
  (order_placer.py:3393 latent caller)", A11 pointer), L314 (_emergency_market_exit, A11 pointer). Line numbers inside these texts are
  HISTORICAL and differ from the baseline (P2 CHECK D8).
  Check (P5 CHECK A): CONFIRMED — expected_managers.yaml L61, L83-95, L190, L199-204, L218, L314 quoted correctly.
- P5-S068 FACT: legacy audit records that discuss A10 code (a selection, not the largest by mention count, of files mentioning order_placer/OrderPlacer,
  git grep -c, docs/ only; also: docs/audit/effect_telemetry_phaseB_build_01aug2026.md (12),
  docs/audit/locked_contract_staleness_sweep_22jul2026.md (10), docs/audit/item4_partA_inventory_survey_05aug2026.md (10),
  docs/audit/full_system_audit_04july2026.md (10)): docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md (60), docs/SYSTEM_MAP.md (48), docs/audit/audit_05jul2026.md
  (46), docs/audit/integrity_audit_2026.md (26), docs/locked_decisions.yaml (14), docs/web_claude/01_module_instructions/
  module_30_signal_processor_wiring.txt (13), docs/audit/secondary_filtration_execution_pipeline_audit.md (12),
  docs/audit/effect_verification_contract_01aug2026.md (11), docs/design/terminal_state_write_guard_design_07jul2026.md (11),
  docs/audit/system_security_audit_02jul2026.md (11), docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md (10, A11 side). Not
  read in full by this part; inventory only.
  (corrected at check: P5 CHECK A, P5-S068 (minor))
  Check (P5 CHECK A): CORRECTED (minor) — Counts confirmed for the files listed, but the list is not "largest by mention count": docs/audit/effect_telemetry_phaseB_build_01aug2026.md (12), docs/audit/locked_contract_staleness_sweep_22jul2026.md (10), docs/audit/item4_partA_inventory_survey_05aug2026.md (10) and docs/audit/full_system_audit_04july2026.md (10) are omitted while exit_rejection_hard_kill_forensics_22jul2026.md (10) is listed. Inventory-only; no effect on facts.
  Draft wording:
  > - P5-S068 FACT: legacy audit records that discuss A10 code (largest by mention count of order_placer/OrderPlacer, git grep -c, docs/
  > only): docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md (60), docs/SYSTEM_MAP.md (48), docs/audit/audit_05jul2026.md
  > (46), docs/audit/integrity_audit_2026.md (26), docs/locked_decisions.yaml (14), docs/web_claude/01_module_instructions/
  > module_30_signal_processor_wiring.txt (13), docs/audit/secondary_filtration_execution_pipeline_audit.md (12),
  > docs/audit/effect_verification_contract_01aug2026.md (11), docs/design/terminal_state_write_guard_design_07jul2026.md (11),
  > docs/audit/system_security_audit_02jul2026.md (11), docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md (10, A11 side). Not
  > read in full by this part; inventory only.
- P5-S069 FACT: the project's own copies of the legacy technical records: doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/
  00_EXISTING_LEGACY_TECHNICAL_RECORDS/ (01_SYSTEM_OVERVIEW.md, 02_REPOSITORY_AND_FILE_MAP.md, 03_STARTUP_RUNTIME_AND_SCHEDULER.md,
  03A_CRON_REGISTRY_TABLE.md, LEGACY_SYSTEM_MANUAL_INDEX.md) in algocore_system; not read for A10 content by this part.
  Check (P5 CHECK A): CONFIRMED — Five files exist under doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/.

### 8.3 Configuration files (intent as committed)
- P5-S070 FACT: config/system_config.yaml keys and comments for the A10 consumer side (P5-S023): entry_gate L648-706 (including the
  comment at L650-654 on max_entry_slippage_pct and slippage_control being "TWO DIFFERENT, complementary guards"), smart_tgt L641-646
  ("master switch; if false, OrderPlacer skips SmartTgt wiring", L642), capital L204-206, risk L323-325, slippage_bands L712-718,
  mis_filter L170-181, delivery_enabled L155; config/broker_limits.yaml L38 ("BL-19: OrderPlacer retry cap for 429-only failures");
  config/strategies/*.yaml order_protocol lines (13 CO_PLUS_TGT, 3 LIMIT_TRIPLE, P1-S099); strategies/schema.py L60, L105-108,
  L161-166; core/config_loader.py comments at L1687 ("if False, OrderPlacer skips register_trade") and L1793.
  Check (P5 CHECK A): CONFIRMED — yaml L155, L170-181, L204-206, L323-325, L641-646 (L642 quote), L648-706 (L650-654 comment), L712-718; BL:38; schema.py L60, L105-108, L161-166; CL L1687 quote, L1793.

### 8.4 Module docstrings and in-code rule labels (A10 files)
- P5-S071 FACT: orders/order_placer.py module docstring L1-214: OP1-OP11 (L12-36), OP-LM1-3 (L38-47), OP-BL8a-f (L55-88), OP-BL19a-d
  (L89-115), OP-NS1-5 (L116-157), OP-AR1-2 (L163-173), OP-EF2a-d (L176-206), "What This Module Does NOT Do" (L208-213); the leg routing
  comment block (L396-404); _PROTOCOL_TO_PRODUCT comment (L421-424); constructor comments (for example OP:631-632 "IC8 tick rounding",
  OP:655-657 timeout queue "order_reconciler polls these", OP:690-691 synchronous subscription); method docstrings of place() (OP:890-900),
  the handlers (OP:1768-1773, OP:1789-1807, OP:1915-1937, OP:2090-2097), rehydrate_fill_map (OP:774-801), get_timeout_recovery_trades /
  remove_from_timeout_recovery (OP:758-769), _handle_placement_failure (OP:4402-4421), _persist_entry_orders (OP:4646-4655).
  (corrected at check: P5 CHECK A, P5-S071 (minor))
  Check (P5 CHECK A): CORRECTED (minor) — All ranges confirmed except the _PROTOCOL_TO_PRODUCT comment, which is OP:421-424 (not L420-423); OP-AR1-2 end at L173 (L174 blank).
  Draft wording:
  > - P5-S071 FACT: orders/order_placer.py module docstring L1-214: OP1-OP11 (L12-36), OP-LM1-3 (L38-47), OP-BL8a-f (L55-88), OP-BL19a-d
  > (L89-115), OP-NS1-5 (L116-157), OP-AR1-2 (L163-175), OP-EF2a-d (L176-206), "What This Module Does NOT Do" (L208-213); the leg routing
  > comment block (L396-404); _PROTOCOL_TO_PRODUCT comment (L420-423); constructor comments (for example OP:631-632 "IC8 tick rounding",
  > OP:655-657 timeout queue "order_reconciler polls these", OP:690-691 synchronous subscription); method docstrings of place() (OP:890-900),
  > the handlers (OP:1768-1773, OP:1789-1807, OP:1915-1937, OP:2090-2097), rehydrate_fill_map (OP:774-801), get_timeout_recovery_trades /
  > remove_from_timeout_recovery (OP:758-769), _handle_placement_failure (OP:4402-4421), _persist_entry_orders (OP:4646-4655).
- P5-S072 FACT: orders/order_manager.py module docstring L1-46 (OMgr1-OMgr11 at L10-40) and the exit_reason taxonomy comment (L86-92); orders/order_protocol_co.py
  module docstring L1-44 (OPC1-OPC7 at L26-40) and the class docstring "(P8/P13 default)" (L69-76); orders/order_protocol_limit.py module docstring L1-49 (OPL1-OPL7 at L29-48) and the class
  docstring "(P8/P13 fallback)" (L144-151); orders/entry_engine.py module docstring L1-26 (EE1-EE5 at L11-22); orders/full_entry_engine.py module docstring L1-24
  (FEE1-FEE5 at L11-18) and the place_deferred_exits docstring (FEE:135-145).
  Check (P5 CHECK A): CONFIRMED — OM docstring L1-46 (OMgr1 L10 to OMgr11 L33-40), L86-92; CO L1-44, OPC1-7 L26-38, class L71; LIM L1-49, OPL1-7 L29-48, class L146; EE L1-26, EE1-5 L11-21; FEE L1-24, FEE1-5 L11-18; FEE:135-145.
- P5-S073 FACT (intent texts in other files that describe A10 behaviour): core/events.py L255-257 (async dispatch "e.g.
  OrderPlacer._on_order_filled"), broker/order_monitor.py L1027-1032 (FIX-028 event order) and L341-356 / L399-403 (orphaned-PENDING:
  detect-only text against the rehydrate docstring's "must be marked FAILED with capital released"; A04's texts), capital/kill_switch.py
  L245 (docstring usage example `on_hard_kill_cancel_fn=order_placer.cancel_all_open`; OrderPlacer defines no cancel_all_open, grep),
  orders/breakeven_manager.py L395-397 ("main.py never constructs a BreakevenManager"), capital/position_sizer.py L296 and L490 (FIX-066:
  "order_placer places at entry_price * (1 + entry_offset_pct)"), core/state_store.py L1050-1055 and L1082-1093 (rehydration and orphan
  query docstrings).
  Check (P5 CHECK A): CONFIRMED — events.py L255-257; order_monitor.py L1027-1032, L341-356, L399-403; kill_switch.py L245 (no cancel_all_open in OrderPlacer, grep); breakeven_manager.py L395-397; position_sizer.py L296, L490; SS L1050-1055, L1082-1093.

### 8.5 Alert and log texts (A10 files; wording as intent of what the operator is told)
- P5-S074 FACT: notifier titles in orders/order_placer.py: "Sector data-quality: high UNKNOWN rate" (OP:752), "SLIPPAGE GUARD — <symbol>"
  (OP:1176), "✅ ORDER PLACED — <symbol>" (OP:1758; body builder OP:844-869), "PARTIAL FILL -- <symbol>" with body "SL placed for <qty>
  shares | unfilled portion cancelled" (OP:1902-1907), "ORDER REJECTED — <symbol>" on the zero-fill status path (OP:1980) and in
  _handle_placement_failure with fallback "unknown" (OP:4429), "LOW LIQUIDITY -- <symbol>" (OP:4112, 4138); A11-side titles
  "EMERGENCY EXIT -- <symbol>" (OP:4013) and "EXIT CHECK — <symbol>" (OP:4374). Log event names used as intent markers include
  "order_placer.rehydrate_fill_map" (OP:836), "order_placer.timeout_status_update_failed" (OP:1453), "EF2_TRACK_FAILURE_CLEANUP" (OP-EF2a
  OP:184; emitted at OP:1716), "order_placer.record_fill_failed" (OP:2148). No alert title exists in order_manager.py, the protocol files or the engines.
  Check (P5 CHECK A): CONFIRMED — All titles and lines confirmed; the full title= grep of the A10 files adds only the A11 exit-alert formatter (OP:2268, called OP:2408). "No alert title" in OM, protocols, engines confirmed.
- P5-S075 FACT (tests as documents, not run): the legacy tests that exercise A10 code are evidence of the tested claim only (Master
  System Investigation Index L231). This part did not inventory them; P1-P3 cite individual tests where used.
  Check (P5 CHECK A): CONFIRMED — Index L231 boundary text confirmed.

## 9. UNKNOWNs and points for the AUDIT

No ISSUE / MATCH classification is made here. "AUDIT POINT" lines describe a fact pattern to compare with intent in the AUDIT; the facts
are at the cited statements.

### 9.1 UNKNOWN / NOT ESTABLISHED
- P5-S076 UNKNOWN / NOT ESTABLISHED: production-effective values of every configuration key in P5-S023 and whether production ran the
  committed main.py wiring (P5-S027).
  Check (P5 CHECK A): CONFIRMED — UNKNOWN label correct.
- P5-S077 UNKNOWN / NOT ESTABLISHED: on which thread each live OrderFilled / OrderPartiallyTerminated / OrderStatusChanged publication
  ran (A04 subject), and so whether the get-then-pop window of P5-S041 or the cleanup-versus-fill window of P5-S040 could ever be
  entered; any runtime interleaving of the contexts of section 4.2 (P5-S044).
  Check (P5 CHECK A): CONFIRMED — UNKNOWN label correct.
- P5-S078 UNKNOWN / NOT ESTABLISHED: whether any restart occurred with an entry in the states of P5-S050 or with a working entry order,
  and what other components did with such trades (P5-S053).
  Check (P5 CHECK A): CONFIRMED — UNKNOWN label correct.
- P5-S079 UNKNOWN / NOT ESTABLISHED: whether any CO_PLUS_TGT entry, any F&O instrument, or any symbol holding both MIS and CNC rows was
  ever traded (A03 R-06, A04 MO-11 / PR-10, A05 IN-06 / IR-01 sides; P2-S116).
  Check (P5 CHECK A): CONFIRMED — UNKNOWN label correct.
- P5-S080 UNKNOWN / NOT ESTABLISHED: how long the synchronous protective work held the monitor's publishing thread at runtime (P5-S034).
  Check (P5 CHECK A): CONFIRMED — UNKNOWN label correct.

### 9.2 Points for the AUDIT (descriptions only)
- P5-S081 AUDIT POINT (INTERPRETATION): the three protective-handoff sites have no else branch; a fill_entry.order_protocol other than
  the two literals invokes no protection and writes no log at the handoff (P5-S003), while _FillEntry does not validate the field.
  Check (P5 CHECK A): CONFIRMED — Description only; facts at P5-S003.
- P5-S082 AUDIT POINT (INTERPRETATION): a failed record_entry_fill is logged and swallowed and the handoff still runs (P5-S002); the
  handlers read no result from the protective methods (P5-S005); the partial-fill alert says "SL placed for <qty> shares" whatever the
  protective outcome (P5-S004, P5-S074).
  Check (P5 CHECK A): CONFIRMED — Description only.
- P5-S083 AUDIT POINT (INTERPRETATION): the "cannot double-process" text (OP:1806-1807) against the get-then-pop pattern of
  _on_order_filled / _handle_entry_fill (P5-S041); the registration-failure cleanup and a concurrent fill share only the per-operation
  lock (P5-S040; OP-EF2c/OP-EF2d call the races near-impossible / not production-reachable).
  Check (P5 CHECK A): CONFIRMED — Description only.
- P5-S084 AUDIT POINT (INTERPRETATION): the timeout-recovery list is written by place() and read only by a reconciler prepass that
  the committed main.py wiring never runs (P5-S014, P5-S015); the constructor comment says "order_reconciler polls these and resolves
  them after 3 cycles (45s)" (OP:655-657) and the getter docstring names a "CHECK_UNKNOWN_IN_FLIGHT check" that the reconciler comment
  says was replaced (order_reconciler.py:840-841). The list is also lost at a restart (P5-S048).
  Check (P5 CHECK A): CONFIRMED — Quote OP:655-657 correct. Add for the AUDIT (P3-S013): the comment's value shape "{signal_id, reservation_id, internal_order_ids: list}" (OP:656) differs from the stored dict (no internal_order_ids, OP:1458-1463).
- P5-S085 AUDIT POINT (INTERPRETATION): after a restart A10 does not rebuild ENTRY fill-map rows by design (OP:790-795), so a
  post-restart entry fill or zero-fill status for a re-watched entry order gets no A10 handling (P5-S049); PENDING_FILL and
  UNKNOWN_IN_FLIGHT trades are matched by no start-up query, and the orphaned-PENDING readers are detect-only or unwired (P5-S051).
  Compare with OP-LM2, OP7, FIX-071's and the monitor docstrings' texts (P5-S073).
  Check (P5 CHECK A): CONFIRMED — Description only; see MISSED P5-M02 for the PENDING sub-case of (e).
- P5-S086 AUDIT POINT (INTERPRETATION): configuration wiring gap: seven OrderPlacer parameters not passed (four with keys, one of them
  committed true and code-effective False); system.smart_tgt.enabled read only to word an alert; trigger_pct/step_pct read without
  fallback after the handoff (P5-S023, P5-S026).
  Check (P5 CHECK A): CONFIRMED — Description only; facts confirmed in P5-S023/S026.
- P5-S087 AUDIT POINT (INTERPRETATION): the BreakevenManager / trailing_sl_* guard cannot be satisfied on the baseline code and wiring
  (P5-S024), while the strategy schema defines the four trailing_sl_* fields (strategies/schema.py:105-108).
  Check (P5 CHECK A): CONFIRMED
- P5-S088 AUDIT POINT (INTERPRETATION): intent texts that differ from the code met in this part: locked_decisions P11b "On partial fill at
  timeout: force-exit the filled portion" (L325-332) against the partial-fill handlers, which place protection at the filled quantity
  (P5-S001 (b), (c)); OP4 "trade_id assigned via core.ids.new_trade_id() inside place()" with an unused import (A01 M-44 row);
  kill_switch.py L245's usage example naming a non-existent OrderPlacer.cancel_all_open (P5-S073); the EOD leg reserved in the fill map
  while eod_squareoff does not populate it (P5-S017); the order monitor's two docstrings on orphaned PENDING trades (P5-S073);
  module_21 OP5 "Pipeline (lock; ordered)" against a place() that holds no lock across its body (P5-S030, P5-S065).
  Check (P5 CHECK A): CONFIRMED — P11b text confirmed (it also says "mark trade as FULLY FAILED"); OP4/OP:232; kill_switch L245; OP:403-404; module_21 L54.
- P5-S089 AUDIT POINT (INTERPRETATION): the protective work and its A11 consequences (broker calls, retries, emergency exit, hard kill) run
  synchronously inside the monitor's publish call (P5-S034), and a raising subscriber makes publish() raise EventDispatchError to the
  monitor after all subscribers ran (P5-S033; A01 M-08 and A04 MO-26 sides, P3 for whether the handlers raise).
  Check (P5 CHECK A): CONFIRMED — Description only.

### 9.3 Open points for Claude (boundary and assembly; not decided here)
- P5-S090 OPEN QUESTION (boundary, for Claude / Rama): several approved owner fields name A10 for code that Q1 (b) places below the
  handoff (A05 IN-07 "A10 (the consumer's code and its classification)"; A04 CS-10, PR-10, PR-11, CG-02, CG-05, CG-06, CG-07; A09 PD-05,
  FL-09, FL-27). This part records them as A11 pointers (P5-S056). Whether the STUDY should say how these owner fields are honoured
  under Q1 (b) is not decided here.
  (superseded by D-49) (P5 CHECK A, P5-S090; D (plan section 3b, Rama 09-Dec-2026 13:52 IST))
  Check (P5 CHECK A): SUPERSEDED (decided) — The open question is answered by Rama's decision of 09-Dec-2026 13:52 IST (plan section 3b, "A11 pointers, explained"), taken after the draft was written (draft complete 13:44-13:45 IST). See section D, point 8, for what the rows still need.
- P5-S091 OPEN QUESTION (assembly): section 7 lead 3 and the rows marked P3 / "P3 carve-out addendum" in section 6 depend on the P3
  draft and the carve-out addendum, which this part did not read (written in the same round). The P3 statements should be added to
  the section 6 rows at assembly.
  Check (P5 CHECK A): CONFIRMED (now resolvable) — Both P3 documents now exist; see P5-S060 and section C for the statements to add at assembly.
  Resolution at assembly (resolved, not open): the P3 and P3A statements were added to the section 6 rows that name P3 or the
  carve-out addendum (evidence file 5, P5-S054, including the eight rows resolved at Claude's independent check), and lead 3 is answered
  in P5-S060 as corrected (STUDY sections 1.5 and 9). Annotation added at Claude's independent check (ChatGPT's step-5 re-review of Revision 2, 09-Dec-2026 (not passed; M-07), M-07).
- P5-S092 OPEN QUESTION (assembly): P2 CHECK C4's four "possible further mappings" were taken up as follows: A03 P-06 -> P2/P3; A03
  R-04 -> P3 (with P2-S081); A04 RL-16 -> P2 (P2-S051); A04 RD-01 -> already P1 (pointer kept). Claude to confirm at assembly.
  Check (P5 CHECK A): CONFIRMED — Matches P2 CHECK section C, C4 (P-06 -> P2-S085/S112/M06; R-04 -> P2-S081 with P3; RL-16 -> P2-S051; RD-01 entry pacing pointer). Claude to confirm at assembly.
  Resolution at assembly (resolved, not open): the four mappings were confirmed at Claude's independent check (the assembly check
  found all four taken up as stated) and are carried in the corresponding rows of evidence file 5 (P5-S054). Annotation added at
  Claude's independent check (ChatGPT's step-5 re-review of Revision 2, 09-Dec-2026 (not passed; M-07), M-07).
