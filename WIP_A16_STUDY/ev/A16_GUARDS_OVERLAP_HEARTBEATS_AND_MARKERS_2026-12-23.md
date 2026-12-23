# A16 evidence: enablement, calendar guards, overlap, heartbeats and markers

**Status:** DRAFT — evidence for the A16 STUDY; first version, before the check by the two independent helpers (D-67) and before ChatGPT's review.
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A16 opening commit was verified (D-67; the A16 STUDY, section 1.4). The flags and the detection method in the table of section 6 are read from the registry by a script; guard, heartbeat and exit code are Claude's reading of each script's entry.
**Purpose and scope:** The facts, with file and line references, of what enables or stops a job on a given day, what prevents or permits two runs at one time, what a job leaves behind as a sign that it ran, and what that sign says. Statement IDs HB-S001 onward. Declarations and invocation are in the DG file; the readers of the signs in the OF file.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone with grep, sed, awk and scripts that read the files as text; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A16 STUDY (`A16_STUDY_2026-12-23.md`); the other A16 evidence files; the Decision Register, D-07, D-21 and D-67; the Master System Investigation Index, entry A16.

## 0. Conventions

- Labels, prefixes and abbreviations as in the DG file (`A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md`), section 0. A line reference without a file name in the table of section 6 is a line of the job's own script (DG, section 6).
- "Heartbeat" is a row of the table `cron_heartbeat`; "marker" is the file `<name>.done` that the crontab line writes. Both words are the legacy system's.
- **Boundary (D-67, A1):** the functional topics own what a job does. Read here is each job's entry: the guard, the heartbeat call and the exit code.

## 1. What enables or stops a job on a day (question 4)

- HB-S001 FACT, four separate means decide whether a job does its work on a day: (a) `enabled` in REG: a disabled job has no crontab line (DG-S023); (b) the day fields of `cron_expression`: 31 enabled jobs run Monday to Friday, one Monday to Saturday, two on Sunday, one on the first of the month, 11 every day (one of them every hour); (c) a check of the exchange calendar inside the job; (d) limits inside single jobs, for example a time window (`scripts/liveness_probe.py` L99-114).
- HB-S002 FACT: cron knows no holidays. On an NSE holiday that falls on a weekday every line with days `1-5` starts; whether work is done is decided by the job's own check only.
- HB-S003 FACT, the common guard: `skip_if_non_trading_day(name)` asks the calendar, writes a heartbeat with status SKIPPED on a weekend or holiday and tells the caller to end with 0 (HBT L176-209). When the calendar cannot be read it falls back to "Monday to Friday" (HBT L194-199), so an unreadable calendar lets a holiday run and never stops a trading day. 23 scripts call it, always in the entry `_cron_main` or its like, not in the work itself; one of them (`capture_metrics_baseline.py`) serves two jobs.
- HB-S004 FACT, own guards: the pre-flight orchestrator (ends with 0 and writes no heartbeat), `liveness_probe.py` (says in its text why it writes none), `daily_trade_review.py` (a SUCCESS row with functional status SKIPPED; when the calendar cannot be read it runs), `daily_report.py`, and the officer's briefing (a plain SUCCESS row, OFF L911-923).
- HB-S005 FACT, no guard: two jobs marked `market_day_only: true` have none: `system_manager_eod` and `cron_officer_eod`. On a weekday holiday both do their full run (OFF L934-945; `scripts/system_manager.py` L1295-1352).
- HB-S006 FACT: the test for this subject, `tests/unit/test_s1_market_day_guard.py` L139-180, passes a script when its text contains one of the guard names; it finds `is_trading_day` in both files, where the word serves another purpose (`cron_officer.py` L113, L914; `system_manager.py` L124, L669).
- HB-S007 FACT: `market_day_only` in REG has no effect of its own (DG-S017). A script of 17-Jul-2026 calls the flag "decorative" and adds the guard at the entries (for example DRF L226-235).
- HB-S008 FACT: the texts of several entries say that the guard stands there "so a manual … on any day still works" (for example DRF L233-234; `scripts/wal_checkpoint.py` L50-60). The program's `__main__` calls the guarded entry (DRF L243-244; `wal_checkpoint.py` L69-70), so a run by hand from the shell on a non-trading day is skipped too. A03 and A08 record the same for their jobs (HT, rows Z-17 and VO-08).
- HB-S009 FACT: the baseline holds one calendar file, `config/nse_holidays_2026.yaml`. For a date of another year the calendar raises an error (`utils/holiday_guard.py` L46, A01), and the guards then fall back to the weekday rule: the common guard, `liveness_probe`, the briefing, and `daily_trade_review`, which tests the weekend first (`reports/daily_trade_review.py` L2846-2862). The guard of the pre-flight run then counts every day as a trading day (`scripts/preflight/orchestrator.py` L82-89). A file that exists but lists no dates counts as "no holidays", without a message (`utils/holiday_guard.py` L51-54; A01 B-33).
- HB-S010 FACT, sum of the 31 enabled jobs with `market_day_only: true`: 24 use the common guard, five have an own guard (three of them the pre-flight phases), two have none.
- HB-S011 FACT, the daily jobs: the token deletion at 05:00, the backups, the retention jobs, the canary, the disk monitor and the briefing's crontab line run on weekends and holidays as well. `cron_officer_briefing` is `daily` in REG and ends early on a non-trading day.

## 2. Heartbeats: how they are written (question 6)

- HB-S012 FACT: `record_heartbeat(name, status, duration, message, functional status)` opens the main database and inserts one row with the time of the call (HBT L55-95; `core/state_store.py` L3305-3325). There is no field for the start time, the exit code, the process, the scheduled time or the route by which the run was started.
- HB-S013 FACT: it returns False and says nothing when the database file is missing or anything fails (HBT L80-95); no caller found reads the result. A locked, full or damaged database therefore looks to every reader like a job that did not run.
- HB-S014 FACT: the row does not tell a scheduled run from one by hand or by the pre-flight repair: all pass the same entry and use the same name (DG-S060, DG-S061).
- HB-S015 FACT: the database path is relative (`data_store/trading_system.db`), so the write depends on the working folder (HBT L61). Opening the store runs its schema step. When a newer schema waits to be applied, only the start of the trading process outside market hours may apply it; every other opener is refused with an error and a CRITICAL alert file (`core/state_store.py` L172-190, L326-355, L410-426; `main.py` L2221-2235; A03). For a heartbeat that means: False, no row, no message of its own (HBT L80-95). `docs/decisions/ACTIONS_not_decisions.md` L251-265 records such an evening for 27-Jul-2026 (HISTORICAL; OF-S052).
- HB-S016 FACT, `HeartbeatTimer` (HBT L98-173): writes one row at the end; status FAILED when an exception leaves the block, otherwise what the job set, by default SUCCESS. A process that is killed, or a machine that stops, leaves no row. With `alert=True` it also asks `alerts/cron_alerts.py` for a message. Ten jobs use it, all with `alert=True`.
- HB-S017 FACT, statuses in use: SUCCESS, PARTIAL (`backup_retention`, `system_manager_eod`), FAILED, SKIPPED (the common guard), STARTED (the officer's evening run only). The schema's comment names SUCCESS, PARTIAL and FAILED and says that a row is written "on success" (`core/schema.sql` L1014-1025).
- HB-S018 FACT, the functional status: since 15-Jul-2026 a job can store, beside "it ran", whether its result is useful, as the text `[func=…]` at the start of the message (HBT L24-52). Four jobs write one: `generate_screened_csv`, `monitoring_canary`, `forward_shadow_record`, `daily_trade_review`. The text says that the officer shows both; the officer's live report does not read it (OF-S013).
- HB-S019 FACT, what SUCCESS means differs from job to job. Three meanings occur: the run ended with 0 (the timer jobs); the check ran, whatever it found (`eod_verify`, `eod_broker_reconcile`, `check_cron_drift`, `backup_restore_drill`, three AI jobs); the work is done completely (`gemini_log_review`, `wal_checkpoint`). For the second group a bad result is a SUCCESS row.
- HB-S020 FACT, the same kind of result is stored in two ways: `reconcile_positions` ends with 2 when it finds a mismatch and is stored as FAILED (`scripts/reconcile_positions.py` L428-450); `eod_verify` ends with 2 when it finds issues and is stored as SUCCESS (`scripts/eod_verify.py` L229-241). Its comment says that the exit code must not be 0 "so cron/monitoring catches it"; the job has no marker, so no reader receives the exit code (DG, section 6).
- HB-S021 FACT, runs that end without a heartbeat although the job is monitored: `gemini_log_review` on a day without warnings in the log: it writes its "clean day" file and ends with 2 (L199); any job whose configuration or database cannot be opened before its call; the AI jobs on an exception; `forward_shadow_record` on a crash; `reconstruct_excursions` when another run holds the lock (L448-449); `wal_checkpoint` when the database is missing. `evidence_backup` has no heartbeat call at all (HB section 6).
- HB-S022 FACT, heartbeat names that no registry job has: `capture_metrics_baseline`, `premarket_healthcheck` (`scripts/premarket_healthcheck.py` L216), `control_tower_size_logger` (`ops/control_tower/size_logger.py` L119) and `pb01_capture`, written by the trading process for a scanner (`signals/webhook_receiver.py` L806-834). No reader of A16 expects them.
- HB-S023 FACT, every exception that leaves the block of a timer job counts as FAILED, also Python's own exit with code 0: the option parser runs inside the block, so `--help` or a mistyped option writes a FAILED row under the job's name and sends its message (HBT L140-173; recorded for two scripts in A05 IR-05 and A07 SL-17). The ten timer jobs have the same entry form.
- HB-S024 FACT, the database of the sign: seven job programs hand a database path to their heartbeat (the officer, the drift check for its row but not for its guard, the control tower, `daily_trade_review`, `daily_report`, `system_manager`, `reconstruct_excursions`). All others, and every other call of the common guard, use the default path in the working folder (HBT L61, L119, L179). A run with `--db` on a copy therefore leaves its sign in the working folder's database (A03 D-09).
- HB-S025 FACT, dry runs: they write the job's normal heartbeat in the timer jobs that offer one, in `capture_metrics`, `output_retention`, `system_manager`, `reconstruct_excursions` and four AI jobs (`gemini_premarket_brief`, `gemini_trade_coach`, `gemini_data_integrity_check`, `gemini_weekly_patterns`); they write none in the officer, the drift check, `backup_retention`, `auto_refresh_token` (unless it fails before) and `gemini_log_review`. No reader can tell such a row from the scheduled run (HB-S014).

## 3. Overlap, locks, time-outs and retries (question 5)

- HB-S030 FACT: no crontab line uses a lock, a time limit or a retry; the words `flock` and `timeout` occur in no line of CRON. cron starts a line at its time whether or not the run before has ended (its manual names no such protection: crontab(5), Debian, read 23-Dec-2026).
- HB-S031 FACT: one scheduled script has a lock of its own: `reconstruct_excursions.py` keeps its process number in a file, takes over a lock whose process no longer lives, and ends with 0, without a heartbeat, when another run is alive (L65, L348-383, L448-449). The marker then says 0 and the heartbeat of that run is missing.
- HB-S032 FACT: the other 36 job scripts have none. The instance lock of the application guards the trading process only (`utils/instance_lock.py`, A01).
- HB-S033 INTERPRETATION (from DG-S056, HB-S030, HB-S032), where two runs of one job can meet: the five-minute jobs `capture_metrics` and `liveness_probe`, if a run lasts longer than five minutes; `disk_monitor`, if one lasts an hour; and any job that is started by hand, by the pre-flight repair (`auto_refresh_token`, `refresh_instruments`) or by the start hook (pre-flight A and B) while the scheduled one runs. For daily jobs a second scheduled run would need a run of 24 hours. Whether any of this happened is UNKNOWN (HB-U02).
- HB-S034 INTERPRETATION (from DG-S056, DG-S057), where different jobs can meet: the jobs of the afternoon chain follow each other by fixed times, between one and 15 minutes apart from 15:40 to 16:22, and several of them open the same database for writing. A job that takes longer than planned is not waited for. How the database behaves then is A03's.
- HB-S035 FACT, duplicate control of the signs: a marker is overwritten by the next run of the same name, so the two database retention jobs share one marker, and after a run by hand no marker changes. Heartbeats are added, never replaced; the readers take the latest of the day (OF-S010) or any (OF-S030, OF-S041).
- HB-S036 FACT, one job looks at the sign of another: `reconstruct_excursions` reads the marker of `fetch_daily_candles`, writes a log line when it is missing, old or not 0, and goes on in every case (L64, L325-345).
- HB-S037 FACT, repetition after a failure: the scheduler has none. A failed or missed run waits for its next time: five minutes, an hour, a day, a week or a month. Repeats inside a job (for example of a broker call) are the functional topic's.
- HB-S038 FACT, a machine that was off: cron does not make up a missed run (crontab(5) names no such function). The only A16 schedule that does is the watchdog's timer with `Persistent=true` (WTM L10).
- HB-S039 FACT, time zone: CRON writes "All times IST" (CRON L11) and sets no zone; cron uses the zone of the daemon (crontab(5)). The times therefore hold only on a machine set to India time, which the watchdog's timer states as an assumption (WTM L2-3). The project folder's own check of the machine's zone is A01's and A20's.

The routes of a run and what each leaves:

| Route | Marker (22 jobs) | Heartbeat |
|---|---|---|
| normal end | exit code and time | one row, by most scripts |
| holiday, common guard | 0 and time | SKIPPED |
| not started (machine off, cron stopped, line missing) | the old one stays | none |
| prefix fails (folder, `.env`) | the exit code of the prefix | none |
| exception or exit code other than 0 | that code | FAILED by the timer jobs; the others as in section 6 |
| killed from outside | the shell writes the code if it still lives | none |
| delayed | the time shows it; no reader compares it with the plan | the same |
| a second run at the same time | the later one stays | two rows |
| started by hand or by another process | none | as the scheduled run |

## 4. Markers (question 6)

- HB-S040 FACT: 22 of the 46 crontab lines write a marker (DG-S022); 24 do not, and for them the exit code is stored nowhere.
- HB-S041 FACT: among the 24 is `liveness_probe`, which writes no heartbeat either: nothing in the baseline shows whether it ran, except its log file and its alarms.
- HB-S042 FACT, both signs: eight jobs write a marker and are monitored by heartbeat (`backup_retention`, `output_retention`, `fetch_daily_candles`, `reconstruct_excursions`, `forward_shadow_record`, `control_tower`, `strategy_registry_officer`; and `evidence_backup`, which has the marker only); for them the officer and the drift check read the heartbeat and not the marker (CRG L137-147).
- HB-S043 FACT: the time in the marker is written by `date -Iseconds` with the machine's offset; readers compare its first ten characters with today's date (OFF L367), the control tower uses the file's modification time (OF-S060). The officer's "today" is India time (OFF L881), so the comparison holds only on a machine set to India time (HB-S039; A03 G-23).

## 5. Scheduled, started, finished, successful (question 6)

- HB-S050 FACT, what each source can show:

| Question | Source | Limit |
|---|---|---|
| was it scheduled | REG, CRON | what was installed is not in the repository (DG-U01) |
| was it started | nothing for most jobs; a STARTED row for the officer's evening run | cron's own system log is outside the repository |
| did it finish | marker or heartbeat of the day | no sign can also mean: failed before the call, database not writable, killed |
| with which exit code | marker | 22 lines only |
| was the result good | functional status (four jobs); the job's own report, message or file | read by no A16 reader (OF-S013) |

- HB-S051 FACT: the tests of the heartbeat contract check that writers use known names and statuses (`tests/unit/test_cron_heartbeat_contract.py`, names only; A19).
- HB-U01 UNKNOWN / NOT ESTABLISHED: whether, when and with what result any job ran. No database, log or marker of the machine is in the baseline. Counts in legacy comments (44 SUCCESS rows of `daily_report`; "2132 rows" in `ops_dashboard/backend/services/system_logs.py`) are HISTORICAL.
- HB-U02 UNKNOWN / NOT ESTABLISHED: how long the jobs run and whether two runs ever overlapped.

## 6. Each job's guard, sign and exit code (questions 4, 6 and 8)

- HB-S060 FACT: flags are C `critical`, T `market_day_only`, M `monitored`, – not set. Detection is what CRG L137-147 derives; an asterisk marks a method that REG states itself. "Recorded nowhere" means that the crontab line writes no marker.

| # | Job | Flags | Detection | Guard in the code | Heartbeat written | Exit code |
|---|---|---|---|---|---|---|
| 1 | `log_cleanup` | ––– | marker | none needed (daily) | none | marker |
| 2 | `db_backup` | C–– | marker | none needed (daily) | none | marker |
| 3 | `analytics_backup` | C–– | marker | none needed (daily) | none | marker |
| 4 | `evidence_backup` | ––M | heartbeat | none needed (daily) | **none written, although `monitored: true`** | marker; 1 when a copy fails (L139) |
| 5 | `backup_retention` | ––M | heartbeat | none needed (daily) | SUCCESS, PARTIAL (L304), FAILED on abort (L286) | marker; 2 on abort (L287); an error before that leaves no heartbeat |
| 6 | `sentinel_retention` | ––– | marker | none needed (daily) | none | marker |
| 7 | `output_retention` | ––M | heartbeat | none needed (daily) | SUCCESS or FAILED (L305) | marker; 1 when FAILED |
| 8 | `db_retention` | ––– | marker | none needed (Monday to Saturday) | none | marker; 1 on failure (L206, L223, L226) |
| 9 | `db_retention_vacuum` | ––– | marker | none needed (Sunday) | none | the same marker as `db_retention` |
| 10 | `backup_restore_drill` | ––M | heartbeat | none needed (monthly) | SUCCESS, also when the drill failed (L332) | 1 when the drill failed (L377), recorded nowhere |
| 11 | `token_cleanup` | ––– | marker | none needed (daily) | none | marker |
| 12 | `auto_refresh_token` | CTM | heartbeat | `skip_if_non_trading_day` L414 | SUCCESS or FAILED (L297) | 1 on failure, recorded nowhere; own message |
| 13 | `monitoring_canary` | ––M | heartbeat | none (daily) | timer with functional OK, DEGRADED or UNKNOWN (L332-349); per-job alert | 0 also when a path is down; recorded nowhere |
| 14 | `preflight_phase_a` | –TM | marker* | own, `orchestrator.py` L184 | none | marker; 0 also when checks fail (A20) |
| 15 | `fetch_fno_ban` | –TM | heartbeat | `skip_if_non_trading_day` L365 | timer; exit ≠ 0 → FAILED; per-job alert (L367) | recorded nowhere else |
| 16 | `gemini_premarket_brief` | –TM | heartbeat | `skip_if_non_trading_day` L303 | SUCCESS after a run without exception (L281), whatever its result | 1 on exception (L288), recorded nowhere |
| 17 | `refresh_instruments` | CTM | heartbeat | `skip_if_non_trading_day` L433 | timer; exit ≠ 0 → FAILED; per-job alert (L435) | recorded nowhere else |
| 18 | `preflight_phase_b` | –TM | marker* | own, `orchestrator.py` L184 | none | marker; as phase A |
| 19 | `preflight_phase_c` | –TM | marker* | own, `orchestrator.py` L184 | none | marker; as phase A |
| 20 | `cron_officer_briefing` | C–M | heartbeat | own (OFF L911-923): SUCCESS on a non-trading day | SUCCESS after delivery (OFF L931) | 1 when registry or database is missing, recorded nowhere |
| 21 | `fetch_daily_candles` | –TM | heartbeat | `skip_if_non_trading_day` L333 | timer; exit ≠ 0 → FAILED; per-job alert (L335) | marker too |
| 22 | `reconcile_positions` | CTM | heartbeat | `skip_if_non_trading_day` L441 | timer; exit ≠ 0 → FAILED; per-job alert (L443); 2 = a mismatch was found (L431) and is FAILED here | recorded nowhere else |
| 23 | `reconstruct_excursions` | –TM | heartbeat | `skip_if_non_trading_day` L532 | SUCCESS for OK and OK_WITH_NOTES, else FAILED (L413-416); none when the lock is held (L448-449) | marker too; 0 when the lock is held |
| 24 | `eod_cleanup` | –TM | heartbeat | `skip_if_non_trading_day` L311 | timer; exit ≠ 0 → FAILED; per-job alert (L313) | recorded nowhere else |
| 25 | `eod_verify` | CTM | heartbeat | `skip_if_non_trading_day` L255 | SUCCESS after every completed check, also with ISSUES_FOUND (L232); none when the store cannot be opened (L202) | 2 with ISSUES_FOUND (L241), recorded nowhere |
| 26 | `sr_detector_backfill` | –TM | marker* | `skip_if_non_trading_day` L143 (SKIPPED row) | none on a trading day | marker |
| 27 | `eod_broker_reconcile` | CTM | heartbeat | `skip_if_non_trading_day` L472 | SUCCESS (L423) whatever the verdict; none when the configuration or the store fails (L354, L361) | 0 whatever the verdict (L429) |
| 28 | `wal_checkpoint` | –TM | heartbeat | `skip_if_non_trading_day` L63 | SUCCESS (L42); none when the database is missing or on failure | 0 when the database is missing (L29), 1 on failure (L47); recorded nowhere |
| 29 | `generate_screened_csv` | –TM | heartbeat | `skip_if_non_trading_day` L339 | timer; exit ≠ 0 → FAILED; per-job alert, with functional status (L341) | recorded nowhere else |
| 30 | `daily_report` | –T– | marker | own, `daily_report.py` L110 | SUCCESS or FAILED (L1938) | disabled |
| 31 | `daily_trade_review` | –TM | heartbeat | own (L2859, L2889-2900): SUCCESS with functional SKIPPED; runs when the calendar cannot be read | SUCCESS (L2911) or FAILED (L2915) | recorded nowhere else |
| 32 | `trade_journal` | –TM | heartbeat | `skip_if_non_trading_day` L167 | timer; exit ≠ 0 → FAILED; per-job alert (L169) | recorded nowhere else |
| 33 | `compute_strategy_metrics` | –TM | heartbeat | `skip_if_non_trading_day` L339 | timer; exit ≠ 0 → FAILED; per-job alert (L341) | recorded nowhere else |
| 34 | `metrics_summary` | –T– | marker | `skip_if_non_trading_day` L353 | `capture_metrics_baseline`, a name the registry does not know (L326) | marker; 1 on exception (L333) |
| 35 | `gemini_log_review` | –TM | heartbeat | `skip_if_non_trading_day` L335 | SUCCESS after a completed review only (L234); none on a day without warnings (L199) or when the review fails (L217) | 0, 1 or 2, recorded nowhere |
| 36 | `strategy_registry_officer` | –TM | heartbeat | `skip_if_non_trading_day` L293 | timer; exit ≠ 0 → FAILED; per-job alert (L295) | marker too |
| 37 | `gemini_trade_coach` | –TM | heartbeat | `skip_if_non_trading_day` L301 | SUCCESS after a run without exception (L279), whatever its result (L226) | recorded nowhere |
| 38 | `gemini_data_integrity_check` | –TM | heartbeat | `skip_if_non_trading_day` L387 | SUCCESS after a run without exception (L365), whatever its result (L269, L343) | recorded nowhere |
| 39 | `control_tower` | –TM | heartbeat | `skip_if_non_trading_day` L104, unless `--force` | SUCCESS or FAILED (L128) | marker too |
| 40 | `check_cron_drift` | –T– | none* | `skip_if_non_trading_day` L238 | SUCCESS after every completed check, whatever it found (DRF L219) | 0 or 1 (DRF L223), recorded nowhere |
| 41 | `gemini_weekly_patterns` | ––M | heartbeat | none needed (Sunday) | SUCCESS after a run without exception (L198), whatever its result | recorded nowhere |
| 42 | `forward_shadow_record` | –TM | heartbeat | `skip_if_non_trading_day` L300 | SUCCESS (L185 with functional EMPTY_NO_DATA, L266); none on a crash, which writes an alert file (L270-282) | marker too; 1 on a crash |
| 43 | `system_manager_eod` | CTM | heartbeat | **none** | SUCCESS, or PARTIAL with violations (L1343); none when the database or the configuration fails (L1314, L1322) | 0, 2 or 3 (L1349), recorded nowhere |
| 44 | `cron_officer_eod` | –TM | heartbeat | **none** (OFF L934-945) | STARTED before, SUCCESS after the report (OFF L938, L944) | 1 when registry or database is missing, recorded nowhere |
| 45 | `disk_monitor` | ––– | marker | none needed (hourly) | none | marker; 2 when a limit is passed (L207) |
| 46 | `capture_metrics` | –T– | marker | `skip_if_non_trading_day` L353 | as `metrics_summary` | marker |
| 47 | `liveness_probe` | –T– | marker | own (L117-135) | none | **no marker either**; always 0 |

- HB-S061 FACT, flags against each other: `db_backup` and `analytics_backup` are critical and not monitored: a missing or failed marker shows in the officer's report, a failed one as FAILED, a missing one as "No signal" without raising the severity (OF-S011, OF-S014).
- HB-S062 FACT: `evidence_backup` is `monitored: true` without a heartbeat call and without `detection_method: exit_code_file`. By the code, the officer's briefing and evening report of every trading day class it MISSED and the drift check lists it as missing, whether or not it ran (OF-S014, OF-S030).
- HB-S063 FACT, per-job message: only the ten timer jobs send one through `alerts/cron_alerts.py` (A14): FAILED as CRITICAL when the job is critical or its criticality cannot be read, else as ERROR; SUCCESS only for critical jobs; PARTIAL and SKIPPED never. Of the nine critical jobs two are timer jobs (`refresh_instruments`, `reconcile_positions`). The other seven rely on a message of their own, on the officer's report, or on nothing: the two database backups have neither.

## 7. Points for the AUDIT (no classification)

- HB-P01: two `market_day_only` jobs without a guard, and the test that passes them (HB-S005, HB-S006).
- HB-P02: runs by hand on a non-trading day against the texts (HB-S008).
- HB-P03: a calendar for 2026 only (HB-S009).
- HB-P04: a failed heartbeat write looks like a missed job (HB-S013).
- HB-P05: SUCCESS with different meanings; `eod_verify` and its exit code 2 (HB-S019, HB-S020).
- HB-P06: ends without a heartbeat, among them a clean day of `gemini_log_review` (HB-S021).
- HB-P07: `evidence_backup`: monitored without a signal (HB-S062).
- HB-P08: no lock, time limit or retry (HB-S030 to HB-S037).
- HB-P09: `liveness_probe` without any sign; 24 lines without an exit code (HB-S040, HB-S041).
- HB-P10: heartbeat names outside the registry (HB-S022).
- HB-P11: the functional status that no A16 reader uses (HB-S018).
- HB-P12: the two backups: critical, not monitored, no message (HB-S061, HB-S063).
