# A11 P3 CHECK — SMART TARGET, BREAKEVEN AND STOP-LOSS BREACH (checker: P3 checker, Round 4, run 7 of 16)

- Draft checked: /home/user/a11_fieldwork/P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md (P3-S001 to P3-S118)
- Draft SHA-256 at start: 0e70458c50677471b364ad0da80382cf5f90c96b59fd6d8e148a51917fac2fa4 (MATCH with the expected value)
- Checker brief SHA-256: c963ee86270244b41780f848818353459ad74586ca79d23062c41e7de64edb4b (MATCH)
- Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba (MATCH)
- Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878
- Check started: 11-Dec-2026 17:41 IST

## A. Verdict table (statement | verdict | note)
STATUS: IN PROGRESS (continues at P3-S003)

Abbreviations as in the draft (OP, OM, CO, STM, BEM, SBM; ZA broker/zerodha_adapter.py). All references at the
baseline. Every fact below was re-read from the code by the checker; the P1, P2 and P4 drafts and checks were used as
leads only.

| Statement | Verdict | Note |
|---|---|---|
| P3-S001 | CONFIRMED | main.py L2973-2988 (4-space indent, main() body, no condition); arguments at L2974-2979, L2982, L2985-2987; on_critical_failure not passed (STM L94 default None, stored L106); set_instrument_cache main.py L2989, STM L153-155; no mode branch in STM L86-151. |
| P3-S002 | CONFIRMED | STM L100-107, L110, L116, L120, L122-123, L129, L139-147, L150-151; EffectCounter/handle core/effect_telemetry.py L102-114; register_on_candle_close data/candle_store.py L197-201 (`fn not in` list; bound methods of one instance compare equal). |
| P3-S005 | CONFIRMED | main.py L3974-3977 at main() body level; entry point L4285-4293 (TradingSystemError -> "system_error", exit 1; Exception -> "unexpected_error", exit 2). |
| P3-S006 | CONFIRMED | main.py L1599, L1603; L1747-1764, L1767-1776, L1787-1794; call at L4252 (argument L4255) after `_shutdown_event.wait()` L4249. |

## B. MISSED items
STATUS: IN PROGRESS

## C. Inherited items and M1 records
STATUS: IN PROGRESS

## D. Writer's open points
STATUS: IN PROGRESS

## E. Summary counts
STATUS: IN PROGRESS
