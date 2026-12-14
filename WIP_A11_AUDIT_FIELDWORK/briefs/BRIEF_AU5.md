# A11 AUDIT PART AU5 — CNC GTT PROTECTION (writer brief; read briefs/BRIEF_AUDIT_COMMON.md first)

Part AU5 audits what STUDY part P5 studied: STUDY section 7 and evidence file
evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md (128 statements: P5-S001 to P5-S123 and P5-M01 to P5-M05), in
orders/cnc_gtt.py and orders/cnc_gtt_monitor.py, with FH-08's DELIVERY branch and FH-34 at their callers in
A10-owned files and the call sites in A01-, A03-, A04-, A09- and A12-owned files (those files stay their owners').
Abbreviations: CG orders/cnc_gtt.py (STUDY 7's opening sentence writes orders/cnc_gtt_placer.py; the file at 970aabf and the STUDY's abbreviation list say orders/cnc_gtt.py); CGM orders/cnc_gtt_monitor.py; FEE orders/full_entry_engine.py; OP
orders/order_placer.py; ORC orders/order_reconciler.py (A12); SS core/state_store.py (A03); ZA
broker/zerodha_adapter.py (A04); PM orders/price_math.py (A09). Line ranges below are leads at the baseline; confirm
each before relying on it. Record prefix: GT. Your allocation: inputs/allocation/AU5_ALLOCATION.txt.

## 1. Allocation (every line of your slice gets a disposition or an outcome)
- Points for the AUDIT: 30 (P5 AP-01 to AP-30).
- Inherited items, primary: 30: L1-016 A03 H-05; L1-022 A03 Q-06; L1-023 A03 Q-07; L1-024 A03 Q-08; L1-025 A03 Q-09;
  L1-032 A03 U-28; L1-034 A04 OA-17; L1-036 A04 OA-24; L1-037 A04 OA-25; L1-039 A04 RD-08; L1-041 A04 RD-16; L1-042
  A04 RD-22; L1-046 A04 CS-12; L1-050 A04 PR-01; L1-051 A04 PR-13; L1-052 A04 CG-06; L1-055 A04 CG-15; L1-084 A09
  PD-05; L1-088 A09 PD-29; L1-089 A09 FL-09; M1 R-19 A02 K-42, R-27 A03 H-47, R-31 A03 Q-33, R-32 A03 Q-34, R-33 A03
  Q-35, R-37 A04 RD-29, R-41 A04 CG-23, R-49 A09 PD-19, R-50 A09 XC-10; M2 A04 CL-10 (list with a pointer to your
  records if your code touches its subject; no extra fieldwork, the D-42 (2) form). Where the manifest names other
  parts beside AU5 ("also:"), AU5 is the primary part: give the disposition; the other parts record their own sides.
- Added side only (manifest "also: AU5"; primary elsewhere): L1-040 A04 RD-12 (AU3), R-10 A04 RD-05 (AU4): record your
  A11-side facts and records, marked "disposition in AU<k>".
- UNKNOWN items: no consolidated A11-U item is allocated to AU5. The inherited items that are themselves UNKNOWN
  (L1-016, L1-032, L1-039, L1-041, L1-055) stay UNKNOWN / NOT ESTABLISHED unless new admissible evidence exists (plan
  REV1 section 5.1); where the static code itself shows a defect, record it as a separate ISSUE with the runtime part
  kept UNKNOWN. Your part-level H34 list is P5-S117 (a) to (m) (section 2.2 of your draft).
- Functions of the nine A11 paths: 32 (E-109 to E-140): CG 9 (E-109 to E-117), CGM 23 (E-118 to E-140).
- FH rows: FH-08 (P5 side, the DELIVERY branch only: FEE.place_deferred_exits FEE L121-211, DELIVERY branch FEE
  L151-177 to the placer's place_for_fill, its comment FEE L146-150; the non-DELIVERY branches are AU1's); FH-34
  (OP._finalize_cnc_gtt OP L2530-2552).
- STUDY coverage: subsections 7.1 to 7.14; every statement of the evidence file read.
- STUDY section 19: the line naming P7-S129, P7-S130 and P7-S132 (section 4 below), and the F-17 line: P5-S121 stays an
  allocation note accepted at the STUDY review, carried unchanged (P4-S191 and P4-S193 are AU4's). Not reopened
  without new evidence or a clear contradiction, which you report in section 12, not act on.

## 2. Code to audit (leads from the STUDY's P5 scope; confirm at 970aabf)
1. Construction, wiring, reachability and selection of the GTT route (STUDY 7.1, F22): main.py's construction of the
   placer with no enclosing condition and the cache hydration right after; the placer's stored `delivery_enabled`
   and whether anything reads it; the TGT leg's limit offset taken from capital.sl_limit_offset_pct (main.py about
   L3030); the adapter's private _resolve_tick handed to the placer (about L3034; M2 A04 CL-10); the monitor's
   construction and its only caller, A12's reconciler, on its poll cycle (call sites only; A01 owns main.py, A12 the
   reconciler); FEE's test `intent == "DELIVERY" and self._cnc_gtt is not None`, the committed `delivery_enabled`,
   the strategy files that declare DELIVERY and the protocol a DELIVERY trade gets; the first placement triggered by
   the entry fill and what is treated as protection (gtt_state and the trades verdict).
2. The placer, all 9 functions (CG L58-L262): place_for_fill (tick from _safe_tick, trigger rounding, limits from
   A09's calc_gtt_limit_price, no check of the computed prices; the fresh LTP and the distance validation that admits
   only the LONG layout); the lock and what it covers; place or modify chosen from the cache, A04's place_gtt or
   modify_gtt called outside the lock; the returned id not checked; _persist_state through A03's methods, a failure
   dropped after an ERROR log, a non-integer id and the INTEGER key; gtt_for, forget (who calls it and who does not),
   hydrate_from_store; every exception path.
3. The hand-back to A10's code (STUDY 7.3; FH-08 DELIVERY branch, FH-34): FEE's DELIVERY branch and its `is_gtt`
   result, FEE with no try, and its three callers (OP's fill path, the CO path, the exit retry); each caller's handling
   of an `is_gtt` result and of an exception, including whether the placer's own refusals and A09's ValueError are
   classified as LTP-validation errors; _finalize_cnc_gtt (the verdict written, a failure of that write, no orders row,
   no fill-map entry, nothing tracked, so later paths see no exit legs); the TGT-only retry route and its gate (FEE
   L146-150, L213-236; P2-M02, AU2's side is AU2's).
4. The monitor, all 23 functions (CGM L58-L753): one reconcile pass in execution order with no try around its steps or
   per row; _gather (GTTs, holdings, positions; the held figure as the account's whole quantity of the symbol; empty
   broker answers); matching a row to the broker GTT by id only; every outcome of _handle_row (needs-review, triggered,
   healthy, quantity mismatch, nothing held, recreate, the fall-through) and the statuses the code names; more than one
   ACTIVE row; _finalize_gtt_exit (status gate, read-back, exit price resolved by symbol, costs, release, financials,
   PositionClosed, closing row states, alert; the commit order and what a stop part-way leaves); _reprotect,
   _recreate (old row retired before the new placement; the needs_review latch on a failure), _qty_mismatch, the
   pre-open queue (_queue_preopen, _drain_preopen; memory only); adopt_orphan_gtts and
   _reconstruct_from_broker_gtt (binding by symbol only; payload reads; no cache entry; last_verified_at);
   _orphan_sweep_and_cap (the 45 and 50 thresholds; rows read before the ladder), _soft_kill and its repetition,
   _announce_paper_carry_blind_spot, _resolve_exit_price, _safe_delete_gtt, the alerts and forensic logs.
5. Guards and status writes (STUDY 7.7, A4 input): every gtt_state write by A11 code with its predicate; the trades
   writes on the GTT route with predicates, and the closure axes (SS L2432-2433, L2461-2464); a late or repeated call
   overwriting; the needs_review latch and the texts that describe a clear; the guards between paths acting on one
   trade's GTT (the fill path, the exit retry, the monitor, the adoption prepass).
6. Tracking and restart (STUDY 7.8, A3, H31, P5 side): what associates a trade with its GTT; boot hydration and the
   start-up order; what a restart loses (the cache, the pre-open queue, the exit-retry queue for a DELIVERY trade) and
   what it does not re-verify; the start-up reconcile on the main thread.
7. Configuration (Q8 for your keys; STUDY 7.9): the keys that reach CG and CGM at their readers (delivery and GTT keys,
   capital.sl_limit_offset_pct, the thresholds), definition, schema, loader, default, validation, read sites,
   overrides, hardcoded fallbacks and literals with no key, effective or not; production values UNKNOWN / NOT
   ESTABLISHED.
8. Threads, locks, errors and precision (STUDY 7.10, H30, H32, C11), your part's share: the threads that run CG and CGM
   (the fill path, the reconciler's poll thread, the main thread at start-up), the locks, blocking broker calls; every
   except clause and unguarded call and what is lost; rounding, invalid values (0.0, negative, non-finite) and float
   comparisons. AU7 consolidates the races across parts.
9. The A19 boundary (STUDY 7.11, F25): what scripts/t2_cnc_gtt_realtest.py (A19's file) constructs and calls in A11
   code, mapped only and never run; the store use from A11's side (L1-032). The script's own framing stays HISTORICAL.

## 3. Focused questions for AU5 (direction, FOCUSED AUDIT QUESTIONS; section 1.4 of your draft)
- Q5, all sub-questions: whether CNC selection, eligibility gates, SL/TGT construction, GTT placement, state
  persistence and monitoring are aligned with their intent sources; whether a GTT can exist at the broker without a
  local state row, or a local row without a broker GTT, and how adoption and orphan handling behave; whether the
  modify, cancel, trigger and reconcile paths are safe under duplicate events, partial failures, restart and
  concurrent exits; whether product-specific values, tick snapping, offsets and configuration sources are consistent.
- Q7, your part's share: the GTT route's states and sources of truth (the placer's cache, gtt_state, the trades row,
  the broker's GTT list, holdings and positions) and where they can diverge; AU7 consolidates.
- Q8, for the keys your code reads.

## 4. OPEN FOR RAMA in AU5 (plan REV1 section 5.2; audit the facts, decide nothing)
- P7-S129 (P5 SQ-2): audit the facts of the `is_gtt` tests (OP L2951, L3652), whether _place_co_tgt_exit (OP L3128
  onward) has such a test, and their reachability at the committed wiring. Whether the plan checks if any documented
  option can set CO_PLUS_TGT for a DELIVERY strategy is not decided here.
- P7-S130 (P5 SQ-3), AU5's share: CGM's adoption prepass and orphan sweep, and the memory-only exit-retry queue as it
  affects a DELIVERY trade (AU2 records its own side); A12's _check_cnc_overnight_positions stays a pointer. Whether
  A12 examines the case is not decided here.
- P7-S132 is not audited in AU5 (AU2, AU4 and AU7 record it). If a record's disposition depends on P7-S129, P7-S130 or
  P7-S132, mark it "Depends on: P7-S1xx (OPEN FOR RAMA)" and say why in section 12; decide nothing.

## 5. Output
/home/user/a11_audit_fieldwork/AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md, structured exactly as BRIEF_AUDIT_COMMON
section 9 (sections 1 to 12), records GT-01 onward; with AU5/START_LOG.md and AU5/PROGRESS_LOG.md.
