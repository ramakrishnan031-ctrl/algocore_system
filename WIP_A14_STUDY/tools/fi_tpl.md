# A14 evidence: source file inventory, files of other topics, tests and pointers to intent

**Status:** DRAFT — evidence for the A14 STUDY. Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3). ChatGPT's review is recorded in the Topic Completion Register, entry A14.
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A14 opening commit was verified (D-74). The tables of sections 1 to 3 were made by a read-only counting script; "Lines cited" and "Where" of section 2 come from the citations of the other evidence files.
**Purpose and scope:** The eight files that the Master System Investigation Index gives to A14, with sizes from tool output (question group 1 of the A14 opening direction); the files of other topics whose fragments were read, with owner and reason; the tests as pointers to intent; what was not opened; the legacy texts that can serve as sources of intended behaviour. Nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 24-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with text searches, counting scripts that read the files as text, and read-only `git` commands. Every search excluded `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` (D-07); none of them was opened. Nothing was written, run, imported, tested or installed, and nothing outside was contacted.
**Related documents:** `A14_SEND_PATH_AND_SETTINGS_2026-12-24.md` (section 0: labels, prefixes, short names); the A14 STUDY (`A14_STUDY_2026-12-24.md`); the other A14 evidence files; the Decision Register, D-07, D-12, D-21 and D-74; the Master System Investigation Index, entry A14 and Appendix A.

## 0. Conventions

- Labels, statement prefixes and short names are those of the send-path file (NS), section 0. A blob is the first 8 characters of the git blob ID, a SHA-256 value its first 16. All lines are at `970aabf3`.

## 1. The eight files of A14

- FI-S001 FACT: counted by a read-only script on 24-Dec-2026: newline characters, bytes, functions with methods, and classes from the syntax tree of the text. Totals: 8 files, @@L@@ lines, @@B@@ bytes, @@D@@ functions, @@C@@ classes. "Last change" is the last commit that touched the file, by `git log`. All eight have the mode 100644.

| Short name | File | Lines | Bytes | Functions | Classes | Last change | Blob | SHA-256 (16) | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
@@FILES@@

- FI-S002 FACT: the index entry A14 names five files in `alerts/`, the unit file and one script; these are seven of the eight. The eighth, `alerts/__init__.py`, holds one comment line and no code. No index entry names it: it is recorded as a package marker without an owner and is left to S1 (D-74, A1). The folder `alerts/` holds no other file at the baseline. All eight were read in full.
- FI-S003 FACT, imports from the project: TN takes CRT, one JSON class of LOG, and TMA; CRT takes TMA; DEL takes nothing; CRA takes LOG and ACR, and inside functions `core/cron_registry.py` and TN; MSN takes MST, while its clock and its two channels are given to it by MAIN; AW takes CRT, DEL, CFL, TMA and ACR, and TN inside its Telegram way.
- FI-S004 FACT, names that sound alike and are not A14's: the unit `deploy/systemd/trading-watchman.service` and `scripts/gemini_watchman.py`, the canary and the liveness probe (A15); `deploy/systemd/cron-watchdog.service` and `scripts/cron_watchdog.py`, a timer unit and a job that watch other jobs (A17's unit, A16's script); `core/logger.py`, the log set-up of the trading program (A15).
- FI-S005 FACT, use: each of the seven files other than INI has a user in the production code: TN by MAIN, the jobs, CRA and AW; CRT by TN, AW and 16 direct callers; DEL at seven places; CRA by the timer of ten jobs; MSN by MAIN; AW by AWU (NS-S003, NS-S062; CS-S002; CM-S002, CM-S021; SW-S050). No text in the eight files calls one of them replaced or out of use (word search: "deprecat", "obsolete", "superseded", "legacy"); "legacy" stands only for one form of naming the target in TN (NS-S005).

## 2. Files of other topics: the fragments read and why

- FI-S010 FACT: the table lists the @@NI@@ program, settings, unit and database files of other topics that the NS, SW, CM, CS and SR files cite by line. No file changes its owner. "Lines cited" joins ranges with at most seven lines between them. Owners are those of the index and its Appendix A. "Where" names the evidence file, with its section.

| File | Lines | Blob | Owner | Lines cited | Why it matters for A14 | Where |
|---|---|---|---|---|---|---|
@@IFACE@@

- FI-S011 FACT: files that A14's programs write or read when they are run, none of which is in the repository: the alert files and their renamed forms in `data_store`; the watcher's lock, attempt counters, mail state and "degraded" marker in the same folder; `logs/failed_alerts.log`; the watcher's dated log; the program's own log files (NS, SW and SR files).

## 3. Tests: pointers to intent only (A19)

- FI-S020 FACT: a word search (names of A14's modules, classes and functions, "alert-watcher", the file name of an alert file, "failed_alerts") finds @@NTALL@@ test files. The @@NT@@ of the table are about A14's code or about the content and severity of a message; the others only name it. None was run. Their words can show an intention; a test proves nothing about a run on the machine, and their quality is A19's. The number of test functions is a count of `def test_`.

| File | Lines | Test functions | What it is about |
|---|---|---|---|
@@TESTS@@

- FI-S021 FACT: the heads of `test_telegram_notifier.py`, `test_alert_watcher.py` and `test_alerts_pipeline.py` say that all requests and mails are replaced by stand-ins. `tests/conftest.py` L359-402 redirects the folder of the alert files for all tests, because a full test run on the machine had sent test alerts by e-mail as real ones (HISTORICAL; its own text).

## 4. Not opened, and the limit of the evidence

- FI-S030 FACT: not opened and not searched: `config/accounts.csv`, `.env*` files, `*.local.yaml`, token files, and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` (D-07). TN, AW and MAIN take the bot token, the chat identifiers and the mail password from environment variables; names and places are recorded, no value.
- FI-S031 FACT: addresses, account labels and a key's fingerprint stand in some files that were read (SYC L452, L460-462; CRT L77; `config/security.yaml`; several legacy texts and commit messages). They are replaced by placeholders or left out. Whether logs or texts hold credential values was not examined (D-07; the direction, part D).
- FI-S032 FACT: the repository holds no log, no alert file, no failed-alerts log and no mail of the old system. What is known of them comes from dated legacy texts (HISTORICAL; SR file, section 7).
- FI-U01 UNKNOWN / NOT ESTABLISHED: everything that only the machine, the mail account or the Telegram account could show: values set, files present, sends made, messages received, states of units, packages installed.

## 5. Sources of intended behaviour for the AUDIT (pointers; not evaluated)

- FI-S040 FACT, decisions: `docs/locked_decisions.yaml` G8 (L146-156) and the module locks CR1-CR10 (L1721-1861), TG1-TG12 (L1867-2034) and AW1-AW11 (L2040-2202).
- FI-S041 FACT, build instruction of the first three modules: `docs/web_claude/01_module_instructions/module_24_alerts_trio.txt` (483 lines); for the channels, `docs/web_claude/04_post_build_ops/task2b_telegram_whitelist.txt` (102 lines).
- FI-S042 FACT, texts in A14's own files: TN L1-44, L187-228, L245, L270-299, L348-374; CRT L1-48; DEL L1-90; CRA L1-31; MSN L1-148; AW L1-60, L487-509, L715-724; AWU L1-8, L19-23, L28-33; and the comments of the settings (SYC L379-485).
- FI-S043 FACT, commit messages, among them `8e884db1`, `a9ccaef2`, `72b4ab01`, `40a37b27`, `1af61249`, `8a7de237`, `c0cf3ee6`, `afefccb6`, `488e7e3f` and `264dd5bf` (TN); `eaa99b64`, `34c2993f`, `c405c308`, `5311fe66` and `f62db55d` (AW); `27945413` (AWU); `58035bfb` and `37336bc5` (DEL); `75d5e997` and `ffdeffea` (CRA); `22a143f6` (MSN); `28469888` (account label).
- FI-S044 FACT, legacy texts: `docs/CONFIG_GUIDE.md` L441-475, L718-722, L748-750; `docs/expected_alarms.md`; `docs/monitoring_prevention_checklist.md`; `docs/v2_design_spec.md` L73, L77, L220-221, L243, L262-264, L513-514, L647-670, L717-739; `docs/SYSTEM_MAP.md` and `PATHS.md` (alert entries); `DEPLOYMENT.md` L24, L70-95, L110-117; the audit notes named in the SR file, section 7. Where two of them differ, the AUDIT weighs them; this file does not.
