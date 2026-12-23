# A16 — AUDIT: Scheduler, cron registry and scheduled-job control

**Status:** {{STATUS}}
**Date:** 2026-12-23
**Revision history:** {{REVHIST}}
**Purpose and scope:** The comparison of what the legacy code does with what was intended, for the whole A16 scope of the Master System Investigation Index (entry A16): the cron registry, its loaders, the generator and the committed crontab, the route from a declaration to a running program, what enables or stops a job on a day, overlap and repetition, the signs a run leaves, and the programs that read them for A16 (the cron officer with its renderer, the drift check, the watchdog). It audits all 41 points and 4 UNKNOWN items of the A16 STUDY and A16's side of the items that A01 to A13 handed over. It records MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED (Document 04, section 5.4). It decides no treatment and no intent.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone with grep, sed and read-only `git` commands; nothing in it was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and none of them was opened (D-07). Project records: algocore_system `main` at `7696aa926c598c6e69f93499576c0dd7fbd2ddc8` (written `7696aa92`).
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A16; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25, D-67 and D-68; ChatGPT's investigation direction for A16 (23-Dec-2026); the A16 STUDY (`A16_STUDY_2026-12-23.md`) and its five evidence files; `evidence/A16_AUDIT_INTENT_SOURCES_2026-12-23.md`; the A01 AUDIT, section 1.6 (the KNOWN DEFECT rule), and the A09, A12 and A13 AUDITs, section 1.6 (its readings); the A01 to A13 AUDITs at the records cited; the Open Issues Register and the Audit Findings Register (read only; neither changed).

Record IDs: SD-nn (the declaration, section 5), JR-nn (the runs, section 6), CW-nn (the watchers, section 7). Statement IDs DG-, HB-, OF-, SI- and HT-Snnn, the points (-Pnn) and the UNKNOWN items (-Unn) are those of the STUDY's evidence files, unchanged. IS-nnn and IC-nn are rows of the intent-sources file. An ID of another topic carries its topic (A03 J-03, OIR A03-50). "Job n" is a row of the STUDY's job tables (DG-S050, HB-S060).

## 1. Purpose, scope, method and rules

### 1.1 Purpose

This is the AUDIT of topic A16 (Document 04, section 4, step 6). It classifies; it does not decide. No treatment, no repair and no design for the new system is proposed. Section 11 is the proposal for the Audit Findings Register; the register itself is not changed here.

### 1.2 Scope

- The nine files of the index entry, and in the files of other topics the fragments that declare, install, start, guard, mark or watch a scheduled job (the inventory, section 2).
- The STUDY's 41 points and 4 UNKNOWN items (section 2.2), and the inherited items of the hand-off ledger (section 4).

### 1.3 Boundaries

- A16 owns when and how a job is declared and invoked, and its sign. What a job does stays with its topic. The hooks and the units are A17's files (D-67, A1); the messages are A14's, the reports, the control tower, the system manager and the dashboard A15's, the pre-flight run A20's, the store and the heartbeat table A03's, the calendar and the start of the trading process A01's, the tests A19's. The legacy project's own documents belong to no topic (rule 11 of the Master System Investigation Index); synthesis item S3 collects them.
- **Findings of A01 to A13 keep their IDs, classifications, owners and statuses and are not raised again.** Where one of them touches A16, the A16 record names it and states A16's side only.
- The register entries of section 10.3 stay as they are: they are not asked again, not inferred and not settled here.
- Paper mode is not audited (project rule 9). Tests are read by name as stated expectations and were not run.
- Credentials are outside this topic (D-07; section 1.8).

### 1.4 Baseline and runtime limit

All lines are at `970aabf3`. Which commit production ran is UNKNOWN / NOT ESTABLISHED. A declaration, a committed crontab and a schedule are never proof that a job was installed or ran; no database, log, marker or crontab file taken from a machine is in the baseline (SI-S031). Two saved outputs of dry runs on the machine are: the officer's report for 19-Jun-2026 and the pre-flight's of 21-Jun-2026 (`docs/approvals/`); they are HISTORICAL and older than the baseline. So every occurrence at the baseline is UNKNOWN / NOT ESTABLISHED, every committed value is a FACT about the file only, and the deployed value is UNKNOWN / NOT ESTABLISHED.

### 1.5 Method

- The seven steps of Document 08, section 6: from the STUDY's statements to the sources of the intent in every family of Document 04, section 5.1; every route of a flow; defaults, limits and constants; every kind of Document 04, section 5.3; then a result with every field of section 5.4.
- The intent-sources file was written first; then the 41 points and the texts that differ from each other were compared with the code. Claude did the fieldwork and wrote both files. No helper drafted any part. The drafts were saved to the temporary branch `wip/a16-audit`; that branch is never merged (D-17).
- The code lines on which a record rests were read at the baseline, for the STUDY or for this AUDIT. Read-only scripts checked the {{N_IS}} rows of the intent-sources file against the lines they name and every quotation in the records against the text of the source files, and made the counts, the "Cited by" column and the tables of sections 2, 4, 11 and 12.
- Independent check: section 13.2.

### 1.6 Results, labels and the KNOWN DEFECT rule

- **MATCH:** the code does what the sources intend. **ISSUE:** a difference from the intent; a conflict between sources that the code resolves one way; or, without an established intent, a weakness of a kind of Document 04, section 5.3, that the code itself shows. **UNKNOWN / NOT ESTABLISHED:** the answer needs runtime evidence that does not survive. A missing source alone makes no ISSUE. A record with a MATCH part and an ISSUE part counts as ISSUE.
- Every legacy source of an intent is HISTORICAL. Where sources conflict, the conflict has a number (IC) and no source is chosen.
- **"Minor":** the case changes no order, exit, close, stored status, capital figure or alert. **"Latent":** the case needs an input, a configuration or a wiring other than the committed one. Each word is used only with its basis.
- **KNOWN DEFECT** (the A01 AUDIT's rule, unchanged) needs all four: (a) the code has a mechanism for the case; (b) by the language semantics it fails for certain whenever the case occurs; (c) the case is one that the code or a source says it handles and it can arise under the documented set-up; (d) the outcome contradicts every source found. The readings of the A09, A12 and A13 AUDITs apply: (b) fails for unwired mechanisms, for mechanisms that work as their sources intend and for outcomes that are not certain; (c) fails for a case outside the documented set-up or one that neither the code nor a source says it handles, and is not established for a failure that is not shown to arise under the documented set-up. A conflict between sources makes (d) fail.
- **Contested:** all four conditions hold on one reading and not on another. Both readings are stated and the label is not given. Where the outcome needs a further event, the case with this event and the case without it are the two readings; the A12 AUDIT, section 1.6, reads "a second event in a short time window" in this way, and this AUDIT does the same for any further event.
- **Result: KNOWN DEFECT given 0; contested {{N_CONT}}** ({{KD_CONTESTED}}). Labels that A01 to A13 gave stay theirs.

### 1.7 Record fields and short names

- Each ISSUE or UNKNOWN record has the eleven fields of Document 04, section 5.4, as the A13 AUDIT used them. MATCH records are table rows with the same content in short form. In each part the ISSUE and UNKNOWN records come first; MATCH rows begin at 30; the numbers between are not used.
- Short names are those of the STUDY's evidence files: REG `config/cron_registry.yaml`; CRG `core/cron_registry.py`; GEN `scripts/generate_crontab.py`; CRON `deploy/cron/trading-system.cron`; HBT `utils/cron_heartbeat.py`; OFF `scripts/cron_officer.py`; RND `scripts/cron_report_render.py`; DRF `scripts/check_cron_drift.py`; WDG `scripts/cron_watchdog.py`; PCM, PRE and POST the hooks `deploy/hooks/pre-commit`, `pre-receive` and `post-receive`; WSV and WTM the units `deploy/systemd/cron-watchdog.service` and `cron-watchdog.timer`. `PROJ` stands for the project folder of the machine, `ACCT` for the account code.
- "Marker" is the small file with exit code and time that a crontab line writes; "heartbeat" or "row" a row of the table `cron_heartbeat`; "alert file" the sentinel file from which the alert watcher sends an e-mail.

### 1.8 Security

The project's rule, word for word: "Never write passwords, API secrets, tokens, TOTP secrets or other credential values into any file; name the type and location only." No credential value, account identifier, server address or machine path is written. No credential or security investigation was made (D-07).

## 2. Coverage

### 2.1 By part

{{T_PARTS}}

### 2.2 The 41 points and 4 UNKNOWN items of the STUDY

{{T_POINTS}}

HT-P01 and HT-P02 (the inherited items, and the earlier findings that describe one mechanism from different sides) are section 4 and the cross-references of the records; HT-P03 (the test of the strategy table's claims) is CW-20. ISSUE records that no other point names: {{NOPOINT}}; they come from the texts and from inherited items (SD-14 the operator documents; JR-09 the ways a holiday is recorded; JR-16 the timer, from A05 IR-05; JR-18 the canary's second look; CW-20 is HT-P03; CW-21 the report for a past day, OF-S006). The other records that a point does not list are MATCH rows for the rest of the scope.

### 2.3 The direction's nine questions

The STUDY answers them as facts. This table shows where the AUDIT compares the answer with the intent.

{{T_QUESTIONS}}

### 2.4 The kinds of Document 04, section 5.3

{{T_KINDS}}

### 2.5 The statements of the STUDY

{{STMT_COUNT}}

## 3. Sources of the intent (summary)

- The intent-sources file holds {{N_IS}} rows in {{N_FAM}} groups, {{N_IC}} conflicts and Rama's recorded intent. Numbers between the groups are not used.
- **What the sources agree on:** jobs are declared in one registry and the crontab is made from it; a line runs under bash with exported settings; a monitored job that should have run and left no sign is to raise an alarm (for a job judged by its marker this is the drift check's part, IS-232; the officer is only to inform, IS-027, IS-059); a normal trading day must never be skipped by a guard.
- **Where they differ, and the code follows one side:** who installs the crontab and what guards it (IC-01, IC-02); what `critical` means (IC-04); what a heartbeat, an exit code and SUCCESS say (IC-13, IC-14, IC-15, IC-20); how a holiday is recorded (IC-16); whether a run by hand works on any day (IC-11); who notices a missing evening report and a dead cron, a cron job or a watcher outside cron (IC-17, IC-18); how much the comparison of the live crontab covers and on which days it is made (IC-19, IC-23); what the briefing's e-mail lists (IC-24).
- **Where no source was found:** what trace a heartbeat that cannot be written is to leave (JR-04); a time limit or a retry of a scheduled line and the days on which the machine was off (JR-10; for the shadow recorder and for a failed token refresh a source exists, IS-327, IS-348); who watches the watchdog (CW-13); and how long the signs are kept (section 4.1, A03-46). For a second start while the first run is still going the project's rule is clear, "Stop execution." and "Already running" (IS-271; A03 G-27).

## 4. Inherited items: A16's side

The hand-off ledger (`evidence/A16_PRIOR_TOPIC_HANDOFFS_2026-12-23.md`) lists every item with its recorded classification and status. This section adds only the A16 record that answers it. No earlier record is changed, re-classified or counted again. The groups of the ledger overlap; no total is given (D-67, A2).

### 4.1 The items that needed a result of their own (disposition A)

{{T_INHA}}

### 4.2 The other items (disposition R): the A16 record that concerns the same code

An item that the record itself does not name is context there and adds no result.

{{T_INHR}}

### 4.3 Without a result here (disposition C)

A02 K-15; A03 P-01, E-13, D-13; A04 AU-04; A06 CK-08, CK-12; A07 SL-15; A08 FC-02, FC-03, FC-17, XW-22; A12 EJ-10; the register entries A03-36 and A04-01; the hand-off row at A03 AUDIT L3896; the eight entries of the ledger's section 3.1; and the 22 MATCH records of its section 5, which were read beside the A16 result for the same code. None is contradicted. A03 J-11 and A12 EJ-15 name the officer's function `build_eod_summary` as the reader of a row; at the baseline only tests call it (HT-S034; CW-01). For a SUCCESS row the live report gives the same result, so both records keep their results.

## 5. Part SD — {{TITLE_SD}}

### 5.1 Scope and search

The DG evidence file; REG, CRG, GEN and CRON whole; the hooks and units at the interface. Families searched: the files' own texts, the configuration guide, the maps, the runbooks for deployment and recovery, the notes of June to August 2026, the test names.

### 5.2 ISSUE and UNKNOWN records

{{SD_REC}}

### 5.3 MATCH records

{{SD_MATCH}}

### 5.4 Earlier findings that A16 leaves where they are

Every finding and open item of A01 to A13 that a record or row of this part names, listed by a script; each keeps its ID, result, owner and status: {{SD_EARLIER}}.

### 5.5 Hand-offs

A15: the evening script's expectation of the retired report (SD-12), the windows of the control tower and of the liveness check (SD-02). A17: the hooks as files, their installation and the units (SD-01, SD-06, SD-07, SD-08, SD-15). A19: no test compares the committed crontab with the registry (SD-30). A20: the repairs that start two scheduled programs (SD-11).

## 6. Part JR — {{TITLE_JR}}

### 6.1 Scope and search

The HB evidence file; HBT whole; the entry part of the 34 programs of other topics that the registry starts, of the disabled `daily_report`, and of A16's own. Families as in section 5.1, and the heads, comments and exit codes of the programs, the holiday-guard notes of 16 and 17-Jul-2026, the monitoring notes of July 2026, the engineering rules.

### 6.2 ISSUE and UNKNOWN records

{{JR_REC}}

### 6.3 MATCH records

{{JR_MATCH}}

### 6.4 Earlier findings that A16 leaves where they are

As in section 5.4, for this part: {{JR_EARLIER}}.

### 6.5 Hand-offs

The owners of the single jobs: what SUCCESS means in their program, the ends without a row, a second status (JR-05, JR-06, JR-08). A03: the helper's store and the table (JR-04, JR-14). A14: the policy of the job messages (JR-33). A06: the row `pb01_capture` (JR-12). A15: `liveness_probe`, the excursions job, the metrics jobs and the canary (JR-11, JR-12, JR-15, JR-18). A18: the end of the shadow recorder without a row after a crash (JR-08). A19: the test that passes two unguarded files (JR-01).

## 7. Part CW — {{TITLE_CW}}

### 7.1 Scope and search

The OF evidence file; OFF, RND, DRF and WDG whole; the control tower, the system manager and the dashboard as readers of the same signs. Families as in section 5.1, and the approved layouts, the crash-test documents, the notes on alarms.

### 7.2 ISSUE and UNKNOWN records

{{CW_REC}}

### 7.3 MATCH records

{{CW_MATCH}}

### 7.4 Earlier findings that A16 leaves where they are

As in section 5.4, for this part: {{CW_EARLIER}}.

### 7.5 Hand-offs

A03: the store that stops the watchers (CW-11). A07 and A15: the strategy table outside the officer (CW-20). A14: the marker of the e-mail path, the two ways out, the form of the Telegram text, a WARNING that reaches nobody (CW-01, CW-06, CW-07, CW-11). A15: the control tower, the system manager and the dashboard as readers, the timer's state on the dashboard (CW-16, CW-13). A17: the watchdog's units, the units of CW-15 and the security watcher (CW-13, CW-14, CW-15, CW-32). A19: the watchdog without a test (CW-13). A20: the pre-flight result in the briefing, whose overall status is that of the phase that wrote last, and the check of the service `cron` (CW-05, CW-15).

## 8. Notes on the STUDY

The STUDY is not changed here. For the RECONCILED TOPIC RECORD:

- **One number needs its condition.** DG-S055 speaks of the variables of `.env` for the 42 Python jobs. 42 is the number of Python jobs in the registry (47 jobs in all); 41 of them have a crontab line, because `daily_report` is disabled (SD-31).
- **Statements that need a correction or a condition:**
  - DG-S042: that the hook keeps the old crontab "when the generator fails" holds only while the committed file is not empty (SD-33).
  - DG-S005: the control tower uses 15:40 at L82-85 and 15:50 at L107-112; L114-117 is the square-off of the trading process (SD-02).
  - DG-S047: further records from the machine exist, among them those of 05-Jul-2026 (the hooks present and the watchdog's timer) and of 01-Aug-2026 (the hook equal to its file, the guard before the push not armed) (SD-07, SD-15).
  - HB-S019 speaks of four meanings of SUCCESS for 20 jobs; `system_manager_eod` and `reconstruct_excursions` write SUCCESS only for a good result (JR-05).
  - HB-S041 names the log file of the liveness probe as a trace of a run, and OF-S027 an INFO line of the officer; neither program attaches a log handler, so an INFO line is dropped (JR-11, CW-06). OF-S027 also calls a failed Telegram call a log line; for a report that is not CRITICAL that does not hold when the connection fails at once (CW-06).
  - SI-S031 and HB-U01: one of the three approved samples is a real dry run on the machine's database, for 19-Jun-2026, and the pre-flight's output of 21-Jun-2026 is not named (section 1.4, JR-17).
- **Facts that the STUDY does not state are used here, among them:** the step `--bootstrap` would stop at the baseline, because the disabled job has no line (SD-10); the drift check compares each live line after taking it apart and putting it together again, so that a changed line shows as a missing job (CW-33); the committed crontab held the four lines of the private tool from 23-Jun to 04-Aug-2026 (SD-14); the canary looks at its five paths twice in one run and stores only the second look (JR-18).

No other statement of the STUDY was found to be wrong.

## 9. Ownership and hand-offs, by topic

The table names the main points only; the owner field of each record is complete.

| Topic | What its owner may examine | A16 record |
|---|---|---|
| A01 | the calendar without a file for the year; the holiday file without dates (B-33); the shared test of a process number | JR-03, JR-30, JR-15, SD-02 |
| A02 | the loading of the configuration without a calendar (L-01); the raw reading of switches (K-05); the watchdog's fixed folder (K-20); the stop time that rests on a job's time | JR-03, CW-20, CW-13, SD-02 |
| A03 | the store that a heartbeat and the watchers open, the table without a field for the kind of run, the retention of the signs; the backups and the drill as jobs | JR-04, CW-11, JR-14, JR-05, JR-07, JR-08, JR-13, SD-05, SD-09, SD-13 |
| A04 | the token refresh by two routes; the failed refresh without a name in the briefing | SD-11, SD-09, SD-13, CW-04 |
| A05 | what SUCCESS means for candles, ban list and instruments | JR-05, JR-06, SD-11 |
| A06 | the row `pb01_capture`, which belongs to no job | JR-12 |
| A07 | the claims about the strategy table; the metrics job without a calendar | CW-20, JR-03, SD-13 |
| A12 | the end-of-day checks: exit codes, ends without a row, no message of a failed run | JR-05, JR-08, JR-03, SD-09, SD-13 |
| A14 | the messages of the watchers and of the jobs; the marker of the e-mail path | CW-01, CW-06, CW-07, CW-11, JR-16, JR-33, SD-09 |
| A15 | the other readers of the signs, the evening script, the liveness check, the metrics jobs, the excursions job, the canary, the retired report | CW-13, CW-16, CW-20, SD-02, SD-09, SD-12, SD-13, JR-01, JR-03, JR-05, JR-08, JR-09, JR-11, JR-12, JR-13, JR-15, JR-18 |
| A17 | hooks and units: what is installed; the comparison before a push; the watchdog's units; the security watcher | SD-01, SD-06, SD-07, SD-08, SD-15, CW-13, CW-14, CW-15, CW-32 |
| A18 | the end of the shadow recorder without a row after a crash | JR-08 |
| A19 | the test of the holiday guard; the missing tests | JR-01, SD-30, CW-13 |
| A20 | the repairs and the start hook as further routes; the result file of the pre-flight; the check of the service `cron` | SD-02, SD-11, SD-13, JR-09, JR-12, JR-14, CW-05, CW-15 |

The operator documents (SD-14, CW-15, CW-19) belong to no topic (index rule 11); synthesis item S3 collects them.

## 10. For the discussion with Rama

Every ISSUE goes to Rama in one combined issue sheet after ChatGPT's review of this AUDIT (D-67, M4). This section lists what needs Rama's word; nothing is preselected, and no recollection of events is asked for.

### 10.1 Questions about the intent (5)

- **Q-01 (SD-09, CW-02; IC-04).** What was the mark `critical: true` of a job meant to do in the old system? The guide and the alert policy say that such a job also sends a message when it succeeds and that its failure weighs more; an older function counts only critical jobs that are missing; the report turns CRITICAL for any missing or failed job. Answers: only these messages / also decide when the report is CRITICAL / something else / OPEN.
- **Q-02 (JR-01; IC-10).** On a weekday that is a market holiday, were the evening run of the system manager (18:45) and the officer's evening report (18:50) meant to run? Older texts differ: one says that the officer "doesn't run on holidays", another counts on its evening report on such a day. Answers: both run / both skip / only the report runs / something else / OPEN.
- **Q-03 (JR-05; IC-13, IC-14).** A design entry of 06-Aug-2026 waits for your ruling: exit codes only for the health of a program, business findings only in a status field. Was this meant to be the rule for all scheduled jobs of the old system? Answers: for all / for new jobs only / not decided / something else / OPEN.
- **Q-04 (CW-03; IC-23).** Some jobs run at the weekend, when no watcher checks: the backups, their retention, the daily self-test of the alert paths, the clean-up of the database on Sunday and the weekly review. The registry marks some of them as watched, among them the weekly review, and some not; older texts describe the drift check as a daily run, the weekend included. Were these runs meant to raise an alarm when they fail or do not run? Answers: yes, all / only those marked as watched / no / something else / OPEN.
- **Q-05 (JR-17; HT-S032).** You supplied the officer's evening report of 01-Oct-2026 for topic A03. May A16 use it as evidence of what ran on that one day? Answers: yes, for that day / as background only / OPEN.

### 10.2 Contested readings ({{N_CONT}})

- **KD-1 (SD-07).** The guard before a push that would reject every push. If the documented set-up is a machine without this hook: no label. If the header of the installed crontab, which names the guard as working, and the plans to arm it after a dry run count as the set-up: KNOWN DEFECT (provisional).
- **KD-2 (JR-07).** `evidence_backup`, watched for a sign that it never gives. If the declaration is a wiring that was never finished: no label. If the judgement of a watched job is the mechanism, which is wrong at every run: KNOWN DEFECT (provisional).
- **KD-3 (CW-01).** The checks for a bad result and for a dead e-mail path, which the live report does not make. If they are a separate, unwired part, written into a function that was already called "legacy": no label. If the report as the texts describe it is the mechanism: KNOWN DEFECT (provisional).
- **KD-4 (CW-14).** The missed run of the watchdog that is made up on a later day and judges that day. If the comment speaks only of the start: no label. If it speaks of the check that was missed: KNOWN DEFECT (provisional).
- **KD-5 (CW-17).** The comparison by hand that reports the disabled job as missing. If the mode compares what stands in the two files: no label, the line is true as written. If it says whether the two match, and a disabled job has no line by the registry's own rule: KNOWN DEFECT (provisional).
- **KD-6 (CW-20).** The claims that the strategy table and the entry gate cannot differ, for the officer's side. If they speak of the shared function: no label. If they speak of the live behaviour, and the settings file is changed between the start of the day and 09:20: KNOWN DEFECT (provisional).
- **KD-7 (JR-02).** The promise that a run by hand works on any day. If "a manual run" is a call of the function `main()`: no label. If it is a run from the shell wherever the script's own text does not speak of a run of `main()`: KNOWN DEFECT (provisional) for 13 scripts; not for the token refresh, whose text does, and not for the shadow recorder, for which a later rule forbids every run by hand. The question is that of A08-02, which you answered OPEN; it is not asked again.
- **KD-8 (JR-08).** The log review on a clean day, which ends without a row and is reported as missed. If the program alone is judged: no label, it has no sign for the case. If the judgement of a watched job is the mechanism (as in KD-2): KNOWN DEFECT (provisional).
- **KD-9 (JR-15).** The lock of the excursions job, which trusts a process number. If the case is a killed run that leaves the file: no label, the number may be free. If it is the file whose number another process has: KNOWN DEFECT (provisional).
- **KD-10 (JR-18).** The canary that stores only its second look. If the case is any restart loop: no label, the second look may still see it. If it is a loop whose second look falls while the service runs: KNOWN DEFECT (provisional).
- **KD-11 (CW-21).** The report for a past day, which takes the newest sign since that day. If the option is only for a trial of the report: no label. If it is for the report of that day, on which a note of July 2026 counts for a lost evening report, and a job ran again since: KNOWN DEFECT (provisional).

### 10.3 Open items that are not asked again

A01-09 and A02-16 (the calendar; JR-03), A01-18 (special sessions; SD-40), A01-20 (the machine's time zone; JR-43), A02-14 (the notifiers of the scripts; no A16 record), A03-09 (SD-31), A03-10 (JR-14), A03-11 (JR-04, JR-14), A03-17 (JR-09, CW-12, CW-16), A03-36 and A03-37 (no A16 record; sections 4.2 and 4.3), A03-45 (JR-02, JR-05, JR-14, CW-03, CW-06), A03-46 (no A16 record; section 4.1), A03-48 (no A16 record; SD-05 speaks of the same two jobs), A03-49 (JR-05, JR-06, JR-08, JR-11), A03-50 (JR-07), A04-01 (no A16 record; section 4.3), A04-28 (JR-10), A05-23 (SD-11), A05-46 (JR-33), A05-50 and A05-51 (JR-05, JR-06), A05-53 (CW-16), A06-36 (JR-12), A06-43 (no A16 record; no schedule for the scanner check), A08-02 (JR-02), A08-20 (JR-10). Where a record stands beside an entry, it holds what this AUDIT found on the subject; no status changes.

## 11. Proposal for the Audit Findings Register

One line for each ISSUE and UNKNOWN record. MATCH records have no register entry. The register's fields on the treatment are not shown here; they are filled only after the discussion with Rama.

{{T_AFR}}

## 12. Totals

{{T_TOTALS}}

## 13. Gaps, independent check and points for ChatGPT

### 13.1 Gaps

- Runtime: the baseline holds no trace of a run of its own code; two older outputs from the machine are HISTORICAL (section 1.4). So no occurrence is established (SD-15, JR-17). The one report of the officer that is known besides, supplied by Rama for topic A03, supports no result here; JR-17 names it as a HISTORICAL pointer only (HT-S032; Q-05). What SUCCESS, "missed" and CRITICAL looked like on a live day is known from the code and from HISTORICAL texts only.
- The exit code of a failed copy by the database tool is UNKNOWN / NOT ESTABLISHED (A03 J-22; JR-13).
- The present text of the two reports was not compared with the approved samples (CW-44): two samples show a clean day of June 2026, the third a dry run for 19-Jun-2026 with three missed jobs, and the renderer was not run.
- The behaviour of cron, systemd timers, SQLite and Bash rests on the pages that the STUDY names; no new page was read for the AUDIT.

### 13.2 The independent check

{{CHECK}}

### 13.3 Points for ChatGPT's review

1. Whether the {{N_CONT}} contested readings (section 10.2) are stated fairly on both sides.
2. CW-20 applies the KNOWN DEFECT test that A02 K-05 and A07 IC-009 left open, for the officer's side only. Is the result "contested" right, and may IC-009 be closed for A16's part in the issue sheet?
3. JR-05, CW-16 and JR-14 hold a missing common rule, while the single cases stay counted in A03, A04, A05, A07, A08 and A12. Is that the right side of the line between a new finding and a repeated one?
4. SD-07, SD-06 and CW-13 concern files that A17 owns. A16 records what they do with the crontab and the watchdog. Is that the right side of the boundary (D-67, A1)?
5. JR-04 rests on the cause that A03 Q-20 counts and adds only what the officer makes of it. Is ISSUE the right result, or context to Q-20?
6. JR-18 (the canary) concerns a program that A15 owns; A16 records the sign that it leaves. Is that the right place, or is it a hand-off to A15 only?
7. Whether any record repeats an earlier finding that section 5.4, 6.4 or 7.4 leaves with its owner.

## 14. Evidence index

- The A16 STUDY and its five evidence files at `7696aa92`: `A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md` (DG), `A16_GUARDS_OVERLAP_HEARTBEATS_AND_MARKERS_2026-12-23.md` (HB), `A16_OFFICER_DRIFT_CHECK_WATCHDOG_AND_READERS_2026-12-23.md` (OF), `A16_SOURCE_FILE_INVENTORY_2026-12-23.md` (SI), `A16_PRIOR_TOPIC_HANDOFFS_2026-12-23.md` (HT).
- Made with this AUDIT: `evidence/A16_AUDIT_INTENT_SOURCES_2026-12-23.md`.
- Baselines: trading-system-prod-snapshot at `970aabf3`; algocore_system at `7696aa92`.
- Working material (drafts, scripts, the helpers' findings) is not committed to `main` (D-17).
