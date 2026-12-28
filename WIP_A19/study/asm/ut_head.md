# A19 STUDY evidence: the unit tests read, and the comparison with the inherited findings

**Status:** @@STATUS@@
**Date:** 2026-12-27
**Purpose:** What the selected unit test files really exercise, and whether the tests that were read would have shown the findings of the approved records chosen for the twelve areas: @@FILES@@ files, @@TESTS@@ test functions, @@ALL@@ findings. IDs: UT-S statements, UT-U UNKNOWN, UT-F files, TF findings.
**Source:** the test files at `970aabf3`, read as text on 27-Dec-2026; the approved AUDIT records and the Audit Findings Register at `55ceb355`. Nothing was run. The choice of findings and tests was fixed before the reading: `A19_MANIFEST_TWELVE_AREAS_2026-12-27.md`; what changed afterwards stands in section 4.
**Related documents:** `A19_STUDY_2026-12-27.md`; the other evidence files of A19.

All unit tests are in `tests/unit/`. A number after a file name is the line in it. "Read 47 of 126" means: 47 test functions with the helpers and fixtures they use; the other 79 are listed only.

## 1. How to read the answers

- UT-S001: the question for each finding was: with the reported behaviour in the code, would one of the tests that were read fail? The answer is INTERPRETATION: it follows from reading the test and the approved finding, not from a run.
- UT-S002: it speaks of the read tests only. Whether an unread test would show a finding is UNKNOWN / NOT ESTABLISHED (UT-U001). Files were chosen because they name the part or the behaviour concerned; the other @@REST@@ unit test files, and the unread tests of the files read in part, were searched by name only. The 34 set-aside files among them were left out of these searches (FI-S005).
- UT-S003: the answer says nothing new about the finding itself, its classification or its treatment. These stay as the topic that owns them recorded them.
- UT-S004: classes: "KNOWN DEFECT, given" and "contested" as in section 10 of the approved records; "ISSUE [n]" with the ground of the manifest: [1] a wrong, repeated or missing order, [2] a position without protection, [3] a limit passed by, [4] a record that differs from the broker's, [5] one of these without an alert.

| Code | Meaning | Findings |
|---|---|---|
| P | A read test asserts the reported behaviour, or a named part of it, as right. It passes because of the behaviour and would fail if that were changed. | @@W_P@@ |
| B | The tests run the part, but the case of the finding is not built. | @@W_B@@ |
| S | A stand-in or a ready-made value stands where the fault lies, so the test cannot meet it. | @@W_S@@ |
| W | The test calls the part itself; that the real program does not call it, or calls it differently, is not seen. | @@W_W@@ |
| A | The code concerned runs in a read test, but the wrong result is not looked at. | @@W_A@@ |
| N | No read test reaches the place. | @@W_N@@ |
| | **All** | **@@ALL@@** |

- UT-S005: code P is given only where a change of the reported behaviour itself would make the test fail. Where a test asserts a neighbouring case as right and a repair could leave it green (A12 AR-28, AR-11, AM-15; A13 KE-09; A06 WD-04, WD-07; A01 C9), the finding has code B and the row says what is asserted.

## 2. Results

- UT-S010 INTERPRETATION: none of the @@ALL@@ findings would have made one of the read tests fail. For @@NOTP@@ the tests pass beside the behaviour; for @@W_P@@ a test asserts it as right. This holds for the @@KD@@ KNOWN DEFECT findings compared (@@KDN@@ and @@KDP@@) and for the @@IS@@ ISSUE findings (@@ISN@@ and @@ISP@@).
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

