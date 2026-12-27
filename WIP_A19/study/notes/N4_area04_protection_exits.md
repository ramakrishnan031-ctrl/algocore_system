# N4 area 4: protection and exits (9 files, 79 selected tests; read in full with helpers)
## Findings
F|A11 RQ-06|NO|test_tgt_retry.py:225|The test named "never raises on reject" gives only a plain BrokerError, the one class the code catches; no other exception type is given.
F|A11 RQ-26|NO|test_tgt_retry.py:212, 238; test_tick_failsafe_snap.py:88-158|The adapter tests check the snapped price sent to the broker; the retry tests use on-tick prices and never compare the stored price with the sent one.
F|A11 XF-22|NO|test_h2_exiting_close_release.py:116|The exit fill test checks the trade row, the release and the event; no test reads the exit leg's own orders row after the fill.
F|A11 GT-13|NO|test_cnc_gtt_monitor.py:127, 145|Every "gone" case has the GTT in "triggered"; an active GTT with 0 shares held is not built.
F|A11 GT-18|NO|test_cnc_gtt_monitor.py:161, 176|Both re-placement tests succeed; no test makes the second placement fail, and none looks at the trigger prices of the new GTT.
F|A11 FP-36|NO|none in this area|No read test fires a kill from the commit and then looks for the protective orders.
F|A11 RQ-13|NO|test_h3_exit_retry_guard.py:141-183; test_tgt_retry.py:411|The kill check is tested in the retry manager only; the exit retry stand-in has no kill switch at all.
F|A11 RQ-16|PINS|test_fix190_exit_safety.py:62|The sum of several rows of one symbol is asserted as the right net quantity; the stand-in rows carry no product.
F|A11 RQ-20|NO|none|No test of the read areas asks for a market protection value on the emergency exit's fallback.
F|A11 XF-30|PINS|test_h2_exiting_close_release.py:152|A fill for a closed trade is asserted to return with no release and no event; that its quantity and price are recorded nowhere is not asked. An EOD leg in flight is not tested.
## Files
T|test_tgt_retry.py|16|real store, placer, protocol and retry manager; fake adapter|Would catch a lost flag, a retry on a closed trade or without a stop, a repeated crash alert. L424 patches the market hours function, so its real arguments are not checked there (the crash of 2026-06 that L564 names was that very call).
T|test_h3_exit_retry_guard.py|4|real method and store on a stand-in object; placement spied|
T|test_h1_cancel_resting_exits.py|2|real schema store; first test runs two SQL texts held in the test, not the production query|Second test runs the real method.
T|test_h2_exiting_close_release.py|2|real exit-fill method, order manager and store; costs and money object are stand-ins|
T|test_fix190_exit_safety.py|10|real position helper; four tests are about metrics, not exits|L55 asserts that a broker error leads to the intended exit being sent.
T|test_tick_failsafe_snap.py|12 (13 cases)|real adapter with a fake Kite client|L127 parity of the paper and live snap: counts calls (at least 2), so two calls from one mode would also pass.
T|test_cnc_gtt_monitor.py|13|real store, placer, monitor and paper adapter; money object fixed at 12.5|The P&L in L137 is the stand-in's number.
T|test_cnc_gtt_adoption_fix183.py|12|real store, monitor, reconciler, paper adapter|L149 keeps a run without the monitor and asserts the old wrong close (CLOSED_MANUAL) to show the gap.
T|test_f6_leg_held_qty_predicate.py|8|real `_gather` and `_handle_row`; the rest stand-ins|L68 and L78 repeat one state; position rows are plain dicts, holdings too.
