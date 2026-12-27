# N4 area 3: capital, sizing and risk limits (13 files, 164 selected tests; read in full with helpers)
## Findings
F|A09 PD-06|NO|test_price_math.py:148-287; test_nocil_clamp_fix.py:85-284|All bands tested are wide (the narrowest is 440 to 503, about 14 %); no narrow band, no unsnapped price without a clamp, no half-tick move and no polarity check without band data.
F|A09 PD-11|PINS|test_fix067_ms1_fresh_anchor.py:244|That a pullback strategy never asks for the live price is asserted as right. The re-anchor tests use one price far from any band; no circuit check on the fresh price is asked.
F|A09 PD-14|NO|none in this area|No NaN or infinite input in any read test of the area.
F|A09 RE-02|NO|test_phase3_delivery_caps_conditional_capital.py:136-217 (177, 203)|Each test raises the other book's caps to 100, so intraday and delivery entries never meet at one cap. L177 asserts the intraday branch does not look at the delivery cap.
F|A09 RE-03|NO|test_phase3_delivery_caps_conditional_capital.py:136, 149|The stand-in money object always reports 0 live reservations, and every delivery trade already has its CNC ENTRY row; the window between them is not built.
F|A09 RE-04|NO|test_risk_engine.py:1057, 1075, 1122; test_one_trade_per_symbol_direction.py:122-241|The test named "concurrent" (1122) writes the first trade's row before the second request; no test holds a reservation of the same symbol without a trade row.
F|A09 RE-15|NO|test_risk_engine.py:378, 409, 471|The in-flight count is always 1, the candidate itself. The state of the finding (another entry with its PENDING_FILL row and its in-flight count at the same time) is not built; the final slot is tested only with an empty database.
F|A09 RE-28|NO|test_risk_engine.py:438, 562, 615|Either rows or reservations are filled, or closed rows beside one reservation; never a reservation-less PENDING_FILL row together with an unplaced reservation.
F|A09 FL-01|NO|none (no unit test names `top_up_reservation`; name search)|The replay tests of test_fund_manager.py (1216-1662) contain RESERVE, COMMIT and RELEASE_USED rows only.
F|A09 FL-03|NO|test_h7_strategy_cap_toctou.py:213, 237|The cap counts tagged reservations straight after `reserve()`; no top-up, restore or replay comes before the count.
F|A09 FL-13|NO|test_b1_reconciler_mtm.py:68, 112|Quotes come for all open trades or for none. The mixed case (one trade without a quote) is not tested.
F|A09 FL-15|NO|test_phase3_delivery_caps_conditional_capital.py:84|All cases use 0.7 and 0.3; no pair that does not add up to 1.0.
F|A09 LR-06|NO|test_fund_manager.py:1216-1662; test_e4_w10_pnl_contract.py:321|A partial close is tested, a restart is tested, never one after the other.
F|A09 LR-17|NO|test_fix1_carried_position_rehydrate.py:195-530|No test closes the carried position after the boot or sells it before the boot, so the carry fields are never asked to go down.
F|A09 GA-01|PINS|test_fix130_strategy_governor.py:222|The alert text is asserted to say both that the strategy RE-PAUSES and that it RESUMES depending on the restart time: the reported behaviour is recorded as an interim ruling (ledger #9, D3).
F|A09 RE-11|NO|test_risk_engine.py:378-677; test_one_trade_per_symbol_direction.py:188|No read test of the area uses a trade in EXITING.
F|A09 FL-16|PINS|test_fund_manager.py:1233, 1606, 1637|Part (2) only: an OPEN trade with a RESERVE row and no COMMIT row is asserted to come back as a live reservation. No test stops between the claim of a close and the release.
F|A09 LR-08|PINS|test_fund_manager.py:1363|A trade without a ledger row is asserted to be skipped with one anomaly and no raise; what its later close does to the money is not tested. EXITING at the restart is not tested.
F|A09 LR-10|PINS|test_fund_manager.py:361, 1553|A profit is asserted to be available at once in the bucket.
F|A04 CG-07|PINS|test_e4_w10_pnl_contract.py:552, 570, 588|A costing failure returning 0.0 with one ERROR line is asserted as right; the missing mark on the stored row is not asserted either way.
## Files
T|test_fund_manager.py|27|real FundManager and StateStore, ledger rows real|Commit, excess, deficit, restart replay, tampered ledger raises. Would catch a replay that loses or doubles a chain, a wrong day, or a write during replay.
T|test_risk_engine.py|23|real RiskEngine and StateStore; hand-made money object and kill switch|L496 `test_daily_trades_at_limit` never calls the engine: it only counts rows, although its name and text say "rejected". L1145 passes through the duplicate check, as its text says.
T|test_fix1_carried_position_rehydrate.py|10|real FundManager and store|Carried delivery: boot, morning sync, any swept balance; strong.
T|test_h7_strategy_cap_toctou.py|7|real FundManager, store and one method of SignalProcessor; 6 threads|L103 also runs a hand copy of the old pattern and asserts that it breaks the cap (needs real thread timing, 0.02 s sleep). L179 is a source text count.
T|test_tick2_pipeline_scoped_daily_gate.py|16|real store query; last test a stub|L227, 238, 249 check source text.
T|test_phase3_delivery_caps_conditional_capital.py|11|real engine, store, one real FundManager|
T|test_one_trade_per_symbol_direction.py|19|real store and one real method|L98 reads the committed config (rule on). The class at 202 repeats 122, 137, 152 and 172.
T|test_fix130_strategy_governor.py|9|real store, real governor|L124 `... or True` can never fail (L123 before it is a real check).
T|test_b1_reconciler_mtm.py|6|one real reconciler method, real FundManager, fake quotes|L136 "PAPER and LIVE": runs the same code twice with the same input.
T|test_fix067_ms1_fresh_anchor.py|7|real `_process_one`, recording doubles|Expected prices are computed with the same functions the code uses (`_derive_prices`), so an error inside them is not seen here. L201 source text.
T|test_nocil_clamp_fix.py|11|real protocol; fake broker|L214 and L287 source text.
T|test_price_math.py|8|real functions|
T|test_e4_w10_pnl_contract.py|10|real FundManager, reconciler, GTT monitor and cost rates file|L539 "paper and live book identical costs" calls the same function twice with the same arguments: it cannot show a difference.
## Weak assertions, whole suite, by program (tools/weak.py; crash_test left out)
`or True` 1 (test_fix130_strategy_governor 124); `assert True` only 1 (test_phase18_batch1 33); only hasattr or callable 10 tests (6 in test_fix129_cold_start_safety, test_fix131_wal_checkpoint 26, test_fix133_angelone_stub 52, test_fix136_batch9 417, test_invariant 507); a check inside a swallowed try 1 (test_full_signal_flow 336); a plain return before the checks 2 (test_fix129_rejection_handling 233, 274); `>= 0` of a value that cannot be negative by its meaning 9 lines in 7 files.
