# A16 — STUDY: Scheduler, cron registry and scheduled-job control

**Status:** DRAFT, not approved — the STUDY of topic A16 (Document 04, section 4, step 4); Revision 1: checked by the two independent helpers (D-67) and corrected. ChatGPT's review of the complete package (step 5) is recorded in the Topic Completion Register, entry A16.
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from its own static reading of the baseline and the five evidence files (section 13), after the A16 opening commit was verified (D-67; section 1.4). Revision 1, 2026-12-23: the STUDY and the evidence files corrected and completed after the read-only check by the two helpers (section 1.5).
**Purpose and scope:** The factual study of how the legacy system declares, generates, installs, starts and watches its scheduled jobs, at the fixed baseline: the cron registry and its loaders, the generator and the committed crontab, the route from a declaration to a running program, what enables or stops a job on a day, overlap and repetition, the signs a run leaves (heartbeats and markers), and the programs that read them for A16: the cron officer with its renderer, the drift check and the watchdog. It holds the complete schedule-to-script map and A16's side of every item handed to A16 by A01 to A13 and by the Open Issues Register. It answers the nine study questions of the investigation direction (section 1.8). It classifies nothing as ISSUE, MATCH or KNOWN DEFECT: the comparison with intent is the AUDIT's (Document 04, step 6).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone with grep, sed, awk, counting scripts that read the files as text, and read-only `git` commands; nothing in it was written, run, imported, tested or installed, no crontab was installed or read from any machine, and no broker, scanner, webhook or other endpoint was contacted; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and none of them was opened (D-07). Project records: algocore_system `main` at `da2d1328ed07f44df92164b3a16bd2f93a44611b` (written `da2d1328`), read only. External pages on cron, systemd, SQLite and Bash, read on 23-Dec-2026, are named where a statement uses them.
**Related documents:** Documents 02, 04, 05, 06 (section 4.2), 07 and 08 (section 9); the Master System Investigation Index, entry A16 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25 and D-67; the investigation direction for A16 (ChatGPT, 23-Dec-2026); the A01 to A13 RECONCILED TOPIC RECORDS and AUDITs (owner rows and pointers); the Open Issues Register; the Audit Findings Register; the existing legacy technical records (section 10); the five evidence files of section 13.

Statement IDs: DG-Snnn (evidence file `A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md`), HB-Snnn (`A16_GUARDS_OVERLAP_HEARTBEATS_AND_MARKERS_2026-12-23.md`), OF-Snnn (`A16_OFFICER_DRIFT_CHECK_WATCHDOG_AND_READERS_2026-12-23.md`), SI-Snnn (`A16_SOURCE_FILE_INVENTORY_2026-12-23.md`) and HT-Snnn (`A16_PRIOR_TOPIC_HANDOFFS_2026-12-23.md`); the same IDs carry into the AUDIT and the RECONCILED TOPIC RECORD. IDs are numbered by section and leave gaps. The UNKNOWN items are DG-U, HB-U and SI-U; the points for the AUDIT DG-P, HB-P, OF-P and HT-P. "Job n" is the number of a job in the two job tables (DG-S050, HB-S060). File and line references are in the evidence files.

## 1. Purpose, scope, exclusions, baseline and method

### 1.1 Purpose and scope

The nine files that the index gives to A16 as whole files, 3,755 lines, every one read (SI-S001, SI-S002): `config/cron_registry.yaml`, `core/cron_registry.py`, `deploy/cron/trading-system.cron`, `scripts/generate_crontab.py`, `scripts/check_cron_drift.py`, `scripts/cron_officer.py`, `scripts/cron_report_render.py`, `scripts/cron_watchdog.py` and `utils/cron_heartbeat.py`. With them, as D-67 (A1) sets the boundary: the entry part of each of the 35 programs of other topics that the registry starts (guard, heartbeat calls, exit codes), and the other readers of A16's declarations and signs.

### 1.2 Exclusions and boundaries

- A16 owns when and how a job is declared and invoked: declaration, enablement, invocation, arguments, working folder, references to the environment, locking and overlap, heartbeat and recorded outcome. What a job does belongs to its functional topic and was not studied.
- Files of other topics are read at the interface only: 87 files, each with its owner and the fragments cited (SI-S010). No file changes its owner.
- Not studied here: the three hooks and the systemd units as deployment (A17), read only for what they do with the crontab and the watchdog; the delivery of alerts (A14); the reports, the control tower and the dashboard (A15); the pre-flight run (A20); the schedules inside `main.py` (A01, A12); the tests (A19), read as pointers only.
- Paper-mode branches are not studied (live only).

### 1.3 Fixed baseline

trading-system-prod-snapshot at `970aabf3` (D-21), a commit of 11-Sep-2026. No crontab file taken from a machine, and no database, log or marker file, is in it (SI-S031); one legacy text quotes a crontab of 18-May-2026 (HISTORICAL, SI-S050 (a)).

### 1.4 Method

- D-67 (D2, M2): after the A16 opening commit `da2d1328` was verified, Claude read the nine files function by function, then the entry part of every scheduled program, then every place in the production code that reads the registry, a marker or a heartbeat. The evidence files hold the statements with file and line references; this STUDY gives the answers and points to them.
- The two job tables were generated by read-only scripts that read the registry and the crontab as text; no legacy module was imported. The crontab was compared with the registry by an own composition of the lines, not by running the legacy generator (DG-S030).
- Two constructions of a hook were tried in an empty folder outside the clone with test text only; no legacy file was involved (DG-S043, DG-S044).
- Counts are the output of read-only counting scripts run on 23-Dec-2026, labelled by step: C1 files and lines (SI-S001), C2 interface files (SI-S010), C3 tests (SI-S020), C4 owner rows (HT-S001), C5 register entries (HT-S002), C6 Owner texts (HT-S003), C7 table rows of the AUDITs that name A16 (HT-S004, HT-S006).

### 1.5 Check by the two helpers

Two read-only helpers (Claude Opus 5.6, effort max; D-67, D3) checked the first version on 23-Dec-2026, split by file: helper A the declarations file, the guards file and sections 2 to 5 and 7; helper B the officer file, the source inventory, the ledger and the other sections. They opened the code behind the statements, made the counts and the comparison of the crontab again with own scripts, and looked for readers and declarations that the STUDY had missed. They reported 141 findings: helper A 68 (61 REQUIRED, 7 MINOR), helper B 73 (62 REQUIRED, 11 MINOR). Claude re-checked them against the code, opening the places on which a corrected statement rests, and rejected none; every finding is applied in Revision 1. The helpers drafted nothing and decided nothing. No finding changes a classification, because a STUDY has none.

Because a changed text does not prove that a finding was applied, two read-only helpers then compared the whole content of each of the 141 findings with the corrected text: 135 were carried in full, six in part and none was missing. They added 42 remarks on new or changed text (23 REQUIRED, 19 MINOR), four of which correct numbers or words of the findings themselves. Claude checked the six parts and the remarks against the code and the records and applied all of them.

The finished text was then checked once more, as ChatGPT's review of 23-Dec-2026 required: the two helpers, A and B, read each of the six parts and the 42 remarks in the final text against the baseline and the records, the other text changed since the comparison, and the six files for contradictions. What they still found was corrected and checked by them again, until neither had an open finding.

New in Revision 1 are 21 items: DG-S007, DG-S027, DG-S028, DG-S065, DG-S076, HB-S026, HB-S044, HB-S045, OF-S006 to OF-S009, OF-S070, OF-S071, SI-S023, HT-S006, and the points DG-P10, DG-P11, HB-P13, HB-P14 and HT-P03. The number of interface files named in the inventory rises from 65 to 87.

The corrections that change an answer of the first version: a missing or damaged calendar stops the work of five jobs, a damaged one also that of the daily trade review (4.3); other programs do repeat or make up four jobs (4.4); an old crontab stays also when the `crontab` command refuses the file (3.5); a registry without its `jobs` part gives an empty but installable crontab (3.1); four monitored jobs are judged by their marker, with other results in the five readers (5.4); the dashboard shows the state of the watchdog's timer (6.3); and one open question that A07 carried forward belongs to the list for the AUDIT (12).

### 1.6 Runtime evidence limit

A declaration, a committed crontab and a schedule are never proof that a job was installed or ran. Every statement about behaviour is about what the code does when a path is reached; whether it ran, when and with what result is UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2; DG-U01, HB-U01). Legacy texts about live events are HISTORICAL (DG-S047, SI-S050). One evening report of 01-Oct-2026, described in the A03 record, is used as HISTORICAL background only (HT-S030 to HT-S032).

### 1.7 Labels

FACT (read in the code), INTERPRETATION (a reading of facts, with its basis), UNKNOWN / NOT ESTABLISHED, HISTORICAL (a legacy comment's or document's claim about the past), OPEN QUESTION, OPEN FOR RAMA. KNOWN DEFECT is not used in a STUDY.

### 1.8 Where the direction's questions are answered

| Q | Question (shortened) | Section | Main statements |
|---|---|---|---|
| 1 | Source of truth: loading, validation, further declarations, disabled and malformed jobs | 3.1 to 3.3 | DG-S001 to DG-S019 |
| 2 | Generated, committed and installed schedule | 3.4, 3.5 | DG-S020 to DG-S047; DG-U01 |
| 3 | Invocation of each job; scripts without a schedule, jobs without a target | 4.1, 4.2, 7 | DG-S050 to DG-S065, DG-S070 to DG-S076 |
| 4 | Enablement and calendar guards; different routes | 4.3 | HB-S001 to HB-S011, HB-S044, HB-S045; DG-S058 |
| 5 | Overlap, locks, time-outs, retries | 4.4, 4.5 | HB-S030 to HB-S039; DG-S056, DG-S057 |
| 6 | Heartbeats and markers: writers, readers, meaning | 5 | HB-S012 to HB-S026, HB-S040 to HB-S063; OF-S060 to OF-S071 |
| 7 | Officer, renderer, drift check, watchdog | 6 | OF-S001 to OF-S055 |
| 8 | Complete schedule-to-script map | 7 | DG-S050, HB-S060; DG-S070 to DG-S076 |
| 9 | Cross-topic consistency | 8 | section 8; HT |

### 1.9 Security restriction

D-07 is in force: no credential file was opened and no credential value was looked for or written down. The account code that two command lines carry is written `ACCT`, and the project folder of the machine `PROJ`.

## 2. A16 in brief

- FACT: one YAML file, the cron registry, declares 47 jobs; 46 are enabled. A generator turns them into a crontab, which is committed. At the baseline the committed crontab equals the registry in every character of its 46 command lines (DG-S001, DG-S006, DG-S030).
- FACT: each job is described twice in the registry, once as text (`schedule`, `cadence`) and once as cron fields. The crontab follows the cron fields; every later decision "was this job due" that uses the registry follows the text. No scheduled code compares the two; only a manual mode of the officer does so indirectly, through the live crontab (DG-S002, DG-S014, DG-S015, OF-S025).
- FACT: by the repository, a push to the main branch installs the crontab when the generated and the committed text agree, and otherwise leaves the old one in place with a warning on the pusher's screen while the new registry is already deployed. The old one also stays when the `crontab` command refuses the file; then only the command's own message shows it (DG-S042). What was installed on the machine is UNKNOWN / NOT ESTABLISHED (DG-U01).
- FACT: cron only starts lines. There is no lock, time limit, retry, order or dependency in any of them, and no catch-up after a stop of the machine. Other programs repeat or make up four of the jobs: the token refresh, the instrument refresh and pre-flight phases A and B (HB-S030, HB-S037, HB-S038, DG-S057).
- FACT: the exchange calendar is not in the schedule. A job skips a holiday only when its own program asks the calendar; 29 of the 31 enabled market-day jobs do, two do not (HB-S002, HB-S005, HB-S010).
- FACT: a run can leave two signs: a marker file with the exit code (22 of 46 lines) and a row in the heartbeat table (most programs). No sign of A16 records the start of a run, the officer's evening run apart (HB-S012, HB-S040, HB-S050).
- FACT: a SUCCESS row means different things in different jobs, from "the program ended with 0" to "the check ran, whatever it found" (HB-S019).
- FACT: three programs of A16 watch the jobs, in four runs: the officer with its briefing (09:20) and its evening report (18:50), the drift check (18:00) and, outside cron, the watchdog (19:30). They judge the same sign by different rules, and none of them judges by the functional result that four jobs can store (HB-S018, OF-S011, OF-S013, OF-S030, OF-S041, OF-S069).
- INTERPRETATION (from HB-S062, OF-S014, OF-S036): one job, `evidence_backup`, is declared as watched by a heartbeat that its program never writes. By the code this alone makes every briefing and every evening report CRITICAL, the evening report also on a weekday holiday, and every drift check a WARNING at least on each trading day.
- FACT: when the calendar file of the current year is missing or damaged, the guards let the jobs run (a damaged file ends the daily trade review in its own guard), but five jobs end before their work because the configuration does not load (HB-S004, HB-S044).
- FACT: while a new database schema waits for the next start of the trading process outside market hours, officer, drift check and watchdog all end with an error before they judge anything (OF-S052).

From declaration to report:

| Step | Where | What it does | What it does not do | Statements |
|---|---|---|---|---|
| declare | registry | name, times twice, command, wrapper, log, marker, flags | say what success is | DG-S001, DG-S002 |
| generate | generator; pre-commit hook | crontab text from the enabled jobs | validate the registry, a missing `jobs` part included | DG-S013, DG-S020, DG-S041 |
| install | post-receive hook | replaces the user's whole crontab when both texts agree | stop the deployment when they differ | DG-S042 |
| start | cron | runs the line at its time | holidays, overlap, order, catch-up | HB-S002, HB-S030, HB-S038 |
| enter | the job's program | asks the calendar in most cases | — | HB-S003 to HB-S005 |
| sign | marker block; heartbeat helper | exit code and time; one row at the end | the start; the route; the day that was worked on; a reason only as free text | HB-S012, HB-S014, HB-S040 |
| judge | officer, drift check, control tower, others | compare the signs of the day with what is due | the result of the job's work | OF-S011, OF-S030, OF-S060 |
| report | officer, alert files, Telegram | text and severity | check that the report arrived | OF-S026 to OF-S029 |
| watch the watchers | watchdog | asks for a sign of the officer and of the drift check | leave a sign of its own; the dashboard shows the state of its timer and, on the main page, the time of its last change | OF-S041, OF-S045 |

## 3. Declaration, generation and installation (Q1, Q2)

### 3.1 The registry and its loaders (Q1)

FACT: the registry calls itself the "SINGLE EXECUTABLE SOURCE OF TRUTH" and holds 47 jobs and one block for the officer (DG-S001). For the crontab that is what the code does: no other file of the baseline puts a line into it (DG-S030, DG-S045).

FACT: there are two loaders, and a third reader in the dashboard. `CronRegistry.load` checks the file and refuses it as a whole when one job is wrong; the officer, the first part of the drift check, the per-job alert, the control tower and the pre-flight run use it. In the evening the officer also reads the bytes of the file, for a short check sum in its report. The generator, and with it the crontab, the hooks, the second part of the drift check and the officer's roster check, reads the same file with a loader that checks nothing (DG-S010 to DG-S013).

FACT: the generator stops when the YAML cannot be read, when a part of it has the wrong form, when an enabled job has an unknown wrapper, no cron fields or no command, and, when it writes to a file, at a character that is not ASCII; it checks nothing else (DG-S013).

INTERPRETATION (from DG-S011, DG-S013): a registry with an unknown or misspelt field can therefore still produce and install a crontab, while every program that uses `CronRegistry.load` (officer, drift check, control tower, per-job alert, pre-flight run) refuses to load it. A job whose `enabled` is misspelt, or holds the text "false", counts as enabled in the generator. When the key `jobs` itself is absent or misspelt, the generator gives a crontab without any job and reports success, and the hooks would stage and install it.

FACT: neither loader checks that the two descriptions of a job agree, that the cron fields are valid, that the script exists, or that two jobs do not share a marker (DG-S012). Some unreadable values are replaced without a word, for example a time of the officer block (DG-S012).

### 3.2 Two descriptions of one job (Q1)

FACT: at the baseline the times of the two descriptions agree for every job. The days differ for the two database retention jobs: both texts say "02:30 daily", while one line runs Monday to Saturday and the other on Sunday (DG-S003). Both count as due every day (DG-S015). "Due" is decided by the cadence, with the weekday or the day of the month where the cadence needs one, and by the holiday calendar; without a calendar for the year every Monday to Friday counts as a trading day (DG-S015).

FACT, disabled jobs: the generator leaves them out. The rule for "due" does not look at `enabled`, so the disabled `daily_report` counts as due on every trading day and appears in every trading-day report of the officer (DG-S015, OF-S012). The system manager, too, still expects its file and by the code warns "MISSING" at its run of every evening, unless the report was made by hand that day (DG-S007). The function that lists the expected heartbeats does not look at it either; this has no effect today, because the job is also not monitored (DG-S016).

FACT: several fields and methods have no effect. `market_day_only` is read by no program of A16, a one-time import mode of the generator apart; two times of the officer block are read by nobody; `log_marker`, a permitted way to detect a run, is set by no job and implemented by no reader; and some fields are set by no job, among them the flag for a private command-line tool whose four lines no longer exist (DG-S017, DG-S028).

### 3.3 Further declarations of time (Q1)

FACT: outside the registry, the watchdog has its own timer in a systemd unit, the only timer unit of the baseline. A log rotation file with the word `daily` (A17) deletes old files in the same folder that the job `log_cleanup` clears; whether it was installed is UNKNOWN. The long-running services and the times inside `main.py` belong to other topics (DG-S004). Times of registry jobs are written a second time as fixed values or text in other files, for example in the officer, the renderer, the watchdog's units, the control tower (for two jobs), the pre-flight start hook, the dashboard and the configuration loader, where 18:15, the time of the shadow recorder, limits the configured stop time of the trading process. None of these places reads the registry for the time; one test compares the 18:15 with it (DG-S005). Some texts are out of date: the head of the officer gives 04:55 and 18:30 for 09:20 and 18:50 (OF-S005), and the heads of several job programs name other times than the registry (SI-S042 (n)).

### 3.4 The generator and the committed crontab (Q2)

FACT: a line is made of the cron fields, a prefix, the command, the log redirect and, for 22 jobs, a marker block. The prefix of the 42 Python jobs changes to the project folder, loads `.env` and starts the interpreter of the virtual environment; the five shell jobs have none (DG-S020 to DG-S022). The file sets the shell, and no mail address, search path or time zone (DG-S023).

FACT: when the prefix fails, the program is not started, the marker holds the error code of the prefix, and the message goes to cron's own output, not to the job's log (DG-S021).

FACT: an own comparison of both files gives 46 enabled jobs and 46 command lines, equal byte for byte and in the same order (DG-S030). No test of the baseline makes this comparison (SI-S023).

FACT: the drift check and the officer's evening report find the job's name of a live crontab line by a rule: the marker's name, else a fixed list of five names, else the name of the script (DG-S027). A new job without a marker, whose name is not that of its script, would therefore be reported as unknown although it is declared (INTERPRETATION, DG-S027).

### 3.5 Installation (Q2)

FACT: the generator installs nothing (DG-S026). Three hooks, files of A17, touch the crontab (DG-S040 to DG-S044):

| Hook | Where | What it does | State by the repository |
|---|---|---|---|
| pre-commit | a developer's clone | makes the crontab again when registry or generator is committed; a failing generator stops the commit; a commit of the crontab alone is not touched | must be copied by hand |
| pre-receive | the receiving repository | on a push to `main`: would refuse it when the crontab differs from the registry or changes by more than 40 %. This check lets a push pass in the dry-run mode, with an override word in the last commit message (not when the generator fails), or when registry, crontab or generator is missing from the commit. The hook's other part, the guard for market hours, is A17's (DG-S043) | "NOT INSTALLED by default"; by an own test of its comparison it would otherwise refuse every push to `main` (DG-S044) |
| post-receive | the receiving repository | on a push to `main`: deploys the files, compares, and installs the crontab when both agree | described by legacy texts as active (HISTORICAL) |

FACT, three results of the post-receive hook (DG-S042): both texts agree and the crontab is installed; they differ, or the generator fails, and a warning is printed; or they agree but the `crontab` command refuses the file, and only its own message is printed. In the last two cases the files are deployed all the same, so a new registry can stand beside the old crontab, and the hook ends normally.

FACT, who can notice this: the next programs that compare the live crontab with the registry are the drift check at 18:00 on trading days and the officer's roster check at 18:50 from Monday to Friday (OF-S020, OF-S031). A monitored job that is new, or was moved to an earlier time, can show up before that as missing, in the officer's briefing at 09:20 and in the control tower at 17:05 (OF-S011, OF-S060).

UNKNOWN / NOT ESTABLISHED (DG-U01): which crontab, hooks and watchdog units were installed at the baseline. HISTORICAL: legacy records name, among others, 41, 45, 47 and 46 lines on different days of 2026, an edit of the live crontab by hand on 04-Aug-2026, and, on 29-Aug-2026, a machine whose crontab was behind the registry. An older record of this project describes the crontab of a testing machine on 17-Sep-2026, with 42 lines, five jobs switched off and one line added by hand; for production no later record was found (DG-S047, SI-S050).

## 4. From declaration to a running program (Q3 to Q5)

### 4.1 The scheduled route (Q3)

FACT: each line runs as the one user whose crontab it is. The working folder, the environment and the interpreter of a Python job come from the prefix. The heartbeat's database, the calendar folder of the common calendar guard (4.3) and the default paths of some programs are relative to that folder; other programs build their paths from their own location (DG-S020, DG-S054, DG-S055, HB-S015, HB-S024). Thirteen Python jobs pass arguments; two of them pass an account code that the registry writes out (DG-S054). Some scheduled programs also call functions of others, so a change in one can reach another job (DG-S063). Output is appended to 38 log files by 44 lines; two shell jobs write none (DG-S050). The exit code is kept by the 22 lines with a marker; for ten of the other 24 lines a FAILED row holds it, or the text of the error, when the run fails (for two of them only after an exception); for 14 lines it is stored nowhere (HB-S040).

FACT: the five shell jobs have no program behind them; the registry line is the whole logic: delete old logs, copy two databases, delete delivered alert files, delete the broker token file (DG-S053).

### 4.2 Other routes to the same programs (Q3)

FACT: the same programs can also be started by hand; by the automatic repairs of the pre-flight run (token refresh and instrument refresh); and, for pre-flight phases A and B, by the start of the trading process. These routes do not pass through the prefix of the crontab and write no marker. Where the program writes a heartbeat, it carries the same name, so no reader can tell it from the scheduled run (DG-S060 to DG-S062, HB-S014). The pre-flight run writes none: a phase started this way leaves no sign of A16, only its own files and messages (HB-S060, rows 14, 18 and 19). No systemd unit of the baseline starts a program that the crontab also starts (DG-S064).

FACT, conditions of these routes (DG-S061, DG-S062, DG-S065):

- A repair starts only after its check has failed: the token refresh in phases A and B, when the token file is missing or not of today; the instrument refresh in phase A only, when the file is missing or two or more trading days behind. An instrument refresh that failed at 09:00 is therefore repeated on the next trading day at 08:30.
- The pre-flight waits 30 seconds for a repair and then counts it as failed, while the started program goes on.
- The repairs start `python` from the search path, not the interpreter that the crontab names. The crontab sets no search path; whether the repair finds a usable `python` under cron is UNKNOWN / NOT ESTABLISHED.
- The start hook works between 06:00 and 09:20 on a trading day; from 09:14 it can start both phases side by side.
- Phase A also checks that the service `cron` is active and starts it when it is not. But phase A is itself started by cron, by the start hook or by hand.

### 4.3 What enables or stops a job on a day (Q4)

FACT: four separate means decide: the switch `enabled`, the day fields of the line, a check of the calendar inside the program, and limits inside single programs (HB-S001).

FACT, the enabled market-day jobs on a weekday holiday (HB-S003 to HB-S006, HB-S010):

| Jobs | Guard | What happens |
|---|---|---|
| 24 | common guard of the heartbeat helper | a SKIPPED row, end with 0 |
| 5 | own guard | no work; four write no row (the three pre-flight phases and `liveness_probe`), one a SUCCESS row with the word SKIPPED in its message (`daily_trade_review`) |
| 2: `system_manager_eod`, `cron_officer_eod` | none | the full run; the test for this subject passes both, because it only looks for a word in the file |

FACT: the common guard stands in the entry that the shell also uses, so a run by hand on a holiday or weekend is skipped as well, although several texts say that it still works. Two programs offer `--force` to pass the check: the control tower and the daily trade review (HB-S008).

FACT: the baseline holds one calendar, for 2026. For a date of another year, and when the file cannot be read, the guards fall back to "Monday to Friday"; a file without dates means "no holidays" (HB-S003, HB-S009). So, the daily trade review with a damaged file apart, the guards themselves stop no trading day by a calendar error, and a holiday can be worked.

FACT, the work behind the guards can stop: the loader of the whole configuration requires the calendar of the current year. When it is missing or damaged, five jobs end with 1 before their work: `reconcile_positions`, `compute_strategy_metrics` and `monitoring_canary` with a FAILED row, `eod_broker_reconcile` and `system_manager_eod` without any row. A damaged file also ends the daily trade review, in its own guard, with an error and without a row. Others go on, most of them with defaults (HB-S004, HB-S044). The security watcher (A17) raises CRITICAL while the file of the year is missing, and for the next year from 16 days before 31 December; the pre-flight run looks for the file too, and its phase A reports a damaged one, because it loads the whole configuration (HB-S045).

FACT: special sessions of the exchange are known to no part of the scheduler. On a full trading session at a weekend no market-day job starts; on one that falls on a listed holiday from Monday to Friday only the two market-day jobs without a guard do their work (DG-S058).

### 4.4 Overlap, order and repetition (Q5)

FACT: no line has a lock, a time limit or a retry, and cron starts a line whether or not the run before has ended (HB-S030). Of the 37 programs one has a lock of its own, `reconstruct_excursions.py`; a second run of it ends with 0 and without a heartbeat. The lock only asks whether a process with the stored number exists; after a kill, a number that another program has taken since keeps the job from working (INTERPRETATION, HB-S031, HB-S032).

FACT: the order of the jobs is expressed by their times only. Apart from the watchers, only one job looks at the marker of another, and it goes on whatever it finds (DG-S057, HB-S036).

INTERPRETATION (HB-S033, HB-S034): two runs of one job can meet when a five-minute job lasts longer than five minutes, or when a run by hand, by the pre-flight repair or by the start hook meets the scheduled one. Different jobs can meet from 15:40 to 16:22, where they start zero to six minutes apart and several write the same database. Whether that ever happened is UNKNOWN / NOT ESTABLISHED (HB-U02).

FACT: cron repeats nothing after a failure and makes up nothing that was missed while the machine was off. Other means do so for a few: the pre-flight repairs for the token refresh and the instrument refresh, the start hook for pre-flight phases A and B, and the watchdog's own timer for the watchdog (HB-S037, HB-S038, DG-S061, DG-S062).

FACT: the crontab says that its times are India time and sets no zone; they hold on a machine that is set to India time (HB-S039).

### 4.5 The routes of a run (Q5)

FACT: what each route leaves (HB section 3):

| Route | Marker, where the line has one | Heartbeat |
|---|---|---|
| normal end | exit code and time | one row, by most programs |
| skipped by the common guard | 0 and time | SKIPPED |
| not started | the old marker stays | none |
| prefix fails | the code of the prefix | none |
| fails | its code | FAILED by the ten timer jobs; the others differ (HB-S060) |
| killed from outside | the code, if the shell still lives | none; of the officer's evening run its STARTED row |
| delayed | the time shows it; only the control tower's freshness check compares a time with a plan of its own, for two jobs: the marker's time for the daily candles, the start time in the job's own table for the excursions (OF-S061) | the time shows it; no reader compares it |
| overlapping | the later one stays | two rows; of `reconstruct_excursions` one, because its second run ends without work |
| restarted | by cron not before the next declared time; by a repair, the start hook or by hand none, so the marker of the failed run stays | a further row; the officer, the control tower and the dashboard's job list take the latest, the system manager looks at all (OF-S062) |
| by hand or by another process | none | as the scheduled run |

## 5. What a run leaves behind (Q6)

### 5.1 Heartbeats

FACT: a heartbeat is one row in the main database, written at the end of a run, with name, time, status, duration and a message. It has no field for the start, the exit code, the planned time, the day that was worked on or the route (HB-S012). No program of the baseline deletes these rows (HB-S026). When the database is missing, locked or refuses to open, the helper returns "False" and nobody reads it; to the readers the job then looks as if it had not run, the control tower apart for a job that also writes a marker (HB-S013, HB-S015).

FACT, statuses in use: SUCCESS, PARTIAL, FAILED, SKIPPED and STARTED; the last one is written by the officer's evening run only (HB-S017). Beside it four jobs can store a functional status in the message, for example "ran, but the path is down": the screened-stocks file and the canary at every completed run, the shadow recorder only when nothing is new, the daily trade review only on a skipped day. The trading process stores one in rows of its own under the name `pb01_capture`, when the evening alert of one scanner could not be taken or brought nothing (HB-S018).

FACT, what a row can hide (HB-S019 to HB-S025):

- SUCCESS after a check that found something: `eod_verify`, `eod_broker_reconcile`, the drift check and the restore drill, when they reach their end. A drill that finds the copy unusable is a SUCCESS row; a drill without a backup, or one that breaks off, leaves no row.
- SUCCESS of an AI job whose result was a divergence, nothing to review or too little data, or whose AI gave no answer, so that a fixed text took its place: the integrity check, the trade coach, the weekly review and the premarket brief.
- SUCCESS without the work: the ban list when the fetch failed or the list was of another day; the daily candles and the position reconciliation outside the broker's hours; the checkpoint when the database was busy.
- The same kind of result stored in two ways: a mismatch found by `reconcile_positions` is FAILED, an issue found by `eod_verify` is SUCCESS. Its exit code 2, meant "so cron/monitoring catches it", is stored nowhere.
- FAILED for a run that never worked: `--help` or a mistyped option of eight of the ten timer jobs.
- A dry run that writes the normal row of its job, in 14 programs.
- A run for another date, which writes a row of today; only the free text of some jobs names the day.
- A run on a copy of the database that leaves its row in the working folder's database.
- No row at all: `gemini_log_review` on an ordinary day without a warning in the log, and several programs after an error in their work, for example `eod_verify`, `eod_broker_reconcile` and `system_manager_eod`. To the readers this looks like a job that did not run.
- Rows under names that no registry job has: four names.

### 5.2 Markers

FACT: 22 of the 46 lines write a marker; it holds the exit code and the time of the last run and no history (DG-S022, HB-S035, HB-S040). Seven jobs have both signs; an eighth, `evidence_backup`, is declared as if it had both, but writes the marker only. For all eight the readers of A16 use the heartbeat and not the marker (HB-S042). `liveness_probe` has neither, so apart from its log and its alarms nothing shows whether it ran (HB-S041).

### 5.3 Scheduled, started, completed, successful

FACT (HB-S050): the four are different questions, and the signs answer them unevenly.

| Question | Answered by | Not answered |
|---|---|---|
| was it scheduled | registry and crontab of the repository | what was installed |
| was it started | the STARTED row of the officer's evening run. Beside the signs of A16, one job holds a lock file while it runs, and two store their start time afterwards in tables of their own (HB-S050) | all other jobs; a run that breaks off |
| did it end | a marker or a heartbeat of the day | why there is none |
| with which exit code | 22 markers; the FAILED row of ten further jobs, for two of them only after an exception | the other 14 lines |
| was the result good | the functional status of four jobs, two of them only in one case; otherwise the job's own report or message | judged by no reader of A16; the dashboard shows it inside the text of the row, the officer's evening report only in the reason of a FAILED job (OF-S063) |

### 5.4 How the readers read the signs

FACT: seven programs read heartbeats or markers of the jobs, three of A16 (officer, drift check, watchdog) and, of other topics, the control tower, the system manager, the dashboard and one job (OF-S060 to OF-S067). For one and the same outcome of a monitored job that is judged by heartbeat (OF, section 8):

| Outcome | Officer 18:50 | Drift check 18:00 | Control tower 17:05 | System manager 18:45 | Dashboard's job list |
|---|---|---|---|---|---|
| no sign | MISSED, CRITICAL | missing, WARNING | missing, HIGH or MEDIUM | not noticed | PENDING |
| FAILED | FAILED, CRITICAL | present | HIGH | listed, warning | FAILED |
| PARTIAL | COMPLETED | present | present | "ran" | PARTIAL |
| SUCCESS with functional FAILED | COMPLETED | present | present | "ran" | SUCCESS |
| SKIPPED | SKIPPED | present | present | "ran" | SKIPPED |
| STARTED only | COMPLETED | present | present | "ran" | STARTED |
| only a sign of an earlier day | as no sign | present, if the row is less than 24 hours old | as no sign | not noticed | PENDING |
| no row, but a marker of today | as no sign | as no sign | present | not noticed | PENDING |

FACT, four monitored jobs are judged by their marker: the three pre-flight phases and the S&R backfill. On a trading day (OF-S070, OF-S071):

| Outcome | Officer | Drift check | Control tower | System manager | Dashboard's job list |
|---|---|---|---|---|---|
| marker of today with 0 | COMPLETED | present | present | not counted | PENDING |
| marker of today with another code | FAILED, CRITICAL | present | present | not counted | PENDING |
| none, or an old one | "No signal", severity unchanged | missing, WARNING | missing, MEDIUM | not noticed | PENDING |
| one of today that cannot be read | "No signal", severity unchanged | missing, WARNING | present | not noticed | PENDING |

FACT, two further differences: the system manager lists a FAILED row of the day also when a later run of the same job succeeded, while the officer, the control tower and the dashboard's job list take the later one; and, apart from the signs, it warns when the products of three registry jobs are missing, small or old: the files of the disabled daily report and of the daily trade review, and the day's copy of the main database (OF-S062).

FACT: this answers the question that A03 H-08 left to A16, how the readers treat each status: apart from FAILED and SKIPPED, the officer reads every word of a heartbeat as completed; the drift check and the watchdog look only for a row, whatever it says (OF-S011, OF-S030, OF-S041).

FACT, contradictory signs: when marker and heartbeat of one job disagree, no reader notices, because each reads one of them (HB-S042); the control tower accepts either and does not read the code in the marker (OF-S060). A missing marker of one of the four marker-judged jobs does not make the officer's report CRITICAL, and the dashboard's job list, which no page shows, gives these four as PENDING on every trading day, whatever they did (OF-S063, OF-S070, OF-S071).

## 6. The programs that watch the jobs (Q7)

FACT, the three programs in brief (OF, sections 1 to 6):

| Program | Reads | Writes | Tells whom | When it fails itself |
|---|---|---|---|---|
| cron officer, with its renderer | registry; calendar; latest heartbeats since midnight; markers; the state file of the security watcher (A17); mode of the newest trade; accounts file, for the account tag; in the morning the pre-flight result and the strategy settings; in the evening also the live crontab, the last list of job names, and the Telegram service (a test without a message) | heartbeat (evening: STARTED, then SUCCESS); alert file; the day's list of job names; a test file in the alert folder, deleted again | operator, by e-mail and Telegram | a log line, or an uncaught error; no message, no FAILED row; in the evening STARTED can stay as the last sign (OF-S002, OF-S004, OF-S027) |
| drift check | registry; calendar; heartbeats of 24 hours; markers of today; live crontab; accounts file | SUCCESS heartbeat after every completed check, whatever it found | operator, by Telegram, only when it finds something | a log line or an uncaught error; no message, no heartbeat; its exit code is stored nowhere (OF-S033, HB-S060) |
| watchdog | today's heartbeats of the officer's evening run and of the drift check; accounts file | an alert file when one is missing; no sign of its own run | operator, by e-mail, through the alert file | a log line or an uncaught error; no alert (OF-S044) |

### 6.1 The cron officer

FACT: the officer has a briefing at 09:20 every day, which on a non-trading day sends nothing and writes a SUCCESS row, and an evening report at 18:50 Monday to Friday, which also runs in full on a weekday holiday (OF-S001 to OF-S004). A third mode, the comparison of changes, has no schedule. It reports a difference whenever the live crontab equals the committed one, because it counts the disabled `daily_report` as missing; it then sends a WARNING by Telegram; when the crontab cannot be read, that message lists every script as missing (OF-S025). Options for a dry run and for a simulated date exist; the second sends a report and writes a row like a normal run (OF-S006).

FACT, how it judges one job (OF-S007, OF-S011): by heartbeat, FAILED and SKIPPED as they are, any other word as COMPLETED, none as PENDING up to two full minutes after the due time, a setting of the registry's officer block, and as MISSED from the third; by marker, code 0 of today as COMPLETED, another code of today as FAILED, and a missing, old or unreadable marker as PENDING before the due time and then as "no signal".

FACT, how it judges the day (OF-S014): any FAILED or MISSED job makes the report CRITICAL, whatever the registry's flag `critical` says; "no signal" does not count. Three other things also make it CRITICAL: a state file of the security watcher (A17) that is missing or older than five minutes; in the evening a roster check that finds a missing or unreadable line in the live crontab, or a failed test of the alert path (OF-S020); and in the morning a pre-flight result that is missing, unreadable or of another day. A pre-flight run that reported a critical failure today does not raise the severity; it shows only at the head of the briefing. A missing marker of the nightly database copies, which are critical jobs, shows only in the job table of the evening e-mail and does not raise the severity; a copy that ended with another code than 0 is FAILED and does (HB-S061).

FACT, which days it covers: from midnight to the time of the report, on trading days and, in the evening, on weekday holidays. Runs of Saturday and Sunday are in no report (OF-S018); neither is a run that ends after 18:50 (OF-S019).

FACT, five entries of a report cannot show what happened, whatever ran: `evidence_backup` is MISSED without a sign to look for (HB-S062); the disabled `daily_report` appears as a job, "No signal" in the evening (OF-S012); for `db_retention_vacuum` the officer looks for a marker file that no line writes (OF-S016); `liveness_probe` has no sign (OF-S016, HB-S041); and `check_cron_drift` is always "Untracked" in the job table, its row being asked for only in the evening's roster check (OF-S034).

FACT, the evening's roster check compares the live crontab with the registry, tests the alert path and looks for its own row and for the drift check's. A part that fails itself prints "UNKNOWN" without raising the severity; a failed test of the alert path is CRITICAL. One of its lines, on "deliverable contracts", is mostly fixed text (OF-S020, OF-S021). The report also names lines of the live crontab that the registry does not know, and job names that were added or removed since the last list; a changed time or command is not in that list (OF-S022, OF-S023).

FACT, delivery: the evening report goes by e-mail, through an alert file, and by Telegram; the briefing by Telegram, and by e-mail when it is CRITICAL. While the registry's Telegram pause runs, both go by e-mail only. When more than three alert files wait at once, the alert watcher (A14) sends one digest with a line for each, so a report can arrive without its content (OF-S026). A failed delivery, also of both routes, is a log line, and the officer's SUCCESS row follows; an error while the report is rendered is not caught (OF-S027). The officer first calls the Telegram sender with a formatting option that the sender does not have, so the text always leaves by the second call, without it (OF-S008).

FACT, what the reader of the reports sees (OF-S028, OF-S029): the evening report names every FAILED and MISSED job. When the roster check or the security watcher is the cause of a CRITICAL evening report, only the e-mail says so; the Telegram message shows the word without a reason. The briefing neither names nor counts FAILED and MISSED jobs, in any form; they are only the gap between its total and its three counts, and at the baseline that gap is at least four on every trading day, because jobs without a signal and the untracked one are in it too. A CRITICAL briefing shows a reason only when the pre-flight run has not reported; the word itself stands in the head line of the Telegram message, not in the e-mail.

### 6.2 The drift check

FACT, first part: monitored jobs that are due by 18:00 must have a sign: a heartbeat of any status within 24 hours or, for the four marker-judged jobs, a marker of today with any code (OF-S030). Three monitored jobs start after 18:00 and are never in the set of the scheduled run, the officer's evening run among them (OF-S035).

FACT, second part: it compares the lines of the live crontab with the lines made from the registry, as sets; the committed crontab is not read (OF-S031). It sees a missing, changed or unreadable line and a line of an unknown job. It does not see a second line of a known job at another time, a line of a disabled job, a line that stands twice, or a changed shell setting (OF-S031, DG-S024).

FACT: when the live crontab cannot be read, the second part is left out, and no line of the message says so. At the baseline the first part always finds the missing sign of `evidence_backup`, so a WARNING goes out that is silent about the crontab; if the first part found nothing, the job's log would even say "Cron integrity OK" (OF-S032, OF-S036).

FACT: it reports by Telegram only, and a WARNING that Telegram does not take is lost. When the database file is missing or the registry does not load, it writes a log line and ends with 1; a database that does not open ends it with an uncaught error. In each case it sends nothing and leaves no heartbeat (OF-S033). After every completed check it writes a SUCCESS row, whatever it found, although the registry's text says that it has no sign of its own (OF-S034).

### 6.3 The watchdog

FACT: a systemd timer starts it at 19:30 every day, by intent outside cron (OF-S040). On weekdays it asks for a heartbeat of any status today from the officer's evening run and from the drift check, and writes a CRITICAL alert file when one is missing (OF-S041 to OF-S043). So an officer that breaks down after its first row counts as having run.

FACT: when the database file is missing it writes a log line and no alert; a database that refuses to open ends it with an error (OF-S044, OF-S052). After a stop of the machine the timer starts it later. Before midnight it still judges the right day; after midnight it asks for signs of the new day, which on a weekday before 18:50 is a false alarm, and the day of the stop is never judged (INTERPRETATION, OF-S046).

FACT: the watchdog leaves no sign of its own run except its log. The dashboard (A15) shows the state of its timer on two pages; no program reads the result of a run, notices a missing alert or sends a message about it (OF-S045). No test covers it (OF-S047).

### 6.4 Who watches whom

FACT: the table of OF section 7 gives each pair. In short, on a trading day:

- A monitored job without a sign is noticed by three readers, each up to its own time; the four that are judged by a marker appear in the officer's report only as "No signal".
- A sign with a bad result is noticed by the officer when it is a FAILED row or a marker code, and by the control tower and the system manager when it is a FAILED row; any other bad result by none of these readers.
- The briefing's missing row is noticed by the evening report, the drift check and the control tower. That a briefing did not arrive is noticed by nobody.
- Weekend runs are in no report of A16. A run of the watchdog that failed is noticed by nobody.
- If cron itself does not run, the watchdog's timer, if it is installed, and other topics' services are left. Pre-flight phase A would start cron again, but only when the start hook or a person starts it (OF-S050, OF-S051, DG-S065).

INTERPRETATION (from OF-S052, OF-S040): the three watchers share the database, the interpreter and the project folder with the jobs they watch. A deployment that brings a new schema silences all three until the trading process is next started outside market hours; the alert files that this leaves speak of the schema and not of missing reports. HISTORICAL: a legacy record names the officer's evening report of 27-Jul-2026, the system manager and two retention jobs as stopped this way; it names neither the drift check, whose declared time lies before that deployment, nor the watchdog (OF-S052, SI-S050 (f)).

## 7. The schedule-to-script map (Q8)

FACT: DG-S050 gives, for each of the 47 declarations, the line in the registry and in the crontab, the cron fields, the command with its arguments, the log, the marker and the topic that owns the work; HB-S060 gives the flags, the guard, the sign and the exit code. By owning topic:

| Owner of the work | Jobs | Numbers in the job tables |
|---|---|---|
| A03 | log clean-up, two database copies, evidence copy, backup retention, output retention, database retention (two), restore drill, checkpoint | 1 to 5, 7 to 10, 28 |
| A04 | deletion of the token file, token refresh | 11, 12 |
| A05 | ban list, instruments, daily candles | 15, 17, 21 |
| A07 | strategy metrics, strategy registry | 33, 36 |
| A08 | S&R backfill | 26 |
| A12 | position reconciliation, end-of-day clean-up, end-of-day check, broker reconciliation | 22, 24, 25, 27 |
| A14 | deletion of delivered alert files | 6 |
| A15 | canary, five AI jobs, excursions, reports, journal, metrics (two), control tower, system manager, disk monitor, liveness probe | 13, 16, 23, 29 to 32, 34, 35, 37 to 39, 41, 43, 45 to 47 |
| A16 | officer (two), drift check | 20, 40, 44 |
| A18 | shadow recorder | 42 |
| A20 | pre-flight phases A, B, C | 14, 18, 19 |

FACT, the five A16 scripts (DG-S071): `cron_officer.py` runs as two jobs and has one mode without a schedule; `check_cron_drift.py` runs as one job; `cron_watchdog.py` runs from a systemd timer; `cron_report_render.py` is the officer's library, and the pre-flight report uses two of its functions; `generate_crontab.py` is run by the hooks or by hand, and the drift check and the officer use its functions.

FACT, mappings that are not one to one:

| Kind | Case | Statements |
|---|---|---|
| declared, no line | `daily_report`, disabled since 29-Aug-2026 by its comment; the system manager still expects its file | DG-S006, DG-S007, DG-S074 |
| line without a declaration; declaration with a missing target | none | DG-S030, DG-S075 |
| several jobs, one program | pre-flight (three), officer, metrics script, database retention (two each) | DG-S051 |
| two jobs, one marker and one log | `db_retention`, `db_retention_vacuum` | HB-S035, DG-S050 |
| job name and heartbeat name differ | `capture_metrics`, `metrics_summary`, in the SUCCESS row; the SKIPPED row of a holiday carries the job name | HB-S022 |
| a program without a schedule that still writes a heartbeat | `premarket_healthcheck.py`, predecessor of pre-flight phase A; `size_logger.py` of the control tower | DG-S073 |
| a text in the code names a schedule that does not exist | `reconcile_pnl.py` (16:15); a pre-market job for `daily_symbol_stats` whose script does not exist; control tower runs at 17:00 and on Sunday; `size_logger.py` (17:05); the 16:05 daily report; `premarket_healthcheck.py` (08:30) | DG-S076 |
| texts name lines that are gone (HISTORICAL) | four daily lines of a private command-line tool; the generator still holds code for them | DG-S028, SI-S042 (q) |
| no schedule, unit or start import | 47 of the 88 files under `scripts/` | DG-S070 |

## 8. Cross-topic consistency (Q9)

### 8.1 Boundary map

The full list of files, fragments and reasons is SI section 2; no completed topic is reopened.

| Interface | Owner | A16's side | Statements |
|---|---|---|---|
| calendar, special sessions, start of the trading process, instance lock, account tag | A01 | the common guard asks the calendar; the start hook runs a missed pre-flight phase; no scheduled job takes the instance lock, one uses its test of a process number; the texts of all three A16 programs carry the account tag | HB-S003, HB-S009, HB-S032, DG-S058, DG-S062, OF-S010 |
| settings read by the officer; loading of the configuration | A02 | two trade switches, the sizing switch and the alert folder; without the calendar of the year five jobs end before their work | OF-S053 to OF-S055, HB-S044 |
| heartbeat table, opening of the database, backups and retention | A03 | the helper opens the full store; the declared times of ten jobs, eight of them with a marker (the restore drill and the checkpoint have none); no program deletes heartbeat rows | HB-S012 to HB-S015, HB-S026, HB-S035, HB-S040 |
| token refresh and deletion | A04 | two declarations; the refresh is also started by the pre-flight run | DG-S061, HB-S011 |
| instruments, candles, ban list | A05 | three declarations; what SUCCESS means for them | HB-S018, HB-S019 |
| `pb01_capture` heartbeat | A06, A18 | a name that no reader of A16 expects | HB-S022 |
| strategy metrics, registry and status table | A07 | two declarations; the officer's briefing shows the table | OF-S053 |
| S&R backfill | A08 | one declaration; guarded entry; judged by its marker | DG-S050 (row 26), HB-S008, OF-S070 |
| end-of-day jobs | A12 | four declarations; order by time only; exit codes that no reader receives | DG-S057, HB-S020 |
| kill switch, as the evening script (A15, job 43) sets it | A13 | the declaration of job 43, without a calendar check | HB-S005 |
| per-job message, alert files, Telegram | A14 | ten timer jobs ask for a message; officer, drift check and watchdog hand over theirs; one declaration, job 6, deletes the delivered alert files | HB-S063, OF-S008, OF-S026, OF-S033, OF-S043 |
| control tower, system manager, dashboard, excursions; reports, canary, AI jobs and others | A15 | 17 declarations. The first three read the signs by their own rules, the control tower and the dashboard also the registry; the excursions job reads one marker; the others read none, and all of them but the liveness probe leave a sign of their own | DG-S050, OF-S060 to OF-S071, HB-S036 |
| hooks, units, machine, time zone, log rotation, security watcher | A17 | which text is compared and installed; the officer judges the security watcher by the age of its state file, and the security watcher looks for the calendar file | DG-S004, DG-S040 to DG-S047, HB-S039, HB-S045, OF-S014 |
| shadow recorder | A18 | one declaration | DG-S050 (row 42) |
| tests | A19 | names only | SI-S020 to SI-S023 |
| pre-flight run | A20 | three declarations, judged by marker; the repairs and the start hook as further routes; the briefing shows its result and is CRITICAL without one; it checks the service `cron`, and it uses the officer's Telegram function and two functions of the renderer | DG-S061, DG-S062, DG-S065, OF-S010, OF-S014, OF-S029, OF-S064 |

### 8.2 Where a declaration or its reading does not fit a receiving topic's record

FACT: found by comparing A16's side with the records of A01 to A13; the ledger (HT) holds the full comparison, entry by entry. Each keeps its owner, ID and status; nothing is judged here.

| Subject | The receiving topic's record | A16's side |
|---|---|---|
| `evidence_backup` | A03 J-03, A03-50: the program signals by its exit code | declared as monitored by heartbeat; the program writes the marker only (HB-S062) |
| restore drill | A03 J-11, A03-49: a failed drill ends with 1 | no marker; SUCCESS row when the drill ran to its end, whatever it found; no row, and so missing for the readers, without a backup or when it breaks off (HB-S019, HB-S021, HB-S040) |
| database copies | A03 J-22: whether a failed copy is signalled is not established | a copy that ends with another code than 0 is FAILED and makes both reports of a trading day CRITICAL, by name in the evening; a copy that did not run is only "No signal"; no message of its own (HB-S061, HB-S063). Which code a failed copy gives stays UNKNOWN, as A03 says |
| token refresh | A04 TT-07: the refresh itself signals a failure | a missing or FAILED row makes the 09:20 briefing CRITICAL, without the job's name (OF-S014, OF-S028) |
| deletion of the token file | A04 TT-27: trading days by the design | every day (HB-S011) |
| ban list, daily candles | A05 FB-03, DC-02: a functional status was recommended | not set by the jobs, not read by the officer (HB-S018, OF-S013) |
| completion of the candle fetch | A05 XC-05, A05-53: several signals | the officer and the drift check read the heartbeat, the control tower the heartbeat or a marker, the freshness check the rows and the marker's time, and the excursions job the marker (OF-S060, OF-S061, HB-S036) |
| `pb01_capture` | A06 WD-15, A06-36 | outside the registry (HB-S022) |
| guard of the S&R backfill and of the checkpoint | A08 VO-08, A03 Z-17: a run by hand was described as unguarded | the entry for hand runs is the guarded one, in every program with the common guard; only the control tower has an option to pass it (HB-S008) |
| S&R results of trades still open at 15:58 | A08 VO-07, A03 U-25, A08-20: a later run is meant to pick them up | the declared line passes no date, and no later scheduled run goes back (DG-S054) |
| times in the programs' own texts | A04 TT-01 (token refresh 08:00), A03 Z-16 (a line for a machine on UTC), A07 SL-19 (after the daily report, which is disabled), A05 IR-12 (rhythm of the instrument refresh) | the registry declares other times (SI-S042 (i), (n)) |
| comments of the registry about other topics | A02 T-19 and A07 SL-47 (the file that the strategy registry job writes); A04 RL-07 (a request rate that no limit has) | the comments stand in the declaration file (SI-S042 (o)) |
| `eod_verify` | A12 EJ-15: exit code 2 "so cron/monitoring catches it" | the line stores no exit code (HB-S020) |
| end-of-day checks | A12 EJ-09: flagged `critical` | no per-job message, because they are not timer jobs (HB-S063) |
| `reconcile_pnl.py` | A12 EJ-01: 16:15 by its text | not declared (SI-S042 (n)) |
| special sessions | A01 C35, A01-18: by Rama's agreed input no Muhurat session is ever traded, on whatever day; a full-length special session on a weekend or holiday is not excluded | not known to the scheduler; on such a full day at a weekend no market-day job starts, and on a listed holiday those with a guard do not work (DG-S058) |

FACT: two earlier records name a function of the officer that only tests call as the place where a row is counted (A03 J-11 and A12 EJ-15, `build_eod_summary`). The live report uses another function; for a SUCCESS row both give the same result, completed, so that part of the records stands. The check of the functional status, which A03 J-11 also names, is made only by the function that tests call; the live report never makes it (OF-S013, HT-S034).

## 9. Inherited items and Open Issues Register entries (summary)

FACT: the ledger is the HT file. The groups overlap and are counted one by one; no total is given (D-67, A2). Each item keeps its owner, ID, classification, status and treatment.

- Owner rows of the approved records: 96 entries, 80 with a row in the Audit Findings Register (HT-S001).
- Open Issues Register: 19 entries name A16 in the Owner field; the ledger gives each with its recorded status, part by part (HT-S002, HT section 3). They are entries that involve A16, not 19 open issues. Rama has answered the history question of each; none is asked again. Eight further entries on a subject of this topic are listed as context (HT section 3.1).
- AUDIT records whose Owner text names A16 without a hand-off row: 28 (HT-S003).
- MATCH records whose table row names A16 as owner or part owner: 22, listed so that the AUDIT reads them first (HT-S004).
- Hand-off rows whose first cell holds more than a topic number: twelve; the records they cite are entries of the first group, one apart, A08 FC-15, from which the row takes only a point of A17's, the installed versions (HT-S006).
- Points that the AUDITs hand over without a record of their own: 15 rows (HT section 6). One of them is an OPEN QUESTION that Rama chose on 25-Nov-2026 to carry forward: which topic applies the KNOWN DEFECT test of the strategy table's claim that it "never lies" (A07 IC-009). It goes to the AUDIT and, if the AUDIT cannot settle it, to Rama.
- Rama's additional input of A03-45, an end-of-day operational execution report for the new system, is an agreed Phase 2 input and is not raised again (HT-S021).
- A03's note that A16 decides about the use of the officer's report of 01-Oct-2026: OPEN FOR RAMA (HT-S032).

## 10. Intent sources (summary; no comparison)

FACT, sources found, among them (SI-S040): the registry's own comments; the configuration guide's section on the registry; the system map and `PATHS.md`; the cut-over runbook of 01-Jul-2026; the runbooks for operation, deployment and disaster recovery; the monitoring checklist and the hardening notes of July 2026; the holiday-guard investigation of 16 and 17-Jul-2026; the approved report layouts of 20-Jun-2026; the crash-test documents; the rule on schema changes of 14-Jul-2026 and its accepted consequences; a design note of 06-Aug-2026 on exit codes and status fields, by its own text awaiting a ruling; and the texts in the nine files. No locked decision and no numbered decision file decides about the scheduler (SI-S041).

FACT, sources that differ from each other or from the baseline: 21 subjects, (a) to (u) of SI-S042, without a ranking.

FACT: the existing legacy technical records in algocore_system (Document 08, section 9) are a secondary reading of another copy and of a testing machine; no statement of A16 about the baseline rests on them. The corrections to them that were found are recorded, as Document 08 asks (SI-S051).

The AUDIT compiles the intent-source evidence file and makes every comparison.

## 11. UNKNOWN / NOT ESTABLISHED (consolidated)

- DG-U01: which crontab, hooks and watchdog units were installed on the machine at the baseline.
- HB-U01: whether, when and with what result any job ran.
- HB-U02: how long the jobs run and whether two runs ever overlapped.
- SI-U01: what the operator received of the messages and reports.
- The time zone of the machine is A01-20's and stays there (HB-S039).

## 12. Points for the AUDIT and for Rama (consolidated; no classification)

For the AUDIT, to be compared with the intent sources: DG-P01 to DG-P11 (DG section 9), HB-P01 to HB-P14 (HB section 7), OF-P01 to OF-P13 (OF section 9), HT-P01 to HT-P03 (HT section 8).

**What evidence can settle.** What the code does can be settled from the baseline. What the texts intended, and whether the code follows them, the AUDIT settles from the sources of section 10. What happened on live days cannot be settled from the baseline.

**What may need Rama's decision.** The subjects below are examples, the ones known so far for which the texts differ, no text was found, or an earlier answer is OPEN. They are listed so that the AUDIT looks for evidence first; nothing is asked now and no answer is suggested. A subject that an existing register entry already holds stays there and is not asked again.

| Subject | Points | Existing entry |
|---|---|---|
| one completion sign for each job, and what SUCCESS may mean | HB-P05, HB-P06, HB-P07, OF-P01 | A03-50, A05-50, A05-51, A05-53, A03-49 |
| what an end-of-day execution report must show | OF-P02, OF-P03, OF-P06 | A03-45 |
| a disabled job that still counts as due, and whose file is still expected | DG-P03, DG-P11, OF-P02 | none; texts that differ: SI-S042 (e), (u) |
| what the flag `critical` means | HB-P12, DG-P09, OF-P03 | none; texts that differ: SI-S042 (d) |
| statuses and their readers; the four jobs judged by marker | OF-P11 | A03-17 |
| a run by hand on a non-trading day | HB-P02 | A03-45, A08-02 |
| the sign of a run on a copy of the database | HB-S024 | A03-10 |
| whether the row `pb01_capture` was meant to be watched | HB-P10 | A06-36 |
| the two market-day jobs that run on holidays | HB-P01 | none |
| a calendar for the next year, and what happens without one: the guards let the jobs run, five jobs cannot work | HB-P03 (HB-S044, HB-S045) | A01-09, A02-16 |
| the deletion of the broker token file on non-trading days | HB-S011; texts that differ: SI-S042 (j); A04 TT-27 | none |
| overlap, time limits and repetition | HB-P08 | none |
| a sign for `liveness_probe` and an exit code for the 14 lines that store none | HB-P09 | none |
| what a refused installation should do; the pre-receive guard | DG-P05, DG-P06 | none; texts that differ: SI-S042 (a), (k) |
| validation of the registry before it is used, also of a registry without jobs | DG-P01, DG-P02, DG-P10 | none |
| what the drift check was meant to see | OF-P08; texts that differ: SI-S042 (m), (p) | none |
| weekend runs without a reader | OF-P05 | none |
| the watchers' own failure, a missing delivery, and who watches the watchdog | OF-P07, OF-P09, OF-P10 | none |
| the watchers while a new schema waits | HB-S015, OF-S052 | related: A03-04, A03-11; A03 N-38 (MATCH) |
| retention of the heartbeat rows and of the officer's job lists | HB-S026, OF-S023; HT rows G-29 and XA-05 | A03-46, A06-36 |
| how trades still open at 15:58 were meant to get their S&R result; whether the scanner check script was meant to have a schedule | HT section 3.1 | A08-20, A06-43 |
| which topic applies the KNOWN DEFECT test of the strategy table's claims | HT-P03 | none; A07 IC-009, carried forward by Rama's decision of 25-Nov-2026 |
| the use of the report of 01-Oct-2026 as evidence | HT-S032 | none; the A03 record, section 22 |

OPEN FOR RAMA at this stage: the last row only, the use of the report of 01-Oct-2026. It does not hold up the AUDIT; it goes into A16's issue sheet.

## 13. Evidence index

| File (in `evidence/`) | Content | Statement IDs |
|---|---|---|
| `A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md` | registry, loaders, generator, committed crontab, installation, the job table, other routes, unscheduled scripts | DG-S001 to DG-S076; DG-U01; DG-P01 to DG-P11 |
| `A16_GUARDS_OVERLAP_HEARTBEATS_AND_MARKERS_2026-12-23.md` | guards, heartbeats, overlap and repetition, markers, the per-job table of signs and exit codes | HB-S001 to HB-S063; HB-U01, HB-U02; HB-P01 to HB-P14 |
| `A16_OFFICER_DRIFT_CHECK_WATCHDOG_AND_READERS_2026-12-23.md` | officer, renderer, drift check, watchdog, the other readers | OF-S001 to OF-S071; OF-P01 to OF-P13 |
| `A16_SOURCE_FILE_INVENTORY_2026-12-23.md` | the nine files (count step C1); 87 interface files with owner, fragment and reason (C2); tests (C3); files not opened; intent-source pointers | SI-S001 to SI-S051; SI-U01 |
| `A16_PRIOR_TOPIC_HANDOFFS_2026-12-23.md` | the inherited-items ledger (count steps C4 to C7) | HT-S001 to HT-S034; HT-P01 to HT-P03 |
