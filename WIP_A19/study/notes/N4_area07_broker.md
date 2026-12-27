# N4 area 7: broker adapter and login (5 files, 54 selected tests; read in full with helpers)
## Findings
F|A04 RD-01|NO|test_zerodha_adapter.py:997, 1707-1876|The 429 tests use `place_order` only, and the bucket test does not call `get_quote_raw`.
F|A04 OA-16|PINS|test_mis_market_protection.py:153, 239|That every other caller sends no protection value, MARKET orders included, is asserted as right.
F|A04 AU-09|NO|test_fix128_token_monitor.py:112-141; test_h13_token_monitor_relatch.py:96|The callback never fails in a test; that it is called once while the token stays rejected is asserted.
F|A04 OA-08|NO|test_zerodha_adapter.py:295, 351|FAILED is asserted for an input error; the time-out test checks the error class only and does not look at the order's state.
F|A04 RD-05|NO|test_zerodha_adapter.py:487|Only a well-formed answer is given.
F|A04 RD-06|NO|test_zerodha_adapter.py:506, 516|Only complete answers are given (the wrapped form of an earlier fault is covered by 516).
## Files
T|test_zerodha_adapter.py|22|real adapter, limiter, resolver and state machine; fake Kite client whose `quote` takes several names|The live place, cancel, modify, position, margin and quote paths are really run against a fake client; the error translation uses the real error classes of the library.
T|test_mis_market_protection.py|13 (27 cases)|real unit and real adapter, fake broker|L166 re-creates the library's own encoding by hand.
T|test_fix128_token_monitor.py|12|real monitor|L190 checks nothing when run after 23:58; L181 patches the window to the whole day.
T|test_h13_token_monitor_relatch.py|4|real monitor, real library errors|
T|test_auth_recovery.py|3 (cases by parameter)|real functions|Text classification only.
