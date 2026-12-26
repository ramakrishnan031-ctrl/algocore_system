# A14 evidence: stored traces of alerts, their readers, the history of A14's files and dated legacy texts

**Status:** APPROVED — evidence for the A14 STUDY, approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3); passed, with the STUDY, by ChatGPT's step-5 review (25-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A14 opening commit was verified (D-74). Approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged.
**Purpose and scope:** What an alert leaves behind and for how long, who reads it, which alert functions are declared but not connected, the git history of A14's files, and dated legacy texts that speak about real runs (question groups 5, 8 and 9 of the A14 opening direction). The readers belong to other topics; only what they take from A14 is described.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, read on 24-Dec-2026 as text only, with its git history. No file was run, imported or tested; no service was contacted.
**Related documents:** `A14_SEND_PATH_AND_SETTINGS_2026-12-24.md` (section 0: labels, short names, placeholders); the other A14 evidence files; the approved records of A02, A03, A12, A15's index entry, A16, A17 and A20, named where they already hold a point.

## 1. What an alert leaves behind (question group 8)

- SR-S001 FACT, the traces:

| Trace | Written by | What it holds | How long it is kept, by the declared jobs | Read in the code by |
|---|---|---|---|---|
| record `alert_send` in `logs/system_<date>.log` | TN L430-442, trading program only (NS-S033) | severity, module, title, outcome, targets; not the text | the newest 7 dated files (`scripts/output_retention.py` L96, L101-115); also any `*.log` unchanged for 30 days is removed (CRON L16) | the dashboard's log pages; two programs that hand log lines to a language model (SR-S034) |
| record `alert_send_caller` | DEL (NS-S060) | outcome as the caller sees it | the same | the same |
| records `F_NOTIFY`, `F_NOTIFY_DEGRADED` | MSN L361-368 | number, occasion and time; state and duration of each way | the same; the copies in MSN's memory end with the process | the dashboard's log pages; the second record also by the two programs of SR-S034 |
| `logs/failed_alerts.log` | TN L764-791 | whole text of a failed ERROR or CRITICAL alert | whole file removed when unchanged for 30 days (CRON L16) | dashboard, last 50 lines (`ops_dashboard/backend/api/system.py` L125-141) |
| `critical_alert_*.flag` | CRT | whole text of a waiting CRITICAL alert or report | no limit | AW; counts in section 4 |
| `critical_alert_*.delivered` | AW | the same, after the e-mail | 7 days (CRON L31; REG L82-96) | nothing |
| `critical_alert_*.failed` and `.reason` | AW | the same, given up; the reason | no limit, no job | nothing (SW-S063) |
| marker `alert_watcher_degraded.json` | AW | mail way refused in the latest pass | removed by AW | two programs (SW-S036) |
| `logs/alert_watcher_<date>.log` | AW | one line per action, without fields | the newest 7 dated files | general log viewer |
| table `telegram_alerts` | nothing (section 2) | – | – | dashboard |

- SR-S002 FACT: no identifier joins these traces. The alert file and the watcher's log share the file name; the other traces have only title, module and time in common. None holds the identifier of a trade, an order or a signal, unless the producer wrote it into the title or text (NS-S032).
- SR-S003 FACT: the declared backup jobs copy the two databases and the evidence files (CRON L19, L22, L28). Alert files, marks and logs are in no copy.
- SR-S004 FACT: no program sends a failed alert again. The failed-alerts log has no reader that sends; an INFO or WARNING that failed is gone (NS-S036); a `.failed` file is not tried again. Only a `.flag` file is tried again, by AW.
- SR-S005 INTERPRETATION: a few weeks after an event the repository's own jobs have removed nearly all of these traces. What was sent can then be read only in the Telegram channel and in the mailbox, which lie outside the system.
- SR-S006 FACT: a CRITICAL log line is not an alert. The log set-up has four files and the standard output as targets and none that sends (LOG L399-421; L33 says "Does not send alerts"). CS-S063 names events that end in such a line.
- SR-S007 FACT, one more program can remove traces: the disk monitor (A15; declared hourly, CRON L48-49). When the disk is 86 percent full or more, it deletes from `logs/` and `reports/output/` the oldest tenth, at least one, of the files that have not changed for two days (`scripts/disk_monitor.py` L32-34, L77-87, L104-154). The trading program's logs, the watcher's logs and the failed-alerts log can be among them; the alert files lie in another folder.

## 2. The table `telegram_alerts`

- SR-S010 FACT: the database schema has a table for alerts, with the note "Tracks every Telegram alert attempt for audit + startup retry of CRITICAL" and the states SENT, FAILED and PENDING (SCH L861-878). Its columns fit TN's data: time, severity, title, text, state, tries, module.
- SR-S011 FACT: no code outside tests writes a row. A search of all Python, SQL, shell, script and page files for the exact name gives, outside tests, the schema, the readers below and one list of expected tables (`scripts/backup_restore_drill.py` L62). A retry of CRITICAL alerts at the start does not exist either. A03's AUDIT holds the missing writer as H-14.
- SR-S012 FACT, what its readers then show, all on the dashboard: "No Telegram alerts today." on the Alerts page (`api/system.py` L137; `templates/alerts.html` L18-29); no alert events and an empty banner whose base is named "telegram_alerts sent today" on Live Activity (`services/live_activity.py` L444-474, L536, L812-843, L1149); findings and waiting alert files only on System Health (`services/system_health.py` L716-734).
- SR-S013 HISTORICAL: the table came with commit `8e884db1` of 30-May-2026, "telegram_alerts table for delivery audit". The old project noticed that it stays empty: "vestigial -- the notifier never writes it" (`docs/SYSTEM_MAP.md` L1449-1452); "no production writer at all" (`docs/audit/audit_05jul2026.md` L265); "has 0 rows -- it is not the trail" (`docs/audit/ledger_3a_9_5_step1_03aug2026.md` L266-269).

## 3. What the dashboard shows of alerts

- SR-S020 FACT, the Alerts page: the empty table, the last 50 lines of the failed-alerts log, and the number of `.flag` files as a banner (`api/system.py` L125-141; `readers/host_reader.py` L356-369). It does not show `.failed` files, the marker of the mail way or the records `alert_send`.
- SR-S021 FACT, a setting that does not exist: the Controls page and the Operations data read `alerts.telegram_enabled` (`services/controls.py` L293, L327-329; `services/operations.py` L53; `templates/controls.html` L163-164). The committed key is `alerts.telegram.enabled` (SYC L387). The value is therefore always empty and the page shows "UNKNOWN" for the alert state (A02, K-17). A test of the dashboard expects this ("honest -- not in snapshot", `ops_dashboard/tests/test_g5d_operations.py` L26).
- SR-S022 FACT: the general log viewer opens any file directly in `logs/` and can filter by words (`readers/log_reader.py` L30-57; `api/system.py` L70-99). The System Logs screen reads only `system_`, `reconciler_` and `trades_` files and leaves out the failed-alerts log on purpose (`readers/log_reader.py` L128-175).
- SR-S023 FACT: the unit `alert-watcher.service` is in the dashboard's list of units (`ops_dashboard/backend/config/gui_config.yaml` L53-59). What the dashboard does with these data is A15's.

## 4. Other programs that look at A14's outputs

- SR-S030 FACT:

| Program (owner) | Looks at | Limit | Effect |
|---|---|---|---|
| pre-flight (A20), `scripts/preflight/checks/recovery.py` L91-108 | number of `.flag` files | more than 50 | WARN |
| pre-flight, `checks/services.py` L85-94 | state of the watcher's unit | not active | tries to start it |
| pre-flight, `checks/config_integrity.py` L27-63 | names `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHANNEL_PRIMARY` set | missing | CRITICAL |
| monitoring canary (A15), L75-122 | sign-in at the mail server with the watcher's settings; the bot's token; the marker; number of `.flag` files | more than 20 files | a path counts as failed |
| system manager (A15), L480-486 | number of `.flag` files | more than 0 | warning line in the evening report |
| evening report of the cron officer (A16), OFF L588-617, L656-663 | whether the Telegram service knows the bot's token; a test file that the officer writes into the alert folder and removes | either fails | the line "alert path: DEAD", and the report becomes CRITICAL |
| deployment test (A17), `scripts/deploy_assert.py` L70-75 | the marker | present | warning, never stops |

- SR-S031 FACT: none of these programs looks at `.failed` files, at the failed-alerts log or at the records `alert_send`. The officer's check "alert path" tries neither the mail sign-in nor the target of the messages and does not look at the marker, at waiting files or at the watcher's service, so it can say `ALIVE` while the mail way is down. The officer's function that does read the marker is used by tests only (SW-S036).
- SR-S032 FACT: no program checks the three names of the notifier's own e-mail route (`ALERT_EMAIL_USER`, `ALERT_EMAIL_PASSWORD`, `ALERT_EMAIL_TO`). The watcher's name `ALERT_SMTP_PASSWORD` is tested only by the canary's sign-in; the canary and the cron officer prove the bot's token, not that the target can be reached (`scripts/monitoring_canary.py` L95-110; OFF L595-607).
- SR-S033 FACT: the sheet "Telegram" of the daily trade review is rebuilt from trades and signals; its delivery and retry columns are fixed words. The code and the sheet say so themselves (`reports/daily_trade_review.py` L2695-2706, L2770-2775).
- SR-S034 FACT, two programs of A15 read A14's records as text: `scripts/gemini_log_review.py` (L91, L116-153; declared 16:20) and `scripts/gemini_watchman.py` (L48, L124-158, L301-334; in market hours, every five minutes or at 20 lines). From `logs/system_<date>.log` they take each line with the word WARNING, ERROR or CRITICAL and hand it to a language model. The record `alert_send` is an INFO line, but it carries the word of severity as a field (TN L430-442; LOG L186-219), so the record of every WARNING, ERROR or CRITICAL alert is among these lines, also when the alert was delivered. INTERPRETATION: one alert can in this way lead to another, because the watchman sends an ERROR alert when the model's answer holds a word such as "CRITICAL" (L236-257); basis: the places named. Whether it happened is UNKNOWN (CS-U01).

## 5. Declared, but not connected

- SR-S040 FACT, the middle step of the clock control: SYC and CFL define an alert limit for a wrong clock ("Telegram alert, continue trading", CFL L217; TMA L68), and the probe's comment says "Telegram for ALERT" (`broker/clock_skew_probe.py` L135-137). The function that would send it is an optional parameter (TMA L128, L245-246) that no production code gives: MAIN passes only the one for the highest step (L370-378). TMA itself writes no log line and the probe drops the result (L138-141), so a clock error between the two limits leaves neither a log line nor an alert. The highest step reaches the operator by the alert of the soft kill. A01's AUDIT holds the unwired steps as C30.
- SR-S041 FACT, others, described where they belong: the retry after a start (SR-S011); the watcher's heartbeat file (SW-S064); the second channel and the personal chat (NS file, section 8); the callbacks of two parts (CS-S063).

## 6. The history of A14's files

- SR-S050 FACT, from the git history (dates in India time; a commit date is no proof of use):

| File | Lines | Commits | First | Last change | Main steps before |
|---|---|---|---|---|---|
| INI | 1 | 1 | 17-Apr-2026 `bcf03b51` | the same | – |
| TN | 914 | 14 | 17-Apr-2026 | 27-Jul-2026 `264dd5bf` (audit line) | limiter and retry 30-May; e-mail route 31-May; `from_env` 10-Jun; switch 18-Jun; no alert file on request 24-Jun; shortening of long texts 14-Jul; time limit 25-Jul, first 30 s, the same day 8 s |
| CRT | 199 | 6 | 17-Apr-2026 | 20-Jun-2026 `3dd72b07` (HTML reports) | replacement of files 18-May |
| DEL | 125 | 1 | 09-Aug-2026 `58035bfb` | the same | – |
| CRA | 117 | 3 | 18-Jun-2026 | 09-Sep-2026 `28469888` (account label) | unreadable registry counts as critical 16-Jul |
| MSN | 431 | 1 | 28-Aug-2026 `22a143f6` | the same | – |
| AW | 839 | 14 | 17-Apr-2026 | 09-Sep-2026 `28469888` | digest 17-May; loop 14-Jul; refused sign-in 15-Jul; guarded Telegram way 09-Aug |
| AWU | 45 | 3 | 19-Apr-2026 | 16-Jul-2026 `27945413` (loop, start again on failure) | – |

- SR-S051 HISTORICAL: the last recorded deployment is commit `686df1c8`, pushed on 02-Sep-2026 (`PATHS.md` L14). It contains every last change of the table but `28469888`, and the change of the mail settings `0823b759` of 29-Aug-2026.

## 7. Dated legacy texts that speak about real runs (HISTORICAL)

- SR-S060 HISTORICAL: the texts report what their writers saw. They prove nothing about the baseline and are not intent sources. Places are lines at the baseline.

| Date (2026) | What the text reports | Text |
|---|---|---|
| 16-Jun to 02-Jul | 278 alerts in the failed-alerts log, all to the one channel: 224 ERROR, 54 CRITICAL; 223 of the ERROR alerts came from the AI log watcher; "The 224 ERROR failures had NO fallback" | `docs/audit/backup_retention_and_telegram_delivery_22jul2026.md` L49-76 |
| 03-Jul | the trading program took the bot's token and targets from a file of its service unit, the scheduled jobs from the environment file; the two tokens differed | `docs/audit/telegram_token_shadow_investigation_03jul2026.md` L12-39 |
| 15-Jul | mail sign-in refused; 8 of 8 alert files of the day not delivered; the watcher ended with code 2 and was started again and again; the jobs' heartbeats said success | `docs/audit/system_health_audit_15jul2026.md` L22-24, L38, L63-72, L97-104 |
| 25-Jul | the watcher ran since 16-Jul without a new start; two CRITICAL alerts went to the mail server 30 and 17 seconds after they were written; 82 files delivered, none waiting; whether the mails arrived was not observed; the notifier's own e-mail route was without its three names: "it looks enabled" | `docs/audit/out_of_band_alert_path_verified_25jul2026.md` L9-49, L73-100 |
| 25-Jul | 37 of the 82 CRITICAL e-mails were one repeated alert about a sign-in key; "80% of the CRITICAL stream is noise"; one real event had passed unnoticed | the same text, L16-19; `docs/audit/critical_alert_stream_audit_25jul2026.md` L9-21, L144 |
| 31-Jul | first full day with the audit line: 49 alerts, all delivered, 31 INFO and 18 WARNING; at least 10 of the 18 false or side effects | `docs/audit/integrity_audit_2026.md` L2864, L2911-2923, L2937-2944 |
| 03-Aug | 84 alerts, all delivered; 71 of them about single signals, orders and stops; no alert file; the table `telegram_alerts` had 0 rows | `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L264-290 |
| 05-Aug | a CRITICAL alert about the capital every 30 minutes after the session, five delivered in the text's list | `docs/audit/HANDOFF_05-Aug-EVENING.md` L1079-1102 |
| 29-Aug | the mail account was changed; the three missing names were added; both e-mail ways were tried on the machine, "both delivered to the new inbox, confirmed received" | commit `0823b759`; `UNPUSHED_LEDGER.md` L1637-1650 |
| 30-Aug | before the first day of MSN: the logs "do not record recipient addresses at all", "ZERO alerts have reached either address", delivery is "unverified in BOTH directions" | `docs/audit/HANDOFF_30-Aug-2026_night.md` L26-37 |

- SR-S061 HISTORICAL, conflict: the last two rows contradict each other about whether a mail had arrived. The repository holds nothing that decides it. For the notifier's own route the baseline code does log the recipient after a success (TN L843); for the watcher it does not.

## 8. Defects that the old project had written down (HISTORICAL), and the code at the baseline (FACT)

- SR-S070: a later text or comment names the defect; the last column says what the code at the baseline does. The classification is left to the AUDIT.

| Defect, as written down | Where | Code at the baseline |
|---|---|---|
| MSN writes ACCEPTED although nothing was sent, because the e-mail function gives false and raises nothing: "it does NOT fix the grading" | commit `0823b759`, 29-Aug | unchanged (CM-S033) |
| "five stamp-before-send limiters" | commit `58035bfb`, 09-Aug; KSW L1505-1507 | unchanged (CS-S082) |
| a call of `send_warning`, which does not exist (N9-14) | the same commit | unchanged (CS-S042) |
| twelve more places that swallow an error of a send, and the watcher's Telegram way without any guard | the same commit | two of the twelve were converted the same day (MAIN L1545, `data/live_feed.py` L494; commit `37336bc5`), and the watcher (AW L419; commit `f62db55d`); places that write nothing remain (CS file, tables) |
| any severity word other than CRITICAL and ERROR falls into the quietest way; two places write `WARN` | `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L369-393 | unchanged (NS-S010; MAIN L2668; `scripts/gemini_log_review.py` L284) |
| the watcher takes CRITICAL when the word is missing | the same text, L391-393; `docs/audit/integrity_audit_2026.md` L3003 | unchanged (SW-S003) |
| three separate severity vocabularies: log line, alert, alert file (IA-P9-01) | `docs/audit/integrity_audit_2026.md` L2949-2968 | unchanged (SR-S006) |
| an ERROR alert during a Telegram outage reaches nobody (IA-P9-03 b) | the same text, L3000-3002 | unchanged (NS file, section 2) |
| mail errors other than a refused sign-in do not use the Telegram way | `docs/audit/monitoring_hardening_15jul2026.md` L146-147 | unchanged (SW-S027) |
| the job alert calls a correct job FAILED when its code 2 means that it has found differences (AD-2) | `docs/expected_alarms.md` L459 | unchanged (CM-S005) |
| the signal message stands before the order | commit `488e7e3f`, 25-Jul: "a QUEUED OPTION, not a todo" | unchanged (CS-S050, CS-S052) |
| the message of a placed order says "Smart TGT monitoring: ACTIVE" although that part never acted | `docs/audit/integrity_audit_2026.md` L2897 | text unchanged (OPL L861); the part is A11's |

- SR-S071 HISTORICAL, a decision reported in a legacy text: the second channel stays "a placeholder / provision for future use. No implementation now." (`docs/MASTER_PENDING_30-Jul-2026.md` L581). The settings agree: it is off (SYC L419-421).

## 9. Unknown

- SR-U01 UNKNOWN / NOT ESTABLISHED: what was sent, delivered or lost in any period. The repository holds no log, no alert file, no database and no mailbox.
- SR-U02 UNKNOWN / NOT ESTABLISHED: whether the declared removal and backup jobs ran (A16).
- SR-U03 UNKNOWN / NOT ESTABLISHED: whether the machine's service still had settings of its own for the token or targets, as the text of 03-Jul reports. A later text says that the file was gone on 05-Jul (`docs/audit/audit_05jul2026.md` L169).

## 10. Points for the AUDIT

- SR-P01: a table and two screens that present themselves as the alert record and hold nothing (SR-S010 to SR-S013; with A03 H-14).
- SR-P02: the alert state on the Controls page read from a key that does not exist (SR-S021; with A02 K-17).
- SR-P03: no way from an alert to its trade, order or signal, and no lasting record (SR-S002 to SR-S005), against the sources that ask for them.
- SR-P04: `.failed` files and the failed-alerts log, which no watching program looks at (SR-S031; SW-S063).
- SR-P05: the clock's alert step without a message (SR-S040; with A01 C30).
- SR-P06: the defects of section 8 that are unchanged at the baseline, as candidates for the label KNOWN DEFECT.
- SR-P07: the check of the settings: three mail names that no program tests (SR-S032).
