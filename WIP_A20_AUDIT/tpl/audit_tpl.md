# A20 — AUDIT: Pre-flight orchestration and readiness checks

**Status:** {{STATUS}}
**Date:** 2026-12-24
**Revision history:** {{REVHIST}}
**Purpose and scope:** The comparison of what the legacy system's morning check before the market, called pre-flight, does with what was intended, for the whole A20 scope of the Master System Investigation Index (entry A20; D-72): the program that runs the three phases, the 64 checks, the automatic repairs, the result file, the reports and their delivery, the hook that starts a missed phase, and the older script that pre-flight replaced. It audits all 25 points and nine UNKNOWN items of the A20 STUDY and A20's side of the items that A01 to A13, A16 and A17 handed over. It records MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED (Document 04, section 5.4). It decides no treatment and no intent.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 24-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with text searches, scripts that read the files as text, and read-only `git` commands; nothing in it was written, run, imported, tested or installed, and no machine, broker, scanner, webhook, mail or messaging service was contacted; `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` were excluded from every search and none of them was opened (D-07). Project records: algocore_system `main` at `10ee3054d00cd3d2ab1895ae59ee04c49599a4d8` (written `10ee3054`), read only.
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A20 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25, D-36, D-67 and D-72; the A20 opening direction (ChatGPT, 24-Dec-2026) and its priorities for this AUDIT (24-Dec-2026); the A20 STUDY (`A20_STUDY_2026-12-24.md`) and its five evidence files; `evidence/A20_AUDIT_INTENT_SOURCES_2026-12-24.md`; the A01 AUDIT, section 1.6 (the KNOWN DEFECT rule), and the A09, A12, A13, A16 and A17 AUDITs, section 1.6 (its readings); the AUDITs of A01 to A13, A16 and A17 at the records cited; the Open Issues Register and the Audit Findings Register (read only; neither changed).

Record IDs: TR-nn (the trust in the result; section 5), NT-nn (what is hidden or not notified; section 6), CH-nn (what the checks test; section 7), FX-nn (repairs; section 8), LG-nn (logs, declared times, texts, predecessor; section 9). Statement IDs PF-, RC-, PD-, FI- and PI-Snnn, the points (-Pnn) and the UNKNOWN items (-Unn) are those of the STUDY's evidence files, unchanged. IS-nnn and IC-nn are rows of the intent-sources file. "Row" with a number is a row of the check tables of the RC file. An ID of another topic carries its topic (A03 G-06, OIR A01-15).

## 1. Purpose, scope, method and rules

### 1.1 Purpose

This is the AUDIT of topic A20 (Document 04, section 4, step 6). It classifies; it does not decide. No treatment, no repair and no design for the new system is proposed. Section 13 is the proposal for the Audit Findings Register; the register itself is not changed here.

### 1.2 Scope

- The 21 files of D-72 (A1; FI-S001, FI-S002): the 20 files of `scripts/preflight/` and `scripts/premarket_healthcheck.py`; and in the files of other topics the places that start them, read their results or give them their input (FI-S010 to FI-S012).
- The STUDY's 25 points and nine UNKNOWN items (section 2.2), its 64 rows of checks (section 2.3), and the inherited items (section 4).

### 1.3 Boundaries

- A20 owns the program, its checks, its repairs, its result file and its own report and delivery code. What a check looks at stays with its topic: the settings and `config/preflight.yaml` with A02, the database with A03, the broker and the token with A04, the instrument file and the calendar file with A05, the receiver and `scripts/preflight_scanner_check.py` with A06, the kill switch with A13, the alert files on their way with A14, the logger, the health server and the dashboard with A15, the declared times, the briefing and its sender with A16, the units, the packages and `scripts/deploy_preflight.py` with A17, the tests with A19, the start of the trading program and its own start checks with A01 (FI-S003, FI-S010).
- **Findings of A01 to A13, A16 and A17 keep their IDs, classifications, owners and statuses and are not raised again.** Where one of them touches A20, the A20 record or section 4 names it and states A20's side only.
- The register entries of sections 4.3 and 12.4 stay as they are: they are not asked again, not inferred and not settled here.
- Paper mode is not audited (project rule 9). Tests are read as stated expectations, by name and at the lines cited, and were not run.

### 1.4 Baseline and runtime limit

All lines are at `970aabf3`. A declared line, a check, a permitted repair, the name of a marker or a table in the schema is a declaration, never proof that a phase ran or that a check passed (Document 06, section 4.2; D-72, A1). No log, result file, marker or alert file of a real morning is in the baseline (FI-S031), and the legacy machines no longer exist (reported by Rama on 05-Oct-2026; Document 06, section 4.2). So a statement about behaviour says what the text does when it is reached; what ran is UNKNOWN / NOT ESTABLISHED, and legacy texts about runs are HISTORICAL, also where they quote an output.

### 1.5 Method

- The seven steps of Document 08, section 6: from the STUDY's statements to the sources of the intent in every family of Document 04, section 5.1; every route of a phase; limits and constants; every kind of Document 04, section 5.3; then a result with every field of section 5.4.
- The intent-sources file was written first. Then the parts followed ChatGPT's five priorities, from the trust in the result to logs and texts; the STUDY's twelve groups and its points served as the list of coverage (sections 2.2 and 2.5). A point is not a finding: each was tested against its sources. Three of the 25 gave no ISSUE (PF-P04, PD-P02, PD-P03), and two are about the method (PI-P01, PI-P02).
- The lines on which a record rests were read again at the baseline for this AUDIT. Read-only scripts checked the {{N_IS}} rows of the intent-sources file against the lines they name and every quotation in the records against the text of the source files, and made the counts, the "Cited by" column and the tables of sections 2, 4, 13 and 14.
- Two small tests of the database library, with files of Claude's own, support NT-02 (a file that is no database makes every question an error; a file with a good head and a damaged later page answers). No code of the legacy system took part in them.
- Claude did the fieldwork and wrote both files. The drafts were saved to the temporary branch `wip/a20-audit` after each part; that branch is never merged (D-17). The check: section 15.1.

### 1.6 Results, labels and the KNOWN DEFECT rule

- **MATCH:** the program does what the sources intend. **ISSUE:** a difference from the intent; a conflict between sources that the code resolves one way; or, without an established intent, a weakness of a kind of Document 04, section 5.3, that the code itself shows. **UNKNOWN / NOT ESTABLISHED:** the answer needs runtime evidence that does not survive. A missing source alone makes no ISSUE. A record with a MATCH part and an ISSUE part counts as ISSUE.
- Every legacy source of an intent is HISTORICAL. Where sources conflict, the conflict has a number (IC) or is named in the record that it concerns; no source is chosen.
- **"Minor":** the case changes no order, exit, close, stored status, capital figure or alert. **"Latent":** the case needs an input, a configuration, a wiring or a machine other than the committed or documented one. Each word is used only with its basis. For A20 the stored status is the result of a phase and of the day, and an alert is a message of the pre-flight.
- **KNOWN DEFECT** (the A01 AUDIT's rule, unchanged) needs all four: (a) the code has a mechanism for the case; (b) by the language semantics it fails for certain whenever the case occurs; (c) the case is one that the code or a source says it handles and it can arise under the documented set-up; (d) the outcome contradicts every source found. The readings of the A09, A12, A13, A16 and A17 AUDITs apply: (b) fails for unwired mechanisms, for mechanisms that work as their sources intend and for outcomes that are not certain; (c) fails for a case outside the documented set-up or one that neither the code nor a source says it handles, and is not established for a failure that is not shown to arise under the documented set-up. A conflict between sources makes (d) fail.
- **Contested:** all four conditions hold on one reading and not on another. Both readings are stated and the label is not given.
- **Result: KNOWN DEFECT given 0; contested {{N_CONT}}** ({{KD_CONTESTED}}). Labels that A01 to A13, A16 and A17 gave stay theirs.

### 1.7 Record fields and short names

- Each ISSUE or UNKNOWN record has the eleven fields of Document 04, section 5.4, as the A13, A16 and A17 AUDITs used them. MATCH records are table rows with the same content in short form. In each part the ISSUE and UNKNOWN records come first; MATCH rows begin at 30; the numbers between are not used. CH-05 and FX-03 are not used any more: by ChatGPT's review of the first version both checks do what their texts want, and since Revision 1 they are the MATCH rows CH-46 and FX-35.
- Short names are those of the STUDY's evidence files. A20's files: PKG `scripts/preflight/__init__.py`; BAS `scripts/preflight/base.py`; ORC `scripts/preflight/orchestrator.py`; AFX `scripts/preflight/autofix.py`; SNT `scripts/preflight/sentinel.py`; RPT `scripts/preflight/report.py`; DLV `scripts/preflight/deliver.py`; HOOK `scripts/preflight/startup_hook.py`; CKI `scripts/preflight/checks/__init__.py`; VMH `scripts/preflight/checks/vm_health.py`; SVC `scripts/preflight/checks/services.py`; DBC `scripts/preflight/checks/database.py`; BRK `scripts/preflight/checks/broker.py`; CIN `scripts/preflight/checks/config_integrity.py`; CSN `scripts/preflight/checks/config_sanity.py`; STA `scripts/preflight/checks/state.py`; SEC `scripts/preflight/checks/security.py`; REC `scripts/preflight/checks/recovery.py`; ENG `scripts/preflight/checks/engine.py`; SIG `scripts/preflight/checks/signals.py`; PMH `scripts/premarket_healthcheck.py`. Files of other topics: OFF `scripts/cron_officer.py`; CRR `scripts/cron_report_render.py`; REG `config/cron_registry.yaml`; CRON `deploy/cron/trading-system.cron`; HCS `scripts/healthcheck_server.py`; HG `utils/holiday_guard.py`; ARV `broker/auth_recovery.py`; MAIN `main.py`; LOG `core/logger.py`; ACR `core/account_registry.py`; CAU `core/config_auditor.py`; SCH `core/schema.sql`; CRT `alerts/critical.py`; SPR `signals/signal_processor.py`; DBR `ops_dashboard/backend/readers/db_reader.py`; SYH `ops_dashboard/backend/services/system_health.py`; PFY `config/preflight.yaml`; SYC `config/system_config.yaml`; SCY `config/security.yaml`. OIR is the Open Issues Register and AFR the Audit Findings Register of the project.
- "The machine" is the production server; "the result file" is `data_store/preflight/today.json`; "the briefing" is the 09:20 report of A16's cron officer; "the banner" is the pre-flight's line in it; "alert file" is the file from which the alert watcher (A14) sends an e-mail.

### 1.8 Security

The project's rule, word for word: "Never write passwords, API secrets, tokens, TOTP secrets or other credential values into any file; name the type and location only." No credential value, account label, address or machine path is written. D-07 is in force: no credential or security investigation was made (FI-S030). That some rows carry data of the account and the machine into the report is a fact of the STUDY (RC-S046); no result is given on it here.

## 2. Coverage

### 2.1 By part

{{T_PARTS}}

FI-U01, PI-P01 and PI-P02 concern more than one part (section 2.2).

### 2.2 The 25 points and nine UNKNOWN items of the STUDY

{{T_POINTS}}

ISSUE records that no point leads to: {{NOPOINT}}; they come from the texts, the statements and the second reading of the code for this AUDIT. The other records that a point does not list are MATCH rows for the rest of the scope.

### 2.3 The 64 rows of checks

{{T_ROWS}}

### 2.4 The direction's twelve questions

The STUDY answers them as facts. This table shows where the AUDIT compares the answer with the intent.

{{T_QUESTIONS}}

### 2.5 ChatGPT's five priorities for this AUDIT

{{T_CHECKS}}

### 2.6 The kinds of Document 04, section 5.3

{{T_KINDS}}

### 2.7 The repeated search for earlier records

PI-P02 names thirteen statements for which the STUDY found no earlier record and asks for a second search before a finding is opened. It was made on 24-Dec-2026, by the names of the checks, functions, files and texts concerned, in the AUDITs and RECONCILED TOPIC RECORDS of A01 to A13, A16 and A17 and in the registers; and every AUDIT record that names a pre-flight file or the word and stands in no list of the hand-off ledger ({{N_OTHER}} records) was read at that passage.

- **One statement has an earlier record.** PF-S045: A03 G-25 already holds that records below the level WARNING are dropped in scripts without an output, with two of the pre-flight's as examples, and gives it to "each script's owner". It stays counted there; LG-01 holds only what A03 G-25 does not: the lost reason of an error.
- **Twelve have none for the same mechanism.** Near them stand: A03 D-03 (PF-S028, RC-S047), A17 DD-02 (PF-S027), A16 SD-13 (PF-S041), A04 AU-30 (RC-S012), A03 U-05 and A04 MO-25 (RC-S023), A09 LR-09 (RC-S033). Each is named in the record concerned; A09 LR-09 stands in section 4.1, beside CH-04.
- **Of the other passages, seven are named as context:** A02 T-02 (section 7.6), A03 E-06 (LG-03), A05 IR-12 (TR-03), A13 RV-10 (LG-02), A16 CW-04 (NT-02), A16 CW-07 (NT-31) and A16 JR-03 (CH-09).

### 2.8 The statements of the STUDY

{{STMT_COUNT}}

## 3. Sources of the intent (summary)

- The intent-sources file holds {{N_IS}} rows in {{N_FAM}} groups, {{N_IC}} conflicts and Rama's recorded intent. Numbers between the groups are not used. The rows take the texts that state an intent, a rule or an expectation; left out are reports that only repeat one.
- **What the sources agree on:** the pre-flight only reports and never holds back the trading program; it runs in three phases on every trading day; a repair is made only when it stands on a fixed list, and never in a rehearsal; a critical phase is reported at once by e-mail, and by Telegram outside the ban; a missing result file is never "ready"; a missed Phase A or B is started by the hook.
- **Where they differ, and the code follows one side or none:** what the overall status of the result file is (IC-01); what SKIPPED may stand for (IC-02); whether a warning that comes on every run is wanted (IC-03); where the warnings of Phase A are seen (IC-04); what a position or a margin in the morning means (IC-05); whether the checks of the program's memory exist (IC-06); whether Phase A comes before or after the start of the program (IC-07); what the list of repairs may hold (IC-08); how the broker is asked (IC-09).
- **Where no source was found:** a time limit for a check or a phase (PF-S015); how the alarm of a changed address ends (CH-03); what is to happen to the other rows after a repair (FX-02); a look at the log of the last trading day or at the rotation of the logs (CH-46); the ten things of section 7.6, apart from one recommendation. The texts themselves are listed in the STUDY (FI-S040 to FI-S042). The specification that the code names ("spec", "Fork 1", "Fork 2", "Diary #1") is not in the repository (FI-S043).

## 4. Inherited items: A20's side

The hand-off ledger (`evidence/A20_PRIOR_TOPIC_HANDOFFS_2026-12-24.md`) lists every item with its recorded classification and status (PI-S001 to PI-S007, PI-S010 to PI-S012). This section adds only the A20 record that answers it. No earlier record is changed, re-classified or counted again. The groups of the ledger overlap; no total is given (D-72, A2).

### 4.1 The {{N_INHA}} items that were to be examined further (disposition A)

{{T_INHA}}

### 4.2 The {{N_INHR}} items that were only read again (disposition R)

{{T_INHR}}

### 4.3 The ten entries of the Open Issues Register whose Owner field names A20

They stay as Rama answered them. The table says what A20's files do; it answers no question about the past.

{{T_OIR}}

### 4.4 Without a result here (disposition C, 14 items)

A01 S-44, A04 RL-05 and A09 LR-38; A03 H-03 and A03 H-10; and nine records of A06 on its scanner script: CK-01 to CK-05, CK-07 to CK-09 and CK-19. No A20 file carries the mechanism.

### 4.5 The 19 MATCH records that describe A20's code

They were read beside the A20 records for the same code: A01 S-57 and A01 W-07 (LG-04, NT-33); A02 F-31 (CH-33), A02 F-41 and A02 K-49 (CH-34), A02 K-38 (CH-06), A02 K-48 (CH-36); A03 U-35 and A03 U-36 (CH-31, CH-45), A03 G-31 (TR-32), A03 G-32 (TR-35), A03 G-54 (CH-44); A04 TT-33 and A04 TT-48 (FX-32); A05 IR-25 (CH-32); A06 CK-12 (no A20 record), A06 CK-18 (CH-42); A16 CW-34 (NT-35); A17 SE-36 (CH-44). None is contradicted.

### 4.6 What the hand-off rows add (PI-S012)

(1) The loader's message in the seven configuration rows: CH-35. (2) The broker session that is not made again: CH-01. (3) The file that an ended refresh can leave: FX-32; the file is A05's. (4) 200 or 401 here, any 2xx or 401 at the start of the trading program: CH-42. (5) "Signals can arrive": CH-42, LG-03. (6) The first opening line of the day: CH-04, CH-39. (7) Trades marked for a target retry: CH-37. (8) A permitted repair without a check: FX-01. (9) The row on `cron`: CH-08. (10) The state `activating`: CH-08.

## 5. Part TR — {{TITLE_TR}}

### 5.1 Scope and search

The PF evidence file, sections 4 and 6, and the PD file, section 2; BAS, RPT, SNT and ORC whole; the readers of the result file; the rows of the RC file that do not answer FAIL when they could not look. Families searched: the files' own texts, the commit messages, the maps and the guide, the approved samples, the audit notes of June to August 2026, the tests (names, and the text at the lines cited), Rama's answers in this project.

### 5.2 ISSUE and UNKNOWN records

{{TR_REC}}

### 5.3 MATCH records

{{TR_MATCH}}

### 5.4 Earlier findings that A20 leaves where they are

Every finding and open item of A01 to A13, A16 and A17 that a record or row of this part names, listed by a script; each keeps its ID, result, owner and status: {{TR_EARLIER}}.

### 5.5 Hand-offs

A16: the banner takes the fields that each phase replaces (TR-01). A15: the dashboard's rule for a missing verdict is the opposite of what SKIPPED does here (TR-02). A17: the clock package that no list names (TR-02).

## 6. Part NT — {{TITLE_NT}}

### 6.1 Scope and search

The PF evidence file, sections 3 and 5 to 7; DLV, HOOK, AFX and ORC whole; the eleven repairable checks at the errors they can raise; the officer's sender and the alert file at the interface. Families as in section 5.1.

### 6.2 ISSUE and UNKNOWN records

{{NT_REC}}

### 6.3 MATCH records

{{NT_MATCH}}

### 6.4 Earlier findings that A20 leaves where they are

As in section 5.4, for this part: {{NT_EARLIER}}.

### 6.5 Hand-offs

A02: the guide's sentence on where the configuration rows are seen (NT-01). A14: the alert files of the pre-flight (NT-30). A16: a briefing that is critical without a name when a phase breaks off (NT-02). A01: the call of the hook (NT-33).

## 7. Part CH — {{TITLE_CH}}

### 7.1 Scope and search

The RC evidence file with its 64 rows; the eleven check files and CKI whole; at the interface HCS, ARV, HG, SYC, SCY, PFY, the strategy files, the units, and the places that leave positions open overnight. Families as in section 5.1. What no row looks at, and no source asks for, stands in section 7.6 without a result.

### 7.2 ISSUE and UNKNOWN records

{{CH_REC}}

### 7.3 MATCH records

{{CH_MATCH}}

### 7.4 Earlier findings that A20 leaves where they are

As in section 5.4, for this part: {{CH_EARLIER}}.

### 7.5 Hand-offs

A03: the content of the database file and the second file, which no row looks at (section 7.6). A04: the sentence that the address function returns (CH-02); the names under which the broker's key is looked for (CH-01). A05: the calendar reader that raises (CH-09). A06: the way from outside to the receiver (section 7.6). A09 and A12: carried positions against the opening cash and the morning's checks (CH-04). A14: the log-in for the alert e-mail, which no row tests (section 7.6). A15: the metrics answer that is 200 also when its queries fail (CH-06); the watchman, which no phase asks for (CH-07); the monitor of the alert channels declared for 08:20 with its own limit for waiting files (CH-08). A17: packages and units (CH-08, CH-10).

### 7.6 Coverage observations, without a result

None of the 64 rows looks at the following. No source was found that declares one of them as a check of the pre-flight; one note recommends no. 5 (IS-239). So they are no findings of A20: they stand in no count and are not proposed for the register. Each stays with the record or the topic in the last column.

| No. | What no row looks at | What the rows look at near it | Evidence | Record or topic |
|---:|---|---|---|---|
| 1 | whether the content of the database file is in order (the library's `integrity_check`) | rows 11 to 14: the file is there, its version, its journal mode, the write lock. The code of A15's evening report holds that test (`scripts/system_manager.py` L436-446) | RC-S006, RC-S007 | A03, A15 |
| 2 | the second database file, `analytics.db`, which every start attaches | nothing | RC-S006 | A03 Y-04 (kept) |
| 3 | the public tunnel and the way from a scanner to the receiver | row 62: the receiver answers on the machine itself (CH-42) | RC-S005, RC-S037 | A06 CK-10, A06 WI-08 (kept) |
| 4 | the names of the broker's credentials | row 25: three other names (CH-30); rows 20 to 23 are SKIPPED without a session (CH-01) | RC-S010, RC-S011, RC-S017 | A02 F-12, A02 F-13 (kept) |
| 5 | whether the scanner map names only strategies that exist | rows 28 and 29: the settings and the strategies load, without the map (CIN L145-158; CSN L30-40). The texts place the comparison at the start of the trading program, one of them under the title "Pre-flight scanner check" (`docs/locked_decisions.yaml` L370-376), a check of A01 and A06 | the records named | A02 T-02 (kept) |
| 6 | the timer that watches the timed programs (`cron-watchdog.timer`) | row 8: the service `cron` | RC-S003; the lists of the phases | A16, A17 |
| 7 | the broker's own list of permitted addresses | rows 18 and 60: the machine's address against the stored one (CH-02, CH-03) | RC-S013 | A04 |
| 8 | the log-in for the e-mail that carries the alert files | rows 5 and 51: the alert watcher runs; not more than 50 files wait. A monitor of its own, declared for 08:20 every day, holds a test of the log-in (IS-273) | RC-S002, RC-S028 | A14, A15 |
| 9 | the state of the price feed | row 54: it is in the answer and is left out of the verdict on purpose (HCS L110-111) | RC-S031, RC-S035 | A05 |
| 10 | a missing firewall rule, log-in setting or link on the machine | rows 7, 9 and 10: the security watcher, the ban service and the audit service run | RC-S002; the lists of the phases | A17 DH-08 (kept) |

HISTORICAL, on no. 8: on 15-Jul-2026 that log-in had failed since 03:20, none of the day's alert files had been delivered when the text was written, Telegram still worked, and the three phases had left their markers (IS-238, IS-270, IS-271).

## 8. Part FX — {{TITLE_FX}}

### 8.1 Scope and search

The PF evidence file, section 3; AFX whole; the `fix` methods of the repairable checks; the two programs that a repair starts, at the interface. Families as in section 5.1.

### 8.2 ISSUE and UNKNOWN records

{{FX_REC}}

### 8.3 MATCH records

{{FX_MATCH}}

### 8.4 Earlier findings that A20 leaves where they are

As in section 5.4, for this part: {{FX_EARLIER}}.

### 8.5 Hand-offs

A04: the token file that is missing, not old, after a failed refresh (FX-02). A13: a permitted clearing of a kill that nothing carries out (FX-01). A17: the right of the account to start a service (FX-04).

## 9. Part LG — {{TITLE_LG}}

### 9.1 Scope and search

The PD evidence file; the PF file, sections 5 and 6; ORC, AFX, DLV and PMH whole; the declared lines, the logger, the officer and the dashboard at the interface. Families as in section 5.1.

### 9.2 ISSUE and UNKNOWN records

{{LG_REC}}

### 9.3 MATCH records

{{LG_MATCH}}

### 9.4 Earlier findings that A20 leaves where they are

As in section 5.4, for this part: {{LG_EARLIER}}.

### 9.5 Hand-offs

A15: the logger that prints no added field without an output (LG-01); the dashboard's tables without a writer (LG-31). A16: the declared time of Phase A against the declared fetch of the token at 08:15 (LG-02); the title of the shared sender (LG-03); the wait that the briefing does not have (LG-32). A01 and A04: the start after the token (LG-02).

## 10. Notes on the STUDY

The STUDY is not changed here. For the RECONCILED TOPIC RECORD:

- **Statements that need a condition or a correction:**
  - RC-S024 and RC-P03 say that row 42 in Phase B can meet resting orders for carried positions. For delivery positions this does not hold: their protection stands at the broker, and by the program's own text there are "NO day-leg order rows to persist" (`orders/order_placer.py` L2530-2537); row 42 counts rows of the database. Orders that the evening's clean-up leaves are counted, as A03 U-05 holds.
  - PF-S028 and PF-P04 say that a warning after a repair disappears from the status. The code would do so, and the text wants it; but no repairable check of the baseline can end in a warning after a repair that succeeded (FX-31).
  - RC-S005 says that the text of SVC leaves the trading service and the watchman's out of Phase A on purpose. The same text says that both are checked in Phase B; that holds for the trading service only (CH-07).
  - RC-P05 counts the names of rows 48 and 52 among those that promise more than the check does (RC-S029, RC-S030). By their texts both rows do what is asked (CH-48, CH-46).
  - RC-P07 speaks of "the soundness of the database". Rows 11 to 14 do look at the file; what none of them looks at is whether its content is in order (section 7.6, no. 1).
  - PI-P02 names PF-S045 among the statements without an earlier record. A03 G-25 is one, for a part of it (section 2.7).
  - PI-P02 leaves out two inherited records near its statements: A04 AU-30 beside RC-S012 stands in the ledger itself, and A16 SD-13 beside PF-S041; no result changes.
  - RC-S034 names row 56 alone for the missing opening line of 09:14; row 57 warns as well (CH-08).
  - RC-S032 says that the metrics address answers 200 "always". What the code shows, and what CH-06 rests on, is that it answers 200 also after a failed query.
  - RC-U02 stays as it is for the period; for one day, 10-Aug-2026, legacy texts name row 41 as critical (IS-185, IS-233; CH-04).
  - FI-S001's column "last change" gives the author's date. For two commits, `e45f6b2e` and `b04c3765`, the author's date is 10-Aug-2026 and the date of the commit 13-Aug-2026.
- **Facts that the STUDY does not state are used here;** the record names its own reading in its evidence field. The main ones are the raised error of the journal mode for a file that is no database (NT-02), the promised fallback of row 17 (CH-09), the ten strategies for rising prices among the 16 files (TR-03), the settings and programs that leave delivery positions open (CH-04), the zeros of the metrics answer after a failed query (CH-06), the watchman's unit and two notes on it (CH-07), and two days of July 2026 of which legacy texts speak: the 15th, on which the alert e-mail did not work (section 7.6, NT-03), and the 17th, on which the trading program stopped at 08:16 (LG-02, NT-03).

No other statement of the STUDY was found to be wrong.

## 11. Ownership and hand-offs, by topic

The table names, for each topic, what its own files have to do with an A20 record. The owner field of a record names who owns the finding; so a topic can stand here although that field names A20 alone.

| Topic | What its owner may examine | A20 record |
|---|---|---|
| A01 | the start of the day and its opening line, which no row of Phase A asks for; the call of the hook | CH-08, LG-02, NT-33 |
| A02 | the guide's passage on the configuration rows; the names of the credentials | NT-01, CH-01 |
| A03 | the content of the database file; the second file; the tables without a writer | section 7.6; LG-31 |
| A04 | the sentence of the address function; the key's name; the token file after a failed refresh | CH-01, CH-02, FX-02 |
| A05 | the calendar reader that raises when the file of the year is missing | CH-09 |
| A06 | the way from outside to the receiver | section 7.6; CH-42 |
| A09 | the opening cash and the margin of carried positions | CH-04 |
| A12 | the positions that the evening leaves open | CH-04 |
| A13 | the clearing of a kill in the list of repairs; the warning on a kill of an earlier day | FX-01, CH-37, LG-02 |
| A14 | the alert files of the pre-flight; the log-in for the e-mail, for which no row asks | NT-30, LG-01; section 7.6 |
| A15 | the logger; the metrics answer; the dashboard's readiness; the watchman; the monitor of the alert channels declared for 08:20 | LG-01, CH-06, CH-07, CH-08, LG-31 |
| A16 | the declared time of Phase A; the banner; the shared sender and its title | LG-02, TR-01, NT-01, LG-03, LG-32 |
| A17 | the clock package; the units; the right to start a service | TR-02, CH-08, CH-10, FX-04 |
| A19 | the tests, which were read as text only | section 14.2 |

The operator documents of the legacy project belong to no topic (index rule 11); synthesis item S3 collects them.

## 12. For the discussion with Rama

Every ISSUE goes to Rama in one combined issue sheet after ChatGPT's review of this AUDIT (D-72, M4). This section lists what needs Rama's word; nothing is preselected, and no recollection of events is asked for.

### 12.1 Questions about the intent (3)

{{Q_LIST}}

### 12.2 Contested readings ({{N_CONT}})

{{KD_LIST}}

### 12.3 Conflicts of the sources that stay open

No side is chosen in any of the nine conflicts (IC). Four of them carry the points above: IC-01 the contested reading, IC-04, IC-05 and IC-07 the questions Q-02, Q-03 and Q-01. The other five stay open for Rama without a question of their own, and are to be shown in the issue sheet with their records: IC-02 on the word SKIPPED (TR-02), IC-03 on a warning that comes on every run (TR-03), IC-06 on the checks of the program's memory (CH-07), IC-08 on the list of repairs (FX-01) and IC-09 on the way to the broker (LG-03).

### 12.4 Open items that are not asked again

The ten entries of section 4.3, and A03-04 to A03-06 as far as A03's records on the database rest on them. Where a record stands beside such an entry, it holds what this AUDIT found on the subject; no status changes.

## 13. Proposal for the Audit Findings Register

One line for each ISSUE and UNKNOWN record. MATCH records have no register entry, nor have the observations of section 7.6. The register's fields on the treatment are not shown here; they are filled only after the discussion with Rama.

{{T_AFR}}

## 14. Totals and gaps

### 14.1 Totals

{{T_TOTALS}}

### 14.2 Gaps

- Runtime: nothing taken from the production machine is in the baseline, and the machine no longer exists (section 1.4). No occurrence of a finding is established; NT-03, CH-10 and FX-04 say what stays open.
- The last change of the package, commit `28469888` of 09-Sep-2026, lies after the last deployment that the repository records (PD-S040); whether the machine ever had it is UNKNOWN / NOT ESTABLISHED. It concerns the account label only.
- The specification that the code names is not in the repository (FI-S043); the intent comes from comments, commit messages, guides, samples and tests.
- Nothing was run, so no effect was observed; what the logging, database and process libraries do is taken from their published rules and from the two small tests of section 1.5 and those of the STUDY (section 1.4 there).
- The 16 test files that name the package were read as text only, by name and at the lines cited (FI-S020); their quality is A19's.

## 15. The check, points for ChatGPT and evidence

### 15.1 The check of this AUDIT

{{CHECK}}

### 15.2 Points for ChatGPT's review

ChatGPT answered the points in its review of the first version (24-Dec-2026). It asked for changes on the points 6 and 8 and in CH-07; the changes of Revision 1 stand in section 15.1. The points stand as they were asked, except 6, 8 and 10.

1. Whether the contested reading (section 12.2) is stated fairly on both sides.
2. TR-01 stands beside A16 CW-05 and A03 G-06. A16 left "the test of the writer" to A20. Is that the right side of the line?
3. TR-02: is ISSUE right although the texts and a test want SKIPPED for single rows? The record rests on the definition of the word, on unlike treatment of like cases and on what the result then says.
4. TR-03: is it one finding (a status that cannot be better than "with warnings" at its declared time), or two notes for the two rows?
5. CH-04 rests on the settings that allow delivery positions. Is it right that KNOWN DEFECT fails at (c), because the text of row 41 speaks of intraday positions?
6. CH-06 joined rows 19 and 48 with row 55. Since Revision 1 it holds row 55 alone, and the two others are the MATCH rows CH-47 and CH-48. Is that right?
7. LG-01 is what is left beside A03 G-25. Is it still a finding of its own?
8. CH-05, FX-01, FX-03, LG-03 and LG-04 were ISSUE (minor). Since Revision 1 CH-05 and FX-03 are the MATCH rows CH-46 and FX-35, each with a note. Is that right?
9. Whether any record repeats an earlier finding that sections 5.4, 6.4, 7.4, 8.4 or 9.4 leave with its owner.
10. NT-03, LG-02 and section 7.6 use notes of July 2026 on days when the alert e-mail or the trading program was down, CH-07 uses two notes on the watchman, and NT-01 and CH-04 use the runbooks and the list of expected alarms. The STUDY does not use these passages; most of them do not name the pre-flight, and a second search for this AUDIT found them. They are used as HISTORICAL only. Is the line kept in every sentence?
11. CH-07 holds only the two checks that the texts promise; the ten items of section 7.6 have no result. Is the line right?

## 16. Evidence index

- The A20 STUDY and its five evidence files at `10ee3054`: `A20_FRAMEWORK_PHASES_AND_RESULTS_2026-12-24.md` (PF), `A20_READINESS_CHECKS_2026-12-24.md` (RC), `A20_DECLARED_TIMES_READERS_AND_PREDECESSOR_2026-12-24.md` (PD), `A20_SOURCE_FILE_INVENTORY_2026-12-24.md` (FI), `A20_PRIOR_TOPIC_HANDOFFS_2026-12-24.md` (PI).
- Made with this AUDIT: `evidence/A20_AUDIT_INTENT_SOURCES_2026-12-24.md`.
- Baselines: trading-system-prod-snapshot at `970aabf3`; algocore_system at `10ee3054`.
- Working material (drafts and scripts) is not committed to `main` (D-17).
