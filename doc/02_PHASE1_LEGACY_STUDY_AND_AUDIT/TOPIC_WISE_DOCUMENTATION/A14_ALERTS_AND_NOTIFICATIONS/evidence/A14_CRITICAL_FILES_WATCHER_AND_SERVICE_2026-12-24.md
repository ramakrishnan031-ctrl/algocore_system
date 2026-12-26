# A14 evidence: critical alert files, the alert watcher and its service

**Status:** APPROVED — evidence for the A14 STUDY, approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3); passed, with the STUDY, by ChatGPT's step-5 review (25-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A14 opening commit was verified (D-74). Approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged.
**Purpose and scope:** The file that stands for a CRITICAL alert or a report, the program that turns such files into e-mails, its service, and the files both leave behind (question groups 1, 4, 5, 6 and 8 of the A14 opening direction). Nothing is judged here; the AUDIT compares it with the intended behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 24-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no messaging, mail, broker, machine or other service was contacted. Two rules of the tools underneath are taken from their published documentation: how Python's thread pool ends (docs.python.org, `concurrent.futures`) and which end of a program the service manager answers with a restart (manpages.ubuntu.com, `systemd.service`); both read on 24-Dec-2026.
**Related documents:** the A14 STUDY (`A14_STUDY_2026-12-24.md`); the other A14 evidence files; the Decision Register, D-07, D-12, D-21 and D-74; the Master System Investigation Index, entry A14.

## 0. Conventions

- Labels, statement prefixes, short names and placeholders are those of `A14_SEND_PATH_AND_SETTINGS_2026-12-24.md`, section 0. All lines are at `970aabf3`. Values of settings are those of the committed files.

## 1. The alert file (question groups 1 and 6)

- SW-S001 FACT: `write_critical_sentinel` writes one file for each call: `critical_alert_<date>_<time>_<8 characters>.flag` in the folder given, `data_store` when none is given (CRT L52-58, L94-96, L116). It makes the folder when it is missing (L92). The text goes into a `.tmp` file, is forced to disk and is then renamed (L117-128).
- SW-S002 FACT, content: eight fields: identifier, time, title (120 characters), body, source module, context, name of the machine, process number (L98-107); and, only when given, a ready subject and, for another content type than plain text, the type, a plain text and an HTML text (L108-114). Required from the caller: title, body, source module.
- SW-S003 FACT: the file has no field for the severity. The watcher looks for `severity` inside `context` and takes CRITICAL when it is not there (AW L192, L253, L400). The notifier never puts it there (TN L472-476, L495-499), so its files are always CRITICAL; the direct writers differ (CS file).
- SW-S004 FACT, errors: every file error goes to the caller (L88-89). A value that JSON cannot hold raises a type error before anything is opened (L119-120). A failure after the opening leaves a `.tmp` file, which nothing removes.
- SW-S005 FACT: the default folder is relative to the current folder of the writing program; the watcher reads the folder named in its settings, relative to the project folder that its service sets (AW L501; AWU L16). A file reaches the watcher only when both are the same place.
- SW-S006 FACT, the states of a file are its endings: `.flag` waiting; `.delivered` after success; `.failed` with a `.reason` file beside it when the watcher gives up (L166-199). Only `.flag` files are listed, the oldest first (L135-147). A `.delivered` file says that the mail server, Telegram, or a switched-off notifier (SW-S037) took it, not that a person saw it.

## 2. The watcher: start, lock and loop (question group 5)

- SW-S010 FACT, arguments (AW L776-789): one pass (the default, also named `--once`), `--loop`, `--interval`, `--dry-run`, `--config`. The service starts it with `--loop` (AWU L24-25).
- SW-S011 FACT, order of a start: all eight configuration files are loaded and checked (L793-800; CFL L2441-2516), then the log file, then the lock, then the pass or the loop. An error in any of the eight files, or a missing holiday file of the year, ends the program with code 1 and a line on the error output. So the way of the alert e-mails needs the same valid configuration as the trading program at its next start.
- SW-S012 FACT, the lock (L84-137): a file with the process number. When that process exists, the program ends with code 0 and one log line (L808-810); when it does not, the file is replaced. The test asks only whether a process with that number exists, not whether it is a watcher. A process of another user raises a permission error that is not caught (L102-106), and the program ends with an error. Test and writing are two steps.
- SW-S013 INTERPRETATION: the lock file stays when the process is killed or the machine stops suddenly. At the next start its number can belong to another program: then the watcher ends with 0, and by the service's rule (SW-S050) it is not started again, or, for another user's process, it ends with an error five times and the service stays down. Basis: L100-137, L834-835, AWU L9-10, L32. Whether it happened is UNKNOWN.
- SW-S014 FACT, the loop (L746-773): one pass, a heartbeat file (off at the committed settings), a wait of 60 seconds that a stop signal ends at once. A signal during a pass takes effect after the pass (L820-826). Settings are read once, at the start. The branch that ends the loop for the code 2 (L764-766) is never reached, because a pass always returns 0 (L720-724).
- SW-S015 FACT, what ends the loop with an error: every exception that leaves a pass; neither the loop nor `main` catches one (L763, L812-835). The known cases are in SW-S040.

## 3. One pass (question groups 4 and 5)

- SW-S020 FACT, order (L487-724): counters of earlier tries; list of waiting files; state of the mail sign-in; reading of each file; sending; the way by Telegram after a refused sign-in, or the clearing of the marks; the counters.
- SW-S021 FACT: with no file waiting the pass logs one line and returns at once (L510-513). Marker, sign-in state and counters are not touched then.
- SW-S022 FACT: a file that cannot be read or is not JSON becomes `.failed` in the same pass (L535-544).
- SW-S023 FACT, up to three waiting files: one e-mail each, at the same time in worker threads (L615-624). More than three: one digest for all (L554-594; limit `alert_digest_threshold`).
- SW-S024 FACT, the single e-mail (L179-225): subject as given in the file, otherwise "[account label] <severity> — <title>"; body: the text, then severity, module, time, identifier and the context. The label is that of the primary account in `config/accounts.csv` (not opened), read once at the start, or the word UNKNOWN when it cannot be read (AW L72-75; `core/account_registry.py` L277-299). Name of the machine and process number are not shown. With content type HTML a plain text is required; without it a value error is raised (L200-204).
- SW-S025 FACT, the digest (L228-267): subject "[account label] CRITICAL — DIGEST: <n> alerts", for each file one line with severity, title and time and the first line of the body, 160 characters. Reports with an HTML text are treated the same way, so their content does not reach the reader; all files of the digest become `.delivered`.
- SW-S026 FACT, results of the sending:

| Result | Single e-mails | Digest |
|---|---|---|
| Accepted by the mail server | `.delivered`, counter removed (L641-644) | all `.delivered` (L589-594) |
| Sign-in refused | way of section 4 (L646-652) | way of section 4 (L596-600) |
| Other mail or network error | counter + 1; at 5 `.failed` (L654-670) | counter + 1 for every file; at 5 `.failed` (L602-614) |
| Not finished after 30 seconds | counter + 1; at 5 `.failed` (L677-696) | no such limit; the mail limits of 30 s per step apply |

- SW-S027 FACT: the two kinds of error in the table are classes of the watcher itself (L171-176), outside the project's list of error classes (A01, M-19). One try per pass and 60 seconds between passes: after five failed passes, by the numbers about four minutes and the length of the passes, a file is `.failed` for good. The way by Telegram is not used for these errors (L701). The text above the function promises it for "a DELIVERY failure" (L315-318), the comment at L698 for "a dead SMTP".
- SW-S028 FACT, the limit of 30 seconds (L45-50, L633-636, L677-687): it ends the waiting for the results, not the pass. The thread pool is left through a `with` block, and Python's documentation says that this waits until all threads are finished ("waiting as if `Executor.shutdown()` were called with *wait* set to `True`"). The pass therefore lasts until the mail library gives up by its own limit, 30 seconds for each step.
- SW-S029 FACT, a message that was sent can be sent again: (a) a thread that finishes after the 30 seconds has sent its mail while the file was counted as failed and stays `.flag`; (b) an error while saying goodbye to the mail server, after the message was accepted, counts as a mail error, for a single mail (L289-306) and for the digest (L586-587, L602); (c) in the digest, an error while renaming a file is logged as "SMTP error (digest)" and counted for all files (L590-603).

## 4. After a refused sign-in: the way by Telegram (question group 4)

- SW-S030 FACT, history in the code: until 15-Jul-2026 a refused sign-in ended the pass with 2 and the service started the program again and again (HISTORICAL, L313-318). Since then the pass goes on: the failure is counted, every waiting file is offered to Telegram, a marker is written, the counters are kept, the code is 0 (L698-724).
- SW-S031 FACT, pause of the mail way (L324-363): after the n-th refusal in a row the mail server is not tried for 60 seconds times 2 to the power n-1, at most 1,800 seconds. During the pause new files go to Telegram directly (L521-525, L701-710). Only refused sign-ins count; other errors cause no pause.
- SW-S032 FACT, the Telegram message (L388-436): a notifier of `from_env`, one message per file with title and the first 3,500 characters of the body, the file's severity when it is one of four words and CRITICAL otherwise (L421), through the recorder of DEL. The word `WARN` is not among the four, so a report of the cron officer or of pre-flight that carries it (NS-S010) goes out as CRITICAL on this way. A success makes the file `.delivered`.
- SW-S033 FACT: when the token or the target is not set there is no notifier; the files stay `.flag` and are tried in the next pass (L391-392). Files that Telegram does not take also stay, without a counter and without an end.
- SW-S034 FACT, the marker `alert_watcher_degraded.json` (L439-455): reason, time, number sent by Telegram, number left. Its field `since` is the time of the latest such pass, not the beginning. It is removed in the first pass that has a waiting file and no refused sign-in (L711-715, L510-513). After the mail works again it therefore stays until the next alert.
- SW-S035 FACT: that same branch also runs after a pass that failed with another mail or network error, and then removes the marker and the state too; its comment says "Email healthy this pass (or nothing to send)" (L711-715).
- SW-S036 FACT, two programs read the marker: the monitoring canary, which then counts its path as failed (`scripts/monitoring_canary.py` L113-122), and the deployment test, as a warning that never stops (`scripts/deploy_assert.py` L70-75). Both test only whether the file exists. The comments at AW L409-411 and L441-442 name the cron officer as a reader. Its function for this line (OFF L154-170) is called only from `build_eod_summary` (OFF L208-266, call at L262), which only tests call (A16, CW-01); the report that the officer really sends does not read the marker (OFF L682-745).
- SW-S037 FACT, with the switch off: `from_env` still returns a notifier, whose `send()` answers success without sending (NS-S012). The watcher takes this as delivered and renames the file (L419-431). The text of L376-379 says that a disabled Telegram leaves the file for the next pass.
- SW-S038 FACT, `--dry-run` (L546-548, L701-715): no e-mail. During a pause of the mail way it still sends by Telegram and renames files; otherwise it removes marker and state.

## 5. Errors that end the watcher

- SW-S040 FACT, by reading:

| Case | Error | Where it leaves |
|---|---|---|
| The variable of the mail password is empty | value error of `resolved_password()` (CFL L935-949), after the connection is made | single: L295, L641; digest: L582 |
| An HTML file without a plain text | value error (L200-204) | L641 |
| A file whose JSON is not an object, or whose `context` is null | attribute error (L192, L253, L400, L562) | single: L641; digest: L562 (not an object), L568 (`context` null); way by Telegram: L400 |
| Renaming a delivered file fails | file error, single way only | L642 |
| The marker cannot be removed, or the file of the counters cannot be written | file error (L153-158, L454-455) | L715, L719 |
| The counters or the sign-in state are JSON but not an object (the program itself writes only objects) | attribute or type error (L148, L335) | L354, L592-L718 |
| The folder of the alert files cannot be listed, or a file is gone while the list is made | file error (CRT L142-147) | L510, L705, L718 |
| The mail server has refused 1,025 sign-ins in a row (by the pauses of SW-S031 at least 21 days) | the calculation of the pause gets a number that is too large (L362; the arithmetic was repeated with own numbers, without the legacy code) | L521, at each start with a waiting file |

  The comment at L290-294 says of the first case that the outer clauses turn it into a mail error; they catch mail errors and file errors only (L301-306).
- SW-S041 FACT: after such an error the counters and the marks are not written, the lock is removed, the program ends with code 1, and the service starts it again after 10 seconds. If the cause is still there, the service stays in the state `failed` after five starts within 300 seconds (AWU L6-10, L32-33). From then on no waiting file is sent until the service is started again, by a person or by the pre-flight check (SW-S056); with the cause still there it then ends in the same way. One bad file is enough, and it holds up all others. Mails of other files that went out in the same pass can still be unmarked when the error leaves the loop over the results (L637-641); they are then sent again at each new start. The error at L715 or L719 comes after the sending: the sent files are marked by then, a start with no waiting file goes on normally (L510-513), and the limit of five tries does not work while the counters cannot be written.
- SW-S042 FACT: the only writer of alert files in the repository is CRT, which always writes an object and never a null `context` (CRT L98-107). An HTML file without a plain text can come from a caller; the two callers that write HTML files give a plain text (OFF L845-850; `scripts/preflight/deliver.py` L78-87).

## 6. The service (question group 5)

- SW-S050 FACT, AWU (45 lines):

| Subject | Declaration | Lines |
|---|---|---|
| Kind and program | simple; the watcher with `--loop` | L13, L24-25 |
| Account, folder, environment | one ordinary account of the machine, the project folder, the environment file of the project, named without the sign that would make it optional | L14-18 |
| Order | after the network is up; no tie to the trading program | L3-4 |
| Restart | on failure, after 10 s; at most 5 starts in 300 s | L9-10, L32-33 |
| Stop | the interrupt signal, then 35 s | L27, L30 |
| Output | the machine's journal | L35-37 |
| Protection | no new rights, system folders read-only, own temporary folder | L39-42 |
| Start with the machine | yes, when enabled | L44-45 |

- SW-S051 FACT: "on failure" means a code other than 0, a signal or a time limit; the documentation of the service manager counts code 0 as a clean end. The watcher ends with 0 when another process holds its lock (SW-S012) and after a stop signal; it is then not started again. A start without the environment file does not reach the program, so the alert e-mails are down as well; what follows from it for this and the other units stands in A17's record UN-02.
- SW-S052 FACT, stop: 35 seconds are meant to cover one batch of 30 (L28-30). A pass can take longer: single mails and the digest have 30 seconds for each step (SW-S028), and the way by Telegram has up to 8 seconds and more for each file (NS-S023, NS-S024). INTERPRETATION: a stop during such a pass can end with a kill, and the lock file then remains (SW-S013).
- SW-S053 FACT, history (L5-8, HISTORICAL): before 16-Jul-2026 the program ran one pass and was started again every 10 seconds, more than 101,570 times. The present form came with commit `27945413`.
- SW-S054 FACT, boundary with A16: the watcher has no line in the crontab and no entry in the job registry. A16's registry holds only the daily removal of delivered files (REG L82-96; CRON L30-31). AW L6-7 and the locked decisions still speak of a timer.
- SW-S055 FACT, boundary with A17: `deploy/install_vm_services.sh` copies and enables the unit and does not start it: "start manually when ready" (L20, L31, L65). The records on the installer and the other units are A17's (its AUDIT, group UN; the installer is UN-04). Whether the committed unit was the installed one is UNKNOWN.
- SW-S056 FACT, who looks at the service: pre-flight asks its state on trading days at 08:30 (declared) and tries to start it when it is not active (`scripts/preflight/checks/services.py` L85-94; A20); the monitoring canary compares the number of restarts once a day (A15); the dashboard shows its state (`ops_dashboard/backend/config/gui_config.yaml` L52-58).
- SW-S057 FACT: AWU L7-8 says that the state `failed` is "LOUD, surfaced by the monitoring canary". The canary's test knows two signs: the word `auto-restart`, and a rise by three or more restarts at a rate above 6 an hour since its last run (`scripts/monitoring_canary.py` L198-218). A service that is `failed` after five quick starts has risen by about five in a day, which is below that rate, so this test calls it stable.

## 7. The log and the state files (question group 8)

- SW-S060 FACT, the log (L462-480): plain text without the added fields, in `logs/alert_watcher_<date>.log`. The date is that of the start of the process, so a watcher that runs for weeks writes into one file; the text at L469-471 says so for the loop. The records of the notifier and of DEL in it are the bare words `alert_send` and `alert_send_caller`.
- SW-S061 FACT: each pass without a waiting file writes one line, about 1,440 a day at 60 seconds.
- SW-S062 FACT, the files:

| File (folder `data_store` unless named) | Written by | Read by | Removed by |
|---|---|---|---|
| `critical_alert_<id>.flag` | CRT | AW; counted by pre-flight (above 50: warning), the canary (above 20), the evening report (any), the dashboard | becomes `.delivered` or `.failed` |
| `.delivered` | AW | no program | declared job, daily 02:05, after 7 days |
| `.failed`, `.reason` | AW | no program | nobody |
| `.tmp` left behind | CRT, AW | no program | nobody |
| `alert_watcher_attempts.json` | AW | AW | entries of files that are no longer waiting are dropped |
| `alert_watcher_smtp_state.json` | AW | AW | set to zero after a pass without a refusal |
| `alert_watcher_degraded.json` | AW | SW-S036 | AW (SW-S034) |
| `alert_watcher.lock` | AW | AW | AW at its end |
| `logs/alert_watcher_<date>.log` | AW | no program evaluates it; the dashboard's log page can show the end of any file of `logs` | newest 7 dates kept (`scripts/output_retention.py` L111-114); files unchanged for 30 days (REG L8-21); earlier when the disk is nearly full (SR-S007) |
| `logs/failed_alerts.log` | TN | the dashboard shows its end | whole file when unchanged for 30 days (REG L8-21), or earlier when the disk is nearly full (SR-S007) |

  Places of the counts: `scripts/preflight/checks/recovery.py` L91-108; `scripts/monitoring_canary.py` L113-122; `scripts/system_manager.py` L480-486; `ops_dashboard/backend/readers/host_reader.py` L356-369.
- SW-S063 FACT: `.failed` files are the end state of alerts that were never delivered by e-mail. A search of the production code finds no program that lists, counts, sends again or removes them, and none that tells a person about them. The watcher's own log has an ERROR line "Abandoned" only for mail and network errors of the single way (L661-668). For the digest (L609-614) and for the limit of 30 seconds (L688-696) no line says that a file was given up.
- SW-S064 FACT: the heartbeat of the loop exists in the code (L731-743) and is switched off, because its path is not set (CFL L1109). A watcher that hangs is therefore seen only through waiting files.

## 8. Unknown

- SW-U01 UNKNOWN / NOT ESTABLISHED: whether the committed unit was installed and running at the baseline, since when, and with how many restarts.
- SW-U02 UNKNOWN / NOT ESTABLISHED: which alert files existed, how many became `.failed`, and whether a sent mail reached its reader. The repository holds no such file.
- SW-U03 UNKNOWN / NOT ESTABLISHED: how long passes took and whether any of the cases of sections 3 to 6 occurred.

## 9. Points for the AUDIT

- SW-P01: errors that end the watcher, five starts, then silence (SW-S040, SW-S041); the comment at L290-294, and the text at CFL L936-938 that promises the error at the start (NS-S073).
- SW-P02: mail or network errors lead to `.failed` in minutes, without the way by Telegram, and nobody sees `.failed` files (SW-S027, SW-S063).
- SW-P03: the switch off makes files `.delivered` (SW-S037).
- SW-P04: the lock (SW-S012, SW-S013) and an end with 0 that is not restarted (SW-S051).
- SW-P05: marker and state: cleared after another error, kept after recovery, `since` (SW-S034, SW-S035).
- SW-P06: the 30-second limit that does not hold, the stop limit built on it, and mails sent twice (SW-S028, SW-S029, SW-S052).
- SW-P07: the digest: reports without their content, one error for all files, no limit (SW-S025, SW-S026).
- SW-P08: CRITICAL as the assumed severity of every file without one (SW-S003), and of a `WARN` report on the way by Telegram (SW-S032).
- SW-P09: the watcher needs all eight configuration files (SW-S011).
- SW-P10: a failed service that the canary calls stable; no heartbeat (SW-S057, SW-S064).
- SW-P11: `--dry-run` that sends and changes marks (SW-S038).
- SW-P12: texts that no longer fit: timer, exit code 2, subject form, log name (AW L5-30, L494-495, L756-760; SW-S014, SW-S054); CRT L10-22, which calls the file a pure writer that never reads or changes existing files, while L135-199 list, read and rename them.
