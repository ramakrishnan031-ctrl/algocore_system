# N4 area 10: strategy screening and hard gate (10 files, 118 selected tests; read in full with helpers)
## Findings
F|A02 T-01|NO|test_strategies.py:246, 258, 283, 518, 613|Unknown field, missing file and wrong syntax are tested; a file that cannot be read or is not valid UTF-8 is not.
F|A07 SX-10|NO|test_step_executor.py:414, 375|Both sides 0 and both keys missing are tested (0.5); one empty side sent as 0.0 and a crossed quote, the reported cases, are not.
F|A08 FC-06|NO|test_sr_v2_zone_cache.py:98, 107|The fake fetcher answers all intervals or none; a partial answer and an empty zone set are not tested.
F|A08 FC-07|NO|test_sr_detector_units.py:111|The prior-day level is handed to the scoring by the test; the function that picks the day is not called. In `test_sr_anchors.py` 111 (a place read later) it runs on three days in a row, where place in the list and date agree.
F|A08 RT-01|NO|test_sr_v2_monitor.py:17, 89-90|The test gives the monitor a clock without time zone. Production gives it the clock with time zone, for which the subtraction fails; the stand-in clock hides the defect.
F|A02 T-02|NO|test_strategies.py:357, 371|The cross-check itself is tested by passing the map path; that no start-up call passes it is not seen.
F|A07 EG-01|NO|test_entry_gate.py:254-1149|Every test calls `add()` itself; that no production code calls it is not seen.
F|A07 RP-03|NO|test_ms3_step_timeout_bounds_caller.py:100-181|One caller only; no second signal has steps waiting when the pool is replaced.
F|A02 K-29|NO|test_fix134_liquidity_check.py:11-39, 232|The check is bound to a stand-in object with the switch set by the test, and the setting's default (on) is asserted; that `main` never passes the setting is not seen.
F|A07 RP-09|NO|test_hard_gate.py:51, 84|The rule is called with a price given by the test; which price the screener passes, and how far the entry differs, is not asked.
## Files
T|test_strategies.py|14|real loader and schema; L268 and L357 read the committed strategies|A helper accepts any exception and then compares the type.
T|test_step_executor.py|12|real steps|L517 checks only that there is a result.
T|test_ms3_step_timeout_bounds_caller.py|8|real executor, 0.05 s limit|
T|test_secondary_screener.py|4|real screener, executor, scorer and store; strategy and quote hand-made|
T|test_entry_gate.py|13|real gate; store real in the seven "b2" tests, hand-made in the others|Would catch a lost or doubled reload of the waiting list and a missed price or time release. L346 covers LONG only.
T|test_hard_gate.py|10|real gate and scorer; executor with fixed step results|Both "enforce" tests ask for the refusal; the committed mode is not looked at.
T|test_sr_v2_zone_cache.py|7|real cache, warmer and zone builder on synthetic candles|
T|test_sr_v2_monitor.py|9|real monitor and store; fake one-minute candles, fixed clock|L98 pins the schema version to 45.
T|test_sr_detector_units.py|17|real pure functions|L70 checks only that some node is found.
T|test_fix134_liquidity_check.py|24|the real method on a stand-in object|L239 is named "paper skips" but only sets the switch off, and L244 checks that `quote` was not called, while the code calls `get_quote_raw`: this check can never fail.
