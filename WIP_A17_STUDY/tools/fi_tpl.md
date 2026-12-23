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

- FI-S001 FACT: counted by a read-only script on 23-Dec-2026: newline characters, bytes and, for Python, functions with methods and classes from the syntax tree of the text. Totals: @@NF@@ files, @@TL@@ lines, @@TB@@ bytes, @@TD@@ definitions, @@TC@@ classes. "Last change" is the date of the last commit that touched the file, by `git log`.

| Short name | File | Lines | Bytes | defs | classes | Last change | Blob | SHA-256 (16) | What it is | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
@@T1@@

- FI-S002 FACT: these are the files that the index entry A17 names: 22 under `deploy/`, the two package lists, DEP and six under `scripts/` (Appendix A). All 31 were read in full for this STUDY.
- FI-S003 FACT: seven more files under `deploy/` belong to other topics and are read at the interface only: `deploy/cron/trading-system.cron` (A16), `deploy/resume.sh` (A13), `deploy/systemd/alert-watcher.service` (A14), `deploy/systemd/trading-watchman.service` (A15), and `deploy/token_watcher.sh`, `deploy/zerodha_morning.bat` and `deploy/zerodha_morning.ps1` (A04).
- FI-S004 FACT, committed file modes: of the 31 files four are executable (100755): CGD, RQC, ICP and DPF. All the others are 100644, among them the hooks, MHG and INS. Git's own rule for a hook is that it must be executable, so an installed copy needs that mode set by hand (POST L18 names the command for itself).

## 2. Files of other topics: the fragments read and why (question 9)

- FI-S010 FACT: the UL, HD, SG and DK files cite @@NI@@ files that other topics own. No file changes its owner (D-70). "Lines cited" joins the line ranges that those four files cite (ranges with at most eight lines between them are joined). Owners are those of the index and its Appendix A.

| File | Length | Blob | Owner | Lines cited | Why it matters for A17 | Main statements |
|---|---|---|---|---|---|---|
@@T2@@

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
@@T3@@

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
