##### CW-01 — The texts say that the officer shows a bad functional status and a dead e-mail path; both checks stand in a function that only tests call, and the live report shows neither (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `build_eod_summary` (OFF L208-266) with its helpers (L154-205) against the live report `build_report` (OFF L682-745).
- **Issue category:** intended against actual; flow and state (a finished check that is not wired).
- **Intended behaviour and source:** "so a dead email channel (SMTP 535) is VISIBLE in the Officer even when every job's execution heartbeat is green" (IS-055); "The Officer flags any functional_status outside this set" (IS-056); "The Cron Officer surfaces the two states separately" (IS-091, IS-092); the checklist and the hardening note name the officer as the place where both are seen (IS-229, IS-230); its test (IS-290); the list of what the operator is to see after the deployment of 15-Jul-2026: "Cron Officer shows FUNCTIONAL status (F2)" (IS-347); the dead path is "surfaced now" by the officer (IS-231); FAILED, MISSING, DEGRADED and UNKNOWN "each means a real gap" (IS-057). `build_report` is the full report since 20-Jun-2026 (IS-072, IS-191), when the map called the older function "legacy" and "kept" (IS-346). HISTORICAL; no source says that the live report leaves them out.
- **Actual code path:** OFF L154-170, L203-266 (called by tests only); L374-426, L588-617, L656-661, L682-745, L928, L941 (live).
- **Actual behaviour and effective value:** FACT: the live report judges by the status word alone. A SUCCESS row with the functional status FAILED, DEGRADED or UNKNOWN, and a PARTIAL row, are "completed"; the marker of a broken e-mail path is not read. FACT: the evening's part (c), "alert path", asks the Telegram service and writes a test file into the alert folder; it does not try the e-mail login, so with a dead e-mail path it says "ALIVE" and raises nothing (OF-S020). FACT: the functional status can be seen only inside the message of a FAILED row and, as text, on three pages of the dashboard (OF-S063).
- **Evidence:** HB-S017, HB-S018; OF-S011, OF-S013, OF-S020.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; HISTORICAL. (c) and (d) hold: the texts name the case, it can arise on any day, and every source found wants it shown. Reading 1: the checks are an unwired part, written into a function that the map had called "legacy" since 20-Jun-2026; (b) fails for such a part; no label. Reading 2: the mechanism is the officer's report as the texts and the list of 15-Jul-2026 describe it; it leaves out both states at every run, so (a) and (b) hold. Both stated; not given.
- **Severity or impact:** not minor: the gap that F1 and F2 were made to close (IS-239) is still open in the live report.
- **Owner:** A16; A14 (the marker of the e-mail path).
- **Cross-reference:** OF-P01; HB-P11; A03 G-03 (when that marker is cleared), J-11; JR-05, JR-06, CW-06.
- **Rama:** the contested reading (section 10.2).

##### CW-02 — One missing or failed job of any weight makes a report CRITICAL, and at the baseline one job is always missing, so the word is the same on every trading day (ISSUE)
- **Area and flow:** `_compute_severity` (OFF L429-434).
- **Issue category:** consistency across components (conflicting sources, IC-04); weakness (an alarm without information).
- **Intended behaviour and source:** "CRITICAL on any FAILED/MISSED or a stale security watcher" (IS-062); its test (IS-292); a genuine miss is "CRITICAL" (IS-342). Against it `critical_miss`, "True if a CRITICAL job that was due (by now) has no heartbeat" (IS-058), and the flag's meaning in the guide and the policy (IS-172, IS-098). The grace was added against a "false-CRITICAL" (IS-017). HISTORICAL.
- **Actual code path:** OFF L429-434, L709-726; RND L30-38.
- **Actual behaviour and effective value:** FACT: the function follows its own text; it does not look at `critical`. INTERPRETATION: a missing AI review weighs as much as a missing reconciliation of positions. With `evidence_backup` always MISSED (JR-07) the briefing and the evening report are CRITICAL on every trading day, and the briefing therefore also goes out by e-mail on each of these days.
- **Evidence:** OF-S014, OF-S015, OF-S026.
- **Result and classification:** ISSUE, with a MATCH part (the function against its text). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (d) fails, because the sources differ. Not given.
- **Severity or impact:** not minor: a true alarm looks like the daily one.
- **Owner:** A16.
- **Cross-reference:** OF-P03; IC-04; JR-07, SD-09, CW-04, CW-05.
- **Rama:** a question about the intent (section 10.1).

##### CW-03 — No report covers a run of a Saturday or a Sunday or one that ends after the evening report; a job that is monitored on Sundays is checked by nobody (ISSUE)
- **Area and flow:** the window of the officer (since midnight, on trading days at 09:20, on weekdays at 18:50), of the drift check (weekdays, 18:00) and of the control tower (weekdays, 17:05).
- **Issue category:** intended against actual (conflicting sources); weakness (a time that no check covers).
- **Intended behaviour and source:** the drift check and the officer "alert if an expected job goes silent" (IS-178); the evening run of the system manager, a monitored job, is flagged "MISSED if it does not run — an active alarm on absence" (IS-234); the report covers "EVERY job due today" (IS-072); the drift check was described as a daily run, the weekend included (IS-101; the crash test: "weekend: only check_cron_drift (daily)", IS-345). On the other side the head of the officer: the evening summary "18:30 Mon-Fri" (IS-051), and the registry, which declares the drift check for weekdays (IS-015) (IC-23). HISTORICAL.
- **Actual code path:** REG L169-182, L683-712; OFF L144-151, L911-923; DRF L57-80; `utils/holiday_guard.py` L92-93.
- **Actual behaviour and effective value:** FACT: `gemini_weekly_patterns` is `monitored: true` and runs on Sunday; no watcher of A16 checks anything on that day, and on Monday it is not due. The same holds for the restore drill when the first of a month falls on a weekend, and for the weekend's runs of the backups, the retention jobs, the Sunday clean-up of the database and the canary. FACT: a run that starts or ends after 18:50 is in no later report; one that is late by more than the grace is MISSED and stays so (OF-S019).
- **Evidence:** OF-S018, OF-S019, OF-S035, OF-S037; HB-S011; OF section 7.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails, because the officer's head and the registry's line of the drift check name weekdays only. Not given.
- **Severity or impact:** not minor: a failed backup, clean-up or drill of a weekend reaches no alarm of A16.
- **Owner:** A16.
- **Cross-reference:** OF-P05; SD-05, JR-13; A03 J-11.
- **Rama:** a question about the intent (section 10.1).

##### CW-04 — A CRITICAL briefing names neither the failed and missed jobs nor a silent security watcher, and the evening Telegram message leaves out two of the reasons (ISSUE)
- **Area and flow:** the texts of the two reports (RND L201-385, L439-634).
- **Issue category:** intended against actual; weakness (an alarm without its cause).
- **Intended behaviour and source:** "no job falls into an uncounted bucket" (IS-080); the pre-flight banner names its state (IS-083); a dead alert path "escalates severity and rides the EOD email" (IS-070); the evening message ends with "Full details → email" (IS-081). By the map's entry of 24-Jun-2026 the e-mail of a CRITICAL briefing holds the "full job list", and the Telegram text ends with "Full list → email" (IS-343); the approved sample of the briefing has lists of completed and pending jobs only (IS-250) (IC-24). HISTORICAL.
- **Actual code path:** RND L244-295, L352-385, L587-634 (briefing); L201-241 (evening, Telegram); OFF L710-733.
- **Actual behaviour and effective value:** FACT: the briefing counts done, pending and skipped jobs. Failed, missed and unsigned jobs are in none of the three counts and in no list, in Telegram and in the e-mail; the e-mail lists completed and pending jobs only, and its subject and text do not show the severity. One reason is shown, a pre-flight that did not report (CW-34); a security watcher that is silent is not named (OF-S029). INTERPRETATION: a token refresh that failed at 08:15 and was not put right by a later run (SD-11) makes the briefing CRITICAL at 09:20 without its name; a gap of at least four between the total and the counts is there on every trading day (OF-S029). FACT: the evening's counts leave out jobs without a signal, not tracked, unknown or pending ones, at least four on a trading day, and the Telegram text names them nowhere; the function that counts every status is called by a test only (RND L110-115). FACT: the evening message names failed and missed jobs, but a CRITICAL that comes from the roster check or from a stale security watcher has its reason in the e-mail only.
- **Evidence:** OF-S028, OF-S029, OF-S009, OF-S012, OF-S016, OF-S034.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: for the briefing (a), (b) and (c) hold on the entry of 24-Jun-2026, but (d) fails, because the approved layout has no other list; for the evening message the outcome is the one that IS-070 and IS-081 describe, so (d) fails. Not given.
- **Severity or impact:** not minor: at 09:20 the operator learns that something is wrong and not what.
- **Owner:** A16.
- **Cross-reference:** OF-P06; A04 TT-07 (the failed token refresh; its other alarms, kept); CW-02, CW-05, CW-44; IC-24.
- **Rama:** not needed.

##### CW-05 — The banner of the briefing shows the pre-flight phase that wrote last: a critical failure of an earlier phase can be gone at 09:20, and a phase that did not start or has not ended raises nothing in the briefing once another phase has reported (ISSUE)
- **Area and flow:** the briefing's use of the pre-flight result file (OFF L488-500, L726-733), which three phases write one after the other.
- **Issue category:** flow and state (a status that the next phase overwrites; a report that does not wait) (examined: intended against actual).
- **Intended behaviour and source:** "Missing or stale (run_date != today) => NOT_RUN", which "escalates the briefing to CRITICAL (spec)" (IS-065, IS-341; test IS-294); the banner knows CRITICAL_FAILURE (IS-083). The pre-flight's texts want a critical finding in its report, its result file and its own alert, "not the exit code", and the status of a clean run of phase A or B in the officer's banner (IS-340); the file is to hold the "worst across the phases run so far (this phase's view)" (IS-349). No source asks that a critical failure raise the severity of the briefing. The gate that was to make the briefing wait is a stub (IS-053). HISTORICAL.
- **Actual code path:** OFF L359-371, L418-434, L488-500, L728-733, L924-925; CRON L58-64; RND L555-565; `scripts/preflight/report.py` L397-421; `scripts/preflight/orchestrator.py` L65-79, L211-218; REG L262-277.
- **Actual behaviour and effective value:** FACT, MATCH part: a missing, unreadable or old result gives CRITICAL; a result CRITICAL_FAILURE of today changes only the line at the head of the message, as the texts describe. FACT, the rest: the file holds one overall status, that of the phase which wrote last; the officer reads only this one. A critical failure of phase A or B that the last phase does not repeat is not shown at 09:20. A phase that did not start or has not ended raises nothing in the briefing once another phase has written the file on that day, because the date in it is of today and the missing marker of the phase is "No signal"; when the marker is still missing at 18:00, the drift check reports the phase (CW-37). A scheduled run that broke off with an error code is FAILED by its marker and makes the briefing CRITICAL, without its name (CW-04). FACT: the briefing waits for nothing. By REG phase C starts at 09:15, watches for 285 seconds and writes its result after the last sample, at the earliest 15 seconds before the briefing starts. INTERPRETATION: when its start and its samples take longer, the banner shows the result of the phase before.
- **Evidence:** OF-S011, OF-S014, OF-S026, OF-S028, OF-S070; read for this AUDIT: `scripts/preflight/report.py` L397-421, `scripts/preflight/orchestrator.py` L65-79, L211-218.
- **Result and classification:** ISSUE, with a MATCH part. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: for the officer's side (d) fails, it shows what the file says, and no source asks it to look at each phase; the comment of the writer (IS-349) says two things, and the test of the writer is A20's. Not given.
- **Severity or impact:** not minor: a critical finding of 08:30 can be missing in the one line that is to carry it; the pre-flight's own alert of that phase was sent all the same.
- **Owner:** A16 (the banner, the missing wait); A20 (the result file).
- **Cross-reference:** OF-P06; CW-02, CW-19 (the stub), CW-34.
- **Rama:** not needed.

##### CW-06 — The officer writes SUCCESS when both ways of delivery failed (ISSUE)
- **Area and flow:** `deliver_report` and the heartbeat after it (OFF L786-856, L928-945).
- **Issue category:** failure handling; intended against actual (conflicting sources, IC-20).
- **Intended behaviour and source:** the audit of 15-Jul-2026: "Heartbeat ≠ delivery. This is the root monitoring gap" (IS-239); "a dead channel is a visible, machine-readable DEGRADED state, not silence" (IS-227); the hardening note recommends for the officer "report generated **AND delivered**" (IS-231). Against them the function's text: "Never raises" (IS-074), and the text at the STARTED row: "a SUCCESS row lands at the end" (IS-077). HISTORICAL.
- **Actual code path:** OFF L786-807, L843-856, L930-931, L943-944; `alerts/telegram_notifier.py` L504-517, L567-591, L678-758.
- **Actual behaviour and effective value:** FACT: a failed alert file is a log line. A Telegram sending that fails raises no error in the officer, which does not look at the answer: for a CRITICAL report, at the baseline every one (CW-02), the notifier adds an entry to the log of failed alerts; for another report a line is left in the job's log only when Telegram rejects the message or when the eight seconds for one message are used up, not when the connection fails at once (CW-11). Telegram that is not configured or is switched off leaves no line at all, because the officer attaches no log handler and the INFO record is dropped (A03 G-25). The function returns the texts, not the outcome, and the caller writes the ordinary heartbeat. FACT: an error while the text is made does end the run, in the evening with STARTED as the last sign. INTERPRETATION: the watchdog, the evening's part (d) and the dashboard then show a report that nobody received as done.
- **Evidence:** OF-S026, OF-S027; read for this AUDIT: `alerts/telegram_notifier.py`, the lines named.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails: no code ties the sign to the delivery, the note of 15-Jul-2026 only recommends it; (d) fails too, because the text of IS-077 describes this outcome. Not given.
- **Severity or impact:** not minor: when the evening's report on the jobs does not arrive, only its absence shows it.
- **Owner:** A16; A14 (the two ways).
- **Cross-reference:** OF-P07; IC-20; CW-01, CW-07, CW-12; A03 G-25 (kept); A03-45 (Rama's input for the new system, "never SUCCESS without a valid completion signal", IS-311).
- **Rama:** not needed.

##### CW-07 — The Telegram form that the officer prepares is never used: the notifier does not accept it, and the text goes out as another form with its marks as plain characters (ISSUE (minor))
- **Area and flow:** `_send_telegram_md` (OFF L786-807) and the notifier's `send` (A14).
- **Issue category:** consistency across components.
- **Intended behaviour and source:** "Best-effort Telegram send with MarkdownV2"; "parse_mode best-effort; plain still delivers if unsupported" (IS-073); the layouts were approved from samples (IS-250). HISTORICAL.
- **Actual code path:** OFF L799-805; `alerts/telegram_notifier.py` L348-356, L858-886; RND L118-125 (the escapes).
- **Actual behaviour and effective value:** FACT: `send` has no parameter `parse_mode`; the call fails with a TypeError each time and is repeated without it. The notifier sends HTML. INTERPRETATION: the stars and backslashes of the other form stand in the message as characters.
- **Evidence:** OF-S008.
- **Result and classification:** ISSUE (minor: the content arrives). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (d) fails, the text accepts this outcome. Not given.
- **Severity or impact:** minor: a message that is harder to read; the pre-flight's message takes the same way.
- **Owner:** A16; A14 (the notifier).
- **Cross-reference:** OF-P07; A14 (later topic).
- **Rama:** not needed.

##### CW-08 — When the live crontab cannot be read, the drift check skips the comparison, its message does not say so, and its good message still says "live == registry" (ISSUE)
- **Area and flow:** `_read_crontab` and `main` of DRF (L132-141, L189-205).
- **Issue category:** failure handling; logic and calculation (a result for a check that was not made).
- **Intended behaviour and source:** the live crontab is compared with the registry each day (IS-102, IS-039); what cannot be read is an alarm: "a live line that no longer parses -> CRITICAL (cannot verify)" (IS-102); "Cron integrity OK: live == registry; all due heartbeats present." (IS-106). For a crontab that is not there no source was found in DRF; the officer shows "UNKNOWN" for the same case (IS-071). HISTORICAL.
- **Actual code path:** DRF L132-141, L195, L144-169; OFF L625-645, L677-678.
- **Actual behaviour and effective value:** FACT: the return code of `crontab -l` is not looked at; an empty answer makes the comparison be skipped, and no line of the message says so. Only a `crontab` that cannot be started or does not answer in ten seconds leaves a WARNING in the log (DRF L138-140). With a missing heartbeat the message speaks of that only; without one the text claims equality. At the baseline a heartbeat is always missing (JR-07), so the false sentence does not appear; and "OK" is printed to the log, not sent. FACT: the officer's part (a) says "UNKNOWN" in the same case, but an unknown part is no issue, so the head line above it still says "ROSTER INTEGRITY: OK" (OF-S021).
- **Evidence:** OF-S032, OF-S020, OF-S021, OF-S036.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (c) is not established: the drift check is itself a line of that crontab, so in its scheduled run an empty crontab cannot be the reason, and whether the command can fail there is not shown. Not given.
- **Severity or impact:** the drift check's comparison can be missing without a word in its message; the officer's roster line of the same evening then says "UNKNOWN" (OF-S020).
- **Owner:** A16.
- **Cross-reference:** OF-P08; CW-09, CW-33; SD-06.
- **Rama:** not needed.

##### CW-09 — The comparison of the live crontab is called bidirectional, but four kinds of difference pass unseen (ISSUE)
- **Area and flow:** `content_drift` (DRF L103-129), used by the drift check and by the officer's part (a).
- **Issue category:** intended against actual (conflicting sources, IC-19); weakness (a check with gaps).
- **Intended behaviour and source:** "BIDIRECTIONAL"; "normalization cannot hide it" (IS-102); "the daily drift-check compares the live `crontab -l` against this (bidirectional)" (IS-039); "is the bidirectional content-pass drift check" (IS-185). On the other side: "only enabled jobs are generated + drift-checked" (IS-037, IS-025). A set is compared, "so line ORDER is ignored" (IS-105). HISTORICAL.
- **Actual code path:** DRF L103-129; GEN L137-144, L198-228.
- **Actual behaviour and effective value:** FACT, seen: a missing, changed or unreadable line and a line of an unknown job (CW-33). FACT, not seen: a further line of a known job at another time; a line of a disabled job; the same line twice; a changed or missing `SHELL` line, which is the fault of FIX-189. On a weekend no comparison is made, on a weekday holiday only the officer's part (a) (JR-01, JR-02). INTERPRETATION, the other way round (latent): a new job without a marker whose name differs from its script's would be reported as "NOT in registry" although it is declared, until the fixed list of five names in the generator (GEN L198-204) is extended (DG-S027).
- **Evidence:** DG-S024, DG-S027; OF-S031, OF-S037.
- **Result and classification:** ISSUE, with a MATCH part. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails for the unseen kinds (no code looks for them), and for the line of a disabled job (d) fails too. Not given.
- **Severity or impact:** not minor: a job can run twice or at a second time, and the cause of the largest known failure of the scheduler would pass.
- **Owner:** A16.
- **Cross-reference:** OF-P08; IC-19; SD-31, CW-33.
- **Rama:** not needed.

##### CW-10 — The drift check says that it "already watches the Officer", but at its own time the officer's evening run is never expected (ISSUE)
- **Area and flow:** pass 1 of DRF at 18:00 and the jobs that start later.
- **Issue category:** intended against actual (conflicting sources, IC-17).
- **Intended behaviour and source:** "cron_officer_eod is monitored, so this pass already watches the Officer: drift-check -> Officer tier-1" (IS-101); every monitored job due today must have a heartbeat (IS-101). Against it the test that expects the exclusion at 18:00 (IS-285) and the watchdog, made for this case (IS-108). HISTORICAL.
- **Actual code path:** DRF L68-71; CRG L299-309; REG (18:15, 18:45, 18:50).
- **Actual behaviour and effective value:** FACT: `forward_shadow_record`, `system_manager_eod` and `cron_officer_eod` start after 18:00 and are left out of the expected set; on the next day they are again not yet due. The briefing of 09:20 is watched. INTERPRETATION: a missing evening report is noticed by the watchdog alone, if its unit is installed; the other two late jobs by the officer alone.
- **Evidence:** OF-S035; OF section 7.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails, because the test and the watchdog's text agree with the outcome. Not given.
- **Severity or impact:** one watcher less than the text says, for the report that sums up the day.
- **Owner:** A16.
- **Cross-reference:** OF-P08; IC-17; CW-12, CW-39.
- **Rama:** not needed.

##### CW-11 — When the officer or the drift check cannot start its work, no message goes out; a WARNING that Telegram does not take reaches nobody; and one waiting schema change stops all three watchers (ISSUE)
- **Area and flow:** the early ends of OFF (L874-908), DRF (L182-194) and WDG (L42-53); the sending of a WARNING (DRF L203-212).
- **Issue category:** failure handling; weakness (one common cause for the watchers).
- **Intended behaviour and source:** the officer "must not become its own single point of failure" (IS-067); every process that meets a waiting schema must "FAIL LOUDLY" and a missed day is accepted (IS-236, IS-215); the watchdog runs outside cron "so it cannot fail the same way as the cron jobs it watches" (IS-108); "a dead channel is a visible, machine-readable DEGRADED state, not silence" (IS-227). The evening push that stops the jobs was "Not decided, not built" (IS-243). HISTORICAL.
- **Actual code path:** OFF L874-879, L903-908; DRF L182-194, L203-212; WDG L41-53; `alerts/telegram_notifier.py` L288-291, L372-444, L567-591, L678-758; `core/state_store.py` L398-405.
- **Actual behaviour and effective value:** FACT: a missing database or a registry that does not load gives a line on the job's own output and exit code 1, which is stored nowhere for these jobs; no alert, no heartbeat. FACT: a WARNING of the drift check that Telegram does not take leaves neither an alert file nor an entry in the log of failed alerts; its text stands in the job's log only. A line on the failed sending stands beside it when Telegram rejects the message (`telegram.4xx_permanent_failure`) or when the eight seconds for one message are used up (`telegram.send_deadline_exceeded`); when the connection fails at once, or when the four tries end before that time, there is none, because the notifier's own line on every sending ("alert_send") is an INFO record and the drift check attaches no log handler (A03 G-25). With Telegram switched off or not configured a CRITICAL of the drift check, too, leaves neither an alert file nor an entry, and no line says that nothing was sent (at the baseline it is switched on). FACT: the officer, the drift check and the watchdog open the database through the same store without catching its refusal; while a newer schema waits, all three end with an error, and the alert file that the store writes speaks of the schema, not of the missing reports (OF-S052). A database newer than the code stops the three in the same way, without an alert file (`core/state_store.py` L398-405; A03 N-20), and so does an analytics file that cannot be opened (A03 Y-04). The watchdog also shares the interpreter, the project folder and `.env` with the jobs it watches (OF-S040).
- **Evidence:** OF-S002, OF-S033, OF-S040, OF-S044, OF-S050, OF-S052; HB-S015.
- **Result and classification:** ISSUE, with a MATCH part (the refusal of a waiting schema is loud, as the rule wants: A03 N-38). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails for the missing database and the registry (no text says that the case is handled); for the schema (d) fails (IS-215, IS-236). Not given.
- **Severity or impact:** not minor: the watchers fail in silence, and the next in line shares the cause.
- **Owner:** A16; A03 (the store); A14 (the WARNING).
- **Cross-reference:** OF-P09; A03 N-20, N-38, D-08, G-25, J-18, Y-04, E-01 (kept) and the hand-off row at A03 AUDIT L1492 (which program meets a new schema first: on a weekday after 18:00 the shadow recorder, the system manager, the officer and the watchdog, in this order; HT, section 6); JR-04, CW-13; SD-01 (a registry that does not load).
- **Rama:** not needed.

##### CW-12 — For the watchdog any row of the day is enough: an evening report that broke off after its STARTED row counts as done (ISSUE)
- **Area and flow:** WDG L47-56 with the officer's STARTED row (OFF L934-945).
- **Issue category:** flow and state; consistency across components (a new status that a reader does not know).
- **Intended behaviour and source:** the watchdog asserts that both "heartbeated today" (WDG L5-9, IS-108; IS-187, IS-199) or "ran today" (IS-127); the STARTED row was added "so the officer stops counting ITSELF as missed; a SUCCESS row lands at the end" (IS-077). No source connects the two. HISTORICAL.
- **Actual code path:** WDG L47-56; OFF L665-673, L937-944.
- **Actual behaviour and effective value:** FACT: the watchdog collects names, not statuses. INTERPRETATION: an officer that ends with an error while the report is built or sent has already written STARTED at 18:50; at 19:30 the watchdog says that both ran. The same holds for FAILED or SKIPPED. FACT: the officer's own part (d), "officer + drift-check both ran: OK", looks for a row of any status too; its own STARTED row, written just before the report is built, satisfies it, so the line says nothing about the officer's own work and judges the drift check by the presence of a row (OF-S020).
- **Evidence:** OF-S020, OF-S041, OF-S027; HB section 3.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (d) fails, because the texts ask for a heartbeat and there is one. Not given.
- **Severity or impact:** not minor: the case for which the second watcher exists, an evening without a report, passes when the officer dies during its work.
- **Owner:** A16.
- **Cross-reference:** OF-P10; A03 H-08 (the list of statuses, kept); CW-06, CW-10, CW-13.
- **Rama:** not needed.

##### CW-13 — The watchdog's own failures raise nothing: without a database it ends with 1 and no alert, after a failed write it still prints "CRITICAL sentinel written", and no program looks at the result of its run (ISSUE)
- **Area and flow:** WDG L42-45, L58-73; the unit files.
- **Issue category:** failure handling; intended against actual.
- **Intended behaviour and source:** "1 = a watcher is down (sentinel written)" (IS-109); "Cron-independent alert" (IS-110); "if either is missing on a market day, it writes a CRITICAL sentinel" (IS-108). HISTORICAL. No source names a watcher of the watchdog.
- **Actual code path:** WDG L42-45 (return 1), L46 (open, not caught), L70-73; `deploy/systemd/cron-watchdog.service` L7-15 (no `OnFailure`); `tests/` (no test of the file).
- **Actual behaviour and effective value:** FACT: a missing database gives a log line and exit code 1, the code that is said to mean that the alert was written. FACT: when the alert file cannot be written, the error is logged and the good line follows. FACT: the dashboard shows the state of the timer, not the result of a run; the watchdog leaves no row of its own.
- **Evidence:** SI-S021; OF-S043 to OF-S045, OF-S047, OF-S054.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (c) is not established for the failed write and fails for the missing database (no text says that it is handled). Not given.
- **Severity or impact:** the last watcher can fail without anyone being told.
- **Owner:** A16; A17 (the unit); A19 (the missing test); A15 (what the dashboard shows).
- **Cross-reference:** OF-P10; A02 K-20 (the fixed folder of its alert file); CW-11, CW-14.
- **Rama:** not needed.

##### CW-14 — "Persistent=true catches a missed run after downtime": a run that is made up on a later day judges that day, not the missed one (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the timer of the watchdog and the script's question "today".
- **Issue category:** intended against actual; logic and calculation (the wrong day).
- **Intended behaviour and source:** "Persistent=true catches a missed run after downtime" (WTM L2-4, IS-128); the script: "if either is missing on a market day, it writes a CRITICAL sentinel" (IS-108). HISTORICAL; no source limits the first sentence.
- **Actual code path:** WTM L8-10; WDG L36-40, L47-56.
- **Actual behaviour and effective value:** INTERPRETATION from the code and the documented behaviour of systemd timers (OF-S046): when the machine was off at 19:30, the timer starts the script at the next start. Before midnight it judges the right day. On a later day it looks for rows of the new day: on a weekday before 18:50 it raises a false alarm, later on that day it finds the new rows, on a Saturday or Sunday it ends with 0. The missed day is never judged.
- **Evidence:** OF-S046, OF-S042; HB-S038.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. INTERPRETATION; HISTORICAL. (a), (b) and (c) hold for a start on a later day: the option is the mechanism, the script always takes the new day, and the comment names the case. Reading 1: the comment speaks of the start only, and the timer does start the missed run; then (d) fails. Reading 2: the comment speaks of the check that was missed; then the outcome contradicts every source found. Both stated; not given.
- **Severity or impact:** after a stop of the machine over an evening, the missing evening is not reported and the next morning can bring a false alarm. Whether it happened: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A16 (the script); A17 (the timer unit).
- **Cross-reference:** OF-P10; CW-12, CW-13; JR-10 (missed starts of cron).
- **Rama:** the contested reading (section 10.2).

##### CW-15 — If cron itself is dead, the crash-test texts expect the drift check to notice it at 18:00; the drift check is a cron job, and outside cron only the watchdog, if it is installed, and a start of the trading process between 08:30 and 09:20 can (ISSUE)
- **Area and flow:** the detection of a dead scheduler.
- **Issue category:** intended against actual (documentation conflict, IC-18); weakness (one detector, not installed by default).
- **Intended behaviour and source:** "Jobs missed, detected at 18:00" (IS-265); "Cron drift detection catches missing jobs" (IS-267); an ordinary silent job: "Missing heartbeat detected. Telegram alert." (IS-266). Against them the watchdog's texts (IS-108, IS-110, IS-187) and "NOT installed by default" (IS-127). For the trading process a dead cron is no reason to stop, "continue with degraded mode" (IS-264). HISTORICAL.
- **Actual code path:** CRON (18:00 line of DRF); WDG; WTM; `scripts/preflight/checks/services.py` L44-46, L71-94; `scripts/preflight/startup_hook.py` L29-32, L51-96; `deploy/token_watcher.sh` L53-71.
- **Actual behaviour and effective value:** FACT: without cron no job of CRON starts, the drift check and the officer included. FACT: outside cron there are the watchdog at 19:30 on weekdays and, when the trading process starts between 08:30 and 09:20 on a trading day and phase A has not reported, pre-flight phase A, which checks the service `cron` and starts it (DG-S062, DG-S065); the ordinary start of the day waits for the token that a cron job fetches. Whether the watchdog's unit was installed at the baseline is UNKNOWN (SD-15). FACT, MATCH part: a single job that fails without a word is noticed as IS-266 says, when it is monitored and due before 18:00.
- **Evidence:** OF-S050, OF-S051, OF-S040; DG-S046, DG-S062, DG-S065.
- **Result and classification:** ISSUE, with a MATCH part. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails, because the later sources state that only a program outside cron can see it. Not given.
- **Severity or impact:** without the watchdog a dead scheduler is noticed by nobody, unless the trading process starts in those fifty minutes.
- **Owner:** A16; A17 (units); A20 (the check of the service).
- **Cross-reference:** OF-P10; IC-18; SD-01, SD-15.
- **Rama:** not needed.

##### CW-16 — Five readers judge the same signs by five sets of rules, so one job can be done for one of them, missing or failed for another and pending for a third (ISSUE)
- **Area and flow:** the officer, the drift check, the control tower, the system manager and the dashboard's job list as readers of rows and markers.
- **Issue category:** consistency across components.
- **Intended behaviour and source:** the drift check follows the officer's way, "MIRRORING the Cron Officer" (IS-104); the registry is to answer for all of them "which jobs should have emitted a heartbeat by now" (IS-020); a job without a heartbeat is MISSED (IS-060, IS-234, IS-342) or "shows as PENDING" (IS-237) (IC-22). HISTORICAL.
- **Actual code path:** OFF L374-426; DRF L57-80; `ops/control_tower/aggregator.py` L94-137; `scripts/system_manager.py` L424-434; `ops_dashboard/backend/api/system.py` L28-52.
- **Actual behaviour and effective value:** FACT: for a FAILED row the officer and the control tower report a failure, the drift check counts it as present, the system manager lists it even after a later success. For a marker with another code than 0 the officer reports FAILED, the drift check and the control tower a run. For no sign the officer says MISSED or "No signal" by the way of detection, the control tower a finding by `critical`, the dashboard's list "PENDING" all day (an address that no page of the baseline reads, OF-S063), the system manager nothing. The window is since midnight, 24 hours or the file's date. FACT: the officer looks for a marker under the job's name, the drift check under the marker's (SD-05).
- **Evidence:** OF-S011, OF-S030, OF-S060 to OF-S063, OF-S067 to OF-S071.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails (no source asks for one judgement by all five). Not given.
- **Severity or impact:** an operator who compares two of them on one day gets two answers.
- **Owner:** A16 (officer, drift check); A15 (the other three).
- **Cross-reference:** OF-P11; IC-22; A03 E-48, G-22, H-08; A05 XC-05, A05-53 (kept; the single differences are counted there, this record holds the missing common rule); A05-53 also holds Rama's input for the new system, one completion record written by the job (IS-317); JR-05.
- **Rama:** not needed.

##### CW-17 — `--check-change` reports a difference when there is none and misses real ones: a disabled job counts as missing, shell jobs are left out, and of several jobs with one script only the last is compared (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `build_change_report` (OFF L291-340) and its call (OFF L887-900).
- **Issue category:** logic and calculation; intended against actual.
- **Intended behaviour and source:** `--check-change` compares the registry with the live crontab (OFF L10-14, IS-051); it answers "Cron registry matches live crontab (python jobs)" or "Cron Divergence Detected" (the function's texts); "Shell jobs are not token-matched (noted)" (its docstring); `enabled: false` = not generated (IS-002, IS-037). HISTORICAL.
- **Actual code path:** OFF L291-340, L888-900.
- **Actual behaviour and effective value:** FACT: the function takes every Python job of REG, disabled ones included. At the baseline `daily_report` is disabled, so a live crontab that equals the committed one is reported as "in registry, not in crontab:" for that job, sent as a WARNING, with exit code 1. FACT: jobs are matched by the name of the script, so of several jobs with one script only the last is compared; a changed command, day or option is not seen. FACT: the return code of `crontab -l` is not looked at: when it gives no text, every Python script of REG is listed as a difference and sent; when the program cannot be started or does not answer in ten seconds, the mode prints a line, ends with 1 and sends nothing (OF-S025). FACT: the mode has no schedule; `check_cron_drift.py` compares the full lines.
- **Evidence:** DG-S072; OF-S025.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; HISTORICAL. (b) and (c) hold for a crontab that equals the registry while a job is disabled: the message is certain, and the case is the committed state. Reading 1: the mode compares what stands in the two files, and its line is true as written; the texts of the mode name no exception for disabled jobs, which came later; then (a) and (d) fail. Reading 2: the mode says whether the registry "matches live crontab", and by the registry's own rule a disabled job has no line there; then the answer is wrong at every run, and all four hold. Both stated; not given.
- **Severity or impact:** a false WARNING for whoever runs the mode by hand; the daily check does not use it.
- **Owner:** A16.
- **Cross-reference:** OF-P12; SD-03, SD-04; CW-09.
- **Rama:** the contested reading (section 10.2).

##### CW-18 — The evening's line on contracts checks nothing: the 0 of "0/45" and "all jobs accounted for" are fixed, while 11 enabled jobs are neither monitored, excluded nor personal (ISSUE)
- **Area and flow:** part (b) of the roster check (OFF L647-654); the word RAN_UNVERIFIED.
- **Issue category:** intended against actual; weakness (a check that checks nothing).
- **Intended behaviour and source:** "(P4 deliverable contracts pending; none silently unmonitored)" (OFF L647, IS-071); "all jobs accounted for via monitored/excluded/personal" (the printed words); every new job needs an owner and a class of monitoring (IS-228); the drift check has one reason of exclusion (IS-015). HISTORICAL.
- **Actual code path:** OFF L647-654; REG (flags); OFF L563-585.
- **Actual behaviour and effective value:** FACT: the number of jobs is counted, the 0 and the sentence are constants; no code asks whether a job is monitored, excluded or personal. By the registry 11 enabled jobs are none of the three (OF-S020), among them both database backups and the liveness probe; a run of theirs that is missing shows at most as "No signal". For nine of them a last run that ended with an error is FAILED, by their marker; for `liveness_probe` and `db_retention_vacuum` it is not seen (OF-S016). FACT: a crontab line that the registry does not know is called RAN_UNVERIFIED on the strength of the line alone, without a sign that it ran.
- **Evidence:** OF-S016, OF-S020, OF-S022; HB-S060.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails: the line announces a later part and has no check. Not given.
- **Severity or impact:** not minor: the report states each evening that no job is left out of the monitoring.
- **Owner:** A16.
- **Cross-reference:** OF-P13; JR-11, JR-13; IS-079 (the meaning of RAN_UNVERIFIED).
- **Rama:** not needed.

##### CW-19 — Texts of the officer, the renderer and the documents about them that no longer fit (ISSUE (minor))
- **Area and flow:** the heads and fixed words of OFF and RND; the message of the drift check; the documents that describe the officer.
- **Issue category:** intended against actual (documentation against code; IC-05, IC-22).
- **Intended behaviour and source:** the times 04:55 and 18:30 (IS-051); the pre-flight gate as a "hook STUB" (IS-053); "for tomorrow's diff" (IS-063) and the heading "vs yesterday"; "No I/O, no DB, no network" (IS-078); "EOD report ≈" 18:50 (IS-082); the officer "hourly" (IS-183, IS-235); a job without a heartbeat "shows as PENDING" (IS-237); the time of the briefing "is a FIXED 09:20 (not wall-clock)" (IS-342; OFF L406-408); the drift check has "no self-signal by design" (IS-015; IC-21). HISTORICAL.
- **Actual code path:** OFF L10-14, L68-71, L347-356, L406-408, L437-458, L924-927; DRF L7-8, L165-166; RND L4-5, L23, L173-176, L287, L328, L338-342, L379, L491, L521-527, L626; REG L169-182, L699-712.
- **Actual behaviour and effective value:** FACT: the jobs run at 09:20 and 18:50 by REG and not hourly; the real result of the pre-flight is read elsewhere (OFF L488-500), the stub returns at once; the change log compares with the latest earlier list, on a Monday that of Friday; the renderer reads the accounts file for the account tag; the time of the evening report is a constant that would not follow REG (SD-02); after the grace a job is MISSED. The briefing takes the clock time of its run, and the fixed 09:20 for a simulated date only (OFF L926-927). The drift check writes a row of its own, while every evening e-mail prints the registry's words on it; it lists a missing marker under "NO heartbeat in 24h" (DRF L165). The head of both reports names as "Mode" the mode of the newest trade, not the configured one, and "Live" on an error or without a trade (OF-S010).
- **Evidence:** OF-S003, OF-S005, OF-S010, OF-S023, OF-S034, OF-S039, OF-S048, OF-S070.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT: not considered (texts only).
- **Severity or impact:** minor.
- **Owner:** A16; the documents belong to no topic (synthesis item S3).
- **Cross-reference:** OF-P13; IC-05, IC-21, IC-22; A03 G-13, G-12 (the change log's other weaknesses, kept); SD-02, SD-13, SD-14.
- **Rama:** not needed.

##### CW-20 — When the strategy table of the briefing cannot be built, no line says so, and the evening's line on the sizing mode names the file's value, not the day's; the claims that table and gate cannot differ, tested for the officer's side (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `_strategy_status_payload` (OFF L461-485), `_tier_mode_line` (OFF L503-513) and the claims that the table and the entry gate cannot differ; the open question A07 IC-009.
- **Issue category:** consistency across components; failure handling (examined: intended against actual, which A07 SL-05 holds).
- **Intended behaviour and source:** "so the gate and the displayed table can NEVER disagree" (IS-153); "so the table never lies" (IS-154); the officer reads "the same values the running app loads" (IS-064); "the briefing must never break on the table" (IS-064). The configuration guide: a changed file counts from the next start; "an edit made in the evening is normally live by next morning" (IS-344). HISTORICAL. A07's record of 25-Nov-2026: the test of these claims is carried forward to the topics named (IS-322).
- **Actual code path:** OFF L461-485, L503-513, L712; RND L374-376, L621-623; `scripts/strategy_status.py` (A07); the gate `signals/signal_processor.py` L955-963; `main.py` L2839, L2855.
- **Actual behaviour and effective value:** FACT: the officer reads `trade_type` and `force_intraday_only` from the settings file at 09:20, with INTRADAY and true as its own defaults, and does not read `delivery_enabled`; the trading process holds validated values from its start. FACT: an error outside the single strategy files (the settings file, an import, the resolver) gives no table and a WARNING in the officer's log, and no line of the briefing says so; a faulty strategy file gives a row "CONFIG ERROR" (`scripts/strategy_status.py` L66-74). INTERPRETATION: at the committed values table and gate agree (A07 SL-05). They can differ when a file was changed after the start or when a value has another type. Neither of them reads `delivery_enabled`: with it off, and the two switches at their committed values, both say "will trade" for an enabled delivery strategy, and the broker adapter's lock refuses the order (A02 K-05, A07 SL-05). FACT: the evening's line "Tier multiplier today" is read from the file at 18:50 in the same way, with "on" when the key is missing (OF-S055); the process holds the mode of its start. INTERPRETATION: an edit made in the evening, the time that the configuration guide names, and before 18:50 is then shown as the mode of the day that was traded with the old value.
- **Evidence:** OF-S053, OF-S055; HT section 6 (A02 K-05; A07 IC-009).
- **Result and classification:** ISSUE for the missing line and for the evening's sizing line; the raw reading for the table is A07 SL-05's and the loss of the table A07 SL-04's, and neither is counted again. KNOWN DEFECT contested, for the claims (the test that A02 K-05 and A07 IC-009 leave to A16). FACT; INTERPRETATION; HISTORICAL. For the officer's side: (a) holds (one shared function is the mechanism); (d) holds (every source claims equality). Reading 1: the claims speak of the function that both sides call, and that is true; the cases of a difference need a change after the start or a configuration other than the committed one; then (b) and (c) fail. Reading 2: the claims speak of the "live behaviour", as the head of the table's file says; the configuration guide describes an edit of the file while the running process "keeps its old values until it restarts" (IS-344), and for an edit between the start of the day and 09:20 the table then shows the new value for certain while the gate keeps the old one; (b) and (c) hold for that case. Both stated; not given. A02 K-05 and A07 SL-05 keep their results; the dashboard's side stays with A15.
- **Severity or impact:** the operator can read "will trade" for a strategy that the running process refuses, no table without a word why, or in the evening a sizing mode that was not the day's. Whether it happened: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A16 (the officer's reading); A07 (the claims and the table); A15 (the dashboard's side).
- **Cross-reference:** HT-P03; A02 K-05; A07 SL-01, SL-04, SL-05, IC-009; A06 XA-11.
- **Rama:** the contested reading (section 10.2).

##### CW-21 — A report that is made for a past day takes the newest sign since that day, so later runs count as that day's (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the officer's option `--as-of-date` (OFF L870-871, L882-883) and its reading of rows and markers.
- **Issue category:** logic and calculation (the wrong day).
- **Intended behaviour and source:** "Latest heartbeat per job for `today` (IST)"; "Simulate the report for YYYY-MM-DD (dry-run a market day on a non-market day)." (IS-350). A note of July 2026 calls the evening report that was lost on 27-Jul-2026 "regenerable (derived from the DB)" (IS-243). HISTORICAL.
- **Actual code path:** OFF L144-151, L359-371, L689, L705-706, L882-883; `core/state_store.py` L3327-3340.
- **Actual behaviour and effective value:** FACT: the rows are read from the midnight of the day asked for, without an end, and the newest row of each name counts; a marker holds the last run only; the crontab, the registry and the security watcher's file are those of now. INTERPRETATION: a job that failed or was missing on that day and ran later is shown as done, and a job that is judged by its marker as "No signal".
- **Evidence:** OF-S006.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; INTERPRETATION; HISTORICAL. (a) holds (the option and the reading function are the mechanism). Reading 1: the option is for a trial of the report; neither its help nor the note of July 2026 says that such a report shows the signs of the past day; then (c) fails and no label is due. Reading 2: the case is the report for a past day, which the help names and on which the note counts for the lost evening report, and a job that ran again since; then the later row is taken for certain, against every source found, and all four hold. Both stated; not given.
- **Severity or impact:** not minor: a report that is made up by hand and sent can show a job that failed on that day as done, when the job ran again since; no scheduled report uses the option.
- **Owner:** A16.
- **Cross-reference:** CW-14 (the watchdog's wrong day); JR-14 (the row that such a run writes).
- **Rama:** the contested reading (section 10.2).
