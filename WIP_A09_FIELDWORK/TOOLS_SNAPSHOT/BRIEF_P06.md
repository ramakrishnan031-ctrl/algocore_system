# A09 PART P06 — STRATEGY GOVERNOR, PERFORMANCE ALLOCATOR AND SHADOW ENGINE (task brief; read BRIEF_COMMON.md first)

## Scope (D-44 P3, P5)
1. `capital/strategy_governor.py` (196 lines) in full: constructor and configuration (system.strategy_circuit_breaker:
   every key, default, the time parse `_parse_hhmm`), `is_paused`, `check` (time windows, thresholds, the pause rule),
   `_get_today_pnl` and `_get_avg_daily_loss` (exact SQL, status filter CLOSED/CLOSED_MANUAL, gross vs net P&L, the
   updated_at day key and lookback window; A03 R-13), `_pause_strategy` (state written, notifier, logging, persistence
   across restart). The builder `_build_strategy_governor` in main.py L846-862 and its call site are A01's (W-23):
   interface only. The three check() call sites in signal_processor (L985, L2088, L2427) and what a pause does there:
   contract only (A06 keeps routing).
2. `capital/performance_allocator.py` (174 lines) in full: compute_weights, _fetch_stats (SQL, status filter,
   window), _StrategyStats, outputs; establish exactly that it is not constructed in the main.py build and that
   perf_weights reach signal_processor as an empty dict (always 1.0), citing every reference (A02 K-09).
3. `capital/shadow_engine.py` (271 lines) in full: ShadowTrade, ShadowEngine (record, on_tick, SL/TGT check, EOD
   close, daily summary, `shadow_trades` persistence SQL); establish that it is never constructed; the documented
   injection via `set_shadow_engine()` that does not exist (A06 EV-10); the A18 boundary and the shadow_trades
   ownership question (A03 H-49: record evidence only; do not decide).
4. The capital-metrics populations: compare, as facts only, the governor's and allocator's trade populations and P&L
   fields with `scripts/compute_strategy_metrics.py` (A07's script; cite A07 SL-08, SL-12; read only to compare). This
   is groundwork for A07-06 (Rama's capital-metrics suspicion): record facts, invent no defect, no classification.
5. Configuration keys read, code defaults; committed values only; production UNKNOWN.
6. Inherited items to cover from the A09 side (facts only; do not reclassify): A03 R-13, H-49; A05 XC-06; A06 EV-10;
   A07 SL-08, SL-09 (records observation), SL-12. Open Issues context (cite, keep unchanged): A05-55, A07-02, A07-03,
   A07-05, A07-06, A07-33 (A07's; cite only).

## Output
/home/claude/a09_fieldwork/P06/A09_P06_GOVERNOR_ALLOCATOR_SHADOW_DRAFT.md, statements P06-S001..., labelled,
file:line evidence; sections: 1 governor; 2 governor call contract (interface); 3 performance allocator and the
perf_weights wiring; 4 shadow engine and shadow_trades; 5 capital-metrics populations compared (facts only); 6
configuration keys; 7 inherited items (ID -> statements); 8 UNKNOWNs and points for the AUDIT (no classification).
Save and back up after each section.

## Checker
/home/claude/a09_fieldwork/P06/A09_P06_CHECK.md, as for the other parts.
