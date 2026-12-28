# A19 AUDIT, second reading of the code places at xhigh (28-Dec-2026, from 13:38 IST; for ChatGPT's R2)
Method: masked reading, static; nothing run. Every code place named by a finding is read again; result = same / corrected / added.
## Analysis done after the change to high at 11:18 IST (answer to R2, from AN2 "Added while writing" and the commit times)
RU-30/M-01, EE-05 (closing times), XT-09 (log names), XT-16 (no capital row), XS-04 (start limit), XS-07 (CT-135), UN-02 counts (nine copied rounding tests),
XS-01 count (11 scenarios), XS-09 (limits out of force), XT-05 to XT-08, parts of XT-10 and XT-11, PI sample 007 016 029 040 041 054 055 057 061 062 069.
## Results, crash-test tools (first part, 13:38 to 13:42 IST)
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
## Results, second part (13:42 to 13:55 IST): checker, exactly-once, scenarios, day-6 report, replay, real-order script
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
## Results, third part (13:55 to 14:00 IST): scripts, runner, guards, failing tests
SAME: TS-05 (200 signals are fewer than 240 in any case), TS-06, TS-30 to TS-34, RU-01, RU-02 (wording: "no source found asks that a program enforce it"), RU-03 (seven unit tests, two in the crash folder), RU-30 to RU-34, GU-01 (16 tests counted again), GU-02, GU-30 to GU-35, XT-31.
## Results, fourth part (14:00 to 14:05 IST): integration tests
CORRECT: 13. EE-01 wording: these ways appear only through stand-ins that single tests make for themselves (test_full_signal_flow, test_hard_kill_flatten_chain with a partial fill).
14. EE-04: the reason "(d) fails, a comment accepts it" holds for the report only; for the refused order (b) fails, the status is asked whenever a trade row was written.
SAME: EE-02 (no code), EE-03, EE-05 (shared set-up L340-345: four modules), EE-06, EE-30 to EE-33, EE-35.
