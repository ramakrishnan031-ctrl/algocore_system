# A09 PART P03 — THE RISK ENGINE AND THE PROCESSOR'S CAP AND DIRECTION RULES (task brief; read BRIEF_COMMON.md first)

## Scope (D-44 P1, P5)
1. `capital/risk_engine.py` (839 lines, A09's file) in full: ApprovalResult (fields); `_LOSS_THRESHOLD`; the
   constructor (every parameter, default and validation: max_open_positions, max_daily_trades, sector exposure caps,
   max_consecutive_losses, daily loss limits and `daily_loss_include_unrealized`, `sector_cap_mode` observe/enforce
   coercion, `one_trade_per_symbol_direction_per_day`, delivery caps, sector_lookup_fn, kill switch, effect-telemetry
   handles, `_require_delivery`); `approve`/`_approve` (the snapshot reads, the store queries with their status filters
   and date windows, the live-reservation and processor in-flight counts); `_run_checks`, check by check in order
   (KILL_SWITCH, SIZING_VALID, CAPITAL, OPEN_POSITIONS, DAILY_TRADES, DUPLICATE_SYMBOL, CONTRARY_POSITION,
   SECTOR_EXPOSURE, DAILY_LOSS, CONSECUTIVE_LOSSES and any other): threshold source, formula, units, intraday vs
   delivery split, observe vs enforce, the exact pass/fail condition and reason text; `_effective_sector_margin`;
   `_count_trailing_losses`; `_resolve_sector` (and the UNKNOWN sector); exceptions and fail-open/fail-closed
   behaviour; what reaches the kill switch (interface; A13 keeps its implementation).
2. In `signals/signal_processor.py` (A06's file; decision content only, D-44 P1): `_enforce_strategy_position_cap`
   L744-780 (the SQL, the floor, the +1, max_concurrent_positions with getattr default 2);
   `_pipeline_for_intent` L782-800 and `_enforce_one_trade_per_symbol_direction` L802-865 (the flag read from the
   risk engine's private attribute, the store query, the executed-status set reused, the book scope); the order
   cap -> direction rule -> approve -> reserve inside `portfolio_lock` on the three paths (L1307-1335, L2138-2170,
   L2474-2500), as the A09 contract (A06 keeps the in-flight counter, status writes and routing).
3. The store reads this part relies on (A03's contract; interface only): which method/SQL, which statuses count, the
   day key.
4. Construction in `main.py` L2896 onwards (A01's file; interface only): parameters passed and their configuration
   keys; defaults left in place.
5. Configuration keys read (risk.*, strategy max_concurrent_positions), code defaults; committed values only;
   production values UNKNOWN.
6. Inherited items to cover from the A09 side (facts only; do not reclassify): A01 C36d (the `_max_open` and
   `_one_trade_per_symbol_direction` private reads); A03 P-07, P-12, P-13, P-14, Q-42; A05 IR-06 (sector data);
   A06 ET-05 (cooldown vs the direction rule); A07 RP-18 (decision handed to A09); and any risk-engine point in the
   Open Issues entries A03-32, A03-33, A05-47, A06-02.

## Output
/home/claude/a09_fieldwork/P03/A09_P03_RISK_ENGINE_AND_CAPS_DRAFT.md, numbered statements P03-S001..., each labelled
with file:line evidence; sections: 1 ApprovalResult and constructor; 2 approve/_approve inputs and reads; 3 the checks
one by one; 4 helpers (sector, trailing losses); 5 failure and exception behaviour; 6 the processor's cap and
direction rules; 7 the admission order under portfolio_lock (contract); 8 main.py construction (interface); 9
configuration keys; 10 inherited items (ID -> statements); 11 UNKNOWNs and points for the AUDIT (no classification).
Save and back up after each section.

## Checker (second helper)
/home/claude/a09_fieldwork/P03/A09_P03_CHECK.md, per statement CONFIRMED / CORRECTED / NOT SUPPORTED, plus
omissions; no edits to the draft; save and back up after each block of 25 statements.
