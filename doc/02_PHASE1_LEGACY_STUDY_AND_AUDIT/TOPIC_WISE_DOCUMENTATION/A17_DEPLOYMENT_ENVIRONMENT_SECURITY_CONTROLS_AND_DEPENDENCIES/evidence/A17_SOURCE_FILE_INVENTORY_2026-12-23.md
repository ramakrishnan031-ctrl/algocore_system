# A17 evidence: source file inventory, interfaces, tests and intent-source pointers

**Status:** APPROVED — evidence for the A17 STUDY, approved by Rama on 2026-12-24 with the A17 topic package (Decision Register, D-71). Checked by the three independent helpers (D-70), each finding re-checked by Claude at its source; passed by ChatGPT's step-5 review (24-Dec-2026).
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A17 opening commit was verified (D-70; the A17 STUDY, section 1.4). The tables of sections 1 to 3 were made by read-only counting scripts; "Lines cited" and "Main statements" of section 2 come from the citations of the other evidence files. Corrected on 24-Dec-2026 after the check by three independent helpers (the A17 STUDY, section 1.5). Approved by Rama on 2026-12-24 with the A17 topic package (Decision Register, D-71): status marked APPROVED; content unchanged.
**Purpose and scope:** The 31 files that the Master System Investigation Index gives to A17, with sizes from tool output; the files of other topics whose fragments the A17 evidence reads, with owner and reason; the tests as pointers to intent; the files not opened and the runtime-evidence limit; and the legacy texts that speak about deployment, environment, security controls and dependencies. The AUDIT compares them with the code; nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with grep, sed, awk, counting scripts that read the files as text, and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no machine, broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A17 STUDY (`A17_STUDY_2026-12-23.md`); the other A17 evidence files; the Decision Register, D-07, D-12, D-21, D-25 and D-70; the Master System Investigation Index, entry A17 and Appendix A.

## 0. Conventions

- Labels, statement prefixes, file abbreviations and the placeholders `PROJ`, `VENV` and `ACCT` are those of the UL file, section 0. S is a statement, U an UNKNOWN, P a point for the AUDIT.
- A blob is the first 8 characters of the git blob ID, a SHA-256 value its first 16. All lines are at `970aabf3`.

## 1. The 31 files of A17 (question 1)

- FI-S001 FACT: counted by a read-only script on 23-Dec-2026: newline characters, bytes and, for Python, functions with methods and classes from the syntax tree of the text. Totals: 31 files, 3,762 lines, 168,247 bytes, 84 definitions, 6 classes. "Last change" is the date of the last commit that touched the file, by `git log`.

| Short name | File | Lines | Bytes | defs | classes | Last change | Blob | SHA-256 (16) | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| TSV | `deploy/systemd/trading-system.service` | 49 | 1,578 | — | — | 23-Aug-2026 | `3d97c92c` | `ad74143aec751ecb` | the trading program as a service | UL |
| TKV | `deploy/systemd/token-watcher.service` | 22 | 491 | — | — | 05-May-2026 | `ce815bea` | `84d7c2dc8c143e5c` | the token watcher as a service, as root | UL |
| SEV | `deploy/systemd/security-watcher.service` | 34 | 1,189 | — | — | 19-Jun-2026 | `d4a4fece` | `78ea95f0eb87f6eb` | the security monitor, started again every 60 seconds | UL, SG |
| CWS | `deploy/systemd/cron-watchdog.service` | 15 | 749 | — | — | 23-Jun-2026 | `99e18ff4` | `4f51b2eea07120a5` | one run of the cron watchdog | UL |
| CWT | `deploy/systemd/cron-watchdog.timer` | 13 | 441 | — | — | 23-Jun-2026 | `f73ecfc5` | `321c27a1618e2b63` | its daily time | UL |
| INS | `deploy/install_vm_services.sh` | 65 | 2,881 | — | — | 05-May-2026 | `16dd4f02` | `6fdcf8666bdcab16` | copies and enables three units; one firewall rule | UL |
| LRT | `deploy/logrotate/trading-system` | 28 | 847 | — | — | 01-Jun-2026 | `20462909` | `11b1feef820024f8` | log rotation or retention of the program's logs | UL |
| UPT | `deploy/setup_uptimerobot.md` | 46 | 1,008 | — | — | 18-Jun-2026 | `9923372e` | `e0cc9aaff907a6dd` | a note on an external monitor | UL |
| POST | `deploy/hooks/post-receive` | 41 | 2,340 | — | — | 17-Jul-2026 | `37c6ca30` | `76d5d3e4dffefc3b` | puts a pushed commit and the crontab in place | HD |
| PRE | `deploy/hooks/pre-receive` | 79 | 4,383 | — | — | 17-Jul-2026 | `1847ab47` | `f98dcbdd7411b378` | refuses a push by time or by crontab; not installed by default | HD |
| MHG | `deploy/hooks/market_hours_guard.sh` | 58 | 2,744 | — | — | 17-Jul-2026 | `4fe0f32e` | `8214b7f5e7017ce5` | the time rule that PRE uses | HD |
| PCM | `deploy/hooks/pre-commit` | 29 | 1,446 | — | — | 02-Jul-2026 | `9582b758` | `c7beca64786e6486` | starts the scanner before a commit on the PC | HD |
| SSC | `deploy/hooks/secret_scan.py` | 220 | 9,902 | 6 | 0 | 02-Jul-2026 | `2edee9a2` | `6f7b8d8870da95c4` | looks for credential patterns in staged files | HD |
| CGD | `deploy/security/bin/copy-guard` | 37 | 1,689 | — | — | 20-Jun-2026 | `c2f9b60f` | `e7bbe56f04bf9c2c` | stands in front of three copy commands | SG |
| RQC | `deploy/security/bin/request-copy` | 9 | 478 | — | — | 20-Jun-2026 | `6aa1109e` | `290b2f4f8f36900f` | starts RCP | SG |
| ICP | `deploy/security/install_copy_protection.sh` | 78 | 3,143 | — | — | 20-Jun-2026 | `6b17d26b` | `7a761e600466f233` | puts links and audit rules in place; takes only the links away | SG |
| JAIL | `deploy/security/jail.local` | 32 | 1,185 | — | — | 19-Jun-2026 | `0fa511ed` | `f806cef7e11c48e1` | ban setting for the log-in service | SG |
| SSHD | `deploy/security/sshd_config.d/99-trading-security.conf` | 13 | 677 | — | — | 19-Jun-2026 | `cd298aa4` | `c2c97040bbc8f4cd` | no log-in as `root` | SG |
| AUD | `deploy/security/trading-security.rules` | 47 | 2,400 | — | — | 20-Jun-2026 | `b77ba75a` | `6de16ec48560b36c` | audit rules for files and copy commands | SG |
| TCS | `deploy/tools/claude/.claude/settings.json` | 21 | 467 | — | — | 23-Jun-2026 | `227ba563` | `18f2331ce84d0404` | allowed and forbidden actions of an AI tool on the machine | HD |
| TCA | `deploy/tools/claude/AGENTS.md` | 26 | 1,270 | — | — | 23-Jun-2026 | `70d44e1d` | `ce2bc511bcd055a9` | rules in words for the same tool | HD |
| TRD | `deploy/tools/claude/README.md` | 35 | 1,639 | — | — | 23-Jun-2026 | `08b4d3b8` | `f2ff573bda91e709` | where the two files belong and what they are for | HD |
| DEP | `DEPLOYMENT.md` | 403 | 13,949 | — | — | 16-Jul-2026 | `f372bed2` | `376b3de0d4f3dc98` | the guide of April and May 2026 (HISTORICAL) | DK |
| REQ | `requirements.txt` | 15 | 1,343 | — | — | 18-Jun-2026 | `3b26e2f5` | `32ea0f7718aa1989` | ten packages with versions | DK |
| RQD | `requirements-dev.txt` | 27 | 1,322 | — | — | 04-Aug-2026 | `e805b061` | `203fb6156806f245` | the test packages | DK |
| SMN | `scripts/security_monitor.py` | 1403 | 68,627 | 42 | 2 | 23-Aug-2026 | `42ebed04` | `0abc3ba29807f7b5` | ten checks and their messages | SG |
| ASK | `scripts/approve_ssh_keys.py` | 144 | 5,974 | 4 | 0 | 28-Jun-2026 | `37bebfa6` | `d43a9355a015911d` | accepts the present log-in keys | SG |
| CPG | `scripts/copy_gate.py` | 364 | 17,079 | 17 | 4 | 20-Jun-2026 | `e2aad00a` | `ebf615e8f23c3cef` | decides about a copy; permission and record | SG |
| RCP | `scripts/request_copy.py` | 137 | 5,288 | 3 | 0 | 20-Jun-2026 | `cfa08823` | `85dc4b4db4a6cf14` | gives and withdraws a permission | SG |
| DAS | `scripts/deploy_assert.py` | 99 | 4,123 | 5 | 0 | 15-Jul-2026 | `a9bde5f8` | `c38e1909b9ab53af` | checks of the database and of one alert marker before a deploy | HD |
| DPF | `scripts/deploy_preflight.py` | 173 | 7,595 | 7 | 0 | 29-Jun-2026 | `4ac7c4ca` | `2552205acb4683c5` | checks before a push, on the PC | HD |

- FI-S002 FACT: these are the files that the index entry A17 names: 22 under `deploy/`, the two package lists, DEP and six under `scripts/` (Appendix A). All 31 were read in full for this STUDY.
- FI-S003 FACT: seven more files under `deploy/` belong to other topics and are read at the interface only: `deploy/cron/trading-system.cron` (A16), `deploy/resume.sh` (A13), `deploy/systemd/alert-watcher.service` (A14), `deploy/systemd/trading-watchman.service` (A15), and `deploy/token_watcher.sh`, `deploy/zerodha_morning.bat` and `deploy/zerodha_morning.ps1` (A04).
- FI-S004 FACT, committed file modes: of the 31 files four are executable (100755): CGD, RQC, ICP and DPF. All the others are 100644, among them the hooks, MHG and INS. Git's own rule for a hook is that it must be executable, so an installed copy needs that mode set by hand (POST L18 names the command for itself).

## 2. Files of other topics: the fragments read and why (question 9)

- FI-S010 FACT: the table lists 65 files: those of other topics that the UL, HD, SG and DK files cite, that A17's programs run or import, or that act on A17's units, and one file of no topic (`.gitignore`; index rule 11). Legacy texts (`docs/`, `ops_dashboard/docs/`, `README.md`, `PATHS.md`, `UNPUSHED_LEDGER.md`) and tests (section 3) are not in it. No file changes its owner (D-70). "Lines cited" joins the line ranges that the four files or FI-S011 cite (ranges with at most seven lines between them are joined). Owners are those of the index and its Appendix A.

| File | Length | Blob | Owner | Lines cited | Why it matters for A17 | Main statements |
|---|---|---|---|---|---|---|
| `main.py` | 4293 | `445fb0d8` | A01 | L11-20, L106, L219-232, L1858, L1946, L2000-2015, L2219-2237, L2370-2374, L2425-2430, L2528-2542, L2552, L2572, L3987, L4073-4080 | where the web server is started (its package), what a stop signal does, the address of `/health`, the names that the start requires, the end codes | UL-S011, S019, S051; HD-S014, S026; DK-S001, S008, S023 |
| `utils/startup_checks.py` | 1692 | `61ff6767` | A01 | L414-430, L506-573, L1309-1350, L1555-1558, L1567-1575, L1625-1642 | the start check of one package version against REQ; the clock check | DK-S007, S023, S054 |
| `utils/instance_lock.py` | 257 | `f73345ed` | A01 | named, no line cited | the lock against a second trading process (named) | UL-S017 |
| `core/time_authority.py` | 395 | `a29c4f07` | A01 | named, no line cited | the fixed distance from UTC; imported by DPF (DPF L42-51) and ASK (ASK L50) | DK-S050 |
| `scripts/check_tz.sh` | 50 | `64afd9e7` | A01 | named, no line cited | run by DPF for display only (named) | HD-S051, S060; DK-S055 |
| `scripts/ist_now.sh` | 39 | `32a5d192` | A01 | named, no line cited | the operator's clock (named) | HD-S060; DK-S055 |
| `.env.example` | not opened | — | A02 | named, no line cited | not opened; its use by SSC and its counts from A02's records | HD-S045; DK-S022 |
| `config/accounts.csv` | not opened | — | A02 | named, no line cited | not opened; named in the watched list | SG-S031 |
| `config/security.yaml` | 155 | `db5a2867` | A02 | L8, L30-69, L108-155 | the input of SMN, CPG and RCP: limits, watched files, allowed `sudo` commands, copy rules (key values that identify a key or an address not copied) | SG-S002, S003, S011, S017, S018, S025, S026, S027, S031, S035, S051, S052, S084, U04 |
| `config/system_config.yaml` | 753 | `bf742ae5` | A02 | L328-335, L381-387, L466 | the webhook's address and port; the least free disk space | UL-S038; HD-S076; SG-S027; DK-S014, S047 |
| `core/config_loader.py` | 2516 | `8635bca7` | A02 | L49-52 | imports two pinned packages; imported by DPF (DPF L42-51) | DK-S001 |
| `strategies/loader.py` | 213 | `99e83b19` | A02 | L17 | imports a pinned package | DK-S001 |
| `strategies/schema.py` | 375 | `22530161` | A02 | L17-18 | imports a pinned package | DK-S001 |
| `core/state_store.py` | 3355 | `11866117` | A03 | L102, L134-139, L180-186, L326-355, L420-427 | the schema version that DAS reads (L102) and what a program does with an older database | HD-S026, S056 |
| `scripts/output_retention.py` | 315 | `e11baf33` | A03 | L67, L96, L111-114 | a rule of its own for five families of logs in LRT's folder; leaves the monitor's state file alone | UL-S043; SG-S040 |
| `deploy/token_watcher.sh` | 191 | `000a3769` | A04 | L22-28, L57, L74-91, L125-191 | what TKV starts: the names it takes over, the start of the trading unit, end codes | UL-S004, S014, S020, S021; SG-S031; DK-S022 |
| `deploy/zerodha_morning.ps1` | 103 | `0ccce295` | A04 | L81 | asks the machine whether TSV is active | HD-S060; FI-S011 |
| `broker/zerodha_adapter.py` | 2520 | `0c85d2d2` | A04 | L109 | imports the broker package when loaded | DK-S001 |
| `scripts/auto_refresh_token.py` | 420 | `57c71f49` | A04 | L87-89 | imports the one-time-code package | DK-S001, S007 |
| `data/live_feed.py` | 790 | `10ebd00e` | A05 | L18 | imports the broker package when loaded | DK-S001 |
| `signals/webhook_receiver.py` | 1207 | `0f15a0ab` | A06 | L51-53 | imports the web, duplicate-check and YAML packages | DK-S001 |
| `alerts/telegram_notifier.py` | 914 | `21af5745` | A14 | L44, L81-104, L271-297, L375-382, L707-758 | the sender that SMN, CPG and ASK use; imports `requests` | SG-S027, S048; DK-S001 |
| `deploy/systemd/alert-watcher.service` | 45 | `5ebf7bc2` | A14 | L5-10 | one of the other units; its own text on the restart loop | UL-S057; HD-S025 |
| `core/logger.py` | 472 | `8b79114a` | A15 | L391-395 | which log files the program itself turns over, next to LRT | UL-S041 |
| `ops/control_tower/aggregator.py` | 323 | `ab479cea` | A15 | L40, L54-91 | reads the last-run file of SMN | SG-S070 |
| `ops_dashboard/backend/config/gui_config.yaml` | 109 | `e33333dd` | A15 | L43-44, L53-59 | the dashboard's address of `/health`; the six units it asks for | UL-S051; FI-S011 |
| `ops_dashboard/backend/requirements.txt` | 14 | `2daa3958` | A15 | named, no line cited | the dashboard's own package list | DK-S006 |
| `ops_dashboard/deployment/INSTALL.md` | 181 | `7ec57de0` | A15 | L13-20 | the dashboard's own environment and route | HD-S070; DK-S006, S049 |
| `scripts/capture_metrics_baseline.py` | 359 | `e926cc4a` | A15 | L67-117, L135-156 | imports a package that no list holds | DK-S002 |
| `scripts/healthcheck_server.py` | 326 | `c094b5eb` | A15 | L24, L301, L315 | the second `/health` server, against UPT | UL-S051; DK-S001 |
| `scripts/system_manager.py` | 1355 | `04e776e6` | A15 | L756, L769, L780-790, L801-880, L1041-1252 | reads the copy record, counts audit rules, checks the deployed tree | HD-S024, U04; SG-S040, S068, S070, S071 |
| `config/cron_registry.yaml` | 767 | `42ff6381` | A16 | L8-21, L33, L48, L97-124, L183-197, L346-358 | the lines on the log folder and retention next to LRT; the liveness job | UL-S043; DK-S013; FI-S011 |
| `core/cron_registry.py` | 314 | `0f804da5` | A16 | L31 | imports a pinned package | DK-S001 |
| `deploy/cron/trading-system.cron` | 151 | `f8399b40` | A16 | L19 | holds none of the lines that TRD describes; the nightly backup job, which opens the database without the store | HD-S026, S067 |
| `scripts/cron_officer.py` | 952 | `40532012` | A16 | L75-86 | the age of the monitor's state file | SG-S070 |
| `scripts/cron_watchdog.py` | 77 | `adb771fa` | A16 | L22-23 | what CWS starts | UL-S004 |
| `scripts/preflight/checks/engine.py` | 339 | `117a81a6` | A20 | L29-30, L309-330 | asks `/health`; a clock check at 09:14 | UL-S051; DK-S054 |
| `scripts/preflight/checks/security.py` | 135 | `b6e8122c` | A20 | L17, L54-83, L104-127 | the age of the state file; the switch and the closed hours of the copy protection | SG-S070, S073 |
| `scripts/preflight/checks/services.py` | 94 | `f73a2630` | A20 | L13-14, L23-46, L71-74 | the state of six supporting services; the start of a stopped one | SG-S073 |
| `scripts/preflight/checks/vm_health.py` | 147 | `6f0098c6` | A20 | L19-24, L47, L118-139 | imports a package that no list holds; the least memory and disk; a clock check | DK-S002, S014, S054 |
| `scripts/premarket_healthcheck.py` | 252 | `c81fc21e` | A20 | L122 | the same, in the older program | DK-S002 |
| `scripts/test_webhook.py` | 13 | `048ac3c0` | A19 | L2 | imports the web package | DK-S001 |
| `capital/kill_switch.py` | 2151 | `3eb2ece0` | A13 | named, no line cited | changed between the last recorded deployment and the baseline (named) | HD-S075 |
| `deploy/resume.sh` | 41 | `7954c2d8` | A13 | L25-29, L38 | stops, resets and starts TSV; the way of clearing a HALT that the unit's comment does not name | UL-S011; DK-S022; FI-S011 |
| `orders/mis_autosquareoff.py` | 1324 | `d654fd9a` | A12 | named, no line cited | changed between the last recorded deployment and the baseline (named) | HD-S075 |
| `orders/order_reconciler.py` | 4621 | `beef3e15` | A12 | named, no line cited | changed between the last recorded deployment and the baseline (named) | HD-S075 |
| `.gitignore` | 96 | `b9b49fc3` | no topic (index, rule 11) | L35-42 | why the instrument file is no longer tracked | HD-S028, S076 |
| `scripts/zerodha_login.py` | 288 | `ff6e8745` | A04 | L32-36 | loads `.env` without naming a path | DK-S008, S026 |
| `scripts/refresh_instruments.py` | 446 | `2002a24b` | A05 | L45, L300 | loads `.env` without naming a path | DK-S007, S026 |
| `core/market_windows.py` | 333 | `25625e8c` | A01 | named, no line cited | the exchange's hours, imported by DPF (DPF L42-51) | HD-S053 |
| `core/account_registry.py` | 360 | `d2bdc836` | A01 | L265-267 | names a second, testing machine, on which two files had been changed by hand | HD-S076 |
| `broker/clock_skew_probe.py` | 141 | `749d3905` | A04 | L19-26 | what the broker's time is that the start compares with | DK-S054 |
| `scripts/copy_token_to_vm.bat` | 47 | `aa32c926` | A04 | named, no line cited | copies the token file to the machine by hand (named) | HD-S060 |
| `deploy/zerodha_morning.bat` | 93 | `b5ee09e2` | A04 | L71 | asks the machine whether TSV is active | HD-S060; FI-S011 |
| `config/strategy_direction_registry.yaml` | 154 | `b03f4ed0` | A02 | named, no line cited | was set back by each push until its program wrote its state to `data_store/` instead (in the branch since 14-Aug-2026; HISTORICAL; named) | HD-S028 |
| `config/scoring_weights.yaml` | 44 | `e9d6ede4` | A02 | named, no line cited | named in a HISTORICAL route for one settings file | HD-S076 |
| `alerts/critical.py` | 199 | `8436d1f2` | A14 | L91-92 | writes the alert file for SMN and CPG | SG-S027 |
| `scripts/generate_crontab.py` | 407 | `87da2a32` | A16 | named, no line cited | the crontab generator that POST (L34), PRE (L49-54) and PCM (L25-26) run | HD-S020 |
| `deploy/systemd/trading-watchman.service` | 34 | `ba988eec` | A15 | named, no line cited | one of the other units (named) | UL-S001, UL-S006; DK-S022 |
| `ops_dashboard/deployment/gui-dashboard.service` | 26 | `9be57117` | A15 | named, no line cited | one of the other units (named) | HD-S025; UL-S001, FI-S032 |
| `scripts/liveness_probe.py` | 313 | `35be05bf` | A15 | L82, L211-216 | asks for the state of TSV | FI-S011 |
| `ops_dashboard/backend/readers/host_reader.py` | 369 | `8cd463f1` | A15 | L29-54 | asks for the state of six units | FI-S011 |
| `scripts/forward_shadow_record.py` | 306 | `6c57c0e1` | A18 | L69-85 | an evening job; each of its records names a commit, on the machine that of the bare repository | HD-U04 |
| `scripts/preflight/checks/__init__.py` | 61 | `4c16ecde` | A20 | L43-48 | the second run asks for the state of TSV | SG-S073 |
| `run_tests.py` | 21 | `93fb0bc8` | A19 | L14 | imports `pytest` | DK-S005 |

- FI-S011 FACT, the meeting points with the topics that ChatGPT's question 9 names, and with A05:

| Topic | What meets | Statements |
|---|---|---|
| A04 token tooling | TKV starts A04's script as root; the script loads `.env` for its messages and starts TSV; the token job needs a package of REQ; two morning files on the PC ask the machine over `ssh` whether TSV is active (`deploy/zerodha_morning.bat` L71, `deploy/zerodha_morning.ps1` L81) | UL-S020 to UL-S023, DK-S001 |
| A05 market data | a push set its daily instrument file (`config/instruments.csv`) back until 21-Jun-2026 (HISTORICAL) | HD-S028 |
| A13 recovery | `deploy/resume.sh`, which stops, resets and starts TSV with `sudo` (L25-26, L38), and the end codes 3, 4 and 5, which TSV excepts from a restart | UL-S013, UL-S014 |
| A14 alerts | the notifier that SMN, CPG, RCP (through CPG) and ASK use, and the alert files that SMN and CPG write (CPG for RCP as well); the alert watcher's unit, which INS installs; DAS warns when the alert watcher's marker of a failed mail exists | UL-S033, SG-S027, SG-S057, HD-S056 |
| A15 reports and dashboard | who reads the monitor's results; the evening check of the running folder against the commit; the watchman's and the dashboard's units; the second `/health` server; the liveness job, which asks for the state of TSV every five minutes from 09 to 15 h on weekdays (`scripts/liveness_probe.py` L82, L211-216; `config/cron_registry.yaml` L346-358); the dashboard, which asks for the state of six units, four of them A17's (`ops_dashboard/backend/readers/host_reader.py` L29-54; `ops_dashboard/backend/config/gui_config.yaml` L53-59) | SG-S070, SG-S071, HD-S024, UL-S051 |
| A16 scheduler | POST puts the crontab in place; PRE compares it; POST, PRE and PCM run A16's crontab generator; CWS and CWT start the watchdog | HD-S020 to HD-S024, HD-S016, HD-S017, UL-S030 |
| A20 preflight | asks the state of six supporting services before the market and of TSV at 09:14 (this one it never starts), the age of the monitor's file, the switch and the closed hours of the copy protection; may start a supporting service | SG-S070, SG-S073 |

## 3. Tests as pointers to intent

- FI-S020 FACT: test files that speak about A17's files; found by name, read where a statement cites them; none was run. The tests are A19's.

| Test file | Test functions | What it is about |
|---|---|---|
| `tests/unit/test_security_monitor.py` | 36 | the checks and helpers of SMN |
| `tests/unit/test_security_monitor_realert.py` | 22 | the ladder of repeated messages |
| `tests/unit/test_ni15_baseline_survives_none.py` | 6 | an unreadable watched file keeps its known content |
| `tests/unit/test_ni14_status_follows_severity.py` | 17 | the control tower's status from the monitor's severity (A15) |
| `tests/unit/test_holiday_calendar_reminder.py` | 22 | the check of the holiday file |
| `tests/unit/test_copy_gate.py` | 17 | the decision, the permission, the record |
| `tests/unit/test_system_manager_security.py` | 7 | the evening check of the copy protection (A15) |
| `tests/unit/test_cron_officer_security.py` | 3 | the age of the monitor's file (A16) |
| `tests/unit/test_preflight_state_security.py` | 11 | the preflight's checks (A20) |
| `tests/unit/test_control_tower_phase1a.py` | 9 | the last-run file that SMN writes and the count of its checks, next to A15's tables |
| `tests/unit/test_control_tower_phase1b.py` | 10 | the reader of the last-run file (A15), among other things |
| `tests/unit/test_deploy_assert.py` | 3 | DAS with two small databases and with a missing one |
| `tests/unit/test_registry_seed_state_split.py` | 11 | that a state file below `data_store/` survives POST's step `git checkout -f` (A07), among other things |
| `tests/unit/test_generate_crontab.py` | 5 | the crontab generator (A16); its test data still hold the AI tool's cron line |
| `tests/unit/test_t4_deploy_preflight.py` | 9 | DPF, `check_tz.sh`, `ist_now.sh` |
| `tests/unit/test_secret_scan.py` | 15 | patterns and exceptions of SSC |
| `tests/unit/test_fix065_market_hours_guard.py` | 10 | MHG and its use in PRE |
| `tests/unit/test_fix136_batch9.py` | 39 | the start check of the package version, among other things |
| `tests/unit/test_system_manager_deployed_tree.py` | 11 | whether the running folder equals the commit (A15) |

- FI-S021 FACT: no test of the baseline names INS, LRT, UPT, CGD, ICP, JAIL, SSHD, AUD, ASK, DEP or the AI-tool files, and none reads one of the five unit files, REQ or RQD of the baseline (the test of the package version makes its own list). The hooks POST, PRE and PCM are not run by any test: PRE and POST are read as text (does the hook call MHG?), and one test repeats POST's step `git checkout -f` in a folder of its own. MHG is run with given times.

## 4. Not opened, and the runtime limit

- FI-S030 FACT: not opened (D-07): `config/accounts.csv`, every `.env` file, `*.local.yaml`, the broker token file. Legacy texts whose subject is the exposure of a credential are not used as a source for this topic; only what they say about the state of a service, a setting or a file's rights is cited.
- FI-S031 FACT: the baseline holds no file taken from the machine: no installed unit, hook, crontab, firewall rule, log-in setting or package list, no journal, no audit record and no state file of the monitor. One text quotes the machine's crontab of 18-May-2026, eight lines (`docs/archive/CRON_FIX_2026_05_18.md` L49-77; HISTORICAL; A16 SI-S050).
- FI-S032 HISTORICAL, the project's older technical records of the legacy system (`00_EXISTING_LEGACY_TECHNICAL_RECORDS/`; D-12, D-21): the checks of these records by A01 to A04 left the passages on units, hook, log rotation and the machine's time zone with A17 (A01's check L60, L102-105, L110, L197, L201, L214, L221-222; A02's L273, L322-323; A03's L287-288, L376, L413; A04's L203-204, L224, L227, L252). Compared with the baseline for this STUDY, they fit it except in four points, besides three that A16's RECONCILED TOPIC RECORD has already corrected (its L225-227: the pre-receive file, the third end of the hook, `systemctl start` by a scheduled job). (a) Record 03 L39 says of `gui-dashboard.service`, and record 03A L90 in other words, that it "exists only on the machine — there is no file for it anywhere in the tree"; the baseline has `ops_dashboard/deployment/gui-dashboard.service` (UL-S001). (b) Record 03 L32 calls "the file's own comment in the unit" the only declaration that `.env` is needed; the unit has the setting without a comment (TSV L13), and DEP L110-141 declares it too (DK-S045). (c) Record 02 L3377 names 12 of the 22 settings that the monitor reads, the first on each line of the program (SMN L157-176). (d) Record 02 L3374 says "always exit 0"; an error outside the ten checks, for example while the state is stored, ends the program with another code (SG-S028, SG-S032; A03 G-09). The other passages of record 02 on the monitor (L3364-3380), whose logic A02's check (L172, L263) and A03's check (L143) left with A17, fit the program. The question of A01's check (L103), "3 4" in program comments against "3 4 5" in the unit, is answered by UL-S013. What the records say of installed files was read from a TESTING machine on 17-Sep-2026 (UL-S061); of the production machine they hold nothing. The correction itself belongs to the RECONCILED TOPIC RECORD (Document 08, section 9).
- FI-U01 UNKNOWN / NOT ESTABLISHED: therefore, what was installed, enabled and running at the baseline, with which text and version; when A17's programs ran and with what result. Statements of legacy texts about these are HISTORICAL.

## 5. Legacy texts that state an intent (the AUDIT compares them)

- FI-S040 FACT: 156 of the 474 files under `docs/` name a unit, a hook, a part of `deploy/`, a package list, DEP or a program of A17. The search of 24-Dec-2026 used these words: `deploy/`, `DEPLOYMENT.md`, `requirements.txt`, `requirements-dev`, `post-receive`, `pre-receive`, `pre-commit`, `trading-system.service`, `token-watcher`, `security-watcher`, `cron-watchdog`, `security_monitor`, `approve_ssh_keys`, `copy_gate`, `request_copy`, `request-copy`, `copy-guard`, `deploy_assert`, `deploy_preflight`, `logrotate`. The text of the three `.docx` files is packed and is not in the count; two of them were read for this table. The ones that state an intent or a rule:

| Subject | Texts |
|---|---|
| how a deploy runs, what it changes | headers of POST, PRE, MHG, DPF; `docs/chatgpt_project_clarification.md` L380-396; `docs/campaign_practices.md` L1569-1705 (the standing rules of August 2026); `README.md` L16-22; `PATHS.md` L636-655; `docs/audit/HANDOFF_30-Aug-2026_night.md` L49-58; `docs/audit/flip_push_plan_04aug2026.md` L190-216; `docs/ops/offmarket_deploy_plan_03jul2026.md`; `docs/web_claude/06_live_operations/monday_commands_runbook.docx` (both sides must show the same commit); `docs/decisions/RUNBOOK_e4_w10_deploy.md`; SMAP L388-393, L424-427 |
| when a push is forbidden | `docs/web_claude/06_live_operations/monday_paper_playbook.docx`, to which DEP L205 points (April 2026: "Do not push code during market hours. Not even a comment fix."); MHG L1-20; `README.md` L18-22; `docs/campaign_practices.md` L1693-1695 (no push before 18:15 and only with a flat book); `docs/DEPLOY_CALENDAR_28-JUL_TO_04-AUG.txt` L942-954; `docs/phase_c_cutover_runbook.md` L14-15; `docs/ops/offmarket_deploy_plan_03jul2026.md` L18, L46-53; `docs/chatgpt_project_clarification.md` L391-393 |
| first set-up and rebuild | DEP; `docs/06_deployment_guide.md`; `docs/disaster_recovery.md` L185-227; `docs/web_claude/05_deployment/` |
| units and their restart rules | comments in TSV, SEV and TKV; `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L100-171, L246-250, L334-348; SMAP L655-663, L665-673; `docs/audit/integrity_audit_2026.md` L3095-3130 |
| firewall and the webhook's port | INS L34-47; `config/system_config.yaml` L328-335; DEP L298-403; SMAP L1365; `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L16, L44-72, L309-313 (the provider's own list of open ports); `docs/crash_test_info_04jun2026.md` L326, L744-750, L818; `docs/audit/audit_b_phase9_ops_phase10_security_16jul2026.md` L132-151; `PATHS.md` L262-263 |
| log rotation | LRT L1-12; SMAP L519-522, L1367; `docs/locked_decisions.yaml` L1965-1971 (TG8), L2145-2151 (AW8); `docs/architectural_audit_2026-06-01.md` L453-459; `docs/chatgpt_project_clarification.md` L368 |
| security monitor and copy protection | SMN L1-50; `config/security.yaml`; CPG L1-33; SMAP L697-730, L1770-1824; `docs/audit/alert_stream_fixes_26jul2026.md` |
| log-in and ban settings | headers of SSHD and JAIL; `docs/audit/integrity_audit_2026.md` L4297-4301; `docs/audit/operator_backup_and_ssh_27jul2026.md` L91-141 and `docs/decisions/ACTIONS_not_decisions.md` L17 (closing port 22 to all but a private network: planned, then refused on 27-Jul-2026) |
| no encryption of the database and of `.env` | `docs/locked_decisions.yaml` L195-205, L419-422 (the same texts in its older copy, `docs/web_claude/00_source_documents/locked_decisions.yaml` L195-205, L393-396); `docs/web_claude/00_source_documents/v2_design_spec.md` L72 |
| secrets kept out of the repository | PCM; SSC L1-60; `docs/web_claude/00_source_documents/v2_design_spec.md` L294-295 |
| packages | headers of REQ and RQD; `docs/web_claude/05_deployment/fixes/fix4_requirements_split.txt`; `docs/campaign_practices.md` L1135-1151 |
| the check before a deploy (DAS) | DAS L1-24; `docs/monitoring_prevention_checklist.md` L36-38; `docs/audit/monitoring_hardening_15jul2026.md` L126-129 |
| clock and time zone | DEP L243-294; `scripts/check_tz.sh` L1-20; `PATHS.md` L219-226; `docs/06_deployment_guide.md` L27 |
| the AI tools' limits on the machine | TCA, TRD; SMAP L411-421; `docs/disaster_recovery.md` L219-225; `docs/expected_alarms.md` L219-245; `docs/GEMINI.md` |

- FI-S041 FACT, nine subjects on which texts do not agree with each other (left to the AUDIT): the Python version (DK-S011); the closed time for a push (HD-S014, HD-S053, HD-S074); what DAS checks (HD-S056); who installs the crontab (HD-S067, DK-S044); whether the log rotation rotates (UL-S041, UL-S042); the webhook's address (DK-S047); the state of the units after a set-up (DK-S043); the firewall tool (UL-S039); the end codes that are not restarted, "3 4" or "3 4 5" (UL-S013).

## 6. Points for the AUDIT

- FI-P01: 156 texts name parts of this topic; the AUDIT chooses its intent sources from the table above and names the ones it leaves out.
- FI-P02: executable modes that are not kept in git for files that must be executable when installed (FI-S004).
- FI-P03: four passages of the project's older technical records that do not fit the baseline, three that it contradicts and one incomplete list, besides the three that A16's record has already corrected (FI-S032).
