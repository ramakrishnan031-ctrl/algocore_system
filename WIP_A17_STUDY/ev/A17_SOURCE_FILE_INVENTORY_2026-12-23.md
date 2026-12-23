# A17 evidence: source file inventory, interfaces, tests and intent-source pointers

**Status:** DRAFT — evidence for the A17 STUDY. ChatGPT's review is recorded in the Topic Completion Register, entry A17.
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A17 opening commit was verified (D-70; the A17 STUDY, section 1.4). The tables of sections 1 to 3 were made by read-only counting scripts; "Lines cited" and "Main statements" of section 2 come from the citations of the other evidence files.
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
| ICP | `deploy/security/install_copy_protection.sh` | 78 | 3,143 | — | — | 20-Jun-2026 | `6b17d26b` | `7a761e600466f233` | links and audit rules, in and out | SG |
| JAIL | `deploy/security/jail.local` | 32 | 1,185 | — | — | 19-Jun-2026 | `0fa511ed` | `f806cef7e11c48e1` | ban setting for the log-in service | SG |
| SSHD | `deploy/security/sshd_config.d/99-trading-security.conf` | 13 | 677 | — | — | 19-Jun-2026 | `cd298aa4` | `c2c97040bbc8f4cd` | no log-in as `root` | SG |
| AUD | `deploy/security/trading-security.rules` | 47 | 2,400 | — | — | 20-Jun-2026 | `b77ba75a` | `6de16ec48560b36c` | audit rules for files and copy commands | SG |
| TCS | `deploy/tools/claude/.claude/settings.json` | 21 | 467 | — | — | 23-Jun-2026 | `227ba563` | `18f2331ce84d0404` | allowed and forbidden actions of an AI tool on the machine | HD |
| TCA | `deploy/tools/claude/AGENTS.md` | 26 | 1,270 | — | — | 23-Jun-2026 | `70d44e1d` | `ce2bc511bcd055a9` | rules in words for the same tool | HD |
| TRD | `deploy/tools/claude/README.md` | 35 | 1,639 | — | — | 23-Jun-2026 | `08b4d3b8` | `f2ff573bda91e709` | where the two files belong and what they are for | HD |
| DEP | `DEPLOYMENT.md` | 403 | 13,949 | — | — | 16-Jul-2026 | `f372bed2` | `376b3de0d4f3dc98` | the guide of April 2026 (HISTORICAL) | DK |
| REQ | `requirements.txt` | 15 | 1,343 | — | — | 18-Jun-2026 | `3b26e2f5` | `32ea0f7718aa1989` | ten packages with versions | DK |
| RQD | `requirements-dev.txt` | 27 | 1,322 | — | — | 04-Aug-2026 | `e805b061` | `203fb6156806f245` | the test packages | DK |
| SMN | `scripts/security_monitor.py` | 1403 | 68,627 | 42 | 2 | 23-Aug-2026 | `42ebed04` | `0abc3ba29807f7b5` | ten checks and their messages | SG |
| ASK | `scripts/approve_ssh_keys.py` | 144 | 5,974 | 4 | 0 | 28-Jun-2026 | `37bebfa6` | `d43a9355a015911d` | accepts the present log-in keys | SG |
| CPG | `scripts/copy_gate.py` | 364 | 17,079 | 17 | 4 | 20-Jun-2026 | `e2aad00a` | `ebf615e8f23c3cef` | decides about a copy; permission and record | SG |
| RCP | `scripts/request_copy.py` | 137 | 5,288 | 3 | 0 | 20-Jun-2026 | `cfa08823` | `85dc4b4db4a6cf14` | gives and withdraws a permission | SG |
| DAS | `scripts/deploy_assert.py` | 99 | 4,123 | 5 | 0 | 15-Jul-2026 | `a9bde5f8` | `c38e1909b9ab53af` | checks of the database and files after a deploy | HD |
| DPF | `scripts/deploy_preflight.py` | 173 | 7,595 | 7 | 0 | 29-Jun-2026 | `4ac7c4ca` | `2552205acb4683c5` | checks before a push, on the PC | HD |

- FI-S002 FACT: these are the files that the index entry A17 names: 22 under `deploy/`, the two package lists, DEP and six under `scripts/` (Appendix A). All 31 were read in full for this STUDY.
- FI-S003 FACT: seven more files under `deploy/` belong to other topics and are read at the interface only: `deploy/cron/trading-system.cron` (A16), `deploy/resume.sh` (A13), `deploy/systemd/alert-watcher.service` (A14), `deploy/systemd/trading-watchman.service` (A15), and `deploy/token_watcher.sh`, `deploy/zerodha_morning.bat` and `deploy/zerodha_morning.ps1` (A04).
- FI-S004 FACT, committed file modes: of the 31 files four are executable (100755): CGD, RQC, ICP and DPF. All the others are 100644, among them the hooks, MHG and INS. Git's own rule for a hook is that it must be executable, so an installed copy needs that mode set by hand (POST L18 names the command for itself).

## 2. Files of other topics: the fragments read and why (question 9)

- FI-S010 FACT: the UL, HD, SG and DK files cite 49 files that other topics own. No file changes its owner (D-70). "Lines cited" joins the line ranges that those four files cite (ranges with at most eight lines between them are joined). Owners are those of the index and its Appendix A.

| File | Length | Blob | Owner | Lines cited | Why it matters for A17 | Main statements |
|---|---|---|---|---|---|---|
| `main.py` | 4293 | `445fb0d8` | A01 | L3987, L4073-4080 | where the web server is started (its package), what a stop signal does, the address of `/health` | UL-S011, S019, S051; DK-S001, S008 |
| `utils/startup_checks.py` | 1692 | `61ff6767` | A01 | L506-573, L1309-1350, L1630-1642 | the start check of one package version against REQ; the clock check | DK-S007, S054 |
| `utils/instance_lock.py` | 257 | `f73345ed` | A01 | named, no line cited | the lock against a second trading process (named) | UL-S017 |
| `core/time_authority.py` | 395 | `a29c4f07` | A01 | named, no line cited | the fixed distance from UTC (named) | DK-S050 |
| `scripts/check_tz.sh` | 50 | `64afd9e7` | A01 | named, no line cited | run by DPF for display only (named) | HD-S051, S060; DK-S055 |
| `scripts/ist_now.sh` | 39 | `32a5d192` | A01 | named, no line cited | the operator's clock (named) | HD-S060; DK-S055 |
| `.env.example` | not opened | — | A02 | named, no line cited | not opened; its use by SSC and its counts from A02's records | HD-S045; DK-S022 |
| `config/accounts.csv` | not opened | — | A02 | named, no line cited | not opened; named in the watched list | SG-S031 |
| `config/security.yaml` | 155 | `db5a2867` | A02 | L8, L30-69, L108-112, L121-149 | the input of SMN, CPG and RCP: limits, watched files, allowed `sudo` commands, copy rules (key values that identify a key or an address not copied) | SG-S002, S003, S011, S017, S018, S025, S026, S027, S031, S052, S084, U04 |
| `config/system_config.yaml` | 753 | `bf742ae5` | A02 | L328-335, L381, L466 | the webhook's address and port; the least free disk space | UL-S038; SG-S027; DK-S014, S047 |
| `core/config_loader.py` | 2516 | `8635bca7` | A02 | L49-52 | imports two pinned packages | DK-S001 |
| `strategies/loader.py` | 213 | `99e83b19` | A02 | L17 | imports a pinned package | DK-S001 |
| `strategies/schema.py` | 375 | `22530161` | A02 | L17-18 | imports a pinned package | DK-S001 |
| `core/state_store.py` | 3355 | `11866117` | A03 | L37-67 | the schema version that DAS reads | HD-S056 |
| `scripts/output_retention.py` | 315 | `e11baf33` | A03 | L67 | leaves the monitor's state file alone | SG-S040 |
| `deploy/token_watcher.sh` | 191 | `000a3769` | A04 | L57, L74-91, L125-191 | what TKV starts: the names it takes over, the start of the trading unit, end codes | UL-S004, S014, S021; SG-S031 |
| `deploy/zerodha_morning.ps1` | 103 | `0ccce295` | A04 | named, no line cited | calls no A17 file (named) | HD-S060 |
| `broker/zerodha_adapter.py` | 2520 | `0c85d2d2` | A04 | L109 | imports the broker package when loaded | DK-S001 |
| `scripts/auto_refresh_token.py` | 420 | `57c71f49` | A04 | L87 | imports the one-time-code package | DK-S001 |
| `data/live_feed.py` | 790 | `10ebd00e` | A05 | L18 | imports the broker package when loaded | DK-S001 |
| `signals/webhook_receiver.py` | 1207 | `0f15a0ab` | A06 | L52-53 | imports the web and duplicate-check packages | DK-S001 |
| `alerts/telegram_notifier.py` | 914 | `21af5745` | A14 | L44 | the sender that SMN, CPG and ASK use; imports `requests` | DK-S001 |
| `deploy/systemd/alert-watcher.service` | 45 | `5ebf7bc2` | A14 | L5-10 | one of the other units; its own text on the restart loop | UL-S057 |
| `core/logger.py` | 472 | `8b79114a` | A15 | L391-395 | which log files the program itself turns over, next to LRT | UL-S041 |
| `ops/control_tower/aggregator.py` | 323 | `ab479cea` | A15 | L40, L54-91 | reads the last-run file of SMN | SG-S070 |
| `ops_dashboard/backend/config/gui_config.yaml` | 109 | `e33333dd` | A15 | L43-44 | the dashboard's address of `/health` | UL-S051 |
| `ops_dashboard/backend/requirements.txt` | 14 | `2daa3958` | A15 | named, no line cited | the dashboard's own package list | DK-S006 |
| `ops_dashboard/deployment/INSTALL.md` | 181 | `7ec57de0` | A15 | L13-20 | the dashboard's own environment and route | DK-S006, S049 |
| `scripts/capture_metrics_baseline.py` | 359 | `e926cc4a` | A15 | L69-113 | imports a package that no list holds | DK-S002 |
| `scripts/healthcheck_server.py` | 326 | `c094b5eb` | A15 | L24, L301, L315 | the second `/health` server, against UPT | UL-S051; DK-S001 |
| `scripts/system_manager.py` | 1355 | `04e776e6` | A15 | L756, L780-790, L801-880, L1045-1073, L1114-1160 | reads the copy record, counts audit rules, checks the deployed tree | HD-S024; SG-S040, S068, S070, S071 |
| `config/cron_registry.yaml` | 767 | `42ff6381` | A16 | L8-21, L33, L48 | the lines on the log folder and retention next to LRT | UL-S043; DK-S013 |
| `core/cron_registry.py` | 314 | `0f804da5` | A16 | L31 | imports a pinned package | DK-S001 |
| `deploy/cron/trading-system.cron` | 151 | `f8399b40` | A16 | named, no line cited | holds none of the lines that TRD describes | HD-S067 |
| `scripts/cron_officer.py` | 952 | `40532012` | A16 | L74-79 | the age of the monitor's state file | SG-S070 |
| `scripts/cron_watchdog.py` | 77 | `adb771fa` | A16 | L22 | what CWS starts | UL-S004 |
| `scripts/preflight/checks/engine.py` | 339 | `117a81a6` | A20 | L29-30 | asks `/health` | UL-S051 |
| `scripts/preflight/checks/security.py` | 135 | `b6e8122c` | A20 | L17, L54-83 | the age of the state file; the switch of the copy protection | SG-S070, S073 |
| `scripts/preflight/checks/services.py` | 94 | `f73a2630` | A20 | L13-14, L31-46, L71-74 | the state of six services; the start of a stopped one | SG-S073 |
| `scripts/preflight/checks/vm_health.py` | 147 | `6f0098c6` | A20 | L47 | imports a package that no list holds | DK-S002 |
| `scripts/premarket_healthcheck.py` | 252 | `c81fc21e` | A20 | L122 | the same, in the older program | DK-S002 |
| `scripts/test_webhook.py` | 13 | `048ac3c0` | A19 | L2 | imports the web package | DK-S001 |
| `capital/kill_switch.py` | 2151 | `3eb2ece0` | A13 | named, no line cited | changed between the last recorded deployment and the baseline (named) | HD-S075 |
| `deploy/resume.sh` | 41 | `7954c2d8` | A13 | named, no line cited | the way of clearing a HALT that the unit's comment does not name (named) | UL-S011 |
| `orders/mis_autosquareoff.py` | 1324 | `d654fd9a` | A12 | named, no line cited | changed between the last recorded deployment and the baseline (named) | HD-S075 |
| `orders/order_reconciler.py` | 4621 | `beef3e15` | A12 | named, no line cited | changed between the last recorded deployment and the baseline (named) | HD-S075 |
| `.gitignore` | 96 | `b9b49fc3` | no topic (index, rule 11) | L35-39 | why the instrument file is no longer tracked | HD-S028 |
| `scripts/zerodha_login.py` | 288 | `ff6e8745` | A04 | L36 | loads `.env` without naming a path | DK-S026 |
| `scripts/refresh_instruments.py` | 446 | `2002a24b` | A05 | L45 | loads `.env` without naming a path | DK-S026 |

- FI-S011 FACT, the meeting points with the topics that ChatGPT's question 9 names:

| Topic | What meets | Statements |
|---|---|---|
| A04 token tooling | TKV starts A04's script as root; the script loads `.env` for its messages and starts TSV; the token job needs a package of REQ | UL-S020 to UL-S023, DK-S001 |
| A13 recovery | `deploy/resume.sh` and the end codes 3, 4 and 5, which TSV excepts from a restart | UL-S013, UL-S014 |
| A14 alerts | the notifier and the alert files that SMN, CPG and ASK use; the alert watcher's unit, which INS installs | UL-S033, SG-S027, SG-S057 |
| A15 reports and dashboard | who reads the monitor's results; the watchman's and the dashboard's units; the second `/health` server | SG-S070, SG-S071, UL-S051 |
| A16 scheduler | POST puts the crontab in place; PRE compares it; CWS and CWT start the watchdog | HD-S020 to HD-S024, HD-S016, HD-S017, UL-S030 |
| A20 preflight | asks the state of six services, the age of the monitor's file and the switch of the copy protection; may start a service | SG-S070, SG-S073 |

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
| `tests/unit/test_control_tower_phase1a.py` | 9 | the reader of the last-run file (A15) |
| `tests/unit/test_deploy_assert.py` | 3 | DAS with three small databases |
| `tests/unit/test_t4_deploy_preflight.py` | 9 | DPF, `check_tz.sh`, `ist_now.sh` |
| `tests/unit/test_secret_scan.py` | 15 | patterns and exceptions of SSC |
| `tests/unit/test_fix065_market_hours_guard.py` | 10 | MHG and its use in PRE |
| `tests/unit/test_fix136_batch9.py` | 39 | the start check of the package version, among other things |
| `tests/unit/test_system_manager_deployed_tree.py` | 11 | whether the running folder equals the commit (A15) |

- FI-S021 FACT: no test of the baseline names INS, LRT, UPT, ICP, JAIL, SSHD, AUD, ASK, DEP or the AI-tool files. The hooks POST and PCM are not run by any test; MHG is tested by its text and by its decision for given times (HD-S013).

## 4. Not opened, and the runtime limit

- FI-S030 FACT: not opened (D-07): `config/accounts.csv`, every `.env` file, `*.local.yaml`, the broker token file. Legacy texts whose subject is the exposure of a credential are not used as a source for this topic; only what they say about the state of a service, a setting or a file's rights is cited.
- FI-S031 FACT: the baseline holds no copy of an installed unit, hook, crontab, firewall rule, log-in setting or package list from the machine, no journal, no audit record and no state file of the monitor.
- FI-U01 UNKNOWN / NOT ESTABLISHED: therefore, what was installed, enabled and running at the baseline, with which text and version; when A17's programs ran and with what result. Statements of legacy texts about these are HISTORICAL.

## 5. Legacy texts that state an intent (the AUDIT compares them)

- FI-S040 FACT: 173 of the 474 files under `docs/` name a unit, a hook, a part of `deploy/`, the package list, DEP, the monitor or one of the services (text search of 23-Dec-2026). The ones that state an intent or a rule:

| Subject | Texts |
|---|---|
| how a deploy runs, what it changes | headers of POST, PRE, MHG, DPF; `docs/chatgpt_project_clarification.md` L380-396; `docs/campaign_practices.md` L1572-1674; `docs/ops/offmarket_deploy_plan_03jul2026.md`; `docs/decisions/RUNBOOK_e4_w10_deploy.md`; SMAP L388-393, L424-427 |
| when a push is forbidden | MHG L1-20; `docs/ops/offmarket_deploy_plan_03jul2026.md` L18, L49; `docs/chatgpt_project_clarification.md` L391-393 |
| first set-up and rebuild | DEP; `docs/06_deployment_guide.md`; `docs/disaster_recovery.md` L185-243; `docs/web_claude/05_deployment/` |
| units and their restart rules | comments in TSV, SEV and TKV; `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L100-171, L246-250, L334-348; SMAP L655-665; `docs/audit/integrity_audit_2026.md` L3095-3130 |
| firewall and the webhook's port | INS L34-47; `config/system_config.yaml` L328-335; DEP L298-403; SMAP L1365 |
| log rotation | LRT L1-12; SMAP L420-421; `docs/architectural_audit_2026-06-01.md` L453-459; `docs/chatgpt_project_clarification.md` L368 |
| security monitor and copy protection | SMN L1-50; `config/security.yaml`; CPG L1-33; SMAP L697-730, L1770-1824; `docs/audit/alert_stream_fixes_26jul2026.md` |
| log-in and ban settings | headers of SSHD and JAIL; `docs/audit/integrity_audit_2026.md` L4297-4301 |
| no encryption of the database and of `.env` | `docs/web_claude/00_source_documents/locked_decisions.yaml` L196-205, L395-396; `docs/web_claude/00_source_documents/v2_design_spec.md` L72 |
| secrets kept out of the repository | PCM; SSC L1-60; `docs/web_claude/00_source_documents/v2_design_spec.md` L294-295 |
| packages | headers of REQ and RQD; `docs/web_claude/05_deployment/fixes/fix4_requirements_split.txt`; `docs/campaign_practices.md` L1135-1151 |
| the gate after a deploy | DAS L1-24; `docs/monitoring_prevention_checklist.md` L36-38; `docs/audit/monitoring_hardening_15jul2026.md` L126-129 |
| clock and time zone | DEP L243-294; `scripts/check_tz.sh` L1-20; `PATHS.md` L222-229; `docs/06_deployment_guide.md` L27 |
| the AI tools' limits on the machine | TCA, TRD; `docs/disaster_recovery.md` L225-231; `docs/GEMINI.md` |

- FI-S041 FACT, texts that do not agree with each other (left to the AUDIT): the Python version (DK-S011); the closed time for a push (HD-S014, HD-S053, HD-S074); what DAS checks (HD-S056); who installs the crontab (HD-S067, DK-S044); whether the log rotation rotates (UL-S041, UL-S042); the webhook's address (DK-S047); the state of the units after a set-up (DK-S043).

## 6. Points for the AUDIT

- FI-P01: 173 texts name parts of this topic; the AUDIT chooses its intent sources from the table above and names the ones it leaves out.
- FI-P02: executable modes that are not kept in git for files that must be executable when installed (FI-S004).
