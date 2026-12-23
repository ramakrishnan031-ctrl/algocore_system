# A17 evidence: the security monitor, copy protection, log-in, ban and audit settings

**Status:** DRAFT — evidence for the A17 STUDY. ChatGPT's review is recorded in the Topic Completion Register, entry A17.
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A17 opening commit was verified (D-70; the A17 STUDY, section 1.4).
**Purpose and scope:** The facts, with file and line references, of the security controls that A17 owns: the monitor, the approval of new log-in keys, the copy gate with its wrapper, launcher and installer, the log-in setting, the ban setting and the audit rules: what each declares, does, refuses, writes and leaves out. Statement IDs SG-S001 onward. The unit that starts the monitor is in the UL file, the hooks in the HD file, packages and environment names in the DK file.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone and from a plain copy of it without the excluded files, with grep, sed, awk and scripts that read the files as text; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no machine, broker, scanner, webhook or other endpoint was contacted. External manuals, read on 23-Dec-2026, are named where a statement uses them (section 8).
**Related documents:** the A17 STUDY (`A17_STUDY_2026-12-23.md`); the other A17 evidence files; the Decision Register, D-07, D-21 and D-70; the Master System Investigation Index, entry A17.

## 0. Conventions

- Labels, statement prefixes, file abbreviations and the placeholders `PROJ`, `VENV` and `ACCT` are those of the UL file, section 0. S is a statement, U an UNKNOWN, P a point for the AUDIT. Addresses, fingerprints and account codes that stand in legacy files are not written down.
- **Boundary (D-70):** `config/security.yaml` is A02's file; its keys are read here as the input of A17's programs. The Telegram notifier, the alert files and the alert watcher are A14's; the reports, the control tower and the dashboard are A15's; the daily checks that read the monitor's files are named at the interface only.
- **D-07:** this file describes how declared controls work. It is not an investigation of credentials or of an event on the machine. Legacy reports of such investigations are named only for the state of the machine that they record.

## 1. The controls side by side (question 5)

- SG-S001 FACT:

| Control | File | What it does | Stops something | Put on the machine by |
|---|---|---|---|---|
| Security monitor | SMN, started by SEV | reads the log-in log, file contents, sessions and audit records about once a minute; reports | no | no file installs SEV (UL-S027) |
| New key approval | ASK | makes the keys now on the machine the accepted ones | no | part of the project folder |
| Copy gate | CPG, RCP | decides whether a copy may start; gives time-limited permissions | only through the wrapper | part of the project folder |
| Copy wrapper | CGD, RQC | takes the place of three copy commands in the search path | yes, for a copy started by name on the machine | ICP |
| Log-in setting | SSHD | refuses the log-in of `root` | yes | two commands in its header |
| Ban setting | JAIL | bans an address for an hour after five failures in ten minutes | yes, for a time | nothing written but its path |
| Audit rules | AUD | record who changed which file and who ran a copy command | no | ICP; a command in its header |

- SG-S002 FACT, the stated intent: the monitor is "alert-ONLY … It NEVER blocks access (per Rama's choice — key-only SSH is the gate; this just observes and alerts) and NEVER crashes its caller" (SMN L5-7; `config/security.yaml` L8). The copy protection blocks copies from the machine to a PC unless a permission was asked for (`config/security.yaml` L141-145).
- SG-S003 FACT: "key-only" log-in, which SMN L6, `config/security.yaml` L8 and JAIL L4 and L8 name as the real gate, is set by no file of the baseline: SSHD holds one active line, `PermitRootLogin no` (L13). HISTORICAL: `docs/audit/q8_vm_security_breach_forensics_14jul2026.md` L76 found it on the machine in a file of the system image, `60-cloudimg-settings.conf`, and `docs/audit/integrity_audit_2026.md` L4297 says that the running log-in service had passwords and `root` switched off on 1 August 2026.
- SG-S004 FACT, how the parts came: monitor, SEV, JAIL and AUD on 19-Jun-2026 (a701b0d); SSHD the same day (c040722); copy protection on 20-Jun (b58dfca); ASK on 28-Jun (033ae58). The last change of SMN at the baseline is of 23-Aug-2026 (195436b); JAIL, SSHD and the three files of the wrapper have not changed since June.

## 2. The security monitor (question 8)

- SG-S010 FACT, start: three modes, `--watch`, `--report` and `--baseline`, at most one of them; none means the same as `--watch` (L1337-1402). `--baseline` runs all checks, stores the state and sends nothing (L1376-1382). `--report` prints the findings and stores nothing (L1361-1374). With `security.enabled: false` the first and the third end at once with 0 and write nothing, not even the last-run file (L1354-1356).
- SG-S011 FACT, settings: the program reads `config/security.yaml` with its own reader (L151-183), because a key of its own in `system_config.yaml` would stop the trading program (L29-32). A missing file or any error gives a warning in the log and the values written in the program (L177-180), which are "enabled" and close to the file's values. Unknown keys are ignored. An empty or missing list of watched files gives the program's own list, which lacks the log-in drop-in file that the committed list has (L181-182, L213-224; `config/security.yaml` L128).
- SG-S012 FACT, accepted keys: if `data_store/security/ssh_key_baseline.json` exists and holds a list, it replaces the committed fingerprint and number (L186-210). It is written by ASK only and is not tracked by git, so a deploy cannot undo it (L189-196).
- SG-S013 FACT, the ten checks, each run in its own `try` so that an error in one leaves the others (L1315-1333):

| # | Check | Input | Reports | Severity |
|---|---|---|---|---|
| 1 | log-in keys (L634-668) | the key file, `ssh-keygen -lf` | file missing; content changed; a key that is not accepted; more keys than accepted | CRITICAL |
| 2 | new address (L671-683) | the log-in log, last 15 minutes | first successful log-in from an address | WARNING |
| 3 | failed log-ins (L686-692) | the log, last hour | more than 500 | WARNING |
| 4 | attempts as `root` (L695-701) | the log, last hour | more than 400 | INFO |
| 5 | `sudo` commands (L704-718) | the log, last 15 minutes | a command that does not begin with an entry of the list of 12 | INFO |
| 6 | watched files (L721-769) | the content of the listed files | changed content | by file: CRITICAL or WARNING |
| 7 | sessions (L772-794) | `sudo -n ss` | more than 2 connections | WARNING |
| 8 | copy protection switch (L797-821) | `copy_protection.enabled` | on to off; off to on | CRITICAL; INFO |
| 9 | copy without permission (L824-865) | `sudo -n ausearch`, the copy record file | a copy to the outside without a permission | CRITICAL |
| 10 | holiday file (L957-1018) | the folder `config/` | the file of this year, or from 15 December that of the next year, is missing | CRITICAL |

- SG-S014 FACT, the log: each pass reads the whole of `/var/log/auth.log` (L1302). A line is dated only by an ISO time at its start (L85, L260-267); a line without such a time is counted in every window (L279). A log that cannot be read gives an empty list, an error line in the journal and no finding (L1303-1305), so checks 2 to 5 then report nothing. No statement reads a rotated older log: after a rotation the hour and the 15 minutes start again.
- SG-S015 FACT, what counts as a log-in: "Accepted publickey for … from …" followed by digits and points (L86), that is a log-in with a key from an IPv4 address. A log-in with a password, or from an IPv6 address, adds no address to check 2.
- SG-S016 FACT, a change is reported once: for the key file and the watched files the pass that sees the change stores the new content as the known one (L639, L759). The next pass finds nothing. Only the conditions that stay (a key that is not accepted, too many keys, a missing key file, a missing holiday file) are found again. The last-run file therefore says "clean" again one minute after a change of a watched file (L1285).
- SG-S017 FACT, files that cannot be read: a watched file that is missing or unreadable keeps its old known content, raises no finding and is listed under `file_unreadable` in the state file (L754-758, L765-768; the reason is in L724-741). The program's text says that `/etc/sudoers` cannot be read by the user of the unit and "stays skipped" (L739-741), so the CRITICAL entry for it in `config/security.yaml` L129 has no effect under SEV. The names in `file_unreadable` are written nowhere else: no reader of the baseline uses them. For the key file this rule was not taken over: when it is missing its known content becomes empty (L639), and a new file with other content is then reported only by the accepted-key and number checks.
- SG-S018 FACT, `sudo`: a command is compared by the beginning of its text (L710), and only the first word after `COMMAND=` is taken (L89), so its arguments are neither compared nor shown. The committed list has `systemctl`, `cat`, `grep`, `tail`, `ss`, `ps` and six more (`config/security.yaml` L30-42): reading any file, or stopping any service, with `sudo` gives no message.
- SG-S019 FACT, sessions: check 7 counts connections, also those that have not logged in (L302-323, L776-779), and names for each address the number, user, first time and place.
- SG-S020 FACT, a call to the outside: the place is asked of a public service on the internet by an unencrypted request that carries the address (L376-409), with a limit of two seconds and a store of 30 days. This is the only call to the outside in the program itself besides the alerts, and it happens only when check 7 finds too many connections; `--report` can make it too. A02's registers of settings do not hold the address of this service because it is written in the program (L397).
- SG-S021 FACT, the switch: check 8 compares with the state of the pass before; the first pass only stores the value (L802-806). The value is read again at each start of the program, thus about once a minute.
- SG-S022 FACT, copies: check 9 asks for records of the last ten minutes or so ("recent", L537-542), keeps those since the pass before (L552), and drops those that are not outbound copies (SG-S023), those within 180 seconds of a permitted copy and those inside the time of an issued permission (L843-856). What follows: a gap of more than ten minutes between passes loses the records of the gap; a permission that was withdrawn still covers its full time, because the program looks at the issue only (L582-609); while the switch is off, a copy that did not go through the wrapper is still reported, because the check does not read the switch.
- SG-S023 FACT, which copy is outbound (L510-528): `sftp` always; `rsync` if its text names a remote end; `scp` by its options: a word with `-…t` means inbound, a word with `-…f` outbound, else a remote target. Both tests take any option word that begins with those letters, so a word such as `-lt` or `-rf` counts too. INTERPRETATION: since OpenSSH 9.0 `scp` uses the SFTP protocol by default (release notes of 8 April 2022, section 8), and a copy that a PC then starts does not run `scp -f` on the machine but the server's SFTP part, which none of the three audit rules names (AUD L45-47). For such a copy the check that CPG L24-26 and CGD L12-14 rely on would see nothing.
- SG-S024 INTERPRETATION, the unit against the program: SEV sets `NoNewPrivileges=true` (SEV L28), and checks 7 and 9 and the detail of check 7 call `sudo -n` (L309, L345, L542). The systemd manual says that this setting "ensures that the service process and all its children can never gain new privileges", and the sudo project says that the flag "prevents sudo from running as root" (section 8). Under the committed unit these calls would therefore fail, and the program turns a failure into an empty answer without a message (L322-323, L546-549): check 7 would always count zero, check 9 would never find anything, and check 8 would name no peer. Started by hand the same calls work. What was installed on the machine is not established (UL-S055 to UL-S060); see SG-S083.
- SG-S025 FACT, the holiday check: it is in this program because it is "the one process that is always on" (`config/security.yaml` L65-69; SMN L883-901). It looks at the existence of the file only, not at its content, and has three phases, each with its own message (L922-954).
- SG-S026 FACT, repeated messages: a finding is sent when it is new or comes back after more than 300 seconds; while it stays, it is sent again after 6 hours, then 24 hours, then every 7 days, never again as CRITICAL (L1146-1196; `config/security.yaml` L46-63). A changed condition has another key and counts as new (L1045-1050). The keys of checks 3 and 4 hold the hour (L688, L697), so each hour with too many attempts is a new condition and the longer waits never apply to them. The memory of messages is cut at 500 entries and 8 days (L1059-1060, L1126-1143).
- SG-S027 FACT, sending: Telegram for every severity (L1199-1208). For CRITICAL an alert file is written if Telegram's sender did not already write one (L1209-1221); the mail of the alert watcher comes from that file (A14). Its folder is the monitor's own setting `sentinel_dir` (`config/security.yaml` L121; for the gate L155), not `alerts.sentinel_dir` of `config/system_config.yaml` (L381), which the alert watcher reads; both hold the same value (A02 K-20). For WARNING and INFO there is no second way: if Telegram fails, the message is lost here except for the journal line (L1390).
- SG-S028 FACT, order and marks: the message is first noted as sent in the state (L1190), then sent (L1387-1388), then the state is stored (L1391). The result of the sending does not change the note, so a message that failed is not tried again before the next step of the ladder. If the storing fails (`save_state` has no handler, L623-627, L1391) the program ends with an error after the sending, and the next pass sends the same again.
- SG-S029 FACT, the copy record: findings of checks 8 and 9 that were sent are also written to the copy record file (L1224-1249), which the daily report reads (SG-S071).
- SG-S030 FACT, the last-run file: written at the end of each `--watch` pass, always at the same path whatever `--state` says (L1394; L79), with the time, the number of checks, the number of findings before the filter of SG-S026, the highest severity, "clean" and the names of lasting findings (L1279-1288). The number of checks is the length of the list, not the number that ran without error (L1328, L1331-1333).
- SG-S031 FACT, files that no check looks at: the list holds the key file, `sshd_config`, the log-in drop-in, `sudoers`, the units of the trading program and of the monitor, `.env`, `system_config.yaml` and `config/accounts.csv` (`config/security.yaml` L125-134). Not in it: the units of the token watcher, the alert watcher, the watchman, the watchdog and the dashboard; the drop-in folders of the units, whose files change a unit without changing the listed file (UL-S055 to UL-S060); `/etc/sudoers.d/`; the hooks; the crontab; `deploy/token_watcher.sh`, which runs as root; the ban settings and the audit rules; `config/security.yaml` itself except its switch (check 8). The audit rules cover some of these as a record only (SG-S068).
- SG-S032 FACT, end codes: 0 after every pass, whatever was found (L1398-1399). Any other code comes only from an error outside the ten checks.
- SG-S033 FACT, dependencies: `PyYAML` for the settings and `requests` for SG-S020, both loaded inside a `try`; the project's own Telegram and alert modules, likewise (L1202, L1216). Without `PyYAML` the program runs on its built-in values. System programs: `ssh-keygen`, `sudo`, `ss`, `ps`, `ausearch`.
- SG-S040 FACT, what the monitor and its tools write:

| File | Written by | Content | In git | Read by |
|---|---|---|---|---|
| `data_store/security_state.json` | SMN L623-627 | known addresses, contents, message memory, place store | no | SMN; age only: SG-S070 |
| `data_store/security/last_run.json` | SMN L1259-1295 | result of the last pass | no | the control tower (SG-S070) |
| `data_store/security/ssh_key_baseline.json` | ASK L115-118 | accepted fingerprints, number, time | no | SMN L186-210 |
| `data_store/security/copy_token.json` | CPG L186-191 | the current permission; not a credential of an outside service | no | CPG L177-184 |
| `data_store/security/copy_audit.log` | CPG L245-263, SMN L1224-1235 | one line for each decision and finding | no | SMN L555-609, `scripts/system_manager.py` L756 |
| alert files in `data_store` | SMN L1216-1219, CPG L294-298 | message for the alert watcher | no | A14 |

  State, last-run, key and permission files are each written to a second file and then renamed, without forcing them to the disk (A03 G-28); no program sets their rights, and no unit sets an umask (UL-S003; A03 G-30). The record file only grows; no file of the baseline shortens it (`scripts/output_retention.py` L67 leaves the state file alone; LRT does not name the record file, UL-S040 to UL-S045).

## 3. Approval of new log-in keys (question 8)

- SG-S045 FACT, purpose: after a rightful change of keys, to make the monitor accept them without a change of the tracked file, which a deploy would undo (ASK L4-13). "OPERATOR-RUN ONLY"; no program of the baseline calls it.
- SG-S046 FACT, steps: it lists the keys now in the key file and the difference to the accepted ones (L79-93); with no readable key it refuses with code 2 (L95-98); without `--apply` it ends with 0 and changes nothing (L100-105); with `--apply` it writes all present keys as accepted (L107-119), runs SMN with `--baseline` in a second process (L121-130) and sends a WARNING (L132-139). It ends with 0 also if the second process or the message fails; both results are printed only.
- SG-S047 FACT, width of the approval: `--baseline` stores the present content of every watched file, every address of the whole log and the present switch as known, without a message (SMN L1310-1312, L1376-1382), and it moves the time of the copy check forward (SMN L838). An approval of a key therefore also accepts every other change that the monitor had not yet reported. The message to Rama names the keys only (L133-138).
- SG-S048 FACT, "ALWAYS sends a Telegram" (L10-12, L132): the sending is tried once, a failure is printed, and there is no second way by mail, since the message is a WARNING through the notifier only (L57-67).

## 4. Copy protection (questions 5 and 8)

- SG-S050 FACT, the chain: a person types `scp`, `sftp` or `rsync` on the machine; `/usr/local/bin` stands before `/usr/bin` in the search path, so the link leads to CGD (CGD L4-8); CGD finds the real program in the system folders (L25-31), asks CPG (L33-34) and starts the real program or ends with 1 (L35-37).
- SG-S051 FACT, order of the decision (CPG L201-242): (1) from 18:00 to 08:00 always no; (2) switch off: yes; (3) more than two active sessions: no; (4) no valid permission: no; else yes. Rule 1 stands before the switch, so with the protection switched off a copy at night is still refused.
- SG-S052 FACT, the permission: RCP writes one for 15 minutes (RCP L82-94; `config/security.yaml` L149). It holds an ID, a reason, the user, and two times (CPG L118-124). It is not tied to a user, a target, a file, a direction or a number of copies: during its time any copy by any user who can run the gate is allowed. A new one replaces the old one. A reason is not required: without one "(no reason given)" is stored (RCP L53).
- SG-S053 FACT, failing safe: if CPG cannot start or ends with an error, CGD refuses (CGD L17-18, L33-37). A damaged permission counts as expired (CPG L126-131) or missing (L177-184). Damaged settings give the built-in values, which are the same as the committed ones (L69-98). In the other direction: an error in the count of sessions gives zero (L156-165), and a record that cannot be written is only a line in the log, after which an allowed copy goes on (L245-263, L311-314).
- SG-S054 FACT, two ways of counting: the gate counts different addresses (`set`, CPG L159, L165), the monitor counts connections (SMN L776). The limit is 2 in both. Three sessions from one PC are over the limit for the monitor and count as one for the gate.
- SG-S055 FACT, what the wrapper does not cover, by its own text: a copy that a PC starts (CGD L12-14; CPG L24-26). By reading: a start by the full path, or from a process whose search path does not have `/usr/local/bin` first, such as the units with their own `PATH` (UL-S002); any other program that can carry data (`ssh`, `git`, `curl`, the mail and Telegram senders). HISTORICAL: `docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md`, section 6.5, lists the same limits.
- SG-S056 FACT: CGD does not look at the direction. A copy started on the machine that brings a file in is refused under the same rules, although its text speaks of outbound copies (L11).
- SG-S057 FACT, messages: a refusal by rule 1 or 3 is recorded and sent as a WARNING; a missing permission is recorded and shown on the screen only (CPG L315-321). RCP sends an INFO for a new permission and for its withdrawal, and a WARNING for a refusal (RCP L56-99, L108-111). When Telegram does not deliver, each of these is written as an alert file for the mail (CPG L270-300), other than in the monitor (SG-S027).
- SG-S058 FACT, the switch: `enabled: false` in the tracked file makes copies free by day. A deploy sets the value back to what the commit holds. The change is noticed by check 8 of the monitor within about a minute if SEV runs.
- SG-S060 FACT, the installer ICP: it sets two files executable, makes four links, copies AUD and loads the rules (L35-55), and it can be run again. It stops at the first failing command (`set -euo pipefail`, L11), except where it prints a warning: without `augenrules` it goes on with "WARN" and the copies are then not recorded (L49-55).
- SG-S061 FACT, its own check (L57-71) prints where `scp` is found, the real program, the number of loaded copy rules and the decision of the gate. It compares nothing with an expected value: the number 0 or a wrong path ends with "Done." too. Its last lines tell the operator how to test by hand.
- SG-S062 FACT, taking it back: `--uninstall` removes the four links and leaves the audit rules, which it says (L20-33). It does not change `copy_protection.enabled`. From then on every copy is without the gate, and check 9 of the monitor reports each one that has no permission.

## 5. Log-in, ban and audit settings (question 5)

- SG-S065 FACT, SSHD: one setting, no log-in as `root` (L13). Two things are left open on purpose: no time limit for idle sessions and the default number of sessions (L10-12). The way in is two commands in its header, with a test of the syntax before the reload (L2-4); no program runs them, no file describes the way back. Its reason says "No root keys exist" (L6); HISTORICAL: `docs/audit/integrity_audit_2026.md` L4299 and L4329 record one, with a fixed command, and call the sentence wrong.
- SG-S066 FACT, JAIL: one jail, for the log-in service: five failures in 600 seconds give a ban of 3600 seconds (L25-32), read from the log-in log itself, not from the journal (L12, L29). By its own text it is "NOT a security gate" but takes away noise (L3-5). There is no list of allowed addresses, since the operator's addresses change (L13-14). No command, installer or runbook of the baseline puts the file in place, reloads the service or takes it back (HD-S070).
- SG-S067 FACT, AUD: eleven rules watch files for writing and changes of rights: `.env`, the folder `config/`, four units, the key file, `sshd_config` and its folder, `sudoers` and its folder (L15-34). Three rules record each start of `/usr/bin/scp`, `/usr/bin/sftp` and `/usr/bin/rsync` by 64-bit programs (L45-47).
- SG-S068 FACT, their use: only the three copy rules are read by a program (SMN check 9; the count by `scripts/system_manager.py` L780-790). The other eleven are a record that a person asks for by hand (L5-6). They do not record reading. Every deploy writes such records for `config/` (L11-13). The units of the watchdog, the watchman and the dashboard and the drop-in folders of units are not watched.
- SG-S069 FACT: AUD has no rule against its own change or against the loading of other rules, and sets no size or behaviour for the audit service; those stay at the defaults of the system.

## 6. Who reads the results (question 9)

- SG-S070 FACT: whether the monitor lives is judged by the age of its state file in three programs with three limits: `scripts/cron_officer.py` L74-79, more than 5 minutes; `scripts/system_manager.py` L801-808 and L869 onward, 300 seconds; `scripts/preflight/checks/security.py` L17 and L54-62, 600 seconds. The control tower reads the last-run file, with 15 minutes (`ops/control_tower/aggregator.py` L40, L54-91).
- SG-S071 FACT: the check of the system manager at the end of the day counts the lines of the copy record, calls a copy without permission or a switched-off protection a violation, and checks the switch, the number of loaded copy rules (3 or more, through `sudo -n auditctl -l`), the place of the record and the age of the state (`scripts/system_manager.py` L811-880). It does not stop trading. If the rules cannot be counted, it prints an information line only (L857-858).
- SG-S072 INTERPRETATION: because the monitor writes its state in every pass, also when the calls of SG-S024 fail, a pass that sees no sessions and no copies looks fresh and "clean" to all four readers.
- SG-S073 FACT: the checks before the market, started from the crontab, ask systemd for the state of the supporting services and may start one with `sudo -n systemctl start` (`scripts/preflight/checks/services.py` L13-14, L31-46, L71-74). For the monitor the state "activating" counts as healthy, because it is in that state most of the time (L23-28). Another check reads the switch of the copy protection and calls it CRITICAL when it is off (`scripts/preflight/checks/security.py` L65-83).
- SG-S075 FACT, tests: `tests/unit/test_security_monitor.py` (36 tests), `test_security_monitor_realert.py` (22), `test_holiday_calendar_reminder.py` (22), `test_ni15_baseline_survives_none.py` (6) and `test_copy_gate.py` (17), counted by their names, test the programs with replaced inputs. No test covers CGD, RQC, ICP, JAIL, SSHD, AUD or ASK, and none reads SEV together with SMN. The tests were not run (Phase 1).

## 7. HISTORICAL: the state on the machine

- SG-S080 HISTORICAL: `docs/SYSTEM_MAP.md` L697-704, L1806-1807 and L1820-1824 (June 2026) say that the ban service and the audit service were installed and enabled on 19-Jun-2026, the log-in setting was applied, and the copy protection was put in place on 20-Jun after a trial.
- SG-S081 HISTORICAL: on 3 July 2026 a check on the machine found the ban service with its one jail, 11 file rules and 3 copy rules (`docs/SYSTEM_MAP.md` L316). On 14 July the record of copies was empty since the trial of 20 June (`docs/audit/q8_vm_security_breach_forensics_14jul2026.md` L24).
- SG-S082 HISTORICAL: on 18 July the monitor's passes followed each other by about 60 seconds, each ending with 0, and the state file was 17 seconds old (`docs/audit/ct_guard_invariant_and_secwatcher_18jul2026.md` L104-140).
- SG-S083 HISTORICAL, evidence on SG-S024: the store of places in the state file held an outside address on 14 July (the forensics report L34). Such an entry needs a session count above the limit. The call without `sudo` was replaced by the one with `sudo` on 3 July at 18:42 (e3cb834), fourteen minutes after the store was added (cf6ecb8, 18:28). The record does not say when the entry was made, so it does not show whether the calls worked under the unit. No legacy text found compares the unit's setting with the calls.
- SG-S084 HISTORICAL: one accepted key that was no longer right gave 37 CRITICAL mails in nine days in July 2026; the present ladder (SG-S026) was built for that reason (SMN L1031-1036; `config/security.yaml` L53-55).
- SG-S085 HISTORICAL: `docs/SYSTEM_MAP.md` L741-743 calls the user of the services equal to `root`, because it may run every command with `sudo` without a password. No file of the baseline sets this right; it comes from the machine image or was made by hand (UNKNOWN). `docs/audit/integrity_audit_2026.md` L4301 notes that nothing checks the effective log-in settings again after an update of the packages.

## 8. External sources used for INTERPRETATION (read on 23-Dec-2026)

- systemd.exec(5), Ubuntu 24.04 manual page, `NoNewPrivileges=`: the sentence quoted in SG-S024.
- sudo project, "Troubleshooting": "The "no new privileges" flag is set, which prevents sudo from running as root."
- Linux kernel documentation, `no_new_privs`: set-user-ID programs no longer change the user; the flag passes to child processes.
- OpenSSH release notes, 9.0 (8 April 2022): `scp` uses the SFTP protocol by default; `-O` brings the old protocol back. Which version the machine had is UNKNOWN (SG-U03).

## 9. UNKNOWN / NOT ESTABLISHED

- SG-U01: whether the installed SEV had the setting `NoNewPrivileges`, and thus whether checks 7 and 9 ever worked under it (SG-S024, SG-S083).
- SG-U02: which of the seven controls were in force at the baseline, a commit of 11-Sep-2026; the last legacy statements are of July and August.
- SG-U03: the version of the log-in service and of the copy programs on the machine, on which SG-S023 depends.
- SG-U04: the rights and the content of the files under `data_store/security/`, and whether the operator's key file existed at the baseline (`config/security.yaml` L108-112 says that it was written on 26-Jul-2026).
- SG-U05: whether password log-in was off at the baseline; texts of 14 July and 1 August 2026 say so (SG-S003).

## 10. Points for the AUDIT

- SG-P01: the unit's setting against the program's `sudo` calls, and the silence of a failed call (SG-S024, SG-S072).
- SG-P02: copies that a PC starts, against the text that says they are found afterwards (SG-S023, SG-S055).
- SG-P03: the approval of a key that also accepts all other changes (SG-S047).
- SG-P04: the watched list against what decides how the system runs: drop-in folders, root's script, other units, hooks, crontab (SG-S031); a listed file that can never be read (SG-S017).
- SG-P05: a change that is reported once, with one try for WARNING (SG-S016, SG-S027, SG-S028).
- SG-P06: "key-only" as the named gate without a file that sets it or a check that proves it (SG-S003, SG-S085).
- SG-P07: ban settings and log-in settings without a written way in or back; SEV without an installer (SG-S065, SG-S066, UL-S027).
- SG-P08: the permission's width and the different counting of sessions (SG-S052, SG-S054).
- SG-P09: a withdrawn permission still counts for the monitor (SG-S022).
- SG-P10: an outside address sent to a public service without encryption (SG-S020).
- SG-P11: no test for the scripts and settings under `deploy/security/` and for ASK (SG-S075).
