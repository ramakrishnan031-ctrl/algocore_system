# N4 area 6: end of day and square-off (6 files, 127 selected tests; read in full with helpers)
## Findings
F|A03 P-01|NO|test_eod_squareoff.py:605|The store is a stand-in there, so the update always "works"; no test makes the write-ahead row fail or be missing.
F|A12 AM-02|NO|test_mis_autosquareoff.py:819-849|No test of the file gives the unit a `notifier` (name search: 0 hits); only the other alert route is tested.
F|A12 AM-06|NO|test_mis_squareoff_restore_and_settle.py:54, 137-580; test_mis_autosquareoff.py:328, 361|About 20 tests assert that the stop is placed again. Their stand-in row carries `transaction_type`, `order_type` and `variety`; the real query (core/state_store.py L1739-1745) returns none of the three. The stand-in hides the defect.
F|A12 EQ-13|NO|test_state_store.py:881; test_eod_squareoff.py:210, 1045|The query is asserted to return PENDING_FILL trades, and the end-to-end cancel test creates its trade through `create_trade`, which writes that state. A trade that went through the order placer is PENDING, the point of the finding; no test has one.
F|A12 EQ-21|NO|test_eod_squareoff.py:907|The test is named "restart after 15:30: no fire, critical logged", but it only builds the object: it calls neither the restart recovery (`post_wire_init`) nor `check_and_fire`, and checks no log.
F|A14 DV-01|NO|test_mis_squareoff_notifier.py:317, 329|A failed channel is always one that raises; a function that answers false or "no success", as the two real ones do, is not given.
F|A12 AM-08|PINS|test_mis_squareoff_restore_and_settle.py:108, 126|COMPLETE is asserted to count as a confirmed cancel. test_mis_market_protection.py:592 checks the re-read in PASS_2 only.
F|A12 EQ-02|NO|test_eod_squareoff.py:167, 178|A kill set before the run is respected; a kill raised during the run is not built.
F|A12 EQ-09|NO|test_eod_squareoff.py:1303 (1313), 1994|In the test of the end-of-day exit the SHORT trade's broker position is given with a positive quantity, which the broker's own sign would not allow; no opposite sign and no second trade in one symbol. The other sweep, for positions without a local trade (1994), is tested with the right sign.
F|A12 EQ-19|NO|test_eod_squareoff.py:1330|The cancel always succeeds and the position does not change between the read and the MARKET order.
F|A12 EQ-28|NO|test_eod_squareoff.py:1563, 759|After a failed read of the positions only the quantity is checked, not the counts; the failure that is counted is a refused placement.
F|A12 AM-03|NO|test_mis_autosquareoff.py:227, 305|Every MIS position is asserted to be selected without any local trade; the question whose position it is, is not asked.
F|A12 AM-04|PINS|test_mis_autosquareoff.py:557, 565, 572|A PASS_2 at 15:13, after its cutoff, is asserted to go on ("NEVER skip"). A start long after the market close is not tested.
F|A12 AM-05|NO|test_mis_autosquareoff.py:305-325|No test asks for an orders row or a trade change after the exit.
F|A12 AM-07|NO|test_mis_autosquareoff.py:472|The retries tested are failed reads; a retry after an accepted exit, and an accepted exit that is later refused, are not built.
F|A12 AM-15|NO|test_mis_autosquareoff.py:328|One refused cancel is asserted to block the exit; the refusal of a leg that has already ended at the broker is not built.
## Files
T|test_eod_squareoff.py|39|real EodSquareoff; store a stand-in in 38 tests, real in 1 (1045); broker, money and kill switch stand-ins|L885 ("logs warning") has no check at all, its own comment says so. L230 (delivery orders not cancelled) gives an empty list, so it cannot fail for the reason in its name.
T|test_fix063_two_pass_eod.py|3|real unit, `spec` stand-ins; three store methods replaced|The placement stand-in returns a pair of texts instead of an order object; only `positions_attempted == 1` is checked, not the success.
T|test_mis_autosquareoff.py|23|real unit; fake broker and store|L637 repeats two constants; L723 tests its own detector. L680 reads the committed config.
T|test_mis_squareoff_restore_and_settle.py|29 (33 cases)|two methods of the real unit on an object made without its constructor|See AM-06.
T|test_mis_squareoff_notifier.py|9 (12 cases)|real notifier, recording channels|Time-out behaviour is really tested. L427 is a source text check, L437 constants.
T|test_state_store.py|24|real store|Good base tests of transactions, foreign keys, selections and one-way state changes.
