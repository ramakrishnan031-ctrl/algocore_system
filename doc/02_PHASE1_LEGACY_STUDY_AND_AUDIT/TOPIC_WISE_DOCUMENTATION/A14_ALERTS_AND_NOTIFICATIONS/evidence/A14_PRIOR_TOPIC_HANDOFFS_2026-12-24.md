# A14 evidence: inherited items (prior-topic hand-offs)

**Status:** APPROVED — evidence for the A14 STUDY, approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3); passed, with the STUDY, by ChatGPT's step-5 review (25-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from the approved project records and the other A14 evidence files. The first four columns of the tables of sections 2 to 4 and all counts were made by read-only scripts from the registers and records; the columns on A14's side are Claude's text. Approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged.
**Purpose and scope:** The ledger of the inherited items of D-74, A2 (part C of the A14 opening direction): (a) the 104 entries of the A14 owner rows of the approved records; (b) the 20 items that A11's AUDIT hands over in seven rows; (c) the 15 Open Issues Register entries whose Owner field names A14; (d) the 46 AUDIT records whose Owner text names A14 and which stand in neither (a) nor (b); (e) the 15 rows of the Audit Findings Register that name A14; (f) every other mention of A14 in the approved records and registers, listed and counted. Each item keeps its topic, owner, ID, classification, status and treatment; only A14's own side is recorded here. No item is closed, reopened, transferred or decided again, and no answered question is asked again.
**Source:** algocore_system `main` at `db6a3384adc8d1caf3892aa58c40833842659c4d`: the approved records, AUDITs, STUDIES and evidence files of A01 to A13, A16, A17 and A20, the Audit Findings Register and the Open Issues Register, read only on 24-Dec-2026; the A14 evidence files NS, SW, CM, CS, SR and FI for A14's side.
**Related documents:** the A14 STUDY (`A14_STUDY_2026-12-24.md`); the other A14 evidence files; the Decision Register, D-13, D-36 and D-74; the Open Issues Register; the Audit Findings Register; the RECONCILED TOPIC RECORDS of the closed topics (owner rows for A14).

## 0. Conventions

- Labels, statement prefixes and short names of files are those of `A14_SEND_PATH_AND_SETTINGS_2026-12-24.md`, section 0. "AFR" is the Audit Findings Register, "OIR" the Open Issues Register. "CS 2.3 (L545)" is the row with that line in table 2.3 of the CS file.
- D (disposition) is A14's working note only: **R** — the cited statements read the mechanism again on A14's side and nothing more is planned; **A** — A14's side is touched and is examined further in the AUDIT; **C** — context: no A14 file carries the mechanism. It changes nothing in the item's own record.
- "Re-read" at the start of a cell: the code was read again and is as the item says. The other cells say what A14's side adds.
- Finding, classification and status are copied from the item's AFR row and shortened ("…"). A MATCH item has no AFR row ("no row"); its title is that of its AUDIT record. "T1 AGREED, Phase 2" stands for "T1 AGREED — CARRIED FORWARD TO PHASE 2". The record named is the authority.
- A mention is not a hand-off. The lists of section 5 are cross-references: they transfer no ownership and add no item to sections 2 to 4.
- The groups (a) to (f) overlap in part. They are counted one by one, and no total over them is given.

## 1. Counts

- PI-S001 FACT: a read-only script read the row of A14 in the hand-off table of each approved record: A01 14, A02 7, A03 25, A04 5, A05 8, A06 11, A07 6, A09 4, A10 4, A12 2, A13 6, A16 7, A17 3, A20 2; together 104 entries. A01 C23 stands twice in A01's row (once as a whole, once for its parts (e) and (g)), so these are 103 items. Of the 103, 86 have a row in the AFR (83 ISSUE, 3 UNKNOWN / NOT ESTABLISHED) and 17 are MATCH without one. A08 leaves nothing to A14; A11 names its items by AUDIT row (PI-S002). Dispositions of the entries: R 35, A 56, C 13.
- PI-S002 FACT: A11's AUDIT, section 13.1, has seven rows for A14 (L12140-12146). They name 20 items: 16 ISSUE, 4 MATCH. Dispositions: R 9, A 4, C 7.
- PI-S003 FACT: the OIR has 542 entries; the Owner field of 15 names A14 (section 3).
- PI-S004 FACT: 46 further AUDIT records name A14 in their Owner text (section 4). Dispositions: R 34, A 5, C 7.
- PI-S005 FACT: 15 rows of the AFR name A14: A02 T-16, A03 H-14, A03 U-17, A04 TT-07, A04 TT-49, A05 FB-03, A09 GA-04, A10 AS-11, A10 AL-04, A11 RQ-22, A11 SB-16, A11 XF-10, A11 LC-08, A16 CW-07, A17 SE-06. 9 of them stand in section 2.1, 4 in section 2.2 and 2 in section 4.
- PI-S006 FACT, other mentions (section 5): 94 lines of the approved records, 24 of the OIR, 33 of the AFR, 413 of the AUDITs, 67 of the STUDIES and 298 of the evidence files of the closed topics name A14. The lines of the first four groups were read and sorted; those of the last two are counted only.

## 2. Items that a closed topic hands to A14

### 2.1 The 104 entries of the owner rows

| # | Item | Recorded finding (shortened) | Classification; status | A14's side at the baseline | Statements | D |
|---|---|---|---|---|---|---|
| 1 | A01 C5 | --status and --dry-run are not read-only. | ISSUE; AGREED | The message of a holiday start is MAIN's own request; A14's code and the switch have no part in it. Once per date, by a marker file. | CS 2.1 (L264-285); NS-S013 | R |
| 2 | A01 C10e | The holiday Telegram message ignores the master switch and the configured names (latent). | ISSUE; AGREED | Re-read. The switch is tested in `send()` only. Three kinds of way do not pass it: this message, every direct alert file, and the e-mail half of MSN. TN says that it silences all alerts "with no exceptions", CRA "fully silent". | NS-S012, NS-S013 | A |
| 3 | A01 C12 | The list of required credentials is built by naming convention, while the code reads configured names; a … | ISSUE; AGREED | MAIN's notifier takes the names from the settings, `from_env` two fixed names. The start check asks for the token's name only, for no target and for no mail password. | NS-S004, NS-S005, NS-S008, NS-S074 | A |
| 4 | A01 C13 | Workers start before the last checks and the reconciliation. | ISSUE; AGREED | Re-read: MSN's self-test and its polling begin at MAIN L3355-3357, before the reconciliation of the start, so a start that is broken off later can already have sent its self-test. | CM-S021, CM-S023 | A |
| 5 | A01 C19 | Several workers have no stop method; servers and pools are never stopped; no thread is waited for; the "threads … | ISSUE; AGREED | Re-read: MSN has no stop function; its threads are daemon threads. | CM-S036 | R |
| 6 | A01 C23 | Fixed 14:45 and 09:15 times; the warning lists delivery positions and omits part-filled trades. | ISSUE; AGREED | The texts are MAIN's. MAIN logs "sent" for the 14:45 message without reading the result. | CS 2.1 (L920, L1024); CS-S081 | R |
| 7 | A01 C23 | Fixed 14:45 and 09:15 times; the warning lists delivery positions and omits part-filled trades. | ISSUE; AGREED | The parts (e) and (g), named apart in the owner row: fixed texts at MAIN L704, L744 and L782; the one of the daily loss goes out before the closing. | CS 2.1; CS-S050 | R |
| 8 | A01 C28 | Nothing detects a failure of the webhook server after start-up. | ISSUE (with a MATCH part); AGREED | One alert file after the start, no Telegram message, no word of severity, so the e-mail says CRITICAL; nothing later. | CS 2.1 (L4039); CS-S070 | R |
| 9 | A01 C30 | The clock-skew warning tiers are not wired; a status flag misreports; the NTP check is hard-coded. | ISSUE; AGREED in part; OPEN QUESTION in part | Nobody gives the function that would send the alert of the middle step; that step leaves neither an alert nor a log line. | SR-S040 | A |
| 10 | A01 C36d | Modules reach into each other's private parts. | ISSUE; AGREED | MAIN calls the notifier's private e-mail function for MSN; by this way a message passes neither `send()` nor the switch. | NS-S013, NS-S054; CM-S021 | A |
| 11 | A01 B-08 | `_alert_invalid_strategy_configs` | MATCH; no row | Re-read: one `send` without alert file, then a file that MAIN writes itself, both CRITICAL. | CS 2.1 (L333, L347); NS-S015 | R |
| 12 | A01 M-19 | Thirteen error types are defined outside the central error module. | ISSUE; AGREED | Two of the thirteen are the watcher's own mail errors (AW L171-176). | SW-S027 | C |
| 13 | A01 M-20 | Several error types are never raised. | ISSUE; AGREED | No A14 file uses the list of error classes. | FI-S003 | C |
| 14 | A01 M-21 | Error severity is used only for logging, not for alert routing. | ISSUE (with a MATCH part); AGREED | Re-read: the tier follows the word that the caller gives; no A14 file reads the SEVERITY of an error class, and a CRITICAL log line is no alert. | NS-S010; SR-S006 | A |
| 15 | A02 L-15 | Credential-name fields accept any string, including an empty one | ISSUE; AGREED | An empty name of the token's variable ends the start; that of a target gives a warning at each send; an empty name for the watcher's mail password is refused by the model; for the three names of the notifier's own e-mail route nothing is tested. | NS-S008, NS-S051, NS-S071, NS-S073 | A |
| 16 | A02 V-42 | Auditor exposure | MATCH; no row | The notifier and the watcher pass a text on as it is; they shorten it and filter nothing. | NS-S041, NS-S043; SW-S024 | C |
| 17 | A02 F-14 | `.env.example`, the template for `.env`, omits 20 names that the code reads, among them names that scheduled … | ISSUE; AGREED | Four of the 20 names are read by A14's code: `ALERT_SMTP_PASSWORD` and the three of the notifier's e-mail route. | NS-S051, NS-S073, NS-S074 | A |
| 18 | A02 K-15 | 33 notifier call sites ignore the YAML alert settings | ISSUE; AGREED | The same 33 places, counted again: 30 `from_env` and 1 `from_config` in files of other topics, 2 in A14's own. What such a notifier lacks stands in the table of NS-S007. | NS-S003, NS-S005, NS-S007 | A |
| 19 | A02 K-16 | `alerts.telegram.enabled` is read two ways, with opposite failure policies | ISSUE; AGREED | Re-read: validated settings in MAIN; an own reading without validation in `from_env`, which counts every error as "on". | NS-S005, NS-S006 | A |
| 20 | A02 K-19 | SMTP host, port and TLS held twice, with different meanings | ISSUE; AGREED | Re-read: a fixed 15 s against 30 s from the settings; without `use_tls` the notifier's route would sign in without encryption, the watcher with it. | NS-S026, NS-S051, NS-S070 | A |
| 21 | A02 K-20 | `alerts.sentinel_dir` bypassed by literals | ISSUE; AGREED | Re-read: five ways to name the folder among the 16 direct writers; the watcher reads the setting only. | CS-S070, CS-S071; SW-S005 | A |
| 22 | A03 H-14 | `telegram_alerts` has no writer, while its comment and the dashboard present it as the alert record | ISSUE; AGREED | Re-read: no code outside tests writes a row; the readers show an empty record. | SR-S010 to SR-S013 | A |
| 23 | A03 N-07 | Descriptions of the open path that differ from the code | ISSUE; AGREED | The file of a refused version change comes from the store itself. Each refusal writes a new file with a new name; nothing prevents a repetition. | SW-S001; CS 2.2 (L345) | R |
| 24 | A03 N-17 | a market-hours refusal followed by automatic restarts migrates at the first restart after 15:30 | UNKNOWN / NOT ESTABLISHED; no treatment | As N-07. More than three waiting files go out as one digest. | SW-S001, SW-S023, SW-S025 | R |
| 25 | A03 N-23 | Refusal when blocked | MATCH; no row | One alert file in the folder of the database file, without a word of severity. | CS 2.2 (L345); CS-S070 | R |
| 26 | A03 U-17 | Dry runs documented as writing nothing to the database record a heartbeat row | ISSUE; AGREED | The job alert gets no sign of a dry run: SUCCESS of a critical job gives INFO, FAILED gives ERROR or CRITICAL, as in a real run. | CM-S001 to CM-S005 | A |
| 27 | A03 U-18 | Other dry runs also record heartbeats | ISSUE; AGREED | As U-17. | CM-S001 to CM-S005 | A |
| 28 | A03 E-01 | Sentinel persistence depends on `alerts.telegram.enabled` and on Telegram credentials, against "CRITICAL ALWAYS … | ISSUE; AGREED | Re-read: no alert file with the switch off, and none in a program whose notifier was not made because a variable is missing. | NS-S005, NS-S012; CM-S009 | A |
| 29 | A03 E-02 | A failed or interrupted sentinel write can leave `critical_alert_<id>.tmp`, against CR5 "never left on disk" | ISSUE; AGREED | Re-read: an error after the opening leaves the `.tmp` file; nothing lists or removes it. | SW-S004, SW-S062 | A |
| 30 | A03 E-03 | A non-serialisable `context` raises `TypeError` from the sentinel writer, outside the OSError contract, and … | ISSUE; AGREED | Re-read: the type error leaves `send()` before the file and before the request. One notifier call gives a `context` (ORR L3924). | NS-S014; SW-S004 | A |
| 31 | A03 E-04 | The sentinel folder comes from three sources: the configured key, a code literal and the database's parent … | ISSUE; AGREED | Re-read: the setting, the word `data_store` in the code or under the current folder, and the folder of the database file. | CS-S070, CS-S071; SW-S005 | A |
| 32 | A03 E-12 | the intended retention of `.failed` and `.reason` sentinels, the allocator regret log, Control Tower reports … | UNKNOWN / NOT ESTABLISHED; no treatment | `.failed` and `.reason` files: no declared job removes them and no program lists them. | SW-S062, SW-S063; SR-S001 | A |
| 33 | A03 E-49 | CRITICAL sentinel family, notifier route with `write_sentinel=False` (added by the corrector) | MATCH; no row | Re-read: `write_sentinel=False` leaves out the file and the e-mail route; four programs use it, the watcher among them. | NS-S015; CS 2.1, CS 2.4 | R |
| 34 | A03 G-01 | The alert-watcher lock is check-then-write, its release ignores ownership, and a recycled PID keeps the watcher … | ISSUE; AGREED | Re-read: test and writing are two steps; an unrelated process with the old number keeps the watcher out. | SW-S012, SW-S013 | A |
| 35 | A03 G-02 | `alert_watcher.py --dry-run` still delivers through the Telegram fallback, renames sentinels to `.delivered` … | ISSUE; AGREED | Re-read: the same. | SW-S038 | A |
| 36 | A03 G-03 | The degraded marker and the SMTP backoff state are cleared on passes that delivered nothing, and `since` … | ISSUE; AGREED | Re-read: cleared also after another mail error, kept after a recovery until the next alert; `since` is the latest pass. Two programs read the marker. | SW-S034 to SW-S036 | A |
| 37 | A03 G-04 | Under `--loop` the watcher log keeps the start date in its name for the whole run | ISSUE; AGREED | Re-read: the name of the log keeps the date of the start. | SW-S060 | A |
| 38 | A03 G-05 | The watcher heartbeat file is unconfigured and has no reader | ISSUE; AGREED | Re-read: the path is not set and nothing reads such a file. | SW-S064 | A |
| 39 | A03 G-10 | The liveness alarm leaves two sentinels when Telegram fails, and stores its dedup key before any delivery | ISSUE; AGREED | Re-read: two files when Telegram fails; the mark against repetition is stored before the send. | CS-S080, CS-S082 | A |
| 40 | A03 G-57 | An attempts-file write failure stops the alert watcher | ISSUE; AGREED | Re-read: the error leaves the pass after the sending. | SW-S040, SW-S041 | A |
| 41 | A03 J-11 | The restore drill records heartbeat SUCCESS whatever its verdict, with no functional status, alert or marker … | ISSUE; AGREED | The drill does not use the timer with `alert=True`, so no job alert can come from it. | CM-S002, CM-S012 | R |
| 42 | A03 J-18 | The drill's and retention's heartbeats open the live database through `StateStore`, with all its open-time … | ISSUE; AGREED | The file is written by the store, not by the job; its e-mail says CRITICAL. | CS 2.2 (L345); CS-S070 | R |
| 43 | A03 J-35 | Retention sanity cap | MATCH; no row | A WARNING of `backup_retention.py`: when Telegram fails, A14's code leaves nothing of it; the script's own printed report stays. | CS 2.4; NS-S033, NS-S036 | R |
| 44 | A03 J-36 | Retention deletion failures and races | MATCH; no row | As J-35. | CS 2.4; NS-S036 | R |
| 45 | A03 J-37 | Retention alert volume | MATCH; no row | As J-35. | CS 2.4; NS-S036 | R |
| 46 | A03 Z-08 | The `alert_watcher_*.log` family is not "one file per trading day" | ISSUE; AGREED | As G-04. | SW-S060 | A |
| 47 | A04 TT-07 | A failed or missing refresh is signalled only by the refresh itself, and only when its notifier is configured … | ISSUE; AGREED | Re-read: without one of the two variables the refresh has no notifier, so neither message nor alert file. The token watcher sends only about a stopped service. | NS-S005; CS 2.4 (`auto_refresh_token.py`), CS 2.5 | A |
| 48 | A04 TT-49 | Both morning scripts tell the operator to check Telegram for a "SYSTEM START" alert; since 23-Apr-2026 the … | ISSUE; AGREED | The title at the baseline is "System Active" (MAIN L4193). | CS 2.1 (L4191) | C |
| 49 | A04 TT-43 | The watcher's alert channel | MATCH; no row | A WARNING by `send_alert` with a fixed title; when it fails the lines of the token watcher's own log remain. | CS 2.5; NS-S036, NS-S042 | R |
| 50 | A04 MO-19 | The orphan callback as wired: the monitor passes `(internal id, broker id)` to a callback that takes … | ISSUE; AGREED | The text is MAIN's and names two order identifiers; it goes out after the soft kill. | CS 2.1 (L832) | R |
| 51 | A04 MO-46 | The monitor's two fixed thresholds: the authentication breaker's literal 3 (A01 C23 (e)'s A04 side) and the … | ISSUE; AGREED | The text is MAIN's; it goes out after the hard kill. | CS 2.1 (L744) | R |
| 52 | A05 LF-02 | The feed's own kill-switch calls and notifier are never wired, although its comments say they are injected from … | ISSUE; AGREED | Re-read: no notifier reaches the feed. Its recorded call leaves the word `suppressed`, its two warnings nothing. | CS-S040; NS-S062 | A |
| 53 | A05 IR-03 | The refresh's own failure alert cannot fire: `main` calls `_send_refresh_alert(errors)` without a notifier, so … | ISSUE; AGREED | The only alert is that of the job's end: CRITICAL, because the registry calls the job critical. | CS-S041; CM-S002, CM-S005 | A |
| 54 | A05 IR-05 | Run signals that do not describe the run: `--help` and option errors record a FAILED heartbeat and an alert … | ISSUE; AGREED | FAILED by an option error or by `--help` gives CRITICAL for this job, SUCCESS of a dry run INFO; the weight is read from the registry at that moment. | CM-S002 to CM-S005 | A |
| 55 | A05 DC-02 | A run in which symbols fail, nothing is fetched or nothing is stored ends with exit 0 and a SUCCESS heartbeat … | ISSUE; AGREED | The job is not critical, so its SUCCESS gives no alert; the functional status is not passed on. | CM-S002, CM-S008 | A |
| 56 | A05 DC-15 | The cron entry: holiday skip, heartbeat and alert (execution status) | MATCH; no row | Re-read: FAILED gives ERROR, SUCCESS nothing. | CM-S002, CM-S003 | R |
| 57 | A05 FB-08 | the runtime behaviour of the ban-list script and the state of its outputs | UNKNOWN / NOT ESTABLISHED; no treatment | What was set and delivered is UNKNOWN on A14's side too. | NS-U01, NS-U03; CM-U03 | C |
| 58 | A05 FB-12 | The soft-failure policy and the exit codes (G3) | MATCH; no row | Re-read: a WARNING by `send_alert` with a fixed title; the script has written the reason into its own WARNING line before (L285). | CS 2.4; NS-S036, NS-S042 | R |
| 59 | A05 XC-02 | Working directory and environment: the A05 programs resolve `config`, the heartbeat database and … | ISSUE; AGREED | `from_env` looks for the switch in `config` under the current folder; from another folder the file is missing and the switch counts as on. Token and target come from the environment. | NS-S005, NS-S006 | A |
| 60 | A06 WI-01 | The in-flight heartbeat is never connected, so the sweeper evicts every claim older than 60 s and logs it as a … | ISSUE; AGREED | A CRITICAL log line is no alert; no A14 program reads log lines. | SR-S006; CS-S063 | R |
| 61 | A06 WI-08 | Detecting a failed webhook server: the boot self-check works as stated, but a bind failure can be masked and … | ISSUE (with MATCH parts); AGREED | As A01 C28. | CS 2.1 (L4039); CS-S070 | R |
| 62 | A06 WA-03 | A token or signature text holding a non-ASCII character makes `hmac.compare_digest` raise `TypeError`, so the … | ISSUE (minor); AGREED | As WI-01. | SR-S006 | C |
| 63 | A06 WA-16 | No alert on a rejected request | MATCH; no row | Re-read: the receiver has no call site. | CS 2.3 | R |
| 64 | A06 WD-01 | Claims kept after an exception inside the `IntegrityError` handler: the store-failure release does not cover … | ISSUE; AGREED | As WI-01. | SR-S006 | C |
| 65 | A06 WD-12 | Back-pressure refusals leave no log line; the request-level 503 is recorded only as an audit row (503, 0, 0) … | ISSUE (minor); AGREED | The receiver has no call site. | CS 2.3 | C |
| 66 | A06 PQ-03 | The `EXPIRED` alert: one warning per 60 s for the whole processor, read and written without a lock; its text … | ISSUE (minor); AGREED | A fact that the item does not name: the notifier has no `send_warning`, and the error is swallowed, so this message cannot go out; the 60-second mark is set before the call. | CS-S042, CS-S082; NS-S018 | A |
| 67 | A06 PQ-06 | Exceptions raised outside the worker's `try` blocks end in discarded futures, unlogged, with no status and no … | ISSUE (latent); AGREED | No call site for a dispatcher that ended. | CS 2.3 | R |
| 68 | A06 EV-23 | Optional observers and notices at A06's call sites cannot reject or alter a signal | MATCH; no row | The notice cannot refuse a signal, but the worker waits for it before the order, with the limit of 8 seconds. | CS-S050; NS-S023, NS-S024 | A |
| 69 | A06 ET-03 | The `INTRADAY SIGNAL` alert, which reads as an entry ticket, is sent before the throttle on all three paths; a … | ISSUE (minor); AGREED | Re-read: at all three calls the message stands before the throttle and the order; a refusal sends nothing. | CS-S050; CS 2.3 (L545) | A |
| 70 | A06 CK-02 | Severity of a failed scanner check: "CRITICAL" (P17, the URL file, SPEC C.1) against a warning at boot and an … | ISSUE; AGREED | No call site: neither the start nor the script hands an alert over for a failed scanner check. | CS 2.1, CS 2.4 | C |
| 71 | A07 SL-08 | The metrics script's "demotion" to PAPER_ONLY: the docstring, the alert text and the commit describe an … | ISSUE; AGREED | Re-read: the caller gives no notifier; a log line is all that remains. | CS-S041 | A |
| 72 | A07 SL-10 | The demotion alert's severity: the docstring says "Telegram CRITICAL alert", the code sends severity "ERROR" | ISSUE (minor, latent); AGREED | The call names ERROR: no alert file, no e-mail, only the failed-alerts line. It is never made (SL-08). | NS-S011; CS-S041 | A |
| 73 | A07 SL-15 | Neither strategy script configures logging, so their INFO lines are never output and the fields they pass … | ISSUE; AGREED | The same holds for the notifier in these programs: INFO lines have no output, warnings and errors appear as bare words. | NS-S033 | A |
| 74 | A07 SL-17 | An `argparse` exit (`--help` or a mistyped option) inside the heartbeat timer is recorded as a FAILED job and … | ISSUE (minor); AGREED | FAILED gives ERROR for these jobs. | CM-S002, CM-S005 | A |
| 75 | A07 SL-23 | When the officer's notification fails, the registration is committed but never announced; the registry is … | ISSUE (minor); AGREED | When Telegram fails A14's code leaves nothing of that message. The same text stands in an alert file that is written at every notice; it has no word of severity, so the line under the text of its e-mail says CRITICAL. | NS-S033, NS-S036; CS-S070 | A |
| 76 | A07 RP-01 | The FIX-069 rate-limit retry re-enters processing from the start and screens the same signal again: up to four … | ISSUE; AGREED | The notifier has no memory of earlier messages: each passing run sends again. | NS-S001; CS 2.3 (L545) | R |
| 77 | A09 PD-27 | The values A09 hands the alert on the retest path (A09-AP-16, A09 side) | MATCH; no row | The values are passed on as given; three lines of the text hold fixed words. | CS 2.3 (L545) | R |
| 78 | A09 RE-16 | The caps reached: checks 4 and 5 at and near their thresholds, and what the engine returns to A06's handlers … | MATCH; no row | No call site for a message at 80 % or at 100 % of the cap. | CS 2.3 | C |
| 79 | A09 GA-01 | The pause lives only in an in-memory set that is never dated or cleared: a restart at or after the cutoff drops … | ISSUE; OPEN QUESTION | One WARNING for each pause; the pause itself has no A14 part. | CS 2.2 (L175) | C |
| 80 | A09 GA-04 | Concurrency and the pause's side effects: the class has no lock, so two checks of one strategy at the same … | ISSUE (minor); OPEN QUESTION | A failed WARNING leaves the audit line with `failed` and no text, and no program evaluates that line; this answers A14's half of the open point in A09's AUDIT, L3558. | NS-S011, NS-S030, NS-S036; SR-S001 | R |
| 81 | A10 AS-08 | `_handle_placement_failure`: the "ORDER REJECTED" alert runs before the broker cancel, against the docstring's … | ISSUE; KNOWN DEFECT (provisional); OPEN QUESTION | Re-read: the message stands before the cancellation; the wait is up to 8 seconds and what lies outside them. | CS-S050; NS-S023, NS-S024 | A |
| 82 | A10 AS-11 | The "ORDER PLACED" alert: sent on acceptance, as OP2's synchronous placement intends, but its body states a … | ISSUE (minor); OPEN QUESTION | The text is A10's; INFO, one for each order. | CS 2.3 (L1756) | C |
| 83 | A10 AL-04 | The PARTIAL FILL alert is called without the notifier's required `severity` argument, so with the wired … | ISSUE; OPEN QUESTION | Re-read: without the severity the call raises a type error before anything is written. | CS-S042; NS-S040 | A |
| 84 | A10 AL-14 | The zero-fill path and the entry-stage trade status vocabulary … | MATCH; no row | Re-read: "ORDER REJECTED" is a WARNING here; when it fails only the audit line remains. | CS 2.3 (L1978); NS-S036 | R |
| 85 | A12 AR-21 | CHECK8 only logs CO_SL_DRIFT_DETECTED and relies on "alert_watcher relays to Telegram", but the alert watcher … | ISSUE; AGREED | Re-read: the watcher reads alert files only and sends e-mails; nothing turns a log line into an alert. | SW-S006, SW-S020; SR-S006 | A |
| 86 | A12 AM-02 | The unit's Telegram CRITICAL through `notifier.send` uses a keyword the notifier does not accept and omits two … | ISSUE; KNOWN DEFECT (provisional); AGREED | Re-read: the second call fails each time; MSN has had the event before. | CS-S042; CM-S026 | A |
| 87 | A13 BK-02 | The stored reason, the actor or the message of several causes is wrong or leaves out what an operator needs | ISSUE; AGREED | The texts are the producer's; A14 sends them unchanged. | CS 2.1, CS 2.2; NS-S041 | R |
| 88 | A13 BK-07 | For five of the six HARD_KILL causes the trading process sends no message when the HARD_KILL is raised; only a … | ISSUE; AGREED | Re-read: no call site for a hard kill as such; only a position that cannot be closed brings a message. | CS-S063 | A |
| 89 | A13 BK-08 | When a kill cannot be stored, most callers neither try again nor tell the operator, and one tells the operator … | ISSUE; AGREED | No call site for a kill that could not be stored. | CS 2.2 | R |
| 90 | A13 KE-17 | The ways in which a kill ends leave unequal traces: the automatic clears publish no event and send no message … | ISSUE; AGREED | No call site for a clear or a resume. | CS 2.2 | R |
| 91 | A13 KE-21 | Nothing checks at a HARD_KILL that a spared delivery position has a live trigger at the broker, although the … | ISSUE; AGREED | No call site; log lines only. | CS 2.2; SR-S006 | R |
| 92 | A13 RV-10 | The liveness check reads any stored kill as "parked by operator" and stays silent, so it gives no alarm after … | ISSUE; KNOWN DEFECT contested; AGREED | The check has a message and a file of its own; under a stored kill it does not come to them. | CS 2.4 (`liveness_probe.py`); CS-S080 | C |
| 93 | A16 CW-01 | The texts say that the officer shows a bad functional status and a dead e-mail path; both checks stand in a … | ISSUE; KNOWN DEFECT contested; AGREED | The marker is written by A14's watcher; two programs read it, the officer's report that is really sent does not. | SW-S034 to SW-S036; SR-S030, SR-S031 | A |
| 94 | A16 CW-06 | The officer writes SUCCESS when both ways of delivery failed | ISSUE; AGREED | Re-read: a file whose error is logged, and a `send` whose result is not read. | CS 2.4 (OFF L845, L804); CS-S080 | R |
| 95 | A16 CW-07 | The Telegram form that the officer prepares is never used: the notifier does not accept it, and the text goes … | ISSUE; AGREED | Re-read: `send()` knows no `parse_mode`; the second call sends the text with its marks made safe. | CS-S042; NS-S041 | A |
| 96 | A16 CW-11 | When the officer or the drift check cannot start its work, no message goes out; a WARNING that Telegram does … | ISSUE; AGREED | A14's code leaves nothing of a WARNING that fails in these programs, not even the audit line. | NS-S033, NS-S036 | A |
| 97 | A16 JR-16 | The timer counts every exit inside its block as FAILED, a request for help with exit code 0 included, and sends … | ISSUE; AGREED | CRA takes the word FAILED as given: ERROR or CRITICAL. | CM-S003, CM-S005 | A |
| 98 | A16 JR-33 | the message of a job that uses the timer | MATCH; no row | Re-read: the same rule. | CM-S003, CM-S009 | R |
| 99 | A16 SD-09 | `critical: true` promises a message on success and on failure, but the flag brings one for two of the nine … | ISSUE; AGREED | Re-read: two of the nine critical jobs use the timer with `alert=True`. | CM-S012 | A |
| 100 | A17 UN-02 | Without the environment file the two units never reach their program, and what remains is an entry in the … | ISSUE; T1 AGREED, Phase 2 | The watcher's unit names the environment file in the same way; without it no alert e-mail goes out. | SW-S050, SW-S051 | A |
| 101 | A17 SE-05 | A changed file is reported in one pass only and, for WARNING and INFO, handed to the sender once; when nothing … | ISSUE; T1 AGREED, Phase 2 | A14's code leaves nothing of a failed WARNING or INFO in this program. | NS-S033, NS-S036 | A |
| 102 | A17 SE-06 | With Telegram switched off in the settings the copy gate's messages can be neither sent nor written for the … | ISSUE; T1 AGREED, Phase 2 | Re-read: with the switch off `send()` answers success, and the gate writes its own file after a failure only. | CS-S080; NS-S012, NS-S016 | A |
| 103 | A20 NT-30 | a critical phase | MATCH; no row | The file is mailed at the watcher's next pass, alone or as one line of a digest. | SW-S023 to SW-S026 | R |
| 104 | A20 LG-01 | Errors that the pre-flight catches leave a bare word in the log and nowhere their reason, that of an alert that … | ISSUE; T1 AGREED, Phase 2 | The notifier's warnings and errors lose their fields in the same way in every program without the log set-up of the trading program. | NS-S033 | A |

### 2.2 The 20 items of A11's seven hand-off rows

| # | Item | Recorded finding (shortened) | Classification; status | A14's side at the baseline | Statements | D |
|---|---|---|---|---|---|---|
| 1 | A11 FP-13 | Alert texts against the protective state: the ORDER PLACED body marks the stop and target as done before any … | ISSUE; AGREED | Of the two texts, that of the partial fill never goes out (A10 AL-04); that of the placed order goes out with its fixed words. | CS-S042; CS 2.3 (L1756); SR-S070 | A |
| 2 | A11 RQ-22 | A failed emergency order, and an "already flat" skip, send no alert from P2's code | ISSUE; AGREED | Re-read: the recorded call stands behind the accepted order; the failure and the "already flat" branch have none. | CS 2.3 (L4010) | R |
| 3 | A11 RQ-48 | A11, emergency exit (STUDY 4.5; FH-29): the CRITICAL alert after the order is accepted | MATCH; no row | Re-read: the exit is sent first, then the message by DEL, whose result is not read. | NS-S060, NS-S062; CS-S051 | R |
| 4 | A11 SB-16 | STM's CRITICAL threshold has no wired callback and STM has no notifier: the "alert" is a log line; the … | ISSUE; AGREED | Re-read: log lines only; MAIN gives no callback. | CS-S063 | A |
| 5 | A11 SB-01 | `smart_tgt.enabled` gates nothing: STM is built with a literal True and OP's gate does not read the key | ISSUE; AGREED | The words "Smart TGT monitoring: ACTIVE" are OPL's. | SR-S070 | C |
| 6 | A11 SB-27 | SBM's emergency exit: the alert says "fired" and "MISSING" at ERROR before anything is placed … | ISSUE; AGREED | The call names ERROR, so no alert file; it stands before the order. The part is built by no production code. | CS 2.3 (L185); CS-S043; NS-S011 | R |
| 7 | A11 SB-45 | SBM's throttled pass would hold the live-feed consumer thread and `_lock` through the query, the alert and the … | ISSUE; AGREED | A send holds its caller up to 8 seconds and longer; the part is not built. | NS-S023, NS-S024; CS-S043 | R |
| 8 | A11 XF-10 | The break alert is sent whatever the flatten's outcome, and a failed send leaves no log line | ISSUE; AGREED | Re-read: a WARNING whose errors are swallowed; the part is switched off. | CS 2.3 (L333); CS-S043 | R |
| 9 | A11 XF-32 | None of the routes that leave a trade open after its exit leg filled alerts the operator | ISSUE; AGREED | No call site on these routes. | CS 2.3 | R |
| 10 | A11 XF-51 | STUDY 6.5: the exit alert and its TGT/SL-only gate (FH-31) | MATCH; no row | Re-read: INFO, for target and stop only; the message stands before the cancellation of the other exit order. | CS 2.3 (L2416); CS-S050 | R |
| 11 | A11 XF-60 | A raise inside the flatten, after the EXITING mark and the cancels, ends the break exit with no flatten order … | ISSUE; AGREED | No call site; the part is switched off. | CS-S043 | C |
| 12 | A11 XF-61 | A raise in close_trade's read-back after its commit is logged "close_trade_failed" and skips the OCO cancel … | ISSUE; AGREED | The exit message stands behind the close; an error before it leaves none. | CS 2.3 (L2416) | C |
| 13 | A11 GT-40 | STUDY 7.4: the order of a reconcile pass, Y4 and alerting (F21, F23) | MATCH; no row | Re-read: the send runs in the thread of the pass. | NS-S001, NS-S028; CS 2.3 (L747) | R |
| 14 | A11 GT-50 | STUDY 7.10: threads, locks and blocking calls of P5 code (H30, H32) | MATCH; no row | Re-read: as GT-40; without a notifier the function returns without a word (L744-745). | CS 2.3 (L747); NS-S028 | R |
| 15 | A11 GT-13 | An external close with a resting GTT is finalised as "GTT_EXIT", announced as "closed via GTT", after a delete … | ISSUE; AGREED | The text is A11's. | CS 2.3 (L747) | C |
| 16 | A11 GT-16 | The GTT close commits its CLOSED gate first and the release, financials, publication and CLEANED write … | ISSUE; AGREED | The text is A11's. | CS 2.3 (L747) | C |
| 17 | A11 GT-21 | A quantity mismatch deletes the GTT, latches the row and keeps it ACTIVE, as designed; the alert says … | ISSUE; AGREED | The text is A11's. | CS 2.3 (L747) | C |
| 18 | A11 GT-24 | The M2 soft kill with its CRITICAL alert, and the cap alerts at 45 and 50, repeat on every pass with no latch … | ISSUE (latent); AGREED | Re-read: these messages repeat in each cycle; all share the one limiter of 20 requests a minute. | CS-S060, CS-S054; NS-S025 | A |
| 19 | A11 SH-15 | The inning alert omits the entry price that the spec and the test's docstring require | ISSUE; AGREED | The text is A11's; the part is switched off. | CS-S043 | C |
| 20 | A11 LC-08 | The final handlers of the A11 escaping-exception routes write log records only; no log line raises an operator … | ISSUE; AGREED | Re-read: no log line becomes an alert; the watcher reads alert files only. | SR-S006; SW-S006 | A |

## 3. The 15 Open Issues Register entries whose Owner field names A14

These stay as Rama answered them. The last two columns say what A14's side is today; they answer no question about the past.

| Entry | Subject (shortened) | Status (shortened) | A14's side at the baseline | Statements |
|---|---|---|---|---|
| A01-05 | C5 (R5 part 3): Were `--status` and `--dry-run` meant to be usable while the service is running? | History: OPEN QUESTION; Treatment: AGREED | The message on a holiday is MAIN's own request and passes neither A14's code nor the switch. | CS 2.1 (L264-285); NS-S013 |
| A01-10 | C13 (R12): Was starting the MIS units and the optional workers before the last guards and the reconcile, and leaving them running after a failed … | History: OPEN QUESTION; Treatment: AGREED | The self-test goes out in a thread of its own, once per start, and not again after a failure. | CM-S021, CM-S023 |
| A02-14 | K-15 (STUDY question 5; IC-39): Were the Telegram alert settings of `system_config.yaml` (retries, rate limit, deadline, channels, e-mail fallback) … | History: OPEN QUESTION; Treatment: AGREED | The same 33 places, and a table of what a factory notifier lacks. | NS-S003, NS-S005, NS-S007 |
| A03-04 | N-17 (STUDY question 11): A migration after a market-hours refusal | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | Each refusal writes a new file; more than three waiting files go out as one digest. | SW-S001, SW-S023 |
| A03-08 | E-12 (STUDY question 23, part 2): Retention of four file families | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | No declared job and no program removes `.failed` and `.reason` files. | SW-S062, SW-S063 |
| A03-11 | D-05, D-08, D-01, H-19, Y-02, J-18, Z-04, Q-13 (STUDY question 2, except --status and --dry-run): "Read-only" processes | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | The J-18 part: the store writes the file, in the folder of the database; the watcher mails it. | CS 2.2 (L345); CS-S070 |
| A03-45 | Z-17 (STUDY question 6, part 3): A manual checkpoint run on a weekend or holiday; end-of-day operational execution report | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | The two evening reports of today go by alert file (e-mail) and by Telegram. The agreed input on a new report is for Phase 2 and is not raised again. | CS 2.4 (OFF; `system_manager.py`) |
| A03-49 | J-11, J-12, Y-09, J-13, J-14, J-17 (STUDY question 26): The monthly restore drill | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | The drill gives no job alert. | CM-S002, CM-S012 |
| A04-23 | MO-17 (STUDY question 23): The force close again after a late restart | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | The message of the force close: a WARNING, after the soft kill. | CS 2.1 (L704) |
| A05-03 | IN-09, part b (STUDY question 26): An alert on a cache miss | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | No call site for a symbol that is missing in the cache. | CS 2.2 |
| A05-09 | LF-02 (STUDY question 1): How the live feed raises a serious failure | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | The feed has no notifier; its loss reaches the operator through MAIN's callback. | CS-S040, CS-S061 |
| A05-46 | IR-03 (STUDY question 31): The refresh's own failure message | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | The alert of the job's end is the only one. | CS-S041; CM-S005 |
| A05-50 | DC-02 (STUDY question 35, part a): A run where some symbols fail | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | The job is not critical: its SUCCESS gives no alert. | CM-S002, CM-S008 |
| A05-51 | DC-02 (STUDY question 35, part b): A run where nothing is fetched | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | As A05-50. | CM-S002, CM-S008 |
| A05-53 | XC-05, DC-02 (STUDY question 37): The signal that the after-close fetch completed | History: OPEN QUESTION; Treatment: AGREED in part; OPEN QUESTION in part | The job alert speaks of a failed fetch only, never of a finished one. | CM-S002, CM-S003 |

## 4. The 46 AUDIT records whose Owner text names A14 without a hand-off row

| # | Item | Recorded finding (shortened) | Classification; status | A14's side at the baseline | Statements | D |
|---|---|---|---|---|---|---|
| 1 | A01 C10d | The holiday sentinel is written whatever the send result | MATCH; no row | Re-read: the marker is written whatever the result. | CS 2.1 (L264-285) | R |
| 2 | A01 S-08 | First hash check; the deferred CONFIG_DIFF event and alert | MATCH; no row | The call gives the word `WARN`, which takes the quietest way. | CS 2.1 (L2668); NS-S010 | R |
| 3 | A01 S-18 | The abort on blocking failures and the strategy alert | MATCH; no row | As B-08. | CS 2.1 (L333, L347) | R |
| 4 | A01 W-18 | Phase 0h against MAIN12 | MATCH; no row | The start message is INFO: when it fails, only the audit line remains. | CS 2.1 (L4191); NS-S036 | R |
| 5 | A01 S-26 | The notifier and the kill switch's late binding | MATCH; no row | Re-read: one notifier, made from the validated settings and handed to the parts. | NS-S004; CS-S003 | R |
| 6 | A01 S-31 | The EOD object and the MIS units | MATCH; no row | Re-read: MSN is built before MIS and given to it as its critical sink. | CM-S021 | R |
| 7 | A01 W-05 | Flow 9: shutdown order, unjoined workers, activity after the close, the "threads joined" comment | MERGED into C19 and C20; no row | As C19. | CM-S036 | R |
| 8 | A02 L-32 | `alerts`, `smtp`, `telegram`, `email_fallback`; `resolved_password` | MATCH; no row | Re-read: what the models test and what they do not. | NS-S070, NS-S071 | R |
| 9 | A02 T-03 | A missing or empty strategy directory blocks the boot without the invalid-strategy alert | ISSUE; AGREED | No call site for this case. | CS 2.1 (L333) | R |
| 10 | A02 T-16 | `_describe_config_error` is documented as "path-free" but returns the file path for three failure kinds | ISSUE; AGREED | The reason is part of the alert's text and goes out unfiltered (as V-42). | CS 2.1 (L333, L347); NS-S041 | C |
| 11 | A02 T-35 | `scan_strategy_errors` for invalid files | MATCH; no row | The list is the text of the alert at MAIN L333 and L347. | CS 2.1 | R |
| 12 | A02 F-43 | Environment: `TELEGRAM_PERSONAL_CHAT_ID` declared and never read; `TELEGRAM_CHANNEL_SECONDARY` read only when … | MATCH; no row | Re-read: the first name has no reader; the second is read only when its channel is on. | NS-S070, NS-S072 | R |
| 13 | A02 K-18 | `alerts.telegram.whitelist_only` has no consumer | ISSUE; AGREED | Re-read: no reader. | NS-S072 | A |
| 14 | A02 K-36 | `trading_hours` (L27; 11 leaves) | MATCH; no row | MSN builds its times from six of these keys. | CM-S022 | R |
| 15 | A02 K-53 | `eod_squareoff` (L359; 8) | MATCH; no row | MSN takes the pause between two looks from here. | CM-S022 | R |
| 16 | A02 K-54 | `alerts` (L379; 36) | MATCH; no row | The keys, their values and their readers. | NS-S070 | R |
| 17 | A03 E-06 | Undated append-mode logs have no effective age-based retention in code or in the declared shell rule | ISSUE; AGREED | `failed_alerts.log` has no date in its name. | NS-S034; SR-S001 | R |
| 18 | A03 E-07 | Several runtime writers write directly to the final file name, against FRULES 3.2 | ISSUE; AGREED | Re-read: the `.reason` file is written in place (CRT L197-198). | SW-S006 | R |
| 19 | A03 E-23 | `logs/failed_alerts.log` | MATCH; no row | Re-read: one line for each failed ERROR or CRITICAL alert. | NS-S034 | R |
| 20 | A03 E-24 | Sentinel write | MATCH; no row | Re-read. | SW-S001 | R |
| 21 | A03 E-25 | Sentinel lifecycle helpers | MATCH; no row | Re-read. | SW-S006 | R |
| 22 | A03 E-26 | Delivered-sentinel retention | MATCH; no row | Re-read: 7 days, by a declared job. | SR-S001; SW-S062 | R |
| 23 | A03 E-27 | Migration-refused sentinel | MATCH; no row | As N-23. | CS 2.2 (L345) | R |
| 24 | A03 E-37 | Holiday sentinel | MATCH; no row | As A01 C10d. | CS 2.1 (L264-285) | R |
| 25 | A03 E-41 | Heartbeat and cron-alert file side | MATCH; no row | Re-read: default paths under the current folder; errors swallowed. | CM-S001, CM-S009; NS-S007 | R |
| 26 | A03 G-12 | Other final files written in place: candle CSV, W8 receipt, cron job list, the watcher lock | ISSUE; AGREED | The lock file is written in place, after the test. | SW-S012 | A |
| 27 | A03 G-33 | Alert-watcher attempts file | MATCH; no row | Re-read: counters of the waiting files. | SW-S020, SW-S062 | R |
| 28 | A03 G-34 | Alert-watcher SMTP state | MATCH; no row | Re-read: count and time of the refused sign-ins. | SW-S031, SW-S062 | R |
| 29 | A03 G-35 | Alert-watcher corrupt sentinel | MATCH; no row | Re-read: `.failed` in the same pass. | SW-S022 | R |
| 30 | A04 TT-08 | The refresh anchors its token and accounts paths to the repository root but finds its heartbeat database, its … | ISSUE; AGREED | The switch is looked for under the current folder unless the caller gives another. | NS-S005, NS-S006 | A |
| 31 | A04 MO-17 | The force close's "once per calendar day" lives only in memory and fires again after a restart past the … | ISSUE; AGREED | A WARNING of MAIN, after the soft kill; each new run of the force close sends it again. | CS 2.1 (L704); NS-S001 | R |
| 32 | A05 IR-14 | the refresh and the alias tool at runtime, the dump and the files of the legacy period, and each run's … | UNKNOWN / NOT ESTABLISHED; no treatment | What the job alert sent is UNKNOWN on A14's side too. | CM-U03 | C |
| 33 | A05 IR-26 | The cron entry: holiday skip, heartbeat and per-job alert | MATCH; no row | Re-read: FAILED gives CRITICAL, SUCCESS INFO. | CM-S002 | R |
| 34 | A05 FB-03 | Every soft failure ends with exit 0 and a SUCCESS heartbeat, as the 22-Jun-2026 policy states; the later F2 … | ISSUE; AGREED | SUCCESS of a job that is not critical gives no alert, and the functional status is not passed on. | CM-S003, CM-S008 | A |
| 35 | A05 XC-12 | Observability hand-offs: A05 code produces raw signals; the scheduled scripts report through the shared … | MATCH; no row | The job alert is the way of the three scheduled scripts. | CM-S002 | R |
| 36 | A06 PQ-09 | the runtime and environment facts of the processor's intake … | UNKNOWN / NOT ESTABLISHED; no treatment | Which alerts went out is UNKNOWN on A14's side too. | CS-U01 | C |
| 37 | A10 AS-14 | Runtime of the protocols, the submission loop, persistence and the failure handler that does not survive … | UNKNOWN / NOT ESTABLISHED; no treatment | How long a send held the order path is UNKNOWN on A14's side too. | NS-U02; CS-U02 | C |
| 38 | A11 RQ-50 | After an accepted emergency order, a failure in the persist, registration or track step logs ERROR only and … | ISSUE; AGREED | ERROR log lines; no call site. | CS 2.3; SR-S006 | C |
| 39 | A11 GT-51 | The adoption prepass defers on a broker failure with an ERROR log and no alert, and the reconciler discards its … | ISSUE; AGREED | ERROR log line; no call site. | CS 2.3; SR-S006 | C |
| 40 | A11 SH-57 | The tracker's synchronous close runs on the live feed's single consumer thread, which also runs OP's exit-retry … | ISSUE; AGREED | The part is switched off; its message would run in the thread of the feed. | CS-S043; NS-S028 | R |
| 41 | A12 EQ-25 | EOD's failed cancels, exits, promotions and position reads raise no alert of their own, and the daily summary … | ISSUE; AGREED | Re-read: the daily summary is INFO, and the only CRITICAL messages of the file stand on the way of the recovery at a start. | CS 2.3 (`orders/eod_squareoff.py`) | R |
| 42 | A13 KE-45 | The alert of a soft kill | MATCH; no row | Re-read: WARNING for the two scheduled reasons, else CRITICAL. | CS 2.2 (L637) | R |
| 43 | A16 CW-38 | the ways out of a report | MATCH; no row | Re-read: with more than three waiting files the report becomes one line of a digest. | SW-S025 | A |
| 44 | A16 CW-40 | the watchdog's place and time | MATCH; no row | Re-read: one alert file, mailed by the watcher. | CS 2.4 (`cron_watchdog.py`) | R |
| 45 | A17 SE-31 | one alert file for each CRITICAL of the monitor | MATCH; no row | Re-read: an own file only when the notifier names none. | CS-S080 | R |
| 46 | A20 NT-03 | Whether, when and with what result the phases ran, how long they took and which messages went out | UNKNOWN / NOT ESTABLISHED; no treatment | Which messages went out is UNKNOWN on A14's side too. | CS-U01 | C |

## 5. Other mentions of A14, listed and counted

- PI-S010 FACT: every line of the approved records, of the two registers and of the AUDITs that names A14 was found by a search for the word, read and put into one of the kinds below. A script proves that the lists hold exactly the lines found. Line numbers are those of the files at `db6a3384`.

### 5.1 The approved records: 94 lines

| Kind | Lines | Places |
|---|---|---|
| Owner rows (section 2; for A11 the row of its index) | 15 | A01 L310; A02 L347; A03 L411; A04 L420; A05 L472; A06 L537; A07 L548; A09 L641; A10 L494; A11 L1275; A12 L620; A13 L498; A16 L489; A17 L503; A20 L441 |
| Rows of items that stand in section 2 | 13 | A13 L362, L371, L376, L395; A16 L347, L373, L380, L385, L386, L390; A17 L397, L398; A20 L370 |
| Lists of boundaries, scope and names | 27 | A01 L154; A02 L136; A03 L147; A04 L144; A05 L43, L205; A06 L45, L229, L763; A07 L47, L168; A08 L41, L181; A09 L39, L138; A10 L43, L159; A11 L187; A12 L137; A13 L147; A16 L36, L136; A17 L36, L140; A20 L20, L36, L123 |
| "A14" is the letter of an item in A09's first question batch, not the topic | 6 | A09 L19, L353, L361, L658, L701, L792 |
| Other lines | 33 | next table |

| Record, lines | What they say about A14 | Where it stands here |
|---|---|---|
| A03 L419 | summary of the hand-offs: Telegram and the alert files | 2.1, A03 |
| A03 L502, L592, L612 | Rama's additional input of A03-45, a report on the evening's jobs, is carried to A16 and A14 as an agreed Phase 2 input | section 3, A03-45; not raised again |
| A05 L165, L192, L213, L249, L702 | the notifier and the delivery of the ban-list alerts are A14's, not A15's (a correction of A05's STUDY); A14 delivers alerts; whether they arrived is UNKNOWN | 2.1, FB-08, FB-12 |
| A05 L480 | summary: the job alert of three scripts, the feed's record `suppressed` | 2.1, LF-02, IR-03, IR-05, DC-02, DC-15 |
| A05 L493, L590, L603, L683, L707 | in the agreed treatments, ownership and delivery of alerts stay with A14 | Phase 2 inputs as recorded |
| A06 L61, L205, L213 | the signal message and the notifier on the way of a signal | CS 2.3 (L545); CS-S050 |
| A06 L548 | summary: a misleading CRITICAL line, missing alerts for back-pressure, for a failed scanner check and for a refused signal, the `EXPIRED` warning | 2.1, A06 |
| A06 L659, L668, L735 | alert parts of the agreed treatments; A06 "defines neither the alert vocabulary nor the send order" | Phase 2 inputs as recorded |
| A07 L560 | summary: severity and missing notifier of the demotion message, registrations by alert file, failed sends logged without their error, the job alert | 2.1, A07 |
| A08 L520, L765 | no hand-off to A14 | – |
| A09 L648 | the fixed texts of the signal message and the warning of RE-16 go to A06, their delivery to A14 | 2.1, PD-27, RE-16 |
| A11 L944 | the intent conflict IC-029 (LC-08): "A14 owns alerting" | 2.2, LC-08 |
| A13 L313 | the AUDIT's hand-off row names A14 for BK-08 and KE-17, their Owner fields do not | both stand in 2.1 |
| A16 L498; A17 L511 | the delivery of alerts and messages stays with A14 | – |
| A16 L506 | the order of the topics at A16's opening | – |
| A20 L110 | A20 writes one alert file; the sending is A14's | SW-S022 to SW-S026 |
| A20 L447 | the Owner field of NT-03 also names A14 and A16 | section 4, NT-03 |

### 5.2 The registers

- PI-S011 FACT, OIR: 24 lines. 15 are the Owner fields of section 3; five are other fields of A03-45 (L1407, L1409), A11-58 (L7530, the evidence of LC-08), A09-62 (L5839) and A09-63 (L5854), the last two saying that the notes of GA-01 and GA-04 to A14 are interface notes; four (L4846, L4861, L5082, L5095) mean the item letter of A09's first batch. The entries A13-01 to A13-06 name A14 only inside the range "A01 to A20".
- PI-S012 FACT, AFR: 33 lines: the 15 rows of PI-S005 and 18 paragraphs on treatments. The paragraphs are agreed or open inputs for Phase 2 and stay as recorded:

| AFR lines | Topic, group | What they say about A14 |
|---|---|---|
| L211 | A02, T5 G1 (K-18 among them) | how a setting that says "on" must act is designed with the owner topics, A14 among them |
| L913, L915, L941 | A05, the round, TG1, TG14 | alerts stay with their owner A14; the refresh reports a failed check through "the one governed alert route (A14's)" |
| L1097, L1099, L1103, L1107, L1115, L1121 | A06, TG3, TG4, TG6, TG8, TG12, TG15 | alerts as a part that crosses to A14; for TG12, alerts on an entry must show the actual state, coordinated with A14 |
| L1647, L1648 | A09, GA-A, GA-B | the notes of GA-01 and GA-04 to A14 are interface notes, unchanged |
| L2049, L2054, L2087, L2120 | A11, GT-24, GT-13, SH-15, LC-08 | the delivery of alerts, the notifier and the relay are A14's (pointers) |
| L2692, L2780 | A17, A20 | the messages and the sending of the e-mail stay with A14 |

### 5.3 AUDITs, STUDIES and evidence files

- PI-S013 FACT, AUDITs: 413 lines (186 table rows, 227 lines of prose). 256 belong to records of the ledger. The other 157:

| Kind | Lines | Places |
|---|---|---|
| Hand-off rows and lines (what they add: section 6) | 71 | A02 L539, L2443; A03 L1088, L1490, L3183, L3894, L4454, L4867, L5334, L5383; A04 L1286, L1948, L4205, L5047; A05 L734, L2396, L2724, L2970, L3278, L3333; A06 L1521, L2272, L3232, L4015, L4956, L5218, L5981, L6634; A07 L1211, L3803, L4437; A08 L3430, L3441; A09 L1188, L2098, L3522, L3922; A10 L1442, L1844, L2217; A11 L2443, L4071, L5840, L7674, L9331, L10352, L11681, L12136, L12140, L12141, L12142, L12143, L12144, L12145, L12146; A12 L704, L1745, L2067; A13 L708, L901, L1147, L1171; A16 L826, L1135, L1167; A17 L521, L920, L1109; A20 L490, L647, L846 |
| Lists of boundaries and coverage | 23 | A01 L2574, L2581; A03 L1135; A05 L24, L3556; A06 L24, L4079, L6866; A07 L24, L4689; A08 L23; A09 L23, L3266, L3273; A10 L2364; A11 L25, L7659; A12 L26; A13 L25; A16 L25; A17 L25; A20 L25, L55 |
| Other lines: an item of the ledger quoted at another place, sources, open points | 63 | A01 L2653; A03 L1307, L3600; A04 L3732, L3803; A05 L2113, L2141, L2523, L2813, L2999, L3106, L3562; A07 L1243, L3778, L4246; A08 L592, L716, L718, L1257, L1682, L3096, L3103, L3214; A09 L5, L62, L162, L232, L586, L640, L826, L858, L1181, L1211, L2132, L3293, L3328, L3480, L3550, L3558, L3586, L3915, L4068, L4242, L4363, L4532; A10 L1064, L1066, L1584, L1702, L1914, L2431; A11 L538, L1074, L1516, L10914, L11735, L11762, L11789, L12685, L12710, L13249, L13265; A20 L662 |

- PI-S014 FACT, counted and not listed: STUDIES 67 lines (A01 3, A02 7, A03 6, A04 1, A05 9, A06 9, A07 7, A08 4, A09 4, A10 0, A11 1, A12 2, A13 2, A16 4, A17 5, A20 3); evidence files 298 lines (A01 28, A02 70, A03 33, A04 38, A05 24, A06 16, A07 15, A08 5, A09 9, A10 4, A11 20, A12 3, A13 1, A16 15, A17 13, A20 4).

### 5.4 Records that touch A14's subject, whether or not they name A14

- PI-S015 FACT: 42 rows of the AFR name a file or a function of A14. 38 of them stand in this ledger. The other four are context: A03 G-21 (who can read the log files), A03 G-27 (the rule on lock files), A03 G-59 (`reconstruct_excursions.py --dry-run` can write a CRITICAL alert file; the two calls are in CS 2.4) and A16 SD-01 (programs that read the job registry; CRA is one).
- PI-S016 FACT: of the 1,721 rows of the AFR, 117 more speak of an alert, a notifier, an alert file or an e-mail in their finding or behaviour without standing in this ledger (word search over the columns for component, area, finding and actual behaviour). They belong to their topics; the list serves the AUDIT, so that no point is counted twice: A01 S-11, C20, M-37; A02 F-09, F-10, K-17, K-28; A03 U-24, G-06, G-07, G-09, G-19, G-20, G-24, G-28, G-58, G-59, J-03, J-09; A04 AU-09, AU-10, AU-13, TT-06, TT-15, TT-17, TT-19, TT-26, MO-49; A05 LF-03, LF-05, LF-06, LF-18, IN-09, IR-02, IR-06, FB-01, FB-02, FB-05; A06 WI-04, WD-04, CK-06, CK-10, CK-11; A08 VO-15, SC-10, XW-02; A09 PD-11, PD-12, PD-13, FL-10, GA-08; A10 AE-09, AS-02, AS-10, AL-01, AL-02, AL-07, AL-10; A11 FP-10, RQ-03, RQ-21, RQ-26, RQ-30, SB-08, SB-17, SB-25, SB-29, XF-19, XF-29, GT-20, GT-25, SH-03; A12 AM-05, AM-12, EQ-21, AR-06, AR-07, AR-13, AR-14, AR-15, AR-17, AR-25, AR-27, AR-28, AR-42, AR-47, AR-49, AR-50, AR-51, EJ-02, EJ-03, EJ-09, EJ-11; A13 KE-05, KE-07, KE-08, KE-10, KE-15, KE-18, BK-05, RV-05, RV-13, RV-14; A16 SD-01, JR-04, JR-13, CW-02, CW-04, CW-13; A17 UN-04, DH-05, DH-06, SE-04, SE-11; A20 NT-01, NT-02, LG-04.

## 6. What the hand-off rows add beyond the names of the records

- PI-S020 FACT: the 71 hand-off rows and lines and the row-by-row hand-offs of A01 and A02 were read one by one. Beyond the items above they name these points:

| Place in the AUDIT | Point | A14's side at the baseline |
|---|---|---|
| A01 L2157 | whether other direct sends exist beside the holiday message; the scope that the switch was meant to have | no other place sends a message to Telegram by a request of its own (CS-S002); the canary and the officer only ask whether the token is known (SR-S030). Three kinds of way do not pass the switch (NS-S013). The meant scope: AUDIT |
| A01 L2160, L2165, L2183 | self-test of a start that is broken off; stop function; the private e-mail function | CM-S021, CM-S023; CM-S036; NS-S054 |
| A02 L539 | the watcher answers every error of the settings with a text on the error output and code 1, also when the auditor blocks | SW-S011: one bad file of eight stops the alert e-mails; the service tries five times |
| A02 L2365, L2368 | factory notifiers: fixed names, constructor's defaults, no channel switches, no e-mail route; the fixed 15 seconds and the meaning of `use_tls` | NS-S005, NS-S007; NS-S026, NS-S051 |
| A02 L2369 | the working folders of units and cron lines | the watcher's unit sets the project folder (AWU L16); a file reaches it only from there (SW-S005; CS-S071) |
| A03 L1490 | delivery during a loop of refused starts | each refusal one new file, no memory of equal files; more than three waiting files become one digest (SW-S001, SW-S023, SW-S025) |
| A03 L3894 | which source governs the alert file when Telegram is off; whether each caller of `write_sentinel=False` has its own e-mail way | the switch governs (NS-S012); each of the four callers has a file of its own or sends one again (NS-S015; CS 2.1, CS 2.4) |
| A03 L4454 | texts of the watcher that describe a timer and one pass | SW-S010, SW-S054; SW-P12 |
| A03 L4867 | whether a failed drill was meant to alert | no alert exists (CM-S002, CM-S012); the intention: AUDIT |
| A04 L1286 | delivery of "TOKEN EXPIRED" and "KITE IP NOT ALLOWLISTED" | both CRITICAL by MAIN's notifier, so message, alert file and e-mail; marked as sent before the send (CS 2.2, L203 and L917; CS-S082) |
| A06 L5218; A09 L1181, L1188, L3915 | fixed words in the signal message ("(LIMIT)", "Timeout: 10 min", "Smart TGT: enabled") | sent unchanged; A14 checks no text (CS 2.3, L545; NS-S041) |
| A07 L1211 | registrations of strategies go out through the alert file, "the CRITICAL path" | the file is written at every notice and has no word of severity (CS-S070) |
| A07 L1243 | how ERROR is delivered compared with CRITICAL | NS-S011 |
| A07 L3803 | a signal that is processed again is announced again | no memory of earlier messages (NS-S001) |
| A09 L2098 | a warning at 80 % and an alert at 100 % of the daily trade cap | no call site (CS 2.3) |
| A09 L3558 | what remains of a failed WARNING beside the audit line | by A14's code nothing; no program evaluates that line (NS-S036; SR-S001) |
| A10 L1442 | how long the send can hold back the cancellation at the broker | up to 8 seconds and what lies outside them (NS-S023, NS-S024) |
| A11 L12144, L12146 | sending in the caller's thread; whether log lines reach the operator | NS-S028; SR-S006 |
| A13 L708 | messages for a clear and for a spared position, "if wanted" | no call site (CS 2.2); whether one was meant: A13's record |
| A16 L826, L1135 | the policy of the job messages; the marker of the e-mail path; a WARNING that reaches nobody | CM-S003; SW-S034 to SW-S036; NS-S036 |
| A17 L521, L920 | the watcher's unit and the environment file; "success" with the switch off | SW-S050, SW-S051; NS-S012, NS-S016 |
| A20 L647, L662, L846 | no check of the morning asks for the sign-in of the alert e-mail | the canary signs in once a day at 08:20 (NS-S074; SR-S032); the pre-flight asks for the unit's state and the number of waiting files (SR-S030) |

  The other rows repeat the items of sections 2 and 4.

## 7. Points for the AUDIT (no classification)

- PI-P01: the items with disposition A are examined on A14's side together with the P-points of the other evidence files. Where an A14 point has the same mechanism as an inherited item, the inherited ID stays and no second finding is made. This concerns above all: A01 C10e, C19, C30; A02 K-15, K-16, K-18, K-19, K-20; A03 H-14, E-01 to E-04, E-12, G-01 to G-05, G-10, G-57, Z-08; A05 LF-02, IR-03; A06 PQ-03, ET-03; A07 SL-08, SL-10, SL-23; A10 AS-08, AL-04; A12 AR-21, AM-02; A13 BK-07; A16 CW-01, CW-06, CW-07, CW-11, JR-16, SD-09; A17 UN-02, SE-05, SE-06; A20 LG-01.
- PI-P02: before the AUDIT opens a finding of its own it searches the rows of PI-S015 and PI-S016 and the A15 parts already recorded (among them A02 K-17) for the same mechanism.
- PI-P03: questions that Rama has answered or left open stay as they are; the AUDIT may add A14's facts to them and asks none of them again.
