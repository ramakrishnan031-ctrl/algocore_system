# A14 evidence: the send path, the severity tiers, the records of a send, and the alert settings

**Status:** APPROVED — evidence for the A14 STUDY, approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3); passed, with the STUDY, by ChatGPT's step-5 review (25-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A14 opening commit was verified (D-74). Approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged.
**Purpose and scope:** How an alert leaves a program: the notifier and the three ways in which it is made, the tiers, the time limits and retries, what is written down about a send, the form of a message, the e-mail route inside the notifier, the record of `alerts/delivery.py`, and the alert settings (question groups 1, 2, 3, 4 and 8 of the A14 opening direction). Nothing is judged here; the AUDIT compares it with the intended behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 24-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no messaging, mail, broker, machine or other service was contacted. One rule of a library is taken from the published text of the version that the baseline names (NS-S024), one from the documentation of the Telegram interface as a library's pages quote it (NS-S027).
**Related documents:** the A14 STUDY (`A14_STUDY_2026-12-24.md`); the other A14 evidence files; the Decision Register, D-07, D-12, D-21 and D-74; the Master System Investigation Index, entry A14.

## 0. Conventions for all A14 evidence files

- Labels: FACT, UNKNOWN / NOT ESTABLISHED, INTERPRETATION, HISTORICAL, OPEN QUESTION. A STUDY classifies nothing as ISSUE or MATCH, and the label KNOWN DEFECT is left to the AUDIT (the STUDY, section 1.7).
- Statement prefixes: NS (this file), SW (critical files, watcher and service), CM (cron alerts and MIS square-off notices), CS (alert call sites in other topics), SR (stored traces, readers, history, legacy texts), FI (file inventory), PI (inherited items). S is a statement, U an UNKNOWN, P a point for the AUDIT.
- Short names of A14's files: TN `alerts/telegram_notifier.py`; CRT `alerts/critical.py`; DEL `alerts/delivery.py`; CRA `alerts/cron_alerts.py`; MSN `alerts/mis_squareoff_notifier.py`; AW `scripts/alert_watcher.py`; AWU `deploy/systemd/alert-watcher.service`; INI `alerts/__init__.py`.
- Short names of files of other topics: MAIN `main.py`; CFL `core/config_loader.py`; SYC `config/system_config.yaml`; LOG `core/logger.py`; TMA `core/time_authority.py`; ACR `core/account_registry.py`; SCH `core/schema.sql`; KSW `capital/kill_switch.py`; MIS `orders/mis_autosquareoff.py`; MST `core/mis_squareoff_timing.py`; OPL `orders/order_placer.py`; ORR `orders/order_reconciler.py`; OFF `scripts/cron_officer.py`; HBT `utils/cron_heartbeat.py`; REG `config/cron_registry.yaml`; CRON `deploy/cron/trading-system.cron`. Other files are named by their path.
- "Notifier" is an object of the class `TelegramNotifier`. "Alert file" is a `critical_alert_<id>.flag` file; the code calls it a sentinel. "The watcher" is AW when it runs. "Target" is a Telegram chat. "The switch" is the setting `alerts.telegram.enabled`. "The machine" is the production server.
- Values that identify a person or a destination are replaced: `[EMAIL ADDRESS REDACTED]`, `[TELEGRAM CHAT ID REDACTED]`, `[RECIPIENT REDACTED]`. Credentials appear by the name of their variable only (D-07). All lines are at `970aabf3`.

## 1. The notifier and how it is made (question groups 1 and 3)

- NS-S001 FACT: TN holds five parts: a limiter (L109-153), the description of a target (L160-165), the result of a send (L172-180), the class `TelegramNotifier` (L187-851) and the text of a message (L55-78, L858-914). It sends each message itself, in the thread of the caller; it has no queue, no thread and no schedule of its own, and no memory of earlier messages: an equal message is sent again each time.
- NS-S002 FACT, constructor (L196-264): it refuses an empty token and a missing target (L229-232), makes the folder of the failed-alerts log (L264), and has defaults for every other value: 5 seconds per request, 3 retries, 2.0 seconds between tries, 20 requests a minute, 8.0 seconds for one whole send, switch on.
- NS-S003 FACT, three ways to make one, by a search over the production code: the constructor directly, once, in MAIN (L2628-2642); `from_env` (TN L270-297), called at 30 places in other topics' files and at 2 in A14's own (CRA L111, AW L382); `from_config` (L299-311), called at one place (`scripts/check_cron_drift.py` L206), which only calls `from_env` with the folder given. One shell script calls `from_env` through an inline program (`deploy/token_watcher.sh` L73-90).
- NS-S004 FACT, MAIN's notifier takes everything from the validated settings: the name of the token's variable, the list of targets with their variables, both paths, all limits, the switch and the settings of the e-mail route (MAIN L2617-2642). It is made once at the start and given to the other parts of the program. A change of a setting has no effect before the next start.
- NS-S005 FACT, `from_env` takes less: the two fixed names `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHANNEL_PRIMARY` from the environment, and from the settings file the switch only (L288-297). It returns nothing when either variable is empty (L290-291). Every other value is the constructor's default, and there is no e-mail route. It gives the target as a direct identifier, the form that TN itself calls "legacy" (L217, L294, L634-641). It reads `system_config.yaml` by itself, without the project's validation, in the folder `config` relative to the current folder unless another is given (L81-102).
- NS-S006 FACT: when that file is missing, unreadable or has no such key, the switch counts as on (L85-87, L101-102: "FAIL-OPEN").
- NS-S007 FACT, difference between the two at the committed settings:

| Value | MAIN's notifier | A notifier of `from_env` |
|---|---|---|
| Token | the variable named in `bot_token_env` | `TELEGRAM_BOT_TOKEN`, fixed |
| Targets | every channel with `enabled: true` | `TELEGRAM_CHANNEL_PRIMARY`, fixed |
| Switch | validated settings, read at the start | read at each construction, "on" after any error |
| Retries, waiting time, rate, whole-send limit | settings (3; 2.0 s; 20; 8 s) | defaults with the same values |
| Failed-alerts log, folder of the alert files | settings | the same relative paths, fixed |
| E-mail route of section 6 | present | absent |

- NS-S008 FACT: when a target's variable is not set, MAIN's notifier logs a warning for each send and goes on (TN L622-628). When the token's variable is not set, the construction in MAIN ends with an error (MAIN L2629); before that the start check names the token as required (MAIN L227-232; A01 C12). No start check of the trading program names a target variable or the variable of the watcher's mail password (NS-S074).

## 2. Severity tiers (question group 2)

- NS-S010 FACT: the tier is chosen by the exact word: `CRITICAL`, `ERROR`, and everything else (L386-393). "critical" in small letters, `HIGH`, `WARN` and any other word take the third way. No list of permitted words exists and no unknown word is reported. The words in the production calls are CRITICAL, ERROR, WARNING, WARN and INFO; `WARN` stands at MAIN L2668 and `scripts/gemini_log_review.py` L284, and the reports of the cron officer and of pre-flight can carry it as a computed word (OFF L637, L670; `scripts/preflight/report.py` L99-105).
- NS-S011 FACT, what each tier does (L450-591):

| Tier | Before the request | When a target was not reached | An unexpected error inside |
|---|---|---|---|
| CRITICAL | writes the alert file (unless `write_sentinel=False`) | a line in the failed-alerts log; the e-mail route when no target was reached | leaves `send()`, except a file error of the alert file |
| ERROR | nothing | a line in the failed-alerts log | leaves `send()` |
| INFO, WARNING, others | nothing | nothing; the message is dropped | swallowed (L580-584) |

- NS-S012 FACT, the switch: it is the first test of `send()` (L375-382). When it is off nothing happens for any tier: no alert file, no request, no line in the failed-alerts log; one log line and one audit line are written, and the result says success. The e-mail that the watcher would send for a CRITICAL alert is then gone too, because its file is not written.
- NS-S013 FACT, what does not pass the switch: every direct use of CRT (CS file), the holiday message of MAIN, which makes its own request (MAIN L264-285), and the e-mail half of MSN's notices, which calls the notifier's private e-mail function without passing `send()` (MAIN L3346-3347; TN L797-803). TN L284-285 and CRA L19-21 say that the switch silences all alerts "with no exceptions", "no Telegram, no sentinel, no email".
- NS-S014 FACT, CRITICAL, order (L491-531): alert file; request to each target; failed-alerts line when any target failed; e-mail route when there was a failure and no success. A file error while writing the alert file is logged and the request is still made (L500-502). Any other error there is not caught: a value in `context` that JSON cannot hold raises a type error (CRT L119), and then neither the file nor the request happens. One notifier call of the repository gives a `context` (ORR L3924).
- NS-S015 FACT: `write_sentinel=False` leaves out the alert file and the e-mail route (L460-464, L493, L522). It is used where the caller writes its own alert file, or where the file already exists (AW L425).
- NS-S016 FACT, "success" (L525-531, L559-565, L586-591): at least one target accepted the message. For a CRITICAL alert it says nothing about the alert file: with the file written and Telegram down the result is failure. For a switched-off notifier it is success with an empty list of targets.
- NS-S017 FACT, nothing to send to: with no enabled channel, or with the target's variable unset, both lists stay empty. The result is failure, but the test whether a target failed is not met (L508, L522, L548): no failed-alerts line for ERROR or CRITICAL and no e-mail route. An ERROR alert then leaves the audit line, and the warning of NS-S008 when the variable is unset; a CRITICAL alert also its file.
- NS-S018 FACT: one notifier method exists for each of three shortcuts: `send_alert` (default WARNING), `send_critical`, `send_info` (L317-342). There is no `send_warning` and no `send_error`; one caller uses the first of these names (CS file). In `send_alert` the word stands in a parameter named `level`, in `send()` in `severity`.
- NS-S019 FACT, by a word search and by reading: no A14 file asks for, waits for or stores a person's acknowledgement, and none repeats or raises an alert because nobody has reacted. The step from one channel to the next follows the result of a send only. The word "escalate" in CRA (L13, L41-42) means the higher tier for a job alert.

## 3. Time limits, retries and the limiter (question group 4)

- NS-S020 FACT, the request: a POST with the target, the text and the format word HTML to the address of the Telegram interface, into which the token is put (L50, L672-673, L707).
- NS-S021 FACT, what follows each answer (L677-758):

| Answer | Action | Log record |
|---|---|---|
| 200 | delivered; the answer's text is not read | none here |
| time limit reached | next try after 2.0 s, at most 4 tries | none; after the last try none |
| other request error (no connection, name not found) | ends at once, no second try | none |
| 429 | waits, at most 5 s; next try, at most 4 | only when the header is not a number |
| 500 and above | next try after 2.0 s, at most 4 | none; after the last try none |
| every other code | ends at once | ERROR `telegram.4xx_permanent_failure` with code and 500 characters of the answer |

- NS-S022 FACT: "3 retries" means up to four requests (L709-713, L733-736, L738-743). The waiting time is the same each time; the header of TN still names 0.5 s and 1 s, one single retry after 429 and a limit named `max_retries` (L19-21; compare L660-661).
- NS-S023 FACT, one limit for a whole send (L612-615, L663-668): 8 seconds at the committed settings, shared by all targets, covering the wait for the limiter, the requests and the waits between tries. When it is over, a warning is logged and the message is given up. The settings file says that this allows two tries against an address that does not answer: 5 s, a wait of 2 s, then 1 s (SYC L403-405).
- NS-S024 FACT, what the limit does not hold: the writing of the alert file with its forced write to disk (before), the failed-alerts line and the e-mail route (after). Inside a request the remaining time is given to the library as one number (L704, L707); by the library's own text (requests 2.33.1, the version of `requirements.txt` L9, `adapters.py`) one number is the limit for the connection and again for each wait for data. INTERPRETATION: a single request can therefore last longer than the remaining time, and the search for the address's number is not covered; basis: that library text and L696-707.
- NS-S025 FACT, the limiter (L109-153, L687): at most 20 requests in any 60 seconds for one notifier object. It counts requests, not messages, so repeated tries use it up. When it is full the caller waits, looking twice a second, until a place is free or the 8 seconds are over; then a warning is logged and the message is given up. It knows no tiers: a CRITICAL waits behind earlier INFO messages. Each process, and each notifier inside it, has its own count.
- NS-S026 FACT, the e-mail route is one more wait for the caller: up to 15 seconds for each step of the mail exchange (L834-839).
- NS-S027 FACT: after a 429 the code reads the header `Retry-After` and takes 30 when it is absent, then waits at most 5 seconds (L720-732). The documentation of the interface, as a library's page quotes it, gives the waiting time as `retry_after` in the answer's own text ("In case of exceeding flood control, the number of seconds left to wait before the request can be repeated"; docs.aiogram.dev, page ResponseParameters, read on 24-Dec-2026). TN does not read that text.
- NS-S028 FACT: `send()` returns when the message is delivered or given up. In the trading program the callers are its working threads; which of them send before they act is in the CS file. How long sends took on the machine is UNKNOWN (NS-U02).

## 4. What is written down about a send (question group 8)

- NS-S030 FACT, the audit line (`_audit_send`, L398-444): one INFO record `alert_send` for each `send()` that ends normally, with severity, source module, the title (120 characters), outcome, the targets reached and not reached by their chat identifiers, and whether an alert file and a failed-alerts line were written. The outcomes are `delivered`, `failed`, `suppressed` (paper mode) and `suppressed_disabled` (switch off).
- NS-S031 FACT: for a CRITICAL alert the field `failed_log_written` is always false, because the CRITICAL way does not put the answer of the write into the result (L508-517, L525-531).
- NS-S032 FACT: the line has no alert identifier, no trade, order or signal identifier and no path of the alert file. The link from an alert to its event is the title, the source module and the time.
- NS-S033 FACT, where the line goes: only MAIN calls the project's logging set-up (MAIN L2178), which writes it with all fields to `logs/system_<date>.log` (LOG L179-219, L399-402). The other programs that make a notifier either call Python's simple set-up with a format that prints the message only (`ops/control_tower/runner.py` L92, `scripts/security_monitor.py` L1347, `scripts/copy_gate.py` L355 and others) or none at all. In the first case the line is the bare word `alert_send`; in the second it is not written, and warnings and errors appear as bare words without their fields. AW has a set-up of its own, also without fields (SW file). So the record of who sent what with which result exists for the trading program only.
- NS-S034 FACT, `logs/failed_alerts.log` (`_write_failed_log`, L764-791): one JSON line with time, severity, title, text, source module, context, the words "failed to deliver to" with the identifiers, and all targets tried. A file error while writing is swallowed and gives false. No program sends these alerts again (SR file).
- NS-S035 FACT, the reason of a failure is kept only for an answer with a code other than 200, 429 or 5xx, for the end of the 8 seconds and for a full limiter. For a refused connection, an unknown address, or the last try after 429, 5xx or a time limit no reason is written anywhere; the failed-alerts line names the target, not the cause (L515, L555, L714-715).
- NS-S036 FACT, a failed INFO or WARNING: in the trading program the audit line says `failed`; the text of the message is not kept. In the other programs A14's code leaves nothing (NS-S033); a line that the caller writes itself can remain.

## 5. The form of a message (question group 2)

- NS-S040 FACT: a message needs severity, title, body and source module; `context` and `write_sentinel` can be left out (L348-356). A call without one of the four, or with another name, raises a type error before anything is written (cases in the CS file).
- NS-S041 FACT, the text (L858-890): `[<severity>] <title>`, the source module, the time in India, the body, and the context as lines "key: value". Title, module, body and context are made safe for HTML; the severity word is not. A title or body that is not text raises an error at this place.
- NS-S042 FACT, the shortcuts give fixed titles: "[WARNING] Alert", "CRITICAL Alert", "Info", with the source module "script" (L317-342). The header then reads "[WARNING] [WARNING] Alert", and neither job nor program is named in it.
- NS-S043 FACT, length: 4,096 characters, counted before sending (L51, L892-912). The body is cut first, at a place that does not split a mark or a coded character, and the words "...[truncated]" follow. The whole text is cut only when it is still too long. The alert file holds the full body (CRT L102) but only 120 characters of the title.
- NS-S044 FACT, the entry points with what must be given and what can be left out: `send()` (L348-356): severity, title, body, source module; `context`, `write_sentinel`. `send_alert`, `send_critical`, `send_info` (L317-342): the text; for the first the word `level`. `send_alert_recorded` (DEL L74-83): notifier (or none), logger, severity, title, body, source module; further values are passed on to `send()` (AW L425 gives `write_sentinel`). `write_critical_sentinel` (CRT L52-63): title, body, source module; `context`, folder, subject, content type, plain text, HTML text. `alert_job_result` (CRA L60-70): job, status; times, duration, message, criticality, settings folder. `notify_critical` (MSN L290-292): state, detail; the number of the event.

## 6. The e-mail route inside the notifier (question groups 3 and 4)

- NS-S050 FACT, when: a CRITICAL alert, with alert file, for which every tried target failed (L519-523). It then sends one e-mail with "[CRITICAL]" and the title as subject and a text that begins "CRITICAL ALERT -- Telegram delivery failed" (L815-822).
- NS-S051 FACT, conditions: settings given and `enabled` (L801-803); sender, password and recipient from the three variables whose names stand in the settings: `ALERT_EMAIL_USER`, `ALERT_EMAIL_PASSWORD`, `ALERT_EMAIL_TO` (L805-807; SYC L441-447). When one is empty, a warning `email_fallback.missing_credentials` and false (L809-813). Any error of the mail exchange: an ERROR record and false (L846-851). It never raises.
- NS-S052 FACT, who can use it: MAIN's notifier only (NS-S005). The same alert file is also sent by the watcher, so with all variables set one CRITICAL alert would give two e-mails.
- NS-S053 HISTORICAL: the comment in the settings file, dated 25-Jul-2026, says that this route "IS INERT IN PRODUCTION", because the three variables are absent on the machine, that the warning had been logged seven times, and that `enabled: true` was left on purpose (SYC L425-440). The text of commit `0823b759` of 29-Aug-2026 says the opposite for its own day: the three variables were added on the machine and one e-mail by this route arrived. The comment in the settings file was not changed. Which state held at the baseline is UNKNOWN (NS-U01).
- NS-S054 FACT: MSN calls the same function directly for its notices (MAIN L3346-3347), also for a self-test and also when Telegram works; the text then still says that the Telegram delivery failed (CM file).

## 7. The record of `alerts/delivery.py` (question groups 1 and 8)

- NS-S060 FACT: `send_alert_recorded` calls the notifier's `send()`, lets no error out and always writes one record `alert_send_caller` with outcome, severity, source module and title (DEL L74-125). The record is an ERROR line when the notifier raised an error or reported no success, and an INFO line otherwise (L97, L109, L120). It returns true when the notifier reported success. The words are `delivered`, `failed` and `suppressed` (no notifier given).
- NS-S061 FACT, its purpose by its own text: a safety action must never depend on a notification, and a failed notification must always stay visible (L3-23). It adds a record, not a new way to send (L29-30).
- NS-S062 FACT: seven places use it: KSW L1508, OPL L4010, MAIN L1434, L1459 and L1545, `data/live_feed.py` L494 and AW L419. The live feed is never given a notifier, so its place only writes the record `suppressed` (CS-S040). The text of DEL names the first two only ("PHASE 0 CONVERTS TWO SITES ONLY", L32-37). The other callers of the CS file keep their own handler or none.
- NS-S063 FACT: for a switched-off notifier the caller's record says `delivered` (the result is success), while the notifier's own line for the same send says `suppressed_disabled` (TN L379-381; DEL L119-124). DEL L43-45 says that both use the same three words; TN has a fourth.

## 8. The settings (question group 3)

- NS-S070 FACT, the section `alerts` of SYC (L379-463), checked by models of CFL (L884-1123) that refuse unknown keys:

| Key | Value at the baseline | Read by |
|---|---|---|
| `failed_alerts_log_path`, `sentinel_dir` | `logs/failed_alerts.log`, `data_store` | MAIN; AW (folder) |
| `watcher_max_attempts`, `alert_digest_threshold` | 5, 3 | AW |
| `watcher_lock_path`, `watcher_log_path` | `data_store/alert_watcher.lock`, `logs/alert_watcher.log` | AW |
| `watcher_interval_sec`, `watcher_heartbeat_path` | not in the file: 60, none (CFL L1108-1109) | AW |
| `respawn_restart_delta_threshold`, `respawn_rate_per_hour_threshold` | not in the file: 3, 6.0 (CFL L1112-1113) | `scripts/monitoring_canary.py` L270-271 (A15) |
| `telegram.enabled` | true | MAIN; `from_env` |
| `telegram.bot_token_env` | `TELEGRAM_BOT_TOKEN` | MAIN |
| `telegram.max_retries`, `retry_backoff_seconds`, `rate_limit_per_minute`, `send_deadline_seconds` | 3, 2.0, 20, 8 | MAIN |
| `telegram.channels` | `TELEGRAM_CHANNEL_PRIMARY` on, `TELEGRAM_CHANNEL_SECONDARY` off | MAIN |
| `telegram.telegram_alerts_in_paper_mode` | true (no use in live operation) | MAIN |
| `telegram.whitelist_only`, `telegram.personal_chat_id_env` | true, `TELEGRAM_PERSONAL_CHAT_ID` | no reader |
| `email_fallback.*` | on; three variable names; host and port | MAIN's notifier |
| `smtp.*` | host, port, sign-in name, sender, one recipient [EMAIL ADDRESS REDACTED]; `password_env` `ALERT_SMTP_PASSWORD`; 30 s | AW |

- NS-S071 FACT: the models check the port, the mail time limit, that at least one recipient and one channel exist, that a password or the name of its variable is given, and that `watcher_max_attempts` is at least 1 (CFL L902-933, L963-968, L998-1003, L1118-1123). Retries, waiting time, rate and the 8 seconds have no limits; the limiter raises a rate below 1 to 1 (TN L115). The section `smtp` has no key that turns it off (CFL L884-900): the e-mail of the watcher has no switch.
- NS-S072 FACT: `whitelist_only` and `personal_chat_id_env` have no reader in the production code, by a search of the whole repository. The effect that the first one describes comes from the list itself: only its enabled entries are used (TN L617-633).
- NS-S073 FACT, credentials by name and lookup: the bot token and the target from the environment (NS-S004, NS-S005); the password of the watcher's mail account from `ALERT_SMTP_PASSWORD` through `resolved_password()`, which raises a value error when the variable is empty (CFL L935-949). Its text promises this "at alert_watcher boot rather than at first send" (L936-938); the only calls in the watcher stand at the sending (AW L295, L582). The three variables of section 6 are read at the moment of that route. The service file reads the machine's environment file (AWU L18), which was not opened (D-07).
- NS-S074 FACT, which lists name these variables: the start check of MAIN the token (L227-232); pre-flight the token and the primary target (`scripts/preflight/checks/config_integrity.py` L27-31). `ALERT_SMTP_PASSWORD` and the three names of section 6 are in neither list. The monitoring canary (A15) signs in once a run with the watcher's mail settings (`scripts/monitoring_canary.py` L75-92; declared daily at 08:20, REG L212-229); apart from that a missing mail password shows only when the watcher has an alert to send (SW file). No program tests the variables of section 6.
- NS-S075 FACT: the dashboard asks for a setting `alerts.telegram_enabled`, which does not exist; the setting is `alerts.telegram.enabled` (SR file).

## 9. Unknown

- NS-U01 UNKNOWN / NOT ESTABLISHED: which of the variables were set on the machine at the baseline, and to what; no value was looked for (D-07).
- NS-U02 UNKNOWN / NOT ESTABLISHED: how long sends took, how often the limiter or the 8 seconds ended one, and how often each answer of NS-S021 came.
- NS-U03 UNKNOWN / NOT ESTABLISHED: whether any message reached a person. The code knows only the answer 200 of the interface or the end of the mail exchange.

## 10. Points for the AUDIT

- NS-P01: the switch and the texts about it: "no exceptions" against the routes that do not pass it (NS-S012, NS-S013).
- NS-P02: two kinds of notifier: factory notifiers without e-mail route, targets and settings (NS-S005, NS-S007); with A02 K-15.
- NS-P03: tier by exact word; an unknown word becomes the quietest tier without a sign (NS-S010).
- NS-P04: errors that leave `send()` for CRITICAL and ERROR, and an error that prevents both file and request (NS-S011, NS-S014).
- NS-P05: ERROR or CRITICAL with nothing to send to: no failed-alerts line, no e-mail route (NS-S017).
- NS-P06: failures without a reason, and connection errors without a second try (NS-S021, NS-S035).
- NS-P07: the time a caller can be held: the 8 seconds and what lies outside them (NS-S023 to NS-S026); one limiter for all tiers (NS-S025).
- NS-P08: the waiting time after 429 (NS-S027).
- NS-P09: the audit line exists for the trading program only; it holds no identifier, a wrong flag for CRITICAL, and other words than DEL's record (NS-S031 to NS-S033, NS-S063).
- NS-P10: the e-mail route: two e-mails, a text that is not true for a self-test, inert by the words of the settings file and working by a later commit text (NS-S052 to NS-S054).
- NS-P11: settings without a reader, and variables that no check names (NS-S072, NS-S074).
- NS-P12: texts of TN and DEL that no longer fit: retry rules, constructor list, six result fields, two converted sites (NS-S022, NS-S062; TN L10-27).
