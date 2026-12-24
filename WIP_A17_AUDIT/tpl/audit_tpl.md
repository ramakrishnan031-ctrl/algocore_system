# A17 — AUDIT: Deployment, environment, security controls and dependencies

**Status:** {{STATUS}}
**Date:** 2026-12-24
**Revision history:** {{REVHIST}}
**Purpose and scope:** The comparison of what the legacy files and programs of A17 do with what was intended, for the whole A17 scope of the Master System Investigation Index (entry A17; D-70): the units and their installer, the log rotation, the note on an outside monitor, the git hooks, the two deploy checks, the routes onto the machine and back, the security monitor, the approval of log-in keys, the copy protection, the log-in, ban and audit settings, the package lists, the names of environment variables and the deployment guide. It audits all 44 points and 19 UNKNOWN items of the A17 STUDY and A17's side of the items that A01 to A13 and A16 handed over. It records MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED (Document 04, section 5.4). It decides no treatment and no intent.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 24-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with grep, sed, scripts that read the files as text, and read-only `git` commands; nothing in it was written, run, imported, tested or installed, and no machine, broker, scanner, webhook or other endpoint was contacted; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and none of them was opened (D-07). Project records: algocore_system `main` at `6984ced2845ab90cbd79c9ff7c2c1ac8b51709b6` (written `6984ced2`). The published source code of two outside programs and the published documentation of two more, read on 24-Dec-2026, are named in section 14.1.
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A17 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25, D-67 and D-70; ChatGPT's investigation direction for A17 (23-Dec-2026); the A17 STUDY (`A17_STUDY_2026-12-23.md`) and its six evidence files; `evidence/A17_AUDIT_INTENT_SOURCES_2026-12-24.md`; the A01 AUDIT, section 1.6 (the KNOWN DEFECT rule), and the A09, A12, A13 and A16 AUDITs, section 1.6 (its readings); the AUDITs of A01 to A13 and A16 at the records cited; the Open Issues Register and the Audit Findings Register (read only; neither changed).

Record IDs: UN-nn (units, installer, log rotation, outside monitor; section 5), DH-nn (hooks, deploy checks, routes; section 6), SE-nn (security controls; section 7), DD-nn (packages, environment names, guide, clock; section 8). Statement IDs UL-, HD-, SG-, DK-, FI- and PI-Snnn, the points (-Pnn) and the UNKNOWN items (-Unn) are those of the STUDY's evidence files, unchanged. IS-nnn and IC-nn are rows of the intent-sources file. An ID of another topic carries its topic (A03 J-03, OIR A03-50).

## 1. Purpose, scope, method and rules

### 1.1 Purpose

This is the AUDIT of topic A17 (Document 04, section 4, step 6). It classifies; it does not decide. No treatment, no repair and no design for the new system is proposed. Section 12 is the proposal for the Audit Findings Register; the register itself is not changed here.

### 1.2 Scope

- The 31 files of D-70 (A1; FI-S001 to FI-S003), and in the files of other topics the fragments that call them, read their results, act on their units or give them their settings (the inventory, FI-S010, FI-S011).
- The STUDY's 44 points and 19 UNKNOWN items (section 2.2), and the inherited items of the hand-off ledger (section 4).

### 1.3 Boundaries

- A17 owns the declaration: the unit, the hook, the installer, the setting, the list, the guide and the six scripts. What a started program does stays with its topic. The crontab is A16's, `deploy/resume.sh` A13's, the alert watcher and its unit, the notifier and the alert files A14's, the watchman's and the dashboard's units, the control tower, the system manager and the page `/health` A15's, the token watcher's script A04's, `config/security.yaml` and the template of `.env` A02's, the network path of the webhook A06's, the checks before the market A20's, the tests A19's. The legacy project's own guides and maps belong to no topic, except `DEPLOYMENT.md` (rule 11 of the Master System Investigation Index); synthesis item S3 collects them.
- **Findings of A01 to A13 and A16 keep their IDs, classifications, owners and statuses and are not raised again.** Where one of them touches A17, the A17 record or section 4 names it and states A17's side only.
- The register entries of section 11.3 stay as they are: they are not asked again, not inferred and not settled here.
- Paper mode is not audited (project rule 9). Tests are read as stated expectations, by name and at the lines cited, and were not run.
- Credentials are outside this topic (D-07; section 1.8).

### 1.4 Baseline and runtime limit

All lines are at `970aabf3`. A committed unit, hook, setting, package version or guide is never proof of what was installed, in force or run (Document 06, section 4.2). No file taken from the production machine is in the baseline (FI-S031), and both legacy machines were terminated, with no known backup (reported by Rama on 05-Oct-2026; Document 06, section 4.2). So every state of the machine at the baseline is UNKNOWN / NOT ESTABLISHED, every committed value is a FACT about the file only, and legacy texts about the machine are HISTORICAL, also where they quote a command's output.

### 1.5 Method

- The seven steps of Document 08, section 6: from the STUDY's statements to the sources of the intent in every family of Document 04, section 5.1; every route of a flow; defaults, limits and constants; every kind of Document 04, section 5.3; then a result with every field of section 5.4.
- The intent-sources file was written first; then the 44 points and the texts that differ from each other were compared with the files. Claude did the fieldwork and wrote both files. No helper drafted any part. The drafts were saved to the temporary branch `wip/a17-audit`; that branch is never merged (D-17).
- The lines on which a record rests were read at the baseline, for the STUDY or for this AUDIT. Read-only scripts checked the {{N_IS}} rows of the intent-sources file against the lines they name and every quotation in the records against the text of the source files, and made the counts, the "Cited by" column and the tables of sections 2, 4, 12 and 13.
- Where the effect of a declaration depends on an outside program, its published manual (STUDY; section 14) or source (section 14) was read as text, and the statement is marked INTERPRETATION.
- Independent check: section 14.2.

### 1.6 Results, labels and the KNOWN DEFECT rule

- **MATCH:** the file or program does what the sources intend. **ISSUE:** a difference from the intent; a conflict between sources that the files resolve one way; or, without an established intent, a weakness of a kind of Document 04, section 5.3, that the files themselves show. **UNKNOWN / NOT ESTABLISHED:** the answer needs runtime evidence that does not survive. A missing source alone makes no ISSUE. A record with a MATCH part and an ISSUE part counts as ISSUE.
- Every legacy source of an intent is HISTORICAL. Where sources conflict, the conflict has a number (IC) or is named in the record that it concerns; no source is chosen.
- **"Minor":** the case changes no order, exit, close, stored status, capital figure or alert. **"Latent":** the case needs an input, a configuration, a wiring or a machine other than the committed or documented one. Each word is used only with its basis.
- **KNOWN DEFECT** (the A01 AUDIT's rule, unchanged) needs all four: (a) the code has a mechanism for the case; (b) by the language semantics it fails for certain whenever the case occurs; (c) the case is one that the code or a source says it handles and it can arise under the documented set-up; (d) the outcome contradicts every source found. The readings of the A09, A12, A13 and A16 AUDITs apply: (b) fails for unwired mechanisms, for mechanisms that work as their sources intend and for outcomes that are not certain; (c) fails for a case outside the documented set-up or one that neither the code nor a source says it handles, and is not established for a failure that is not shown to arise under the documented set-up. A conflict between sources makes (d) fail. For A17 the semantics of a unit or a stanza are those of the published manual and source of the program that reads it.
- **Contested:** all four conditions hold on one reading and not on another. Both readings are stated and the label is not given.
- **Result: KNOWN DEFECT given 0; contested {{N_CONT}}** ({{KD_CONTESTED}}). Labels that A01 to A13 and A16 gave stay theirs.

### 1.7 Record fields and short names

- Each ISSUE or UNKNOWN record has the eleven fields of Document 04, section 5.4, as the A13 and A16 AUDITs used them. MATCH records are table rows with the same content in short form. In each part the ISSUE and UNKNOWN records come first; MATCH rows begin at 30; the numbers between are not used. UN-01 is not used either: its subject, the second start after code 5, is counted in A01 C4 and A04 TT-15 (UN-37).
- Short names are those of the STUDY's evidence files: TSV `deploy/systemd/trading-system.service`; TKV `deploy/systemd/token-watcher.service`; SEV `deploy/systemd/security-watcher.service`; CWS `deploy/systemd/cron-watchdog.service`; CWT `deploy/systemd/cron-watchdog.timer`; INS `deploy/install_vm_services.sh`; LRT `deploy/logrotate/trading-system`; UPT `deploy/setup_uptimerobot.md`; POST `deploy/hooks/post-receive`; PRE `deploy/hooks/pre-receive`; PCM `deploy/hooks/pre-commit`; MHG `deploy/hooks/market_hours_guard.sh`; SSC `deploy/hooks/secret_scan.py`; CGD `deploy/security/bin/copy-guard`; RQC `deploy/security/bin/request-copy`; ICP `deploy/security/install_copy_protection.sh`; JAIL `deploy/security/jail.local`; SSHD `deploy/security/sshd_config.d/99-trading-security.conf`; AUD `deploy/security/trading-security.rules`; SMN `scripts/security_monitor.py`; CPG `scripts/copy_gate.py`; RCP `scripts/request_copy.py`; ASK `scripts/approve_ssh_keys.py`; DAS `scripts/deploy_assert.py`; DPF `scripts/deploy_preflight.py`; DEP `DEPLOYMENT.md`; REQ `requirements.txt`; RQD `requirements-dev.txt`; TCS `deploy/tools/claude/.claude/settings.json`; TCA `deploy/tools/claude/AGENTS.md`; TRD `deploy/tools/claude/README.md`; SMAP `docs/SYSTEM_MAP.md` (HISTORICAL text); and, new here, SEC `config/security.yaml` and CFG `config/system_config.yaml` (A02). OIR is the Open Issues Register and AFR the Audit Findings Register of the project.
- `PROJ` stands for the project folder of the machine, `VENV` for its Python environment, `ACCT` for an account code. "The machine" is the production server, "the PC" the operator's computer, "the store" the project's own way to open its database (`core/state_store.py`). "Alert file" is the file from which the alert watcher sends an e-mail.

### 1.8 Security

The project's rule, word for word: "Never write passwords, API secrets, tokens, TOTP secrets or other credential values into any file; name the type and location only." No credential value, account identifier, server address, key fingerprint or machine path is written. D-07 is in force: no credential or security investigation was made; the records of part SE compare the declared controls with their own texts and look at no event.

## 2. Coverage

### 2.1 By part

{{T_PARTS}}

FI-P01, FI-P03, FI-U01 and PI-P01 to PI-P03 concern more than one part (section 2.2).

### 2.2 The 44 points and 19 UNKNOWN items of the STUDY

{{T_POINTS}}

PI-P01 to PI-P03 (the inherited items, the earlier findings that describe one mechanism from different sides, and the items whose only answer is what was installed) are section 4 and the cross-references of the records. ISSUE records that no point leads to: {{NOPOINT}}; they come from the texts and the statements (HD-S076, SG-S011, SG-S014, SG-S015, SG-S018, SG-S025, SG-S026, IC-18). The other records that a point does not list are MATCH rows for the rest of the scope.

### 2.3 The direction's ten questions

The STUDY answers them as facts. This table shows where the AUDIT compares the answer with the intent.

{{T_QUESTIONS}}

### 2.4 The direction's list of what the AUDIT is to check at minimum

{{T_CHECKS}}

### 2.5 The kinds of Document 04, section 5.3

{{T_KINDS}}

### 2.6 The statements of the STUDY

{{STMT_COUNT}}

## 3. Sources of the intent (summary)

- The intent-sources file holds {{N_IS}} rows in {{N_FAM}} groups, {{N_IC}} conflicts and Rama's recorded intent. Numbers between the groups are not used. FI-S040 names 156 texts that speak of a part of this topic; the rows take those that state an intent, a rule or an expectation. Left out are reports that only repeat a rule, texts on the crontab alone (A16), and texts whose subject is the exposure of a credential (FI-S030, D-07).
- **What the sources agree on:** a new version reaches the machine by a push to one branch, whole, and takes effect for the trading program at its next start, for the crontab and the jobs at once; nothing is to be pushed while the market is open; the trading program is started again after a crash and not after an ordered end, a failed start check or a HALT; the monitor only reports; a copy off the machine needs a permission and is refused in the night; the packages of the runtime list are pinned (since August 2026 also those for the tests).
- **Where they differ, and the files follow one side or none:** which ends are excepted from a restart (IC-01); what happens without `.env` (IC-02); who starts the service (IC-03); who rotates and deletes the logs (IC-04); the firewall and the address of the webhook (IC-05, IC-06); the closed time for a push and who enforces it (IC-07, IC-08); what the deploy check covers (IC-09); how a push with a new version of the database is made (IC-10); where a setting is changed (IC-12); whether a copy that a PC starts is found (IC-13); what is sent when Telegram is switched off (IC-14); which guide describes the way (IC-17); smaller ones: IC-11, IC-15, IC-16, IC-18.
- **Where no source was found:** why the token watcher runs as `root` and without the restrictions of the other units (UN-03); an installer for the security watcher (UN-04); a decision on the package step after a push, which an audit of July 2026 found missing (DD-01); a lock between two runs of the monitor (A03 G-08).

## 4. Inherited items: A17's side

The hand-off ledger (`evidence/A17_PRIOR_TOPIC_HANDOFFS_2026-12-23.md`) lists every item with its recorded classification and status (PI-S001 to PI-S006, PI-S020, PI-S021, PI-S030). This section adds only the A17 record that answers it. No earlier record is changed, re-classified or counted again. The groups of the ledger overlap; no total is given (D-70, A2).

### 4.1 The items that needed a result of their own (disposition A)

{{T_INHA}}

### 4.2 The other items (disposition R): the A17 record that concerns the same file

An item that the record itself does not name is context there and adds no result.

{{T_INHR}}

### 4.3 Without a result here (disposition C)

A03 J-20, A04 CL-12, A04 CL-13 and A06 CK-08; A03 E-15 and A04 TT-01; four rows of the ledger's section 6 (two treatments and designs of A06; the logging settings of A15 and the installed schedules of A16); the six entries of its section 3.1; the six MATCH records of its section 5 with this disposition; and the 26 records of its section 5.1 with it. The 13 other MATCH records of its section 5 (disposition R) were read beside the A17 result for the same file: SE-31, SE-32 and SE-38 repeat three of them (A03 G-36, G-56, G-41), and SE-06 adds a case that A03 G-36 does not hold; none is contradicted otherwise.

## 5. Part UN — {{TITLE_UN}}

### 5.1 Scope and search

The UL evidence file; the five unit files, INS, LRT and UPT whole; the token watcher's script, the logger and the page `/health` at the interface. Families searched: the files' own texts, the guides, the maps, the project description, the audits of June to August 2026, the tests (names, and the text at the lines cited), Rama's answers in this project. The published sources of systemd 255 and logrotate 3.21.0 were read for UN-02 and UN-06.

### 5.2 ISSUE and UNKNOWN records

{{UN_REC}}

### 5.3 MATCH records

{{UN_MATCH}}

### 5.4 Earlier findings that A17 leaves where they are

Every finding and open item of A01 to A13 and A16 that a record or row of this part names, listed by a script; each keeps its ID, result, owner and status: {{UN_EARLIER}}.

### 5.5 Hand-offs

A03: the four rules for one folder of logs (UN-06). A01: the comment for code 4 and the end codes beside the unit's rule (UN-09, UN-37). A02: the setting of the listener's address (UN-05). A04: the script that `root` runs (UN-03) and its crash branch (UN-37). A13: `deploy/resume.sh`, which the comment does not name (UN-09). A14: its unit names the same environment file in the same way (UN-02). A15: the same for the watchman's unit (UN-02), which also has no written way onto the machine, only older texts for a unit of another name (UN-04); the logger's plain files (UN-06); the address of `/health` and that no other committed file declares a watch from outside (UN-07); the evening check that reports a changed mode (UN-08). A06: the firewall rule under the webhook (UN-05). A20: the check that reports the missing watcher (UN-04).

## 6. Part DH — {{TITLE_DH}}

### 6.1 Scope and search

The HD evidence file; the five hook files, DAS, DPF and the three files of `deploy/tools/claude/` whole; the store, the evening check and the settings at the interface. Families as in section 5.1, and the runbooks, plans and calendars of July and August 2026, the campaign practices, the list of decisions and the operator's configuration guide.

### 6.2 ISSUE and UNKNOWN records

{{DH_REC}}

### 6.3 MATCH records

{{DH_MATCH}}

### 6.4 Earlier findings that A17 leaves where they are

As in section 5.4, for this part: {{DH_EARLIER}}.

### 6.5 Hand-offs

A02: settings that are edited on the machine (DH-10). A03: the store that refuses the older database after a push, the second database that the deploy check leaves out (DH-06, DH-07). A15: the evening check as the only reader of a deployed tree that differs from its commit (DH-03, DH-10). A16: the jobs in the time between a push and the next start; the comparison of the crontab (DH-06, DH-01). A19: the tests of the guard, whose result is not established (HD-P01). A20: the check that names missing services after a rebuild (DH-08).

## 7. Part SE — {{TITLE_SE}}

### 7.1 Scope and search

The SG evidence file; SMN, ASK, CPG, RCP and the files under `deploy/security/` whole, SEV again; `config/security.yaml` as input; the notifier and the readers of the monitor's files at the interface. Families as in section 5.1, and the audits of July and August 2026 as far as they state how a control was meant or found.

### 7.2 ISSUE and UNKNOWN records

{{SE_REC}}

### 7.3 MATCH records

{{SE_MATCH}}

### 7.4 Earlier findings that A17 leaves where they are

As in section 5.4, for this part: {{SE_EARLIER}}.

### 7.5 Hand-offs

A02: the list of watched files and the reading without validation (SE-04, SE-11); the address of the outside service, which stands in no register (SE-10). A03: the monitor's own files, for which no program sets the rights (SE-13). A14: the sender, which drops a WARNING or INFO that fails (SE-05); its answer "success" when it is switched off (SE-06). A15: the readers that take a fresh file for a working monitor, and "clean" after a reported change (SE-01, SE-05). A19: no test covers the scripts and settings under `deploy/security/`, ASK, RCP and the call of CPG by the wrapper, and none reads SEV together with SMN (SG-P11; SG-S075). A20: the check that takes "activating" for healthy (SG-S073; SE-01).

## 8. Part DD — {{TITLE_DD}}

### 8.1 Scope and search

The DK evidence file; REQ, RQD and DEP whole; the guides, the start check of one package and the readers of the clock at the interface. Families as in section 5.1.

### 8.2 ISSUE and UNKNOWN records

{{DD_REC}}

### 8.3 MATCH records

{{DD_MATCH}}

### 8.4 Earlier findings that A17 leaves where they are

As in section 5.4, for this part: {{DD_EARLIER}}.

### 8.5 Hand-offs

A01: the start check that compares one package and passes without a list (DD-01); the one that ends the program when a name is missing (DD-08). A04 and A05: two error texts that name a package without its version (DD-01). A05: the clock under the candles (DD-06). A15: `psutil` and the false numbers; the dashboard's list with a test package (DD-02, DD-09). A20: two clock checks that are skipped without `ntplib` (DD-02). A02: the names in the guides against the template (DD-08); the listener's setting (DD-05). A06: the guide's way of the webhook (DD-05).

## 9. Notes on the STUDY

The STUDY is not changed here. For the RECONCILED TOPIC RECORD:

- **Statements that need a condition or a correction:**
  - UL-S042 says that by the manual a log is emptied at each daily run. By the tool's source a file that it sees for the first time is only noted; it is removed at the run of the following day, if it is not empty then (UN-06).
  - UL-S042 and UL-P05 leave open what the third pattern does. By the source the tool reports a "duplicate log entry", ends with an error code and still handles the files of the first two patterns (UN-06).
  - DK-S045 says that without the file the unit does not start, and names no further effect. By the source the manager tries again by the restart rule, every 10 or 60 seconds (UN-02).
  - SG-S012 and SG-S034 hold for a file that is no JSON; one that is JSON of another form, or a state with bytes that are no UTF-8, ends the pass with an error (SE-11).
  - SG-S020: the two seconds are for the connection and again for each wait on data (SE-10).
  - SG-S022: a permitted copy excuses another one within 180 seconds only while its own line in the copy record is not older than 180 seconds when the check runs (SE-09).
  - SG-S058 says that only the audit rule on `config/` records a change of the closed hours, of the time of a permission or of the limit of sessions, and SG-P04 that nothing watches the controls' own programs. The evening check of A15 reports the tracked files of the project folder that differ from the deployed commit, these among them (HD-S024; SE-04). Section 11 of the STUDY (row A15) and the hand-off ledger (A09 XC-03) say that it runs "each evening"; it runs from Monday to Friday (`deploy/cron/trading-system.cron` L144-145).
  - DK-S047 says that no file sets up the web server and that the guide's commands deny port 5000. No program does; the guide holds a configuration and the commands to type (DEP L312-377), and its step against the port uses `ufw`, which by texts of July 2026 was not active on the machine, or not there (DD-05).
  - DK-S006 calls the dashboard's list "installed on the machine", and HD-S028 says under FACT that each deploy set two files back. For the machine both rest on legacy texts and are HISTORICAL (DD-09, DH-10).
- **The older technical records (FI-P03).** Four passages of the project's own records of the legacy system do not fit the baseline (FI-S032). They are project records, not legacy files, so they are no finding of this AUDIT; the RECONCILED TOPIC RECORD carries them as a note.
- **Facts that the STUDY does not state are used here;** the record names its own reading in its evidence field or in the field that uses it, and section 14.1 lists the outside sources. The main ones are the test that fixes the cut form of a condition's name (SE-12), the text of the monitor on the same rule (IS-065), the project's rule on versions (IS-134), the second key file and the order of the settings files of the log-in service (SE-04, SE-07) and the way in which the expected time service corrects the clock (DD-06).

No other statement of the STUDY was found to be wrong.

## 10. Ownership and hand-offs, by topic

The table names, for each topic, what its own files have to do with an A17 record. The owner field of a record names who owns the finding; so a topic can stand here although that field names A17 alone.

| Topic | What its owner may examine | A17 record |
|---|---|---|
| A01 | the exit codes and the start checks behind the unit's rule; one compared package | UN-09, UN-37, DD-01, DD-08 |
| A02 | `config/security.yaml` and its readers; the address of the outside service, which stands in no register; settings edited on the machine; the listener's setting; the names of variables | SE-04, SE-10, SE-11, DH-10, UN-05, DD-05, DD-08 |
| A03 | the store after a push with a new version; the second database; the logs' retention; files without rights set | DH-06, DH-07, UN-06, SE-13 |
| A04 | the token watcher's script as `root`; its crash branch; one error text | UN-03, UN-37, DD-01 |
| A05 | one error text; the clock under the candles | DD-01, DD-06 |
| A06 | the network path: the firewall rule, the guide's web server | UN-05, DD-05 |
| A13 | `deploy/resume.sh`, which the unit's comment does not name | UN-09 |
| A14 | its unit without the environment file; the sender, which drops a WARNING or INFO that fails, and its answer when switched off | UN-02, SE-05, SE-06 |
| A15 | the watchman's unit; `/health`; the evening check; the control tower's "clean"; the metrics; the dashboard's list | UN-02, UN-04, UN-06 (the logger), UN-07, UN-08, DH-03, DH-10, SE-01, SE-05, DD-02, DD-09 |
| A16 | the comparison before a push; the jobs after a push with a new version | DH-01, DH-06 |
| A19 | the missing tests of the security scripts; the tests of the market-hours guard, whose result is not established | SG-P11 (section 7.5), HD-P01 (section 6.5) |
| A20 | two clock checks without their package; the state "activating"; the report on missing services | DD-02, SE-01, UN-04, DH-08 |

The operator documents other than `DEPLOYMENT.md` belong to no topic (index rule 11); synthesis item S3 collects them.

## 11. For the discussion with Rama

Every ISSUE goes to Rama in one combined issue sheet after ChatGPT's review of this AUDIT (D-70, M4). This section lists what needs Rama's word; nothing is preselected, and no recollection of events is asked for.

### 11.1 Questions about the intent (5)

- **Q-01 (UN-07).** Was a monitor outside the machine meant to be part of the old system? The note describes one that asks the page `/health`; since 08-Jul-2026 the committed program offers that page inside the machine only. Texts of July 2026 write of the monitor as in use. Answers: yes, it was to watch the machine / it was only an idea / it was given up with the change of July 2026 / something else / OPEN.
- **Q-02 (DH-01, DH-02; IC-07, IC-08).** Was the rule against a push while the market is open meant to be enforced by a program, or to be kept by you? And which closed time was the rule in the end? The files hold 09:15 to 15:30 in two forms, 09:15 to 17:05, not before 18:15, and others. Answers: by a program / by discipline only / something else / OPEN; and the time, or OPEN.
- **Q-03 (UN-04, DH-08).** Were the security watcher and the ban setting meant to be put on a machine by a script or a written list of steps, as the trading service and the log rotation are? Answers: yes / no, by hand once / something else / OPEN.
- **Q-04 (DD-01).** In April 2026 a hook installed the packages at each push ("every push re-syncs the venv"). By the legacy texts the hook on the machine did so no longer in June 2026, and the left-over file was deleted in July 2026. In the last months: was a push meant to bring the packages up to date, or was that to be done by hand? Answers: by the push / by hand / not decided / something else / OPEN.
- **Q-05 (DD-05; IC-17).** Which text was meant to be followed for a deploy in the last months: `DEPLOYMENT.md`, the README, the older guide that the map names (`docs/06_deployment_guide.md`), the campaign practices, or none of them? Answers: one of them / none / something else / OPEN.

### 11.2 Contested readings ({{N_CONT}})

{{KD_LIST}}

### 11.3 Open items that are not asked again

A01-02 (DD-08), A01-04 (UN-32, UN-37), A01-09 (SE-37), A01-16 (no A17 record; UL-S017), A01-20 (DD-07), A02-09 (SE-04), A02-13 (UN-05, DD-05), A03-04 and A03-05 (DH-06, DH-09), A03-09 (UN-10), A03-46 (SE-08), A03-49 (no A17 record), A03-51 (SE-08), A04-13 and A04-17 (context only: UN-37, DD-10), A06-06 and A06-07 (UN-05, DD-05), A07-29 (DH-10, DD-08), A09-62 (no A17 record; UN-32 speaks of the restarts), A16-06 (DH-01). Where a record stands beside another entry, it holds what this AUDIT found on the subject; no status changes.

## 12. Proposal for the Audit Findings Register

One line for each ISSUE and UNKNOWN record. MATCH records have no register entry. The register's fields on the treatment are not shown here; they are filled only after the discussion with Rama.

{{T_AFR}}

## 13. Totals and gaps

### 13.1 Totals

{{T_TOTALS}}

### 13.2 Gaps

- Runtime: nothing taken from the production machine is in the baseline, and the machine no longer exists (section 1.4). No occurrence is established; UN-10, DH-12, SE-13 and DD-10 say what stays open.
- The versions of systemd, logrotate, OpenSSH, chrony, git and the audit tools on the machine are UNKNOWN / NOT ESTABLISHED. The readings that depend on such a tool, among them those of UN-02, UN-05, UN-06, UN-08, UN-31, DH-03, DH-05, DH-10, SE-01, SE-02, SE-04, SE-07 and DD-06, rest on published manuals, on known behaviour of the tools and on the sources for Ubuntu 24.04, which fits the Python version that legacy texts give; for another version they were not tested.
- Nothing was run, so no effect was observed; the tests of the guard, the monitor and the gate were read as text only, by name and at the lines cited.
- The template of the environment file was not opened; what is said about its names comes from the approved A02 records.

## 14. Independent check, points for ChatGPT and evidence

### 14.1 Outside sources read for this AUDIT (24-Dec-2026)

- systemd 255.4, source package of Ubuntu 24.04 (`systemd_255.4.orig.tar.gz`, SHA-256 `96e75bd08c57ad40…`), read as text: `src/core/execute.c` and `src/core/service.c`, for a missing `EnvironmentFile=` and the restart after it (UN-02); `src/timesync/timesyncd-manager.c` and the manual page of `systemd-timesyncd`, for the way in which the clock is corrected (DD-06).
- logrotate 3.21.0, source and packaging of Ubuntu 24.04 (`logrotate_3.21.0.orig.tar.gz`, SHA-256 `1680947a9431de1a…`; packaging `90e42eaa5d2cd4c7…`), read as text: `logrotate.c`, `config.c` and the distribution's main file, for `rotate 0`, `maxage`, the first run and a file that two patterns match (UN-06).
- sshd_config(5) of OpenSSH 9.6p1, the version of Ubuntu 24.04 (`sshd_config.5` of the published source, SHA-256 `d904fec9e2afc780…`), for the default of `AuthorizedKeysFile` (SE-04), the first value found and the order of included files (SE-07).
- The documentation of the Python library `requests` 2.33.1, the version of REQ (`docs/user/advanced.rst`, "Timeouts", SHA-256 `616a0d2a7cd74306…`), for the time limit (SE-10).
- The manuals and release notes that the STUDY names (SG section 8, DK section 6, UL and HD at the statements).

### 14.2 The independent check

{{CHECK}}

### 14.3 Points for ChatGPT's review

ChatGPT answered the points in its review of the first version (24-Dec-2026) and asked for a change of UN-08 only; the other changes of Revision 1 stand in section 14.2. The points stand as they were asked, except point 8.

1. Whether the {{N_CONT}} contested readings (section 11.2) are stated fairly on both sides.
2. UN-06 stands beside A03 E-05. The effect of the log rotation file stays counted there; UN-06 adds the first run, the third pattern and the reading in the tool's source, and applies the KNOWN DEFECT test to a subject for which A03 held condition (b) as not established. Is it right to keep UN-06 as an ISSUE of its own with "contested", or is it only a note to A03 E-05?
3. The second start after code 5 is counted in A01 C4 and A04 TT-15, so A17 has only the MATCH row UN-37 and, for the unit's words, UN-09. Is that the right side of the line?
4. DH-01 stands beside A16 SD-07 (contested, OPEN). A16 left the market-hours part of the hook to A17. Is that the right side of the boundary?
5. DH-08 holds the missing whole route and UN-04 the installer. SG-P07 is answered in both. Is anything counted twice?
6. SE-04, SE-07, SE-08 and SE-10 are mainly weaknesses that the files themselves show; where a source says more than the files do, the record names it (IS-202, IS-070, IS-084, IS-077). Is ISSUE the right result for each?
7. Whether any record goes beyond D-07.
8. SE-14, UN-09, DH-11 and DD-09 are ISSUE (minor). Is that right for each, or does one of them belong in a MATCH row as a note? UN-08 was a fifth; since Revision 1 it is an ISSUE without this word, for the reason in its result. Is that right?
9. Whether any record repeats an earlier finding that section 5.4, 6.4, 7.4 or 8.4 leaves with its owner.

## 15. Evidence index

- The A17 STUDY and its six evidence files at `6984ced2`: `A17_UNITS_INSTALLATION_AND_LOG_ROTATION_2026-12-23.md` (UL), `A17_HOOKS_DEPLOY_CHECKS_AND_ROUTES_2026-12-23.md` (HD), `A17_SECURITY_CONTROLS_2026-12-23.md` (SG), `A17_DEPENDENCIES_ENVIRONMENT_KEYS_AND_GUIDE_2026-12-23.md` (DK), `A17_SOURCE_FILE_INVENTORY_2026-12-23.md` (FI), `A17_PRIOR_TOPIC_HANDOFFS_2026-12-23.md` (PI).
- Made with this AUDIT: `evidence/A17_AUDIT_INTENT_SOURCES_2026-12-24.md`.
- Baselines: trading-system-prod-snapshot at `970aabf3`; algocore_system at `6984ced2`.
- Working material (drafts, scripts, the helpers' findings) is not committed to `main` (D-17).
