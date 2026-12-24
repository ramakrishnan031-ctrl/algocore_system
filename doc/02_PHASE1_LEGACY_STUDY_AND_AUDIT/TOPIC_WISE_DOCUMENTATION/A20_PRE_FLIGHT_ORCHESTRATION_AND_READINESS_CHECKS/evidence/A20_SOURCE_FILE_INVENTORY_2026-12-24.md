# A20 evidence: source file inventory, interfaces, tests and intent-source pointers

**Status:** APPROVED — evidence for the A20 STUDY, approved by Rama on 2026-12-24 with the A20 topic package (Decision Register, D-73). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-72, D3); passed, with the STUDY's Revision 1, by ChatGPT's step-5 review (24-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A20 opening commit was verified (D-72). The tables of sections 1 to 3 were made by a read-only counting script; "Lines cited" and "Statements" of section 2 come from the citations of the other evidence files. Approved by Rama on 2026-12-24 with the A20 topic package (Decision Register, D-73): status marked APPROVED; content unchanged.
**Purpose and scope:** The 21 files that the Master System Investigation Index gives to A20, with sizes from tool output (question 1 of the A20 opening direction); the files of other topics whose fragments were read, with owner and reason; the tests as pointers to intent; the files not opened; the legacy texts that can serve as sources of intended behaviour. Nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 24-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with text searches, counting scripts that read the files as text, and read-only `git` commands. Every repository-wide search excluded `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` (D-07); none of them was opened. Nothing was written, run, imported, tested or installed, and nothing outside was contacted.
**Related documents:** the A20 STUDY (`A20_STUDY_2026-12-24.md`); the other A20 evidence files; the Decision Register, D-07, D-12, D-21, D-25 and D-72; the Master System Investigation Index, entry A20 and Appendix A.

## 0. Conventions

- Labels, statement prefixes and short names are those of the framework file (`A20_FRAMEWORK_PHASES_AND_RESULTS_2026-12-24.md`), section 0. A blob is the first 8 characters of the git blob ID, a SHA-256 value its first 16. All lines are at `970aabf3`.

## 1. The 21 files of A20

- FI-S001 FACT: counted by a read-only script on 24-Dec-2026: newline characters, bytes, functions with methods, and classes from the syntax tree of the text. Totals: 21 files, 3,648 lines, 143,129 bytes, 168 definitions, 67 classes. "Last change" is the last commit that touched the file, by `git log`. All 21 have the mode 100644.

| Short name | File | Lines | Bytes | defs | classes | Last change | Blob | SHA-256 (16) | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| PKG | `scripts/preflight/__init__.py` | 43 | 1,583 | 0 | 0 | 21-Jun-2026 `3cb17fe2` | `8b88089d` | `84c8d4c48913dd27` | the package text and the exported names | PF |
| AFX | `scripts/preflight/autofix.py` | 153 | 5,678 | 5 | 1 | 21-Jun-2026 `3cb17fe2` | `3401c0b8` | `8a4ebf1694cc6a67` | the automatic repair and its permitted actions | PF |
| BAS | `scripts/preflight/base.py` | 126 | 4,351 | 9 | 6 | 09-Sep-2026 `28469888` | `5c8a97ba` | `bdec2c7fad8cc9b5` | the contract of a check: weights, results, context | PF |
| CKI | `scripts/preflight/checks/__init__.py` | 61 | 2,004 | 3 | 0 | 25-Jul-2026 `a70793be` | `4c16ecde` | `727245616999e5a9` | the check lists of the three phases | PF, RC |
| BRK | `scripts/preflight/checks/broker.py` | 427 | 16,992 | 27 | 10 | 10-Aug-2026 `e45f6b2e` | `2dbb0c62` | `fa3b1101c407bc18` | token, instruments, address, calendar, broker calls | RC |
| CIN | `scripts/preflight/checks/config_integrity.py` | 247 | 9,362 | 10 | 9 | 24-Jun-2026 `c69f1fdb` | `bff5d236` | `ff7e5074098f1f7d` | configuration files, limits, strategies, job list | RC |
| CSN | `scripts/preflight/checks/config_sanity.py` | 133 | 4,855 | 2 | 8 | 25-Jun-2026 `eb373c4c` | `d684fc61` | `03f407a42aafa888` | seven rows from the configuration auditor | RC |
| DBC | `scripts/preflight/checks/database.py` | 157 | 5,755 | 8 | 4 | 21-Jun-2026 `3cb17fe2` | `5ec69c8b` | `25cb6c53a4af59bc` | file, version, journal mode, write lock | RC |
| ENG | `scripts/preflight/checks/engine.py` | 339 | 16,535 | 8 | 5 | 10-Aug-2026 `b04c3765` | `117a81a6` | `a20db9a48c9e9e3f` | health and number pages, capital, clock | RC |
| REC | `scripts/preflight/checks/recovery.py` | 134 | 4,954 | 10 | 4 | 22-Jun-2026 `ab8b12e1` | `b14bdc8e` | `51f9372500931147` | folders, waiting alerts, yesterday's log | RC |
| SEC | `scripts/preflight/checks/security.py` | 135 | 4,857 | 8 | 4 | 21-Jun-2026 `3cb17fe2` | `b6e8122c` | `c2500d8c7e43d9ec` | security monitor, copy lock, recovery module | RC |
| SVC | `scripts/preflight/checks/services.py` | 94 | 3,633 | 6 | 1 | 16-Jul-2026 `27945413` | `f73a2630` | `03d5167d420363f7` | states of services, and their start | RC |
| SIG | `scripts/preflight/checks/signals.py` | 89 | 4,170 | 3 | 3 | 21-Jul-2026 `aff52569` | `1a0d5d57` | `7a423c1a8971b458` | signal receiver, signals, queue | RC |
| STA | `scripts/preflight/checks/state.py` | 161 | 5,858 | 8 | 5 | 21-Jun-2026 `3cb17fe2` | `a46d28d9` | `1a67d33a8430c3e2` | kill switch, positions, orders, leftovers | RC |
| VMH | `scripts/preflight/checks/vm_health.py` | 147 | 5,947 | 9 | 4 | 21-Jun-2026 `3cb17fe2` | `6f0098c6` | `4d8da880a76d6788` | memory, disks, clock | RC |
| DLV | `scripts/preflight/deliver.py` | 99 | 3,810 | 3 | 0 | 21-Jun-2026 `c05bb1df` | `a34d1879` | `89c2414026b0198a` | e-mail file and Telegram | PF |
| ORC | `scripts/preflight/orchestrator.py` | 241 | 9,597 | 8 | 0 | 09-Sep-2026 `28469888` | `55b937f8` | `236ffd83c1db0afd` | the entry point: arguments, phases, order of a run | PF |
| RPT | `scripts/preflight/report.py` | 421 | 18,641 | 27 | 2 | 09-Sep-2026 `28469888` | `e1b2b1f9` | `e0d84f59842980d9` | combination of results and the four texts | PF |
| SNT | `scripts/preflight/sentinel.py` | 93 | 3,192 | 2 | 1 | 09-Sep-2026 `28469888` | `87c7078e` | `04c871b0a6973a83` | the result file: fields, reading, writing | PF |
| HOOK | `scripts/preflight/startup_hook.py` | 96 | 3,612 | 5 | 0 | 21-Jun-2026 `d1355e8d` | `cea1fc3e` | `5e9bc3ae2d83be2d` | missed phases at a start of the trading program | PF |
| PMH | `scripts/premarket_healthcheck.py` | 252 | 7,743 | 7 | 0 | 21-Jun-2026 `d1355e8d` | `c81fc21e` | `1fc7a56d3d3a66f6` | the deprecated predecessor | PD |

- FI-S002 FACT: these are the files that the index entry A20 names: `scripts/preflight/` with 20 files and `scripts/premarket_healthcheck.py`. All 21 were read in full for this STUDY. The folder holds no other file at the baseline.
- FI-S003 FACT, names that sound alike and are not A20's: `scripts/preflight_scanner_check.py` (A06 by the index and D-36; the owner field in A06's own record is the open entry A06-10; no A20 file names, imports or starts it), `scripts/deploy_preflight.py` (A17), `config/preflight.yaml` (A02), and the start checks of the trading program in `utils/startup_checks.py` (A01), which legacy texts also call "pre-flight". They were not taken into A20 (D-72).

## 2. Files of other topics: the fragments read and why

- FI-S010 FACT: the table lists the 21 files of other topics that the PF, RC and PD files cite by line. No file changes its owner. "Lines cited" joins ranges with at most seven lines between them. Owners are those of the index and its Appendix A.

| File | Lines | Blob | Owner | Lines cited | Why it matters for A20 | Statements |
|---|---|---|---|---|---|---|
| `alerts/critical.py` (CRT) | 199 | `8436d1f2` | A14 | L52-128 | writes the alert file | PF-S042 |
| `broker/auth_recovery.py` (ARV) | 98 | `d610cee1` | A04 | L67-79 | the public address; tested as a module | PF-S015; RC-S012 |
| `config/cron_registry.yaml` (REG) | 767 | `42ff6381` | A16 | L169-182, L198-212, L230-277, L306-319, L767 | the three declared jobs; the message ban | PD-S001, S005; PF-S043; RC-S015 |
| `config/preflight.yaml` (PFY) | 38 | `b56ea0d4` | A02 | L36-38 | the floor for the cash | PD-S015 |
| `config/security.yaml` (SCY) | 155 | `db5a2867` | A02 | L150-151 | copy lock and its hours | RC-S029 |
| `config/system_config.yaml` (SYC) | 753 | `bf742ae5` | A02 | L271-272, L335 | the two limits; the receiver's port | RC-S018, S040 |
| `core/account_registry.py` (ACR) | 360 | `d2bdc836` | A01 | L273-299 | the account label | PF-S001 |
| `core/config_auditor.py` (CAU) | 858 | `054d5829` | A02 | L379 | the seven groups of rows 33 to 39 | RC-S020 |
| `core/logger.py` (LOG) | 472 | `8b79114a` | A15 | L266-274 | the log records of A20 | PF-S045 |
| `core/schema.sql` (SCH) | 1,654 | `b46d7489` | A03 | L1144-1194 | the three tables without a writer | PD-S016 |
| `core/state_store.py` | 3,355 | `11866117` | A03 | L172-186, L420-427 | how the predecessor's database test ends on an older database | PD-S021 |
| `deploy/cron/trading-system.cron` (CRON) | 151 | `f8399b40` | A16 | L43-73 | the three declared lines | PD-S001, S002, S005; PF-S046; RC-S003, S015, S047 |
| `main.py` (MAIN) | 4,293 | `445fb0d8` | A01 | L2178, L4066-4091 | calls HOOK; starts the health server | PF-S012, S045, S047; RC-S031, S038 |
| `ops_dashboard/backend/readers/db_reader.py` (DBR) | 4,205 | `f59e4f58` | A15 | L1221-1280, L1432-1440, L3413-3426, L3444 | reads the three tables | PD-S017 |
| `ops_dashboard/backend/services/system_health.py` (SYH) | 1,124 | `b15f5dff` | A15 | L451-475 | readiness from the tables | PD-S017 |
| `scripts/cron_officer.py` (OFF) | 952 | `40532012` | A16 | L68-97, L418-434, L488-501, L726-733, L786-807, L925 | reads the result file and the markers; sends A20's Telegram text | PD-S006, S011, S012, S013; PF-S035, S036, S043; RC-S028 |
| `scripts/cron_report_render.py` (CRR) | 634 | `2a7d7f15` | A16 | L555-583 | the banner; two text helpers that RPT uses | PD-S011 |
| `scripts/healthcheck_server.py` (HCS) | 326 | `c094b5eb` | A15 | L69-261 | the two pages that Phases B and C ask | RC-S031, S032, S038 |
| `signals/signal_processor.py` (SPR) | 2,703 | `7fab0a02` | A06 | L683-738 | what it gives to the number page | RC-S038 |
| `signals/webhook_receiver.py` | 1,207 | `0f15a0ab` | A06 | L394-404 | the receiver's own queue numbers | RC-S038 |
| `utils/holiday_guard.py` (HG) | 131 | `68867925` | A01 | L44-49, L85-95 | the calendar | PF-S005, S018 |

- FI-S011 FACT: further files that A20's programs import or start, without a line cited here: `core/config_loader.py`, `strategies/loader.py` (A02), `core/cron_registry.py`, `utils/cron_heartbeat.py` (A16), `core/time_authority.py`, `core/market_windows.py` (A01), `alerts/telegram_notifier.py` (A14), `scripts/auto_refresh_token.py` (A04), `scripts/refresh_instruments.py` (A05).
- FI-S012 FACT: files that A20's programs read or write when they are run, none of which is in the repository: the database, the token file, `config/instruments.csv`, the result file, the stored address, the security monitor's state, the folders `logs` and `data_store/cron_marks`, and the alert files. The token file was not opened or looked for (D-07).

## 3. Tests: pointers to intent only (A19)

- FI-S020 FACT: 16 test files name the package or the predecessor. They were not run. Their words can show an intention; a test proves nothing about a run on the machine, and their quality is A19's. The number of test functions is a count of `def test_`.

| File | Lines | Test functions | What it is about |
|---|---|---|---|
| `tests/unit/test_preflight.py` | 441 | 36 | BAS, ORC, AFX, SNT, RPT, first checks |
| `tests/unit/test_preflight_parity.py` | 116 | 9 | the five taken-over checks against PMH |
| `tests/unit/test_preflight_groups.py` | 122 | 11 | services, database, configuration |
| `tests/unit/test_preflight_broker.py` | 234 | 19 | BRK |
| `tests/unit/test_preflight_config_rest.py` | 51 | 7 | rest of CIN |
| `tests/unit/test_preflight_state_security.py` | 143 | 11 | STA, SEC |
| `tests/unit/test_preflight_engine.py` | 298 | 17 | ENG |
| `tests/unit/test_preflight_signals.py` | 78 | 5 | SIG and the watch |
| `tests/unit/test_preflight_render.py` | 126 | 14 | RPT's texts |
| `tests/unit/test_preflight_deliver.py` | 72 | 6 | DLV |
| `tests/unit/test_preflight_startup_hook.py` | 63 | 6 | HOOK |
| `tests/unit/test_config_auditor.py` | 629 | 57 | CSN among others |
| `tests/unit/test_diary4_tier_multiplier.py` | 259 | 19 | row 32 among others |
| `tests/unit/test_generate_crontab.py` | 158 | 5 | the declared line of Phase A |
| `tests/unit/test_cron_officer_revision.py` | 347 | 25 | the way the markers are read |
| `tests/unit/test_sentinel_retention_scope.py` | 79 | 3 | names the package in a text |

## 4. Not opened, and the limit of the evidence

- FI-S030 FACT: not opened and not searched: `config/accounts.csv`, `.env*` files, `*.local.yaml`, token files, and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` (D-07). ORC, SNT and RPT take the account label from the first of them; BRK reads the token file and one environment value. Types and places are written here, no value.
- FI-S031 FACT: the repository holds no log, no result file, no marker and no alert file of a pre-flight run, except the samples of 21-Jun-2026 in `docs/approvals/preflight/21-Jun-2026/`, which are drafts and one dry run (HISTORICAL).
- FI-U01 UNKNOWN / NOT ESTABLISHED: everything that only the machine could show: runs, durations, results, messages received, packages installed, rights of the account.

## 5. Sources of intended behaviour for the AUDIT (pointers; not evaluated)

- FI-S040 FACT, in A20's own files: the package text (PKG L1-24), the contract (BAS L1-9, L20-35, L87-94), the text of ORC (L1-15, L82-83, L92-98), AFX (L1-14), SNT (L1-12), DLV (L1-15), HOOK (L1-10) and the texts of the check modules. The package text calls its rules "locked with Rama, 21-Jun-2026".
- FI-S041 FACT, commit messages of 21-Jun to 09-Sep-2026, among them `3cb17fe2`, `c3c1242a`, `6e2e0cb8`, `e825a509`, `c05bb1df`, `d1355e8d`, `99196529`, `aff52569`, `a70793be`, `b04c3765` and `e45f6b2e`.
- FI-S042 FACT, legacy texts: `docs/SYSTEM_MAP.md` L1412-1413 and L1561-1580; `PATHS.md` L547-552; `docs/CONFIG_GUIDE.md` L167 and L553-590; `docs/approvals/preflight/21-Jun-2026/` (two README files and samples); the audit notes named in the PD file, section 5; the comments of REG, PFY and CRON.
- FI-S043 FACT: the code speaks of a "spec", of "Fork 1" and "Fork 2" and of a "Diary #1". A search for these words over the repository finds them in the code, in tests and in one audit note on another subject; the text they mean is not in the repository.
