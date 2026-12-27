# A15 evidence: source inventory and coverage ledger of all 230 files, files of other topics, and pointers to intent

**Status:** DRAFT — evidence for the A15 STUDY. Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A15.
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A15 opening commit was verified (D-76). The tables were made by read-only counting scripts; "Lines cited" and "Where" of section 4 come from the citations of the other evidence files.
**Purpose and scope:** Question 25 of the A15 opening direction: a file-by-file ledger of the 230 files that the Master System Investigation Index gives to A15, with size, last change, category of reading and place in the evidence; the reason and the limits of each category; the reconciliation with the index; the files of other topics whose fragments were read; what was not opened; what was read a second time; and the legacy texts that can serve as sources of intended behaviour. Nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text only, from the local read-only clone and from a plain copy of it without the excluded files; for "last change", the history of the same repository up to the baseline, without file contents. No file of the legacy system was run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); the other A15 evidence files; the Decision Register, D-07, D-12, D-21 and D-76; the Master System Investigation Index, entry A15 and Appendix A.

## 0. Conventions

- Labels, statement prefixes, placeholders and the rules of the tools underneath are those of `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), sections 0 and 8. All lines are at `970aabf3`.
- "Lines" counts newline characters (a last line without one counts too; pictures have none); "Defs" counts functions, methods included, and classes from the syntax tree of the text (`12 + 1` = 12 functions and 1 class); "Last change" is the last commit that touched the file, with its date in India time; "Blob" is the first 8 characters of git's own content hash.
- "Evidence" names the evidence file and its section, or a statement. DB1 is the dashboard file "frame and readers", DB2 "routes and services"; DP1 is the file of the pages, DP2 the file "documents, tests and other files".

## 1. Totals, categories and reconciliation

- FI-S001 FACT, counted by script on 27-Dec-2026: 230 files, @@L@@ lines, @@B@@ bytes. The @@NPY@@ Python files hold @@D@@ functions and @@C@@ classes. No file is marked as executable (all have the mode 100644). The plain copy that was read has the same content as the baseline for all 230 (blob compared).
- FI-S002 FACT, the index: the path rule of its entry A15 (three folders, six single files, 17 scripts of Appendix A), applied by script to the @@NTREE@@ files of the baseline, gives exactly these 230 files. The numbers equal those of D-76, D3.

| Category | Files | Lines | What stands in it | Reason | Limits |
|---|---|---|---|---|---|
@@CATS@@
| **Total** | **230** | **@@L@@** | | | |

- FI-S003 FACT, no program was left out: every file of A15 that a computer executes or reads as a declaration (Python, the project's own script, page templates, unit files, settings) is in one of the first two categories. The 49 test files are in the fourth, and the two bought-in libraries, which a browser executes, in the sixth. The search for a first-party program outside the list of D-76 found none.
- FI-S004 Limits that hold for every category: (a) the reader replaced e-mail addresses, machine addresses, user names in paths, account numbers, chat numbers, long numbers and long strings without spaces by marks, so such values were not seen; (b) no page was shown, no query was run and no workbook was made; (c) a file proves what it says and not that it ran.

## 2. The ledger: programs, declarations and pages

@@LEDGER1@@

## 3. The ledger: documents, tests and files listed only

@@LEDGER2@@

## 4. Files of other topics: the fragments read and why

- FI-S010 FACT: the table lists the @@NI@@ program, settings, schedule and database files of other topics that the CL, RP, SP, CT, DB and DP files cite by line. No file changes its owner. "Lines cited" joins ranges with at most seven lines between them. Owners are those of the index and its Appendix A.

| File | Lines | Blob | Owner | Lines cited | Why it matters for A15 | Where |
|---|---|---|---|---|---|---|
@@IFACE@@

- FI-S011 FACT: many statements rest on a text search over the whole baseline (who calls, writes or reads something). Files that such a search only named are not listed here. The inherited-items ledger (PI) quotes earlier approved records; the lines it names are lines of those records.
- FI-S013 FACT: @@NDOC@@ legacy texts that are not files of A15 are cited by line as HISTORICAL: @@DOCS@@.
- FI-S012 FACT: things that A15's programs write or read when they are run, none of which is in the repository: the two databases, the log files, the evidence files, the workbooks, the journals and lists of the day, the notes of the watchman and the reviews of the model, the reports of the System Manager, the marks of the disk monitor and of the canary, and the dashboard's own local settings file.

## 5. What was read a second time

- FI-S020 FACT: Claude worked alone (D-76, D4). After the eight evidence files of the reading parts were written, every statement in them was compared with the lines that it cites, and whole programs or longer parts were read again. The table names those longer parts. What it does not name was read in full once, and only the cited lines a second time. Statements that rest on a search or a count over many files were not counted again.

@@SECOND@@

## 6. Not opened

- FI-S030 FACT: not opened and not searched: `config/accounts.csv`, `.env*` files, `*.local.yaml`, token files, and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` (D-07 and the direction, section 6). The dashboard's own local settings file is named by eight files of A15 and is not in the repository.
- FI-S031 FACT: the two pictures of A15 were not opened; the 34 pictures of pages below `docs/audit/` (made with invented data in August 2026) belong to no path of A15 and were not opened either. The two bought-in libraries and the stylesheet were listed (DP-S146, S150).
- FI-S032 FACT: the repository holds no log, database, workbook, evidence file, model answer or service journal of the old system. One output of a report job survives as a file, `reports/weekly_patterns/patterns_2026-06-03.md`, and it holds no analysis (DP-S125).
- FI-U001 UNKNOWN / NOT ESTABLISHED: everything that only the machine, the mail or messaging account, the browser or the model service could show: files written, pages shown, messages received, jobs that ran, answers given.

## 7. Sources of intended behaviour for the AUDIT (pointers, not evaluated)

- FI-S040 FACT, a missing source: programs, pages and tests of the dashboard name a text and a picture for each of the 22 screens as the authority for its design (`gui/<number>. <name>.txt` and `.png`; for example `test_screen02_dashboard.py` L3, `config_view.py` L189). `docs/audit/approval_final_19aug/INDEX.md` L44 gives their place as a folder on a personal computer. The snapshot does not hold them, and its history never did (search over the names of all files of @@NCOM@@ commits). Only quotations are available.
- FI-S041 FACT, a second missing source: `docs/decisions/CONTROL_PLANE_DESIGN_17-Aug-2026.md`, the design of the control actions, is named by four files (`api/operations.py` L34, `control_client.py` L5, `services/controls.py` L4, `controls.html` L11) and is neither in the snapshot nor in its history.
- FI-S042 FACT, texts by subject, found by a word count over the documents of the baseline; the number behind a name is its number of lines:

| Subject | Legacy texts that speak of it |
|---|---|
@@INTENT@@

- FI-S043 FACT: no document of the baseline outside A15's own files describes the forward evidence contract (word search: `evidence_contract`, "forward evidence", "evidence epoch"); `config/cron_registry.yaml` L68 names the copy of its files, and MAN L49 its path. Its intent stands in the program's own text (EVC L1-45) and in commit messages.
- FI-S044 FACT, commit messages: @@NC15@@ commits of the history touch files of A15, the last one on 11-Sep-2026. Their messages are a further source of intent and were not evaluated in the STUDY.

## 8. Point for the AUDIT

- FI-P001 POINT: the authority for the 22 screens and for the control actions is missing from the snapshot (FI-S040, FI-S041), and no document describes the evidence contract from outside (FI-S043): decide with Rama which source of intent the AUDIT uses for these parts.
