# A20 evidence: source file inventory, interfaces, tests and intent-source pointers

**Status:** DRAFT — evidence for the A20 STUDY. ChatGPT's review is recorded in the Topic Completion Register, entry A20.
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A20 opening commit was verified (D-72). The tables of sections 1 to 3 were made by a read-only counting script; "Lines cited" and "Statements" of section 2 come from the citations of the other evidence files.
**Purpose and scope:** The 21 files that the Master System Investigation Index gives to A20, with sizes from tool output (question 1 of the A20 opening direction); the files of other topics whose fragments were read, with owner and reason; the tests as pointers to intent; the files not opened; the legacy texts that can serve as sources of intended behaviour. Nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 24-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with text searches, counting scripts that read the files as text, and read-only `git` commands. Every repository-wide search excluded `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` (D-07); none of them was opened. Nothing was written, run, imported, tested or installed, and nothing outside was contacted.
**Related documents:** the A20 STUDY (`A20_STUDY_2026-12-24.md`); the other A20 evidence files; the Decision Register, D-07, D-12, D-21, D-25 and D-72; the Master System Investigation Index, entry A20 and Appendix A.

## 0. Conventions

- Labels, statement prefixes and short names are those of the framework file (`A20_FRAMEWORK_PHASES_AND_RESULTS_2026-12-24.md`), section 0. A blob is the first 8 characters of the git blob ID, a SHA-256 value its first 16. All lines are at `970aabf3`.

## 1. The 21 files of A20

- FI-S001 FACT: counted by a read-only script on 24-Dec-2026: newline characters, bytes, functions with methods, and classes from the syntax tree of the text. Totals: 21 files, @@L@@ lines, @@B@@ bytes, @@D@@ definitions, @@C@@ classes. "Last change" is the last commit that touched the file, by `git log`. All 21 have the mode 100644.

| Short name | File | Lines | Bytes | defs | classes | Last change | Blob | SHA-256 (16) | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
@@FILES@@

- FI-S002 FACT: these are the files that the index entry A20 names: `scripts/preflight/` with 20 files and `scripts/premarket_healthcheck.py`. All 21 were read in full for this STUDY. The folder holds no other file at the baseline.
- FI-S003 FACT, names that sound alike and are not A20's: `scripts/preflight_scanner_check.py` (A06 by the index and D-36; the owner field in A06's own record is the open entry A06-10; no A20 file names, imports or starts it), `scripts/deploy_preflight.py` (A17), `config/preflight.yaml` (A02), and the start checks of the trading program in `utils/startup_checks.py` (A01), which legacy texts also call "pre-flight". They were not taken into A20 (D-72).

## 2. Files of other topics: the fragments read and why

- FI-S010 FACT: the table lists the @@NI@@ files of other topics that the PF, RC and PD files cite by line. No file changes its owner. "Lines cited" joins ranges with at most seven lines between them. Owners are those of the index and its Appendix A.

| File | Lines | Blob | Owner | Lines cited | Why it matters for A20 | Statements |
|---|---|---|---|---|---|---|
@@IFACE@@

- FI-S011 FACT: further files that A20's programs import or start, without a line cited here: `core/config_loader.py`, `strategies/loader.py` (A02), `core/state_store.py` (A03), `core/cron_registry.py`, `utils/cron_heartbeat.py` (A16), `core/time_authority.py`, `core/market_windows.py` (A01), `alerts/telegram_notifier.py` (A14), `scripts/auto_refresh_token.py` (A04), `scripts/refresh_instruments.py` (A05).
- FI-S012 FACT: files that A20's programs read or write when they are run, none of which is in the repository: the database, the token file, `config/instruments.csv`, the result file, the stored address, the security monitor's state, the folders `logs` and `data_store/cron_marks`, and the alert files. The token file was not opened or looked for (D-07).

## 3. Tests: pointers to intent only (A19)

- FI-S020 FACT: @@NT@@ test files name the package or the predecessor. They were not run. Their words can show an intention; a test proves nothing about a run on the machine, and their quality is A19's. The number of test functions is a count of `def test_`.

| File | Lines | Test functions | What it is about |
|---|---|---|---|
@@TESTS@@

## 4. Not opened, and the limit of the evidence

- FI-S030 FACT: not opened and not searched: `config/accounts.csv`, `.env*` files, `*.local.yaml`, token files, and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` (D-07). ORC, SNT and RPT take the account label from the first of them; BRK reads the token file and one environment value. Types and places are written here, no value.
- FI-S031 FACT: the repository holds no log, no result file, no marker and no alert file of a pre-flight run, except the samples of 21-Jun-2026 in `docs/approvals/preflight/21-Jun-2026/`, which are drafts and one dry run (HISTORICAL).
- FI-U01 UNKNOWN / NOT ESTABLISHED: everything that only the machine could show: runs, durations, results, messages received, packages installed, rights of the account.

## 5. Sources of intended behaviour for the AUDIT (pointers; not evaluated)

- FI-S040 FACT, in A20's own files: the package text (PKG L1-24), the contract (BAS L1-9, L20-35, L87-94), the text of ORC (L1-15, L82-83, L92-98), AFX (L1-14), SNT (L1-12), DLV (L1-15), HOOK (L1-10) and the texts of the check modules. The package text calls its rules "locked with Rama, 21-Jun-2026".
- FI-S041 FACT, commit messages of 21-Jun to 09-Sep-2026, among them `3cb17fe2`, `c3c1242a`, `6e2e0cb8`, `e825a509`, `c05bb1df`, `d1355e8d`, `99196529`, `aff52569`, `a70793be`, `b04c3765` and `e45f6b2e`.
- FI-S042 FACT, legacy texts: `docs/SYSTEM_MAP.md` L1412-1413 and L1561-1580; `PATHS.md` L547-552; `docs/CONFIG_GUIDE.md` L167 and L553-590; `docs/approvals/preflight/21-Jun-2026/` (two README files and samples); the audit notes named in the PD file, section 5; the comments of REG, PFY and CRON.
- FI-S043 FACT: the code speaks of a "spec", of "Fork 1" and "Fork 2" and of a "Diary #1". A search for these words over the repository finds them in the code, in tests and in one audit note on another subject; the text they mean is not in the repository.
