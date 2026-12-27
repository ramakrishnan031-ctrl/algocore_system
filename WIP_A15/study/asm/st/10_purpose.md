# A15 — STUDY: Reports, logs, monitoring and evidence

**Status:** DRAFT — the STUDY of topic A15 (Document 04, section 4, step 4). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A15.
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from its own static reading of the baseline and the thirteen evidence files (section 18.3), after the A15 opening commit was verified (D-76; section 1.4).
**Purpose and scope:** The factual study of how the legacy system reported, logged, watched and showed what it did, at the fixed baseline: the log set-up and the evidence recorder, the report workbooks, the 17 monitoring and report scripts, the Control Tower and the web dashboard with its 22 screens. It holds the complete list of A15's files and A15's side of every item that the closed topics and the registers leave with this topic. It answers the 28 questions of the opening direction (section 1.8). It classifies nothing as ISSUE, MATCH or KNOWN DEFECT: the comparison with intent is the AUDIT's (Document 04, step 6).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text, from the local read-only clone and from a plain copy of it without the excluded files, with a reader that masks identifiers, text searches, counting scripts and read-only `git` commands. Nothing in it was written, run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted. `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` were not opened and not searched (D-07). Project records: algocore_system `main` at `5b4adb0786bc7de0d2babd0859d24e00bbe0837c`, read only.
**Related documents:** Documents 02, 04, 05, 06 (section 4.2), 07 and 08; the Master System Investigation Index, entry A15 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25, D-28, D-36, D-74 and D-76; the opening direction for A15 (ChatGPT, 26-Dec-2026); the RECONCILED TOPIC RECORDS and AUDITs of A01 to A14, A16, A17 and A20 (owner rows and pointers); the Open Issues Register; the Audit Findings Register; the thirteen evidence files of section 18.3.

Statement IDs: the letters name the evidence file, listed in section 18.3: CL (logs and evidence), RP (reports), SP (scripts), CT (Control Tower), DB (the dashboard's web program, two files), DP (its pages, documents and tests, two files), CH (chains and metrics), FI (file inventory), PI (inherited items, three files). The same IDs carry into the AUDIT and the RECONCILED TOPIC RECORD. IDs leave gaps. The letter S marks a statement, U an UNKNOWN, P a point for the AUDIT. File and line references, with the names of functions and classes, stand in the evidence files. Short names of programs, such as DAP or SYM, are explained in the head of the evidence file that uses them.

Words used: the "trading program" or "engine" is the program that MAIN (`main.py`) starts; the "trade review" is the daily workbook of 16:07; the "tower" is the Control Tower in `ops/`; a "screen" is one of the 22 numbered pages of the dashboard; the "watchman" is the program that hands log lines to a language model; the "machine" is the production server; "declared" means written in the schedule, the registry, a unit file or the settings.

## 1. Purpose, scope, exclusions, baseline and method

### 1.1 Purpose and scope

The 230 files that the index gives to A15 (its entry A15 and Appendix A): 82,867 lines, 133 Python files (FI-S001, FI-S002; section 3); and, for the handoffs only, the named places in files of other topics (FI-S010).

### 1.2 Exclusions and boundaries

- A15 owns how something is recorded, watched, reported and shown. The value, the decision and the stored record behind it stay with the topic that makes them; section 16 names them one by one.
- Settings are A02's, the databases A03's, the making and sending of alerts A14's, the declared times and heartbeats A16's, installation, units and security controls A17's, tests as tests A19's.
- Paper mode is not studied (live only).
- Synthesis items S1 to S5, later topics (A18, A19) and the design of the new system are not part of this STUDY.

### 1.3 Fixed baseline

trading-system-prod-snapshot at `970aabf3` (D-21), a commit of 11-Sep-2026. The repository holds no log, database, workbook, evidence record, model answer or service journal of the old system (FI-S032).

### 1.4 Method

- D-76 (D2 to D4): after the opening commit `5b4adb07` was verified, Claude read in six parts: core files, reports, scripts, Control Tower, the dashboard's web program, and its pages, documents and tests. 89 files (35,295 lines) were read in full; 34 pages and page scripts for what they show and do; 23 texts as history and intent; 49 test files for their intent; 35 files were listed only. Reasons and limits of each kind of reading stand in the FI file, section 1.
- Counts are the output of read-only scripts of 27-Dec-2026: files, lines and definitions (FI-S001), addresses of the dashboard (DB-S221), names of tables and columns against the text of the two schema files (DB-S219, SP-S154), inherited items (PI-S001 to PI-S006).
- Rules of the tools underneath, such as Python's logging library, SQLite's date functions and the service manager, are taken from their published texts and named with version and place (CL-S091 to CL-S099).
- One step of 27-Dec-2026 is stated for completeness: a throwaway check loaded the text of the two schema files into an empty database in Claude's own working memory to test names of columns. It is not a source of any statement; it was replaced by a script that only reads text. No program of the old system was involved.

### 1.5 No independent helper checked this STUDY

D-76 (D4) has Claude work alone. No independent helper has checked this STUDY or its evidence files.

Claude checked the eight evidence files of the reading parts itself, in a separate pass after they were written: every statement against the lines that it cites, with whole programs read a second time where a statement rests on more than a few lines. Of the 35,295 lines of the programs, @@TWICE@@ were read twice; of the pages, whose files hold 17,487 lines, only the cited places, @@TWICEP@@ lines (FI file, section 5). The three files of inherited items were built by script from the registers and read once in their finished form. The chains and the metric table were written from the checked files. After that every sentence of this STUDY was compared with the statements that it names.

The pass changed the wording or a citation of @@CHG@@ statements and added @@NEW@@. The changes that matter most: the trade review calls two kinds of data missing which the baseline stores elsewhere (RP-S087, RP-S088); two reports say "clean" without having compared anything (SP-S200, SP-S201); one candle is enough for a day to count as complete (SP-S204); screen 06 calls failed trades "Closed" (DB-S230); "drawdown" is the worst price move of a trade on two screens (DP-S152).

Limits: statements that rest on a search or a count over many files were not counted a second time by another way. A check by the writer finds fewer errors than one by a second reader.

### 1.6 Runtime evidence limit

A program, a declared job, a unit file, a page or a committed file is a declaration, never proof that something ran, was shown, sent or read. Every statement about behaviour is about what the text does when it is reached. No page was opened in a browser, no query was run on a database of the old system and no workbook was made. What ran on the machine is UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2; section 17). Legacy texts about runs are HISTORICAL.

### 1.7 Labels

FACT (read in the files), INTERPRETATION (a reading of facts, with its basis), UNKNOWN / NOT ESTABLISHED, HISTORICAL (a legacy text's claim about the past or about the machine), OPEN QUESTION. Defects that the old project had written down itself are marked HISTORICAL here; the label KNOWN DEFECT is left to the AUDIT.

### 1.8 Where the direction's questions are answered

| Question (shortened) | Section | Main statements |
|---|---|---|
| 1 Reports: trigger, inputs, calculation, format, storage, next reader | 4.1 to 4.3, 12.1, 14 | RP-S001, S002, S050, S076, S078, S081; SP file, sections 1, 5 and 6; CT-S030; DB-S108, S116 |
| 2 Where every field of the reports comes from | 4.2, 4.3 | RP file, sections 2.2 to 2.9 and 3; RP-S020 to S022, S051, S064, S075, S087 to S092; SP-S152 |
| 3 Missing, old, incomplete or failing inputs | 4.2 to 4.4, 10.1 | RP-S051, S058, S060, S067, S071, S072, S074, S078, S085, S088; SP-S143, S144, S151, S154, S200, S201 |
| 4 Files, rows, views, mails, handoffs | 4.1 | RP-S083; SP-S153, S183; CT-S029, S030 |
| 5 The logger from set-up to reader | 5 | CL-S001 to S012, S080, S081, S091 to S094 |
| 6 Evidence contract and manifest | 6.1 | CL-S020 to S033, S060, S061, S082, S095, S101 |
| 7 Writers and readers, and whether they agree | 7.1 | CL-S010, S011, S031, S045; SP-S013, S014, S041; DB-S034 to S036, S064, S065; RP-S020 to S022; CT-S003 |
| 8 Missing, doubled, misleading, cut or unread records | 7.2 | CL-S012, S027, S032, S033, S045; SP-S016, S145, S153, S200; DB-S201, S230; CT-S042 |
| 9 What stays; what cannot be established | 5.3, 7.3, 17 | CL-S080 to S083; CT-S041; DB-S093, S117; all U statements |
| 10 Every metric from source to display | 8 | CH file, section 7; SP-S130 to S134; DB-S068, S112 |
| 11 The Control Tower's indicators | 9 | CT-S001 to S030, S040 to S048 |
| 12 Old, missing, conflicting, failed values; green beside unknown | 10.1, 10.2 | CT-S049, S050; SP-S090 to S092, S171, S172, S175, S200 to S202; DB-S021, S153 to S160, S203; DP-S004, S012, S056, S057; RP-S059, S069 |
| 13 Event, declaration, heartbeat, marker, last known value | 10.3 | CT-S017, S046, S051; SP-S105, S115; RP-S075; DB-S050, S144, S191 |
| 14 Pages, addresses, services, sources, scripts, actions | 11.1 | DB-S221 and the table of all addresses; DP-S098 and the table of all pages |
| 15 The source of each displayed value | 11.2 | DB1, section 4; DB2, sections 3 to 10; DP1, sections 2 to 8 |
| 16 View, ask, trigger, acknowledge, change, export | 11.3 | DB-S108 to S110, S116, S229; DP-S006, S028 to S038, S045, S081; CT-S008 |
| 17 Access protection: names and places only | 11.4 | DB-S006, S010, S011, S017, S018; DP-S009 |
| 18 The programs with a language model | 12.1 | SP file, sections 1 and 2 |
| 19 The watchman's reading and escalation | 12.2 | SP-S010 to S023, S030 to S035; CL-S070 to S072 |
| 20 Outputs that other A15 programs read, or that nobody reads | 12.3, 7.2 | SP-S042, S047, S052, S082, S145; DP-S125 |
| 21 No claim that a model ran or answered | 12.3 | SP-U001, SP-S187 |
| 22 Canary, liveness, disk, health and other probes | 13.1, 13.2 | SP file, sections 3 and 4 |
| 23 Process alive against system correct | 13.1 | SP-S090 to S095, S105, S115, S202; DB-S020 |
| 24 The boundary with A01 at the health address | 13.3 | SP-S090, S188 |
| 25 File inventory and ownership | 3 | FI file |
| 26 Earlier records reconciled | 15, 16 | PI files |
| 27 Document 08's chain for every component | 14 | CH file, sections 1 to 6 |
| 28 Points for the AUDIT over every area | 18.1 | all P statements |

### 1.9 Security restriction

D-07 and section 6 of the direction are in force. No credential file was opened, no credential value was looked for or written down, no log line, instruction text or model answer is reproduced, and nothing was contacted. Settings and variables appear by name, place and purpose only; addresses, account and chat identifiers, names of persons and machine paths are replaced or left out (FI-S004, FI-S030, FI-S031). The dashboard's access protection is named by place only and not judged. Whether logs or texts of the old system hold credential values was not examined.

