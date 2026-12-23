# A17 evidence: source file inventory, interfaces, tests and intent-source pointers

**Status:** DRAFT — evidence for the A17 STUDY. ChatGPT's review is recorded in the Topic Completion Register, entry A17.
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A17 opening commit was verified (D-70; the A17 STUDY, section 1.4). The tables of sections 1 to 3 were made by read-only counting scripts; "Lines cited" and "Main statements" of section 2 come from the citations of the other evidence files. Corrected on 24-Dec-2026 after the check by three independent helpers (the A17 STUDY, section 1.5).
**Purpose and scope:** The 31 files that the Master System Investigation Index gives to A17, with sizes from tool output; the files of other topics whose fragments the A17 evidence reads, with owner and reason; the tests as pointers to intent; the files not opened and the runtime-evidence limit; and the legacy texts that speak about deployment, environment, security controls and dependencies. The AUDIT compares them with the code; nothing is judged here.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with grep, sed, awk, counting scripts that read the files as text, and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no machine, broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A17 STUDY (`A17_STUDY_2026-12-23.md`); the other A17 evidence files; the Decision Register, D-07, D-12, D-21, D-25 and D-70; the Master System Investigation Index, entry A17 and Appendix A.

## 0. Conventions

- Labels, statement prefixes, file abbreviations and the placeholders `PROJ`, `VENV` and `ACCT` are those of the UL file, section 0. S is a statement, U an UNKNOWN, P a point for the AUDIT.
- A blob is the first 8 characters of the git blob ID, a SHA-256 value its first 16. All lines are at `970aabf3`.

## 1. The 31 files of A17 (question 1)

- FI-S001 FACT: counted by a read-only script on 23-Dec-2026: newline characters, bytes and, for Python, functions with methods and classes from the syntax tree of the text. Totals: @@NF@@ files, @@TL@@ lines, @@TB@@ bytes, @@TD@@ definitions, @@TC@@ classes. "Last change" is the date of the last commit that touched the file, by `git log`.

| Short name | File | Lines | Bytes | defs | classes | Last change | Blob | SHA-256 (16) | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
@@T1@@

- FI-S002 FACT: these are the files that the index entry A17 names: 22 under `deploy/`, the two package lists, DEP and six under `scripts/` (Appendix A). All 31 were read in full for this STUDY.
- FI-S003 FACT: seven more files under `deploy/` belong to other topics and are read at the interface only: `deploy/cron/trading-system.cron` (A16), `deploy/resume.sh` (A13), `deploy/systemd/alert-watcher.service` (A14), `deploy/systemd/trading-watchman.service` (A15), and `deploy/token_watcher.sh`, `deploy/zerodha_morning.bat` and `deploy/zerodha_morning.ps1` (A04).
- FI-S004 FACT, committed file modes: of the 31 files four are executable (100755): CGD, RQC, ICP and DPF. All the others are 100644, among them the hooks, MHG and INS. Git's own rule for a hook is that it must be executable, so an installed copy needs that mode set by hand (POST L18 names the command for itself).

## 2. Files of other topics: the fragments read and why (question 9)

- FI-S010 FACT: the table lists @@NI@@ files: those of other topics that the UL, HD, SG and DK files cite, that A17's programs run or import, or that act on A17's units, and one file of no topic (`.gitignore`; index rule 11). Legacy texts (`docs/`, `README.md`, `PATHS.md`, `UNPUSHED_LEDGER.md`) and tests (section 3) are not in it. No file changes its owner (D-70). "Lines cited" joins the line ranges that the four files or FI-S011 cite (ranges with at most eight lines between them are joined). Owners are those of the index and its Appendix A.

| File | Length | Blob | Owner | Lines cited | Why it matters for A17 | Main statements |
|---|---|---|---|---|---|---|
@@T2@@

- FI-S011 FACT, the meeting points with the topics that ChatGPT's question 9 names:

| Topic | What meets | Statements |
|---|---|---|
| A04 token tooling | TKV starts A04's script as root; the script loads `.env` for its messages and starts TSV; the token job needs a package of REQ; two morning files on the PC ask the machine over `ssh` whether TSV is active (`deploy/zerodha_morning.bat` L71, `deploy/zerodha_morning.ps1` L81) | UL-S020 to UL-S023, DK-S001 |
| A05 market data | a push set its instrument file back to the committed text until `2b4d976` (21-Jun-2026) | HD-S028 |
| A13 recovery | `deploy/resume.sh`, which stops, resets and starts TSV with `sudo` (L25-26, L38), and the end codes 3, 4 and 5, which TSV excepts from a restart | UL-S013, UL-S014 |
| A14 alerts | the notifier and the alert files that SMN, CPG and ASK use; the alert watcher's unit, which INS installs; DAS warns when the alert watcher's marker of a failed mail exists | UL-S033, SG-S027, SG-S057, HD-S056 |
| A15 reports and dashboard | who reads the monitor's results; the evening check of the running folder against the commit; the watchman's and the dashboard's units; the second `/health` server; the liveness job, which asks for the state of TSV every five minutes from 09 to 15 h on weekdays (`scripts/liveness_probe.py` L82, L211-216; `config/cron_registry.yaml` L346-358); the dashboard, which asks for the state of six units, four of them A17's (`ops_dashboard/backend/readers/host_reader.py` L29-54; `ops_dashboard/backend/config/gui_config.yaml` L53-59) | SG-S070, SG-S071, HD-S024, UL-S051 |
| A16 scheduler | POST puts the crontab in place; PRE compares it; POST, PRE and PCM run A16's crontab generator; CWS and CWT start the watchdog | HD-S020 to HD-S024, HD-S016, HD-S017, UL-S030 |
| A20 preflight | asks the state of six supporting services before the market and of TSV at 09:14 (this one it never starts), the age of the monitor's file, the switch and the closed hours of the copy protection; may start a supporting service | SG-S070, SG-S073 |

## 3. Tests as pointers to intent

- FI-S020 FACT: test files that speak about A17's files; found by name, read where a statement cites them; none was run. The tests are A19's.

| Test file | Test functions | What it is about |
|---|---|---|
@@T3@@

- FI-S021 FACT: no test of the baseline names INS, LRT, UPT, CGD, ICP, JAIL, SSHD, AUD, ASK, DEP or the AI-tool files, and none reads one of the five unit files, REQ or RQD of the baseline (the test of the package version makes its own list). The hooks POST, PRE and PCM are not run by any test: PRE and POST are read as text (does the hook call MHG?), and one test repeats POST's step `git checkout -f` in a folder of its own. MHG is run with given times.

## 4. Not opened, and the runtime limit

- FI-S030 FACT: not opened (D-07): `config/accounts.csv`, every `.env` file, `*.local.yaml`, the broker token file. Legacy texts whose subject is the exposure of a credential are not used as a source for this topic; only what they say about the state of a service, a setting or a file's rights is cited.
- FI-S031 FACT: the baseline holds no file taken from the machine: no installed unit, hook, crontab, firewall rule, log-in setting or package list, no journal, no audit record and no state file of the monitor. One text quotes the machine's crontab of 18-May-2026, eight lines (`docs/archive/CRON_FIX_2026_05_18.md` L49-77; HISTORICAL; A16 SI-S050).
- FI-S032 HISTORICAL, the project's older technical records of the legacy system (`00_EXISTING_LEGACY_TECHNICAL_RECORDS/`; D-12, D-21): the checks of these records by A01 to A04 left the passages on units, hook, log rotation and the machine's time zone with A17 (A01's check L60, L102-105, L110, L197, L201, L214, L221-222; A02's L273, L322-323; A03's L287-288, L376, L413; A04's L203-204, L224, L227, L252). Compared with the baseline for this STUDY, they fit it except in two points. (a) Record 03 L39 and record 03A L90 say that `gui-dashboard.service` "exists only on the machine — there is no file for it anywhere in the tree"; the baseline has `ops_dashboard/deployment/gui-dashboard.service` (UL-S001). (b) Record 03 L32 calls "the file's own comment in the unit" the only declaration that `.env` is needed; the unit has the setting without a comment (TSV L13), and DEP L110-141 declares it too (DK-S045). The question of A01's check (L103), "3 4" in program comments against "3 4 5" in the unit, is answered by UL-S013. What the records say of installed files was read from a TESTING machine on 17-Sep-2026 (UL-S061); of the production machine they hold nothing. The correction itself belongs to the RECONCILED TOPIC RECORD (Document 08, section 9).
- FI-U01 UNKNOWN / NOT ESTABLISHED: therefore, what was installed, enabled and running at the baseline, with which text and version; when A17's programs ran and with what result. Statements of legacy texts about these are HISTORICAL.

## 5. Legacy texts that state an intent (the AUDIT compares them)

- FI-S040 FACT: 156 of the 474 files under `docs/` name a unit, a hook, a part of `deploy/`, a package list, DEP or a program of A17. The search of 24-Dec-2026 used these words: `deploy/`, `DEPLOYMENT.md`, `requirements.txt`, `requirements-dev`, `post-receive`, `pre-receive`, `pre-commit`, `trading-system.service`, `token-watcher`, `security-watcher`, `cron-watchdog`, `security_monitor`, `approve_ssh_keys`, `copy_gate`, `request_copy`, `request-copy`, `copy-guard`, `deploy_assert`, `deploy_preflight`, `logrotate`. The text of the three `.docx` files is packed and is not in the count; two of them were read for this table. The ones that state an intent or a rule:

| Subject | Texts |
|---|---|
| how a deploy runs, what it changes | headers of POST, PRE, MHG, DPF; `docs/chatgpt_project_clarification.md` L380-396; `docs/campaign_practices.md` L1569-1708 (the standing rules of August 2026); `README.md` L16-22; `PATHS.md` L636-655; `docs/audit/HANDOFF_30-Aug-2026_night.md` L49-58; `docs/audit/flip_push_plan_04aug2026.md` L190-216; `docs/ops/offmarket_deploy_plan_03jul2026.md`; `docs/web_claude/06_live_operations/monday_commands_runbook.docx` (both sides must show the same commit); `docs/decisions/RUNBOOK_e4_w10_deploy.md`; SMAP L388-393, L424-427 |
| when a push is forbidden | `docs/web_claude/06_live_operations/monday_paper_playbook.docx`, to which DEP L205 points (April 2026: "Do not push code during market hours. Not even a comment fix."); MHG L1-20; `README.md` L18-22; `docs/campaign_practices.md` L1693-1695 (no push before 18:15 and only with a flat book); `docs/DEPLOY_CALENDAR_28-JUL_TO_04-AUG.txt` L942-954; `docs/phase_c_cutover_runbook.md` L14-15; `docs/ops/offmarket_deploy_plan_03jul2026.md` L18, L46-53; `docs/chatgpt_project_clarification.md` L391-393 |
| first set-up and rebuild | DEP; `docs/06_deployment_guide.md`; `docs/disaster_recovery.md` L185-227; `docs/web_claude/05_deployment/` |
| units and their restart rules | comments in TSV, SEV and TKV; `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L100-171, L246-250, L334-348; SMAP L655-665; `docs/audit/integrity_audit_2026.md` L3095-3130 |
| firewall and the webhook's port | INS L34-47; `config/system_config.yaml` L328-335; DEP L298-403; SMAP L1365; `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L16, L44-72, L309-313 (the provider's own list of open ports); `docs/crash_test_info_04jun2026.md` L326, L744-750, L818; `docs/audit/audit_b_phase9_ops_phase10_security_16jul2026.md` L132-151; `PATHS.md` L262-263 |
| log rotation | LRT L1-12; SMAP L519-522, L1367; `docs/locked_decisions.yaml` L1965-1971 (TG8), L2145-2151 (AW8); `docs/architectural_audit_2026-06-01.md` L453-459; `docs/chatgpt_project_clarification.md` L368 |
| security monitor and copy protection | SMN L1-50; `config/security.yaml`; CPG L1-33; SMAP L697-730, L1770-1824; `docs/audit/alert_stream_fixes_26jul2026.md` |
| log-in and ban settings | headers of SSHD and JAIL; `docs/audit/integrity_audit_2026.md` L4297-4301; `docs/audit/operator_backup_and_ssh_27jul2026.md` L91-141 and `docs/decisions/ACTIONS_not_decisions.md` L17 (closing port 22 to all but a private network: planned, then refused on 27-Jul-2026) |
| no encryption of the database and of `.env` | `docs/locked_decisions.yaml` L195-205, L419-422 (the same texts in its older copy, `docs/web_claude/00_source_documents/locked_decisions.yaml` L196-205, L395-396); `docs/web_claude/00_source_documents/v2_design_spec.md` L72 |
| secrets kept out of the repository | PCM; SSC L1-60; `docs/web_claude/00_source_documents/v2_design_spec.md` L294-295 |
| packages | headers of REQ and RQD; `docs/web_claude/05_deployment/fixes/fix4_requirements_split.txt`; `docs/campaign_practices.md` L1135-1151 |
| the gate after a deploy | DAS L1-24; `docs/monitoring_prevention_checklist.md` L36-38; `docs/audit/monitoring_hardening_15jul2026.md` L126-129 |
| clock and time zone | DEP L243-294; `scripts/check_tz.sh` L1-20; `PATHS.md` L219-226; `docs/06_deployment_guide.md` L27 |
| the AI tools' limits on the machine | TCA, TRD; SMAP L411-421; `docs/disaster_recovery.md` L219-225; `docs/expected_alarms.md` L219-245; `docs/GEMINI.md` |

- FI-S041 FACT, nine subjects on which texts do not agree with each other (left to the AUDIT): the Python version (DK-S011); the closed time for a push (HD-S014, HD-S053, HD-S074); what DAS checks (HD-S056); who installs the crontab (HD-S067, DK-S044); whether the log rotation rotates (UL-S041, UL-S042); the webhook's address (DK-S047); the state of the units after a set-up (DK-S043); the firewall tool (UL-S039); the end codes that are not restarted, "3 4" or "3 4 5" (UL-S013).

## 6. Points for the AUDIT

- FI-P01: 156 texts name parts of this topic; the AUDIT chooses its intent sources from the table above and names the ones it leaves out.
- FI-P02: executable modes that are not kept in git for files that must be executable when installed (FI-S004).
- FI-P03: two passages of the project's older technical records that the baseline contradicts (FI-S032).
