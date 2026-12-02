# A09 PART P04 — FUND MANAGER: RESERVATION, COMMIT AND RELEASE (task brief; read BRIEF_COMMON.md first)

## Scope (D-44 P1, P5)
`capital/fund_manager.py` (2,583 lines, A09's file), this part covering the capital lifecycle of a trade (part P05
covers the ledger replay, rehydration, invariant, drift and broker sync; mark cross-references to P05 rather than
duplicating):
1. Module level: `_INTRADAY_BUCKET`, `_POSITIONAL_BUCKET`, the intent sets (`_INTRADAY_INTENTS`,
   `_POSITIONAL_INTENTS`), `resolve_bucket_allocation`, `_INVARIANT_TOLERANCE`, `_row_get`, the result dataclasses
   (ReservationResult, CommitResult, ReleaseResult, CapitalSnapshot, _Reservation) and module `required_margin`.
2. FundManager constructor (parameters, defaults, buckets, locks: the re-entrant lock and `portfolio_lock` L427), and
   the bucket helpers (`_bucket_*`, `_bucket_for_intent`, `_bucket_base`).
3. The lifecycle methods, each fully (formula, units, rounding, validation, state change, ledger write via
   `_write_ledger` and its entry types, invariant call, return/exception contract, locking, failure routes):
   `required_margin` (method), `reserve` L521 (incl. the SL-M buffer), `release` L637 (a second release of the same
   reservation; unknown IDs), `release_slm_buffer`, `top_up_reservation`, `commit_to_used` L894 (the COMMIT reason
   text and its `qty=` token), `commit_adopted_entry`, `restore_adopted_reservation`, `release_adopted_reservation`,
   `release_used` L1204 (P&L, costs, pnl_delta), `_committed_release_margin` L1376, `get_live_reservations`,
   `count_live_reservations`, `count_live_reservations_for_strategy`, `get_snapshot`, the unrealized-MTM methods,
   `reset_daily_pnl`, `_assert_initialized`.
4. Callers (interface only; their sequencing stays with their topic, D-44 P5): list every non-test call site of each
   method (signal_processor A06; order_placer A10; order_reconciler, eod_squareoff A12; cnc_gtt_monitor A11;
   allocation/portfolio_allocator A18; utils/startup_checks and main.py A01; scripts) with file:line.
5. Configuration keys read (capital.*, bucket allocation), code defaults; committed values only; production UNKNOWN.
6. Inherited items to cover from the A09 side (facts only; do not reclassify): A01 M-28 (unknown product), A02 K-08;
   A03 H-04, H-10, P-11, P-12, P-28, Q-06, Q-18, Q-43, R-05, R-07, U-01, U-08; A04 CG-07, CG-15, RL-16, OA-10;
   A06 PQ-02, EV-03, EV-04, EV-05, ET-03, ET-13, XA-01; A08 RT-05. Where an item belongs mainly to P05 (ledger replay),
   say so and point to P05.

## Output
/home/claude/a09_fieldwork/P04/A09_P04_FUND_MANAGER_LIFECYCLE_DRAFT.md, numbered statements P04-S001..., labelled
with file:line evidence; sections: 1 module level; 2 constructor, locks, buckets; 3 reserve; 4 release and SL-M
buffer; 5 top-up; 6 commit (normal and adopted); 7 release_used and committed-release margin; 8 live-reservation
counts, snapshot, MTM, daily reset; 9 call-site map (interface); 10 configuration keys; 11 inherited items (ID ->
statements); 12 UNKNOWNs and points for the AUDIT (no classification). Save and back up after each section.

## Checker (second helper)
/home/claude/a09_fieldwork/P04/A09_P04_CHECK.md, per statement CONFIRMED / CORRECTED / NOT SUPPORTED, plus
omissions; no edits to the draft; save and back up after each block of 25 statements.
