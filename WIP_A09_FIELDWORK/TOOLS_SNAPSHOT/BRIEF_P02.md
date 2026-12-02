# A09 PART P02 — THE POSITION SIZER (task brief; read BRIEF_COMMON.md first)

## Scope (D-44 P1, P5)
1. `capital/position_sizer.py` (822 lines, A09's file) in full: SizingResult (every field and its meaning);
   PositionSizer constructor (every parameter, default, validation, and the delivery-scoped `_require_delivery`);
   `calculate` (the *args/**kwargs wrapper) and `_calculate`: every route and formula (risk budget, stop distance,
   qty_by_risk, effective entry with entry_offset_pct, leverage map and the optional broker_adapter live-margin branch,
   qty_by_capital from the fund manager's bucket, qty_by_concentration, max_position_value_pct cap, the tier
   multiplier and its ON/OFF switch `enabled` with `flat_value_rs`, perf_weight, the effective-multiplier clamp, lot
   size and the instrument cache, min_qty_threshold, lot_skew_rejection_threshold), units and rounding at each step,
   invalid, zero, missing and extreme inputs, every failure constraint code and reason text, logging (`_warn`), and the
   intraday vs delivery (bucket) split. Also any breakdown/audit dict it returns (used by A10's trades sizing audit at
   the interface).
2. What the sizer reads from the fund manager (methods, buckets, totals) — the reads only; the fund manager itself is
   parts P04/P05.
3. Construction in `main.py` L2840 onwards (A01's file; interface only): which parameters are passed, which are left
   at defaults (no broker_adapter; A04 RD-10, CS-07), and where each passed value comes from (configuration key).
4. Call sites in `signals/signal_processor.py` (A06's file) L1112, L2108, L2455: the arguments passed (entry, SL,
   intent, tier, lot size, perf_weight; note entry_offset_pct is not passed) and how the result is used
   (success/constraint -> _PipelineReject code; qty to reserve/approve). Contract only; A06 keeps orchestration.
5. Configuration keys read by this part (position_sizer.* and leverage), with code defaults; committed values only;
   production values UNKNOWN. Compare constructor defaults with configured values where A02 K-08/V-33 point to it.
6. Inherited items to cover from the A09 side (facts only; do not reclassify): A01 M-28 (unknown-product fallback);
   A02 V-27, V-33, K-06, K-08, K-09; A04 RD-10, CS-07; A05 IN-09 (cache miss for lot size); A07 QS-01, QS-05 (the
   tier input).

## Output
/home/claude/a09_fieldwork/P02/A09_P02_POSITION_SIZER_DRAFT.md with numbered statements (P02-S001, ...), each
labelled with file:line evidence; sections: 1 SizingResult and constructor; 2 formula walk-through route by route; 3
constraints and failure codes; 4 fund-manager reads; 5 main.py construction (interface); 6 signal_processor call
contract (interface); 7 configuration keys and defaults; 8 inherited items (ID -> statements); 9 UNKNOWNs and points
for the AUDIT (no classification). Save and back up after each section.

## Checker (second helper)
As in BRIEF_P01: /home/claude/a09_fieldwork/P02/A09_P02_CHECK.md, per statement CONFIRMED / CORRECTED / NOT
SUPPORTED, plus omissions; no edits to the draft; save and back up after each block of 25 statements.
