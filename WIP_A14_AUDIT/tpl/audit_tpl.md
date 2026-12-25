# A14 — AUDIT: Alerts and notifications

**Status:** {{STATUS}}
**Date:** 2026-12-25
**Revision history:** {{REVHIST}}
**Purpose and scope:** The comparison of how the legacy system makes and delivers its alerts with what was intended, for the whole A14 scope of the Master System Investigation Index (entry A14; D-74): the notifier for Telegram, the alert files, the recorder of delivery results, the alerts about scheduled jobs, the notices of the MIS square-off, the watcher that turns alert files into e-mails, and its service; and, for the sending, its result and its failure only, the places in the files of other topics that hand an alert over. It examines the 52 points and the 16 UNKNOWN items of the A14 STUDY, which stand beside its 222 statements as groups of their own, and A14's side of the items that the closed topics and the Open Issues Register leave with this topic. It records MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED (Document 04, section 5.4). It decides no treatment and no intent.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 25-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with text searches, scripts that read the files as text, and read-only `git` commands; nothing in it was written, run, imported, tested or installed, and no messaging, mail, broker, machine or other service was contacted; `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` were excluded from every search and none of them was opened (D-07). Project records: algocore_system `main` at `8c7fcaa09e99034b4bfea082ab860d86d216f700` (written `8c7fcaa0`), read only.
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A14 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25, D-36, D-73 and D-74; the A14 opening direction (ChatGPT, 24-Dec-2026) and ChatGPT's priorities for this AUDIT (25-Dec-2026); the A14 STUDY (`A14_STUDY_2026-12-24.md`) and its seven evidence files; `evidence/A14_AUDIT_INTENT_SOURCES_2026-12-25.md`; the A01 AUDIT, section 1.6 (the KNOWN DEFECT rule), and the A09, A12, A13, A16, A17 and A20 AUDITs, section 1.6 (its readings); the AUDITs and approved records of A01 to A13, A16, A17 and A20 at the records cited; the Open Issues Register and the Audit Findings Register (read only; neither changed).

Record IDs: SV-nn (severity and channels; section 5), DV-nn (results and delivery state; section 6), WT-nn (the watcher; section 7), OW-nn (order and waiting; section 8), NC-nn (calls that cannot send or that nobody checks; section 9), JN-nn (job alerts and square-off notices; section 10), TE-nn (traces, readers and texts; section 11). Statement IDs NS-, SW-, CM-, CS-, SR-, FI- and PI-Snnn, the points (-Pnn) and the UNKNOWN items (-Unn) are those of the STUDY's evidence files, unchanged. IS-nnn and IC-nn are rows of the intent-sources file. "Place" with a number is a row of the table in section 8.1. An ID of another topic carries its topic (A03 E-01, OIR A01-15).

## 1. Purpose, scope, method and rules

### 1.1 Purpose

This is the AUDIT of topic A14 (Document 04, section 4, step 6). It classifies; it does not decide. No treatment, no repair and no design for the new system is proposed. Section 15 is the proposal for the Audit Findings Register; the register itself is not changed here.

### 1.2 Scope

- The eight files of D-74 (A1; FI-S001, FI-S002), 2,671 lines: `alerts/__init__.py`, `alerts/telegram_notifier.py`, `alerts/critical.py`, `alerts/delivery.py`, `alerts/cron_alerts.py`, `alerts/mis_squareoff_notifier.py`, `scripts/alert_watcher.py` and `deploy/systemd/alert-watcher.service`.
- In the files of other topics the places that hand an alert over, for the sending, its result and its failure only (CS-S001 to CS-S005), and the places that give A14's files their settings, start them or read what they leave (FI-S010).
- Of the STUDY three separate groups of IDs: the 222 statements (section 2.9), the 52 points and the 16 UNKNOWN items (section 2.2). Besides, the 13 calls before an action and the four calls that do not fit (section 2.3), and the inherited items (section 4).

### 1.3 Boundaries

- A14 owns the making and the delivery of alerts, the watcher's logic and its unit file. The event, its meaning and the decision behind it stay with the topic that produces it (D-74, A1). The settings are A02's; the database and its alert table A03's; the logs, the dashboard, the monitoring programs and the reports A15's; the declared times, the job registry and the heartbeats A16's; the installation, the environment file and the packages A17's; the tests A19's; the pre-flight's own report A20's.
- The programs that write an alert file themselves are kept apart from the severity steps of `send()`: such a file never passes them (ChatGPT's review of the STUDY, 25-Dec-2026; section 5.1).
- **Findings of A01 to A13, A16, A17 and A20 keep their IDs, classifications, owners and statuses and are not raised again.** Where one of them touches A14, the A14 record or section 4 names it and states A14's side only.
- The register entries of sections 4.3 and 14.4 stay as they are: they are not asked again, not inferred and not settled here.
- Paper mode is not audited (project rule 9). Tests are read as stated expectations, by name and at the lines cited, and were not run.

### 1.4 Baseline and runtime limit

All lines are at `970aabf3`. A call, a setting, a unit file, a declared job, a line in a log, an answer 200 of the Telegram interface or the file name `.delivered` proves what section 6.1 says of it and no more; none of them proves that a person got a message (Document 06, section 4.2). The baseline holds no log, no alert file, no failed-alerts log and no mail of the old system (FI-S032), and the legacy machines no longer exist (reported by Rama on 05-Oct-2026; Document 06, section 4.2). So a statement about behaviour says what the text does when it is reached; what ran, what went out and who read it is UNKNOWN / NOT ESTABLISHED, and legacy texts about runs are HISTORICAL, also where they quote an output.

### 1.5 Method

- The seven steps of Document 08, section 6: from the STUDY's statements to the sources of the intent in every family of Document 04, section 5.1; every route of an alert, from the call to the last place where the program knows of it; limits and constants; every kind of Document 04, section 5.3; then a result with every field of section 5.4.
- The intent-sources file was written first. Then the seven parts followed the priorities A to G of ChatGPT's direction of 25-Dec-2026 (section 2.5). A point of the STUDY is not a finding: each was tested against its sources. {{N_NOISSUE}} of the 52 points bring no ISSUE of their own ({{NOISSUE}}).
- The lines on which a record rests were read again at the baseline for this AUDIT. So were the 13 calls before an action, one by one, with their guards and with what follows them, and every way that ends a pass of the watcher (section 7.1). All 69 direct alert calls of the trading program were then read for what follows them in the same thread; nine more stand before a further step of trading (section 8.1). All calls of a notifier outside the tests were compared, with Python's own syntax reader, with the parameters of the function that they name (section 9.1).
- Rules of the tools underneath come from published texts, named at their place: the text of Python's library in the versions 3.12 and 3.13, which agree at the places used (WT-01, WT-04, WT-05; a legacy text of July 2026 gives version 3.12.3 for the machine, A17 DK-S012), the texts that the STUDY cites (NS-S024, SW-S028, SW-S051), and the published program of the Telegram interface's server (OW-33).
- Read-only scripts checked the {{N_IS}} rows of the intent-sources file against the lines that they name and every quotation in the records against the text of the source files, and made the counts, the "Cited by" column and the tables of sections 2, 4, 15 and 16.
- Claude did the fieldwork and wrote both files alone (D-74, D3). The drafts were saved to the temporary branch `wip/a14-audit` after each part; that branch is never merged (D-17). The check: section 17.1.

### 1.6 Results, labels and the KNOWN DEFECT rule

- **MATCH:** the program does what the sources intend. **ISSUE:** a difference from the intent; a conflict between sources that the code resolves one way; or, without an established intent, a weakness of a kind of Document 04, section 5.3, that the code itself shows. **UNKNOWN / NOT ESTABLISHED:** the answer needs runtime evidence that does not survive. A missing source alone makes no ISSUE. A record with a MATCH part and an ISSUE part counts as ISSUE.
- Every legacy source of an intent is HISTORICAL. Each record names the strongest kind of source first: a locked decision, a setting or the build instruction, and after it comments, commit messages, tests and notes; where no decision speaks of the case, the record says so or cites only what there is. Where sources conflict, the conflict has a number (IC) or is named in the record that it concerns; no source is chosen.
- **"Minor":** the case changes no order, exit, close, stored status, capital figure or alert. **"Latent":** the case needs an input, a configuration, a wiring or a machine other than the committed or documented one. Each word is used only with its basis. For A14 an alert is changed when a message is lost, held up, sent twice, sent by another way or given another severity; a field of a log line is no stored status.
- **KNOWN DEFECT** (the A01 AUDIT's rule, unchanged) needs all four: (a) the code has a mechanism for the case; (b) by the language semantics it fails for certain whenever the case occurs; (c) the case is one that the code or a source says it handles and it can arise under the documented set-up; (d) the outcome contradicts every source found. The readings of the A09, A12, A13, A16, A17 and A20 AUDITs apply: (b) fails for unwired mechanisms, for mechanisms that work as their sources intend and for outcomes that are not certain; (c) fails for a case outside the documented set-up or one that neither the code nor a source says it handles, and is not established for a failure that is not shown to arise under the documented set-up; a missing or malformed input that a check exists to refuse belongs to the documented set-up (A01 C2). A conflict between sources makes (d) fail.
- **Contested:** all four conditions hold on one reading and not on another. Both readings are stated and the label is not given.
- **Result: KNOWN DEFECT (provisional) given {{N_GIVEN}}** ({{KD_GIVEN}}); **contested {{N_CONT}}** ({{KD_CONTESTED}}). "Provisional" is the word of the A01, A10 and A12 AUDITs: the label stands for ChatGPT's review and says nothing about whether the case ever occurred. Labels that earlier topics gave stay theirs.

### 1.7 Record fields and short names

- Each ISSUE or UNKNOWN record has the eleven fields of Document 04, section 5.4, as the A13, A16, A17 and A20 AUDITs used them. MATCH records are table rows with the same content in short form. In each part the ISSUE and UNKNOWN records come first; MATCH rows begin at 30; numbers that do not appear, JN-05 among them, are not used.
- Short names are those of the STUDY's evidence files. A14's files: TN `alerts/telegram_notifier.py`; CRT `alerts/critical.py`; DEL `alerts/delivery.py`; CRA `alerts/cron_alerts.py`; MSN `alerts/mis_squareoff_notifier.py`; AW `scripts/alert_watcher.py`; AWU `deploy/systemd/alert-watcher.service`. Files of other topics: MAIN `main.py`; OPL `orders/order_placer.py`; ORR `orders/order_reconciler.py`; MIS `orders/mis_autosquareoff.py`; KSW `capital/kill_switch.py`; OFF `scripts/cron_officer.py`; CAN `scripts/monitoring_canary.py`; HBT `utils/cron_heartbeat.py`; LOG `core/logger.py`; CFL `core/config_loader.py`; SYC `config/system_config.yaml`; CRON `deploy/cron/trading-system.cron`. OIR is the Open Issues Register and AFR the Audit Findings Register of the project.
- "The machine" is the production server; "the notifier" the code that sends to Telegram; "the factory" its two functions that make a notifier for a script from two fixed names, while the trading program makes its own from the settings; "alert file" the file that stands for a CRITICAL alert or a report (the code says "sentinel"); "the watcher" the program that sends alert files by e-mail; "the switch" the setting `alerts.telegram.enabled`; "the target" the Telegram chat; "the failed-alerts log" the file for alerts that Telegram did not take; "a producer" the part of another topic in which the event happens; "a job" a program that the declared times start. The way of the watcher is the mail way; the notifier's own way by mail, which stands beside it, is called its own mail, its own route or the mail route.

### 1.8 Security

The project's rule, word for word: "Never write passwords, API secrets, tokens, TOTP secrets or other credential values into any file; name the type and location only." No credential value, address, chat identifier, name of a recipient, account label or machine path is written here; where a cited text holds one, it is left out or a neutral placeholder such as [EMAIL ADDRESS REDACTED] stands in its place (ChatGPT's direction of 25-Dec-2026, part D). Names of settings and of environment variables are names, not values. D-07 is in force: this AUDIT looked for no credential and states no suspicion of a leak; whether logs or texts of the old system hold credential values was not examined.


## 2. Coverage

### 2.1 By part

{{T_PARTS}}

### 2.2 The 52 points and the 16 UNKNOWN items of the STUDY

Both groups stand beside the 222 statements (section 2.9). Of the 52 points, 12 come from the NS file, 12 from the SW file, 10 from the CM file, 8 from the CS file, 7 from the SR file and 3 from the PI file.

{{T_POINTS}}

ISSUE records that no point leads to: {{NOPOINT}}. They come from the intent sources and from the second reading of the code for this AUDIT. The other records that a point does not list are MATCH rows for the rest of the scope.

### 2.3 The 13 calls before an action and the four calls that do not fit

- **13 calls** (CS-S050): every one stands in the table of section 8.1 with its guard, its limit, the use of its result and what follows it. No. 7 is held by A10 AS-08. The other twelve are counted in OW-01 as one finding, together with nine more calls that the second reading found (nos. 14 to 22).
- **Four calls** (CS-S042): the first four rows of the table in section 9.1. One is a finding of A14 (NC-01). The other three are held by A12 AM-02, A10 AL-04 (with A11 FP-13) and A16 CW-07 and are not counted again.

### 2.4 The direction's nine groups of questions

The STUDY answers them as facts. This table shows where the AUDIT compares the answer with the intent.

{{T_QUESTIONS}}

### 2.5 ChatGPT's priorities for this AUDIT, A to G

{{T_CHECKS}}

### 2.6 The twelve defects that the old project had written down itself (SR-S070; SR-P06)

{{T_DEFECTS}}

Such a text makes no KNOWN DEFECT: the label follows from the four conditions of section 1.6 alone. It is given here for nos. 1, 3 and 5 (the last for the word `WARN` in alert files).

### 2.7 The kinds of Document 04, section 5.3

{{T_KINDS}}

### 2.8 The repeated search for earlier records

PI-P02 asks for a search before a finding of A14 is opened. It was made on 25-Dec-2026 in two ways. The 117 rows of PI-S016 and the 42 rows of PI-S015 were read again by their titles: 38 of the 42 stand in the hand-off ledger, and the other four (A03 G-21, A03 G-27, A03 G-59 and A16 SD-01) are context. Then the names of the functions, states, settings and files behind each new record were searched, by a script, in the AUDITs of the sixteen closed topics, in the lines that speak of an alert, a message, an alert file, a mail or the watcher, and the records found were read. In the check of this AUDIT the search was made once more, by the way in which each fault comes about and by the line numbers of its places. No earlier record holds a new one as a whole. Where one holds a part of it, one of its places or the event behind it, the A14 record names it and leaves it as it is:

{{T_NEAR}}

For the other seven ISSUE records (DV-08, WT-04, WT-07, OW-03, JN-03, TE-02 and TE-06) no near earlier record was found.

### 2.9 The statements of the STUDY and the intent sources that no record cites

{{STMT_COUNT}}

{{UNCITED_IS}}

## 3. Sources of the intent (summary)

- The intent-sources file holds {{N_IS}} rows in {{N_FAM}} groups, {{N_IC}} conflicts and what the legacy files attribute to Rama. Numbers between the groups are not used. The rows take the texts that state an intent, a rule or an expectation; reports that only repeat one were left out. Passages that tell of real messages are taken only where the question is what arrived (IC-11), and they stay HISTORICAL.
- **What the sources agree on:** the severity decides the way, and an INFO or a WARNING that Telegram does not take may be lost (IS-001, IS-277); a CRITICAL writes its alert file first (IS-028, IS-030); the way by mail is a program of its own, which survives a crash of the trading program (IS-003, IS-100); nothing about an alert may break, or stop, the action that it reports, and its failure must stay visible (IS-107, IS-256); that a provider takes a message is not its arrival at a person (IS-127, IS-132); a mail that went out is not sent again (IS-060).
- **Where they differ, and the code follows one side or none:** the 20 conflicts IC-01 to IC-20 (intent-sources file, section 3). Section 14.3 lists them with their records. The two that carry a question are what the switch was meant to turn off (IC-03) and whether a message comes before or after the action (IC-14).
- **Where no source was found:** on which settings the watcher may depend (WT-09); an error at the closing command of a mail session (WT-04); a pass of the square-off that breaks off (JN-06) and its notices on a day without trading (JN-07); a request that the interface took although the answer came too late (section 6.1); an order of preference at the one limiter (section 8.1); one message for each event (section 9.1); a sign that a person has read an alert (section 6.1; NS-S019). Where the code shows a weakness in such a place, the record says that it rests on the code alone.

## 4. Inherited items: A14's side

The hand-off ledger (`evidence/A14_PRIOR_TOPIC_HANDOFFS_2026-12-24.md`) lists every item with its recorded classification and status: 104 entries of owner rows (103 items), 20 items of A11 and 46 records that name A14 in their Owner text (PI-S001, PI-S002, PI-S004), together 169 items. For this AUDIT a script compared the ledger again with the Audit Findings Register, the Open Issues Register and the A14 rows of the approved records: 119 items have their row in the register, 49 are MATCH records without one and one was merged into others; no difference was found. This section adds only the A14 record that answers each item. No earlier record is changed, re-classified or counted again.

### 4.1 The {{N_INHA}} items that were to be examined further (disposition A)

{{T_INHA}}

### 4.2 The {{N_INHR}} items that were only read again (disposition R)

The A14 record beside each item describes the same code. "None" means that A14's files have no part in it, or that the STUDY's statement says all there is.

{{T_INHR}}

### 4.3 The 15 entries of the Open Issues Register whose Owner field names A14

They stay as Rama answered them. The table says what A14's files do; it answers no question about the past.

{{T_OIR}}

### 4.4 The {{N_INHC}} items for context (disposition C)

{{T_INHC}}

### 4.5 The 49 MATCH records among the items

They were read beside the A14 records for the same code: 45 of section 4.2, A06 EV-23 and A16 CW-38 of section 4.1, A02 V-42 and A09 RE-16 of section 4.4. None is contradicted. One sentence in the MATCH part of an ISSUE record, A06 PQ-03, does not hold at the baseline (NC-01; section 14.4).

### 4.6 What the hand-off rows add (PI-S020)

The rows and lines in which the closed topics hand A14 something name these points besides the records above. The first column gives the line in the topic's AUDIT.

{{T_S020}}


## 5. Part SV — {{TITLE_SV}}

### 5.1 Scope and search

Read for this part: the NS evidence file, sections 1, 2, 5, 6 and 8; the SW file, sections 1, 3 and 4; the CM file, sections 1 and 3; the CS file, section 6; the ways of TN, CRT, MSN, CRA and AW from the call to the last word of severity; the places that name a severity or write an alert file themselves. Sources: the locked decisions on alerts (G8 and the groups TG, CR and AW), the build instruction of the alert files and the instruction of April 2026 on the channels, the settings with their comments, the texts of the files and of the calls, the commit messages, the audit notes of July and August 2026, the tests.

{{SV_0}}

### 5.2 ISSUE and UNKNOWN records

{{SV_REC}}

### 5.3 MATCH records

{{SV_MATCH}}

### 5.4 Earlier findings that A14 leaves where they are

Every finding and open item of A01 to A13, A16, A17 and A20 that a record, a row or section 5.1 names, listed by a script; each keeps its ID, result, owner and status: {{SV_EARLIER}}.

### 5.5 Hand-offs

A01: the message at a start on a holiday, which goes out beside the switch (SV-04). A07: the registry's report without a word of severity (SV-03). A15: the canary's alert file, for which the missing word is right (SV-38). A16 and A20: the word `WARN` in their reports (SV-01).

## 6. Part DV — {{TITLE_DV}}

### 6.1 Scope and search

Read for this part: the NS evidence file, sections 3, 4, 6 and 7; the SW file, sections 3, 4 and 7; the CM file, section 3; the CS file, section 7; the SR file, sections 1 and 7; the results of TN, DEL, MSN and AW at every place that sets, writes or reads one. Families of sources as in section 5.1; besides, the legacy texts that tell of messages that arrived or did not.

{{DV_0}}

### 6.2 ISSUE and UNKNOWN records

{{DV_REC}}

### 6.3 MATCH records

{{DV_MATCH}}

### 6.4 Earlier findings that A14 leaves where they are

As in section 5.4, for this part: {{DV_EARLIER}}.

### 6.5 Hand-offs

A01: the wiring of the two channels of the square-off notices (DV-01). A15: what the canary and the liveness probe take as a good way when the switch is off (DV-02); the logger, whose fields only the trading program's log prints (DV-07).

## 7. Part WT — {{TITLE_WT}}

### 7.1 Scope and search

Read for this part: the SW evidence file whole; the SR file, sections 1 and 4; AW, CRT and AWU whole; at the interface the settings classes of the mail, the canary, the pre-flight's checks of the service and the system manager's report. Families of sources as in section 5.1; besides, the runbook, the guides for the installation and the notes on the days of July 2026 on which the mail server refused the sign-in.

{{WT_0}}

### 7.2 ISSUE and UNKNOWN records

{{WT_REC}}

### 7.3 MATCH records

{{WT_MATCH}}

### 7.4 Earlier findings that A14 leaves where they are

As in section 5.4, for this part: {{WT_EARLIER}}.

### 7.5 Hand-offs

A02: the settings class that asks for the name of the password's variable and not for its value (WT-01); the loader that refuses all eight files together (WT-09). A03: the state files of the watcher (WT-02). A15 and A20: the counts of waiting files, which see no file that was given up (WT-03); A15: the canary's rule for a stable service (WT-08). A16: the declared deletion of `.delivered` files (WT-06). A17: the installation of the unit (WT-14).

## 8. Part OW — {{TITLE_OW}}

### 8.1 Scope and search

Read for this part: the CS evidence file, sections 4 and 5; the NS file, sections 3 and 6; the CM file, section 3; all 69 direct alert calls of the trading program with what follows them, and each call of the table with the lines before it and the function behind it; the limits of TN, DEL and MSN. Families of sources as in section 5.1; besides, the texts at the places of the table and the commit messages on the order of message and action.

{{OW_0}}

### 8.2 ISSUE and UNKNOWN records

{{OW_REC}}

### 8.3 MATCH records

{{OW_MATCH}}

### 8.4 Earlier findings that A14 leaves where they are

As in section 5.4, for this part: {{OW_EARLIER}}.

### 8.5 Hand-offs

The order at each place belongs to its owner: A13 (places 1, 4 and 5), A06 (place 2), A10 (places 3, 7 to 11, 14 and 20), A04 (place 6), A11 (places 12, 13, 14 and 19), A12 (places 15 to 18 and 22) and A15 (place 21); A14's side is the length of a send (OW-01, OW-02). A12: the pass of the square-off, which waits for its notices (OW-04).

## 9. Part NC — {{TITLE_NC}}

### 9.1 Scope and search

Read for this part: the CS evidence file, sections 1 to 3, 5 and 7; the NS file, sections 2, 5 and 7; the SR file, sections 1 and 5; all calls of a notifier or of DEL in the production code with the code around them. Families of sources as in section 5.1; besides, the contract of 09-Aug-2026 for the results of sends, with its commit messages and tests.

{{NC_0}}

### 9.2 ISSUE and UNKNOWN records

{{NC_REC}}

### 9.3 MATCH records

{{NC_MATCH}}

### 9.4 Earlier findings that A14 leaves where they are

As in section 5.4, for this part: {{NC_EARLIER}}.

### 9.5 Hand-offs

A06: the call of a function that does not exist (NC-01). The owners of the fourteen places whose mark is set before the send: A01, A04, A05, A06, A10, A11, A12, A13 and A15 (NC-03). A15: the evidence recorder, whose error in a message leaves nothing (NC-02). A01, A12 and A13: texts that say "sent" (NC-04). A05: the comment that calls the feed's message CRITICAL (section 9.1). The calls for which nothing is sent stay with the owners named in section 9.1.

## 10. Part JN — {{TITLE_JN}}

### 10.1 Scope and search

Read for this part: the CM evidence file whole; the SR file, section 4; CRA and MSN whole; at the interface the timer of the jobs, the wiring in MAIN, the calls of MIS and the settings of the square-off times. Families of sources as in section 5.1; besides, the header texts of both files, the commits that built them and the notes of August 2026 on the square-off.

{{JN_0}}

### 10.2 ISSUE and UNKNOWN records

{{JN_REC}}

### 10.3 MATCH records

{{JN_MATCH}}

### 10.4 Earlier findings that A14 leaves where they are

As in section 5.4, for this part: {{JN_EARLIER}}.

### 10.5 Hand-offs

A01: the wiring of the notices and the link between their channels (JN-02, JN-03, JN-04, JN-07). A12: a pass that breaks off, which reaches nobody (JN-06), and the event's number, which it is never given (JN-03). A16: the status word that decides over a job alert, and what a job found (section 10.1).

## 11. Part TE — {{TITLE_TE}}

### 11.1 Scope and search

Read for this part: the SR evidence file, sections 1 to 6; the NS file, sections 4 and 8; the headers and comments of A14's eight files, the alert part of the settings file and its classes; the programs that look at what an alert leaves; the texts of the calls, for the numbers in them. Families of sources as in section 5.1; besides, the foundation rules, the map of the system and the guides.

{{TE_0}}

### 11.2 ISSUE and UNKNOWN records

{{TE_REC}}

### 11.3 MATCH records

{{TE_MATCH}}

### 11.4 What an alert leaves behind, and the earlier findings that A14 leaves where they are

{{TE_4}}

As in section 5.4, for this part: {{TE_EARLIER}}.

### 11.5 Hand-offs

A01, A15, A16 and A20: checks that ask for what the ways need (TE-03). A02: the comments of the settings file (TE-04). A15: the two programs that hand log lines to a language model (TE-05), the daily report without a row on the alert limits (TE-06), the dashboard (section 11.4). A15 and A18: two programs whose texts always give Telegram as a way of their alert file (section 11.1). The producers: the numbers in their alerts (TE-01) and the headings of the short forms (TE-02).

## 12. Notes on the STUDY

The STUDY is not changed here. For the RECONCILED TOPIC RECORD:

- **Statements that need a condition or a correction:**
  - NS-P12 counts the six fields of the result among the texts of TN and DEL that no longer fit. This one fits: the result has six fields (TN L173-180). The other three texts stand in the table of section 11.1.
  - NS-S027 describes by a library's page where the interface puts the waiting time after an answer 429. The published program of the interface's server also writes it into the header that TN reads, whenever there is a waiting time (OW-33).
  - SW-S011 names the errors that end the watcher at its start. A contradiction between two trading settings is one more (CFL L2062-2080; WT-09).
  - SW-S029 (b) says that an error while saying goodbye to the mail server counts as a mail error after the message was accepted. It does the same after a refused sign-in, and then hides the refusal (WT-04).
  - SW-S032 lists what the watcher hands to Telegram. The time of the alert is not among it (WT-07).
  - SW-S040 lists what ends a pass. A body that is not a text does so too (section 7.1).
  - CS-S050 names the 13 calls that stand before an action. When all 69 direct alert calls of the trading program were read for what follows them, nine more were found that stand before a further step of trading (section 8.1, nos. 14 to 22). Where such a call announces an action, that action has come first, as CS-S051 says; what waits is another step.
  - CS-S081 names three texts of the trading program that say that an alert was sent. The reconciler stores two more: ORR L1878-1882 and L4563 (NC-04).
  - CS-S082 names ten marks that are set before the result is known. Seven more were found: MAIN L1422 and L1528, `data/live_feed.py` L767, `orders/cnc_gtt_monitor.py` L309 and L661, ORR L1839 and `core/evidence_contract.py` L638 (NC-03).
  - CM-S009 says that INFO lines have no output in the ten jobs. In one, `trade_journal`, they have (`scripts/trade_journal.py` L153; JN-01).
  - CM-S025 says that the state `PASS_1_DEGRADED_TO_MARKET` leaves an INFO line. The function that would write it is called nowhere (A12 AM-01), so the line cannot come.
  - CM-S031 says that one critical state can hold a pass for up to about 10 seconds. One of these states is reported before the first exit, when the time is already short (MIS L490-497; OW-04).
  - SR-S061 finds two texts that contradict each other about whether a mail arrived. More texts speak of it: the head of the text of 25-Jul-2026, which SR-S060 reports as not observed (IS-303), and the passages IS-248, IS-317 and IS-319 (IC-11, DV-10).
- **Facts that the STUDY does not state are used here;** the record names its own reading in its evidence field. The main ones are: which error a missing password raises and that no clause catches it (WT-01); that a CRITICAL message of the notifier bears the time of its sending, also when the watcher sends an older alert (WT-07); what follows each direct call of the trading program, and the tests between the signal's message and the entry order (OW-01); the pass of the square-off that breaks off and is tried again (JN-06); the search of the history for the function that does not exist (NC-01); the calls whose error leaves nothing or an unprinted line, 15 and 8 (NC-02); that none of the 118 calls of CS-S002, nor a call of the parts' own functions that lead to them, hands over the signal's number (TE-01); the two programs that take up the audit line (TE-05); and the commit that gave the mails their present form (`6ee105b6`; SV-34).

No other statement of the STUDY was found to be wrong.

## 13. Ownership and hand-offs, by topic

The table names, for each topic, what its own files have to do with an A14 record. The owner field of a record names who owns the finding; so a topic can stand here although that field names A14 alone.

| Topic | What its owner may examine | A14 record |
|---|---|---|
| A01 | the wiring of the square-off notices and of the link between their channels; the message on a day without trading; the start's list of names; a text that says "sent"; the marks in MAIN; two calls after whose error nothing is written | SV-04, DV-01, JN-02, JN-03, JN-04, JN-07, NC-02, NC-03, NC-04, TE-01, TE-03 |
| A02 | the settings class that asks for the name of the password's variable only; the loader that refuses all eight files together; the comments of the settings file | WT-01, WT-09, TE-04 |
| A03 | the state files of the watcher; the alert table without a writer; a script whose alert error goes to a DEBUG line | WT-02, NC-02; section 11.4 |
| A04 | the token monitor's message before the soft kill and its mark; the headings of the messages of the two token scripts | OW-01 (place 6), NC-03, TE-02 |
| A05 | the feed's message, which has no way out, its mark and the comment on it; the heading of the ban list's message; three calls after whose error nothing is written | OW-35, NC-02, NC-03, TE-02; section 9.1 |
| A06 | the call of a function that does not exist; the signal's message before the entry order; the signal's number | NC-01, NC-02, OW-01 (place 2), NC-03, TE-01 |
| A07 | the registry's report without a word of severity | SV-03 |
| A09 | the message about a paused strategy | NC-34 |
| A10 | the order of message and action in the order placer; the numbers in its messages; the mark of the message about unknown sectors; three calls after whose error nothing is written | OW-01 (places 3, 7 to 11, 14 and 20), OW-35, NC-02, NC-03, TE-01 |
| A11 | the protective orders that wait for a message, and their stored mark; the emergency exit, whose hard kill waits for its message; the task that places missing targets; the exit by structure, where nothing is written after an error | OW-01 (places 12, 13, 14 and 19), OW-35, NC-02, NC-03, TE-01 |
| A12 | the messages of the reconciler before a protective stop or a soft kill, its marks and its stored texts that say an alert was sent; the daily summary; the pass of the square-off, which waits for its notices and can break off without one; the event's number | OW-01 (places 15 to 18 and 22), OW-04, JN-03, JN-06, JN-10, JN-35, NC-03, NC-04, TE-01, TE-02 |
| A13 | the messages of the daily loss limit and of the hard kill before the closing orders; the marks in the kill switch and its log line that says an alert was sent | OW-01 (places 1, 4 and 5), OW-34, NC-03, NC-04, TE-01 |
| A15 | the evidence recorder: its message before the entry order, its mark for the day, an error after which nothing is written; the canary and the liveness probe; the logger; the counts of waiting files; the two programs that hand log lines to a language model; the daily report; the dashboard; the scripts whose alert error leaves nothing or a DEBUG line | OW-01 (place 21), DV-02, DV-07, NC-02, NC-03, WT-03, WT-08, TE-02, TE-03, TE-05, TE-06, TE-10, SV-38, NC-33, TE-30; sections 11.1 and 11.4 |
| A16 | the word `WARN` in the officer's report; the officer's check of the ways; the deletion of delivered files; the results of the jobs; the wrapper of the jobs, where nothing is written after an error | SV-01, WT-06, NC-02, JN-10, TE-02, TE-03, TE-10; section 10.1 |
| A17 | the installation of the watcher's unit | WT-14, TE-10 |
| A18 | the text on the way of an alert file; the recorder of scored signals, where nothing is written after an error | NC-02; section 11.1 |
| A19 | the tests, which were read as text only | section 16.2 |
| A20 | the word `WARN` in the pre-flight's report; its checks of the ways and of waiting files | SV-01, WT-03, TE-02, TE-03 |

The operator documents of the legacy project belong to no topic (index rule 11); synthesis item S3 collects them.

## 14. For the discussion with Rama

Every ISSUE goes to Rama in one combined issue sheet after ChatGPT's review of this AUDIT (D-74, M4). This section lists what needs Rama's word; nothing is preselected, and no recollection of events is asked for.

### 14.1 Questions about the intent (2)

- **Q-01 (SV-04, DV-02; IC-03).** The switch `alerts.telegram.enabled`: was it meant to stop every kind of alert, the alert files and their e-mails for CRITICAL events included, or the messages to Telegram only?
- **Q-02 (OW-01; IC-14).** The 22 places of the trading program at which a message stands before a further step of trading (section 8.1): was the message meant to go out first, also when that step then waits for it, or was no step to wait for a message?

### 14.2 Contested readings ({{N_CONT}})

- **KD-1 (DV-02).** With the switch off the watcher takes the answer success for a message and marks the file as delivered. If the watcher's own text counts, which names a Telegram that is "disabled" and wants the file kept for the next pass: KNOWN DEFECT (provisional). If the sources of the switch count, which want that nothing goes out, and the test that wants the answer success: no label.
- **KD-2 (WT-05).** The limit of 30 seconds does not end the pass while a mail thread still runs. If it is enough that the code names the case and that a network can always stand still: KNOWN DEFECT (provisional). If, as the A09 AUDIT read the rule, the case must be shown to arise under the documented set-up: no label.

### 14.3 Conflicts of the sources that stay open

No side is chosen in any of the {{N_IC}} conflicts (IC).

- Two carry a question: IC-03 (Q-01, and KD-1 beside it) and IC-14 (Q-02).
- In five a later text names the change itself and the code follows it, so they stand with MATCH rows: IC-04 (SV-34), IC-06 (WT-31), IC-09 (WT-30), IC-15 (SV-33) and IC-20 (TE-30).
- Two rest on what an earlier or an UNKNOWN record holds: IC-11 on receipt (DV-10) and IC-16 on the table `telegram_alerts` (A03 H-14; section 11.4).
- The other eleven stay open for Rama without a question of their own, and are to be shown in the issue sheet with their records: IC-01 (SV-01), IC-02 (SV-03), IC-05 (OW-03), IC-07 (WT-03), IC-08 (WT-01), IC-10 and IC-13 (TE-04), IC-12 (OW-02), IC-17 (WT-06), IC-18 (WT-02) and IC-19 (TE-06).

For A20 Rama decided that conflicts of the last kind get no entries of their own in the Open Issues Register, because each belongs to a finding with an agreed treatment (D-73). Whether that also holds for A14 is Rama's to say with the issue sheet.

### 14.4 Open items that are not asked again

- The 15 entries of section 4.3 stay as Rama answered them. Where a record stands beside such an entry, it holds what this AUDIT found on the subject; no status changes.
- One point on an approved record. A06 PQ-03 has as its MATCH part that "worker-side expiries raise a Telegram warning limited to about one a minute", and A06's RECONCILED TOPIC RECORD (section 4.4) says that the processor "sends at most one `send_warning` per 60 s". NC-01 shows that this message cannot be sent. Neither text is changed here, and the ISSUE parts of A06 PQ-03 are not touched. Whether a note is added to A06's record is for ChatGPT's advice and Rama's decision.

## 15. Proposal for the Audit Findings Register

One line for each ISSUE and UNKNOWN record. MATCH records have no register entry, nor have the observations of sections 8.1, 9.1, 10.1 and 11.4. The register's fields on the treatment are not shown here; they are filled only after the discussion with Rama.

{{T_AFR}}

## 16. Totals and gaps

### 16.1 Totals

{{T_TOTALS}}

### 16.2 Gaps

- Runtime: nothing taken from the production machine is in the baseline, and the machine no longer exists (section 1.4). No occurrence of a finding is established; DV-10, WT-14, OW-10, JN-10 and TE-10 say what stays open.
- The last deployment that the repository records is of 02-Sep-2026, commit `686df1c8`. It holds the last change of each of A14's files except for one, commit `28469888` of 09-Sep-2026, which concerns the account label in the mails (SR-S051); whether the machine ever had that one is UNKNOWN / NOT ESTABLISHED.
- Nothing was run, so no effect was observed. What Python's library, the mail server and the Telegram interface do is taken from published texts, named at their place; a server of the time could have behaved otherwise.
- The tests were read as text only, by name and at the lines cited; their quality is A19's.
- Whether logs or texts of the old system hold credential values was not examined (D-07; section 1.8).

## 17. The check, points for ChatGPT and evidence

### 17.1 The check of this AUDIT

{{CHECK}}

### 17.2 Points for ChatGPT's review

1. Whether the four provisional labels are right: SV-01, DV-01, WT-01 and NC-01. For three of them another reading was weighed and not followed: at DV-01, that (a) fails where a result is not looked at, as A17 SE-06 was read (here the call looks at a result, and at the wrong one); at WT-01, that the documented set-up has the variable set, so that (c) fails; at NC-01, that the receiver refuses older signals first, so that (c) is not established, and that the words "DELIBERATELY untouched" in DEL accept the fault, so that (d) fails.
2. Whether the two contested readings (section 14.2) are stated fairly on both sides.
3. SV-04 and DV-02 stand beside A03 E-01 and A17 SE-06. A03 left to A14 the question which source governs the switch. Is that the right side of the line?
4. OW-01 joins 21 places in one finding and leaves one, no. 7, with A10 AS-08. Nine of the 21 (nos. 14 to 22) are not in the STUDY; the second reading found them. Is one finding right, or should the places stay with their owners alone?
5. SV-03, WT-08 and TE-05: the program behind them belongs to another topic, and A14's side is the missing word, the unit's text and the form of the line. Is it right that A14 opens them?
6. NC-03 rests on open work that the old project had named, against texts that want one message only. Is ISSUE right for the CRITICAL places, whose alert file remains?
7. TE-04 joins the texts of 17 places as one minor finding; "Held by" names where the behaviour stands. Is that the right form?
8. Whether any record repeats an earlier finding that sections 4 to 11 leave with its owner.
9. Several records use passages that the STUDY does not cite, among them texts that speak of receipt (IS-317, IS-319) and texts on a second place for the token (IS-296, IS-318). They are used as HISTORICAL only. Is the line kept in every sentence?
10. The point on A06 PQ-03 (section 14.4): is a note in A06's record needed, and when?

## 18. Evidence index

- The A14 STUDY and its seven evidence files at `8c7fcaa0`: `A14_SEND_PATH_AND_SETTINGS_2026-12-24.md` (NS), `A14_CRITICAL_FILES_WATCHER_AND_SERVICE_2026-12-24.md` (SW), `A14_CRON_ALERTS_AND_MIS_SQUARE_OFF_NOTICES_2026-12-24.md` (CM), `A14_ALERT_CALL_SITES_IN_OTHER_TOPICS_2026-12-24.md` (CS), `A14_STORED_TRACES_READERS_HISTORY_AND_LEGACY_TEXTS_2026-12-24.md` (SR), `A14_SOURCE_FILE_INVENTORY_2026-12-24.md` (FI), `A14_PRIOR_TOPIC_HANDOFFS_2026-12-24.md` (PI).
- Made with this AUDIT: `evidence/A14_AUDIT_INTENT_SOURCES_2026-12-25.md`.
- Baselines: trading-system-prod-snapshot at `970aabf3`; algocore_system at `8c7fcaa0`.
- Working material (drafts and scripts) is not committed to `main` (D-17).
