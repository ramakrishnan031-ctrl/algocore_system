##### JR-01 — Two jobs marked `market_day_only` have no holiday guard, and the test that is to prove "30/30" passes them because their files contain the searched word for another purpose (ISSUE)
- **Area and flow:** `system_manager_eod` and `cron_officer_eod` on a holiday that falls on a weekday; `tests/unit/test_s1_market_day_guard.py`.
- **Issue category:** intended against actual (conflicting sources, IC-10); weakness (a check that cannot fail for this case).
- **Intended behaviour and source:** "market_day_only: true" means "the script self-skips on NSE holidays" (IS-173); "Each script must self-guard" (IS-220); S1: "market_day_only enforced at the cron entry — 30/30" (IS-222); the rule "no real alerts on non-trading days" (IS-323); the note of 17-Jul-2026, by which the officer "doesn't run on holidays" (IS-324); the test: "EVERY job declaring market_day_only resolves to a script that actually calls a holiday guard" (IS-280, IS-226). On the other side the briefing's text: it writes its heartbeat on a non-trading day "so the EOD report doesn't flag it missed" (IS-076), which counts on an evening report on such a day; and the S1 note, by which the officer "never false-alarmed on holidays" (IS-224). HISTORICAL.
- **Actual code path:** OFF L934-945; `scripts/system_manager.py` L1295-1352; the test L139-180; the words that it finds: OFF L113, L914; system manager L124, L669.
- **Actual behaviour and effective value:** FACT: neither evening run asks whether the day is a trading day; on a weekday holiday both do their full run. FACT: the test looks for the name of a guard function in the text of the file; both files use `is_trading_day` elsewhere. INTERPRETATION: on such a day the officer's report is CRITICAL at the baseline, because `evidence_backup` is due every day (JR-07), and the system manager checks the products of jobs that rightly did not run.
- **Evidence:** HB-S002, HB-S005, HB-S006, HB-S010; HB-S062.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (neither run has a guard); for the officer (d) fails too, because the sources differ. For the test the conditions are not examined here: it is A19's, and tests are read as stated expectations only (section 1.3). Not given.
- **Severity or impact:** not minor: false warnings on every weekday holiday, in two messages.
- **Owner:** A16 (the officer, the flag); A15 (the system manager); A19 (the test).
- **Cross-reference:** HB-P01; IC-10; SD-10 (the flag has no effect of its own); A13 BK-03 (the evening run's kill).
- **Rama:** a question about the intent (section 10.1).

##### JR-02 — The guard's texts promise that a run by hand works on any day, but the entry that a run from the shell uses is the guarded one, in every script with the common guard (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `_cron_main` and `__main__` of the 23 scripts that call `skip_if_non_trading_day` (HBT L176-209).
- **Issue category:** intended against actual (conflicting sources, IC-11); failure handling (a silent end with code 0).
- **Intended behaviour and source:** "Guard here, not in main(), so a manual drift check on any day still works" (DRF L229-234, IS-107); `main()` "deliberately left unguarded so manual/ad-hoc runs on a non-trading day still work" (IS-225); the test's text on "a manual recovery run" (IS-281); the drift check's usage line and a manual step of a crash-test scenario give the command line as the way by hand (IS-325). Two programs leave a run with an explicit date out of their own weekend check: "allowed any day" (`fetch_daily_candles`), "unaffected" (`reconcile_positions`) (IS-351). For one of the scripts, the shadow recorder, a later rule forbids every run by hand (IS-327). The same change puts the guard "at the cron entry" (IS-222), which is the script's only entry. HISTORICAL.
- **Actual code path:** DRF L226-244; HBT L176-209; `scripts/wal_checkpoint.py` L50-70; the like entries of the other scripts; the own weekend check of `scripts/fetch_daily_candles.py` (L233-240) and of `scripts/reconcile_positions.py` (L361-365).
- **Actual behaviour and effective value:** FACT: a run from the shell passes the guard; on a weekend or holiday it writes a SKIPPED row and ends with 0, whatever date it was asked for. Only `main()` called from Python goes round it in 22 of the 23; in the control tower the guard stands in `main()` itself, and the option `--force` goes round it. FACT: `daily_trade_review`, which has a guard of its own, offers the same option (HB-S008). For A16's own drift check this means: on a day without trading it cannot be run from the shell; the officer's `--check-change` and evening report, which have no guard, still compare the live crontab then (OFF L627-645, L887-900, L934-945).
- **Evidence:** HB-S003, HB-S008; OF-S020, OF-S025, OF-S037; SI-S022.
- **Result and classification:** ISSUE; KNOWN DEFECT contested, on the question of A03 Z-17, A04 TT-02 and A08 VO-08. FACT; HISTORICAL. Reading 1: "a manual run" is a call of `main()`; then (d) fails and no label is due. Reading 2: it is a run from the shell wherever the script's own text does not speak of a run of `main()`; the words of the change of 17-Jul-2026 that do (its test, the docstring of the token refresh) are not taken as intent for the other scripts, and its words on the place of the guard (IS-222) say only where it was put (both as in A08 VO-08, reading A); then all four conditions hold for 13 scripts. For eleven of them the guard's text makes the promise (IS-107, IS-225; the drift check among them), and the guard outside `main()` is the mechanism; for `fetch_daily_candles` and `reconcile_positions` their own weekend check makes it for a run with an explicit date (IS-351), and the exception in that check is the mechanism. Every run of these scripts from the shell meets the guard at the entry first, the texts name the case, and on a day without trading it does no work, against the texts that promise it. For two more scripts whose guard's text makes a promise (d) fails: for the token refresh, because its own text speaks of a "`main()` run" (A04 TT-02), and for the shadow recorder, because a later rule forbids every run by hand (IS-327). For the other eight of the 23 no text found makes a promise that the guard breaks. Both stated; not given. Nothing was found that settles the question.
- **Severity or impact:** a repair by hand on a weekend does nothing and says so only by a row in a table.
- **Owner:** A16 (the helper, the drift check); the owners of the scripts.
- **Cross-reference:** HB-P02; HT-P02; IC-11; A03 Z-17, A04 TT-02, A08 VO-08 (all kept); A05 DC-15 (kept); A03-45, A08-02 (Rama's inputs for the new system, IS-310, IS-319; not asked again).
- **Rama:** the contested reading (section 10.2); its question is that of A08-02, which Rama answered OPEN, and is not asked again.

##### JR-03 — "A missing calendar can never starve the token" holds for the common guard, but five scheduled jobs, three of them critical, cannot work without the calendar file of the year, and the baseline holds 2026 only (ISSUE (latent))
- **Area and flow:** the guards on a day without a usable `config/nse_holidays_<year>.yaml`, and the work behind them.
- **Issue category:** failure handling; consistency across components (a guard that goes on, a loader that stops).
- **Intended behaviour and source:** "the job RUNS. A missing calendar can never starve the token" (IS-226); "FAILS OPEN (weekday fallback on any calendar error) so a trading day is never skipped" (IS-107, IS-282); "never crash the registry on a missing calendar" (IS-030). Against them the calendar module, which raises an error when the file is absent (IS-100), the guide: "Update it at year-end" (IS-176), and the note of 16-Jul-2026, by which the weekday fallback "collides with the" rule "no real alerts on non-trading days" (IS-323) (IC-12). HISTORICAL.
- **Actual code path:** HBT L192-199; CRG L179-187; `utils/holiday_guard.py` L46-54, L92-95; `core/config_loader.py` L2441-2450, L2480-2514.
- **Actual behaviour and effective value:** FACT, MATCH part: every common guard goes on by the weekday rule, the token refresh among them. FACT, the rest: `monitoring_canary`, `reconcile_positions`, `compute_strategy_metrics`, `eod_broker_reconcile` and `system_manager_eod` load the whole configuration and end with 1 before their work; the last two leave no row (HB-S044). FACT: a damaged file also ends `daily_trade_review`, through its own guard, with an error and without a row (HB-S004); without a file that guard goes on by the weekday rule. From 01-Jan-2027 this is the state without a new file. FACT: a file that exists without dates means "no holidays", without a message, so every guarded job then runs on holidays (A01 B-33). FACT: a missing file is reported by the security watcher and the pre-flight run, the next year's file from 16 days before the end of the year (HB-S045).
- **Evidence:** HB-S003, HB-S009, HB-S044, HB-S045.
- **Result and classification:** ISSUE (latent: it needs another year or a damaged file), with a MATCH part. FACT; HISTORICAL. KNOWN DEFECT considered: (a) holds for the guard, which works as its text says; the five jobs stop in the loader, whose own source wants that (A02 L-01), so (d) fails. Not given.
- **Severity or impact:** on the first trading day of 2027 without a file, three critical checks after the close do not run; the trading process itself does not start either (A02).
- **Owner:** A01 (calendar module), A02 (loader); A16 (guards); A12, A15, A07 (the five jobs).
- **Cross-reference:** HB-P03; IC-12; A01 B-33, A02 L-01 (kept); A01-09, A02-16 (OPEN, IS-321; not asked again).
- **Rama:** not needed.

##### JR-04 — A job whose heartbeat could not be written looks to the officer like a job that did not run: MISSED and CRITICAL (ISSUE)
- **Area and flow:** `record_heartbeat` (HBT L55-95) and its callers.
- **Issue category:** consistency across components; failure handling.
- **Intended behaviour and source:** "True if heartbeat was recorded, False on error (never raises)" (IS-093); a missing heartbeat means that an expected job "goes silent" (IS-178); a missing database "looks identical to 'cron never fired'" (IS-237, a legacy note that names the gap for one report). Two texts want the failure of a heartbeat to be swallowed, so that it never changes the job's result; none asks for a trace. A third reads a missing heartbeat of the shadow recorder as "DEAD" (IS-328). HISTORICAL.
- **Actual code path:** HBT L80-95, L146-153, L201-207; the callers, none of which uses the value (search over the baseline).
- **Actual behaviour and effective value:** FACT: a missing file, a locked, full or damaged database, the analytics file included that every opening attaches (A03 Y-04), a database that is newer than the code (`core/state_store.py` L398-405; A03 N-20) and a wrong working folder all give the same: no row and no log line. When a new schema waits, the store itself writes a CRITICAL log line and an alert file before it refuses (`core/state_store.py` L326-355; JR-42); the helper adds nothing. INTERPRETATION: when the officer can open the database later that day, it shows MISSED and a CRITICAL report for a job that did its work; apart from the schema case, the job's own log names no failure. FACT: only the control tower has a second source, the marker, for the jobs that write one and are due before 17:05 (HB-S013).
- **Evidence:** HB-S012, HB-S013, HB-S015.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: for the helper (a) fails (it has nothing for the missing row; "never raises" works as written); for the officer's judgement, the mechanism of reading 2 in JR-07 and JR-08, (c) is not established for a locked, full or damaged database, and for a waiting schema (d) fails, because the sources accept that every other program is refused then, those that write a heartbeat included (IS-215, IS-236). Not given.
- **Severity or impact:** a false alarm that names the wrong cause; the true one, a database that cannot be written, is not named.
- **Owner:** A16 (helper); A03 (the store).
- **Cross-reference:** HB-P04; A03 Q-20 (kept: the swallowed failure, the answer that nobody reads, the missing trace and the drift check's reading are counted there; this record adds the officer's reading), D-08, Y-04 (kept); A03 N-20, N-38; A06 WD-15; CW-11.
- **Rama:** not needed.

##### JR-05 — SUCCESS has no common meaning, a bad result is a SUCCESS row in many jobs, and the exit code that is to carry the finding has no reader (ISSUE)
- **Area and flow:** what the scheduled programs write as status and return as exit code.
- **Issue category:** consistency across components; intended against actual (conflicting sources, IC-13, IC-14); flow and state.
- **Intended behaviour and source:** a row "on success" (IS-160), "at the END of a cron script after successful completion" (IS-090); since F2 "a delivery/artifact failure can no longer read as SUCCESS" (IS-091); `eod_verify`: "ISSUES_FOUND (a real problem — so cron/monitoring catches it" (IS-147); the audit of 04-Jul-2026 that asked for this exit code names the SUCCESS row as a part of the defect (IS-333). Later notes: "Reserve EXIT CODES for PROCESS HEALTH. Publish BUSINESS FINDINGS through STRUCTURED STATUS FIELDS." (IS-246), "exit 2 is a business finding" (IS-217), and that nobody owns the meaning (IS-248). HISTORICAL.
- **Actual code path:** the jobs of HB-S019; `scripts/reconcile_positions.py` L428-450; `scripts/eod_verify.py` L229-241; HBT L142-153.
- **Actual behaviour and effective value:** FACT: SUCCESS stands for "ended with 0" in the ten timer jobs, ends without work included; for "the check ran to its end" in four jobs, whatever it found; for "no exception" in four AI jobs, also when the program returns 2 or 3; for "the named step was made" in two (HB-S019). In `system_manager_eod` it means that no violation was found, in `reconstruct_excursions` that no trade failed (`scripts/system_manager.py` L1343-1348; `scripts/reconstruct_excursions.py` L412-416, L473-478), and in the briefing and the trade review it can also mean a skipped run (JR-09). FACT: the same kind of finding is FAILED in `reconcile_positions` and SUCCESS in `eod_verify` and `eod_broker_reconcile` (HB-S020). FACT: the exit code of `eod_verify` is stored nowhere (JR-11).
- **Evidence:** HB-S019, HB-S020, HB-S050.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: for `eod_verify` the test was made in A12 EJ-15 ((b) fails, the code has no reader); for the others (d) fails, because the sources differ (IC-13, IC-14). Not given.
- **Severity or impact:** not minor: the officer's COMPLETED says that a program ended, not that its result was good; a reader cannot tell the two.
- **Owner:** the owners of the jobs (A03, A05, A12, A15); A16 (the meaning of the status and its readers).
- **Cross-reference:** HB-P05; HT-P02; A03 J-11, Z-11, Z-18; A05 DC-02, FB-03; A12 EJ-02, EJ-15; A05 IR-04, A03 Z-07 (exit codes of single jobs) (all kept; none is counted again: this record holds the missing common rule); JR-06, CW-01; A03-45, A05-51 (Rama's inputs for the new system, IS-311, IS-316).
- **Rama:** a question about the intent (section 10.1); the note of 06-Aug-2026 waits for Rama's ruling (IS-247).

##### JR-06 — "Every job carries an EXECUTION status AND a FUNCTIONAL status" is the rule; four of the 46 scheduled jobs write one, two of them in one case only (ISSUE)
- **Area and flow:** the functional status of F2 on the side of the jobs.
- **Issue category:** intended against actual.
- **Intended behaviour and source:** the checklist of July 2026: "Every job carries an EXECUTION status AND a FUNCTIONAL status" and "NO new cron/service ships to production without ALL of them" (IS-227, IS-228); the hardening note recommends a criterion for each job and says "Converting the tail is incremental" (IS-231). HISTORICAL.
- **Actual code path:** `scripts/generate_screened_stocks_csv.py` L345-352; `scripts/monitoring_canary.py` L338-349; `scripts/forward_shadow_record.py` L185-187; `reports/daily_trade_review.py` L2897-2899; HBT L24-52.
- **Actual behaviour and effective value:** FACT: the first two write it at every run that is not skipped and ends without an exception, the third only when there is nothing new, the fourth only on a skipped day. FACT: `evidence_backup`, declared after the checklist, has neither a heartbeat nor a functional status (JR-07).
- **Evidence:** HB-S018; HB section 6.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails, because the note itself leaves the rest for later. Not given.
- **Severity or impact:** for the other jobs a bad result can be read only in their own message, report or log.
- **Owner:** the owners of the jobs; A16 (the helper).
- **Cross-reference:** HB-P11; CW-01 (no live reader judges by it); JR-05; A03-49, A05-50, A05-51 (Rama's inputs for the new system, IS-313, IS-316).
- **Rama:** not needed.

##### JR-07 — `evidence_backup` is declared `monitored: true` and writes no heartbeat, so every report of the officer is CRITICAL and every drift check ends at least in a WARNING, whether the backup ran or not (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the declaration at REG L67-81 and the judgement by OFF, DRF and the control tower.
- **Issue category:** consistency across components (a declared sign that the job does not give); intended against actual.
- **Intended behaviour and source:** "every monitored cron emits a heartbeat" (IS-178); a monitored job is expected to leave one (IS-174, IS-234); "none = not verifiable" and the marker are the other declared ways (IS-023); the program names its exit code as its sign: "rc 0 = ok, rc 1 = at least one file failed" (IS-150); a genuinely missed job is MISSED (IS-060). HISTORICAL.
- **Actual code path:** REG L67-81; CRG L137-147; `scripts/backup_evidence.py` L128-139; OFF L391-416, L429-434; DRF L57-80.
- **Actual behaviour and effective value:** FACT: the crontab line writes a marker, the program no heartbeat, and the declaration makes the readers look for a heartbeat. By the code the job is MISSED in the briefing and in the evening report of every trading day, and missing in every drift check. INTERPRETATION: the word CRITICAL then says nothing about the other jobs (CW-02), the drift check never ends with "OK", and a backup that really failed looks the same. The control tower accepts the marker and is quiet.
- **Evidence:** HB-S062; OF-S015, OF-S036.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; INTERPRETATION; HISTORICAL. For the program, A03 J-03 found (a) failing (it has no heartbeat code); that stands. For A16's side, reading 1: the declaration is a wiring that was never finished, and such a mechanism makes (b) fail; no label. Reading 2: the mechanism is the judgement of a monitored job; it fails for certain at every run, for a job that the registry declares and the committed crontab starts, and the outcome, MISSED for a job that ran, contradicts every source found. Both stated; not given.
- **Severity or impact:** not minor: it takes the meaning from the two alarms of A16 on every trading day.
- **Owner:** A16 (declaration, readers); A03 (the program's sign).
- **Cross-reference:** HB-P07; IC-15; A03 J-03 (kept: the missing heartbeat and the daily MISSED are counted there; this record counts what they do to the two alarms of A16), J-05 (kept); A03-50 (Rama's input: one declared completion signal for each job, IS-312); CW-02, CW-04, CW-08.
- **Rama:** the contested reading (section 10.2); A03-50 is not asked again.

##### JR-08 — Monitored jobs end without a heartbeat in cases that are no failure or that are a named failure, so the watchers report "missed" for both (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the ends of the monitored jobs that write no row (HB-S021).
- **Issue category:** failure handling; flow and state (a route without a sign).
- **Intended behaviour and source:** the log review: exit "2 -- no logs to review (empty day)" (IS-145), an ordinary result; a genuinely missed job is MISSED (IS-060), and of the evening run of the system manager, a monitored job, a note says that the officer "flags it MISSED if it does not run" (IS-234); the notes of 25-Jul-2026 call such an end "genuinely uninstrumented" for the shadow recorder (IS-238), which has a row for that case at the baseline, so that a missing one "MEANS DEAD" (IS-328); a note of 20-Jul-2026 names the end after an error: the job "appears as *MISSED*, never as *FAILED*" (IS-329). HISTORICAL.
- **Actual code path:** `scripts/gemini_log_review.py` L187-199, L215-217; `scripts/backup_restore_drill.py` L211-217; `scripts/wal_checkpoint.py` L45-47; `scripts/reconstruct_excursions.py` L448-449; `reports/daily_trade_review.py` L2902-2904; the others of HB-S021.
- **Actual behaviour and effective value:** FACT: on a day without a warning in the log and without notes, `gemini_log_review` writes its file for a clean day, returns 2 and leaves no row; the officer's evening report then calls it MISSED and is CRITICAL for that reason alone. FACT: after an error in their work many further programs end without a row (HB-S021); the officer says MISSED, not FAILED, and the exit code of most of them is stored nowhere (JR-11).
- **Evidence:** HB-S021, HB-S040; HB section 6.
- **Result and classification:** ISSUE; KNOWN DEFECT contested, for the clean day. FACT; HISTORICAL; INTERPRETATION. Reading 1, the program alone: it has a return value for the case and no sign for the monitoring; (a) fails and no label is due. Reading 2, the judgement of a monitored job as in JR-07: the return with 2 stands before the heartbeat, so the row is missing for certain; the program names the case; and MISSED for a job that ran contradicts every source found; all four conditions hold. Both stated; not given. For the ends after an error (c) holds (IS-329); on reading 1 (a) fails, because no code of these programs writes a row for them; on reading 2 (d) fails, because an alarm is due for such a run and comes (IS-062, IS-178), only its word is wrong.
- **Severity or impact:** the better the day, the more certain the alarm; for real failures the alarm comes but names the wrong kind.
- **Owner:** A15 (the log review, the reports); A03, A12, A18 (their jobs); A16 (the readers).
- **Cross-reference:** HB-P06; A03 Z-14, Z-19, J-10, J-11, U-22; A12 EJ-09 (all kept: each counts the ends of its own job; this record holds the clean day of `gemini_log_review` and the rule that is missing for all); the hand-off row at A03 AUDIT L4866; JR-04, JR-05.
- **Rama:** the contested reading (section 10.2).

##### JR-09 — A holiday is recorded in five different ways, and by its marker a skipped run cannot be told from a real one (ISSUE (minor))
- **Area and flow:** the sign of a run that ends early because the day is no trading day.
- **Issue category:** consistency across components (conflicting sources, IC-16).
- **Intended behaviour and source:** a SKIPPED heartbeat (IS-097, IS-173); "status=SUCCESS + functional_status=SKIPPED" (IS-221); an ordinary heartbeat for the briefing (IS-076). HISTORICAL.
- **Actual code path:** HBT L176-209; `reports/daily_trade_review.py` L2889-2900; OFF L911-923; `scripts/preflight/orchestrator.py` L184; `scripts/liveness_probe.py` L117-135; GEN L67-69.
- **Actual behaviour and effective value:** FACT: the common guard writes SKIPPED; the trade review SUCCESS with the functional status SKIPPED; the briefing a plain SUCCESS; the pre-flight phases write no row and a marker with 0; the liveness probe nothing at all. FACT: every guarded job with a marker leaves 0 on a holiday, as after a real run; the marker holds code and time only. INTERPRETATION: no market-day job is called missed on that day, because none is due; but the officer's line "officer + drift-check both ran: OK" and the system manager's "jobs ran" count a skipped run as a run (OFF L665-673; `scripts/system_manager.py` L424-434), and so does a later look at the signs of a day.
- **Evidence:** HB-S003, HB-S004, HB-S017; DG-S022; HB section 3.
- **Result and classification:** ISSUE (minor: no status of a report changes). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails, the sources differ. Not given.
- **Severity or impact:** minor.
- **Owner:** A16 (guard, marker); A15, A20 (the own guards).
- **Cross-reference:** IC-16; A03 H-08, Q-21 (the list of statuses, kept); A03-17 (Rama's input: one list of allowed values, IS-314); the hand-off rows at A08 AUDIT L2023 and L3432 (a skip and a run leave the same marker).
- **Rama:** not needed.

##### JR-10 — No scheduled line has a time limit, a retry or a way to make up for a missed start (ISSUE)
- **Area and flow:** the 46 lines of CRON and the 36 programs and five shell commands behind them.
- **Issue category:** weakness (time limit, retry, missed start); flow and state (no job waits for the one before it).
- **Intended behaviour and source:** the assumption "Cron runs on schedule (crontab reliable)"; if false "EOD jobs missed" (IS-263). No source asks for a time limit or a retry of a line. For a failed token refresh the operator documents give the start by hand (IS-348); for a missed day of the shadow recorder the rule is that it stays lost and is never filled by hand (IS-327). For a second start while the first run is still going the project's rule is a lock file (IS-271; A03 G-27). HISTORICAL.
- **Actual code path:** CRON (no `timeout`, no second start of a line); GEN L72-88.
- **Actual behaviour and effective value:** FACT: cron starts each line at its time whether or not the run before has ended (A03 G-27), and nothing ends a run that hangs. FACT: the jobs from 15:40 to 16:22 follow each other at fixed distances of zero to six minutes, and none waits for the one before (HB-S034). FACT: a failed or missed run is repeated only for the token refresh, the instrument refresh and the first two pre-flight phases (HB-S037); the end-of-day jobs of a day on which the machine was off are never made up. Whether runs met or hung is UNKNOWN (JR-17).
- **Evidence:** DG-S056, DG-S057; HB-S030 to HB-S038.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (no mechanism exists).
- **Severity or impact:** the consequences that were found stand with their owners (A03 G-06, G-08, D-07); a run that hangs is noticed only by its missing sign.
- **Owner:** A16 (the lines); the owners of the scripts.
- **Cross-reference:** HB-P08; A05 FB-11, A08 VO-07, A03 U-25, A08-20 (one start a day, no later run for the same day; kept); A03 G-20; A03 G-27 (kept: the missing lock and two runs at one time are counted there; this record holds the time limit, the retry and the missed start), D-07; A04 RL-06; SD-11; JR-15.
- **Rama:** not needed.

##### JR-11 — For 14 of the 46 lines the exit code is stored nowhere, for two that run many times a day only that of the last run, and `liveness_probe` leaves no sign at all (ISSUE)
- **Area and flow:** the markers of CRON and the rows of the jobs without one.
- **Issue category:** weakness (missing evidence of a run); intended against actual (for the probe).
- **Intended behaviour and source:** `eod_verify` returns 2 "so cron/monitoring catches it" (IS-147); the probe: "monitored:false matches capture_metrics — a 5-minute job cannot be heartbeat-expected" (IS-007), "1 = the probe itself could not run" (IS-149); the note of 17-Jul-2026: a process that hangs is "the canary's / Cron Officer's territory" (IS-245); every new job has "own heartbeat" (IS-228). HISTORICAL.
- **Actual code path:** CRON (22 lines with a marker block); REG L335-388 (no `marker_name`); CRG L137-147; OFF L418-422; `scripts/liveness_probe.py` L117-135, L291-313; GEN L67-69.
- **Actual behaviour and effective value:** FACT: 24 lines write no marker; ten of these jobs can leave the code or the error in a FAILED row, the other 14 nowhere (HB-S040). FACT: `capture_metrics`, which the probe is said to match, has a marker; the probe has none, and its derived way of detection is a marker, so the officer shows "No signal" on every trading day. Every return of the probe's code is 0; the 1 of its text comes only from Python itself, for example at a failed import. INTERPRETATION: as long as its line stands in the crontab, a probe that is not started is seen nowhere, its log included, because a run without an alarm writes nothing there either: its one INFO record has no handler (`scripts/liveness_probe.py` L301-303; A03 G-25); only a crash leaves its error text in the log. It is the check that is to notice a dead trading process. FACT: a marker keeps the last run only (HB-S035). `disk_monitor` runs 24 times and `capture_metrics` 84 times a day, so the evening report sees the runs of 18:00 and 15:55; a run that failed at another time leaves no sign in the monitoring (`disk_monitor` sends a message of its own at its two limits, not after an error).
- **Evidence:** HB-S035, HB-S040, HB-S041, HB-S060 (rows 25, 27, 47); OF-S007, OF-S016.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails for the probe (its comment accepts that it is not expected); for the two jobs that run many times a day (c) fails, because no text found names the case; for the exit codes see A12 EJ-15. Not given.
- **Severity or impact:** not minor for the probe: its silence can mean that all is well or that it does not run.
- **Owner:** A16 (the lines, the declaration); A15 (the probe); the owners of the 14 jobs.
- **Cross-reference:** HB-P09; A12 EJ-15; A13 RV-10 (the probe's silence under a kill; kept); A03 E-36, G-25 (kept); JR-05; CW-03.
- **Rama:** not needed.

##### JR-12 — Four heartbeat names belong to no job of the registry; the two metrics jobs write SUCCESS under one of them and SKIPPED under their own (ISSUE (minor))
- **Area and flow:** the names given to `record_heartbeat` against the names of REG.
- **Issue category:** consistency across components.
- **Intended behaviour and source:** "Short name for the cron job" (HBT, the helper's text); the watchers compare by the registry's names (IS-033, IS-104). Two of the names are of former jobs: `control_tower_size_logger` was replaced by `control_tower`, `premarket_healthcheck` by pre-flight phase A (IS-332); no line of REG or CRON starts their programs by themselves. `pb01_capture` is no job but "one cron_heartbeat row per EOD alert" (IS-332); whether it was meant to be watched was answered OPEN (IS-318). For the metrics script a note at its guard wants the skip under "the job that actually ran" and not "under the wrong name" (IS-331); no source explains the third name that its real runs write. HISTORICAL.
- **Actual code path:** `scripts/capture_metrics_baseline.py` L326, L351-354; `scripts/premarket_healthcheck.py` L216; `ops/control_tower/size_logger.py` L119; `signals/webhook_receiver.py` L806-834.
- **Actual behaviour and effective value:** FACT: no reader of A16 expects the names `capture_metrics_baseline`, `premarket_healthcheck`, `control_tower_size_logger` and `pb01_capture`; the system manager counts these names with all others of the day and names one that is FAILED (`scripts/system_manager.py` L424-434). The metrics jobs are judged by their markers, so their status does not suffer; a holiday row carries the job's name, a real run another one.
- **Evidence:** HB-S022; HB-S060 (rows 34, 46).
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT: not considered (the choice of the name at the guard does what its note says; for the name of the real runs there is no mechanism).
- **Severity or impact:** minor; who counts the rows of a job by its name finds only its holidays.
- **Owner:** A15 (the metrics script, the size step); A20; A06 (`pb01_capture`); A16 (the names).
- **Cross-reference:** HB-P10; the hand-off row at A03 AUDIT L3182; A06 WD-15, XA-05, A06-36 (OPEN; not asked again).
- **Rama:** not needed.

##### JR-13 — A nightly database backup that did not run raises no alarm in A16, although both backups are `critical: true` (ISSUE)
- **Area and flow:** `db_backup` and `analytics_backup`: flag, marker, the officer's judgement.
- **Issue category:** weakness; intended against actual (examined: failure handling).
- **Intended behaviour and source:** "critical: true": "FAILED always alerts" (IS-172); an expected job that "goes silent" is to alert (IS-178); on the other side a missing marker is "never a false CRITICAL" (IS-027, IS-059, IS-191). HISTORICAL.
- **Actual code path:** REG L22-51; CRG L137-147; OFF L359-371, L418-434; RND (NO_SIGNAL in the table only); DRF L70-79 (monitored jobs only).
- **Actual behaviour and effective value:** FACT: both are not monitored. A marker of today with a code other than 0 makes the report CRITICAL; no marker at all is "No signal", counted nowhere in the Telegram text and without effect on the severity. INTERPRETATION: the worse case, no copy at all, gives the weaker sign. FACT: outside A16 the system manager's evening run warns when the day's copy of the main database is missing, small or old; for the analytics copy no program does (HB-S063). Which code a failed copy gives stays UNKNOWN (A03 J-22).
- **Evidence:** HB-S061, HB-S063; OF-S011, OF-S014, OF-S028.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (d) fails, because IS-027 and IS-059 want this outcome for a missing marker. Not given.
- **Severity or impact:** not minor: the loss of the nightly copy of the analytics database can go unnoticed; on a weekend that holds for both (CW-03).
- **Owner:** A16 (declaration, officer); A03 (the backups); A15 (the evening check).
- **Cross-reference:** HB-P12; A03 J-22, J-23 and the hand-off row at A03 AUDIT L3520 (critical and not monitored); SD-09.
- **Rama:** not needed.

##### JR-14 — A run by hand, a dry run, a repair, a run for another day and a run on a copy of the database leave the same row as the scheduled run (ISSUE)
- **Area and flow:** the row of `cron_heartbeat` as the evidence of a scheduled run.
- **Issue category:** weakness (a sign without its origin); flow and state (examined: consistency across components).
- **Intended behaviour and source:** the table is the "execution record" (IS-050) that the watchers read to see whether a scheduled job ran (IS-101, IS-020). No source describes a mark for the origin; the texts on dry runs differ (A03 U-17). HISTORICAL.
- **Actual code path:** HBT L55-95 (name, status, time of the call, duration, message); the entries of DG-S060 to DG-S063; HB-S025 (14 programs write the row in a dry run).
- **Actual behaviour and effective value:** FACT: no field holds the route, the scheduled time or the day that was worked on. INTERPRETATION: a dry run or a run for an old date at noon makes a missed run of the evening's judgement disappear, because any row of the day but a FAILED one satisfies the officer and any row of the last 24 hours the drift check; a FAILED row of a trial by hand makes the report CRITICAL until a later row replaces it. FACT: a run of `generate_screened_csv` for another date judges the file of the current day for its second status, not the one it wrote (`scripts/generate_screened_stocks_csv.py` L319-323, L349-352).
- **Evidence:** HB-S012, HB-S014, HB-S024, HB-S025, HB-S035; OF-S006. HISTORICAL: IS-329 (a crash behind an earlier SUCCESS row of the same day).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (no mechanism for the missing field; the second status of `generate_screened_csv` does what its own text says, "today's CSV", `scripts/generate_screened_stocks_csv.py` L313-316).
- **Severity or impact:** not minor: a missed scheduled run can look done.
- **Owner:** A16 (helper, readers); A03 (the table); the owners of the scripts.
- **Cross-reference:** HB-P13; HT-P02; A03 D-09, U-17, U-18, Z-12; A04 TT-08; A05 IR-05; A07 SL-16; A08 VO-17 (all kept: they count the single programs; this record holds the missing field); A03-10, A03-45 (Rama's inputs, IS-315, IS-310).
- **Rama:** not needed.

##### JR-15 — The lock of `reconstruct_excursions` trusts a process number: after a killed run another program with that number counts as a live run, and the job ends with 0 and without work (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `_acquire_lock` (`scripts/reconstruct_excursions.py` L348-376) and the end at L448-449.
- **Issue category:** failure handling; logic and calculation (a test that is true for the wrong reason).
- **Intended behaviour and source:** "Single-instance file lock (PID-based, stale-aware). Returns False if a live instance already holds it." (IS-155); exit "0 for OK / OK_WITH_NOTES; 1 for FAILED" (IS-151); rule 3.6: "If lock exists": "Stop execution." (IS-271). For the trading process the same test was given up on 17-Jul-2026, because a stale file "naming a recycled PID refuses a legitimate start" (IS-330). HISTORICAL.
- **Actual code path:** L355-376; `utils/instance_lock.py` L68-85; L448-449 (return 0, no heartbeat).
- **Actual behaviour and effective value:** FACT: the test asks whether any process with the stored number exists; it does not compare its name. The file stays when a run is killed or the machine stops. INTERPRETATION: when the number is in use again, for example after a restart of the machine, the job writes one WARNING to its log and ends with 0; its marker says 0, the row is missing, the officer reports MISSED. The state lasts until the other process ends or someone deletes the file. FACT: a lock that is held by a real run ends the same way.
- **Evidence:** HB-S031, HB-S050.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; INTERPRETATION; HISTORICAL. (a) and (c) hold: the lock calls itself "stale-aware", and a killed run or a stop of the machine leaves the file. Reading 1: the case is a killed run that leaves the file; (b) fails, because its number may be free, and by the letter of rule 3.6 (d) fails too. Reading 2: the case is a stale file whose number is in use again, which the sources on the same test name (IS-330), and the rule means a lock that a run holds; then the job is refused for certain, against "Returns False if a live instance already holds it", and all four hold. Both stated; not given.
- **Severity or impact:** the day's excursions are not reconstructed; the marker and the row contradict each other.
- **Owner:** A15 (the script); A01 (the shared test of a process number); A16 (the signs).
- **Cross-reference:** HB-P14; A03 G-26 (the lock), G-01 (the same weakness in the alert watcher's lock) (both kept); JR-08, JR-10.
- **Rama:** the contested reading (section 10.2).

##### JR-16 — The timer counts every exit inside its block as FAILED, a request for help with exit code 0 included, and sends the job's alarm for it (ISSUE)
- **Area and flow:** `HeartbeatTimer.__exit__` (HBT L140-173) and the eight timer jobs that read their options inside the block.
- **Issue category:** logic and calculation; failure handling (a false alarm).
- **Intended behaviour and source:** "FAILED always" is alerted (IS-095); "don't suppress exceptions" (IS-096); the timer is to record whether the script succeeded (IS-090, IS-193). No source speaks of an exit with 0 or of a mistyped option. HISTORICAL.
- **Actual code path:** HBT L142-144 (any exception type), L155-171; the entries of the timer jobs, for example `scripts/refresh_instruments.py` L429-442.
- **Actual behaviour and effective value:** FACT: Python's exit is an exception too, so on a trading day `--help` gives a row "FAILED", "SystemExit: 0" and a message, CRITICAL for `refresh_instruments` and `reconcile_positions`, ERROR for the others; a mistyped option gives the same with 2. On another day the guard ends the run first. FACT: the declared lines pass no such option; it needs a start by hand.
- **Evidence:** HB-S016, HB-S023, HB-S063.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails, no source or code names the case. Not given.
- **Severity or impact:** a false alarm, and a FAILED row that stands until a later one (JR-14).
- **Owner:** A16 (the timer); A14 (the message).
- **Cross-reference:** HT-P02; A05 IR-05, DC-15, FB-12; A07 SL-17 (kept: they count the scripts; this record counts the timer).
- **Rama:** not needed.

##### JR-17 — Whether, when and with what result any scheduled job ran, how long it took and whether two runs met is not established (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the runtime of the 46 lines.
- **Issue category:** none; the answer needs the machine's database, markers, logs and cron's own log.
- **Intended behaviour and source:** "Cron runs on schedule (crontab reliable)", "PENDING_VM" (IS-263); "No DB lock contention" (the crash test, IS-268); "all expected jobs present and SUCCESS" (IS-219). HISTORICAL.
- **Actual code path:** none.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED. HISTORICAL pointers, none of them evidence of a run of the baseline's code: numbers of rows in comments (HB-U01) and of runs by result in legacy notes (`docs/MASTER_PENDING_01-Aug-2026.md` L211-213; `docs/audit/audit_05jul2026.md` L735-736); the officer's dry run on the machine's database for 19-Jun-2026 (17 jobs done, three missed; IS-250); what legacy notes say about live crontabs and single runs from May to September 2026 (SI-S050), about the morning of 19-Jun-2026 without a token refresh and without heartbeats (`docs/SYSTEM_MAP.md` L1983-1985) and about markers that were read on the machine on single days of July 2026 (for example `docs/audit/followup_investigation_15jul2026.md` L55, `docs/audit/batch2_done_17jul2026.md` L133); a report of the officer of 01-Oct-2026 that is not stored in the project (HT-S030).
- **Evidence:** HB-U01, HB-U02; SI-S050, SI-U01; HT-S030, HT-S031.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** no occurrence of any case of this AUDIT is established.
- **Owner:** A16.
- **Cross-reference:** HB-U01, HB-U02, SI-U01; A03 Z-22, Z-24, A05 IR-14, FB-08, A07 SL-27, A08 VO-18 (kept).
- **Rama:** whether the report of 01-Oct-2026 may be used as evidence (HT-S032; section 10.1).

##### JR-18 — The canary looks at its five paths twice in one run and stores only the second look: a restart loop that its own message reports can stand in the row as OK (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the second status of `monitoring_canary` (F2).
- **Issue category:** intended against actual; flow and state.
- **Intended behaviour and source:** a restart loop is measured against "the previous canary run"; a path that is down is recorded "as functional-degraded so it never reads as clean" (IS-326). HISTORICAL.
- **Actual code path:** `scripts/monitoring_canary.py` L198-218, L244-254, L319, L334-347.
- **Actual behaviour and effective value:** FACT: every run asks all five paths twice, once in `main()` for its message (L319) and once more for the stored status (L340); each look at the restart counter saves counter and time (L253). INTERPRETATION: the second look measures only the seconds since the first and calls the service stable, unless it meets it in the state "auto-restart" or after three further restarts; the row then says OK for a path that the message called down.
- **Evidence:** HB-S018; read for this AUDIT (no statement of the STUDY holds it).
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; INTERPRETATION; HISTORICAL. (a), (c) and (d) hold: the second look is the mechanism, the text names the case, and an OK contradicts it. Reading 1: the case is a restart loop; (b) fails, because the second look may still meet the service in "auto-restart". Reading 2: the case is a loop whose second look falls while the service runs; then (b) holds too. Both stated; not given.
- **Severity or impact:** the message itself is sent; only the stored sign of the day can read clean.
- **Owner:** A15 (the program); A16 (the sign).
- **Cross-reference:** JR-06; CW-01 (no live reader judges by this status).
- **Rama:** the contested reading (section 10.2).
