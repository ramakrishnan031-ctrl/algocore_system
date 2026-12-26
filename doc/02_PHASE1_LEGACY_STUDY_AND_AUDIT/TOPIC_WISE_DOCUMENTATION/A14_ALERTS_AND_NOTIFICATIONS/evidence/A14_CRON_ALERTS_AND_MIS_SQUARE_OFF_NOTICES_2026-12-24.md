# A14 evidence: alerts about scheduled jobs, and the notices of the MIS square-off

**Status:** APPROVED — evidence for the A14 STUDY, approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3); passed, with the STUDY, by ChatGPT's step-5 review (25-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A14 opening commit was verified (D-74). Approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged.
**Purpose and scope:** The two modules of A14 that sit between an event of another topic and the notifier: `alerts/cron_alerts.py`, which tells a person how a scheduled job ended, and `alerts/mis_squareoff_notifier.py`, which carries the critical states of the MIS square-off (question group 6 of the A14 opening direction, with parts of groups 2, 4 and 8). Nothing is judged here; the AUDIT compares it with the intended behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 24-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no messaging, mail, broker, machine or other service was contacted. The texts of legacy commits are quoted from the repository's history and are HISTORICAL.
**Related documents:** the A14 STUDY (`A14_STUDY_2026-12-24.md`); the other A14 evidence files; the approved records of A12 (square-off) and A16 (scheduled jobs); the Decision Register, D-07, D-12, D-21 and D-74; the Master System Investigation Index, entry A14.

## 0. Conventions

- Labels, statement prefixes, short names and placeholders are those of `A14_SEND_PATH_AND_SETTINGS_2026-12-24.md`, section 0. All lines are at `970aabf3`. Times are Indian time.

## 1. Alerts about scheduled jobs: CRA

- CM-S001 FACT: `alert_job_result` (CRA L60-117) has one caller, the end of a `HeartbeatTimer` made with `alert=True` (HBT L140-173). The job's heartbeat is written first (L147-154), then the alert is tried; an error of the alert is dropped (L170-171) and does not change the end of the job.
- CM-S002 FACT, ten scripts ask for it; times and criticality as declared in REG:

| Job | Place | Declared | Critical | FAILED gives | SUCCESS gives |
|---|---|---|---|---|---|
| `refresh_instruments` | `scripts/refresh_instruments.py` L435 | 09:00 Mon-Fri | yes | CRITICAL | INFO |
| `reconcile_positions` | `scripts/reconcile_positions.py` L443 | 15:45 Mon-Fri | yes | CRITICAL | INFO |
| `monitoring_canary` | `scripts/monitoring_canary.py` L332 | 08:20 daily | no | ERROR | nothing |
| `fetch_fno_ban` | `scripts/fetch_fno_ban.py` L367 | 08:35 Mon-Fri | no | ERROR | nothing |
| `fetch_daily_candles` | `scripts/fetch_daily_candles.py` L335 | 15:40 Mon-Fri | no | ERROR | nothing |
| `eod_cleanup` | `scripts/eod_cleanup.py` L313 | 15:50 Mon-Fri | no | ERROR | nothing |
| `generate_screened_csv` | `scripts/generate_screened_stocks_csv.py` L341 | 16:01 Mon-Fri | no | ERROR | nothing |
| `trade_journal` | `scripts/trade_journal.py` L169 | 16:10 Mon-Fri | no | ERROR | nothing |
| `compute_strategy_metrics` | `scripts/compute_strategy_metrics.py` L341 | 16:15 Mon-Fri | no | ERROR | nothing |
| `strategy_registry_officer` | `scripts/strategy_registry_officer.py` L295 | 16:22 Mon-Fri | no | ERROR | nothing |

- CM-S003 FACT, the rule (CRA L86-94): FAILED gives CRITICAL for a critical job and for a job whose criticality cannot be read, ERROR for the others; SUCCESS gives INFO for a critical job; SUCCESS of an unknown or not critical job, SKIPPED, PARTIAL and every other word give nothing. The reason for the two ways of treating "unknown" stands at L77-85.
- CM-S004 FACT: the criticality is read from REG at the moment of the alert, in the folder that the timer was given (`config` by default). An unreadable file or an unknown job gives "unknown" and a warning (CRA L34-57). None of the ten callers gives the criticality itself.
- CM-S005 FACT, what counts as FAILED: an exception that leaves the job's body (HBT L142-144) or a return code other than 0, which each of the ten scripts turns into the word (for example `scripts/reconcile_positions.py` L445-449). Python's own way to end a program is an exception too, so `--help` or a mistyped option that is read inside the timer's block also ends as FAILED with the job's alert (A16, JR-16). For `reconcile_positions` the code 2 means that differences to the broker were found and 1 that an error occurred (L428-434); both become FAILED and so CRITICAL.
- CM-S006 HISTORICAL: the old project had written this down as wrong and not repaired: "The job is behaving correctly; the SEVERITY MAPPING is wrong" (`docs/audit/eod_email_findings_06aug2026.md` section 2.5; `docs/expected_alarms.md` section 10, entry AD-2).
- CM-S007 FACT, the message: a sign, the account label, job name and status as title; job, status, start, end, duration and the job's own message as text; source module `cron:<job>` (CRA L96-115).
- CM-S008 FACT: the timer knows a second word, the functional status (HBT L127, L152), which says whether the job produced what it should. It is written into the heartbeat and not given to CRA (HBT L160-169). A job that ends with SUCCESS and `DEGRADED` or an empty result therefore gives no alert by this way. Its reader is the cron officer (A16).
- CM-S009 FACT: the notifier comes from `from_env` with the job's settings folder (CRA L111). When a variable is missing, CRA writes one INFO line and returns: no message and no alert file, also for a failed critical job (L112-114). In these jobs INFO lines have no output (NS-S033).
- CM-S010 FACT: the header of CRA promises for CRITICAL a "direct SMTP fallback (FIX-132)" (L7-8). A notifier of `from_env` has no e-mail route (NS-S005). What exists is the alert file, which the watcher mails, and Telegram.
- CM-S011 FACT: the result of the send is not looked at (L115). A failed ERROR leaves a line in the failed-alerts log, a failed CRITICAL also its alert file, a failed INFO nothing.
- CM-S012 FACT, what gives no alert by this way: a job that never starts; a process that is killed; and every job without `alert=True`. Of the nine jobs that REG calls critical, two are in the table; the other seven are `db_backup`, `analytics_backup`, `cron_officer_briefing`, `auto_refresh_token`, `eod_verify`, `eod_broker_reconcile` and `system_manager_eod`. What the cron officer reports about them is A16's; some send messages of their own (CS file).

## 2. The notices of the MIS square-off: purpose, wiring and times (MSN)

- CM-S020 FACT, purpose by its own text: MIS (A12) writes critical states into the log, and without MSN "nobody learns until someone next looks". MSN gives "a SAME-DAY response"; it does not intervene, cannot guarantee attention, and says that silence is no sign of health (L5-16, L37-42).
- CM-S021 FACT, wiring (MAIN L3343-3357, L3376-3378): MSN is built before MIS and gets two functions. The first calls the e-mail route inside MAIN's notifier directly (NS-S050 to NS-S052); the second calls the notifier's `send()` with INFO when the title contains `SELF_TEST` and CRITICAL otherwise. MIS gets MSN's `notify_critical` as its "critical sink" and the notifier itself as well.
- CM-S022 FACT, times: MSN builds its own times from the same settings as MIS (L161-172). With the committed values (SYC L59, L90-91, L96, L361) the first pass is at 15:03, the second at 15:06, the end at 15:09.
- CM-S023 FACT, the occasions:

| Occasion | When | Telegram word | Repeated |
|---|---|---|---|
| Self-test at the start (L230-254) | once per start, in its own thread | INFO | no, also not after a failure (L243-246) |
| Self-test before the pass (L209-228) | first look, every 5 s, from 15:01 until before 15:03 | INFO | once a day and process; the mark is set before the sending (L227-228) |
| Critical state of MIS (L290-310) | whenever MIS reports one | CRITICAL | without limit |

- CM-S024 FACT, the critical states: ten places in MIS (L453, L492, L773, L790, L819, L852, L907, L1230, L1242, L1255) with seven words: `BROKER_STATE_UNAVAILABLE`, `DEADLINE_BREACH_ANTICIPATED`, `CANCEL_FAILED`, `RECONCILIATION_UNKNOWN`, `EXIT_REJECTED`, `MIS_REMAINS`, `DEADLINE_BREACH`. MSN passes on every word. Its own list `CRITICAL_CONDITIONS` (L65-70) and its texts (L7-8, L327-328) name four; no production code uses the list.
- CM-S025 FACT, no notice: an exception that leaves a pass or the loop of MIS gives a CRITICAL log line only (MIS L354-355, L372-374, L406-407), and the states `PASS_1_ABANDONED_FOR_PASS_2` and `PASS_1_DEGRADED_TO_MARKET` an INFO line (L347, L1281).
- CM-S026 FACT, order inside MIS (L1295-1324): the log line first, then MSN in a guard of its own, then a second call to the notifier with the argument name `message`, which `send()` does not have, and without body and source module. That second call raises an error every time and leaves "notifier failed" in the log (A12, AM-02). MSN is therefore the only working way.
- CM-S027 FACT, what each word stands for and what MSN gets, by reading MIS (the decisions are A12's):

| Word | Raised when | Text passed | Lines | How often |
|---|---|---|---|---|
| `BROKER_STATE_UNAVAILABLE` | the broker's positions cannot be read at the start of a pass; the pass ends | pass, error | L453 | once a pass |
| `DEADLINE_BREACH_ANTICIPATED` | the time left is shorter than the estimate for the positions found; the pass goes on | pass, two times, number of symbols | L492 | once a pass |
| `CANCEL_FAILED` | what the first pass left at the broker is not settled; the protective orders cannot be read; a cancellation is not confirmed. No exit is placed for that symbol | pass, symbol, reason; in the last case what was restored | L773, L819, L852 | each symbol |
| `RECONCILIATION_UNKNOWN` | the position cannot be read again, before the second exit or after the exits | pass, symbol (only in the first case), error | L790, L1230 | each symbol; once a pass |
| `EXIT_REJECTED` | placing the exit order raises an error | pass, symbol, error, what was restored | L907 | each symbol |
| `MIS_REMAINS` | positions are open after the pass, before the cut-off | pass, number, symbols | L1242 | once a pass |
| `DEADLINE_BREACH` | the same at or after the cut-off; or flat, but only after the cut-off | pass, number, symbols; or a fixed text | L1242, L1255 | once a pass |

- CM-S028 FACT: MSN looks at no position and no order; a notice repeats the word and the text that MIS gave it. A pass that ends well gives no notice (MIS L1250-1256), so silence can mean that all is well or that the notice did not go out. Whether the square-off was done and right is in A12's records, not in a notice.

## 3. How MSN sends and what it writes down

- CM-S030 FACT: first the e-mail, then Telegram, each in a thread of its own and each waited for at most 5 seconds (L349-350, L371-412). After that the thread goes on alone: a message can still go out after its result was written down as `TIMEOUT`. The limits underneath are longer: 8 seconds for a Telegram send (NS-S023) and 15 seconds for each step of the mail exchange (NS-S026).
- CM-S031 FACT: MIS calls MSN in the thread of its pass (MIS L1308-1310). One critical state can therefore hold the pass for up to about 10 seconds, and a pass can report one state for each symbol. The text of `_send_bounded` speaks of one send and of a second pass of about 2 seconds in a budget of 120 seconds (L374-381). The effect on the square-off itself belongs to A12.
- CM-S032 FACT, "accepted": a channel counts as `ACCEPTED_BY_PROVIDER` when its function ends without raising an error (L384-393); what the function returns is not looked at. The e-mail function never raises: it answers false when the route is off, when a variable is missing and after every mail error (TN L801-813, L846-851). `send()` answers with a result object, also when no target was reached, and with success when the switch is off (NS-S012, NS-S016).
- CM-S033 FACT, what follows from it: an e-mail that was never tried and a Telegram message that was refused are both written down as accepted, and both together as `BOTH_ACCEPTED`. The ERROR line `F_NOTIFY_DEGRADED` (L362-368) can come only from the 5 seconds or from an unexpected error. The words `REJECTED` and `ATTEMPTED` are never set.
- CM-S034 HISTORICAL: the text of commit `0823b759` (29-Aug-2026) names this under "STILL OPEN, deliberately not fixed here": "F therefore records ACCEPTED_BY_PROVIDER even when nothing was sent." F is the old name of MSN. The file was not changed afterwards.
- CM-S035 FACT, the record: one INFO line `F_NOTIFY` for each notice with its number, occasion, time, number of the start, state and duration of each channel and the total (L124-135, L361). MAIN's log keeps these fields. The text of an error is kept in memory only: neither line has it.
- CM-S036 FACT: MSN keeps all notices and self-tests in lists (L184-185, L308-309, L335-336). No production code reads them, or asks whether MSN's thread is alive (L283-286); they end with the process. MSN has no function to stop its thread; its threads are daemon threads, so they do not hold the end of the program (L250-253, L274-275, L396-397; A01, C19).
- CM-S037 FACT, the number that joins the parts of one event (L111-116): MAIN passes none (L3377-3378), so each notice gets a new one (L344). It is in the log line and in no message, and MIS's own log line does not have it.

## 4. What a person receives

- CM-S040 FACT, for one critical state with everything in order and all variables set: an e-mail by the notifier's route; a Telegram message; and, because the second channel is a CRITICAL `send()`, an alert file and through it an e-mail of the watcher. When Telegram fails, `send()` tries the notifier's e-mail route again: one more e-mail with the same content.
- CM-S041 FACT, the text of the e-mail comes from TN (L815-822): the subject begins with "[CRITICAL]" and the text with "CRITICAL ALERT -- Telegram delivery failed". This is so for every notice, also for a self-test and also when Telegram works.
- CM-S042 FACT: with the switch off the Telegram half does nothing and answers success; the e-mail half still goes out (NS-S013).
- CM-S043 FACT: MSN has no calendar. On a weekend or holiday MAIN ends before it is built (MAIN L2098-2150). INTERPRETATION: in a process that stays up into such a day, the notice that the MIS pass is due at 15:03 (text: MSN L315-318) would go out although MIS does not run then (MIS L330-331); basis: MSN L209-228, and MAIN L1527-1556, where the service stays up while open positions need it.
- CM-S044 FACT, texts that name older times: MSN L30-34 (15:05, 15:07), L217-219 (15:05), L376-380 (15:12, a budget of 120 seconds); MAIN L3323-3327 (15:07, 15:10, 15:12). The settings were changed on 03-Sep-2026 by commit `5455ced3` (HISTORICAL).

## 5. Unknown

- CM-U01 UNKNOWN / NOT ESTABLISHED: whether a notice of MSN ever reached a person. Two legacy texts do not agree: `UNPUSHED_LEDGER.md` L1644-1648 says that "F's email channel" was proven on 29-Aug-2026 "with real sends received in the new inbox"; `docs/audit/HANDOFF_30-Aug-2026_night.md` L33-37 says that no alert had reached either address and that delivery was "unverified in BOTH directions". Both HISTORICAL.
- CM-U02 UNKNOWN / NOT ESTABLISHED: which notices were sent on the days on which MIS ran, and with which result. No log of these days is in the repository (compare A12, AM-12).
- CM-U03 UNKNOWN / NOT ESTABLISHED: which job alerts were sent and which arrived.

## 6. Points for the AUDIT

- CM-P01: "accepted" when nothing was sent; the degraded line that cannot come (CM-S032 to CM-S034).
- CM-P02: up to 10 seconds inside the pass for each critical state (CM-S030, CM-S031).
- CM-P03: an e-mail text that is not true for a self-test or a first alert (CM-S041), and three messages for one state (CM-S040).
- CM-P04: a self-test that is not repeated, whose result nobody reads and whose error text is lost (CM-S023, CM-S035, CM-S036).
- CM-P05: seven states against four in the texts, and failures of the pass itself without a notice (CM-S024, CM-S025).
- CM-P06: the number of an event that joins nothing (CM-S037).
- CM-P07: no calendar (CM-S043); older times in the texts (CM-S044).
- CM-P08: job alerts: the promised mail fallback, and no alert file when a variable is missing (CM-S009, CM-S010).
- CM-P09: a finding reported as a failure (CM-S005, CM-S006) and a functional failure that gives no alert (CM-S008); with A16.
- CM-P10: seven critical jobs outside this way (CM-S012); with A16.
