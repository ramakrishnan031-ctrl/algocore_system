# A09 PART P05 — FUND MANAGER: LEDGER, REHYDRATION, INVARIANT, DRIFT AND BROKER SYNC (task brief; read BRIEF_COMMON.md first)

## Scope (D-44 P5)
1. `capital/fund_manager.py` (A09's file), the parts not covered by P04 (cross-reference P04 statements rather than
   repeating): `initialize` L445; `sync_from_broker` L1411 (the 09:15 re-sync and any other caller; deposits,
   withdrawals and unexplained differences, exactly as the code treats them, with no distinction invented);
   `rehydrate_from_open_trades` L1720, `_today_release_used_pnl_rows`, `today_realized_pnl_carryover`,
   `_replay_open_trade`, `_apply_reserve`, `_apply_release`, `_apply_commit`, `_resolve_reservation_id`,
   `_commit_exists`, `_restore_reserve_from_ledger` (the fm_ledger write-ahead and replay, the "active"/latest
   reservation lookup, restart recovery); `_check_invariant` L2391, `_handle_invariant_violation`, `_write_ledger`
   L2520 (entry types, fields, ordering, failure handling).
2. `capital/invariant.py` (251 lines) in full: compute_lhs, compute_rhs, compute_tradable_balance,
   assert_capital_invariant, _guard_non_negative: formulas, tolerances, units, what a violation does.
3. `capital/drift_handler.py` (260 lines) in full: CapitalDriftHandler, the CapitalDriftDetected event's fields and
   its four meanings (A01 M-11), `_compute_tier` thresholds (absolute/relative, sign), consecutive cycles, `_handle`,
   `_dispatch` to the kill switch (interface; A13 owns the kill switch), its configuration (system.drift_handler).
   List every publisher of CapitalDriftDetected (file:line, owner) at the interface.
4. The start-up capital seed and broker funds at the interface: main.py `compute_live_seed` and the call into
   `initialize` (A01 B-22, call site A01's); the broker equity-funds read and its translation (A04 RD-06, A04-20) as
   consumed here: valid zero vs malformed or missing data, exactly as the code treats them.
5. The A03 storage contract used (fm_ledger, trades reads) at the interface; configuration keys read, code defaults;
   committed values only; production UNKNOWN.
6. Inherited items to cover from the A09 side (facts only; do not reclassify; A01-12's history stays OPEN and is not
   re-asked): A01 C22, C27, C29, B-22, M-11; A03 D-14, Q-19, Z-01, P-28 (replay side), H-04 (ledger side); A04 RD-06;
   A08 RT-11 (thread start vs rehydration). Open Issues context: A01-12, A03-16, A03-44, A03-47, A04-20.

## Output
/home/claude/a09_fieldwork/P05/A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md, statements P05-S001...,
labelled, file:line evidence; sections: 1 initialize and the start-up seed (interface); 2 sync_from_broker; 3 ledger
writes; 4 rehydration and replay; 5 invariant (fund manager and invariant.py); 6 drift handler and the event; 7 A03
contract and configuration keys; 8 inherited items (ID -> statements); 9 UNKNOWNs and points for the AUDIT (no
classification). Save and back up after each section.

## Checker
/home/claude/a09_fieldwork/P05/A09_P05_CHECK.md, per statement CONFIRMED / CORRECTED / NOT SUPPORTED, plus
omissions; no edits to the draft; save and back up after each block of 25 statements.
