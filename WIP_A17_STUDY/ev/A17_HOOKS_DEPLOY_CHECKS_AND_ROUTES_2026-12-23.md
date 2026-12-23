# A17 evidence: git hooks, deploy checks, deploy and rollback routes, and the AI-tool settings

**Status:** DRAFT — evidence for the A17 STUDY. ChatGPT's review is recorded in the Topic Completion Register, entry A17.
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A17 opening commit was verified (D-70; the A17 STUDY, section 1.4).
**Purpose and scope:** The facts, with file and line references, of the five files in `deploy/hooks/`, the two deploy scripts, the settings for an AI tool in `deploy/tools/claude/`, and every route by which the baseline's own files say that code, units, settings or packages reach the machine or are taken back. Statement IDs HD-S001 onward.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with grep, sed, awk and scripts that read the files as text, and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. No hook, script or command of the clone was run, imported, tested or installed, and no machine or other endpoint was contacted.
**Related documents:** the A17 STUDY (`A17_STUDY_2026-12-23.md`); the other A17 evidence files; the A16 STUDY and AUDIT (the hooks' work with the crontab: DG-S040 to DG-S047, SD-06, SD-07); the Decision Register, D-07, D-21 and D-70.

## 0. Conventions

- Labels, prefixes, file abbreviations and the signs `PROJ`, `VENV` and `ACCT` as in the UL file (`A17_UNITS_INSTALLATION_AND_LOG_ROTATION_2026-12-23.md`), section 0.
- "Push" is `git push` from the operator's PC to the bare repository on the machine; "the machine" is the production server.
- **Boundary (D-70):** what the hooks do with the crontab is A16's record; here it is repeated only as far as a route needs it. The test programs are A19's and are pointers to intent.

## 1. How a hook becomes active

- HD-S001 FACT: git runs a hook only from the `hooks` folder of a repository and only when it is executable. The four hook files and the scanner in `deploy/hooks/` are ordinary tracked files with mode 100644 (FI-S004); each header gives the commands to copy it and set the execute bit by hand (POST L15-19, PRE L3-5, PCM L4). No installer of the baseline does it (INS, UL-S035), and no `core.hooksPath` setting is named anywhere.
- HD-S002 FACT, what the headers say about the state on the machine: POST "THIS IS THE LIVE HOOK", which must stay byte for byte equal to the installed one, "Nothing auto-installs this file" (POST L4-20); PRE "NOT INSTALLED by default" (PRE L3); PCM belongs in the local clone on the PC (PCM L4). HISTORICAL: an investigation of 20-Jul-2026 found only git's sample file for `pre-receive` in the bare repository and POST installed (`docs/audit/pre_receive_hook_investigation_20jul2026.md` L23-32); on 01-Aug-2026 the installed post-receive hook had the same checksum as the tracked one (`docs/audit/integrity_audit_2026.md` L3092).
- HD-S003 FACT: an edited POST takes effect one step late by construction: it is pushed, checked out by the old installed hook, and copied afterwards by hand (POST L15-20). Nothing in the baseline compares the installed hook with the committed one at run time.

## 2. The push route on the server side (questions 2 and 4)

### 2.1 Before the push is accepted: PRE and MHG

- HD-S010 FACT, order: for each pushed reference PRE looks only at `refs/heads/main` (PRE L25-26); first the market-hours guard (L28-46), then the crontab guard (L48-76); it ends with 0 (L79). Tags and other branches pass without any check.
- HD-S011 FACT, the guard's caller: PRE takes MHG from its own folder when it is executable there, otherwise from the deployed tree (L39-40); it hands over the time and the weekday in India time and the message of the pushed head commit (L42-43); a result other than 0 rejects the push. When the file cannot be read, the push is allowed (L41-46).
- HD-S012 FACT, MHG's decision: a time or weekday that is not a number allows (L37-38); Saturday and Sunday allow (L44); before 09:15 and after 15:30 allow, both limits belong to the closed time (L45-46); the text `[force-deploy]` anywhere in the head commit's message allows, in exactly this spelling (L48-53); everything else is rejected with three lines of explanation (L55-58).
- HD-S013 FACT: MHG does not consult the holidays and says why (L22-25): on a weekday holiday a push between the two times is rejected unless the text is in the message.
- HD-S014 FACT: the window of MHG is written in the file (L32-33) and is not read from the configuration, where the market times stand (`trading_hours`, A02). It protects the exchange's hours, not the hours of the trading process, which starts from 08:15 and works after 15:30 (A01, A12).
- HD-S015 FACT, the crontab guard: it unpacks three files of the pushed commit, runs the pushed generator in the project's Python environment on the machine and compares the result with the pushed crontab (L48-60); then it measures how much the crontab changes and rejects above 40 per cent (L68-75). A text in the message, `[cron-canonical-override]`, passes both (L57-63, L72); the name `CRON_GUARD_DRYRUN=1` turns its rejections into lines of text, but not the market-hours rejection (L18-23, L31-33).
- HD-S016 FACT, how the three files decide: the guard is skipped when the registry was not unpacked, with the comment "push doesn't touch cron" (L51). The files are in every tree of the branch, so the guard runs for every push; it is skipped only when `git archive` fails, for example because one of the three files is missing from the pushed tree.
- HD-S017 FACT: as it stands the comparison always differs, because the shell drops the last line end of the generated text (L53-54, L60); A16 SD-07 is the record, and the legacy investigation measured the same on 20-Jul-2026. INTERPRETATION: whoever installs PRE in its committed form without the dry run stops every push to `main` that does not carry the override text; the market-hours guard cannot be installed without the other one, because both are in one file.
- HD-S018 FACT: the pushed generator is executed on the machine before the push is accepted (L53). INTERPRETATION: the check itself runs code of the commit that it judges, with the rights of the user who owns the repository.

### 2.2 After the push is accepted: POST

- HD-S020 FACT, order for `refs/heads/main`: `checkout -f` of the branch from the bare repository into `PROJ` (L31); change into `PROJ`, or end with 1 (L32); generate the crontab from the deployed registry and compare it with the deployed file (L34); equal: install it with `crontab` and say so (L35); different: a warning line and no installation (L37); then "Deployment complete." in every case (L39).
- HD-S021 FACT: POST has no `set -e`, and the result of the checkout is not read (L31-32). INTERPRETATION: when the checkout fails, for example for want of disk space or rights, the hook goes on with the files that are there, can still print "crontab AUTO-INSTALLED" and ends with "Deployment complete."; the pusher sees git's own error text above it.
- HD-S022 FACT: git ignores the result of `post-receive`; the branch in the bare repository has already moved (MHG L17-20 says the same). A failed checkout therefore leaves the repository at the new commit and the project folder at the old one or in between.
- HD-S023 FACT, what POST does not do: it restarts and reloads no service; installs no package; copies no unit, log rotation file, firewall rule, hook or security file; does not check the time, the state of the trading service, an open position, the database's version or a backup; writes no log file and no record of what was deployed; takes no lock against a second push; calls neither DAS nor DPF.
- HD-S024 FACT, what `checkout -f` means here: tracked files that were changed by hand on the machine are overwritten; files that git does not track stay. The evening check of the system manager looks for both afterwards (`scripts/system_manager.py` L1045-1073, L1114-1160; A15); it runs after the trading day and only reports. It is the only program of the baseline that compares the deployed tree with the commit, and it came with `2965667` (03-Aug-2026). By its own text the folder `PROJ` holds no `.git`; the history stays in the bare repository (L1140-1147).
- HD-S025 INTERPRETATION: from the moment of the checkout every newly started program uses the new code: the next cron job, the next pass of the security watcher and any module that a running program loads later. The trading process, the alert watcher and the token watcher keep the code that they loaded until they are started again. Between a push and the next start two versions work side by side on one database. The legacy plan of 03-Jul-2026 describes this (`docs/ops/offmarket_deploy_plan_03jul2026.md` L54-68, HISTORICAL).
- HD-S026 FACT: a database change that comes with a push is applied by the first program that is allowed to do it, not by the push (A03; N-17, N-18). Neither hook looks at the version or makes a copy first.
- HD-S027 FACT: the hook runs as the user who receives the push. All paths are written in the file (POST L23-26), as in PRE L15 and L40.
- HD-S028 FACT, a data file that a deploy used to set back: `config/instruments.csv`, written anew on the machine each trading day, was tracked until `2b4d976` (21-Jun-2026); each `checkout -f` brought the committed version back. It is now ignored by git (`.gitignore` L35-39, which names the event). Every other file under `config/` that is tracked and changed on the machine is still set back by the next push.

### 2.3 A second hook that was never the live one (HISTORICAL)

- HD-S030 FACT (history of the repository): `deploy/post-receive`, added by `3fff0b0` (27-Apr-2026) and deleted by `3d03ff0` (17-Jul-2026), made the checkout, set execute bits, ran `pip install -r requirements.txt` into the Python environment with a loud but harmless failure, wrote a log file and, from `c3ce214` (16-May-2026) on, refused pushes in market hours. Its paths were those of the older folder without `systems/`.
- HD-S031 HISTORICAL, why the package step was written: a package that was missing in the machine's environment (`waitress`) stopped the trading unit in a loop on 27-Apr-2026 between 08:55 and 08:59; "every push re-syncs the venv" (message of `3fff0b0`). SMAP L785-797 records that this file was never the installed hook, that its guard "has never been live", and that 12 tests for the guard passed against a copy written inside the test.
- HD-S032 FACT: with the deletion the package step left the baseline without a successor; the guard came back as MHG inside PRE (`e4c6d3e`, 17-Jul-2026), which is not installed by default (HD-S002). At the baseline no installed-by-default file refuses a push in market hours and none installs packages.

## 3. The local commit route: PCM and SSC

- HD-S040 FACT, PCM: finds a Python (its own environment for Windows or Linux, then the path; or the name `VENV_PY`) (L5-13); runs the scanner first and stops the commit on any result other than 0, so also when no Python is found (L19-22); then, when the registry or the generator is among the staged files, generates the crontab, stages it and says so (L24-29).
- HD-S041 FACT: the crontab is generated from the files in the working folder, not from what is staged. A crontab that was edited alone is neither generated anew nor compared (L25). A16 DG-S042 to DG-S044 record the rest.
- HD-S042 FACT: the hook works only in a clone where it was copied by hand, and git lets a user pass it with `--no-verify`. No server hook, cron job or program calls the scanner; the only callers are PCM and its test.
- HD-S043 FACT, what the scanner reads: the full staged content of every added, copied or modified file (`--diff-filter=ACM`, L172-177), not only the changed lines. Workbooks (`.xlsx`) are opened cell by cell and block the commit when they cannot be read (L132-169); a file with a zero byte in its first 2,048 characters is skipped as binary (L204-205); a file whose content cannot be read is skipped (L202-203); when the list of files itself cannot be made, the scanner prints a line and lets the commit pass (L182-186).
- HD-S044 INTERPRETATION, by git's manual and its default detection of renames: a file that is staged as a rename (status R) is not among A, C and M, so a renamed file with a changed content is not read.
- HD-S045 FACT, the rules for text files (L88-129): a file named exactly `.env` is refused; a line that begins with `#` is not looked at; the shape of a Telegram bot token is refused anywhere else; of each line the first assignment whose name contains a word such as KEY, SECRET, TOKEN, PASSWORD or TOTP is tested, and refused when its value looks real: 64 hexadecimal characters, 16 or more base-32 characters, or 16 or more characters of letters, digits and `+/=_-` with at least one letter and one digit (L65-85). In the template `.env.example` every credential-like name must have a placeholder.
- HD-S046 FACT, from these rules: a shorter value, a value of letters only outside base 32, a value with other special characters, a value in a comment line and a second assignment on one line are not reported; nor is a real environment file under another name than `.env`, except by its content. The docstring calls the scanner "Deliberately conservative to avoid false positives" (L23-25).
- HD-S047 FACT: a finding names the file, the line, the rule and the name, never the value (L20-21, L112, L126-127, L139). For a workbook it names the sheet.
- HD-S048 HISTORICAL: the scanner was written on 02-Jul-2026 after real values had been found in the committed template (`7bc3367`; its docstring L10-13). By D-07 nothing further is looked for or written here.

## 4. The two deploy scripts

### 4.1 DPF, the check on the PC before a deploy

- HD-S050 FACT, purpose and caller: run by hand on the operator's PC "before any market-window-gated action (deploy / restart)" (L3-5). No hook, cron line or program calls it; `PATHS.md` L223-226 and SMAP L494 tell the operator to run it.
- HD-S051 FACT, what it does: runs `scripts/check_tz.sh` and only shows its result (L60-68, L112-118); compares the PC's time with the machine's over `ssh` in UTC, with a tolerance of 120 seconds (L71-82, L120-126); asks the machine whether the market is open, by a one-line Python program that loads the whole configuration and the holiday list there (L39-52, L85-93); refuses when it is open, unless `--not-market-gated` was given (L128-136). Result: 0 pass, 1 fail, 2 when a value could not be obtained (L138-139, L153-160).
- HD-S052 FACT: it writes nothing, neither on the PC nor on the machine, and leaves no record of having been run. Its only outside contact is `ssh` to the host alias `trading-vm` or the name in `TRADING_VM` (L32, L144).
- HD-S053 FACT: "market open" is the exchange's session by the configuration, with holidays; a passed check does not mean that the trading service is down. Between the start at about 08:15 and 09:15, and from the close until the service ends, the check passes while the process runs. MHG has another rule for the same purpose (HD-S012 to HD-S014): fixed times, no holidays, on the server.
- HD-S054 FACT: the check of the PC's clock cannot find a fault that both clocks share; the machine's clock is "the authoritative" one by the script's own words (L3-9). No file of A17 compares the machine with an outside clock (UL-S018; DK-S050).

### 4.2 DAS, the check of the database

- HD-S055 FACT, purpose and caller: "A LIGHTWEIGHT pre-deploy assertion — a tripwire, NOT a heavy gate" (L5-9). Run by hand; no hook, cron line or program calls it (`docs/monitoring_prevention_checklist.md` L36-38 names it as the deploy gate; its test is A19's).
- HD-S056 FACT, what it checks: the database file exists and opens read-only (`mode=ro`, `query_only`); `quick_check` says ok; no broken foreign key; the stored schema version equals the constant that it imports from `core/state_store.py` (L37-67). Each of these is a BLOCKER, exit 2. One warning, which never blocks: the marker file of the alert watcher's degraded state exists (L70-75). Everything else, 0. Without options it takes the main database and the folder `data_store` below the project folder in which the script lies (L84-89).
- HD-S057 FACT: the constant comes from the tree in which the script lies (L24-28). INTERPRETATION: run in the project folder before a push it compares the database with the old code; run there after the push it compares it with the new code and, when the push brings a schema change that is not applied yet, reports a BLOCKER by design (A03 N-36). Which of the two moments was meant is not written in the file.
- HD-S058 FACT: only the main database is checked, not `analytics.db` (A03 Y-04 records that every opener of the store needs that file). "trading/capital correctness", which the docstring names among the BLOCKER classes (L5-7), has no check in the code: the four checks above are all.
- HD-S059 FACT: a database without the table `schema_meta` makes the script end with an error text and exit code 1, because the queries stand outside any handler (L54-66); the docstring lists 0 and 2 only.

### 4.3 The other programs on the PC

- HD-S060 FACT, interface only: `deploy/zerodha_morning.ps1` and `.bat` fetch the day's token and copy it (A04), and `scripts/copy_token_to_vm.bat`, `scripts/check_tz.sh` and `scripts/ist_now.sh` belong to A04 and A20. None of them deploys code.

## 5. The settings for the AI tool (`deploy/tools/claude/`)

- HD-S065 FACT: three files keep the rules for a command-line AI tool that a cron line on the machine is said to start four times a day, only to print a random text: TCA, the charter in words; TCS, the settings with 14 `deny` rules for writing Python files, reading or writing databases, `sqlite3`, `systemctl`, `sudo`, `service`, `git push`, writing under `~/systems/` and reading `.env` there; TRD, how to restore and test them.
- HD-S066 FACT: the live files are said to lie in `~/tools/claude/` on the machine; the copies here are for a rebuild and are to be kept equal by hand (TRD L3-7, L34-35). Nothing compares them.
- HD-S067 FACT, two texts that do not agree with the baseline: TRD L12-13 and L20 say that the cron lines of this tool are in `deploy/cron/trading-system.cron`, in the section "PERSONAL TOOLING". The committed crontab holds no such section, and no job of the registry has `personal_tooling: true`. SMAP L420-421 and `docs/disaster_recovery.md` L216-218 say that the four lines are in the live crontab only and that a new installation of the committed file would drop them. INTERPRETATION: POST installs the committed file on every push whose crontab is unchanged or correct, so by the code the four lines disappear with the first such push.
- HD-S068 FACT: neither the trading system nor a deploy step reads these files. Whether the tool applies TCA by itself (TRD L12-13 says that it "loads both files from that directory") depends on the tool's version (HD-P08).

## 6. The routes in one table (question 2)

- HD-S070 FACT, every route that the baseline's own files describe:

| Route | Declared in | Who starts it | What it changes on the machine | What it leaves out | Way back in the same file |
|---|---|---|---|---|---|
| Push to `main` | POST, PRE (if installed) | the operator, from the PC | tracked files of `PROJ`; the crontab, if equal to its source | services, packages, units, hooks, log rotation, firewall, security files, database | none; legacy runbooks: revert the commit and push again |
| Services | INS | the operator on the machine | three units, their start at boot, one firewall rule, a restart of the token watcher | the other units (UL-S035) | none |
| Watchdog | header of CWS | the operator on the machine | two files and the timer | — | none |
| Dashboard service | header of `gui-dashboard.service` (A15) | the operator on the machine | one unit | — | not studied (A15) |
| Security watcher | no file | — | — | the whole route (UL-S027) | — |
| Copy protection | ICP | the operator on the machine | four links in `/usr/local/bin`, the audit rules | the units; the log-in and ban settings | `--uninstall` for the links; the rules stay (SG-S062) |
| Log-in settings, ban settings | headers of SSHD and JAIL | the operator on the machine | one file each | — | none written (SG-S065, SG-S066) |
| Hooks | headers of POST, PRE, PCM | the operator, by hand | one file each | — | PRE: delete the file (L8) |
| First set-up and changes of April 2026 | DEP | the operator, by copy from the PC | two units, log rotation, `.env`, crontab | see DK-S040 to DK-S049 | a table, DEP L209-222 |
| Packages | header of RQD; legacy guides | the operator, by hand | the Python environment | nothing starts it after a push (HD-S032) | none |
| AI-tool settings | TRD | the operator, by hand | two files outside the project | — | none |
| Rebuild of the machine | `docs/disaster_recovery.md` L185-243 (HISTORICAL text) | the operator | packages, clone, environment, crontab, hook, watchdog | security files, SEV, INS and the firewall are not in the list | — |

- HD-S071 FACT: no file of the baseline describes one complete route from an empty machine to the declared state. INS, DEP, the headers and the two guides each cover a part, and the parts overlap for the crontab and the trading unit and leave gaps for the security files, SEV, LRT after April and the packages.
- HD-S072 FACT: no route tests its result by a program. INS prints the state of the services; ICP runs its own check (SG-S061); after a push the only lines are POST's.
- HD-S073 FACT, taking a push back: the hooks know no way back; a revert is a new push through the same route. For a database whose version has grown, older code refuses to open it (A03); SMAP L1344 and L1354 say that after such a change the way back is a switch in the configuration, not older code (HISTORICAL).
- HD-S074 HISTORICAL: runbooks written for single deploys add steps that no file enforces: a database copy before the push, a time window, a full test run, equality of the three repositories before and after, a tag, a restart by hand when wanted, and a check at the next start (`docs/decisions/RUNBOOK_e4_w10_deploy.md` L10-75; `docs/ops/offmarket_deploy_plan_03jul2026.md` L15-81). They name a time in which a push must never be made that differs from MHG's: 15:30 to 17:05 (the plan, L18, L49).

- HD-S075 FACT (history of the repository): the last deployment that the approved records name is of `7d4970a` (02-Sep-2026; A06 WI-24). From there to the baseline there are 32 commits. Under `deploy/` they change only the committed crontab (three lines); they change no other file of A17; under `capital/` and `orders/` they change `capital/kill_switch.py`, `orders/mis_autosquareoff.py` and `orders/order_reconciler.py`. Whether any of the 32 was deployed is HD-U04.

## 7. UNKNOWN / NOT ESTABLISHED

- HD-U01: which hooks were installed in the bare repository at the baseline, and in which text (A16 SD-15). The last legacy statement is of 01-Aug-2026 (HD-S002).
- HD-U02: whether PCM was installed in the clone from which the baseline's commits were made.
- HD-U03: whether DPF and DAS were run before a given deploy. Reports of July 2026 quote results (`docs/audit/deployment_evidence_pb01_shadow_14jul2026.md` L18; `docs/audit/integration_deploy_15jul2026.md` L85), HISTORICAL.
- HD-U04: which commit was deployed on the machine at a given time, and whether its files were equal to the commit. HISTORICAL: until 03-Aug-2026 no program compared the running folder with the commit, except a search for left-over compiled files (`docs/audit/integrity_audit_2026.md` L3135-3149); the check that came after it (HD-S024) left no result in the repository.

## 8. Points for the AUDIT

- HD-P01: no guard against a push in market hours is active by default, although the rule has been written since May 2026 and its tests pass (HD-S010 to HD-S014, HD-S030 to HD-S032).
- HD-P02: the three different closed windows: MHG, DPF, the runbooks (HD-S014, HD-S053, HD-S074).
- HD-P03: a failed checkout ends as "Deployment complete." (HD-S021, HD-S022); compare A16 SD-06 for the crontab.
- HD-P04: packages are not brought up to date by any route, against the reason written in April 2026 (HD-S030 to HD-S032; DK file).
- HD-P05: the scanner's limits against its purpose, and that it exists on the PC only (HD-S042 to HD-S047).
- HD-P06: DAS against its docstring: "trading/capital correctness", exit codes, the moment at which it is to be run (HD-S056 to HD-S059).
- HD-P07: the guard and the crontab check in one file, of which one cannot work (HD-S017).
- HD-P08: the AI-tool files against the crontab and against the tool's published documentation (HD-S067, HD-S068).
- HD-P09: no complete route for a new machine (HD-S070, HD-S071).
