# A17 evidence: packages, Python version, environment names, the deployment guide and the clock

**Status:** DRAFT — evidence for the A17 STUDY. ChatGPT's review is recorded in the Topic Completion Register, entry A17.
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A17 opening commit was verified (D-70; the A17 STUDY, section 1.4).
**Purpose and scope:** The facts, with file and line references, of the declared Python packages and who imports them, the Python version and the system programs that the files need, the names of the environment variables that A17's files use, the guide `DEPLOYMENT.md`, and the settings of clock and time zone. Statement IDs DK-S001 onward. Units are in the UL file, hooks and routes in the HD file, security files in the SG file.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with grep, sed, awk and scripts that read the files as text; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no machine, broker, scanner, webhook or other endpoint was contacted. External manuals, read on 23-Dec-2026, are named where a statement uses them (section 6).
**Related documents:** the A17 STUDY (`A17_STUDY_2026-12-23.md`); the other A17 evidence files; A02's approved records on environment variables; the Decision Register, D-07, D-21 and D-70; the Master System Investigation Index, entry A17.

## 0. Conventions

- Labels, statement prefixes, file abbreviations and the placeholders `PROJ`, `VENV` and `ACCT` are those of the UL file, section 0. S is a statement, U an UNKNOWN, P a point for the AUDIT.
- **Import count:** a script read every `.py` file of the plain copy as a syntax tree and listed each `import` of a package that is neither in Python itself nor in the project. "Main system" below means all `.py` files outside `tests/`, `ops_dashboard/` and other test folders. Nothing was imported.
- **Boundary (D-70):** the dashboard's own package list `ops_dashboard/backend/requirements.txt` and its installation text are A15's; `.env.example` and the registers of settings are A02's. Values of environment variables are out of scope; names only (D-07).

## 1. Declared packages (question 6)

- DK-S001 FACT, REQ: ten packages, each with one exact version. Its header says: "pinned runtime dependencies. Update pins after each venv rebuild; record exact versions from `pip freeze`" (L1-3).

| Package | Version | Reason written beside it | Imported by the main system |
|---|---|---|---|
| pyyaml | 6.0.3 | reading of all YAML files | 30 places in 24 files, among them the settings loader (`core/config_loader.py` L49) and the webhook receiver (L51) |
| pydantic | 2.13.0 | strict checking of settings | `core/config_loader.py` L52, `core/cron_registry.py` L31, `strategies/loader.py` L17, `strategies/schema.py` L17-18 |
| kiteconnect | 5.1.0 | "DO NOT upgrade without full regression test" | 16 places in 14 files; at load time `broker/zerodha_adapter.py` L109 and `data/live_feed.py` L18 |
| requests | 2.33.1 | direct use in three named files | 11 places in 9 files, among them `alerts/telegram_notifier.py` L44 |
| flask | 3.1.3 | webhook server | `signals/webhook_receiver.py` L53, `scripts/healthcheck_server.py` L24, `scripts/test_webhook.py` L2 |
| cachetools | 7.1.1 | duplicate check of webhooks | `signals/webhook_receiver.py` L52 |
| waitress | 3.0.2 | production web server | `main.py` L3987, `scripts/healthcheck_server.py` L315 |
| openpyxl | 3.1.5 | spreadsheet reports | `reports/` (three files), `deploy/hooks/secret_scan.py` L142 |
| python-dotenv | 1.2.2 | loading of `.env` | 22 scripts (A02's F-15) |
| pyotp | 2.9.0 | one-time codes for the token job | `scripts/auto_refresh_token.py` L87 |

- DK-S002 FACT: every one of the ten is used, and none stands twice; RQD takes them over by naming the file and repeats none. Two more packages are imported and stand in no list, `ntplib` and `psutil` (`scripts/premarket_healthcheck.py` L122, `scripts/preflight/checks/vm_health.py` L47; `scripts/capture_metrics_baseline.py` L69-113). Each import is inside a `try`; without the package the check is skipped or the value is missing.
- DK-S003 HISTORICAL: `docs/approvals/preflight/21-Jun-2026/AUTHENTIC/README.md` L25 says that `ntplib` was not installed on the machine, so the clock check of the preflight was skipped there; `docs/SYSTEM_MAP.md` L306 says that `psutil` was absent.
- DK-S004 FACT: the lists hold only the packages that the project names itself. The packages that those bring with them are not listed, there are no checksums, and no lock file of any tool exists. Two installations of the same list at different times can therefore differ in the packages below the first level.
- DK-S005 FACT, RQD: takes REQ and adds `pytest` 9.0.3 and `pytest-cov` 7.1.0, "PINNED AND CAPPED", because an open lower limit once brought another version unseen (header, 03-Aug-2026). It says "Production VMs should NOT install this file".
- DK-S006 FACT: the dashboard has its own list and its own environment (`ops_dashboard/backend/requirements.txt`, `ops_dashboard/deployment/INSTALL.md` L13-20, A15). Five of its six versions equal REQ's; the sixth is `pytest` 8.3.4, which is not RQD's version and is in the list that is installed on the machine.
- DK-S007 FACT, the one check at the start of the trading program: `utils/startup_checks.py` L1309-1350 reads REQ and compares the installed version of `kiteconnect` only; a difference or a missing package stops the start (L1625-1628). If REQ is missing or has no such line the check passes (L1319-1335). The other nine packages are compared nowhere, neither at the start nor after a deploy (HD-S032).
- DK-S008 INTERPRETATION, where a missing package would show: `pyyaml`, `pydantic`, `flask`, `cachetools`, `requests` and `kiteconnect` are imported when the trading program loads its modules, so it would not start; `waitress` is imported only when the web server is built (`main.py` L3987), `pyotp` only when the token job runs. This is the pattern of the event of 27-Apr-2026 (HD-S031).

## 2. Python, system and machine (questions 5 and 6)

- DK-S010 FACT: no file that a program reads states the Python version: REQ, RQD and the units name none, and the baseline has no `pyproject.toml`, `setup.py`, `setup.cfg`, `.python-version` or similar file. The units and the crontab name the folder of the environment, `VENV`, and no file says how that environment is built except the guides below.
- DK-S011 FACT, the guides disagree: 3.14.3 (`docs/web_claude/05_deployment/step2_vm_venv_and_first_run.txt` L14, L77-87, April 2026); 3.11 (`docs/06_deployment_guide.md` L26, L33; `docs/disaster_recovery.md` L192, L195, which also names Ubuntu 22.04, L190).
- DK-S012 HISTORICAL, the machine: Python 3.12.3, stated on 3 July 2026 after a check on the machine (`docs/SYSTEM_MAP.md` L316) and in `PATHS.md` L232 and `docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md` L221; 2 processors and 11 GiB of memory (the same line of SYSTEM_MAP). None of the three guides would build that environment.
- DK-S013 FACT: no file lists the system packages that the baseline's files call. By reading, A17's own files need: `git`, `bash`, `systemd`, `sudo`, `iptables` and `netfilter-persistent` (INS L40-47), `logrotate`, `cron`, `rsync`, `scp` and `sftp`, `ssh-keygen`, `ss`, `ps`, the audit tools (`auditctl`, `augenrules`, `ausearch`) and the ban service. Two guides list system packages (`docs/06_deployment_guide.md` L26; `docs/disaster_recovery.md` L192): Python with its environment package, `sqlite3` and, in the first only, `git`; none of the others stands in a list. The tool `sqlite3` is called by the nightly backup lines (`config/cron_registry.yaml` L33, L48; A03, A16), and no installer puts it on the machine. No file sets up a mail program either, to which cron hands the output that a line does not redirect (A16 SD-08). HISTORICAL: `docs/SYSTEM_MAP.md` L1821 says that the ban and audit services were installed by hand on 19-Jun-2026.
- DK-S014 FACT, room on disk: the trading program needs 2 GB free at its start (`config/system_config.yaml` L466, A02). The guides name "2 vCPU / 2 GB / 20 GB" as the least size (SYSTEM_MAP L306, HISTORICAL).

## 3. Names of environment variables at A17's files (question 7)

- DK-S020 FACT, names that A17's files set or read:

| File | Sets | Reads | Built-in value when absent |
|---|---|---|---|
| TSV | `PATH`, `PYTHONUNBUFFERED` | the file `PROJ/.env` | — |
| SEV | `PATH`, `PYTHONPATH` | the file `PROJ/.env` | — |
| TKV | `PROJECT_DIR`, `SLEEP_SEC` | — | — |
| CWS | — | — | — |
| INS | — | `PROJECT_DIR` | the project folder |
| PCM | — | `VENV_PY` | a search for a Python |
| PRE | — | `VENV_PY`, `CRON_BLAST_PCT`, `CRON_GUARD_DRYRUN` | see HD-S015 |
| CGD, RQC | `PYTHONPATH` for the program they start | — | — |
| CPG, RCP | — | `USER`, `LOGNAME`, `SSH_CONNECTION` | "?" or empty |
| DPF | — | `TRADING_VM` | the name of a host entry |
| SMN, ASK, DAS | — | none by name; the Telegram names through A14's `from_env` | no message |

- DK-S021 FACT: no file of A17 holds a value of a credential; TSV, SEV and DEP name the file `.env` and its place only. Whether a credential stands in another place was not looked for (D-07).
- DK-S022 FACT, from A02's approved records (F-14, F-15; A02 evidence on configuration files, section 5): `.env.example` names 20 keys; the main system reads environment variables in 57 places; 20 names that are read are not in the template; and `.env` reaches a process in three ways, by `EnvironmentFile=` in four units, by the shell in the crontab lines and by 22 `load_dotenv` calls, with different rules for quoting. A17 adds nothing to these counts. The four units are TSV and SEV and, outside A17, `alert-watcher.service` and `trading-watchman.service`.
- DK-S023 FACT, names in the guides against the code: DEP L113-115 names `ZERODHA_API_KEY_*`, `ZERODHA_API_SECRET_*`, `TELEGRAM_BOT_TOKEN`, `WEBHOOK_SECRET`, `ALERT_SMTP_PASSWORD` "etc". Of these `ALERT_SMTP_PASSWORD` is not in the template (A02). `docs/06_deployment_guide.md` L48-58 names a one-time-code name, `ZERODHA_TOTP_KEY`, that is not among the names which A02 found in the code (`ZERODHA_TOTP_…` with the account and `ZERODHA_TOTP_SECRET`).
- DK-S024 FACT: `TRADING_VM` is the only name that points at the machine from the PC side; its built-in value is the name of an entry in the operator's own SSH settings, which are not in the baseline.
- DK-S025 FACT, rights of `.env`: only guides speak of them, with `chmod 600` (DEP L128; `docs/06_deployment_guide.md`, below L58). No program sets or checks the rights. HISTORICAL: found as 600 on 5 and 14 July 2026 (`docs/audit/audit_05jul2026.md` L235; the forensics report L26).

- DK-S026 INTERPRETATION, how the pinned `python-dotenv` finds `.env` (the open library question of the A01 record, L446): the published package 1.2.2, read as text (section 6), searches without a given path from the folder of the calling file upwards; it takes the working folder only in an interactive session, under a debugger or in a frozen program. FACT: 20 of the 22 calls name the path; two do not, `scripts/zerodha_login.py` L36 and `scripts/refresh_instruments.py` L45. By this reading both find `PROJ/.env` from any working folder, unless a file of that name lies in `scripts/`. Whether 1.2.2 was installed is DK-U01; whether the file was there is DK-U04. The question itself stays with the A01 record.

## 4. The guide DEPLOYMENT.md (question 2)

- DK-S040 FACT, what it is: written in April 2026 for the first deploy ("F.1") and the trial of 21-Apr-2026, 403 lines, last changed on 16-Jul-2026 for two paths (67850b8). It calls itself "the single point of truth for the post-F.1 deploy story" (L4-5).
- DK-S041 FACT, what it covers: a comparison of the committed files with the machine before each copy (L39-62), copying of two units (L70-92), log rotation (L94-108), `.env` (L110-141), the crontab (L143-165), the first day of the paper trial (L169-203), a table for taking back (L209-222), the clock (L243-294) and a recommendation for a web server in front of the webhook (L298-403).
- DK-S042 FACT, what it does not name: the hooks, INS, the units of the token watcher, the security watcher, the watchdog, the watchman and the dashboard, the security files, the installation of packages, and the time zone. A reader of the "single point of truth" does not learn that a push replaces the running files and the crontab.
- DK-S043 FACT, sentences that no longer fit the files: the units "remain disabled and inactive" (L91) against INS, which enables them; starting on the arrival of the token "is NOT implemented" (L228) against TKV and its script; the token is copied by hand with the batch file named in L27 and L185-188 (A04), and the crontab now holds a token job (A04, A16); the service is started by hand (L189-193); the paper trial and `reports/daily_review` (L199), whose module the baseline no longer has under that name.
- DK-S044 FACT, the crontab: L150-159 replaces the whole crontab by hand from `/tmp`; POST does the same on each push since July 2026, but only when the committed file equals its source (HD-S020).
- DK-S045 FACT, a missing `.env`: L115-117 says that the service "will start but every broker/notify call fails with a cryptic `KeyError`". The unit names the file without the sign "-" (TSV L13). INTERPRETATION: the systemd manual gives the "-" the meaning "if the file does not exist, it will not be read and no error or warning message is logged" (section 6); without it a missing file is an error and the unit does not start. FACT: with the file present and a required name missing, the trading program ends in its start checks (A01; A02, `missing_secrets`).
- DK-S046 FACT, taking back (L209-222): for a unit "`git checkout HEAD~1 -- deploy/systemd/*`; redeploy", for the crontab the copy in `/tmp`, which a restart of the machine may clear. It has no line for the database, for packages or for a version of the program that has already raised the database version.
- DK-S047 FACT, the web server: L306-307 says that the trading program "binds to" the loopback address only. The committed settings bind to all interfaces (`config/system_config.yaml` L328, with its reason in L328-335), and INS opens the port in the firewall. No file of the baseline sets up Nginx or a certificate, and the guide's own last paragraph says that the layer "must" be added "before Week 2 of live trading" (L399-403). HISTORICAL: `docs/SYSTEM_MAP.md` L1365 says that on 5 July 2026 the firewall rule was narrowed to one source instead (UL-S060).
- DK-S048 FACT: it writes the machine's address and an account code out in full (not reproduced). The address was changed in the file three times between 2 May and 18 June 2026 (799480a, 97b8b23, 2f8d35c).
- DK-S049 FACT, other guides for the same purpose: `docs/06_deployment_guide.md` (first set-up), `docs/disaster_recovery.md` section 5 (rebuild), `docs/web_claude/05_deployment/` (April 2026), `ops_dashboard/deployment/INSTALL.md` (A15). None names another as the newer one except that DEP calls the April texts historical (L7-12).

## 5. Clock and time zone (question 5)

- DK-S050 FACT, the time of the program: `core/time_authority.py` gives the time as a fixed distance of 5 hours 30 minutes from UTC (A01). It needs neither the time-zone data nor the time zone of the machine. The log rotation, the journal, the crontab and the timer of the watchdog use the time zone of the machine.
- DK-S051 FACT: the time zone of the machine is set by one line of one guide (`docs/06_deployment_guide.md` L27, `timedatectl set-timezone Asia/Kolkata`). No installer sets it, and no program compares it at the baseline. The crontab's times and the watchdog's time of 19:30 are right only if it is set (A16 DG-S050 on the crontab's side). HISTORICAL: `docs/SYSTEM_MAP.md` L396 states that the machine runs on Indian time.
- DK-S052 FACT, setting of the clock: DEP L252-262 expects the service `systemd-timesyncd` and tells the operator to look at `timedatectl status`. No file installs or configures a time service.
- DK-S053 INTERPRETATION: for a machine with chrony the guide writes `makestep 1.0 -1` with the words "never step at runtime" and "`-1` as the second argument disables stepping after the initial sync" (L264-272). The chrony manual says the reverse: a negative number of updates "disables the limit" (section 6), so that chrony may set the clock in one step at any time when the difference is over one second. Whether chrony was installed is UNKNOWN; HISTORICAL texts speak of the clock as synchronised without naming the service (`PATHS.md` L229).
- DK-S054 FACT, checks of the clock: the trading program asks a public time server at its start; from 5 seconds it does not start, from 2 seconds it warns, and without an answer it goes on (`utils/startup_checks.py` L506-573, L1630-1642; A01). The preflight has another check with other limits that needs `ntplib` (DK-S002, DK-S003). DPF compares the clocks of the PC and the machine before a deploy (HD-S051). HISTORICAL: a difference of 0.07 seconds at the start of 15 July 2026 (`docs/audit/day_reconstruction_15jul2026.md` L64).
- DK-S055 FACT, the operator's PC: two small scripts, `scripts/ist_now.sh` and `scripts/check_tz.sh`, exist because the shell on the PC gave UTC when asked for Indian time (their headers; HD-S051). They are not run by a schedule.

## 6. External sources used for INTERPRETATION (read on 23-Dec-2026)

- systemd.exec(5), `EnvironmentFile=`: "optionally prefixed with "-", which indicates that if the file does not exist, it will not be read and no error or warning message is logged". The page read does not say in words what happens without the sign.
- python-dotenv 1.2.2, the published wheel (PyPI; SHA-256 `1d8214789a24de45…`), `dotenv/main.py` L332-380 and L382-430, read as text and not installed.
- chrony.conf(5), Ubuntu 24.04 manual page, `makestep`: "A negative value disables the limit."

## 7. UNKNOWN / NOT ESTABLISHED

- DK-U01: which packages and versions were installed in `VENV` and in the PC's environment at the baseline, below the first level above all.
- DK-U02: the Python version at the baseline; the last statement is of July 2026 (DK-S012).
- DK-U03: which time service ran on the machine and with which settings; the time zone of the machine at the baseline.
- DK-U04: which names `.env` held on the machine. HISTORICAL counts exist (24 names on 5 July 2026, `docs/audit/audit_05jul2026.md` L235).
- DK-U05: whether a web server or a tunnel stood before the webhook at the baseline (A06; A17's firewall rule, UL-S038).

## 8. Points for the AUDIT

- DK-P01: two Python versions in the three guides, neither of them the one that a later text gives for the machine, and no file that fixes it (DK-S010 to DK-S012).
- DK-P02: only one of ten package versions is ever checked, and no deploy step installs packages (DK-S007; HD-P04).
- DK-P03: two imported packages in no list, one of which decides whether a clock check marked CRITICAL runs (DK-S002, DK-S003).
- DK-P04: no lock file for the packages below the first level (DK-S004).
- DK-P05: the guide that calls itself the single point of truth (DK-S040 to DK-S049): out of date, incomplete, and contradicted by the settings on the webhook address.
- DK-P06: the guide's sentence on a missing `.env` (DK-S045).
- DK-P07: the guide's chrony line does the reverse of what it says (DK-S053).
- DK-P08: time zone of the machine set by a guide only and compared by nothing (DK-S051).
- DK-P09: the environment names of the guides against the code (DK-S023).
