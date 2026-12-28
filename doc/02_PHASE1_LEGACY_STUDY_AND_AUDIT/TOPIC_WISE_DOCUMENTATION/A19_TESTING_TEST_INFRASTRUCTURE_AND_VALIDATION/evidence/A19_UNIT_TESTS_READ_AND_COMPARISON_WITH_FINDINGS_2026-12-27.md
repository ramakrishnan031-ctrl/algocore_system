# A19 STUDY evidence: the unit tests read, and the comparison with the inherited findings

**Status:** APPROVED — evidence for the A19 STUDY, approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81). Checked by Claude against its sources in a separate pass (the STUDY, section 1.5, with its limits); no independent helper checked it (D-80, D4); passed, with the STUDY, by ChatGPT's step-5 review (28-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A19 opening commit was verified (D-80). Revision 1, 2026-12-28: after ChatGPT's review, UT-S002, S016 and S020 brought into line with the new inventory; the comparison unchanged. Approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81): status marked APPROVED; content unchanged.
**Purpose:** What the selected unit test files really exercise, and whether the tests that were read would have shown the findings of the approved records chosen for the twelve areas: 94 files, 1,162 test functions, 121 findings. IDs: UT-S statements, UT-U UNKNOWN, UT-F files, TF findings.
**Source:** the test files at `970aabf3`, read as text on 27-Dec-2026; the approved AUDIT records and the Audit Findings Register at `55ceb355`. Nothing was run. The choice of findings and tests was fixed before the reading: `A19_MANIFEST_TWELVE_AREAS_2026-12-27.md`; what changed afterwards stands in section 4.
**Related documents:** `A19_STUDY_2026-12-27.md`; the other evidence files of A19.

All unit tests are in `tests/unit/`. A number after a file name is the line in it. "Read 47 of 126" means: 47 test functions with the helpers and fixtures they use; the other 79 are listed only.

## 1. How to read the answers

- UT-S001: the question for each finding was: with the reported behaviour in the code, would one of the tests that were read fail? The answer is INTERPRETATION: it follows from reading the test and the approved finding, not from a run.
- UT-S002: it speaks of the read tests only. Whether an unread test would show a finding is UNKNOWN / NOT ESTABLISHED (UT-U001). Files were chosen because they name the part or the behaviour concerned; the other 260 unit test files, and the unread tests of the files read in part, were searched by name only. The 34 set-aside files among them were left out of these searches (FI-S005).
- UT-S003: the answer says nothing new about the finding itself, its classification or its treatment. These stay as the topic that owns them recorded them.
- UT-S004: classes: "KNOWN DEFECT, given" and "contested" as in section 10 of the approved records; "ISSUE [n]" with the ground of the manifest: [1] a wrong, repeated or missing order, [2] a position without protection, [3] a limit passed by, [4] a record that differs from the broker's, [5] one of these without an alert.

| Code | Meaning | Findings |
|---|---|---|
| P | A read test asserts the reported behaviour, or a named part of it, as right. It passes because of the behaviour and would fail if that were changed. | 18 |
| B | The tests run the part, but the case of the finding is not built. | 54 |
| S | A stand-in or a ready-made value stands where the fault lies, so the test cannot meet it. | 17 |
| W | The test calls the part itself; that the real program does not call it, or calls it differently, is not seen. | 10 |
| A | The code concerned runs in a read test, but the wrong result is not looked at. | 12 |
| N | No read test reaches the place. | 10 |
| | **All** | **121** |

- UT-S005: code P is given only where a change of the reported behaviour itself would make the test fail. Where a test asserts a neighbouring case as right and a repair could leave it green (A12 AR-28, AR-11, AM-15; A13 KE-09; A06 WD-04, WD-07; A01 C9), the finding has code B and the row says what is asserted.

## 2. Results

- UT-S010 INTERPRETATION: none of the 121 findings would have made one of the read tests fail. For 103 the tests pass beside the behaviour; for 18 a test asserts it as right. This holds for the 66 KNOWN DEFECT findings compared (62 and 4) and for the 55 ISSUE findings (41 and 14).
- UT-S011 INTERPRETATION: this is not a statement that the suite finds nothing. The findings are those that were still in the code at the baseline; a fault that a test had shown before would normally have been repaired and is not among them. The comparison therefore says where the tests were blind, not how many faults they stopped.
- UT-S012 FACT: the clearest cases in which a stand-in differs from the real part in the very point of the finding: the row of the square-off tests carries three fields that the real query does not return (A12 AM-06; `test_mis_squareoff_restore_and_settle.py` 54); the holiday list is given as text, the real one holds date objects (A01 C10g; `test_startup_checks.py` 896); the zone monitor gets a clock without time zone, the real one has it (A08 RT-01; `test_sr_v2_monitor.py` 17); a short position is given with a positive quantity (A12 EQ-09; `test_eod_squareoff.py` 1313); the stand-in money object always reports no live reservation (A09 RE-03).
- UT-S013 FACT: tests that check little or nothing in spite of their names, among the tests read:
  - no check at all: `test_eod_squareoff.py` 885; a check that can never fail beside another one: `test_fix130_strategy_governor.py` 124 (`or True`), `test_fix134_liquidity_check.py` 244 (looks at a function that the code does not call); a check that cannot fail for the reason in the test's name: `test_eod_squareoff.py` 230 (the list of orders is empty);
  - the code named is not called: `test_risk_engine.py` 496, `test_interactive_startup.py` 257, `test_eod_squareoff.py` 907;
  - a copy of the production loop inside the test is run instead of the loop: `test_webhook_receiver.py` 914, 1338, 1373;
  - only the existence of a function is checked: six of eight tests of `test_fix129_cold_start_safety.py` (99 to 137);
  - the test returns before its checks when its set-up did not work: `test_fix129_rejection_handling.py` 233 and 274.
- UT-S014 FACT: tests named as a comparison of PAPER and LIVE that run the same code twice with the same input, so that they cannot show a difference: `test_ramcoind_dup_exit_fix.py` 200 and 339, `test_b1_reconciler_mtm.py` 136, `test_e4_w10_pnl_contract.py` 539, `test_signal_processor.py` 2369. `test_tick_failsafe_snap.py` 127 asks for at least two calls and would also accept two from one mode.
- UT-S015 INTERPRETATION: tests whose result depends on the time of day: `test_fix128_circuit_breaker.py` 294 fails in the first minute of a day and 277 in the last, `test_fix128_token_monitor.py` 190 checks nothing after 23:58, `test_webhook_receiver.py` 755 decides nothing when its two messages fall into different five-minute slots.
- UT-S016 FACT: several tests check the text of a source file instead of its behaviour (named in the tables; for the suite without the set-aside files 51 uses in 26 files, FI-S014). They fail when a line is rewritten and pass when the behaviour changes elsewhere.
- UT-S017 INTERPRETATION: the strongest sets among those read, because a real store and several real parts work together and wrong results are looked for: `test_a1e1_recovery_matrix.py` (money, ledger and trade after a lost answer), `test_terminal_state_write_guard.py` (it removes the trigger to show that the test then fails), `test_fix1_carried_position_rehydrate.py`, `test_mc8_async_hardkill.py`, `test_kill_switch.py`, the replay tests of `test_fund_manager.py`, `test_migration_guard.py`, `test_instance_lock.py` and the guards of area 12.
- UT-S018 FACT: `main.py` is tested with nearly all classes replaced (`test_main.py`), so that sequence and exit codes are seen, but not what it hands to the parts. Findings of wiring (code W) can therefore not appear there.
- UT-S019 FACT: the broker is a stand-in in every read test. Its answers are those the test's author expected; that the real broker answers so cannot be learnt from the tests.
- UT-U001 UNKNOWN / NOT ESTABLISHED: whether one of the unread unit tests would show one of the findings.
- UT-U002 UNKNOWN / NOT ESTABLISHED: which of the read tests passed at the baseline.

## 3. The twelve areas

### Area 1. Order placement and order states

9 files, 132 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F001 | `test_order_placer.py` | 47 of 126 | real OrderPlacer, OrderManager, StateStore (temporary file, core/schema.sql), protocols, EventBus; hand-made broker, hand-made FundManager (accepts any call), MagicMock OrderMonitor and CostCalculator; TestBl12 uses the real monitor and state machine | Would catch: failure without release, exits not placed after a fill, wrong sides, SL order type, hard kill not called on unprotected position or failed order insert, 429 retry count, double close, reload of exit legs. Exit quantity is tested by calling place_exits with the quantity itself, not through a smaller fill (535). Name of L470 says SL-M, it asserts SL. The hand-run list at the end names 7 tests that no longer exist (5009-5013, 5092, 5097), so running the file by hand stops with an error before the first test. |
| UT-F002 | `test_order_monitor.py` | 17 of 49 | real OrderMonitor, OrderStateMachine, EventBus, StateStore for the reload; scripted broker | Would catch: missing or doubled fill event, wrong terminal state, timeout cancel not sent, partial termination event missing. L995 is named "cleanup" and asserts that nothing is cleaned (left to the reconciler). |
| UT-F003 | `test_order_manager.py` | 10 of 10 | real OrderManager and StateStore | Close rules, net result, 10x limit, double close, closed by reconciler. |
| UT-F004 | `test_a1e1_orphan_recovery.py` | 12 of 12 | real tag matching function and real store updates; no broker, no reconciler cycle | Match, absent, ambiguous, one-time status change. |
| UT-F005 | `test_fix068_timeout_recovery.py` | 7 of 7 | state machine real; placer with every collaborator a plain Mock | UNKNOWN_IN_FLIGHT, no release, queue. Nothing checks what happens to the queue later. |
| UT-F006 | `test_fix073_eod_entry_cutoff.py` | 5 of 5 | real placer, store, MarketWindows; engine, broker, money and monitor hand-made | Refused at and after the cut-off, allowed before, no check without market_windows. The stored final status (REJECTED) is not asserted. |
| UT-F007 | `test_fix129_rejection_handling.py` | 5 of 5 | real placer and store; MagicMock notifier | L210 and L255 return without any check when no ENTRY is found in the fill map (L233-236, L274-276): such a run would count as passed. |
| UT-F008 | `test_fix130_partial_fill.py` | 5 of 5 | real monitor and state machine; fake broker | First partial on ENTRY cancelled at once; SL and TGT not. |
| UT-F009 | `test_mis_blocklist.py` | 24 of 24 | real blocklist and screener hook; placer with MagicMocks | L238 reads the committed config and pins filter enabled and shadow true. L247 checks source text only. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-001 | A03 R-04 | The EventBus order-status writer overwrites every completed order's fill quantity and price with the watch entry's stale values | KNOWN DEFECT, given | S | test_order_placer.py:1534 (set-up 1524-1528), test_order_monitor.py:294 | The only read test that checks fill quantity and price in the `orders` table after COMPLETE first writes the right values into the watch entry by hand (comment L1524 "monitor's poll would do this") and calls `_safe_transition` directly, so the step that leaves the values stale is not in the test. The monitor's own COMPLETE test checks the OrderFilled event only, no `orders` row. |
| TF-002 | A03 E-09 | The MIS blocklist counts a learned block as persisted even when the persist failed | KNOWN DEFECT, given | B | test_mis_blocklist.py:62, 98 | Persistence is tested only when it works, and a damaged file when read; no test makes the write fail or reads the persisted counter. |
| TF-003 | A04 MO-03 | The monitor reads `status_message` from the history entry, which carries the broker's text as `rejection_reason`, so no broker rejection text ever leaves the monitor | KNOWN DEFECT, given | S | test_order_monitor.py:89-97, 395; test_fix129_rejection_handling.py:210 (245) | The monitor tests build every history entry with an empty `rejection_reason` and assert no text. The alert test publishes an event that already carries "Insufficient margin", so the monitor's missing hand-over is stepped over. |
| TF-004 | A04 MO-09 | Rehydration's one-step bring-forward cannot reach OPEN, PARTIAL or TRIGGER_PENDING from PENDING, so a reloaded order whose first polled status is COMPLETE, CANCELLED or (…) | KNOWN DEFECT, given | B | test_order_monitor.py:887, 919 (932) | One test reloads PENDING orders but never polls them; the test that polls after a reload seeds SUBMITTED. The failing pair (PENDING row, first poll COMPLETE) is not tested. |
| TF-005 | A10 AS-08 | `_handle_placement_failure`: the "ORDER REJECTED" alert runs before the broker cancel, against the docstring's "Cancellation is first"; the alert is titled "ORDER (…) | KNOWN DEFECT, given | A | test_fix129_rejection_handling.py:137, 210 (251) | Only severity WARNING and the symbol in the title are asserted; the second test accepts "REJECTED" or the symbol. No test records the order of alert and cancel, or the title for another final status. |
| TF-006 | A10 AE-16 | The FIX-073 EOD cut-off: checked with an IST `now` as the A01 contract requires and refusing a late entry as REJECTED, but checked once, before the two rate-limited (…) | KNOWN DEFECT, contested | S | test_fix073_eod_entry_cutoff.py:201, 230, 262, 289 | The clock is patched to one fixed time for the whole call, so time cannot pass between the check and the broker call. |
| TF-007 | A10 AE-07 | Route asymmetries and the FIX-069 re-queue: the differences between the three routes follow their own design texts, but the route-1 re-queue retries the whole signal (…) | ISSUE [1] | B | test_order_placer.py:3566, 3623, 3675 | The retries inside `place()` are tested for the 429 error; no read test of this area drives the caller's re-queue after a second `place()`. |
| TF-008 | A10 AL-01 | Events that find no fill-map entry are dropped by all three handlers with no log, alert or handoff; the code's comment calls such an event "not our trade", but after a (…) | ISSUE [2] | P | test_order_placer.py:1020, 4080 | An unknown id "does nothing" is asserted as right (nothing committed; no log or alert looked at), and a working ENTRY order is asserted to be left out of the reload. |
| TF-009 | A10 AL-02 | A failed fill-timeout cancel (route R5) reaches A10 as a zero-fill FAILED: A10 releases the reservation, marks the trade FAILED and sends "Broker rejected entry order (…) | ISSUE [2] | P | test_order_monitor.py:510 | Monitor half only: a refused cancel at the fill timeout is asserted as state FAILED, order no longer watched, orphan callback called. The placer half (zero-fill FAILED releases the money) is asserted for CANCELLED, REJECTED and EXPIRED at test_order_placer.py:4219, 4258, 4289. No test joins the two. |
| TF-010 | A10 AL-03 | A failed first-PARTIAL or stuck-partial cancel (routes R3 and R4) publishes nothing: A10 keeps a stale fill-map entry until process exit, the reservation stays held, the (…) | ISSUE [2] | B | test_fix130_partial_fill.py:52, 108, 146 | The fake adapter has a switch for a refused cancel, but no test of the file sets it to False; every partial cancel succeeds. |
| TF-011 | A04 MO-02 | The mapping uses the polled fill only on PARTIAL and COMPLETE rows: OM5's quantity rule is not implemented, and a fill reported on an OPEN-set row or on a CANCELLED or (…) | ISSUE [4] | B | test_order_monitor.py:1136, 1246 | In both tests the partial quantity arrives first on a PARTIAL row and the later CANCELLED or REJECTED row repeats the same figures; a fill reported only on the last row is not tested. |

### Area 2. Reconciliation and broker state

7 files, 105 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F010 | `test_order_reconciler.py` | 36 of 97 | real reconciler and StateStore; MagicMock broker, money, kill switch and notifier (default snapshot is a real CapitalSnapshot) | Would catch: manual close, partial close and its release, recovery stop on both sides, a duplicate recovery stop, missing exits, over-sell guard and clamp, orphan order after 3 cycles, position read failure. `_Position` helper default product MIS. Names of 1130 and 1215 say SL-M, they assert SL. |
| UT-F011 | `test_reconciler_product_filter.py` | 13 of 13 | real reconciler; MagicMock broker and kill switch | Product filter of the kill flatten. L233 and L242 check source text (L242 counts callers in the text of the module). |
| UT-F012 | `test_ramcoind_dup_exit_fix.py` | 24 of 24 | real reconciler, store, and for 445-477 the real placer; hand-made broker | Duplicate SL and TGT, skip of the recovery stop, over-sell. The PAPER and LIVE comparisons (200, 339) only change `_mode`, a field the tested code does not read, by the tests' own words "no mode branch". |
| UT-F013 | `test_a1e1_recovery_matrix.py` | 16 of 21 | real reconciler, FundManager, OrderManager, StateStore and ledger; fake broker lists | The strongest set read so far: money, ledger and trade status are checked together after a lost answer from the broker. L526 uses the real ZerodhaAdapter in paper mode. |
| UT-F014 | `test_emergency_exit_tag_fix.py` | 6 of 6 | real adapter with a hand-made broker client that refuses tags over 20 characters | Tag length. |
| UT-F015 | `test_mo1_flatten_quote_key.py` | 2 of 2 | one reconciler method on a stand-in object | Quote key and priced exit. |
| UT-F016 | `test_fix129_cold_start_safety.py` | 8 of 8 | real store in two tests | Six of the eight (99-137) assert only that a method exists (`hasattr`); the class text says they document that the restart safety is "already satisfied". They would pass whatever the methods do. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-012 | A12 AR-28 | CHECK2 recognises the system's own filled entry only while its trade is PENDING or PENDING_FILL: a timed-out or force-cancelled entry that filled is filed as an (…) | KNOWN DEFECT, contested | B | test_reconciler_product_filter.py:55, 171; test_order_reconciler.py:935; test_a1e1_recovery_matrix.py:333-596 | Only a PENDING_FILL trade is handed to the in-flight check; without a kill the answer COSMETIC and no order are asserted for one look (no limit over cycles is asked). No test gives an UNKNOWN_IN_FLIGHT, FAILED or CANCELLED trade beside a filled position to CHECK2. The recovery matrix covers the timed-out entry on another route (matching the tag in the order list), not the case where that route has given up. |
| TF-013 | A12 AR-29 | CHECK2 takes the normal GTT sale of a carried delivery position for an over-sell by the system and sends a MARKET BUY (MIS) for the quantity sold | KNOWN DEFECT, contested | B | test_ramcoind_dup_exit_fix.py:51, 358, 376 | The broker row in the over-sell tests has no product field at all, so the product question cannot be asked; the shape tested (LONG closed 60 s ago, -1 at the exit price) is the same shape a GTT delivery sale leaves, and it is asserted to be covered with a MARKET BUY. |
| TF-014 | A12 AR-44 | The start-up check for delivery positions carried overnight reads `positions()` only, where a carried holding does not appear, so it cannot warn of what it is for; after (…) | KNOWN DEFECT, contested | S | test_order_reconciler.py:2600, 2634, 2655 | The delivery position is put into `positions()` with a positive quantity, the place where the finding says a carried holding does not appear; `holdings()` and a negative row are not used. |
| TF-015 | A12 AR-46 | CHECK2's WARNING "NO protective stop at the broker" rests on regular open orders only: a delivery position protected by a GTT, and the negative CNC row of a delivery (…) | KNOWN DEFECT, contested | B | test_ramcoind_dup_exit_fix.py:392, 408 | Protection is tested with a regular stop order only; no GTT and no product. |
| TF-016 | A12 AR-11 | The oversell flatten places a MARKET cover for the whole broker quantity with intent INTRADAY, without checking the position's product and without an `orders` row; it is (…) | ISSUE [1] | B | test_ramcoind_dup_exit_fix.py:376, 370-371 | One cover only and the second look returning another check name are asserted as right; the cover always succeeds. Intent, product and a missing `orders` row are not asserted. |
| TF-017 | A12 AR-16 | The reconciler's MARKET orders (CHECK9's emergency close, G5b's breached-stop exit, the oversell flatten and the kill flatten without an LTP) carry no (…) | ISSUE [1] | A | test_order_reconciler.py:1179, 1255, 2307; test_ramcoind_dup_exit_fix.py:371 | MARKET orders are asserted by type and side; the broker is a MagicMock that accepts any order, and `market_protection` is not looked at. |
| TF-018 | A12 AR-18 | G5b and CHECK9 act during the square-off windows: once EOD marks the legs CANCELLED, G5b can place a recovery SL, or a MARKET exit, on a position the square-off is (…) | ISSUE [1] | B | test_order_reconciler.py:593-700, 2339 | No test puts either check inside the square-off window or beside cancelled legs; the nearest one has an exit row already SUBMITTED (CHECK9 only). |
| TF-019 | A12 AR-25 | CHECK9 takes a live stop for a missing one when the stop was not in the list it read before, and sends an emergency MARKET exit beside it | ISSUE [1] | B | test_order_reconciler.py:2438, 2474 | The broker's last status is tested as COMPLETE (not naked) and CANCELLED (naked); a live status such as TRIGGER PENDING or MODIFY PENDING is not. In 2164, 2307, 2339 and 2395 the history call returns a MagicMock, so the second look at the broker is not exercised. |
| TF-020 | A12 AR-26 | Under a HARD_KILL the reconciler sends a new full-size flatten in every 15 s cycle for an entry that filled unrecorded, without a row, a memory or a cancel of the (…) | ISSUE [1] | B | test_reconciler_product_filter.py:85, 186; test_a1e1_recovery_matrix.py:420 | The kill flatten is called once per test. Repetition is tested only for the spared delivery row, where nothing is sold. |

### Area 3. Capital, sizing and risk limits

13 files, 164 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F017 | `test_fund_manager.py` | 27 of 85 | real FundManager and StateStore, ledger rows real | Commit, excess, deficit, restart replay, tampered ledger raises. Would catch a replay that loses or doubles a chain, a wrong day, or a write during replay. |
| UT-F018 | `test_risk_engine.py` | 23 of 49 | real RiskEngine and StateStore; hand-made money object and kill switch | L496 `test_daily_trades_at_limit` never calls the engine: it only counts rows, although its name and text say "rejected". L1145 passes through the duplicate check, as its text says. |
| UT-F019 | `test_fix1_carried_position_rehydrate.py` | 10 of 10 | real FundManager and store | Carried delivery: boot, morning sync, any swept balance; strong. |
| UT-F020 | `test_h7_strategy_cap_toctou.py` | 7 of 7 | real FundManager, store and one method of SignalProcessor; 6 threads | L103 also runs a hand copy of the old pattern and asserts that it breaks the cap (needs real thread timing, 0.02 s sleep). L179 is a source text count. |
| UT-F021 | `test_tick2_pipeline_scoped_daily_gate.py` | 16 of 16 | real store query; last test a stub | L227, 238, 249 check source text. |
| UT-F022 | `test_phase3_delivery_caps_conditional_capital.py` | 11 of 11 | real engine, store, one real FundManager | — |
| UT-F023 | `test_one_trade_per_symbol_direction.py` | 19 of 19 | real store and one real method | L98 reads the committed config (rule on). The class at 202 repeats 122, 137, 152 and 172. |
| UT-F024 | `test_fix130_strategy_governor.py` | 9 of 9 | real store, real governor | L124 `... or True` can never fail (L123 before it is a real check). |
| UT-F025 | `test_b1_reconciler_mtm.py` | 6 of 6 | one real reconciler method, real FundManager, fake quotes | L136 "PAPER and LIVE": runs the same code twice with the same input. |
| UT-F026 | `test_fix067_ms1_fresh_anchor.py` | 7 of 7 | real `_process_one`, recording doubles | Expected prices are computed with the same functions the code uses (`_derive_prices`), so an error inside them is not seen here. L201 source text. |
| UT-F027 | `test_nocil_clamp_fix.py` | 11 of 11 | real protocol; fake broker | L214 and L287 source text. |
| UT-F028 | `test_price_math.py` | 8 of 21 | real functions | — |
| UT-F029 | `test_e4_w10_pnl_contract.py` | 10 of 20 | real FundManager, reconciler, GTT monitor and cost rates file | L539 "paper and live book identical costs" calls the same function twice with the same arguments: it cannot show a difference. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-021 | A09 PD-06 | `clamp_exit_into_band`: in a band of ratio at most 1.0408 the safe edges cross and the result lies outside the stated band; an unclamped price is returned unsnapped (…) | KNOWN DEFECT, contested | B | test_price_math.py:148-287; test_nocil_clamp_fix.py:85-284 | All bands tested are wide (the narrowest is 440 to 503, about 14 %); no narrow band, no unsnapped price without a clamp, no half-tick move and no polarity check without band data. |
| TF-022 | A09 PD-11 | The live-quote re-anchor: the pullback strategies skip it on the premise that the entry gate waits for the current price, a premise the code does not meet, so they are (…) | KNOWN DEFECT, contested | P | test_fix067_ms1_fresh_anchor.py:244 | That a pullback strategy never asks for the live price is asserted as right. The re-anchor tests use one price far from any band; no circuit check on the fresh price is asked. |
| TF-023 | A09 PD-14 | Non-finite inputs: no A09-side function refuses a NaN or infinite price; `_derive_prices` returns NaN or infinity past its `<= 0` reject, against the M-4 comment's (…) | KNOWN DEFECT, contested | B | none in this area | No NaN or infinite input in any read test of the area. |
| TF-024 | A09 RE-02 | Book scope of the caps: an intraday entry counts every position, reservation and entry of both books against the global caps, while a delivery entry sees only its own (…) | KNOWN DEFECT, contested | B | test_phase3_delivery_caps_conditional_capital.py:136-217 (177, 203) | Each test raises the other book's caps to 100, so intraday and delivery entries never meet at one cap. L177 asserts the intraday branch does not look at the delivery cap. |
| TF-025 | A09 RE-03 | The delivery branches of checks 4 and 5 read database rows only: they add no live-reservation term and their inner join needs the CNC ENTRY order row, which the placer (…) | KNOWN DEFECT, contested | S | test_phase3_delivery_caps_conditional_capital.py:136, 149 | The stand-in money object always reports 0 live reservations, and every delivery trade already has its CNC ENTRY row; the window between them is not built. |
| TF-026 | A09 RE-04 | The per-symbol checks inside the lock (check 9, check 10 and the symbol-direction rule) read trade rows only, so a same-symbol entry that has reserved but not yet (…) | KNOWN DEFECT, contested | B | test_risk_engine.py:1057, 1075, 1122; test_one_trade_per_symbol_direction.py:122-241 | The test named "concurrent" (1122) writes the first trade's row before the second request; no test holds a reservation of the same symbol without a trade row. |
| TF-027 | A09 RE-15 | Check 4's legacy total counts an entry twice while that entry is being placed (its PENDING_FILL row is in the database count and it is still in the processor's in-flight (…) | KNOWN DEFECT, contested | B | test_risk_engine.py:378, 409, 471 | The in-flight count is always 1, the candidate itself. The state of the finding (another entry with its PENDING_FILL row and its in-flight count at the same time) is not built; the final slot is tested only with an empty database. |
| TF-028 | A09 RE-28 | The composite figures of checks 4, 5 and 8 and of the H-7 cap take the maximum of the database floor and the composite, so a reservation-less PENDING_FILL row and an (…) | KNOWN DEFECT, contested | B | test_risk_engine.py:438, 562, 615 | Either rows or reservations are filled, or closed rows beside one reservation; never a reservation-less PENDING_FILL row together with an unplaced reservation. |
| TF-029 | A09 FL-01 | A topped-up reservation's chain (RESERVE, TOP_UP, COMMIT) is replayed without its TOP_UP row while the COMMIT row's excess includes it, so the replayed partitions exceed (…) | KNOWN DEFECT, contested | N | none (no unit test names `top_up_reservation`; name search) | The replay tests of test_fund_manager.py (1216-1662) contain RESERVE, COMMIT and RELEASE_USED rows only. |
| TF-030 | A09 FL-03 | The strategy tag is dropped when a record is topped up, restored or (were it wired) buffer-released, and replayed records carry none; against H-7's "no overlap and no (…) | KNOWN DEFECT, contested | B | test_h7_strategy_cap_toctou.py:213, 237 | The cap counts tagged reservations straight after `reserve()`; no top-up, restore or replay comes before the count. |
| TF-031 | A09 FL-13 | The unrealized MTM carries one freshness stamp for the whole map: a refresh that updates one open trade and skips another (no usable quote, "leave last-known") stamps (…) | KNOWN DEFECT, contested | B | test_b1_reconciler_mtm.py:68, 112 | Quotes come for all open trades or for none. The mixed case (one trade without a quote) is not tested. |
| TF-032 | A09 FL-15 | `resolve_bucket_allocation` ignores the configured `intraday_pct` on its enabled two-book branch and derives the intraday share as `1.0 − positional_pct`, so a malformed (…) | KNOWN DEFECT, contested | B | test_phase3_delivery_caps_conditional_capital.py:84 | All cases use 0.7 and 0.3; no pair that does not add up to 1.0. |
| TF-033 | A09 LR-06 | Partial closes are invisible to the replay: an OPEN or PARTIAL trade's chain never shows its earlier partial closes, so a restart puts the COMMIT row's full margin back (…) | KNOWN DEFECT, contested | B | test_fund_manager.py:1216-1662; test_e4_w10_pnl_contract.py:321 | A partial close is tested, a restart is tested, never one after the other. |
| TF-034 | A09 LR-17 | The carry fields are set only by the rehydrate and never reduced when a carried position closes, so after the close they no longer mean what FIX 1 defines (the margin of (…) | KNOWN DEFECT, contested | B | test_fix1_carried_position_rehydrate.py:195-530 | No test closes the carried position after the boot or sells it before the boot, so the carry fields are never asked to go down. |
| TF-035 | A09 GA-01 | The pause lives only in an in-memory set that is never dated or cleared: a restart at or after the cutoff drops a pause that can no longer be re-created, against the (…) | KNOWN DEFECT, contested | P | test_fix130_strategy_governor.py:222 | The alert text is asserted to say both that the strategy RE-PAUSES and that it RESUMES depending on the restart time: the reported behaviour is recorded as an interim ruling (ledger #9, D3). |
| TF-036 | A09 RE-11 | The "active" set's exclusions at the A09 checks (A03 P-07's and A03-32's A09 side): an EXITING trade is in no reservation term and outside the active set, so check 4 (…) | ISSUE [3] | B | test_risk_engine.py:378-677; test_one_trade_per_symbol_direction.py:188 | No read test of the area uses a trade in EXITING. |
| TF-037 | A09 FL-16 | A03 P-11's A09 side: (1) after a stop or failure between CHECK1's claim and `release_used`, the trade's committed margin stays in `used` for the session and its realized (…) | ISSUE [3] | P | test_fund_manager.py:1233, 1606, 1637 | Part (2) only: an OPEN trade with a RESERVE row and no COMMIT row is asserted to come back as a live reservation. No test stops between the claim of a close and the release. |
| TF-038 | A09 LR-08 | A trade that the replay skips (no signal ID, no RESERVE row, no chain rows, or no product and no RESERVE row) or excludes (a trade in EXITING at the restart) holds no (…) | ISSUE [3] | P | test_fund_manager.py:1363 | A trade without a ledger row is asserted to be skipped with one anomaly and no raise; what its later close does to the money is not tested. EXITING at the restart is not tested. |
| TF-039 | A09 LR-10 | The capital identity and the timing of profits: the fund manager checks the total identity with the day's P&L passed as 0.0, which LOCKED INV7 names as the replacement (…) | ISSUE [3] | P | test_fund_manager.py:361, 1553 | A profit is asserted to be available at once in the bucket. |
| TF-040 | A04 CG-07 | The fail-open zero: a costing failure books `charges = 0.0` and a gross `pnl_delta`, as E4's wrapper intends, but against the fund manager's NET-contract text, and the (…) | ISSUE [4] | P | test_e4_w10_pnl_contract.py:552, 570, 588 | A costing failure returning 0.0 with one ERROR line is asserted as right; the missing mark on the stored row is not asserted either way. |

### Area 4. Protection and exits

9 files, 79 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F030 | `test_tgt_retry.py` | 16 of 25 | real store, placer, protocol and retry manager; fake adapter | Would catch a lost flag, a retry on a closed trade or without a stop, a repeated crash alert. L424 patches the market hours function, so its real arguments are not checked there (the crash of 2026-06 that L564 names was that very call). |
| UT-F031 | `test_h3_exit_retry_guard.py` | 4 of 4 | real method and store on a stand-in object; placement spied | — |
| UT-F032 | `test_h1_cancel_resting_exits.py` | 2 of 2 | real schema store; first test runs two SQL texts held in the test, not the production query | Second test runs the real method. |
| UT-F033 | `test_h2_exiting_close_release.py` | 2 of 2 | real exit-fill method, order manager and store; costs and money object are stand-ins | — |
| UT-F034 | `test_fix190_exit_safety.py` | 10 of 10 | real position helper; four tests are about metrics, not exits | L55 asserts that a broker error leads to the intended exit being sent. |
| UT-F035 | `test_tick_failsafe_snap.py` | 12 of 12 | real adapter with a fake Kite client | L127 parity of the paper and live snap: counts calls (at least 2), so two calls from one mode would also pass. |
| UT-F036 | `test_cnc_gtt_monitor.py` | 13 of 13 | real store, placer, monitor and paper adapter; money object fixed at 12.5 | The P&L in L137 is the stand-in's number. |
| UT-F037 | `test_cnc_gtt_adoption_fix183.py` | 12 of 12 | real store, monitor, reconciler, paper adapter | L149 keeps a run without the monitor and asserts the old wrong close (CLOSED_MANUAL) to show the gap. |
| UT-F038 | `test_f6_leg_held_qty_predicate.py` | 8 of 8 | real `_gather` and `_handle_row`; the rest stand-ins | L68 and L78 repeat one state; position rows are plain dicts, holdings too. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-041 | A11 RQ-06 | place_tgt_only "NEVER raises" but catches only BrokerError (ISSUE) | KNOWN DEFECT, contested | B | test_tgt_retry.py:225 | The test named "never raises on reject" gives only a plain BrokerError, the one class the code catches; no other exception type is given. |
| TF-042 | A11 RQ-26 | The stored TGT price is the value before the adapter's tick snap, against "the price actually placed at the broker" (ISSUE) | KNOWN DEFECT, contested | A | test_tgt_retry.py:212, 238; test_tick_failsafe_snap.py:88-158 | The adapter tests check the snapped price sent to the broker; the retry tests use on-tick prices and never compare the stored price with the sent one. |
| TF-043 | A11 XF-22 | OM writes an exit leg's orders row with no status predicate, and a COMPLETE row carries qty_filled 0 and avg_fill_price NULL unless a PARTIAL was seen; nothing writes (…) | KNOWN DEFECT, contested | A | test_h2_exiting_close_release.py:116 | The exit fill test checks the trade row, the release and the event; no test reads the exit leg's own orders row after the fill. |
| TF-044 | A11 GT-13 | An external close with a resting GTT is finalised as "GTT_EXIT", announced as "closed via GTT", after a delete whose outcome is not checked (ISSUE; KNOWN DEFECT (…) | KNOWN DEFECT, contested | B | test_cnc_gtt_monitor.py:127, 145 | Every "gone" case has the GTT in "triggered"; an active GTT with 0 shares held is not built. |
| TF-045 | A11 GT-18 | `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row and the trade leaves the monitor and the reconciler's (…) | KNOWN DEFECT, contested | B | test_cnc_gtt_monitor.py:161, 176 | Both re-placement tests succeed; no test makes the second placement fail, and none looks at the trigger prices of the new GTT. |
| TF-046 | A11 FP-36 | Placement under the hard kill: after a commit or record failure each handler continues to the protective call and P1's methods read no kill-switch state, so after the (…) | ISSUE [1] | N | none in this area | No read test fires a kill from the commit and then looks for the protective orders. |
| TF-047 | A11 RQ-13 | The exit retry and the emergency exit make no kill-switch check (ISSUE) | ISSUE [1] | S | test_h3_exit_retry_guard.py:141-183; test_tgt_retry.py:411 | The kill check is tested in the retry manager only; the exit retry stand-in has no kill switch at all. |
| TF-048 | A11 RQ-16 | The emergency quantity is the symbol's net across products, sent under the trade's intent (ISSUE) | ISSUE [1] | P | test_fix190_exit_safety.py:62 | The sum of several rows of one symbol is asserted as the right net quantity; the stand-in rows carry no product. |
| TF-049 | A11 RQ-20 | The emergency exit's MARKET fallback is sent without the protection band (ISSUE) | ISSUE [1] | N | none | No test of the read areas asks for a market protection value on the emergency exit's fallback. |
| TF-050 | A11 XF-30 | A fill after the close is logged "already_closed" and recorded nowhere, and an EOD leg in flight is not cancelled when an SL or TGT fill wins (ISSUE) | ISSUE [1] | A | test_h2_exiting_close_release.py:152 | A fill for a closed trade is asserted to return with no release and no event; that its quantity and price are recorded nowhere is not asked. An EOD leg in flight is not tested. |

### Area 5. Kill switch, circuit breakers and recovery

9 files, 103 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F039 | `test_kill_switch.py` | 35 of 48 | real KillSwitch and store | Persistence, idempotency, five threads, auto-clear and stale-clear rules are really tested. The clear tests assert that also an emergency HARD_KILL of an earlier day is cleared (1047, 1110). L620 uses a real notifier with the network calls patched. |
| UT-F040 | `test_mc8_async_hardkill.py` | 15 of 27 | real KillSwitch and store, fake broker that blocks; two tests with a replaced flatten | Strong on thread behaviour. L609 and L615 only repeat constants. L433 runs `main._shutdown` with stand-ins. |
| UT-F041 | `test_h4_killswitch_retry_rederive.py` | 3 of 3 | real flatten and store, simulated broker, no waiting | — |
| UT-F042 | `test_h5_killswitch_sweep_product.py` | 4 of 4 | real sweep and store | L73 is marked as a replaced contract: delivery positions are spared. |
| UT-F043 | `test_p1_killswitch_cancel_resting.py` | 2 of 2 | real schema; L60 checks a query text held in the test | — |
| UT-F044 | `test_kill_switch_product_filter.py` | 9 of 9 | real flatten with four helpers replaced and a stand-in store | L196 checks source text; the sign and quantity of the broker position are not used (direction helper replaced). |
| UT-F045 | `test_liveness_probe.py` | 17 of 17 | real probe logic with injected reads | L86 checks another script's source text and defaults; L231 reads the committed config. |
| UT-F046 | `test_fix129_graceful_shutdown.py` | 6 of 6 | real OrderMonitor, fake broker | L125 has the check n == 0 only; that the failure is reported is not asked. L150 repeats L82 with five orders. |
| UT-F047 | `test_fix128_circuit_breaker.py` | 12 of 12 | real OrderMonitor, fake broker | L277 and L294 depend on the clock: L294 fails from 00:00 to 00:01, L277 from 23:59 (by reading). L349 has no check. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-051 | A04 RL-03 | During a stop, the order monitor counts shutdown aborts as broker API failures, so three aborted history polls fire a hard kill | KNOWN DEFECT, given | B | test_fix128_circuit_breaker.py:137, 153, 201 | Any general error is asserted to count and three to fire the kill; the abort error raised at a stop is not given, and no test polls while a stop is running. |
| TF-052 | A13 KE-04 | The counter of "consecutive" API failures is never set back, so three counted failures over the whole life of the process raise the kill | KNOWN DEFECT, contested | W | test_kill_switch.py:453, 682 | The reset test calls `record_success()` itself. That nothing in production calls it cannot be seen from it. |
| TF-053 | A13 KE-09 | Three texts say that a running flatten also covers positions that appear later; the code never looks for them again | KNOWN DEFECT, contested | B | test_mc8_async_hardkill.py:238 | A second hard kill while the flatten runs is asserted to add nothing (one worker). That a position may appear later is not built. |
| TF-054 | A13 RV-10 | The liveness check reads any stored kill as "parked by operator" and stays silent, so it gives no alarm after an emergency HALT, and none when the service does not start (…) | KNOWN DEFECT, contested | P | test_liveness_probe.py:110 | A stored SOFT_KILL or HARD_KILL is asserted to mean "operator halt" and silence, without looking at who set it or on which day. |
| TF-055 | A13 KE-07 | A HARD_KILL neither cancels nor marks an entry order that is still working at the broker, although the sources say that it cancels the open orders; a stop or a target (…) | ISSUE [1] | P | test_mc8_async_hardkill.py:615 | The set of selected trade states (OPEN, PARTIAL, PENDING_FILL) is asserted as it is; no test puts a working entry order beside the kill. |
| TF-056 | A13 KE-11 | The flatten sends its exit without looking for a closing order that is still open, so two can work for one position | ISSUE [1] | B | test_h4_killswitch_retry_rederive.py:114, 126, 136 | After the time-out the simulator changes the position at once; a first order that is still open, or another exit already working, is not built. |
| TF-057 | A13 KE-16 | Without a last price the flatten sends a MARKET order without market protection, which the broker's published rule says is refused | ISSUE [1] | S | test_kill_switch_product_filter.py:23-47 | The price helper is replaced by a fixed LIMIT, and the other fake brokers always return a price; the MARKET case of the kill switch is not reached. |
| TF-058 | A13 KE-08 | A failed read of the local trades ends the whole flatten, and a failed read of the broker positions ends the sweep; neither is repeated, and after a failed sweep the (…) | ISSUE [2] | N | none | No read test makes the read of the trades or of the positions fail. |
| TF-059 | A13 KE-10 | The flatten takes the broker's acceptance of an exit for the exit itself: it removes the stop and the target first, does not follow the order to its fill and reports the (…) | ISSUE [2] | P | test_mc8_async_hardkill.py:647; test_kill_switch_product_filter.py:65 | An accepted order is asserted to be a success (EXITING, succeeded = 1). A fill, or an accepted order that stays open, is not asked. |

### Area 6. End of day and square-off

6 files, 127 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F048 | `test_eod_squareoff.py` | 39 of 68 | real EodSquareoff; store a stand-in in 38 tests, real in 1 (1045); broker, money and kill switch stand-ins | L885 ("logs warning") has no check at all, its own comment says so. L230 (delivery orders not cancelled) gives an empty list, so it cannot fail for the reason in its name. |
| UT-F049 | `test_fix063_two_pass_eod.py` | 3 of 3 | real unit, `spec` stand-ins; three store methods replaced | The placement stand-in returns a pair of texts instead of an order object; only `positions_attempted == 1` is checked, not the success. |
| UT-F050 | `test_mis_autosquareoff.py` | 23 of 48 | real unit; fake broker and store | L637 repeats two constants; L723 tests its own detector. L680 reads the committed config. |
| UT-F051 | `test_mis_squareoff_restore_and_settle.py` | 29 of 29 | two methods of the real unit on an object made without its constructor | See AM-06. |
| UT-F052 | `test_mis_squareoff_notifier.py` | 9 of 23 | real notifier, recording channels | Time-out behaviour is really tested. L427 is a source text check, L437 constants. |
| UT-F053 | `test_state_store.py` | 24 of 84 | real store | Good base tests of transactions, foreign keys, selections and one-way state changes. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-060 | A03 P-01 | `update_eod_squareoff_log_complete` does not signal a missing row, so the documented fallback cannot run on the route it exists for | KNOWN DEFECT, given | S | test_eod_squareoff.py:605 | The store is a stand-in there, so the update always "works"; no test makes the write-ahead row fail or be missing. |
| TF-061 | A12 AM-02 | The unit's Telegram CRITICAL through `notifier.send` uses a keyword the notifier does not accept and omits two required ones, so every call raises and is logged as (…) | KNOWN DEFECT, given | B | test_mis_autosquareoff.py:819-849 | No test of the file gives the unit a `notifier` (name search: 0 hits); only the other alert route is tested. |
| TF-062 | A12 AM-06 | The F1 restore cannot re-place the stop-loss on any failure path: it reads the SL row through a query that does not return the side, so its order call has an empty side (…) | KNOWN DEFECT, given | S | test_mis_squareoff_restore_and_settle.py:54, 137-580; test_mis_autosquareoff.py:328, 361 | About 20 tests assert that the stop is placed again. Their stand-in row carries `transaction_type`, `order_type` and `variety`; the real query (core/state_store.py L1739-1745) returns none of the three. The stand-in hides the defect. |
| TF-063 | A12 EQ-13 | EOD's PASS 1 cancels no working entry order, whole or part-filled, because it reads trades in PENDING_FILL, while the trade of a working entry is PENDING (FIX-071) | KNOWN DEFECT, given | S | test_state_store.py:881; test_eod_squareoff.py:210, 1045 | The query is asserted to return PENDING_FILL trades, and the end-to-end cancel test creates its trade through `create_trade`, which writes that state. A trade that went through the order placer is PENDING, the point of the finding; no test has one. |
| TF-064 | A12 EQ-21 | A start after 15:30 on a trading day with no log row: the restart recovery declines to fire (and alerts "EOD Squareoff Missed" when the count of open intraday trades is (…) | KNOWN DEFECT, given | N | test_eod_squareoff.py:907 | The test is named "restart after 15:30: no fire, critical logged", but it only builds the object: it calls neither the restart recovery (`post_wire_init`) nor `check_and_fire`, and checks no log. |
| TF-065 | A14 DV-01 | The square-off notices are recorded as accepted by the provider although nothing was sent, and the line for a failed notice cannot come from a failed sending | KNOWN DEFECT, given | S | test_mis_squareoff_notifier.py:317, 329 | A failed channel is always one that raises; a function that answers false or "no success", as the two real ones do, is not given. |
| TF-066 | A12 AM-08 | The cancel verification counts COMPLETE as cancelled, so a protective leg that fills during the cancel lets the exit go ahead, sized from the read taken before the (…) | KNOWN DEFECT, contested | P | test_mis_squareoff_restore_and_settle.py:108, 126 | COMPLETE is asserted to count as a confirmed cancel. test_mis_market_protection.py:592 checks the re-read in PASS_2 only. |
| TF-067 | A12 EQ-02 | EOD's resume clears whatever kill state is active at the end of the fire, a HARD_KILL raised by another component during the fire included, although the sources want no (…) | KNOWN DEFECT, contested | B | test_eod_squareoff.py:167, 178 | A kill set before the run is respected; a kill raised during the run is not built. |
| TF-068 | A12 EQ-09 | EOD keys broker quantities by symbol and drops the sign; the promotion re-reads positions with no product filter; two OPEN intraday trades in one symbol would each take (…) | KNOWN DEFECT, contested | S | test_eod_squareoff.py:1303 (1313), 1994 | In the test of the end-of-day exit the SHORT trade's broker position is given with a positive quantity, which the broker's own sign would not allow; no opposite sign and no second trade in one symbol. The other sweep, for positions without a local trade (1994), is tested with the right sign. |
| TF-069 | A12 EQ-19 | The promotion's MARKET quantity is the one read before the LIMIT's cancel, so a LIMIT that fills between that read and its cancel is followed by a MARKET for the full (…) | KNOWN DEFECT, contested | B | test_eod_squareoff.py:1330 | The cancel always succeeds and the position does not change between the read and the MARKET order. |
| TF-070 | A12 EQ-28 | Failed reads, and exits that fail after they were placed, are not counted as failures, so EOD stores a COMPLETE row without failures and a `fire_now` does not re-arm the (…) | KNOWN DEFECT, contested | A | test_eod_squareoff.py:1563, 759 | After a failed read of the positions only the quantity is checked, not the counts; the failure that is counted is a refused placement. |
| TF-071 | A12 AM-03 | MIS squares off every broker MIS position, the operator's included, while the reconciler's CHECK2 declares the same positions outside the system's management and EOD's (…) | ISSUE [1] | B | test_mis_autosquareoff.py:227, 305 | Every MIS position is asserted to be selected without any local trade; the question whose position it is, is not asked. |
| TF-072 | A12 AM-04 | PASS_2 has no upper time bound and the pass flags are in memory: a process started on a trading day between 15:06 and 18:15 that passes the start gates runs PASS_2 at (…) | ISSUE [1] | P | test_mis_autosquareoff.py:557, 565, 572 | A PASS_2 at 15:13, after its cutoff, is asserted to go on ("NEVER skip"). A start long after the market close is not tested. |
| TF-073 | A12 AM-05 | MIS exits and cancels write no `orders` row and no trade change and carry no trade identity, although the 03-Sep design allows its new exit payload only together with (…) | ISSUE [1] | A | test_mis_autosquareoff.py:305-325 | No test asks for an orders row or a trade change after the exit. |
| TF-074 | A12 AM-07 | Exit retries and acceptances: a PASS_1 retry re-places exits without checking the earlier attempt's working orders; an exit the broker accepts and later rejects leaves (…) | ISSUE [1] | B | test_mis_autosquareoff.py:472 | The retries tested are failed reads; a retry after an accepted exit, and an accepted exit that is later refused, are not built. |
| TF-075 | A12 AM-15 | A broker's refusal to cancel a protective leg blocks the MIS exit in both passes whatever its reason, also when the leg has already ended at the broker but is still open (…) | ISSUE [1] | B | test_mis_autosquareoff.py:328 | One refused cancel is asserted to block the exit; the refusal of a leg that has already ended at the broker is not built. |

### Area 7. Broker adapter and login

5 files, 54 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F054 | `test_zerodha_adapter.py` | 22 of 86 | real adapter, limiter, resolver and state machine; fake Kite client whose `quote` takes several names | The live place, cancel, modify, position, margin and quote paths are really run against a fake client; the error translation uses the real error classes of the library. |
| UT-F055 | `test_mis_market_protection.py` | 13 of 27 | real unit and real adapter, fake broker | L166 re-creates the library's own encoding by hand. |
| UT-F056 | `test_fix128_token_monitor.py` | 12 of 12 | real monitor | L190 checks nothing when run after 23:58; L181 patches the window to the whole day. |
| UT-F057 | `test_h13_token_monitor_relatch.py` | 4 of 4 | real monitor, real library errors | — |
| UT-F058 | `test_auth_recovery.py` | 3 of 3 | real functions | Text classification only. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-076 | A04 RD-01 | `get_quote_raw`: a broker 429 freezes and counts the `order` bucket, not the `quote` bucket the call took | KNOWN DEFECT, given | B | test_zerodha_adapter.py:997, 1707-1876 | The 429 tests use `place_order` only, and the bucket test does not call `get_quote_raw`. |
| TF-077 | A04 OA-16 | The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and every other MARKET request leaves the adapter without it, although the same (…) | ISSUE [1] | P | test_mis_market_protection.py:153, 239 | That every other caller sends no protection value, MARKET orders included, is asserted as right. |
| TF-078 | A04 AU-09 | The expiry latch is set before the soft-kill callback runs, so a soft kill that fails is not attempted again while the token stays rejected | ISSUE [3] | B | test_fix128_token_monitor.py:112-141; test_h13_token_monitor_relatch.py:96 | The callback never fails in a test; that it is called once while the token stays rejected is asserted. |
| TF-079 | A04 OA-08 | `place_order` marks the internal order FAILED on every SDK exception, timeouts included, while the state machine's UNKNOWN_IN_FLIGHT, added for exactly that case, is (…) | ISSUE [4] | A | test_zerodha_adapter.py:295, 351 | FAILED is asserted for an input error; the time-out test checks the error class only and does not look at the order's state. |
| TF-080 | A04 RD-05 | `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, into `[]`, the same value as "no positions" or "no orders" | ISSUE [4] | B | test_zerodha_adapter.py:487 | Only a well-formed answer is given. |
| TF-081 | A04 RD-06 | `get_margins` turns an unexpected response, or an absent field, into 0.0 with no marker | ISSUE [4] | B | test_zerodha_adapter.py:506, 516 | Only complete answers are given (the wrapped form of an earlier fault is covered by 516). |

### Area 8. Startup, restart and market time

10 files, 121 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F059 | `test_startup_checks.py` | 24 of 67 | real checks and store, stand-ins for clock, broker and kill switch | Scenario detection is well covered. |
| UT-F060 | `test_main.py` | 22 of 81 | `main` with nearly every class replaced (`patch.multiple`) | Shows sequence and exit codes only; an autouse fixture replaces the composition check. L712 and L947 check that an event is written. |
| UT-F061 | `test_fix062_token_invalidation.py` | 7 of 7 | real functions in a temporary folder | — |
| UT-F062 | `test_h11_invalidate_token_path.py` | 3 of 3 | real functions and token file format | — |
| UT-F063 | `test_interactive_startup.py` | 19 of 19 | real helpers | L257 ("mismatch warning printed") calls none of the code: it compares the two ids it wrote itself, although it takes the output capture. L292 checks a value of its own object. L217 and L223 have no check beyond "no exit". |
| UT-F064 | `test_account_registry.py` | 9 of 28 | real loader with synthetic files | — |
| UT-F065 | `test_config_snapshotter.py` | 14 of 14 | real store; two tests read the committed config | L164 is skipped without config/. |
| UT-F066 | `test_fix131_config_drift.py` | 4 of 4 | real check and store | Same ground as test_startup_checks 480-517. |
| UT-F067 | `test_fix135_strategy_config_validation.py` | 6 of 6 | real check; one test reads the committed strategies | — |
| UT-F068 | `test_config_auditor.py` | 13 of 57 | real auditor on the committed config, changed in memory | L204 checks source text of main.py. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-082 | A01 C1 | KNOWN DEFECT: `main.py --interactive` stops with `NameError` and exit 2 (since 05-May-2026); Rama's statement (05-Nov-2026): the system was operated headless. | KNOWN DEFECT, given | W | test_interactive_startup.py:163-317 | Only the small helper functions are called; no test in the suite starts `main` with `--interactive` (name search of tests/). |
| TF-083 | A01 C2 | KNOWN DEFECT: a bad live token file ends with exit 2, not the named 6; an accounts.csv problem with exit 1. | KNOWN DEFECT, given | W | test_main.py:671; test_account_registry.py:68-110 | Exit 3 is tested with a stand-in check result; a bad live token file and a bad accounts file are not run through `main`. |
| TF-084 | A01 C3 | KNOWN DEFECT: the token-invalidation guard (FIX-062) can never fire. | KNOWN DEFECT, given | W | test_fix062_token_invalidation.py:88, 142; test_h11_invalidate_token_path.py:113 | L88 builds the critical-failure callback itself and hands it the order monitor's own text; in the wired code the monitor is given another callback (hard kill), so that text never reaches this one (A01 AUDIT, C3). The other tests set the flag by hand. The wiring is not tested. |
| TF-085 | A01 C9 | KNOWN DEFECT: a present but unreadable instruments.csv ends with exit 2, not the blocking exit 3. | KNOWN DEFECT, given | B | test_startup_checks.py:1310 | A missing cache object is asserted to mean "check skipped, no blocking"; an unreadable instruments file is not run through `main`. |
| TF-086 | A01 C10g | KNOWN DEFECT (latent): the start-up holiday check can never report a configured holiday in some starts (a start that crosses midnight through a bypass, or a VM not on (…) | KNOWN DEFECT, given | S | test_startup_checks.py:896, 908 | The holiday list is given as texts; the real list holds date objects, for which the comparison fails. The stand-in hides the defect. |
| TF-087 | A01 M-33 | KNOWN DEFECT: a short accounts.csv row crashes with exit 2. | KNOWN DEFECT, given | B | test_account_registry.py:60-110, 326 | Missing column, empty cell and wrong values are tested; a short row is not. |
| TF-088 | A01 S-11 | KNOWN DEFECT: a configuration change seen by a failed start or a dry-run is never recorded or alerted. | KNOWN DEFECT, given | B | test_startup_checks.py:480-517, 1078; test_main.py:695; test_fix131_config_drift.py:47-98 | Detection and the alert of a completed start are tested; a start that fails or a dry run after the change is not. |
| TF-089 | A01 S-39 | KNOWN DEFECT: a strategy file that is not valid UTF-8 ends with exit 2, not 3; the checks have no error isolation; the description counts 9 of its 16 steps. | KNOWN DEFECT, given | B | test_fix135_strategy_config_validation.py:60, 78 | The bad file is valid UTF-8 text with a wrong value. |
| TF-090 | A01 C17 | The stop signal is set before the close-out finishes. | ISSUE [1] | A | test_mc8_async_hardkill.py:433 (area 5) | The order of the stop signal and the drain is not checked. |
| TF-091 | A01 C18 | The longest shutdown (84 s, or 99 s with a close-out) exceeds the service's 30 s stop timeout, which the April procedures also expected. | ISSUE [1] | A | test_main.py:945-967 | No shutdown test adds up or limits the time. |
| TF-092 | A01 C41 | No kill check after the second reconciliation. | ISSUE [3] | B | test_main.py:875, 881 | The kill switch stand-in is active from the start, so the first check stops the boot; a kill set by the second pass is not built. |
| TF-093 | A02 V-06 | The auditor swallows errors in its probes, so the A5 boot gate can pass silently, and a skipped group B is shown as PASS | ISSUE [3] | P | test_config_auditor.py:277, 128, 199 | A skipped group B is asserted to be PASS. L448 shows that group F was repaired for the same weakness. |
| TF-094 | A12 AR-23 | The in-flight entry recovery in ORC never runs at the committed wiring, because `order_placer` is not passed; the path it replaced is gone and CHECK6 reads PENDING_FILL (…) | ISSUE [4] | W | test_main.py:875 | The reconciler class is replaced; no test looks at the arguments that `main` gives it. |

### Area 9. Signal intake

4 files, 51 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F069 | `test_webhook_receiver.py` | 17 of 71 | real receiver, Flask test client, real store | L914, L1338 and L1373 ("sweeper evicts") run a copy of the sweeper's loop written in the test, not the production sweeper. L1294 checks numbers that it set itself. L1373 is named "can be readmitted" and asserts DUPLICATE. L755 checks nothing decisive when the two posts fall into different time slots. L677 removes the cache entry by hand to stand for expiry. |
| UT-F070 | `test_signal_processor.py` | 19 of 79 | real processor and store; screener, sizer, engine, placer and money hand-made | L687 accepts either of two statuses. L1557 uses one worker, so its counter can only be 1. L2369 sets the mode twice on the same path, so both halves run the same code. |
| UT-F071 | `test_gate8_sector_toctou.py` | 3 of 3 | real FundManager, RiskEngine and store | Would catch a second position admitted over the sector limit. |
| UT-F072 | `test_alert_delivery_contract.py` | 12 of 12 | real helper; stand-in senders | L209, L226 and L242 check source text only. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-095 | A06 PQ-07 | A05 IN-08's A06 side: `_sector_for` asks the instrument cache for `sector_for` and `get_sector`, which do not exist, so it returns "UNKNOWN" for every symbol; all four (…) | KNOWN DEFECT, given | S | test_gate8_sector_toctou.py:45-50 | The test gives the risk engine its own sector function that answers one fixed sector; the processor tests pass no sector lookup. No read test uses the real instrument cache for the sector. |
| TF-096 | A14 NC-01 | The warning that a signal was too old calls a function that the notifier does not have; it cannot be sent, and the error leaves no trace | KNOWN DEFECT, given | N | test_signal_processor.py:572; test_alert_delivery_contract.py:73-79 | The expired-signal test checks the stored status only and passes no notifier. The delivery test uses the missing function name as sample error text, but no test drives the place that calls it. |
| TF-097 | A06 WI-03 | Shutdown: the receiver's `stop()` neither flushes nor closes the server, nothing waits for requests in progress, and the documented orders conflict | ISSUE [1] | N | test_signal_processor.py:469, 1809 | Only the processor's stop is tested; no read test stops the receiver. |
| TF-098 | A06 WD-04 | The re-queue route treats every request that meets a `QUEUE_FULL` row as a retry: a new alert in the same slot revives the earlier signal with the new price and trigger (…) | ISSUE [1] | B | test_webhook_receiver.py:434 | A repeat after QUEUE_FULL is asserted to be accepted, with the same price and time; a new alert with another price in the same slot is not tested. |
| TF-099 | A06 WD-07 | Layer 1, keyed on the symbol alone, refuses another scanner's signal with `IN_PROCESS`, no stored row and a 200 answer; the sources of 17-Apr-2026 conflict on this case | ISSUE [1] | B | test_webhook_receiver.py:878, 841 | IN_PROCESS with code 200 is asserted for a repeat of the same scanner. In the two-scanner test the claim is released by hand between the two posts. |
| TF-100 | A06 PQ-04 | FIX-069 retries re-queue at once, although the comment says "15s each" and "reconciler will retry"; each retry re-runs the whole intake and A07 path against the original (…) | ISSUE [1] | P | test_signal_processor.py:2324 | The immediate re-queue is asserted; waiting time and number of repeats are not asked. |
| TF-101 | A06 EV-04 | Placement timeout: a failing kill-switch call or `TIMEOUT` write sends the reservation to the `PLACEMENT_FAILED` handler, which releases it, against A-2's "do NOT (…) | ISSUE [4] | B | test_signal_processor.py:2301, 2347 | The kill switch call and the status write always succeed in these tests. |

### Area 10. Strategy screening and hard gate

10 files, 118 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F073 | `test_strategies.py` | 14 of 37 | real loader and schema; L268 and L357 read the committed strategies | A helper accepts any exception and then compares the type. |
| UT-F074 | `test_step_executor.py` | 12 of 51 | real steps | L517 checks only that there is a result. |
| UT-F075 | `test_ms3_step_timeout_bounds_caller.py` | 8 of 8 | real executor, 0.05 s limit | — |
| UT-F076 | `test_secondary_screener.py` | 4 of 24 | real screener, executor, scorer and store; strategy and quote hand-made | — |
| UT-F077 | `test_entry_gate.py` | 13 of 55 | real gate; store real in the seven "b2" tests, hand-made in the others | Would catch a lost or doubled reload of the waiting list and a missed price or time release. L346 covers LONG only. |
| UT-F078 | `test_hard_gate.py` | 10 of 18 | real gate and scorer; executor with fixed step results | Both "enforce" tests ask for the refusal; the committed mode is not looked at. |
| UT-F079 | `test_sr_v2_zone_cache.py` | 7 of 7 | real cache, warmer and zone builder on synthetic candles | — |
| UT-F080 | `test_sr_v2_monitor.py` | 9 of 9 | real monitor and store; fake one-minute candles, fixed clock | L98 pins the schema version to 45. |
| UT-F081 | `test_sr_detector_units.py` | 17 of 17 | real pure functions | L70 checks only that some node is found. |
| UT-F082 | `test_fix134_liquidity_check.py` | 24 of 24 | the real method on a stand-in object | L239 is named "paper skips" but only sets the switch off, and L244 checks that `quote` was not called, while the code calls `get_quote_raw`: this check can never fail. |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-102 | A02 T-01 | KNOWN DEFECT (provisional): `validate_strategy` does not raise `ConfigSchemaError` on every failure (S8) | KNOWN DEFECT, given | B | test_strategies.py:246, 258, 283, 518, 613 | Unknown field, missing file and wrong syntax are tested; a file that cannot be read or is not valid UTF-8 is not. |
| TF-103 | A07 SX-10 | The spread step's "Missing bid/ask -> 0.5" is never applied on the live route, because the adapter sends an empty depth side as 0.0: an empty bid scores 0.0, an empty (…) | KNOWN DEFECT, given | B | test_step_executor.py:414, 375 | Both sides 0 and both keys missing are tested (0.5); one empty side sent as 0.0 and a crossed quote, the reported cases, are not. |
| TF-104 | A08 FC-06 | Partial and empty results are stored like complete ones: `warm` stores whatever non-empty subset of the intervals came back, and an empty zone set, returning `True` (…) | KNOWN DEFECT, given | B | test_sr_v2_zone_cache.py:98, 107 | The fake fetcher answers all intervals or none; a partial answer and an empty zone set are not tested. |
| TF-105 | A08 FC-07 | The prior day is taken by list position: `prior_day_levels` returns the second-to-last daily candle whatever the dates, which is the previous trading day only when the (…) | KNOWN DEFECT, given | S | test_sr_detector_units.py:111 | The prior-day level is handed to the scoring by the test; the function that picks the day is not called. In `test_sr_anchors.py` 111 (a place read later) it runs on three days in a row, where place in the list and date agree. |
| TF-106 | A08 RT-01 | The monitor's elapsed time at the baseline wiring: `_evaluate` subtracts the naive divert time from the aware `time_authority.now_ist`, which by Python's semantics (…) | KNOWN DEFECT, contested | S | test_sr_v2_monitor.py:17, 89-90 | The test gives the monitor a clock without time zone. Production gives it the clock with time zone, for which the subtraction fails; the stand-in clock hides the defect. |
| TF-107 | A02 T-02 | The S10 cross-check is never requested, while the map's header and the decisions say it runs at startup | ISSUE [1] | W | test_strategies.py:357, 371 | The cross-check itself is tested by passing the map path; that no start-up call passes it is not seen. |
| TF-108 | A07 EG-01 | The gate is never fed: no route sends a screened signal to `add()`, so the strategies that the design and their files mark for a pullback wait enter directly, without (…) | ISSUE [1] | W | test_entry_gate.py:254-1149 | Every test calls `add()` itself; that no production code calls it is not seen. |
| TF-109 | A07 RP-03 | The step pool shared by every screening: at a timeout's rotation, steps that other signals have already queued are cancelled and recorded `ERROR`, so those signals are (…) | ISSUE [1] | B | test_ms3_step_timeout_bounds_caller.py:100-181 | One caller only; no second signal has steps waiting when the pool is replaced. |
| TF-110 | A02 K-29 | The entry-gate liquidity check is configured on and never runs | ISSUE [3] | W | test_fix134_liquidity_check.py:11-39, 232 | The check is bound to a stand-in object with the switch set by the test, and the setting's default (on) is asserted; that `main` never passes the setting is not seen. |
| TF-111 | A07 RP-09 | The circuit-proximity rule is documented as a test of the entry but is given the trigger price, which the processor's own comment says differs from the entry on every (…) | ISSUE [3] | S | test_hard_gate.py:51, 84 | The rule is called with a price given by the test; which price the screener passes, and how far the entry differs, is not asked. |

### Area 11. Database and migrations

7 files, 69 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F083 | `test_migrations.py` | 5 of 15 | real store and migration code on a synthetic version 24 database | Would catch lost rows, a missing check and a half-done migration. Only two tables are compared between fresh and migrated. |
| UT-F084 | `test_migration_guard.py` | 6 of 6 | real store | Would catch a migration by a program other than the start, or in market hours. |
| UT-F085 | `test_terminal_state_write_guard.py` | 16 of 16 | real store, schema trigger and OrderManager | Strong: L128 removes the trigger to show that the test fails without it; L383 is a real two-thread race. |
| UT-F086 | `test_backup_retention.py` | 15 of 15 | real functions on small files | L121 is skipped where symbolic links are not allowed. |
| UT-F087 | `test_db_retention.py` | 8 of 8 | real function and schema | — |
| UT-F088 | `test_check_vm_state_reset_removed.py` | 5 of 5 | the real script as its own process on a synthetic database | Its tables are written by hand, not taken from the schema. L128 checks source text. |
| UT-F089 | `test_fix135_eod_cleanup.py` | 14 of 14 | real function and schema | — |

| ID | Finding | What the finding says | Class | Answer | Tests | Why |
|---|---|---|---|---|---|---|
| TF-112 | A03 J-06 | `backup_retention.py`: the report log lines and every audit line are emitted at INFO with no handler configured, against "Audit is LOG-ONLY" | KNOWN DEFECT, given | W | test_backup_retention.py:31-245 | The functions are called directly and the report is taken as a returned text (L177); the script's `main` and its log are not run. |
| TF-113 | A03 J-12 | The drill's documented exit code 2 ("no backups found") is never produced | KNOWN DEFECT, given | N | none read | The drill script is not called by a read test; by name search only test_cron_registry.py (not selected) contains its name. |
| TF-114 | A03 U-03 | `check_vm_state.py --health`: "Signals (last 10 min)" compares IST offset text with UTC SQLite text | KNOWN DEFECT, given | B | test_check_vm_state_reset_removed.py:116 | `--health` is run on a database without signals; only the exit code and the kill switch line are asserted. |
| TF-115 | A03 U-07 | `eod_cleanup.py` step 2 stamps `orders.updated_at` with host-local SQLite text, not ISO-8601 IST | KNOWN DEFECT, given | A | test_fix135_eod_cleanup.py:263 | Only the number of cancelled orders is asserted, not the time that is written. |
| TF-116 | A03 Z-02 | `db_retention.py` logs through an unconfigured logger: the dry run reports nothing, and the cron log carries only undated error lines | KNOWN DEFECT, given | W | test_db_retention.py:67-155 | The tests hand the function their own logger; the script's `main` is not run. |
| TF-117 | A03 Q-08 | The `needs_review` latch has a clear operation in the API but no code path clears it | ISSUE [2] | N | none read | No read test of this area looks at the flag; by name search five files name it (three of them read in area 4, no clearing asserted). |
| TF-118 | A03 R-02 | Raw `trades` status writes without a from-state predicate: the trigger stops only terminal origins, by design, so edges outside the documented transition map remain (…) | ISSUE [4] | B | test_terminal_state_write_guard.py:221-311 | Writes from a finished state are refused, and the allowed changes are asserted; a wrong change between two unfinished states is not tested. |
| TF-119 | A03 R-05 | EOD broker-first sequences record a database failure after a successful broker action in three different ways, one of them contrary to its own docstring | ISSUE [4] | N | none read | No read test makes the database fail after a broker action at the end of the day (see area 6). |
| TF-120 | A03 R-07 | Reconciler check 6 marks a trade FAILED without a from-state predicate and releases its capital whether or not the mark was written | ISSUE [4] | A | test_order_reconciler.py:1069, 1100 (both added after the manifest: no selected test reaches the reconciler's check 6) | The orphan entry is asserted to be reported as UNRECOVERABLE; the FAILED mark on the trade row and the release of the money are not asserted, and the mark always succeeds. |
| TF-121 | A03 Z-01 | `fm_ledger` rows are deleted after 365 days, while the schema says they are never deleted | ISSUE [4] | P | test_db_retention.py:93 | The deletion of a money ledger row older than 365 days is asserted as right. |

### Area 12. The tests that keep a test run away from the network and from real data

5 files, 39 test functions read.

| ID | File | Read | Real or replaced | Remarks |
|---|---|---|---|---|
| UT-F090 | `test_no_outbound_network_from_tests.py` | 6 of 6 | the guards of tests/conftest.py | Both forms of connection refused, local allowed. L59 lets the real sender try and shows that it is stopped. L95 searches production code for two names only. |
| UT-F091 | `test_no_real_data_store_from_tests.py` | 9 of 9 | the guards of tests/conftest.py | Five path forms of the real folder refused. L81 opens and deletes a probe file in the real `data_store` folder, by design. Only `sqlite3.connect` is covered. |
| UT-F092 | `test_real_artifact_dir_guard.py` | 11 of 11 | the guards of tests/conftest.py | Writing to `logs` and `reports` refused by `open`, append and `Path.write_text`; reading allowed. L119 compares function names. |
| UT-F093 | `test_sentinel_isolation.py` | 3 of 3 | the real sentinel writer and the guard | If the guard failed, L34 would itself write a real alert file. |
| UT-F094 | `test_instance_lock.py` | 10 of 20 | the real lock with a second real process and fixed local ports | Strong for one machine. Fixed ports (59321-59326) can be taken by another program; the comments tell of earlier unreliable runs. |

No finding of the approved records was chosen for this area.

## 4. What was not compared, and what changed after the manifest

- UT-S020 FACT, a deviation from D-80 (D3), which has the tests of the parts set aside by D-77 listed and not read: the manifest had taken `test_fix133_trade_journal.py` (5 tests) and `test_gemini_premarket_brief.py` (25) for the findings A03 U-12 and U-14, and both files were read. They test two of the scripts that D-77 (D3) sets aside. When this was noticed, on 27-Dec-2026 before this file was finished, both were taken out: they count as names only, nothing here rests on them, and A03 U-12 and U-14 are not compared. A03 U-13 is not compared either: its function belongs to the old dashboard. The manifest is kept as it was fixed (96 files, 1,192 test functions).
- UT-S021 FACT: two tests were added after the manifest: `test_order_reconciler.py` 1069 and 1100, because no selected test reaches the reconciler's check 6 (A03 R-07). They are not in the counts.
- UT-S022: also not compared: the 30 KNOWN DEFECT findings outside the twelve areas and the ISSUE findings that qualified but were left out by the limit of five an area; both lists stand in the manifest. The inherited items that name A19 are in `A19_INHERITED_ITEMS_2026-12-27.md`.
