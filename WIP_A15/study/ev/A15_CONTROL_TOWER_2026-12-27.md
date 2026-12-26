# A15 evidence: the Control Tower

**Status:** DRAFT — evidence for the A15 STUDY. Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A15.
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A15 opening commit was verified (D-76).
**Purpose and scope:** The 14 files of `ops/` (question group C of the A15 opening direction): which signals the Control Tower collects, how it turns them into findings, a score and a band, which limits and time rules it uses, what it does with a source that is old, empty or failed, what it stores and whom it tells. The dashboard, which shows a part of its records, is in the dashboard file (DB). Nothing is judged here; the AUDIT compares it with the intended behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); the other A15 evidence files; the Decision Register, D-07, D-12, D-21 and D-76; the Master System Investigation Index, entry A15.

## 0. Conventions

- Labels, statement prefixes, placeholders and the rules of the tools underneath are those of `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), sections 0 and 8. All lines are at `970aabf3`.
- Short names, all in `ops/control_tower/`: TWN `runner.py` (137 lines); TWA `aggregator.py` (323); TWF `freshness.py` (119); TWR `reporter.py` (165); TWD `db.py` (146); TWZ `size_logger.py` (130); TWK `disk.py` (57); TWV `severity.py` (59); TWH `health.py` (41); TWT `status.py` (51); TWM `model.py` (28); TWC `cli.py` (64); TWI `__init__.py` (8); and OPS `ops/__init__.py` (7). All 14 files were read in full (1,335 lines).
- "The tower" is the Control Tower. "Finding" is a row of `control_tower_findings`; "band" is the word that the score is turned into. "End mark" is a file `data_store/cron_marks/<name>.done` that the CRON line writes when a job ends (A16). "Heartbeat" is a row of `cron_heartbeat` (A16).

## 1. The Control Tower at a glance (question group C, 10 and 11)

| Signal | Source that is read | Rule | Result | Kind of evidence |
|---|---|---|---|---|
| Security | `data_store/security/last_run.json`, written by the security monitor (A17) | older than 15 minutes; its field `clean` | MEDIUM when old; the mapped severity when not clean; LOW when the file is absent or unreadable | last known state with a time |
| Scheduled jobs | `cron_heartbeat` of today; end marks of today; the expected jobs from REG | a FAILED heartbeat; neither heartbeat nor end mark | HIGH; HIGH or MEDIUM | event records; for the end mark only the time of the file |
| Settings | the settings files, loaded and checked during the run | loading fails; BLOCK or WARN of the checker (A02) | CRITICAL; CRITICAL or HIGH | calculated in the run |
| Excursions | newest row of `excursion_reconstruction_runs` | status FAILED | HIGH | last known state, whatever its date |
| Six stages of the day | `candles`, `signals`, `orders`, `order_execution_log`, `excursion_reconstruction_runs`, `eod_squareoff_log` | a row of today; a deadline for three of them | HIGH when missing, MEDIUM when late | event records of today |
| Disk, copies, logs | the file system | 85 % and 95 % used; growth of 500 MB (copies) and 300 MB (logs) | HIGH, CRITICAL; MEDIUM | measured in the run |

## 2. Start, order and trace of a run

- CT-S001 FACT: OPS is a package marker with a docstring only ("No runtime behaviour depends on this file"). TWI's docstring calls the tower an "AGGREGATOR" that reads the monitors that already exist and adds checks of fresh data and of the disk. HISTORICAL: it says that only the foundation is shipped and that aggregator, freshness and report belong to later phases; the snapshot holds them. TWA's docstring says that report, messages, score, status and acknowledgement are left to a later phase (L8-9); the same file does the first four (L263-288).
- CT-S036 FACT, the schedule: CRON L93-94 runs TWN at 17:05 Monday to Friday with the project's environment file loaded, adds the output to `logs/cron-control-tower.log` and then writes the end mark `control_tower` with the exit code and the time, whatever the exit code is. REG L424-438: not critical, trading days only, monitored, enabled. TWZ and TWA have no line and no entry of their own (text search), so TWZ's "Run (cron 17:05 Mon-Fri)" (L16) is HISTORICAL; TWN's docstring says that it replaces that job (L3-5). TWC is started by hand.
- CT-S033 FACT, the day (TWN L95-109): unless `--force` is given, a day that is not a trading day ends the run with a SKIPPED heartbeat and the exit code 0; the reason given is that missing market data would otherwise raise false findings. When the test of the day fails, the run goes on with a warning. For the test see CT-S039.
- CT-S032 FACT, the order (TWN L58-70, L111-133): first the sizes of today (TWZ), then the aggregation with the same time, the report folder `data_store/control_tower/`, Telegram switched on and the tower's own job name; then the heartbeat `control_tower`, SUCCESS or FAILED with the duration. An error inside the run gives FAILED and exit code 1. When the Telegram program cannot be made, the run goes on without a message.
- CT-S034 FACT: the size step is not guarded (TWN L64), so an error in it ends the run before the aggregation. INTERPRETATION: a file that disappears while the folder is being measured (CT-S013) can stop the findings, the band and the report of that day; the FAILED heartbeat then remains as the trace.
- CT-S044 FACT: the page is written after the records are saved and after the message is sent (TWA L274-288), and measuring the folders for it is not guarded (TWR L84-85). INTERPRETATION: an error while the page is written gives a FAILED heartbeat although findings, band and message of the run exist.
- CT-S023 FACT, TWA started by hand (L298-319): arguments for database, root, settings folder, report folder, `--telegram` and `--no-write`. The tower's own job is then not left out of the expected jobs, and the exit code is 0 whatever the checks did; with `--no-write` nothing is saved or sent.
- CT-S037 FACT, who watches the tower: the runner names the 18:00 drift check as the program that confirms its heartbeat (TWN L15-18). That job (CRON L138-139) is itself "monitored: false" (REG L683-698), "no self-signal by design". Its logic belongs to A16 and was not read.
- CT-S035 HISTORICAL: TWN's docstring speaks of a "read-only DB aggregation" (L20-21). FACT: the run writes the five `control_tower_*` tables (CT-S021). INTERPRETATION: "read-only" can only mean the trading tables.

## 3. The sources and their rules

- CT-S002 FACT, the two record types (TWM): a finding has category, severity, type and name of the thing, reason, place and advice; its identity is category + name + reason. A source has a status (ok, warn, critical, unavailable, not_run, failed) and its findings.
- CT-S016 FACT, security (TWA L54-90): the file is absent or unreadable → status "unavailable" and a LOW finding; its time is older than 15 minutes (L40) → a MEDIUM finding with the age in minutes; its field `clean` is false → a finding with the count and the highest severity of the monitor. The writer of the file is `scripts/security_monitor.py` (A17).
- CT-S045 FACT: a time that is missing or cannot be read gives no finding about age (L43-50, L73-74); a missing field `clean` counts as clean (L80); a severity word that the table does not know becomes INFO (TWV L27-28), and INFO alone gives the status ok (CT-S003). INTERPRETATION: a status file without a readable time can show "ok" however old it is.
- CT-S017 FACT, scheduled jobs (TWA L94-137): the expected jobs of the day up to the present time come from REG through `core/cron_registry.py` (A16); the tower's own job is left out, because its heartbeat is written after the aggregation (L108-113). A job counts as seen when it has a heartbeat of today (date part of the text) or an end mark whose file was changed today. A FAILED heartbeat gives HIGH; a job that was not seen gives HIGH when REG calls it critical, otherwise MEDIUM.
- CT-S046 FACT: of an end mark only the time of the file is read, not the exit code that stands in it (L94-100), although the CRON lines write it (CT-S036). A heartbeat SKIPPED or PARTIAL counts as seen (L122-135). INTERPRETATION: a job that ended with an error, but wrote its end mark and no FAILED heartbeat, is "seen" for the tower.
- CT-S039 FACT, the heartbeat helper (`utils/cron_heartbeat.py` L56-95, L176-209; A16): it writes the India time, so the date part is the India date; it returns False when the database file is missing and never raises an error; on a day that is not a trading day it writes SKIPPED; when the holiday calendar cannot be read, Monday to Friday count as trading days.
- CT-S047 FACT: the status of a job is the one of its newest heartbeat of the day: the query takes name, status and the highest time per job (L116-119), and SQLite gives the other columns from the row that holds the highest value (CL-S097). An earlier FAILED heartbeat of the same day is not seen after a later SUCCESS.
- CT-S018 FACT, settings (TWA L141-167): all settings are loaded with the normal loader (A02); an error there gives a CRITICAL finding with the error text. The strategy files are loaded too; when that fails, the checks that need them are left out without a trace (L153-160). Then the settings checker runs; its BLOCK and WARN results become findings (CRITICAL and HIGH), at most 240 characters of each message. The check looks at the files at the time of the run, not at the settings the running program holds.
- CT-S052 FACT: the settings checker is called without a list of known symbols (TWA L161), so its test of the slippage exceptions per symbol does not run here; the approved A02 record has this as V-07.
- CT-S019 FACT, excursions (TWA L171-186): the newest run record, whatever its date. No record → "not_run" and no finding; FAILED → a HIGH finding with the number of failed trades and the start time; every other status → "ok". The word "excursion" is missing in the comments that list the categories (TWM L13; `core/schema.sql` L1394).

### 3.1 The six stages of the day (TWF)

- CT-S024 FACT, the rule (TWF L17-19, L54-80): candles have the deadline 15:40, the excursion run 15:50, the day-end square-off 16:00 India time; more than 15 minutes later is OVERDUE (MEDIUM). Signals, orders and executions have no deadline; for them only 15:30 counts as the time after which nothing means MISSING (HIGH). Before that time a missing stage is NA and never a finding. The reason text names stage, status and time only, so it stays the same from day to day.
- CT-S025 FACT, what counts as present (TWF L82-117): candles = the newest date in `candles` is today, with the time taken from the end mark of the candle job; signals = `received_at` of today; orders = `placed_at` of today; executions = the fill time, or the time of writing, of today in `order_execution_log`; excursions = a run started today; day end = a row of today with the status COMPLETE in `eod_squareoff_log`.
- CT-S038 FACT, where the times come from: the deadlines of candles and excursions are the minutes in which their jobs start (CRON L81-82, L84-85). The word COMPLETE is the one that the writer uses (`core/state_store.py` L1338, L1397; A03, A11). How long these jobs take is UNKNOWN / NOT ESTABLISHED.
- CT-S026 INTERPRETATION: at the declared time of 17:05 all six cut-off times have passed, so NA cannot occur. A trading day without a signal, without an order or without a fill gives a HIGH finding for that stage, although a day without a signal can be a normal day.

### 3.2 Sizes and disk (TWZ, TWK)

- CT-S013 FACT, the measurements (TWZ L38-55): used share of the disk from the file system; size of `data_store/backups` and of `logs/` with all their subfolders; size of the main database file without its two helper files. They go into four columns of today's row in `control_tower_trends`; a second run of the day overwrites them. HISTORICAL claim in the docstring (L9-10): the disk value in `system_metrics` is broken ("live value -1.0 / daily 0.0"); compare SP-S133.
- CT-S015 FACT, TWZ started alone (L91-126): any error → an error line, a FAILED heartbeat under the name `control_tower_size_logger` and exit code 1. INTERPRETATION: a file that disappears between listing and measuring (L42) raises such an error.
- CT-S006 FACT, the findings (TWK L15-57): 95 % used or more → CRITICAL, 85 % or more → HIGH. Compared with the newest earlier trend row: copies 500 MB larger or logs 300 MB larger → MEDIUM. Without an earlier row nothing is compared.
- CT-S014 FACT: the finding about the logs names the folder `data_store/logs` (TWK L44), while the folder that is measured is `logs/` under the root (TWZ L53).
- CT-S007 INTERPRETATION: four programs of A15 judge the same disk with rules of their own: `scripts/disk_monitor.py` from 75 % and, with deletion, from 86 % used (SP-S001); `scripts/system_manager.py` below 20 % free (SP-S175); the tower at 85 % and 95 %; the disk drift of the metrics job is switched off (SP-S133).

## 4. From findings to status, score and band

- CT-S003 FACT, the severities (TWV): the tower's scale is CRITICAL, HIGH, MEDIUM, LOW, INFO. From the security monitor: CRITICAL stays, WARNING becomes MEDIUM (a comment gives the reason: harmless login warnings would otherwise page all the time), INFO stays. From the settings checker: BLOCK becomes CRITICAL, WARN becomes HIGH, INFO and PASS become INFO. Every other word becomes INFO. The status of a source is "critical" with a CRITICAL finding, "warn" with any finding above INFO, otherwise "ok" (L47-59; a comment dates this rule to 23-Aug-2026).
- CT-S004 FACT, the score (TWH L9-41): the sum of weights over the OPEN findings: CRITICAL 100, HIGH 50, MEDIUM 20, LOW 5, INFO 1. Up to 50 the band is HEALTHY, up to 150 WARNING, up to 300 ATTENTION, above that CRITICAL. Acknowledged findings do not count. Score and counts go into today's trend row.
- CT-S048 INTERPRETATION, from these numbers: one CRITICAL finding alone gives 100 and so the band WARNING; one HIGH finding alone gives 50 and so the band HEALTHY; two MEDIUM findings give 40 and HEALTHY.
- CT-S005 FACT, the day's status row (TWT L10-51): the status of security, jobs and settings, the worst state of the stages (MISSING before OVERDUE before OK), disk and copies, the OPEN CRITICAL and HIGH counts, the band, and `last_successful_run`. One row per date; the last run of the day overwrites it.
- CT-S009 FACT, the life of a finding (TWD L27-58, L81-128): a new identity gives an OPEN row with first and last time; the same identity again refreshes time, severity, place and advice; a RESOLVED one becomes OPEN again; OPEN and ACKNOWLEDGED stay as they are; the first time never changes.
- CT-S012 FACT, closing by itself (TWD L81-94; TWA L202-230, L248): an OPEN or ACKNOWLEDGED finding that this run did not find again becomes RESOLVED, but only in the categories whose check ran without an error. The stage rows of the date are deleted and written anew (L61-71).
- CT-S010 INTERPRETATION: the severity is not part of the identity. A finding that a person has acknowledged stays acknowledged, outside the score and without a message, when its severity rises later, until it is set back by hand.
- CT-S011 FACT: TWM calls the reason a part of the identity (L17). Several reasons carry a live figure: used disk in per cent, growth in MB with its date, age of the security file in minutes, count of security findings, the failed trades and start time of the excursion run, error texts (TWK L30, L34, L55-56; TWA L69, L77, L85-86, L149-150, L182).
- CT-S022 INTERPRETATION: such a finding gets a new identity whenever its figure changes. The old row is closed by the same run, the first time starts again, and an acknowledgement does not carry over.
- CT-S008 FACT, acknowledging (TWC): `list`, `ack <id>` and `unack <id>` on the trading database, started by hand; the time of the acknowledgement is kept. The docstring speaks of a single operator and of no answer by Telegram (L7).

## 5. Failed checks and a green result (question group C, 12 and 13)

- CT-S020 FACT, a check that fails (TWA L208-230): each check stands in a guard of its own; an error gives an ERROR line and the run goes on. The findings of that category stay as they were. The counts of the run leave INFO out; `checks_run` is the number of sources that answered plus the stage rows plus one, and it is not compared with an expected number.
- CT-S049 FACT: a source that failed is missing from the status table, so its column in `control_tower_status` stays empty (TWA L237, L269; TWT L44-46) and its line on the page is blank (TWR L122-125). For the stages the same failure gives "OK": the roll-up of an empty list is OK (TWT L10-16, TWA L222-224, L267), and the day's stage rows are deleted (TWD L61-71). The six stages are read in one call (TWF L82-117), so an error in one of them, for example a missing table (A03 Y-03), takes all six.
- CT-S021 FACT, what a run saves (TWA L245-274): the findings, the closed ones, the stage rows, one row in `control_tower_runs`, score and counts, the status row; all in one commit. The run row says OK_WITH_FINDINGS when a finding above INFO exists, otherwise OK. `last_successful_run` gets the time of every run (L273).
- CT-S050 INTERPRETATION: a green result can therefore stand beside a check that failed. When every check fails and no finding is open from before, the run row says OK, the band says HEALTHY, the stages say OK, `last_successful_run` is renewed, no message goes out and the heartbeat says SUCCESS. What shows the failure are the ERROR lines of the job's log, the empty columns and a small `checks_run`; no program that compares them was found in the snapshot.
- CT-S051 INTERPRETATION, event or not: jobs, stages and excursions rest on records of events; security on a last known state with a time; the settings on a check of the files; disk and sizes on a measurement in the run. The tower reads no declaration as a sign of life except REG's list of what is expected.

## 6. Who is told, and what is kept

- CT-S027 FACT, the choice (TWR L25-37): a finding whose identity was acknowledged before the run is never sent; CRITICAL is sent in every run; HIGH only when it is new or was closed before; the rest never. Nothing to send → no message; the docstring says that the heartbeat proves the run (L5-6).
- CT-S028 INTERPRETATION, with CT-S022: a HIGH finding with a live figure, for example a disk between 85 and 95 %, counts as new on every day on which the figure changes, and is then sent again even when a person acknowledged the earlier row.
- CT-S029 FACT, the message (TWR L40-57): one Telegram message with the level CRITICAL when a CRITICAL finding is in it, otherwise WARNING; the title carries the primary account's label and the number of findings, the text the band and one block per finding. The call is not guarded in this file. Sending belongs to A14.
- CT-S043 FACT: the table `_NOTIFY_TIER` (TWR L18) is not used anywhere in `ops/` (text search).
- CT-S030 FACT, the page (TWR L61-165): `report_<date>.html` and `.csv` in `data_store/control_tower/`; a second run of the day overwrites them. The page holds band and score, the status of the sources, all findings including every closed one ever, the stages, the last seven trend rows, the growth of the copies, and the 20 largest folders and files under the root with their full paths. The growth compares the newest with the seventh trend row and calls the number of rows "days" (L92-100). The CSV holds the findings.
- CT-S031 FACT: the aggregation writes only the score and the counts of today's trend row (TWH L22-41); the sizes come from TWZ. INTERPRETATION: when TWA is started by hand with a report folder and TWZ has not run that day, the disk line of the page stays empty and the growth of the copies reads "Trend unavailable".
- CT-S040 FACT, comments in `core/schema.sql` L1377-1471 (A03) that differ from what the tower writes: (a) the runs are said to be "the 17:00 + Sun-18:00 jobs", the schedule has one line at 17:05 Monday to Friday; (b) a run row can be RUNNING or FAILED and have no end time, but the row is written once, at the end, as OK or OK_WITH_FINDINGS; (c) the score is "0-100", but the sum has no upper limit; (d) the status words are "OK, WARN, CRITICAL, UNKNOWN", written are ok, warn, critical, unavailable, not_run, failed; `last_successful_run` is "the last OK run", written is every run; (e) a stage is "LATE", written is OVERDUE; (f) the category list leaves "excursion" out.
- CT-S041 FACT, how long it is kept: `scripts/output_retention.py` names `data_store/control_tower/` as left out on purpose (L51-67), and `scripts/db_retention.py` names neither the tower's tables nor `cron_heartbeat`. INTERPRETATION: pages and rows stay without a program that removes them, closed findings included. The job's log is written on every trading day, so the rule "older than 30 days" (CL file, section 7) does not reach it.
- CT-S042 FACT, who reads it (text search over the production code): the dashboard reads `control_tower_findings` only (`ops_dashboard/backend/api/system.py` L51; `readers/db_reader.py` L1369-1378, L1442-1450, L3397-3407, L3443; `services/audit.py` L314-320, L390; `services/system_health.py` L723-729; DB-S063 to S065, S147, S158). No reader was found for `control_tower_status`, `_runs`, `_trends` and `_freshness` outside `ops/`, and none for the pages. INTERPRETATION: the band and the score reach a person only through the message and the page file.

## 7. Unknown

- CT-U001 UNKNOWN / NOT ESTABLISHED: whether the tower ever ran, how many findings it raised, which bands it gave and whether a person read its pages. The snapshot holds no row of its tables, no page and no log of the job.

## 8. Points for the AUDIT

| ID | Point | Statements |
|---|---|---|
| CT-P002 | A run in which checks failed can end as OK and HEALTHY; the failed stage check is stored as OK. | CT-S020, CT-S049, CT-S050 |
| CT-P003 | One HIGH finding alone gives the band HEALTHY, one CRITICAL finding alone WARNING. | CT-S004, CT-S048 |
| CT-P004 | A finding with a live figure is new after every change: repeated messages, lost acknowledgement, first time restarted. | CT-S011, CT-S022, CT-S028 |
| CT-P005 | A later rise in severity does not wake an acknowledged finding. | CT-S010 |
| CT-P006 | The exit code in the end mark is not read; an earlier FAILED heartbeat of the day is hidden by a later SUCCESS. | CT-S046, CT-S047 |
| CT-P007 | A trading day without a signal, an order or a fill gives HIGH findings. | CT-S026 |
| CT-P008 | The security file: no age finding without a readable time, a missing field counts as clean, an unknown severity as INFO. | CT-S045 |
| CT-P009 | The excursion source has no rule about the age of the newest run. | CT-S019 |
| CT-P010 | The finding about the logs names another folder than the one that is measured. | CT-S014 |
| CT-P011 | The size step is not guarded and can stop the whole run; an error while the page is written makes a complete run FAILED. | CT-S034, CT-S044 |
| CT-P012 | Tables `control_tower_status`, `_runs`, `_trends`, `_freshness` and the pages have no reader and no removal. | CT-S041, CT-S042 |
| CT-P013 | Comments of the schema and of the docstrings differ from what is written. | CT-S001, CT-S035, CT-S040 |
| CT-P014 | Four different disk rules in A15's programs. | CT-S007 |
| CT-P015 | The settings checker runs without the list of known symbols, and the strategy checks disappear without a trace when a strategy file cannot be loaded (A02 V-07, V-41). | CT-S018, CT-S052 |
