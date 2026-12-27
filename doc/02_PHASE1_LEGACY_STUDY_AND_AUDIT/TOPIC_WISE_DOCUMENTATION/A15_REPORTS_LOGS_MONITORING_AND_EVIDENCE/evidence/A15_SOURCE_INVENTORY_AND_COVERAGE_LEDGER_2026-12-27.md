# A15 evidence: source inventory and coverage ledger of all 230 files, files of other topics, and pointers to intent

**Status:** APPROVED — evidence for the A15 STUDY, approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4); passed, with the STUDY, by ChatGPT's step-5 review (27-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A15 opening commit was verified (D-76). The tables were made by read-only counting scripts; "Lines cited" and "Where" of section 4 come from the citations of the other evidence files. Approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78): status marked APPROVED; content unchanged.
**Purpose and scope:** Question 25 of the A15 opening direction: a file-by-file ledger of the 230 files that the Master System Investigation Index gives to A15, with size, last change, category of reading and place in the evidence; the reason and the limits of each category; the reconciliation with the index; the files of other topics whose fragments were read; what was not opened; what was read a second time; and the legacy texts that can serve as sources of intended behaviour. Nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text only, from the local read-only clone and from a plain copy of it without the excluded files; for "last change", the history of the same repository up to the baseline, without file contents. No file of the legacy system was run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); the other A15 evidence files; the Decision Register, D-07, D-12, D-21 and D-76; the Master System Investigation Index, entry A15 and Appendix A.

## 0. Conventions

- Labels, statement prefixes, placeholders and the rules of the tools underneath are those of `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), sections 0 and 8. All lines are at `970aabf3`.
- "Lines" counts newline characters (a last line without one counts too; pictures have none); "Defs" counts functions, methods included, and classes from the syntax tree of the text (`12 + 1` = 12 functions and 1 class); "Last change" is the last commit that touched the file, with its date in India time; "Blob" is the first 8 characters of git's own content hash.
- "Evidence" names the evidence file and its section, or a statement. DB1 is the dashboard file "frame and readers", DB2 "routes and services"; DP1 is the file of the pages, DP2 the file "documents, tests and other files".

## 1. Totals, categories and reconciliation

- FI-S001 FACT, counted by script on 27-Dec-2026: 230 files, 82,867 lines, 4,641,381 bytes. The 133 Python files hold 2,726 functions and 76 classes. No file is marked as executable (all have the mode 100644). The plain copy that was read has the same content as the baseline for all 230 (blob compared).
- FI-S002 FACT, the index: the path rule of its entry A15 (three folders, six single files, 17 scripts of Appendix A), applied by script to the 1,438 files of the baseline, gives exactly these 230 files. The numbers equal those of D-76, D3.

| Category | Files | Lines | What stands in it | Reason | Limits |
|---|---|---|---|---|---|
| FULL READ | 89 | 35,295 | five core files and the watchman's unit (6 files, 1,710 lines), 17 scripts (6,388), `reports/` (5, 5,144), `ops/` (14, 1,335), the dashboard's backend (46, 20,692), its unit file (1, 26) | the programs and declarations of A15 (D-76, D2) | every line was read in full once; a second reading covers the parts in section 5 |
| PAGE/FUNCTIONAL READ | 34 | 17,487 | 33 page templates (17,276) and `components.js` (211) | what a page shows, from where, how it refreshes, and what a person can do (D-76, D3) | text, expressions, comments and scripts were read; style attributes, class lists, drawing coordinates and embedded pictures were passed over; no statement on how a page looks |
| HISTORICAL/INTENT READ | 23 | 3,096 | 19 documents of the dashboard (2,803) and 4 dated reports (293) | what was said and wanted at their time | read in full; they do not govern this project and do not override the code; no figure in them was taken as a fact about the machine |
| TEST-INTENT READ | 49 | 20,153 | 49 files in `ops_dashboard/tests/` | the behaviour that the tests ask for and the parts they cover | read for that purpose, not run; whether a test is right or good is A19's; a test is no proof of a run |
| INVENTORY ONLY | 33 | 6,830 | the stylesheet (6,813 lines), two pictures, `.gitignore` (16), 29 folder markers (one of them with 1 line) | no program and no text about behaviour | name, type and size; the rules of the stylesheet that hide or cut something were counted (DP-S146); the pictures were not opened |
| THIRD-PARTY INVENTORY ONLY | 2 | 6 | `htmx.min.js` (1 line) and `alpine.min.js` (5 lines) | bought-in libraries, not studied (D-76, D3) | name, size and version text; where they came from is UNKNOWN / NOT ESTABLISHED (DP-S150) |
| **Total** | **230** | **82,867** | | | |

- FI-S003 FACT, no program was left out: every file of A15 that a computer executes or reads as a declaration (Python, the project's own script, page templates, unit files, settings) is in one of the first two categories. The 49 test files are in the fourth, and the two bought-in libraries, which a browser executes, in the sixth. The search for a first-party program outside the list of D-76 found none.
- FI-S004 Limits that hold for every category: (a) the reader replaced e-mail addresses, machine addresses, user names in paths, account numbers, chat numbers, long numbers and long strings without spaces by marks, so such values were not seen; (b) no page was shown, no query was run and no workbook was made; (c) a file proves what it says and not that it ran.

## 2. The ledger: programs, declarations and pages

### 2.1 `core/` and `deploy/systemd/`: 6 files, 1,710 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `daily_stats.py` | DST | 74 | 3,446 | 2 + 0 | 13-Jul-2026 `6bca4939` | `36fdf6b0` | FULL READ | one function: four daily values of a symbol | CL 4 |
| 2 | `effect_telemetry.py` | ETL | 320 | 12,924 | 11 + 2 | 01-Aug-2026 `132e571e` | `2e982794` | FULL READ | counts how often parts of the program acted | CL 3 |
| 3 | `evidence_artefact_manifest.txt` | MAN | 110 | 2,650 |  | 10-Sep-2026 `d2aa35d2` | `9dd72057` | FULL READ | list of 110 file paths | CL 5 |
| 4 | `evidence_contract.py` | EVC | 700 | 35,426 | 24 + 2 | 11-Sep-2026 `056905b8` | `29fb84bc` | FULL READ | records what a decision was based on (forward evidence) | CL 2 |
| 5 | `logger.py` | LOG | 472 | 21,078 | 18 + 8 | 17-Jul-2026 `6f694192` | `8b79114a` | FULL READ | sets up the program's daily log files | CL 1 |
| 6 | `trading-watchman.service` | WMU | 34 | 974 |  | 04-Jun-2026 `681955dc` | `ba988eec` | FULL READ | unit that starts the watchman | CL 6 |

### 2.2 `reports/`, programs: 5 files, 5,144 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | `__init__.py` |  | 0 | 0 | 0 + 0 | 17-Apr-2026 `bcf03b51` | `e69de29b` | FULL READ | empty package marker | DP-S149 |
| 8 | `daily_report.py` | DRP | 1,946 | 84,776 | 29 + 1 | 25-Jul-2026 `4a0c0b2f` | `ad40268a` | FULL READ | workbook of the trading day (retired); three of its sheets are still used | RP 3 |
| 9 | `daily_trade_review.py` | DTR | 2,924 | 151,981 | 63 + 0 | 29-Aug-2026 `bee97558` | `c448b797` | FULL READ | workbook of the trading day (current) | RP 2 |
| 10 | `signal_status.py` | SST | 156 | 7,742 | 7 + 0 | 23-Jul-2026 `a6bdb84b` | `98a1631f` | FULL READ | words and rules for the state of a signal | RP 4 |
| 11 | `style_constants.py` | STY | 118 | 7,553 | 0 + 0 | 18-May-2026 `9248b820` | `ea37a824` | FULL READ | colours and forms of the workbooks | RP 4 |

### 2.3 `scripts/`: 17 files, 6,388 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | `agy_runner.py` | AGY | 245 | 7,854 | 13 + 0 | 11-Jun-2026 `f0181311` | `db5673ae` | FULL READ | common call of the model's command-line tool | SP 2.1 |
| 13 | `capture_metrics_baseline.py` | CMB | 359 | 12,277 | 15 + 0 | 17-Jul-2026 `09ea7254` | `e926cc4a` | FULL READ | stores figures of the machine and of its own process | SP 4.1 |
| 14 | `check_vm_state.py` | CVS | 202 | 8,276 | 0 + 0 | 03-Aug-2026 `38f8ab9c` | `b9f362ae` | FULL READ | state check by hand | SP 3.4 |
| 15 | `disk_monitor.py` | DSK | 212 | 6,418 | 5 + 0 | 10-Jun-2026 `72b4ab01` | `054168b0` | FULL READ | measures the disk, warns, removes old logs | SP 4.2 |
| 16 | `gemini_data_integrity_check.py` | GDI | 393 | 13,008 | 11 + 0 | 09-Sep-2026 `b6df768c` | `c3954120` | FULL READ | compares stored candles with the broker's | SP 2.6 |
| 17 | `gemini_log_review.py` | GLR | 341 | 12,467 | 11 + 0 | 09-Sep-2026 `28469888` | `6332cfac` | FULL READ | review of the log after the close | SP 2.3 |
| 18 | `gemini_premarket_brief.py` | GPB | 309 | 10,080 | 12 + 0 | 17-Jul-2026 `09ea7254` | `f1d617c9` | FULL READ | brief before the market opens | SP 2.4 |
| 19 | `gemini_trade_coach.py` | GTC | 307 | 10,322 | 11 + 0 | 17-Jul-2026 `09ea7254` | `6d42f71d` | FULL READ | comments on the trades of the day | SP 2.5 |
| 20 | `gemini_watchman.py` | WMN | 388 | 13,764 | 12 + 0 | 13-Jun-2026 `c303e042` | `4e905435` | FULL READ | watches the log during the market and raises alerts | SP 2.2 |
| 21 | `gemini_weekly_patterns.py` | GWP | 209 | 6,246 | 8 + 0 | 11-Jun-2026 `f0181311` | `8f1f5b03` | FULL READ | weekly review file | SP 2.7 |
| 22 | `generate_screened_stocks_csv.py` | SCV | 357 | 13,497 | 7 + 0 | 15-Jul-2026 `795a417e` | `3e6b5896` | FULL READ | list of the symbols screened today | SP 5.1 |
| 23 | `healthcheck_server.py` | HCS | 326 | 14,364 | 8 + 0 | 25-Jul-2026 `a70793be` | `c094b5eb` | FULL READ | health address inside the trading program | SP 3.1 |
| 24 | `liveness_probe.py` | LVP | 313 | 15,115 | 8 + 0 | 09-Sep-2026 `28469888` | `35be05bf` | FULL READ | asks the service manager whether the trading unit is active | SP 3.2 |
| 25 | `monitoring_canary.py` | CAN | 354 | 17,226 | 15 + 0 | 09-Sep-2026 `28469888` | `b2c1c768` | FULL READ | daily self-test of the ways of an alert | SP 3.3 |
| 26 | `reconstruct_excursions.py` | RXC | 538 | 24,912 | 16 + 0 | 09-Sep-2026 `b6df768c` | `056a1577` | FULL READ | best and worst price during a trade | SP 5.3 |
| 27 | `system_manager.py` | SYM | 1,355 | 65,628 | 43 + 1 | 09-Sep-2026 `b6df768c` | `04e776e6` | FULL READ | cross-check of the whole day at 18:45 | SP 6 |
| 28 | `trade_journal.py` | TRJ | 180 | 6,461 | 4 + 0 | 18-Jun-2026 `75d5e997` | `59309f9a` | FULL READ | journal of the day's trades | SP 5.2 |

### 2.4 `ops/` and `ops/control_tower/`: 14 files, 1,335 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 29 | `__init__.py` | OPS | 7 | 354 | 0 + 0 | 16-Jul-2026 `bc5a2a99` | `b1b6d7c9` | FULL READ | package marker with text | DP-S149 |
| 30 | `__init__.py` | TWI | 8 | 438 | 0 + 0 | 29-Jun-2026 `57d85788` | `4a05b72b` | FULL READ | package marker with text | DP-S149 |
| 31 | `aggregator.py` | TWA | 323 | 16,278 | 8 + 0 | 23-Aug-2026 `b0cfe712` | `ab479cea` | FULL READ | reads the sources and makes the findings | CT 3, 4 |
| 32 | `cli.py` | TWC | 64 | 2,211 | 2 + 0 | 29-Jun-2026 `3413f277` | `8f490d97` | FULL READ | an operator's mark on a finding | CT 6 |
| 33 | `db.py` | TWD | 146 | 6,013 | 10 + 0 | 29-Jun-2026 `3413f277` | `c4dc9f5e` | FULL READ | the tower's own reads and writes | CT 2 |
| 34 | `disk.py` | TWK | 57 | 2,526 | 2 + 0 | 29-Jun-2026 `274d4a1c` | `e0f5513c` | FULL READ | disk levels | CT 3.2 |
| 35 | `freshness.py` | TWF | 119 | 5,241 | 5 + 0 | 29-Jun-2026 `274d4a1c` | `04b3cd96` | FULL READ | six stages of the day | CT 3.1 |
| 36 | `health.py` | TWH | 41 | 1,776 | 2 + 0 | 29-Jun-2026 `3413f277` | `2d4a625e` | FULL READ | score and band | CT 4 |
| 37 | `model.py` | TWM | 28 | 1,147 | 0 + 2 | 29-Jun-2026 `274d4a1c` | `23a2882a` | FULL READ | form of a finding | CT 4 |
| 38 | `reporter.py` | TWR | 165 | 7,191 | 10 + 0 | 09-Sep-2026 `28469888` | `18ab774e` | FULL READ | report, message and exit code | CT 6 |
| 39 | `runner.py` | TWN | 137 | 6,513 | 3 + 0 | 29-Jun-2026 `19de58a9` | `4fac8c1f` | FULL READ | start and order of a run | CT 2 |
| 40 | `severity.py` | TWV | 59 | 2,999 | 3 + 0 | 23-Aug-2026 `b0cfe712` | `c1771dfb` | FULL READ | words and weights of the findings | CT 4 |
| 41 | `size_logger.py` | TWZ | 130 | 5,075 | 5 + 0 | 29-Jun-2026 `57d85788` | `4f225b4e` | FULL READ | sizes of files and tables | CT 3.2 |
| 42 | `status.py` | TWT | 51 | 2,186 | 2 + 0 | 29-Jun-2026 `3413f277` | `93758684` | FULL READ | overall state | CT 4 |

### 2.5 `ops_dashboard/backend/` (with `config/`) and `ops_dashboard/deployment/`: 6 files, 857 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 43 | `__init__.py` |  | 5 | 241 | 0 + 0 | 03-Jul-2026 `2f0d4b5b` | `0c488b1a` | FULL READ | package marker with text | DP-S149 |
| 44 | `app.py` | DAP | 332 | 14,580 | 13 + 0 | 13-Aug-2026 `13316883` | `28cab1c2` | FULL READ | builds the application; page addresses | DB1 1 |
| 45 | `auth.py` | DAU | 371 | 17,018 | 21 + 1 | 17-Jul-2026 `c8d3621a` | `4d6fd01c` | FULL READ | login (names and places only) | DB1 1 |
| 46 | `gui_config.yaml` | DGC | 109 | 5,072 |  | 13-Aug-2026 `13316883` | `e33333dd` | FULL READ | settings of the dashboard | DB1 1.1 |
| 47 | `requirements.txt` |  | 14 | 661 |  | 14-Aug-2026 `6fa8a1c8` | `2daa3958` | FULL READ | the dashboard's own packages with versions | DB1 1 |
| 48 | `gui-dashboard.service` | DGS | 26 | 1,088 |  | 03-Jul-2026 `853cad21` | `9be57117` | FULL READ | unit that starts the dashboard | DB1 1 |

### 2.6 `ops_dashboard/backend/readers/`: 7 files, 5,319 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 49 | `__init__.py` |  | 5 | 243 | 0 + 0 | 03-Jul-2026 `2f0d4b5b` | `bd9ad41b` | FULL READ | package marker with text | DP-S149 |
| 50 | `config_reader.py` | DCR | 336 | 14,273 | 12 + 0 | 18-Aug-2026 `8a269d8d` | `624bc800` | FULL READ | reads the trading program's settings | DB1 3.1 |
| 51 | `control_client.py` | DCC | 93 | 3,928 | 6 + 0 | 17-Aug-2026 `d031ed6b` | `f89fa1b3` | FULL READ | sends control actions to the trading program | DB1 2 |
| 52 | `db_reader.py` | DBR | 4,205 | 201,593 | 168 + 0 | 18-Aug-2026 `8a269d8d` | `f59e4f58` | FULL READ | all reads of the two databases | DB1 4 |
| 53 | `host_reader.py` | DHR | 369 | 16,617 | 13 + 0 | 18-Aug-2026 `892ead1a` | `8cd463f1` | FULL READ | reads the machine, units and files | DB1 3.2 |
| 54 | `log_reader.py` | DLR | 232 | 9,620 | 8 + 0 | 15-Aug-2026 `59faabb7` | `348dc119` | FULL READ | reads the log files | DB1 3.3 |
| 55 | `metrics_client.py` | DMC | 79 | 3,379 | 3 + 0 | 15-Aug-2026 `accc300b` | `a2fba2e8` | FULL READ | asks the health address | DB1 2 |

### 2.7 `ops_dashboard/backend/api/`: 11 files, 2,304 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 56 | `__init__.py` |  | 1 | 80 | 0 + 0 | 03-Jul-2026 `2f0d4b5b` | `816742f8` | FULL READ | package marker, one line | DP-S149 |
| 57 | `analytics.py` | AAN | 240 | 10,761 | 11 + 0 | 18-Aug-2026 `8a269d8d` | `d8e9d100` | FULL READ | addresses of the older evaluations and reports | DB2 2.3 |
| 58 | `analytics2.py` | AA2 | 690 | 32,447 | 55 + 0 | 30-Aug-2026 `46779a82` | `8ab626ef` | FULL READ | addresses of the newer screens | DB2 2.6 |
| 59 | `capacity.py` | ACA | 16 | 489 | 1 + 0 | 03-Jul-2026 `2f0d4b5b` | `42d491ac` | FULL READ | address of the limits | DB2 2.1 |
| 60 | `dashboard.py` | ADB | 53 | 2,467 | 1 + 0 | 18-Aug-2026 `892ead1a` | `786c4518` | FULL READ | address of the first page | DB2 2.1 |
| 61 | `operations.py` | AOP | 136 | 5,989 | 6 + 0 | 17-Aug-2026 `06b5c0df` | `f0161f72` | FULL READ | addresses of controls and activity | DB2 2.2 |
| 62 | `pipeline.py` | APL | 16 | 457 | 1 + 0 | 03-Jul-2026 `2f0d4b5b` | `0a3a7d13` | FULL READ | address of the 13 stages | DB2 2.1 |
| 63 | `risk_capital.py` | ARC | 341 | 16,211 | 8 + 0 | 24-Aug-2026 `c479b403` | `7c45d444` | FULL READ | addresses of capital, risk and result | DB2 2.4 |
| 64 | `strategies.py` | AST | 57 | 2,309 | 4 + 0 | 19-Aug-2026 `80f8d5bc` | `8fac3966` | FULL READ | addresses of the strategies | DB2 2.1 |
| 65 | `system.py` | ASY | 141 | 5,223 | 6 + 0 | 03-Jul-2026 `fc992f33` | `893c1ac7` | FULL READ | addresses of machine, logs and alerts | DB2 2.2 |
| 66 | `trading.py` | ATR | 613 | 26,801 | 18 + 0 | 13-Aug-2026 `154abf2c` | `f39618ae` | FULL READ | addresses of signals, orders, positions, trades | DB2 2.5 |

### 2.8 `ops_dashboard/backend/services/`: 23 files, 12,238 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 67 | `__init__.py` |  | 5 | 236 | 0 + 0 | 03-Jul-2026 `2f0d4b5b` | `82109555` | FULL READ | package marker with text | DP-S149 |
| 68 | `analytics_period.py` | VAP | 665 | 34,860 | 27 + 0 | 15-Aug-2026 `b6dfdf13` | `594236fa` | FULL READ | periods and results (screen 09) | DB2 3, 7.1 |
| 69 | `audit.py` | VAU | 732 | 35,091 | 25 + 0 | 15-Aug-2026 `49647525` | `f772aa60` | FULL READ | audit (screen 13) | DB2 5.1 |
| 70 | `capacity.py` | VCA | 327 | 17,755 | 7 + 0 | 25-Jul-2026 `523050ff` | `44b8c9f1` | FULL READ | limits and their use | DB2 6 |
| 71 | `config_view.py` | VCV | 973 | 50,600 | 28 + 0 | 02-Sep-2026 `b776cc87` | `0d4929a1` | FULL READ | settings (screen 16) | DB2 7.2 |
| 72 | `controls.py` | VCO | 403 | 19,482 | 10 + 0 | 01-Sep-2026 `c8e12386` | `fe4885a0` | FULL READ | controls (screen 17) | DB2 4 |
| 73 | `execution_analytics.py` | VEA | 929 | 48,142 | 27 + 0 | 30-Aug-2026 `46779a82` | `5dffbcc2` | FULL READ | execution (screen 11) | DB2 7.3 |
| 74 | `freshness.py` | VFR | 187 | 6,579 | 17 + 0 | 05-Jul-2026 `91cc207f` | `3fbdd050` | FULL READ | clock, phases of the day, age of data | DB2 3 |
| 75 | `holdings.py` | VHO | 770 | 37,774 | 27 + 0 | 16-Aug-2026 `efe13180` | `143090c1` | FULL READ | holdings (screen 22) | DB2 8.2 |
| 76 | `live_activity.py` | VLA | 1,228 | 57,432 | 40 + 0 | 18-Aug-2026 `d805bb3e` | `ceeb30c7` | FULL READ | live activity (screens 18 and 02) | DB2 8.1 |
| 77 | `operations.py` | VOP | 145 | 8,676 | 4 + 0 | 05-Jul-2026 `91cc207f` | `fc3c56df` | FULL READ | older summary of controls | DB2 4 |
| 78 | `pipeline_state.py` | VPS | 154 | 7,504 | 2 + 0 | 18-Aug-2026 `892ead1a` | `c06f0431` | FULL READ | state of the 13 stages | DB2 3, 6 |
| 79 | `scanner_attribution.py` | VSN | 748 | 37,345 | 26 + 0 | 01-Sep-2026 `921969cd` | `8503d3c1` | FULL READ | scanners (screen 21) | DB2 8.3 |
| 80 | `slippage_analytics.py` | VSA | 638 | 32,034 | 18 + 0 | 15-Aug-2026 `07ffa8f6` | `6589bef4` | FULL READ | slippage (screen 10) | DB2 7.4 |
| 81 | `strategy_health.py` | VHE | 610 | 29,054 | 23 + 0 | 16-Aug-2026 `e10dd167` | `8a7264e5` | FULL READ | strategy health (screen 20) | DB2 8.3 |
| 82 | `strategy_meta.py` | VSM | 89 | 4,783 | 3 + 0 | 16-Aug-2026 `41779217` | `8d732431` | FULL READ | names and groups of the strategies | DB2 6 |
| 83 | `strategy_ranking.py` | VSR | 435 | 20,694 | 18 + 0 | 16-Aug-2026 `41779217` | `61f44251` | FULL READ | ranking (screen 19) | DB2 6 |
| 84 | `strategy_score.py` | VSC | 108 | 4,785 | 3 + 0 | 03-Jul-2026 `fc992f33` | `79c55db1` | FULL READ | badge of a strategy | DB2 6 |
| 85 | `strategy_tower.py` | VST | 482 | 23,047 | 10 + 0 | 19-Aug-2026 `80f8d5bc` | `6effe873` | FULL READ | strategies (screen 03) | DB2 6 |
| 86 | `summary_bar.py` | VSB | 62 | 3,046 | 1 + 0 | 25-Jul-2026 `a70793be` | `44602a27` | FULL READ | the bar on every page | DB2 3 |
| 87 | `system_health.py` | VSH | 1,124 | 60,364 | 31 + 0 | 30-Aug-2026 `bb1e0a9b` | `b15f5dff` | FULL READ | system health (screen 12) | DB2 5.2 |
| 88 | `system_logs.py` | VSL | 632 | 28,559 | 25 + 0 | 15-Aug-2026 `b942d717` | `77300633` | FULL READ | system logs (screen 15) | DB2 5.3 |
| 89 | `trade_logs.py` | VTL | 792 | 36,152 | 27 + 0 | 15-Aug-2026 `350db930` | `5a9b1954` | FULL READ | trade logs (screen 14) | DB2 5.4 |

### 2.9 `ops_dashboard/frontend/templates/` and the project's own script in `static/`: 34 files, 17,487 lines

| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 90 | `components.js` |  | 211 | 8,449 |  | 28-Aug-2026 `efeb0b76` | `89c1af81` | PAGE/FUNCTIONAL READ | tables: sorting, pages, columns | DP1 2 |
| 91 | `alerts.html` |  | 40 | 2,154 |  | 03-Jul-2026 `5f3a8553` | `7ca75c06` | PAGE/FUNCTIONAL READ | older page | DP1 8 |
| 92 | `audit.html` |  | 771 | 37,837 |  | 30-Aug-2026 `3fa2e782` | `6e177000` | PAGE/FUNCTIONAL READ | screen 13 | DP1 7.1 |
| 93 | `base.html` |  | 235 | 25,131 |  | 10-Jul-2026 `85058e5b` | `07b7cb5d` | PAGE/FUNCTIONAL READ | shared frame of all pages | DP1 2 |
| 94 | `capacity.html` |  | 72 | 3,099 |  | 03-Jul-2026 `5f3a8553` | `544e71c0` | PAGE/FUNCTIONAL READ | older page | DP1 8 |
| 95 | `capital.html` |  | 40 | 3,034 |  | 03-Jul-2026 `fc992f33` | `b3a8ac80` | PAGE/FUNCTIONAL READ | older page | DP1 8 |
| 96 | `capital_risk.html` |  | 1,004 | 57,342 |  | 24-Aug-2026 `c479b403` | `ac7a4796` | PAGE/FUNCTIONAL READ | screen 08 | DP1 6.3 |
| 97 | `components.html` |  | 223 | 10,871 |  | 05-Jul-2026 `91cc207f` | `e3866610` | PAGE/FUNCTIONAL READ | shared parts for pages | DP1 2 |
| 98 | `config.html` |  | 678 | 34,795 |  | 02-Sep-2026 `63a39465` | `34d16190` | PAGE/FUNCTIONAL READ | screen 16 | DP1 6.4 |
| 99 | `controls.html` |  | 676 | 33,718 |  | 02-Sep-2026 `63a39465` | `ca1841c4` | PAGE/FUNCTIONAL READ | screen 17 | DP1 6.5 |
| 100 | `dashboard.html` |  | 427 | 24,692 |  | 18-Aug-2026 `d805bb3e` | `ca902153` | PAGE/FUNCTIONAL READ | screen 02 | DP1 4.1 |
| 101 | `execution.html` |  | 903 | 46,529 |  | 02-Sep-2026 `63a39465` | `4f027e5e` | PAGE/FUNCTIONAL READ | screen 11 | DP1 5.2 |
| 102 | `exposure.html` |  | 36 | 2,175 |  | 03-Jul-2026 `fc992f33` | `9c1c73c7` | PAGE/FUNCTIONAL READ | older page | DP1 8 |
| 103 | `holdings.html` |  | 829 | 43,329 |  | 01-Sep-2026 `4b08372d` | `58d955d7` | PAGE/FUNCTIONAL READ | screen 22 | DP1 4.5 |
| 104 | `live_activity.html` |  | 898 | 46,690 |  | 02-Sep-2026 `63a39465` | `af25d62f` | PAGE/FUNCTIONAL READ | screen 18 | DP1 6.1 |
| 105 | `login.html` |  | 145 | 151,863 |  | 19-Aug-2026 `7ec937c7` | `25f1c631` | PAGE/FUNCTIONAL READ | login page (screen 01) | DP1 1; DB1 1 |
| 106 | `logs.html` |  | 773 | 40,386 |  | 01-Sep-2026 `7ec180af` | `0bafa70c` | PAGE/FUNCTIONAL READ | screen 15 | DP1 7.2 |
| 107 | `orders.html` |  | 650 | 33,588 |  | 28-Aug-2026 `efeb0b76` | `9828dcc7` | PAGE/FUNCTIONAL READ | screen 05 | DP1 4.4 |
| 108 | `pnl.html` |  | 102 | 5,200 |  | 28-Aug-2026 `5c2f7dc6` | `57ff3ab8` | PAGE/FUNCTIONAL READ | older page | DP1 8 |
| 109 | `pnl_analytics.html` |  | 765 | 37,949 |  | 27-Aug-2026 `292a750f` | `8e768146` | PAGE/FUNCTIONAL READ | screen 09 | DP1 5.2 |
| 110 | `positions.html` |  | 1,011 | 54,476 |  | 28-Aug-2026 `efeb0b76` | `e46b36f3` | PAGE/FUNCTIONAL READ | screen 06 | DP1 4.5 |
| 111 | `reports.html` |  | 35 | 1,646 |  | 03-Jul-2026 `fc992f33` | `814be521` | PAGE/FUNCTIONAL READ | older page | DP1 8 |
| 112 | `risk.html` |  | 51 | 2,868 |  | 25-Jul-2026 `523050ff` | `f275d451` | PAGE/FUNCTIONAL READ | older page | DP1 8 |
| 113 | `scanner_attribution.html` |  | 814 | 44,482 |  | 02-Sep-2026 `63a39465` | `3be742f4` | PAGE/FUNCTIONAL READ | screen 21 | DP1 5.1 |
| 114 | `services.html` |  | 796 | 40,466 |  | 30-Aug-2026 `bb1e0a9b` | `3974b89e` | PAGE/FUNCTIONAL READ | screen 12 | DP1 6.2 |
| 115 | `signals.html` |  | 616 | 32,067 |  | 28-Aug-2026 `efeb0b76` | `32a26458` | PAGE/FUNCTIONAL READ | screen 04 | DP1 4.3 |
| 116 | `slippage.html` |  | 729 | 38,260 |  | 28-Aug-2026 `c37e7183` | `e483c023` | PAGE/FUNCTIONAL READ | screen 10 | DP1 5.2 |
| 117 | `statistics.html` |  | 45 | 2,440 |  | 28-Aug-2026 `5c2f7dc6` | `8787a05c` | PAGE/FUNCTIONAL READ | older page | DP1 8 |
| 118 | `strategies.html` |  | 580 | 31,755 |  | 28-Aug-2026 `efeb0b76` | `f9be1081` | PAGE/FUNCTIONAL READ | screen 03 | DP1 4.2 |
| 119 | `strategy_health.html` |  | 780 | 42,888 |  | 02-Sep-2026 `63a39465` | `b4e10d55` | PAGE/FUNCTIONAL READ | screen 20 | DP1 5.1 |
| 120 | `strategy_ranking.html` |  | 522 | 26,271 |  | 02-Sep-2026 `63a39465` | `3f6ff9be` | PAGE/FUNCTIONAL READ | screen 19 | DP1 5.1 |
| 121 | `trade_explorer.html` |  | 1,146 | 61,718 |  | 28-Aug-2026 `efeb0b76` | `d6dd63a3` | PAGE/FUNCTIONAL READ | screen 07 | DP1 4.5 |
| 122 | `trade_logs.html` |  | 839 | 41,915 |  | 30-Aug-2026 `38852087` | `1fd57863` | PAGE/FUNCTIONAL READ | screen 14 | DP1 7.2 |
| 123 | `vm.html` |  | 45 | 2,409 |  | 03-Jul-2026 `fc992f33` | `ebfad86c` | PAGE/FUNCTIONAL READ | older page | DP1 8 |

## 3. The ledger: documents, tests and files listed only

### 3.1 Documents (paths below `ops_dashboard/`): 19 files, 2,803 lines

| No. | File | Type | Lines | Bytes | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| 124 | `assets/README.md` | text | 11 | 318 | 10-Jul-2026 `e1faf29e` | `d0e3b80d` | HISTORICAL/INTENT READ | what the picture folders are for | DP-S119 |
| 125 | `deployment/INSTALL.md` | text | 181 | 9,301 | 03-Jul-2026 `80be23aa` | `7ec57de0` | HISTORICAL/INTENT READ | how the dashboard is installed, started and taken back on the machine | DP-S100 |
| 126 | `docs/COMPONENTS.md` | text | 82 | 5,713 | 05-Jul-2026 `91cc207f` | `35286bfa` | HISTORICAL/INTENT READ | the shared building parts and the rules for tables | DP-S101 |
| 127 | `docs/F_BACKLOG.md` | text | 46 | 2,467 | 04-Aug-2026 `f4e45409` | `14b5f54e` | HISTORICAL/INTENT READ | wishes F1 to F9 for later | DP-S102 |
| 128 | `docs/G2_READINESS_VERDICT.md` | text | 96 | 4,445 | 03-Jul-2026 `e7a6a375` | `ff660954` | HISTORICAL/INTENT READ | verdict of 03-Jul-2026: ready, display only | DP-S103 |
| 129 | `docs/G2a_capacity_inventory.md` | text | 295 | 31,276 | 07-Aug-2026 `612a06bc` | `4c30b148` | HISTORICAL/INTENT READ | list of all limits with their values and sources; declared the authority on 07-Aug-2026 | DP-S108 to S110 |
| 130 | `docs/G2b1_strategy_attribution.md` | text | 42 | 7,081 | 03-Jul-2026 `c62bcfec` | `55a9f8cb` | HISTORICAL/INTENT READ | which signal belongs to which strategy; six rules of counting | DP-S107 |
| 131 | `docs/G3_0_CONTROL_PLANE_INVESTIGATION.md` | text | 146 | 11,481 | 03-Jul-2026 `e7a6a375` | `a1a5a430` | HISTORICAL/INTENT READ | study of a control address, 03-Jul-2026 | DP-S111, S112 |
| 132 | `docs/G5_REDESIGN_PHASE_A.md` | text | 271 | 43,447 | 05-Jul-2026 `91cc207f` | `cc0c029c` | HISTORICAL/INTENT READ | study before the new pages, 04-Jul-2026 | DP-S113, S114 |
| 133 | `docs/G5_REDESIGN_PHASE_B.md` | text | 447 | 50,777 | 05-Jul-2026 `91cc207f` | `cfb9f7c5` | HISTORICAL/INTENT READ | ten decisions and the plan of the new pages | DP-S113 to S116 |
| 134 | `docs/G5_SIGNOFF_EVIDENCE.md` | text | 124 | 8,033 | 06-Jul-2026 `87c6afa2` | `d9253e45` | HISTORICAL/INTENT READ | local checks of the July pages, 04-Jul-2026 | DP-S104 |
| 135 | `docs/G5e_DEPLOYMENT_PLAN.md` | text | 391 | 24,049 | 04-Aug-2026 `f4e45409` | `694f061d` | HISTORICAL/INTENT READ | plan for bringing the July pages to the machine; table of the source of truth per page | DP-S105, S106 |
| 136 | `docs/SEEDING.md` | text | 75 | 4,923 | 19-Aug-2026 `8101cfd6` | `391106b0` | HISTORICAL/INTENT READ | what is known about the data behind an earlier check, 19-Aug-2026 | DP-S117, S118 |
| 137 | `docs/SOAK_EVIDENCE_TEMPLATE.md` | text | 80 | 3,804 | 04-Aug-2026 `f4e45409` | `8d84071d` | HISTORICAL/INTENT READ | empty form for a trial on live market days, eight rules | DP-S105 |
| 138 | `docs/redesign/01_login_asset_spec.md` | text | 169 | 10,487 | 09-Jul-2026 `e0b26b74` | `82c2172b` | HISTORICAL/INTENT READ | pictures of the login page | DP-S119 |
| 139 | `docs/redesign/01_login_gap.md` | text | 85 | 6,042 | 08-Jul-2026 `3537632e` | `747b924d` | HISTORICAL/INTENT READ | what was missing on the login page | DP-S119 |
| 140 | `docs/redesign/02_dashboard_asset_spec.md` | text | 33 | 2,668 | 10-Jul-2026 `e1faf29e` | `12b3702f` | HISTORICAL/INTENT READ | pictures of screen 02 | DP-S119 |
| 141 | `docs/redesign/03_strategies_asset_spec.md` | text | 59 | 4,297 | 10-Jul-2026 `48189df8` | `1c2c4098` | HISTORICAL/INTENT READ | pictures of screen 03 | DP-S119 |
| 142 | `docs/redesign/04_signals_asset_spec.md` | text | 170 | 10,518 | 13-Aug-2026 `73f3166a` | `e33d00c5` | HISTORICAL/INTENT READ | pictures of screen 04 and the names of the two scores | DP-S119 to S122 |

### 3.2 Dated reports (paths below `reports/`): 4 files, 293 lines

| No. | File | Type | Lines | Bytes | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| 143 | `crash_test/day5_master_report.md` | text | 98 | 3,961 | 14-Jun-2026 `f9338df0` | `f7237c4b` | HISTORICAL/INTENT READ | report of 10-Jun-2026 | DP-S123, S124 |
| 144 | `crash_test/day6_ct159_final.md` | text | 125 | 4,592 | 11-Jun-2026 `9083db7a` | `1ffc5471` | HISTORICAL/INTENT READ | report of 11-Jun-2026 | DP-S123, S124 |
| 145 | `crash_test/handoff_day5.md` | text | 62 | 2,994 | 14-Jun-2026 `f9338df0` | `8ff70f8d` | HISTORICAL/INTENT READ | handover of 10-Jun-2026 | DP-S123, S124 |
| 146 | `weekly_patterns/patterns_2026-06-03.md` | text | 8 | 213 | 11-Jun-2026 `9083db7a` | `bb3ab954` | HISTORICAL/INTENT READ | output of the weekly pattern job | DP-S125 |

### 3.3 Tests (names below `ops_dashboard/tests/`): 49 files, 20,153 lines

| No. | File | Type | Lines | Bytes | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| 147 | `_js_syntax.py` | Python | 106 | 3,468 | 16-Aug-2026 `41779217` | `b6b07269` | TEST-INTENT READ | helper: balance of brackets and quotes | DP-S133 |
| 148 | `conftest.py` | Python | 933 | 58,015 | 16-Aug-2026 `efe13180` | `ea440c79` | TEST-INTENT READ | invented databases for all tests | DP-S128, S129 |
| 149 | `test_api_contract.py` | Python | 169 | 7,620 | 17-Jul-2026 `f10b2f1e` | `347e90bb` | TEST-INTENT READ | addresses and their fields; refusal without a login; 14 tests | DP-S132 |
| 150 | `test_auth.py` | Python | 155 | 6,836 | 17-Jul-2026 `c8d3621a` | `8a7f18ff` | TEST-INTENT READ | login (names and places only); 11 tests | DP-S132 |
| 151 | `test_b1_typography_floor.py` | Python | 171 | 8,395 | 19-Aug-2026 `aaf083d3` | `831970b5` | TEST-INTENT READ | smallest letter size; 6 tests | DP-S133 |
| 152 | `test_b3_b4_spec_decisions.py` | Python | 175 | 9,648 | 19-Aug-2026 `d42e535b` | `256b25dc` | TEST-INTENT READ | two points of the page plan: one confirmed (B4), one blocked (B3); 8 tests | DP-S134 |
| 153 | `test_capacity.py` | Python | 128 | 5,162 | 25-Jul-2026 `a70793be` | `b4d96f47` | TEST-INTENT READ | limits; 14 tests | DP-S133 |
| 154 | `test_closure_screens04_08.py` | Python | 346 | 19,587 | 19-Aug-2026 `aaf083d3` | `3e490680` | TEST-INTENT READ | closing checks of screens 04 to 08; 22 tests | DP-S134 |
| 155 | `test_db_reader.py` | Python | 132 | 6,224 | 25-Jul-2026 `a70793be` | `3e645f08` | TEST-INTENT READ | reader of the database; 13 tests | DP-S133 |
| 156 | `test_family_of_direction.py` | Python | 30 | 1,610 | 18-Jul-2026 `c2f82ff3` | `b49acf31` | TEST-INTENT READ | families of signals; 3 tests | DP-S133 |
| 157 | `test_freshness.py` | Python | 57 | 2,558 | 03-Jul-2026 `2f0d4b5b` | `a1d06865` | TEST-INTENT READ | clock and phases; 5 tests | DP-S133 |
| 158 | `test_g2b2_screens.py` | Python | 345 | 16,546 | 25-Jul-2026 `523050ff` | `abaae2fa` | TEST-INTENT READ | older pages; 23 tests | DP-S133 |
| 159 | `test_g5a_components.py` | Python | 144 | 7,675 | 13-Aug-2026 `73f3166a` | `f62697cd` | TEST-INTENT READ | shared building parts; 14 tests | DP-S130, S133 |
| 160 | `test_g5b_reuse.py` | Python | 133 | 7,038 | 15-Aug-2026 `59faabb7` | `d9f8e128` | TEST-INTENT READ | added fields of July; 14 tests | DP-S133 |
| 161 | `test_g5c_analytics.py` | Python | 164 | 8,531 | 13-Aug-2026 `73f3166a` | `6562ea13` | TEST-INTENT READ | period builders of July; 15 tests | DP-S133 |
| 162 | `test_g5d_operations.py` | Python | 177 | 8,872 | 17-Aug-2026 `d031ed6b` | `04deea4d` | TEST-INTENT READ | activity, trade logs, controls summary of July; 13 tests | DP-S133 |
| 163 | `test_global_table_rule.py` | Python | 280 | 16,196 | 02-Sep-2026 `0bbe1273` | `296c8786` | TEST-INTENT READ | one rule for fixed table heads; 12 tests | DP-S133 |
| 164 | `test_isolation.py` | Python | 103 | 4,169 | 03-Jul-2026 `5f3a8553` | `c5e9d905` | TEST-INTENT READ | no import from the trading program, no write to the database, no broker package, no outside address; 4 tests | DP-S132 |
| 165 | `test_nav.py` | Python | 79 | 3,570 | 05-Jul-2026 `91cc207f` | `1718ba92` | TEST-INTENT READ | all screens can be reached from the menu; 7 tests | DP-S132 |
| 166 | `test_pipeline_state.py` | Python | 89 | 3,527 | 18-Aug-2026 `892ead1a` | `b9885c34` | TEST-INTENT READ | 13 stages; 5 tests | DP-S133 |
| 167 | `test_s1011_chart_labels.py` | Python | 232 | 11,991 | 19-Aug-2026 `160ebbcb` | `d75a973c` | TEST-INTENT READ | labels of the curves of screens 10 and 11; 16 tests | DP-S133 |
| 168 | `test_s3_login_throttle.py` | Python | 196 | 8,993 | 17-Jul-2026 `c8d3621a` | `f1e2dd0a` | TEST-INTENT READ | failed logins (names and places only); 10 tests | DP-S132 |
| 169 | `test_screen01_login.py` | Python | 164 | 9,090 | 19-Aug-2026 `4ee1443e` | `bef9f60f` | TEST-INTENT READ | texts of the login page; 14 tests | DP-S132 |
| 170 | `test_screen02_dashboard.py` | Python | 722 | 39,254 | 18-Aug-2026 `d805bb3e` | `b763063b` | TEST-INTENT READ | screen 02; 59 tests | DP-S135 |
| 171 | `test_screen03_strategies.py` | Python | 651 | 37,349 | 28-Aug-2026 `efeb0b76` | `fbd649ba` | TEST-INTENT READ | screen 03; 44 tests | DP-S136 |
| 172 | `test_screen04_signals.py` | Python | 265 | 12,777 | 20-Aug-2026 `3e9c3112` | `59608244` | TEST-INTENT READ | screen 04; 11 tests | DP-S137 |
| 173 | `test_screen05_orders.py` | Python | 217 | 9,935 | 20-Aug-2026 `1b615867` | `2786f7ae` | TEST-INTENT READ | screen 05; 13 tests | DP-S137 |
| 174 | `test_screen06_positions.py` | Python | 839 | 43,061 | 20-Aug-2026 `b47e1489` | `cf509787` | TEST-INTENT READ | screen 06; 61 tests | DP-S137 |
| 175 | `test_screen07_trades.py` | Python | 633 | 33,043 | 21-Aug-2026 `66fc82e9` | `eb5eb857` | TEST-INTENT READ | screen 07; 46 tests | DP-S138 |
| 176 | `test_screen08_capital_risk.py` | Python | 376 | 19,397 | 14-Aug-2026 `7a995f60` | `f52bc0d6` | TEST-INTENT READ | screen 08; 18 tests | DP-S138 |
| 177 | `test_screen09_pnl_analytics.py` | Python | 530 | 26,693 | 19-Aug-2026 `8b6090ba` | `dbbc726c` | TEST-INTENT READ | screen 09; 47 tests | DP-S138 |
| 178 | `test_screen10_slippage.py` | Python | 623 | 31,557 | 28-Aug-2026 `c37e7183` | `6fa174f6` | TEST-INTENT READ | screen 10; 49 tests | DP-S138 |
| 179 | `test_screen11_execution.py` | Python | 977 | 48,897 | 30-Aug-2026 `46779a82` | `5516c781` | TEST-INTENT READ | screen 11; 83 tests | DP-S138 |
| 180 | `test_screen12_system_health.py` | Python | 1,151 | 57,891 | 30-Aug-2026 `bb1e0a9b` | `94367397` | TEST-INTENT READ | screen 12; 82 tests | DP-S139 |
| 181 | `test_screen13_audit.py` | Python | 682 | 33,816 | 30-Aug-2026 `38852087` | `02d47ba7` | TEST-INTENT READ | screen 13; 48 tests | DP-S140 |
| 182 | `test_screen14_trade_logs.py` | Python | 719 | 34,915 | 30-Aug-2026 `38852087` | `cc7949f4` | TEST-INTENT READ | screen 14; 59 tests | DP-S140 |
| 183 | `test_screen15_system_logs.py` | Python | 687 | 31,671 | 01-Sep-2026 `7ec180af` | `1c2721e2` | TEST-INTENT READ | screen 15; 51 tests | DP-S140 |
| 184 | `test_screen16_config.py` | Python | 1,078 | 62,435 | 02-Sep-2026 `b776cc87` | `152d2fdf` | TEST-INTENT READ | screen 16; 67 tests | DP-S141 |
| 185 | `test_screen17_controls.py` | Python | 366 | 20,215 | 01-Sep-2026 `c8e12386` | `b7f9fe7a` | TEST-INTENT READ | screen 17; 26 tests | DP-S142 |
| 186 | `test_screen17_export.py` | Python | 82 | 3,960 | 17-Aug-2026 `06b5c0df` | `bbd196ba` | TEST-INTENT READ | download of screen 17; 5 tests | DP-S142 |
| 187 | `test_screen18_live_activity.py` | Python | 1,065 | 51,717 | 01-Sep-2026 `f860f82b` | `803bf3fb` | TEST-INTENT READ | screen 18; 70 tests | DP-S143 |
| 188 | `test_screen19_strategy_ranking.py` | Python | 559 | 25,198 | 02-Sep-2026 `63a39465` | `6cece022` | TEST-INTENT READ | screen 19; 46 tests | DP-S144 |
| 189 | `test_screen20_strategy_health.py` | Python | 805 | 36,870 | 02-Sep-2026 `63a39465` | `f9fa1911` | TEST-INTENT READ | screen 20; 62 tests | DP-S144 |
| 190 | `test_screen21_scanner_attribution.py` | Python | 1,133 | 58,277 | 01-Sep-2026 `921969cd` | `67e64047` | TEST-INTENT READ | screen 21; 85 tests | DP-S144 |
| 191 | `test_screen22_holdings.py` | Python | 1,088 | 54,499 | 01-Sep-2026 `4b08372d` | `cf02b6a6` | TEST-INTENT READ | screen 22; 80 tests | DP-S144 |
| 192 | `test_strategy_score.py` | Python | 107 | 3,970 | 03-Jul-2026 `fc992f33` | `e5437ac4` | TEST-INTENT READ | badge of a strategy; 9 tests | DP-S133 |
| 193 | `test_strategy_tower.py` | Python | 159 | 7,100 | 03-Jul-2026 `c62bcfec` | `28fffddc` | TEST-INTENT READ | strategies; 12 tests | DP-S133 |
| 194 | `test_summary_bar.py` | Python | 29 | 1,196 | 03-Jul-2026 `2f0d4b5b` | `076e1897` | TEST-INTENT READ | header bar; 2 tests | DP-S133 |
| 195 | `test_trading_modules.py` | Python | 102 | 4,159 | 03-Jul-2026 `c62bcfec` | `c7c3894a` | TEST-INTENT READ | addresses for signals, orders, positions; 13 tests | DP-S133 |

### 3.4 Listed only (full paths): 35 files, 6,836 lines

| No. | File | Type | Lines | Bytes | Last change | Blob | Category | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| 196 | `ops_dashboard/.gitignore` | list of patterns | 16 | 733 | 09-Jul-2026 `bcf5aaeb` | `0d0f1a28` | INVENTORY ONLY | names what stays out of the repository | DP-S148 |
| 197 | `ops_dashboard/assets/animations/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 198 | `ops_dashboard/assets/avatars/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 199 | `ops_dashboard/assets/backgrounds/dashboard/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 200 | `ops_dashboard/assets/backgrounds/login/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 201 | `ops_dashboard/assets/backgrounds/patterns/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 202 | `ops_dashboard/assets/backgrounds/textures/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 203 | `ops_dashboard/assets/badges/broker/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 204 | `ops_dashboard/assets/badges/health/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 205 | `ops_dashboard/assets/badges/medals/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 206 | `ops_dashboard/assets/badges/rankings/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 207 | `ops_dashboard/assets/badges/risk/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 208 | `ops_dashboard/assets/branding/identity/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 209 | `ops_dashboard/assets/branding/logos/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 210 | `ops_dashboard/assets/branding/logos/algocore-mark.web.webp` | picture | 0 | 8,062 | 10-Jul-2026 `e1faf29e` | `c3d63eba` | INVENTORY ONLY | picture | DP-S147 |
| 211 | `ops_dashboard/assets/branding/shields/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 212 | `ops_dashboard/assets/branding/wordmarks/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 213 | `ops_dashboard/assets/icons/actions/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 214 | `ops_dashboard/assets/icons/analytics/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 215 | `ops_dashboard/assets/icons/navigation/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 216 | `ops_dashboard/assets/icons/operations/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 217 | `ops_dashboard/assets/icons/status/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 218 | `ops_dashboard/assets/icons/system/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 219 | `ops_dashboard/assets/icons/trading/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 220 | `ops_dashboard/assets/illustrations/analytics/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 221 | `ops_dashboard/assets/illustrations/dashboard/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 222 | `ops_dashboard/assets/illustrations/empty_states/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 223 | `ops_dashboard/assets/illustrations/login/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 224 | `ops_dashboard/assets/illustrations/login/login-chip-eagle.web.webp` | picture | 0 | 108,860 | 09-Jul-2026 `e0b26b74` | `d565ce5e` | INVENTORY ONLY | picture | DP-S147 |
| 225 | `ops_dashboard/assets/illustrations/operations/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 226 | `ops_dashboard/assets/placeholders/.gitkeep` | marker | 0 | 0 | 10-Jul-2026 `e1faf29e` | `e69de29b` | INVENTORY ONLY | empty folder marker | DP-S148 |
| 227 | `ops_dashboard/frontend/static/alpine.min.js` | script | 5 | 44,659 | 03-Jul-2026 `2f0d4b5b` | `2ca48278` | THIRD-PARTY INVENTORY ONLY | library, version text 3.14.1 | DP-S150 |
| 228 | `ops_dashboard/frontend/static/htmx.min.js` | script | 1 | 48,101 | 03-Jul-2026 `2f0d4b5b` | `de5f0f1a` | THIRD-PARTY INVENTORY ONLY | library, version text 1.9.12 | DP-S150 |
| 229 | `ops_dashboard/frontend/static/style.css` | stylesheet | 6,813 | 438,424 | 02-Sep-2026 `0bbe1273` | `f6fac5ab` | INVENTORY ONLY | stylesheet | DP-S146 |
| 230 | `reports/output/.gitkeep` | marker | 1 | 36 | 18-May-2026 `6daa36c9` | `3df9f254` | INVENTORY ONLY | folder marker, one line | DP-S148 |

## 4. Files of other topics: the fragments read and why

- FI-S010 FACT: the table lists the 44 program, settings, schedule and database files of other topics that the CL, RP, SP, CT, DB and DP files cite by line. No file changes its owner. "Lines cited" joins ranges with at most seven lines between them. Owners are those of the index and its Appendix A.

| File | Lines | Blob | Owner | Lines cited | Why it matters for A15 | Where |
|---|---|---|---|---|---|---|
| `alerts/telegram_notifier.py` | 914 | `21af5745` | A14 | L81-100 | which switch the notifier reads; the page reads another key | DB2 4 |
| `broker/order_monitor.py` | 1,351 | `c4f4aaa5` | A04 | L999-1002 | the number under which an execution record is stored | DP1 4.4 |
| `broker/zerodha_adapter.py` | 2,520 | `0c85d2d2` | A04 | L593-602 | refuses delivery orders while the switch is off; compared with a page | DB2 4 |
| `capital/fund_manager.py` | 2,583 | `6f61618a` | A09 | L560-606, L941-968, L1597-1609 | rows of the capital ledger that pages and readers use | DB2 7.3, 9; DP1 6.3 |
| `capital/kill_switch.py` | 2,151 | `3eb2ece0` | A13 | L315-328, L470 | clears an old stop at the start; word of an event | SP 6; DB2 5.2 |
| `capital/position_sizer.py` | 822 | `f92eace8` | A09 | L374-384 | the engine's own limit, compared with the pages | DB2 7.2 |
| `capital/risk_engine.py` | 839 | `27af699b` | A09 | L327-336, L345-350, L545-618, L652-682, L692-722 | the engine's own limits, compared with the pages | DB2 7.2, 9 |
| `config/cron_registry.yaml` (REG) | 767 | `42ff6381` | A16 | L183-197, L212-229, L292-305, L320-358, L374-388, L424-452, L485-498, L516-589, L603-617, L641-698, L713-740 | declared jobs and their marks (critical, monitored) | RP 1, 2.1, 2.4; SP 2.3, 2.4, 2.5, 2.6, 2.7, 3.2, 3.3, 4.1, 4.2, 5.1, 5.2, 5.3, 6; CT 2 |
| `config/scoring_weights.yaml` | 44 | `e9d6ede4` | A02 | L22, L39 | the least score; the mode of the V3 gate | CL 2; DB2 4 |
| `config/system_config.yaml` | 753 | `bf742ae5` | A02 | L28, L47-49, L142-155, L386-387, L477-479, L573-574, L608-609, L648-700 | settings that pages and services show | RP 2.4; DB1 1.1; DB2 2.3, 4; DP1 6.4 |
| `core/account_registry.py` | 360 | `d2bdc836` | A01 | L277-318 | the account label in the evidence records | CL 2 |
| `core/config_loader.py` | 2,516 | `8635bca7` | A02 | L2420-2450 | what a stored copy of the settings holds | DB2 7.2 |
| `core/config_snapshotter.py` | 217 | `3bb8ce1d` | A02 | L115-133, L189-200 | when a copy of the settings is stored, and its hash | DB2 5.1, 7.2 |
| `core/events.py` | 365 | `6511bc40` | A01 | L94 | the number in the fill event | DP1 4.4 |
| `core/market_windows.py` | 333 | `25625e8c` | A01 | L263-266 | the watchman's window | SP 2.2 |
| `core/schema.sql` | 1,654 | `b46d7489` | A03 | L148-161, L241-250, L315-368, L518-531, L571, L824-836, L933-943, L1071, L1377-1471, L1610 | tables, columns and state words that A15's programs read or write | RP 2.2; SP 2.4, 3.2, 3.4, 5.2; CT 3, 5, 6; DB1 4.5, 4.8; DB2 7.3; DP1 4.4, 8; DP2 3 |
| `core/state_store.py` | 3,355 | `11866117` | A03 | L549-562, L639-656, L734-756, L879-893, L972-998, L1165, L1338, L1397, L1772-1792, L1815, L2132-2144, L2423, L2588-2680, L2748-2790, L3194-3215 | the store's own queries, compared with those of A15 | RP 2.1, 2.2, 2.4, 2.7; SP 5.2, 5.3, 6; CT 3.1; DB1 4.2, 4.4; DB2 9 |
| `deploy/cron/trading-system.cron` (CRON) | 151 | `f8399b40` | A16 | L15-49, L69-97, L106-148 | the declared times of the jobs; what removes files | CL 2, 7; RP 1, 2.1, 2.4; SP 2.3, 2.4, 2.5, 2.6, 2.7, 4.1, 4.2, 5.1, 5.2, 5.3, 6; CT 2, 3.1; DB2 2.3, 2.6 |
| `main.py` (MAIN) | 4,293 | `445fb0d8` | A01 | L1661, L2178, L2260, L3002, L3131, L3257-3279, L3297, L3622, L3927-3944, L4066-4082 | sets up the log, starts the health address, connects the recorder | CL 1, 2, 3; SP 1, 2.6, 3.1, 6 |
| `orders/cnc_gtt_monitor.py` | 753 | `b08eaaae` | A11 | L506-528 | the one word that an exit by a broker trigger (GTT) leaves | RP 2.2 |
| `orders/eod_squareoff.py` | 1,887 | `54f6cd62` | A12 | L894-898, L1848 | word of an event; how a failed close is found | DB2 5.2, 7.3 |
| `orders/order_manager.py` | 769 | `978d2135` | A10 | L95-97, L454-502, L617-658, L726-755 | writes the times and columns that pages read | RP 2.2, 2.7; DB2 2.5, 7.3 |
| `orders/order_placer.py` | 4,706 | `e3a60290` | A10 | L325-361, L387-389 | the order path's own test of the spread, compared with a page | DB2 7.4; DP1 6.4 |
| `orders/order_reconciler.py` | 4,621 | `beef3e15` | A12 | L277 | makes a logger with a name that LOG routes | CL 1 |
| `orders/sl_breach_monitor.py` | 295 | `01c29e77` | A11 | L261 | the word for the cause of a closure that it stores | RP 2.7 |
| `orders/slippage_recorder.py` | 299 | `19d1b6c2` | A11 | L119-149 | the one writer of the execution table | DB2 7.3; DP1 4.4 |
| `run_tests.py` | 21 | `93fb0bc8` | A19 | L18 | which tests the declared run takes | DP2 3 |
| `screening/entry_gate.py` | 537 | `46b17317` | A07 | L295-312, L501-506 | what the waiting states of a signal mean | DB2 5.4 |
| `screening/secondary_screener.py` | 705 | `b6f8ff72` | A07 | L650, L676-692 | hands decisions to the evidence recorder | CL 2 |
| `scripts/db_retention.py` | 230 | `3de2dded` | A03 | L59-69 | how long rows are kept | DB2 5.4 |
| `scripts/eod_broker_reconcile.py` | 478 | `266cac23` | A12 | L288-312 | writes two comparisons with the broker that the trade review calls missing | RP 2.4 |
| `scripts/fetch_daily_candles.py` | 346 | `4a149615` | A05 | L193, L313 | the form in which candle times are stored | SP 2.6 |
| `scripts/forward_shadow_record.py` | 306 | `6c57c0e1` | A18 | L132, L213 | the only user of the daily statistics | CL 4 |
| `scripts/output_retention.py` | 315 | `e11baf33` | A03 | L10-18, L56-65, L108-110 | removes log files and outputs | CL 7; RP 4 |
| `scripts/preflight/checks/__init__.py` | 61 | `4c16ecde` | A20 | L28-55 | the services that the check before the market tests | DB2 5.2 |
| `scripts/preflight/checks/engine.py` | 339 | `117a81a6` | A20 | L29-77 | reads the health address | SP 3.1 |
| `scripts/preflight/checks/recovery.py` | 134 | `b14bdc8e` | A20 | L123 | reads a log file | CL 1 |
| `scripts/preflight/checks/services.py` | 94 | `f73a2630` | A20 | L5, L84-94 | leaves the watchman out of its test | CL 6; DB2 5.2 |
| `scripts/preflight/checks/signals.py` | 89 | `1a0d5d57` | A20 | L45-82 | reads the counters of the health address | SP 3.1 |
| `scripts/preflight/orchestrator.py` | 241 | `55b937f8` | A20 | L211-231 | writes a marker file and a report | DB2 5.2 |
| `scripts/reconcile_positions.py` | 454 | `a790550c` | A12 | L158, L244-298 | the one writer of the table behind screen 22 | DB2 8.2 |
| `signals/signal_processor.py` | 2,703 | `7fab0a02` | A06 | L443, L582-612, L683-738, L1202, L1238, L1427, L1586, L1663, L1683, L1716, L2241, L2319, L2345, L2543, L2599 | hands decisions to the evidence recorder; its counters | CL 2; SP 3.1, 5.1 |
| `signals/webhook_receiver.py` | 1,207 | `0f15a0ab` | A06 | L364, L387-406, L677, L959 | addresses that answer to the dashboard; form of a stored time | SP 3.4; DB2 6; DP1 6.5 |
| `utils/cron_heartbeat.py` | 209 | `f6819c0d` | A16 | L56-95, L176-209 | writes the heartbeat of a job | CT 3 |

- FI-S011 FACT: many statements rest on a text search over the whole baseline (who calls, writes or reads something). Files that such a search only named are not listed here. The inherited-items ledger (PI) quotes earlier approved records; the lines it names are lines of those records.
- FI-S013 FACT: nine legacy texts that are not files of A15 are cited by line as HISTORICAL: `PATHS.md` (L14); `UNPUSHED_LEDGER.md` (L502-3489, L1580-1586, L1587-1591, L1592-1596, L2909-2929, L3087-3099, L3354-3560, L3451); `docs/SYSTEM_MAP.md` (L316, L338); `docs/audit/VISUAL_APPROVAL_LEDGER_19-Aug-2026.md` (L510-518, L520-524); `docs/audit/audit_05jul2026.md` (L169, L235, L265, L310); `docs/audit/sweep_done_17jul2026.md` (L244); `docs/audit/telegram_token_shadow_investigation_03jul2026.md` (L18); `docs/locked_decisions.yaml` (L801-803); `docs/report_data_contract.md` (L166-170, L184-185, L385-390).
- FI-S012 FACT: things that A15's programs write or read when they are run, none of which is in the repository: the two databases, the log files, the evidence files, the workbooks, the journals and lists of the day, the notes of the watchman and the reviews of the model, the reports of the System Manager, the marks of the disk monitor and of the canary, and the dashboard's own local settings file.

## 5. What was read a second time

- FI-S020 FACT: Claude worked alone (D-76, D4). After the eight evidence files of the reading parts were written, every statement in them was compared with the lines that it cites, and whole programs or longer parts were read again. The table names those longer parts. What it does not name was read in full once, and only the cited lines a second time. Statements that rest on a search or a count over many files were not counted again.

| File | Lines read again |
|---|---|
| whole files | ETL, DST, WMU, DTR, SST, AGY, WMN, GLR, GPB, GWP, HCS, LVP, CAN, CMB, DSK, TRJ, RXC, SCV, SYM, OPS, TWI, TWN, TWA, TWF, TWR, TWD, TWZ, TWK, TWV, TWH, TWT, TWM, TWC, DCC, GTC, GDI, CVS, DAP, DAU, DGC, DMC, DCR, DHR, DLR, DBR |
| LOG (`logger.py`, 472 lines) | L9-30, L69-104, L120-338, L341-472 |
| EVC (`evidence_contract.py`, 700 lines) | L1-360, L380-700 |
| DRP (`daily_report.py`, 1,946 lines) | L4-24, L49, L53, L83, L120-210, L337-404, L411-666, L673-792, L799-1046, L1053-1226, L1233-1370, L1377-1492, L1499-1769, L1822-1930 |
| AAN (`analytics.py`, 240 lines) | L5-7, L31-100, L103-127, L130-240 |
| VCO (`controls.py`, 403 lines) | L56-338 |
| VOP (`operations.py`, 145 lines) | L1-71, L77-145 |
| VCA (`capacity.py`, 327 lines) | L100-327 |
| VTL (`trade_logs.py`, 792 lines) | L160-230, L290-292, L358-388, L411, L414, L417-420, L553-602, L659-664, L666-719 |
| VSL (`system_logs.py`, 632 lines) | L14-17, L46-59, L70-106, L205-232, L322-324, L329, L345-347, L356-357, L366-370, L403, L435-438, L443-463, L529-535, L594-610 |
| VAU (`audit.py`, 732 lines) | L24-27, L69-94, L97-108, L270-290, L314-320, L374, L390, L436-463, L479-500, L510, L559, L603, L606-619 |
| VCV (`config_view.py`, 973 lines) | L1-53, L56-62, L100-147, L357-361, L496-510, L640-700, L712-718, L747, L758, L804-805, L825-832 |
| VSH (`system_health.py`, 1,124 lines) | L32-44, L69-71, L90-92, L115-117, L333-361, L368-445, L451-627, L630-653, L682-693, L696-713, L723-729, L818-873, L912, L989-1006, L1032-1124 |
| VHE (`strategy_health.py`, 610 lines) | L118-215, L340-362, L481-482, L529-531, L535-574 |
| VPS (`pipeline_state.py`, 154 lines) | L11-16, L60-154 |
| VST (`strategy_tower.py`, 482 lines) | L40-300 |
| VSR (`strategy_ranking.py`, 435 lines) | L60-240, L346-357 |
| AOP (`operations.py`, 136 lines) | L4, L23-25, L28-87, L92-108, L113-125, L130-136 |
| VLA (`live_activity.py`, 1,228 lines) | L186, L233, L236, L250-256, L313-346, L521-525, L547, L571, L599-627, L653-664, L1053-1056, L1145, L1151-1159, L1180-1183 |
| AA2 (`analytics2.py`, 690 lines) | L44-64, L68, L71-77, L80-85, L88-93, L96-101, L104-114, L117-124, L129-148, L177-183, L188-203, L234-240, L245-260, L282-285, L290-302, L324-328, L333-345, L350-360, L381-387, L392-405, L410-420, L443-447, L452-465, L470-479, L498-504, L509-519, L541-547, L552-563, L586-591, L596-606, L628-634, L639-651, L671-676, L681-690 |
| ACA (`capacity.py`, 16 lines) | L14-16 |
| ADB (`dashboard.py`, 53 lines) | L20-53 |
| APL (`pipeline.py`, 16 lines) | L14-16 |
| ARC (`risk_capital.py`, 341 lines) | L25-65, L68-93, L108-171, L174-302, L305-321, L324-341 |
| AST (`strategies.py`, 57 lines) | L6, L21-23, L28-33, L38-57 |
| ASY (`system.py`, 141 lines) | L28-52, L55-67, L70, L72-99, L104-122, L127-141 |
| ATR (`trading.py`, 613 lines) | L32-85, L90-102, L105-136, L141-169, L174-181, L203-220, L223-238, L263-264, L276-302, L320, L332-368, L378, L381-393, L473-474, L480-542, L571, L579-613 |
| VSB (`summary_bar.py`, 62 lines) | L17-62 |
| VFR (`freshness.py`, 187 lines) | L5 |
| VAP (`analytics_period.py`, 665 lines) | L177-187, L243-271, L274-288, L291-304, L500-599, L605-640 |
| VSC (`strategy_score.py`, 108 lines) | L38-50, L53-108 |
| VEA (`execution_analytics.py`, 929 lines) | L27, L99-100, L172-192, L352-361, L591-636, L732, L775-784 |
| VSA (`slippage_analytics.py`, 638 lines) | L134-150, L153-173, L468-482, L493-497 |
| VHO (`holdings.py`, 770 lines) | L22-33, L97-102, L141-147, L150-155, L214-227, L261-265, L296-298, L576-597, L600-611 |
| VSN (`scanner_attribution.py`, 748 lines) | L122-123, L125-128, L130-149, L171, L270-272, L301-303, L345-362, L482-495, L550-552, L562-574 |
| `frontend/templates/positions.html` (1,011 lines) | L378-379, L547-549, L596-608, L688-698, L727-731, L765-768, L849, L861-868 |
| `frontend/templates/trade_explorer.html` (1,146 lines) | L48-53, L422-440, L447-448, L637-638, L672-679 |
| `frontend/templates/services.html` (796 lines) | L182, L297-311, L316-337, L481, L627, L639-655, L676-677 |
| `tests/test_screen12_system_health.py` (1,151 lines) | L312-320 |
| `frontend/templates/components.html` (223 lines) | L166-168 |
| `docs/G5_REDESIGN_PHASE_B.md` (447 lines) | L373 |
| `frontend/templates/controls.html` (676 lines) | L11, L38-44, L100-103, L125, L141, L197-200, L247, L265, L452, L459, L577-598, L611-622 |
| `tests/test_capacity.py` (128 lines) | L51-53, L56, L120 |
| `docs/G2a_capacity_inventory.md` (295 lines) | L278 |
| `frontend/templates/base.html` (235 lines) | L45, L149 |
| `frontend/templates/execution.html` (903 lines) | L57, L462, L537-541, L608, L632-633 |
| `frontend/templates/slippage.html` (729 lines) | L453, L533 |
| `frontend/templates/holdings.html` (829 lines) | L15-20, L470-476, L481-483, L515, L616-618, L655-672, L734-739 |
| `frontend/templates/scanner_attribution.html` (814 lines) | L11-25, L437-440, L478 |
| `frontend/templates/strategy_health.html` (780 lines) | L332-365, L480 |
| `frontend/templates/strategy_ranking.html` (522 lines) | L306 |
| `frontend/templates/capital_risk.html` (1,004 lines) | L212, L242, L354, L541-543, L565, L595-597, L702-712, L734-745, L809-813, L901-903, L924-937 |
| `frontend/templates/audit.html` (771 lines) | L117, L237-245, L424, L469-501, L507-517 |
| `frontend/templates/trade_logs.html` (839 lines) | L579-586, L588-592, L663-665 |
| `frontend/templates/logs.html` (773 lines) | L556-559, L563-567, L609-616, L669-672 |
| `frontend/templates/pnl_analytics.html` (765 lines) | L376, L527-529 |
| `frontend/templates/dashboard.html` (427 lines) | L78, L103-105, L211-228, L231-233, L323, L363-378 |
| `frontend/templates/capacity.html` (72 lines) | L22 |
| `frontend/templates/strategies.html` (580 lines) | L8-9, L44-53, L116-123, L138-143, L260-265, L271-275, L308, L319-326, L330-335, L338-344, L354-356, L476, L546 |
| `frontend/templates/signals.html` (616 lines) | L50-56, L123, L198-201, L269, L289-293, L353-355, L401-416, L492, L545-548 |
| `frontend/templates/orders.html` (650 lines) | L286-287, L399, L401-409, L436, L438, L490-493, L561-577, L614-617 |
| `frontend/templates/live_activity.html` (898 lines) | L41, L299-301, L450-452, L486-501, L645-654, L813-819, L831-837 |
| `frontend/templates/config.html` (678 lines) | L61-64, L290-292, L505 |
| `frontend/templates/reports.html` (35 lines) | L19 |
| `frontend/templates/risk.html` (51 lines) | L42-47 |
| `frontend/templates/pnl.html` (102 lines) | L31, L47-48 |
| `docs/redesign/01_login_asset_spec.md` (169 lines) | L36-42 |
| `docs/redesign/01_login_gap.md` (85 lines) | L8-18 |
| `docs/redesign/04_signals_asset_spec.md` (170 lines) | L33-68 |
| `tests/test_g5a_components.py` (144 lines) | L1 |
| `tests/test_b3_b4_spec_decisions.py` (175 lines) | L33-60 |
| `tests/test_closure_screens04_08.py` (346 lines) | L314 |
| `tests/test_screen21_scanner_attribution.py` (1,133 lines) | L281 |
| `frontend/templates/login.html` (145 lines) | L120 |
| `tests/test_isolation.py` (103 lines) | L80 |

Together 24,889 of the 35,295 lines of the first category and 721 of the 17,487 lines of the pages were read twice; of documents and tests 102 lines. Of the files of other topics (section 4), the schedule, the job registry and MAIN were read again at the cited places.

## 6. Not opened

- FI-S030 FACT: not opened and not searched: `config/accounts.csv`, `.env*` files, `*.local.yaml`, token files, and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` (D-07 and the direction, section 6). The dashboard's own local settings file is named by eight files of A15 and is not in the repository.
- FI-S031 FACT: the two pictures of A15 were not opened; the 34 pictures of pages below `docs/audit/` (made with invented data in August 2026) belong to no path of A15 and were not opened either. The two bought-in libraries and the stylesheet were listed (DP-S146, S150).
- FI-S032 FACT: the repository holds no log, database, workbook, evidence file, model answer or service journal of the old system. One output of a report job survives as a file, `reports/weekly_patterns/patterns_2026-06-03.md`, and it holds no analysis (DP-S125).
- FI-U001 UNKNOWN / NOT ESTABLISHED: everything that only the machine, the mail or messaging account, the browser or the model service could show: files written, pages shown, messages received, jobs that ran, answers given.

## 7. Sources of intended behaviour for the AUDIT (pointers, not evaluated)

- FI-S040 FACT, a missing source: programs, pages and tests of the dashboard name a text and a picture for each of the 22 screens as the authority for its design (`gui/<number>. <name>.txt` and `.png`; for example `test_screen02_dashboard.py` L3, `config_view.py` L189). `docs/audit/approval_final_19aug/INDEX.md` L44 gives their place as a folder on a personal computer. The snapshot does not hold them, and its history never did (search over the names of all files of 1,537 commits). Only quotations are available.
- FI-S041 FACT, a second missing source: `docs/decisions/CONTROL_PLANE_DESIGN_17-Aug-2026.md`, the design of the control actions, is named by four files (`api/operations.py` L34, `control_client.py` L5, `services/controls.py` L4, `controls.html` L11) and is neither in the snapshot nor in its history.
- FI-S042 FACT, texts by subject, found by a word count over the documents of the baseline; the number behind a name is its number of lines:

| Subject | Legacy texts that speak of it |
|---|---|
| Whole system, several subjects | `docs/SYSTEM_MAP.md` (2,065); `PATHS.md` (655); `docs/audit/audit_05jul2026.md` (820); `docs/audit/full_system_audit_04july2026.md` (274); `docs/audit/audit_b_phase9_ops_phase10_security_16jul2026.md` (364); `docs/audit/integrity_audit_2026.md` (4,593); `docs/MASTER_PENDING_01-Aug-2026.md` (2,476); `docs/crash_test_info_04jun2026.md` (1,005); `docs/chatgpt_project_clarification.md` (549); `UNPUSHED_LEDGER.md` (3,590) |
| Log files | `docs/locked_decisions.yaml` (3,074); `docs/v2_design_spec.md` (909); `docs/audit/batch2_done_17jul2026.md` (308); `docs/symbol_logging_audit_2026-05-09.md` (315); `docs/architectural_audit_2026-06-01.md` (489) |
| Effect telemetry | `docs/audit/effect_verification_contract_01aug2026.md` (323); `docs/audit/effect_telemetry_phaseB_build_01aug2026.md` (166); `config/expected_managers.yaml` (386); `docs/audit/flip_push_plan_04aug2026.md` (296) |
| Reports, journal, lists, best and worst prices | `docs/report_data_contract.md` (438); `docs/closure_source_contract.md` (123); `docs/web_claude/01_module_instructions/module_35_36_preflight_dailyreview.txt` (264); `docs/web_claude/01_module_instructions/module_40_daily_review_full_spec.txt` (264); `docs/web_claude/01_module_instructions/modules_38_39_40_final.txt` (531); `docs/audit/daily_report_redesign_phase0_data_audit_30jun2026.md` (239); `docs/audit/daily_report_classification_fix_18jul2026.md` (338); `docs/audit/daily_report_ledger_order_25jul2026.md` (97); `docs/audit/trade_review_txt_retirement_STOP_25jul2026.md` (87); `docs/audit/silent_failure_gaps_2026-07-25.md` (221); `docs/audit/batch3_done_17jul2026.md` (328); `docs/screened_stocks_csv_workflow.md` (144); `docs/audit/mae_mfe_structure_13jul2026.md` (60); `docs/audit/true_mfe_13jul2026.md` (85); `docs/slippage_intelligence.md` (79); `docs/phase_c_cutover_runbook.md` (144) |
| Control Tower | `docs/audit/mk3_fk_enforcement_25jul2026.md` (270); `docs/audit/alert_stream_fixes_26jul2026.md` (427); `docs/audit/day_reconstruction_15jul2026.md` (157) |
| Dashboard | `docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md` (271); `docs/audit/q9_gui_state_report_14jul2026.md` (91); `docs/audit/opening_capital_double_count_25jul2026.md` (159); `docs/audit/capital_snapshot_redirect_25jul2026.md` (138); `docs/audit/capital_snapshot_verify_2026-07-25.md` (158); `docs/audit/fixture_blindness_investigation_17jul2026.md` (322); `docs/audit/approval_final_19aug/INDEX.md` (123); `docs/audit/GUI_CLOSURE_PACK_19-Aug-2026.md` (228); `docs/audit/GUI_CLOSURE_DECISION_MATRIX_19-Aug-2026.md` (75); `docs/audit/GUI_FINAL_CLOSURE_19-Aug-2026.md` (395); `docs/audit/GUI_LAYOUT_ASSURANCE_REVIEW_19-Aug-2026.md` (111); `docs/audit/VISUAL_APPROVAL_LEDGER_19-Aug-2026.md` (897) |
| Programs that use a language model | `GEMINI.md` (320); `docs/audit/gemini_watchman_alerts_21jul2026.md` (103); `docs/audit/queue_items_decidable_25jul2026.md` (130); `docs/audit/backup_retention_and_telegram_delivery_22jul2026.md` (94); `docs/audit/eod_email_findings_06aug2026.md` (184); `docs/06_deployment_guide.md` (244); `docs/first_day_live_runbook.md` (153) |
| Health address, probes, canary, disk, metrics | `docs/audit/liveness_alarm_17jul2026.md` (284); `docs/audit/healthcheck_threads_25jul2026.md` (122); `docs/audit/s4_boot_outage_17jul2026.md` (185); `docs/audit/service_window_configurable_25jul2026.md` (343); `docs/audit/monitoring_hardening_15jul2026.md` (154); `docs/audit/p1_health_require_hmac_done_17jul2026.md` (163); `docs/audit/system_health_audit_15jul2026.md` (146); `docs/audit/db_schema_review_15jun2026.md` (228); `docs/audit/monday_preboot_readiness_19jul2026.md` (137); `docs/monitoring_prevention_checklist.md` (67); `docs/expected_alarms.md` (475) |
| System Manager | `docs/audit/registry_seed_state_split_10aug2026.md` (132); `docs/audit/ledger10_deployed_tree_check_03aug2026.md` (140); `docs/CONFIG_GUIDE.md` (818) |

- FI-S043 FACT: no document of the baseline outside A15's own files describes the forward evidence contract (word search: `evidence_contract`, "forward evidence", "evidence epoch"); `config/cron_registry.yaml` L68 names the copy of its files, and MAN L49 its path. Its intent stands in the program's own text (EVC L1-45) and in commit messages.
- FI-S044 FACT, commit messages: 246 commits of the history touch files of A15, the last one on 11-Sep-2026. Their messages are a further source of intent and were not evaluated in the STUDY.

## 8. Point for the AUDIT

- FI-P001 POINT: the authority for the 22 screens and for the control actions is missing from the snapshot (FI-S040, FI-S041), and no document describes the evidence contract from outside (FI-S043): decide with Rama which source of intent the AUDIT uses for these parts.
