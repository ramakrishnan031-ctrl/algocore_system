# A09 PART P01 — PRICE DERIVATION AND PRICE MATH (task brief; read BRIEF_COMMON.md first)

## Scope (D-44 P1, P4, P5)
1. `orders/price_math.py` (377 lines, A09's file), every function and constant: DEFAULT_TICK, round_to_tick (modes),
   tier_slippage_tolerance_rs, _is_long, calc_sl_price, calc_tgt_price, EMERGENCY_EXIT_BUFFER_PCT,
   marketable_limit_price, DEFAULT_SL_LIMIT_OFFSET_PCT, calc_sl_limit_price, calc_gtt_limit_price,
   DEFAULT_CIRCUIT_MARGIN_PCT, ClampResult, clamp_exit_into_band: formula, inputs, units, rounding, validation,
   edge cases (zero/negative/invalid, direction strings), exceptions, return contract. List every non-test caller
   (file:line, owner topic from the index) at the interface only; callers' sequencing is theirs (P5).
2. A09 decision content in `signals/signal_processor.py` (A06's file; study the decision content only, not A06's
   orchestration): `_derive_prices` L1748-1899 (MARKET/LIMIT entry, entry_offset_pct, FIXED_PCT and ATR fallback /
   atr_fallback_mode HALT, sl_min_pct/sl_max_pct bounds, 09:15-09:30 gap buffer and its /100 unit at L1883, rejects);
   `_derive_target` L1901-1953 (FIXED_PCT, RISK_REWARD, ATR fallback, tgt_min_pct reject); the live-quote re-anchor
   L1081-1106 (price basis only; A04 owns get_quote); the retest pricing L2436-2467 and `_retest_entry_estimate`
   L2642-2661 (A09's use of A08's band and retest_sl_buffer_pct; A08 keeps their meaning; do not answer A08-29); the
   gate path's stored prices L2095-2097 (interface only). For each admission path (FCFS, enforce/admit_prepared, gate,
   retest), tabulate which entry/SL/TGT values are computed, re-computed or read, and which values go to the sizer, the
   alert, the order placer (A10) and the V3 build (A18, interface only).
3. Record (P2) the exact code effects behind A02's T-07, T-12 and A02-03 as A09-side code facts, not as a
   confirmation; A06-09 stays OPEN.
4. Note where entry, stop and target are or are not rounded to tick on A09's side, and the two target formulas
   (`_derive_target` vs `calc_tgt_price` used by A10/shadow tracker) as facts.
5. Configuration keys read by this part (strategy fields and system keys such as atr_fallback_mode, tgt_min_pct):
   name, where read, default/fallback in code. Values from config files as committed values only; production values
   UNKNOWN.
6. Inherited items to cover from the A09 side (record the facts; do not reclassify): A01 C36d; A04 OA-36, CG-12;
   A05 XC-04; A06 WA-07; A07 HG-06, HG-07, HG-28, RP-09, RP-16, RP-18, EG-24; A08 RT-32.

## Output
/home/claude/a09_fieldwork/P01/A09_P01_PRICE_DERIVATION_AND_PRICE_MATH_DRAFT.md with numbered statements
(P01-S001, P01-S002, ...), each with its label and file:line evidence; sections: 1 price_math functions; 2
_derive_prices; 3 _derive_target; 4 re-anchor; 5 retest pricing; 6 per-path value table; 7 T-07/T-12/A02-03 facts; 8
tick rounding and the two target formulas; 9 configuration keys; 10 inherited items (ID -> statements); 11 UNKNOWNs
and points for the AUDIT (no classification of findings). Save and back up after each section.

## Checker (second helper)
Reads the draft and the code, checks every statement against the cited lines, and writes
/home/claude/a09_fieldwork/P01/A09_P01_CHECK.md: per statement CONFIRMED / CORRECTED (with the correct fact and
lines) / NOT SUPPORTED, plus anything in scope the draft missed. The checker does not edit the draft. Save and back
up after each block of 25 statements.
