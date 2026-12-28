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
