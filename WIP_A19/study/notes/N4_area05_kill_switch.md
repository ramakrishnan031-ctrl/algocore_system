# N4 area 5: kill switch, circuit breakers and recovery (9 files, 103 selected tests; read in full with helpers)
## Findings
F|A04 RL-03|NO|test_fix128_circuit_breaker.py:137, 153, 201|Any general error is asserted to count and three to fire the kill; the abort error raised at a stop is not given, and no test polls while a stop is running.
F|A13 KE-04|NO|test_kill_switch.py:453, 682|The reset test calls `record_success()` itself. That nothing in production calls it cannot be seen from it.
F|A13 KE-09|PINS|test_mc8_async_hardkill.py:238|A second hard kill while the flatten runs is asserted to add nothing (one worker). That a position may appear later is not built.
F|A13 RV-10|PINS|test_liveness_probe.py:110|A stored SOFT_KILL or HARD_KILL is asserted to mean "operator halt" and silence, without looking at who set it or on which day.
F|A13 KE-07|PINS|test_mc8_async_hardkill.py:615|The set of selected trade states (OPEN, PARTIAL, PENDING_FILL) is asserted as it is; no test puts a working entry order beside the kill.
F|A13 KE-11|NO|test_h4_killswitch_retry_rederive.py:114, 126, 136|After the time-out the simulator changes the position at once; a first order that is still open, or another exit already working, is not built.
F|A13 KE-16|NO|test_kill_switch_product_filter.py:23-47|The price helper is replaced by a fixed LIMIT, and the other fake brokers always return a price; the MARKET case of the kill switch is not reached.
F|A13 KE-08|NO|none|No read test makes the read of the trades or of the positions fail.
F|A13 KE-10|PINS|test_mc8_async_hardkill.py:647; test_kill_switch_product_filter.py:65|An accepted order is asserted to be a success (EXITING, succeeded = 1). A fill, or an accepted order that stays open, is not asked.
## Files
T|test_kill_switch.py|35|real KillSwitch and store|Persistence, idempotency, five threads, auto-clear and stale-clear rules are really tested. The clear tests assert that also an emergency HARD_KILL of an earlier day is cleared (1047, 1110). L620 uses a real notifier with the network calls patched.
T|test_mc8_async_hardkill.py|15|real KillSwitch and store, fake broker that blocks; two tests with a replaced flatten|Strong on thread behaviour. L609 and L615 only repeat constants. L433 runs `main._shutdown` with stand-ins.
T|test_h4_killswitch_retry_rederive.py|3|real flatten and store, simulated broker, no waiting|
T|test_h5_killswitch_sweep_product.py|4|real sweep and store|L73 is marked as a replaced contract: delivery positions are spared.
T|test_p1_killswitch_cancel_resting.py|2|real schema; L60 checks a query text held in the test|
T|test_kill_switch_product_filter.py|9|real flatten with four helpers replaced and a stand-in store|L196 checks source text; the sign and quantity of the broker position are not used (direction helper replaced).
T|test_liveness_probe.py|17 (22 cases)|real probe logic with injected reads|L86 checks another script's source text and defaults; L231 reads the committed config.
T|test_fix129_graceful_shutdown.py|6|real OrderMonitor, fake broker|L125 has the check n == 0 only; that the failure is reported is not asked. L150 repeats L82 with five orders.
T|test_fix128_circuit_breaker.py|12|real OrderMonitor, fake broker|L277 and L294 depend on the clock: L294 fails from 00:00 to 00:01, L277 from 23:59 (by reading). L349 has no check.
