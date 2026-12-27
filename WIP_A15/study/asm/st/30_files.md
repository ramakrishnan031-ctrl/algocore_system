## 3. The files of A15 (question 25)

FACT: 230 files, 82,867 lines, 4,641,381 bytes; 133 of them are Python files with 2,726 functions and 76 classes. The list is exactly what the index gives to A15, counted by script (FI-S001, FI-S002). Every file stands in the ledger of the FI file with its size, last change, content hash, category of reading and place in the evidence.

| Part | Files | Lines | What it does | Evidence |
|---|---|---|---|---|
| `core/logger.py`, `evidence_contract.py`, `evidence_artefact_manifest.txt`, `effect_telemetry.py`, `daily_stats.py`; `deploy/systemd/trading-watchman.service` | 6 | 1,710 | log files, evidence records, counts of acts, four values of a symbol, the watchman's unit | CL |
| `reports/`, programs | 5 | 5,144 | the daily trade review, the retired daily report, words for states, styles | RP |
| `reports/`, dated reports and the marker of the output folder | 5 | 294 | four texts of June 2026, HISTORICAL | DP2 file, section 2 |
| `scripts/`, 17 programs | 17 | 6,388 | six model programs and their common runner, five probes, disk and metrics, three daily records, the System Manager | SP |
| `ops/` | 14 | 1,335 | the Control Tower | CT |
| `ops_dashboard/backend/`, with its settings and unit file | 47 | 20,718 | the dashboard's web program: frame, readers, 75 addresses, 22 services | DB (two files) |
| `ops_dashboard/frontend/`, pages and the project's own script | 34 | 17,487 | 33 pages | DP1 file |
| `ops_dashboard/tests/` | 49 | 20,153 | tests, read for their intent; as tests they are A19's | DP2 file, section 3 |
| `ops_dashboard/docs/`, `deployment/INSTALL.md`, `assets/README.md` | 19 | 2,803 | intent and history | DP2 file, section 1 |
| style sheet, two libraries, two pictures, `.gitignore`, folder markers | 34 | 6,835 | listed only | DP2 file, section 4 |

- FACT, ownership: no file changes its owner. 41 files of other topics were read in part, each for a named reason (FI-S010). The tests of the dashboard stay with A19 as tests.
- FACT, category of reading: 89 files in full, 34 pages for what they show and do, 23 texts as history and intent, 49 tests for their intent, 35 listed only (FI file, section 1, with the limits of each).
- FACT: the repository holds no log, database, workbook, evidence record, model answer or service journal of the old system (FI-S032).
