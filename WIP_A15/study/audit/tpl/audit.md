# A15 — AUDIT: Reports, logs, monitoring and evidence

**Status:** DRAFT, not approved — the AUDIT of topic A15 (Document 04, section 4, step 6; D-76, M3; D-77). ChatGPT's review and the approvals are recorded in the Topic Completion Register, entry A15.
**Date:** 2026-12-27
**Revision history:** First version, 27-Dec-2026: written by Claude alone, checked by Claude in separate passes (section 20.1) and submitted to ChatGPT. Revision 1, 27-Dec-2026, after ChatGPT's review of the same day (not passed: two required corrections and minor points): MD-04 and TW-06 no longer minor; MD-01 without the KNOWN DEFECT label; LG-01, HP-02 and SM-05 and the count of files in section 2.1 stated more exactly (section 20.1). Revision 2, 27-Dec-2026, after ChatGPT's second review of the same day (not passed: one required correction): MD-01 reasoned anew with IS-092 and IS-093, its KNOWN DEFECT label given again (section 20.1). Revision 3, 27-Dec-2026, after ChatGPT's third review of the same day (not passed): MD-01 judged for each of its three values, the label kept for the memory value only; the effort levels stated in section 1.4, and the code parts that had run at high effort read again at xhigh: TW-08 added, a wrong sentence in TW-06 corrected, XU-31 and TW-31 refer to TW-08 (section 20.1). Revision 4, 27-Dec-2026, after ChatGPT's check of the commit `02b0d615`: TW-08 no longer uses the place of the excluded AI call (section 20.1).
**Purpose and scope:** The comparison of what the retained part of A15 does with what was intended: the log files, the evidence records, the counts of acts, the check of the candles, the health page and the probes, the metrics and the disk job, the excursion run, the evening check (System Manager) and the Control Tower: 26 files in full and two in part (D-77, A1). The other 202 files of A15 are set aside by D-77 and are not examined here. This AUDIT classifies; it proposes no treatment and no design.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 27-Dec-2026 as text only, from the local read-only clone, from a plain copy of it without the excluded files, and from the commit messages up to the baseline. No file of the legacy system was run, imported, tested, installed or changed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted. `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` were left out of every search and not opened (D-07).
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A15; the Decision Register, D-07, D-12, D-17, D-21, D-76 and D-77 (D-77 as committed in `3bacf1eb`, 59th version); the A15 STUDY (`A15_STUDY_2026-12-27.md`) and its thirteen evidence files; `evidence/A15_AUDIT_INTENT_SOURCES_2026-12-27.md` and `evidence/A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md`; the A01 AUDIT, section 1.6 (the KNOWN DEFECT rule), and its readings in section 1.6 of the later AUDITs.

Record IDs: LG (unit 1, log files), EV (unit 2, evidence records), TL (unit 3, counts of acts and daily values), CC (unit 4, check of the candles), HP (unit 5, health page and probes), MD (unit 6, metrics and disk), XR (unit 7, excursion run), SM (unit 8, System Manager), TW (unit 9, Control Tower) and XU (unit 10, across the units). ISSUE records count from 01, UNKNOWN records from 10, MATCH records from 30; numbers that do not appear are not used. IS-nnn is a row of the intent-sources file. CL-, SP-, CT-, FI- and PI-Snnn, -Pnnn and -Unnn are statements, points and UNKNOWN items of the STUDY's evidence files, unchanged.

## 1. Scope, method and rules

### 1.1 What is examined and what is not

- Examined (D-77, A1): `core/logger.py`, `core/evidence_contract.py`, `core/evidence_artefact_manifest.txt`, `core/effect_telemetry.py`, `core/daily_stats.py`; the 14 files of `ops/`; `capture_metrics_baseline.py`, `check_vm_state.py`, `disk_monitor.py`, `healthcheck_server.py`, `liveness_probe.py`, `monitoring_canary.py` and `system_manager.py` in `scripts/`: 26 files, 6,132 lines, in full. In part: `scripts/reconstruct_excursions.py` and `scripts/gemini_data_integrity_check.py` (931 lines), within the limits of D-77 (A2).
- Set aside (D-77, D1 to D3 and D6): the dashboard, the existing reports, five scripts that make lists or texts for reading, and the old AI programs: 202 files, 75,804 lines. "Set aside" means not examined. It is no finding, no MATCH and no statement that no defect exists. Every earlier finding and every entry of the Open Issues Register that touches these files keeps its ID, owner, classification and status. The coverage ledger lists each of them.
- Heartbeats, end marks and files of set-aside programs are looked at only as the Control Tower and the System Manager read them. The dashboard is named only as a declared reader.

### 1.2 Boundaries with other topics

A15 owns the logger, the evidence records, the counts, the probes, the metrics, the evening check and the tower. The meaning of what they watch stays with its topic: settings A02, database A03, candles A05, capital and limits A09, the stored excursions A11, the end of the day A12, the kill switch A13, alerts and their delivery A14, declared times and heartbeats A16, installation and security programs A17, tests A19, pre-flight A20. **Findings of the closed topics keep their IDs, classifications, owners and statuses and are not raised again.** Where one of them touches these files, a unit says whether it still holds for A15's side, and no more.

### 1.3 Baseline and limit

All lines are at `970aabf3`. The snapshot holds no log, database, evidence file, report, message or service journal of the old system (FI-S032), and its machines no longer exist (Rama, 05-Oct-2026; Document 06, section 4.2). So every statement about behaviour says what the text does when it is reached. A schedule, a unit file, a call or a heartbeat in the code proves no run, no message and no reader.

### 1.4 Method

The seven steps of Document 08, section 6, inside the method of D-76, in the ten units of D-77 (A4), units 1 to 9 in order and unit 10 last. For each unit: the sources of the intent first; then every function, input, output and failure path against them; then the earlier records on the subject, searched before a finding was opened; then one record for each checked item with the fields of Document 04, section 5.4. Legacy texts that report a figure or an event of the machine are used as HISTORICAL only. Claude worked alone, without helpers (D-76, D4), on Opus 5.6. Effort, from the record of the session: xhigh for units 1 to 9 (27-Dec-2026, 12:39 to 13:06 IST), high from then on. So unit 10, the reading of the records beside the code, the added MATCH rows and the corrections of Revisions 1 and 2 ran at high effort, which is not what D-77 (D5) asks where they read old code. For Revision 3 these parts were read again beside the code at xhigh (section 20.1). Claude saved each unit to the temporary branch `wip/a15-topic`, which is never merged (D-17).

### 1.5 Results, labels and the KNOWN DEFECT rule

- **MATCH:** the program does what the sources intend. **ISSUE:** a difference from the intent; sources that differ, of which the code follows one; or, without a stated intent, a weakness of a kind of Document 04, section 5.3, that the code itself shows. **UNKNOWN / NOT ESTABLISHED:** only evidence of the machine could answer.
- Every legacy source of an intent is HISTORICAL. Where sources differ, no side is chosen (section 17.3).
- **Minor:** the case changes no order, exit, close, stored status, capital figure or alert, and the program still does what it is there for. As in the A14 AUDIT, an alert is changed when a message is lost, held up, sent twice or given another severity. **Latent:** the case needs an input, a setting or a wiring other than the committed one, or an event that no source shows, for example a failed message, a file that cannot be read or a restart after a failure.
- **KNOWN DEFECT** (rule of the A01 AUDIT, section 1.6, unchanged) needs all four: (a) the code has a mechanism for the case; (b) by the language's rules it fails for certain whenever the case occurs; (c) the case is one that the code or a source says it handles, and it can arise under the documented set-up; (d) the outcome contradicts every source found. **Contested:** all four hold on one reading and not on another. **Provisional:** the label stands for ChatGPT's review and Rama's decision and says nothing about whether the case ever occurred.
- **Result: KNOWN DEFECT (provisional) given @@N_GIVEN@@** (@@GIVEN@@); **contested @@N_CONT@@** (@@CONT@@). For every other ISSUE the record names the condition that fails.
- The record fields are those of Document 04, section 5.4, with the issue category (5.3), the impact, the owner and the cross-references. No record needs an answer of Rama to be classified.

### 1.6 Short names

LOG `core/logger.py`; EVC `core/evidence_contract.py`; MAN `core/evidence_artefact_manifest.txt`; ETL `core/effect_telemetry.py`; DST `core/daily_stats.py`; GDI `scripts/gemini_data_integrity_check.py`; HCS `scripts/healthcheck_server.py`; LVP `scripts/liveness_probe.py`; CAN `scripts/monitoring_canary.py`; CVS `scripts/check_vm_state.py`; CMB `scripts/capture_metrics_baseline.py`; DSK `scripts/disk_monitor.py`; RXC `scripts/reconstruct_excursions.py`; SYM `scripts/system_manager.py`; in `ops/control_tower/`: TWN `runner.py`, TWA `aggregator.py`, TWF `freshness.py`, TWR `reporter.py`, TWD `db.py`, TWZ `size_logger.py`, TWK `disk.py`, TWV `severity.py`, TWH `health.py`, TWT `status.py`, TWC `cli.py`. MAIN `main.py`; REG `config/cron_registry.yaml`; CRON `deploy/cron/trading-system.cron`. "L" is a line. "The machine" is the production server; "the tower" the Control Tower; "the evening check" the System Manager; "the officer" the Cron Officer (A16); "end mark" the file that a job's line writes when it ends.

### 1.7 Security

No credential value, address, account label, chat identifier or machine path is written here. D-07 is in force: no credential was looked for, and no statement about a possible leak is made. What the copy protection behind check 9 of the evening check is worth was not assessed.

## 2. Coverage

### 2.1 By unit

@@T_UNITS@@

Of the 28 files, 27 are Python files; two of them, the package files `__init__.py` in `ops/`, hold no function, and the other 25 hold @@N_FUNC@@ functions. A script compared each of them with the lines that the records name: @@N_FUNC_CITED@@ stand inside the lines of at least one record. The other @@N_FUNC_NOT@@ are @@FUNC_NOT@@.

### 2.2 Points, UNKNOWN items and earlier findings

@@T_COVER@@

Section 3 of the coverage ledger says for each point and each UNKNOWN item where it is answered or why it is set aside; section 4 does the same for each of the 437 earlier items; the 286 include three that were looked at and have no side in A15's programs. Points that led to a check and to no ISSUE: @@NOISSUE@@.

### 2.3 Kinds of issues looked for (Document 04, section 5.3)

@@T_KINDS@@

### 2.4 Counts and comparisons made for this AUDIT

All were made over the text, with Python's own syntax reader or with text searches; nothing was imported.

@@T_COUNTS@@

## 3. Sources of the intent (summary)

The intent-sources file holds @@N_IS@@ rows with file, lines and quoted words; a script compared every quotation with the baseline (@@N_Q@@ quotations, no difference).

- **Log files:** locked decisions L1 to L11 and two foundation rules; later commits for the encoder and the separate writer. This is the only unit with locked decisions.
- **Evidence records:** the program's own text, commit messages of September 2026 and the test of the contract; no document outside the program describes them (FI-S043).
- **Counts of acts:** the contract of 01-Aug-2026, its build note and the head of the list `config/expected_managers.yaml`.
- **Units 4 to 9:** heads and comments of the programs, commit messages, `docs/SYSTEM_MAP.md`, `docs/expected_alarms.md`, notes and audits of June to August 2026, comments in the settings, the schema and the registry, and tests. No decision was found on what a check is to say when its input is missing. For that reason condition (d) of the KNOWN DEFECT rule fails for several findings of section 14, family 1.

@@UNITS@@

## 14. Findings that belong together

INTERPRETATION. This section adds no finding and no count. It answers point SP-P019 and shows what the units have in common.

1. **A check says "in order" without having looked:** CC-01 (candles), XR-01 and XR-02 (excursions), HP-01 (a hanging program is "ALIVE"), MD-04 (a day without samples), SM-05 (nine lines of the evening check), TW-01 and TW-02 (the tower). Earlier records of the same kind: A03 U-15, A16 JR-05, A20 CH-06. Common to all: "nothing found" and "nothing looked at" end in the same word.
2. **A right sign that nobody sees:** HP-02 (the health page has no reader after the pre-flight), HP-03 (nobody watches from 16:00 to 17:35), LG-01 (lines that miss the trades file), TW-05 (a message that is lost once), MD-01 (three figures of the measuring script). In the same direction: A16 JR-11 and JR-12 (the liveness probe and the disk job are not watched themselves).
3. **An alarm that comes on quiet days, or again and again:** MD-02 (each evening), SM-02 (a cap that does not apply), SM-03 (files that nobody is sure to make), TW-03 (a day without a signal), TW-04 (a figure that changes), TW-06 (a mild first line above a serious finding), TW-08 (a job still at work).
4. **Two places with two rules for one thing:** SM-01 and HP-04 (the day of the opening against the day of the close), SM-02 (caps), MD-03 (size of the database), TL-01 (the list of parts against the program).
5. **A text that says more than is done:** SM-04, SM-06, HP-05, HP-06, TL-02, EV-01.

The remaining records (LG-02, LG-03, EV-02, EV-03, TW-07) stand alone.

## 15. Notes on the STUDY

The STUDY is not changed. For the RECONCILED TOPIC RECORD:

- **M-01.** DP-S118 says that the measurement of 19-Aug-2026 "agrees with CT-S013". CT-S013 is about sizes and the disk value and does not support its part on processor and memory. The right support is the comment at CMB L120-127 and commit `1e74bf6` (IS-060), which say that the package for these values was missing on the machine; see SP-S131 and MD-01. The measurement itself stays HISTORICAL. This AUDIT does not use the reference to CT-S013.
- **M-02.** DB-S154 says, with CT-S013, that a stored history of processor and memory does not exist. CT-S013 does not show that. What the code shows: CMB stores both values every five minutes and once a day (CMB L131-168, L226-250; MD-30), as -1 or 0 when the package is missing (MD-01, MD-04). So the place for a history exists. Whether a real value was ever stored is UNKNOWN / NOT ESTABLISHED; the measurement in DP-S118 found none (HISTORICAL).
- **M-03.** Section 17.1 of the STUDY leaves out two of its 13 UNKNOWN items. Both are carried here: CL-U011 as TL-10, SP-U003 as HP-10 (the part on the health page; the part on the watchman is set aside).
- **M-04.** The last row of the table in section 3 of the STUDY must read 35 files and 6,836 lines (FI file, section 3.4), not 34 and 6,835. The totals of 230 files and 82,867 lines are right. The coverage ledger uses the right numbers.
- Facts that the STUDY does not state and that this AUDIT adds are marked in their records as an own count or an own reading; the main ones are in LG-01, LG-02, EV-01, EV-02, TL-01, HP-02, SM-02 and SM-05 (9).

No other statement of the STUDY on the examined files was found to be wrong.

## 16. Ownership and hand-offs, by topic

A15 owns or shares every record. This table names the other topics that a record's owner field gives a part to. It changes no owner of an earlier finding.

@@T_OWN@@

## 17. For the discussion with Rama

Every ISSUE goes to Rama in one combined issue sheet after ChatGPT's review of this AUDIT (Document 04, section 5.5). Nothing is preselected.

### 17.1 Questions about the intent

None is needed to classify a record. Two questions belong to the issue sheet: how each ISSUE is treated for the new system, and whether the conflicts of section 17.3 get entries of their own in the Open Issues Register (Rama's answer for A14 was for A14 only).

### 17.2 Contested reading (1)

- **KD-1 (TW-04).** A person's `ack` is meant to stop the message of a known condition. When the text of the finding holds a figure that changes, the message comes again. If the promise of `ack` counts: KNOWN DEFECT (provisional). If the identity of a finding counts, which the same documents build from type, name and reason: no label.

### 17.3 Sources that differ

No side is chosen.

| No. | The two sides | Record |
|---|---|---|
| IC-01 | the cap of positions is "PORTFOLIO-wide", against delivery caps that are the delivery book's own (IS-075) | SM-02; A09-Q-07 (open) |
| IC-02 | `ack` suppresses the message (IS-077), against an identity that includes the changing text (IS-079) | TW-04 (KD-1) |
| IC-03 | every stage without a row after its time is MISSING (IS-077, IS-078), against stages that can be "LEGITIMATELY absent" (IS-080, said for days without trading only) | TW-03 |
| IC-04 | "external uptime monitors" read the health page (IS-047, IS-049), against a page that answers on the machine itself only (IS-048) | HP-02, HP-10 |
| IC-05 | code 0 means CLEAN (IS-039), against tests that want 0 when nothing could be compared (IS-040) | CC-01 |
| IC-06 | code 0 is "clean" and code 2 "warnings only" (IS-068), against the rule that only a violation raises the level, so that a report with warnings goes out as INFO like a clean one (IS-072) | SM-03 |

The conflict about how long log files live stays with A03 E-45.

### 17.4 Open items that are not asked again

- The 31 entries of the Open Issues Register whose Owner names A15 keep their status (coverage ledger, section 4). None is answered or closed here.
- A09-Q-07 (caps for delivery trades) stays open; SM-02 only shows what follows for the evening check.

## 18. Proposal for the Audit Findings Register

One line for each ISSUE and UNKNOWN record. MATCH records have no entry. The fields on the treatment are filled only after the discussion with Rama. The register is not changed by this AUDIT.

@@T_AFR@@

## 19. Totals and gaps

### 19.1 Totals

@@T_TOTALS@@

### 19.2 Gaps

- No occurrence of any finding is established. LG-10, EV-10, TL-10, CC-10, HP-10, TW-10 and XU-10 say what stays open.
- Nothing was run. What Python's library, SQLite, git and the service manager do is taken from their published rules (CL file, section 8; LG-03) and marked INTERPRETATION.
- 202 files are not examined (D-77). Where a set-aside program is the only maker or reader of a record, only the examined side is judged.
- Tests were read for what they expect, at the lines cited; their quality is A19's.
- The commit messages and documents used as intent are those found by searches for the names of the examined files, functions, settings and tables; a text that names none of them could have been missed.

## 20. The check and points for ChatGPT

### 20.1 Claude's own check

This is no independent review: the writer checked the writer's own work. ChatGPT's review is the first look from outside.

@@CHECK@@

### 20.2 Points for ChatGPT's review

1. Are the four provisional labels right? Other readings that were weighed: at XR-01, that (a) fails, because the code has no step for the days in between at all; at SM-01, that the day of the opening was a choice, for which no source was found; at TW-01, that the case needs a damaged database, for which A03 Y-03 shows a documented way. MD-01 lost the label in Revision 1 and has it again since Revision 2, since Revision 3 for the memory value only.
2. KD-1 (TW-04): are both readings stated fairly?
3. CC-01: condition (d) fails only because two tests expect code 0. Is that enough to withhold the label?
4. SM-02 stands beside A09 RE-02 and the open question A09-Q-07. Is a finding on the check right while the rule itself is open?
5. HP-02 and HP-03 are known gaps in the legacy texts. Is ISSUE right?
6. SM-05 joins nine lines in one finding, SM-03 three files. Is that the right form?
7. XR-01 and XR-02: do they stay inside the limits of D-77 (A2)?
8. The word "minor" at HP-05, HP-06 and MD-03, and the wider reading of "latent" in section 1.5.
9. Does any record repeat an earlier finding that should stand alone with its owner?
10. Is the coverage ledger complete in the sense of D-77 (A3)?

## 21. Evidence index

- The A15 STUDY and its thirteen evidence files at `17654586`; those cited here: `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), `A15_MONITORING_AND_REPORT_SCRIPTS_2026-12-27.md` (SP), `A15_CONTROL_TOWER_2026-12-27.md` (CT), `A15_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` (FI) and the three files on inherited items (PI).
- Made with this AUDIT: `evidence/A15_AUDIT_INTENT_SOURCES_2026-12-27.md` and `evidence/A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md`.
- Baselines: trading-system-prod-snapshot at `970aabf3`; algocore_system at `3bacf1eb`.
- Drafts and scripts are not committed to `main` (D-17).
