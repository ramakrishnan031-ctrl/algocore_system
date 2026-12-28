# A19 AUDIT, second reading of the code places at xhigh (28-Dec-2026, from 13:38 IST; for ChatGPT's R2)
Method: masked reading, static; nothing run. Every code place named by a finding is read again; result = same / corrected / added.
## Analysis done after the change to high at 11:18 IST (answer to R2, from AN2 "Added while writing" and the commit times)
RU-30/M-01, EE-05 (closing times), XT-09 (log names), XT-16 (no capital row), XS-04 (start limit), XS-07 (CT-135), UN-02 counts (nine copied rounding tests),
XS-01 count (11 scenarios), XS-09 (limits out of force), XT-05 to XT-08, parts of XT-10 and XT-11, PI sample 007 016 029 040 041 054 055 057 061 062 069.
## Results, crash-test tools (first part, saved 13:4x IST)
CORRECT:
1. XT-12: "also none" wrong: reporter main() L211-215 returns when there is no result, before report and tracker. From one result on. NEW: invariant result "ERROR" (unreadable) is not "FAIL" (L104-105): not listed as violation, "All clear" can follow.
2. XT-13: without psutil only cpu, disk, swap, sockets stay -1; on Linux memory from /proc/meminfo (L103-112), threads and open files from /proc/<pid> (L122-134).
3. XT-01: three classes after a run; a fourth, CANNOT_TEST, when the scenario file is missing (L226-228, not saved).
4. XT-07: date switch: all four conditions hold (option parsed and offered in the help; only "today" is handled; any date = no filter, always; help promises it) => KD (provisional) for the date switch only, as --force in XT-03.
5. XT-05 C, D: reason (a): no step compares with the broker (answer says so). XT-09 broker: same, (a) stands; the tool says so itself.
6. XT-17: "four checks are the word True" = ct_day2 only; day3 and batch2 hold further constants that repeat the set-up.
ADD:
- XT-05/XS-02: --quick = A, C, D only (L410-411), the three that cannot find a fault; so the check before a scenario (runner L267) finds nothing but a missing capital row.
- XT-05 B, G: processor writes PROCESSING (signal_processor L897, L2034, L2393); IN_PROCESS is never written into the table: webhook_receiver L935 only answers with it, and scripts/eod_cleanup.py L110-112 says it in words ("a status the pipeline NEVER persists", audit 04-Jul). G's look for stuck IN_PROCESS finds nothing ever; B's open list lacks PROCESSING.
- XT-08: failed run only printed L129-130; one run compares nothing.
- XT-01: exit codes of snapshot, network and clean-up tools not looked at (L102-110, 172-181, 200-204).
- XT-10: runner step network_block waits until the block has ended; no scenario uses it. Second call/--status: (a) fails.
- XT-16: row in scratch + empty live table: check A fails for the missing row, test prints "[PASS] Invariant A correctly detected corruption" for a wrong reason.
- XT-17: ct156_158: CT-157 "Report integrity cross-check" runs state validator + exactly-once, no report check; ct145: duplicate signal_ids counts the key (always 0); "last 10 min" compares text with T and with a blank: all starts of the day.
- XT-07: bare REJECTED (signal_processor L435-437) also missing in the list.
- XT-17 ks edges: none of the five compares a state (only prints), DB state after clean-up printed only. fm edges: a failed reservation inside the double release raises AssertionError, which counts as PASS too.
SAME: XT-02, XT-03, XT-04 (runner side), XT-06, XT-09, XT-14, XT-15, XT-30, XT-33, XS-01 (7 clean-up entries, four with --force), ct_utils L80-81, 93-145, 176-209.
## Results, second part (saved with the next checkpoint): checker, exactly-once, scenarios, day-6 report, replay, real-order script
CORRECT:
7. XT-06 alerts: "(c) fails, empty by design" wrong: schema.sql L862-865 wants every attempt in the table (A03 H-14), so all four hold => KD (provisional) for the window AND the alerts.
8. XT-05 stuck signals: framework names them; G asks for IN_PROCESS, never written (eod_cleanup.py L110-112 says so) => all four hold => KD for A and for the look for stuck signals in G (B's list has the same gap: PROCESSING missing).
9. XT-11: header L13-17, L261 want a loud refusal; `return 2` L272 is lost at L286-287 every time; no source wants 0 => KD (provisional) for the exit code of the refusal only.
10. XS-01: "after CT-105 the service is not started again" wrong: Restart=on-failure, RestartSec=10 (unit L33-35) start it again after the one kill. After CT-114 the disk is nearly full (2 GB left), not full. CT-118 leaves a full copy of the database file.
11. XS-07: CT-005's program also fails on a negative quantity. CT-126, CT-127 look into logs/trading_system_<date>.log, which the logger never writes (XT-09): not even the output can show the purpose. CT-020, CT-021, CT-022 send another kind (XT-04).
    CT-003, CT-117: the output tells the answer, the verdict does not. CT-003's list of files has two paths that do not exist at the baseline (signal_processor.py, webhook_receiver.py at the top): it always prints MISSING.
12. TS-02: the file itself says on purpose that the trigger levels are not looked at (L101-104), while its criteria L65-66 name them: sources differ.
ADD:
- TS-01: a square sale that has not ended after its looks is not cancelled; the way out asks the quantity and sells again (L411-425, L313-326): two sales can stand at the same time ((a) fails, no step cancels).
- TS-03: a signal without a stored screener result goes on to "would trade" (L130-131).
- XT-11: soft mode deletes only ACCEPTED and IN_PROCESS signals (L80-85), not PROCESSING.
- XS-09: the report calls 14 reported double orders a false alarm (L54). HISTORICAL.
SAME: XS-02, XS-03 (four files), XS-04 (runner adds "|| true" L77-78; the shell still kills itself), XS-05 (no time limit in _run_shell L79), XS-06 (columns exist L1019-1026), XS-08, XS-09 (steps, limits L90-100, L45-60, L122-125), XT-31..35, TS-04, GU-34, GU-35, EE side of conftest.
## Results, third part (saved with the next checkpoint): scripts, runner, guards, failing tests
SAME: TS-05 (200 signals are fewer than 240 in any case), TS-06, TS-30 to TS-34, RU-01, RU-02 (wording: "no source found asks that a program enforce it"), RU-03 (seven unit tests, two in the crash folder), RU-30 to RU-34, GU-01 (16 tests counted again), GU-02, GU-30 to GU-35, XT-31.
## Results, fourth part (saved with the next checkpoint): integration tests
CORRECT: 13. EE-01 wording: these ways appear only through stand-ins that single tests make for themselves (test_full_signal_flow, test_hard_kill_flatten_chain with a partial fill).
14. EE-04: the reason "(d) fails, a comment accepts it" holds for the report only; for the refused order (b) fails, the status is asked whenever a trade row was written.
SAME: EE-02 (no code), EE-03, EE-05 (shared set-up L340-345: four modules), EE-06, EE-30 to EE-33, EE-35.
## Results, fifth part (13:48 IST to the time of this checkpoint): unit tests UN-01 to UN-08, the 18 P rows, the 11 inherited items, the seven counting files
CORRECT:
15. UN-01: test_instrument_cache_integration L141 accepts either result (else branch checks the reason), it is not silent. test_fix134_ws_reconnect L111: two checks always run, only the one on the severity is conditional. test_eod_squareoff L885 and L907 build the object only: the check they name was moved to post_wire_init (repair H-7) and they do not call it (_make_eod L55-101; eod_squareoff L174-189); the case after 15:30 has a second test (L1130-1186), the warning (L1766-1774) has none found. FIX-082 is a postponed change, not a repair: the two repairs whose only named test checks nothing are FIX-079 and FIX-083. test_fix130_strategy_governor L124 `... or True` beside a real check (L123).
16. UN-02: all four texts say that a copy is run; reason (a) for all: no step compares the copy with the program. "one copy is of a rule that production no longer has" (nine tests).
17. UN-03: SEVEN tests in six files, not six tests. Four set the mode as a label on the object (they would notice a later branch on that label, not a difference of the paper and live parts); one has an unused loop variable; one makes the same call twice; the last counts two calls together.
18. UN-04: the row of the square-off test holds FIVE fields that the query does not return (trade_id, transaction_type, order_type, product, variety); the restore reads four of them (L995, L1037-1044).
19. UN-05: "a repair would first make a test fail" is too strong. In 15 of the 18 the test asserts the reported behaviour or a part of it as right; three stand only beside it (TF-035, TF-048, TF-055). Whether the test fails on a repair depends on the way of the repair, in nearly every row:
    TF-008: a log line added leaves both tests green. 009: a repair in the placer leaves the monitor test green. 022: a repair of the entry gate. 040: a mark on the row leaves 0.0. 054: read_kill_state is replaced by a plain text without the originator. 059: following the order to its fill can leave EXITING and "succeeded". 066: a new read of the position after the cancel leaves COMPLETE as it is (the code did this for PASS_2, L664-667). 072: an upper limit at market close leaves 15:11 and 15:13. 077: callers that send a band leave the default. 093: a line "not run" with verdict PASS, as in group F (L599-616). 100: a time stamp on the signal put back.
    So the count 15 stays (note M-02 stays), the sentence on the repair is taken back.
20. UN-06: not only tests that read the text: 17 test files run single functions of main.py (shutdown order, callbacks, start capital, threads) with parts handed over by the test (test_e4_event_loop_safety L339-372; test_kill_alerts_delivery_carveout L93-101; test_mc8_async_hardkill L573-602; own count by program: 18 files beside test_main.py import main, one of them only to compare a constant). They do not show what main() hands over.
21. UN-07: SEVEN tests, not four: also test_fix128_circuit_breaker L312-328, L330-347 (00:01, fail in the first minute) and test_fix128_token_monitor L181-188 (limit 23:59 against `<=`, market_windows L263-266: fails after 23:59:00). Not minor (R1).
SAME: UN-08 (four pairs, seven files with 13 names, counted again), UN-30 to UN-34, RU-20, CV-01, CV-30, GU-36, GU-37, EE-34, EE-35; inherited items 007, 016, 029, 040, 054, 055, 057, 061, 062, 069. Item 041: only the second of the two tests checks that it is no error step (small point for the notes on the STUDY).
SEVEN COUNTING FILES (M1): the STUDY counted 72 tests without a check (FI-S013), this AUDIT 41: a contradiction between two counts (point A19-P007, note M-04). Seventeen of the 72 stand in six of the seven files (test_invariant 12; clock_skew_probe L260; delivery_config_independence L408; ni4 L92; paper_gtt_triggers L162; phase4_trade_type_gate L104). They had to be looked at to say which count is right. test_instrument_cache L360-383: not in the 72; the own program marked checks inside a `try` that catches everything (the pattern of EE-04); the errors are collected and checked after, so no finding. Ground: material risk only; weakest of the seven; to be flagged for Rama.
FURTHER PLACE read in this second reading: test_kill_alerts_delivery_carveout L45-140 (UN-06, contradiction with the own first text).
Leak of main._log between tests: found and closed by the old project (test_main L54-79, L1276-1293). No finding.
End of the second reading at xhigh: 13:53:09 IST, 28-Dec-2026. After this only writing; if code must be analysed again, xhigh is set first and the time is written here.

## Check of every changed sentence against the code, at xhigh (13:58:42 to 14:00:39 IST, 28-Dec-2026)
Rama's direction on the deviation: "Read again at xhigh" (decision card, 13:59 IST).
CORRECTED by this check (own text of Revision 1, never sent):
- XT-05 impact: a signal that hangs is reported if it holds a reservation (check G, orphan reservation).
- XS-02: the quick check can report a missing capital row or a database that cannot be read, nothing else.
- XT-12: a check that raises an error counts as FAIL (checker L376-377); ERROR stands only when the runner cannot read the whole answer (runner L291-294).
- XT-11: a restart needs --nuclear and --force.
- XT-17 f: the sizer's tool fails also on a negative quantity.
- XS-07: only CT-126 and CT-127 search a log file; CT-118 and CT-135 do not (error of the first text of Revision 1). CT-005: division by zero or negative quantity.
- UN-01: FIX-079 and FIX-082 stand in the two tests with a printed line, FIX-083 in the one with assert True.
- UN-06: 18 files beside test_main.py use main.py: 15 run single functions, test_interactive_startup runs the first steps of main(), test_alert_delivery_phase1 reads the text (L142, L154, L164), test_liveness_probe compares constants. (The second reading had said 17 and 1.) One of the 15 is an integration test.
- TS-03: without a stored result the replay goes on to the sizing with tier MEDIUM.
All other changed sentences: confirmed.

## Second part of the check of the changed sentences, at xhigh (14:03:20 to 14:04:56 IST, 28-Dec-2026)
The first part (13:58 to 14:00) had left out these changed places; now read beside the code:
- UN-01: test_eod_squareoff L885, L907, L1126-1186; eod_squareoff L1766-1774. Confirmed.
- UN-02: test_webhook_receiver L914-937, L1338-1445; webhook_receiver L1189-1198; test_instrument_cache_integration L219-353 (nine tests); order_placer L928-931; test_fix128_daily_loss_sequence (eight tests) beside main.py L756-817. Confirmed. CORRECTED (d): the copied filter of test_paper_product_fidelity is no longer word for word that of the program: eod_squareoff L1086 reads EMERGENCY_FLATTEN_PRODUCTS (core/constants.py L42, the same two products); the real one runs in the test at L229 of the same file.
- UN-05: tests of TF-008, TF-009, TF-066, TF-077. Confirmed.
- UN-06: test_e4_event_loop_safety L339-372; test_kill_alerts_delivery_carveout L93-101; test_mc8_async_hardkill L573-602. Confirmed.
- TS-05: load_test_signals L52-66, L184, L235-256. Confirmed.
Effort set back to high after this.
