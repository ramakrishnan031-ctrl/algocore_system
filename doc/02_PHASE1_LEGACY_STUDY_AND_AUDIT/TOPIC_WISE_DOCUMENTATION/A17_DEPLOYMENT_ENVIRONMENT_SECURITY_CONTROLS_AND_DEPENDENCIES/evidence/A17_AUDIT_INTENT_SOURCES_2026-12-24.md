# A17 evidence: intended-behaviour sources for the A17 AUDIT

**Status:** APPROVED — the intent-sources evidence file of the A17 AUDIT (Document 04, section 4, step 6; D-70, M3), Revision 1, approved by Rama on 2026-12-24 with the A17 topic package (Decision Register, D-71). Checked by the independent helpers and corrected (AUDIT, section 14.2); passed by ChatGPT's step-7 review (24-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 24-Dec-2026: written by Claude with the AUDIT. Revision 1, 24-Dec-2026: IS-172 and IC-11 corrected with Revision 1 of the AUDIT (their source speaks of the cron lines of the AI tool, not of the tool itself). No row was added or taken out. Approved by Rama on 2026-12-24 with the A17 topic package (Decision Register, D-71): status marked APPROVED; content unchanged.
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A17's units, installer, log rotation, hooks, deploy checks, routes, security controls, package lists, environment names and guide, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A17 subjects.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone and from a plain copy of it without the excluded files, with grep, sed, scripts that read the files as text, and read-only `git` commands; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and none of them was opened (D-07); nothing in the clone was written, run, imported, tested or installed; no machine, broker, scanner, webhook or other endpoint was contacted and no web page was read for this file. Project records: algocore_system `main` at `6984ced2845ab90cbd79c9ff7c2c1ac8b51709b6` (written `6984ced2`), read only.
**Related documents:** the A17 STUDY (`A17_STUDY_2026-12-23.md`) and its six evidence files, cited for what they record, never as intent; `A17_AUDIT_2026-12-24.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of passages with one subject. Numbers have gaps between the families. Line numbers are at `970aabf3`; a path that begins with `NEW:` is a file of algocore_system at `6984ced2`. For a document in Word format the paragraph is given, counted from 1 without the empty ones.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4).
- Quoted words stand in the named file at the named lines. A script compared every row with those lines (194 rows, no difference left). In quotations long dashes, arrows and line breaks can be written in a simpler form, and markup is left out.
- "Cited by" lists the AUDIT records that name the row, the conflicts (IC) and "section 4" where the table of section 4 of this file names it; a script filled it. A row without a record says so.
- Short names are those of the AUDIT, section 1.7. No account identifier, server address, key fingerprint, e-mail address or machine path is reproduced: where a cited document contains one, the row says only what the passage is about. Texts whose subject is the exposure of a credential are not used (FI-S030, D-07).

## 2. Sources by family

### 2.1 The units' own texts

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-001 | TSV L2, L15-17 | the service: "(paper/live mode)"; "Headless (no --interactive)"; "any accidental prompt fails fast instead of hanging" | UN-09, UN-30 |
| IS-002 | TSV L22-23 | the stop: "Send SIGINT on stop so main.py's Ctrl+C handler runs"; "(clean shutdown, SHUTDOWN event, DB flush)" | UN-31 |
| IS-003 | TSV L27-28 | the restart: "only restart on non-zero exit (crash/error)"; "Exit 0 = holiday guard shutdown or normal EOD completion -- no restart" | UN-32, IC-01 |
| IS-004 | TSV L29 | "Exit 3 = startup check failure (would loop on same failure) -- no restart" | UN-32, UN-37, IC-01 |
| IS-005 | TSV L30-31 | "Exit 4 = HALT: kill switch active, manual --resume required -- no restart"; "otherwise systemd hammer-restarts on the same SOFT_KILL; 18-Jun crash-loop" | UN-09, UN-32, IC-01 |
| IS-006 | TSV L32 | "Exit 1/2 = runtime error/crash -- restart so system can recover mid-day" | UN-32, IC-01 |
| IS-007 | TSV L42 | the four lines at the end are called "Security hardening" | UN-03 |
| IS-008 | TKV L2 | the token watcher: "auto-start on fresh token" | UN-36, IC-03 |
| IS-009 | SEV L3-6 | the security watcher: "one monitoring pass and exits 0, systemd restarts it ~60s later"; "Rising NRestarts is NORMAL (it's a heartbeat, not a crash-loop)"; "must be Type=simple" | UN-04, UN-33 |
| IS-010 | SEV L7 | what it watches: "auth.log + file integrity + alerts" | SE-32 |
| IS-011 | CWS L2, L5-6 | the watchdog: "NOT installed by default"; "Runs under systemd (NOT cron) so it cannot fail the same way as the cron jobs it watches"; "Alerts via a CRITICAL sentinel" | UN-04, UN-34 |
| IS-012 | CWT L1-4 | the timer: "fires the watchdog daily at 19:30 IST"; "OnCalendar uses the system timezone (the VM is Asia/Kolkata). Persistent=true catches a missed run after downtime" | DD-07, UN-34 |

### 2.2 The installer, the log rotation and the external monitor

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-020 | INS L2-4 | "install trading-system + token-watcher systemd units on the VM, plus the iptables ACCEPT for the webhook listener port" | UN-04, UN-35, IC-05 |
| IS-021 | INS L6-7 | "Idempotent: re-running replaces the unit files, reloads systemd, and inserts the firewall rule only if it is not already present" | UN-04, UN-05, UN-35 |
| IS-022 | INS L8, L49 | "Does NOT start trading-system directly -- token-watcher handles that"; "trading-system starts only when fresh token lands" | UN-35, IC-03 |
| IS-023 | INS L35-39 | the rule for port 5000: "position 6 on this VM as of 2026-04-27"; "Insert an ACCEPT for tcp/5000 at position 5 (just before the REJECT)"; "iptables -C makes the insert idempotent" | UN-05, IC-05, IC-06 |
| IS-024 | INS L46 | "Persist the live ruleset so it survives reboots and image rebuilds" | UN-05, DH-08 |
| IS-025 | INS L64-65 | the closing lines: "waits for token_watcher trigger (Restart=on-failure for crash recovery)"; "start manually when ready" | UN-35, IC-03 |
| IS-026 | LRT L3, L6-7 | the log rotation: "RETENTION-ONLY policy"; "RotatingFileHandler (50 MB, 5 backups per file)"; "Rotation is owned by the Python process" | UN-06, IC-04 |
| IS-027 | LRT L7-10 | its purpose: "deleting files older than 30 days so the logs/ directory does not grow unbounded"; "Do NOT enable `rotate`, `compress`, or `copytruncate`" | UN-06, IC-04 |
| IS-028 | UPT L3, L36 | "External uptime monitoring for the trading system VM via the `/health` endpoint"; "If not already open" | UN-07, IC-05 |

### 2.3 The hooks, their guard and the scanner

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-030 | POST L2-5 | "AUTO-INSTALL the crontab"; "THIS IS THE LIVE HOOK"; "runs on every push to main: checkout, then crontab auto-install" | DH-03, DH-30, IC-17 |
| IS-031 | POST L13-20 | the file and the installed hook "must stay byte-identical"; "Nothing auto-installs this file"; "Editing without re-arming silently recreates the very drift this header documents"; "chmod +x" for the installed copy | UN-08, DH-12 |
| IS-032 | POST L22, L33, L39 | "A crontab swap does NOT disrupt in-flight jobs"; "belt-and-suspenders: regen from the DEPLOYED registry, verify == deployed canonical"; the last line "Deployment complete." | DH-03, DH-30 |
| IS-033 | PRE L3-8 | "NOT INSTALLED by default"; "chmod +x" for the installed copy; "Arm in DRY-RUN first"; "BREAK-GLASS (restore deploys instantly)" | UN-08, DH-01, IC-08 |
| IS-034 | PRE L11-12, L51 | the crontab guard: a crontab edited by hand "is UN-PUSHABLE"; "blast-radius bound"; "push doesn't touch cron" | DH-04 |
| IS-035 | PRE L29-31 | the market-hours guard: "Rejects a push during 09:15-15:30 IST so a deploy cannot swap code under a live session"; "HARD reject and deliberately does NOT honour CRON_GUARD_DRYRUN" | DH-01, DH-02, DH-31, IC-07, IC-08 |
| IS-036 | PRE L36-46 | the older guard: "it had NEVER been live"; the present one: "A missing guard file FAILS OPEN" | DH-01 |
| IS-037 | MHG L17-20 | why before the push: "git ignores post-receive's exit status"; "leaving bare != tree: a half-deploy, which is worse than no guard at all"; "pre-receive rejects cleanly and nothing moves" | DH-03, DH-31 |
| IS-038 | MHG L22, L35-36 | "Holidays are deliberately NOT consulted"; "FAIL OPEN (allow)"; "an operational convenience, not a security control" | DH-02, DH-31, IC-07 |
| IS-039 | PCM L2-4, L15-17 | the hook before a commit: "friction-remover so a normal commit never trips the pre-receive equality guard"; "BLOCK committing a real credential"; "Priority guard: runs first"; "chmod +x" for the installed copy | UN-08, DH-05, DH-12, DH-35 |
| IS-040 | SSC L4-6 | the scanner: "Blocks a commit that stages a real credential"; "A real `.env` file must never be committed"; "PATTERN scan (any staged text file)" | DH-05, DH-34 |
| IS-041 | SSC L16, L20, L23 | "FAIL CLOSED: an un-inspectable .xlsx is BLOCKED"; "Findings NEVER contain the secret value"; "Deliberately conservative to avoid false positives" | DH-05, DH-34 |

### 2.4 The two deploy scripts

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-045 | DAS L5-7 | "A LIGHTWEIGHT pre-deploy assertion — a tripwire, NOT a heavy gate. It BLOCKS a deploy only on a BLOCKER-class failure (database integrity · schema-version parity · trading/capital correctness)" | DH-07, DH-12, IC-09 |
| IS-046 | DAS L7, L11 | "Monitoring / reporting / observability defects are WARNINGS that never block"; "DB reads are strictly READ-ONLY" | DH-33 |
| IS-047 | DAS L5-20 | the end codes that the text lists: 0 and 2 only | DH-07 |
| IS-048 | DPF L3-5 | "operator preflight before any market-window-gated action (deploy / restart)"; "the VM is the AUTHORITATIVE clock and market-state source" | DH-12, DH-32 |
| IS-049 | DPF L12, L15, L18 | "/skew/ <= tolerance (default 120s) else FAIL LOUD"; "Market-gated action while market OPEN -> FAIL LOUD"; "for VISIBILITY only" | DH-02, DH-32, IC-07 |

### 2.5 The files of the command-line AI tool and the evening check of the deployed files

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-050 | TCA L9 | "Hard limits are ENFORCED by `.claude/settings.json`" | DH-11 |
| IS-051 | TRD L4, L20, L34 | the copies exist "so a VM rebuild restores governance"; the cron lines stand "in the PERSONAL TOOLING section"; "keep these in sync with the live files" | DH-08, DH-11, IC-11 |
| IS-052 | `scripts/system_manager.py` L1117-1120 | the evening check of the deployed files: "Its integrity was inherited from DISCIPLINE and never from a check"; "a stray .py" | UN-03, UN-08, DH-03, SE-04 |

### 2.6 The security monitor and the approval of keys

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-060 | SMN L5-7 | "alert-ONLY VM security watcher. It NEVER blocks access (per Rama's choice — key-only SSH is the gate; this just observes and alerts) and NEVER crashes its caller" | SE-07, SE-11, SE-32, section 4 |
| IS-061 | SMN L9-24 | the list of ten checks with a severity for each | SE-02, SE-04, SE-12 |
| IS-062 | SMN L26 | the log is read through the "group `adm`" | SE-32 |
| IS-063 | SMN L43-44 | `--report`: "NO alerts, NO state writes"; `--baseline`: "capture current state as known-good (no alerts). Run once at setup." | SE-03, SE-32 |
| IS-064 | SEC L66-84; SMN L914-916, L986-990, L1014-1017 | the reason why the holiday check is in this program: "the one process that is always on"; the dates: "only Rama can commit them", in "the window Rama reserves for this"; the number of messages: "so this can raise at most three CRITICALs per file per year"; the messages themselves: "This is the SECOND and LAST escalation"; no "further warning after this one"; "you get at most TWO CRITICAL notices" | UN-04, SE-14, SE-37, section 4 |
| IS-065 | SMN L1045-1049, L1052, L1117-1119 | the rule for repeated messages: "every Finding.key encodes the IDENTITY of the condition"; "change to what is wrong produces a DIFFERENT key"; "IT DOES NOT GO QUIET"; and in each repeated message: "If anything about the condition changes it"; "gets a new alert identity and fires at full severity again" | SE-05, SE-12, SE-30 |
| IS-066 | SMN L1211-1212 | "every CRITICAL produces EXACTLY ONE sentinel" | SE-05, SE-31, IC-14 |
| IS-067 | SMN L1398 | "exit 0 always (watcher must keep running); severity is in the alerts" | SE-32 |
| IS-068 | SMN L830 | the check of copies: "Best-effort: silently no-ops if auditd/ausearch is unavailable" | SE-01 |
| IS-069 | SMN L514, L525 | inbound pushes do "NOT false-fire"; for `rsync`: "any remote endpoint" | SE-02 |
| IS-070 | SEC L8 | "Alert-ONLY. Nothing here blocks access — key-only SSH is the gate." | SE-07, SE-32 |
| IS-071 | SEC L13, L25 | sessions: "ALERT (never block) if exceeded"; a new address: "nudge, NOT a block" | SE-01, SE-08, SE-12 |
| IS-072 | SEC L97, L113-115 | the accepted key: "After ANY legitimate SSH key rotation, run `approve_ssh_keys --apply`"; "It is NOT blanked, because an empty allow-list makes check_authorized_keys skip the unexpected-key test entirely"; "silently disabling the check is worse than a wrong value" | SE-03, SE-11, SE-38 |
| IS-073 | SEC L123-124 | the watched files: "hash, not mtime, so a no-op git deploy does not false-alarm" | SE-04, SE-39 |
| IS-074 | ASK L10-11 | the approval: "durable across deploys"; "It ALWAYS sends a Telegram so a re-baseline can NEVER happen silently" | SE-03, SE-06, SE-38 |
| IS-075 | ASK L13-15 | "OPERATOR-RUN ONLY — never invoked by the monitor itself"; without `--apply` "NO change, NO Telegram" | SE-38 |
| IS-076 | SEC L44-46, L48-63 | repeated messages: "[1, 4, 28] = 6h, then 24h, then 7d forever"; "every repeat after the first is downgraded out of CRITICAL"; a condition that was absent for 300 seconds "counts as a RECURRENCE" | SE-14, SE-30 |
| IS-077 | SMN L15-16, L367-371 | the place of an address: "per-IP breakdown enriched with best-effort GeoIP"; no list of places is installed, so a free service is asked; "never blocks or delays the alert on lookup failure" | SE-10 |
| IS-078 | SEC L41-42; SMN L303-306, L534-535 | the monitor's own calls through `sudo`: "needs sudo for the pid column"; "sudo is required for the process/pid column"; "Needs `sudo ausearch`"; an empty answer "on any error" | SE-01 |
| IS-079 | ASK L4-5, L120-121 | the approval is to make the monitor "accept the current" key file; the second process runs "so the 'NEW SSH KEY DETECTED' (sha-changed) flag clears now" | SE-03 |

### 2.7 The copy protection

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-080 | SEC L141-143 | "VM->PC copies are BLOCKED by default"; "A hard TIME-LOCK 18:00-08:00 overrides EVERYTHING" | SE-09, SE-33 |
| IS-081 | SEC L144-145 | "Disabling `enabled` raises a CRITICAL alert. A raw scp run without a token is caught by the auditd bypass check" | SE-01, SE-02, SE-36 |
| IS-082 | CPG L10-16, L19 | "strict priority order"; the night hours "blocked ABSOLUTELY"; then the switch, the number of sessions ("-> blocked") and the permission ("must exist -> else blocked"); the record "append-only" | SE-08, SE-33 |
| IS-083 | CPG L24-26 | "a VM-INITIATED copy is hard-blocked unless a token is live. (A PC-INITIATED pull cannot be intercepted here -- security_monitor's auditd bypass check detects those.)" | SE-01, SE-02, IC-13 |
| IS-084 | RCP L7-10, L13, L20 | "the ONLY blessed way to copy off the VM"; "every off-box copy leaves a deliberate, attributable trail"; in the closed hours "NO token can be issued"; "revoke (delete) the active token now" | SE-08, SE-09, SE-33 |
| IS-085 | RQC L4 | "Mint a 15-min VM->PC copy token" | SE-08 |
| IS-086 | CGD L11-13 | "Blocks VM-INITIATED outbound copies"; "sshd invokes the real binary by absolute path, not via PATH"; "detected post-hoc" | SE-01, SE-02, IC-13 |
| IS-087 | CGD L15-17 | "FAIL-SAFE: if the gate cannot be consulted, the copy is REFUSED"; "PC->VM pushes"; "never this wrapper" | SE-34 |
| IS-088 | ICP L7-9, L29, L60 | "Idempotent"; "this cannot lock you out"; "The auditd copy_attempt rules were LEFT in place"; "expect /usr/local/bin/scp" | SE-35 |

### 2.8 Log-in, ban and audit settings

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-095 | JAIL L4, L8, L13, L17-19 | "NOT a security gate — key-only auth already blocks these"; "DO NOT add a static IP allow-list"; "SSH is key-only"; five failures within 600 seconds, a ban of 3600 seconds | DH-08, SE-07, SE-40 |
| IS-096 | SSHD L6, L10 | "#2 ONLY (Rama's decision): disable root login entirely. No root keys exist"; "Deliberately NOT set (Rama)" | SE-07, SE-40, IC-15, section 4 |
| IS-097 | AUD L3, L12-13, L39-44 | "File-integrity audit trail (the WHO/WHEN)"; ".env is NOT in git, so any env_change is always a manual/out-of-band edit"; the copy rules "flagged by security_monitor.check_copy_bypass()"; the check looks for "source mode / a host:path destination" | SE-02, SE-04, SE-41 |

### 2.9 Texts of other topics' files on these controls

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-098 | `alerts/telegram_notifier.py` L15, L19-21, L285, L373 | the master switch for Telegram "silences ALL alerts (main app AND cron) with no exceptions"; "when disabled the notifier is a silent no-op — no sentinel, no HTTP"; a failed message: "INFO/WARN: drop on failure", after repetitions "up to max_retries" | SE-05, SE-06, IC-14 |
| IS-099 | CPG L271, L276-277 | "EMAIL FALLBACK for every copy audit alert"; "when Telegram did NOT deliver (notifier missing/ unconfigured, disabled, or the send failed)" | SE-06, IC-14 |

### 2.10 The package lists and the guide DEPLOYMENT.md

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-100 | REQ L1-2 | "pinned runtime dependencies"; "Update pins after each venv rebuild; record exact versions from `pip freeze`" | DD-01, DD-02, DD-03, DD-10, DD-30 |
| IS-101 | REQ L8, L12, L15 | kiteconnect: "DO NOT upgrade without full regression test"; pyotp: "verify vs `pip freeze` on venv rebuild"; waitress: "production WSGI server" | DD-01, DD-30, DD-32 |
| IS-102 | RQD L3, L7, L21 | "Production VMs should NOT install this file"; "PINNED AND CAPPED"; "Do NOT relax these to `>=`" | DD-03, DD-09, DD-31, IC-18 |
| IS-103 | DEP L4-5 | "This file is the single point of truth for the post-F.1 deploy story" | DD-05, IC-17 |
| IS-104 | DEP L39, L68, L91-92 | "Pre-deploy diff check (MANDATORY)"; "Each step is idempotent"; "Units remain disabled and inactive at this point"; "Enable only after Gate D of Monday's paper trial passes" | DD-05, IC-03 |
| IS-105 | DEP L115-117 | without `.env`: "the service will start but every broker/notify call fails with a cryptic `KeyError`" | UN-02, DD-08, IC-02 |
| IS-106 | DEP L228 | starting on the arrival of the token "is NOT implemented" | DD-05, IC-03 |
| IS-107 | DEP L94-107; DEP L143-165 | the log rotation is installed by hand, with a dry run; the crontab is replaced by hand | UN-06 |
| IS-108 | DEP L209-222 | taking back: a table with units, log rotation, crontab and two settings files; below it "git revert" and a push for the code | DH-09 |
| IS-109 | DEP L243, L254, L264-272 | the clock: "slew mode required"; "`systemd-timesyncd` slews drift < 1s by default"; for chrony "`-1` as the second argument disables stepping after the initial sync"; "never step at runtime" | DD-06 |
| IS-110 | DEP L300-301, L306-307 | the web server: the program "binds to" the loopback address, "localhost only"; "Do not expose this port directly to the internet" | DD-05, IC-05, IC-06 |
| IS-111 | DEP L402-403 | "must be locked down before production use"; "before Week 2 of live trading" | DD-05, IC-06 |
| IS-112 | CFG L332-333 | the setting for the listener: it "relies on require_hmac=true plus firewall/security-group restrictions" | DD-05, IC-06 |
| IS-113 | CFG L336 | "require_hmac: false" | DD-05 |

### 2.11 The other guides

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-120 | `docs/06_deployment_guide.md` L7-13, L26-33 | the first set-up: Ubuntu 22.04 or later, ports 5000 and 8080, "python3.11", "timedatectl set-timezone Asia/Kolkata" | UN-07, DD-04, DD-07, IC-16 |
| IS-121 | `docs/06_deployment_guide.md` L48-60 | the names in `.env` and "chmod 600" | DD-08 |
| IS-122 | `docs/06_deployment_guide.md` L174-200 | UFW opens 5000 and 8080; the hook "auto-deploys to the working directory" | UN-07, IC-05 |
| IS-123 | `docs/disaster_recovery.md` L189-227 | the rebuild: "Configure systemd service"; the hooks are "all git-tracked and re-installable"; the guard before a push "intentionally NOT installed" | DH-08, DD-04, DD-08, IC-16, IC-17 |
| IS-124 | `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L14-16, L374-375 | April 2026: "auto-start on boot, auto-restart on crash"; "Open firewall port 5000"; "after 3 failures in 300s, systemd stops trying. Good." | IC-03 |
| IS-125 | `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L348-349, L379 | "Do NOT `systemctl enable` either service (Rama does Monday after first successful manual run)"; the zone "Must show Asia/Kolkata" | DD-07, IC-03 |
| IS-126 | `docs/web_claude/05_deployment/fixes/fix4_requirements_split.txt` L22-23, L77-81, L101-108 | why the test packages have a list of their own: "tests don't run in production"; its own steps "On VM (after push)" install the list on the machine and run the tests there | DD-09, DD-31, IC-18 |
| IS-127 | `docs/CONFIG_GUIDE.md` L16-18 | "Changes apply on the next service restart — NOT immediately."; "`git push` deploys code/config to the VM but also does NOT restart." | DH-10, DH-30, DH-36 |
| IS-128 | `docs/CONFIG_GUIDE.md` L15, L19, L455, L744, L800-801 | "Edit with"; "Restart to apply: `deploy/resume.sh`"; "(preferred — handles kill switch + systemd)"; "Durable: edit `trading-system.service` `ExecStart` to `--mode paper`"; "Tokens/chat IDs live in `.env` + the systemd drop-in, never in this file." | UN-09, DH-10, DD-33, IC-12 |
| IS-129 | `docs/web_claude/05_deployment/step2_vm_venv_and_first_run.txt` L14, L77-87 | April 2026: Python 3.14.3 for the environment of the machine of that time | DD-04, IC-16 |
| IS-130 | `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L368-370 | April 2026, among the troubles of a start: "EnvironmentFile=... not found"; "Permissions must allow service user (ubuntu) to read." | UN-02, IC-02 |
| IS-131 | `docs/web_claude/06_live_operations/monday_paper_playbook.docx` par. 8, par. 146 | April 2026: "Do not push code during market hours. Not even a comment fix."; "NEVER git push during market." | DH-01, IC-08 |
| IS-132 | `docs/web_claude/05_deployment/step4a_systemd_restart_test.txt` L463-466 | April 2026, on a limit for the journal: "not our scope" | UN-06 |
| IS-133 | `docs/CONFIG_GUIDE.md` L748-750 | "I want to silence all alerts temporarily"; "CRITICAL email sentinels are a separate path" | SE-06, IC-14 |
| IS-134 | `docs/foundation_engineering_rules.md` L258, L262; REQ L9; `docs/web_claude/03_audit_responses/full_system_audit_2026-04-26.md` L156-164 | the project's rule "Version Freeze": "Freeze Python version. Pin all dependency versions."; its rule "Zero Manual Intervention": "Everything automated and verified."; a package that is imported and not listed: "HIGH (Foundation Rule 5: Version Freeze)" | DH-08, DD-02, DD-03, DD-04, IC-16 |
| IS-135 | `docs/CONFIG_GUIDE.md` L605-607, L625-627 | two settings of a strategy file, the target and the switch, are changed by "commit → push → restart" | DH-10, IC-12 |

### 2.12 README, PATHS and the system map

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-140 | `README.md` L16, L19-21 | DEP is "how a change actually reaches the VM"; "Deploy ≠ restart"; "After 17:05, before 08:15" | DH-02, DD-05, DH-30, IC-07, IC-17 |
| IS-141 | `PATHS.md` L263 | the firewall of the machine, July 2026: iptables, kept by "netfilter-persistent" | IC-05 |
| IS-142 | `PATHS.md` L616 | 23-Jun-2026: the crontab check before a push is not installed, "by choice" | DH-01, IC-08 |
| IS-143 | `PATHS.md` L636-655 | September 2026: a push only with the commit and the branch written out | DH-02 |
| IS-144 | `PATHS.md` L219-226 | the operator runs DPF before a deploy | DH-32 |
| IS-145 | SMAP L389 | "deploy ≠ restart" | DH-30 |
| IS-146 | SMAP L425-427 | the hook after a push "auto-installs" the crontab; the crontab check before a push: "DEFERRED — NOT installed (deliberate, 23-Jun)" | DH-01, IC-08, IC-17 |
| IS-147 | SMAP L521 | the log files: "Plain FileHandler (not Rotating); a cron deletes" | IC-04 |
| IS-148 | SMAP L655-663 | the table of services; for the trading service "RestartPreventExitStatus=3 4" | UN-04, UN-10, IC-01 |
| IS-149 | SMAP L718-721 | the copy protection: a pull that the PC starts "cannot be hard-blocked"; it is "detect+alert only" | SE-02, IC-13 |
| IS-150 | SMAP L735-736 | "Never add an 18:00–08:00 SSH lock — that IS Rama's off-market deploy window" | SE-40, section 4 |
| IS-151 | SMAP L795-796 | the older guard for market hours: "the guard has never been live"; "manual discipline only" | DH-01 |
| IS-152 | SMAP L1802-1803 | "modern scp's sftp-subsystem path may evade the execve rule" | SE-02, IC-13 |
| IS-153 | SMAP L396-404 | the zone of the machine and its Python environment, June 2026 | DD-04, DD-07, DD-09, DD-10, IC-16, IC-18 |
| IS-154 | SMAP L411-421 | the four lines of the private tool are in the "live crontab only" | DH-11, IC-11 |
| IS-155 | SMAP L1365, L1367 | the audit of 05-Jul-2026: the firewall rule narrowed to one source; no log rotation for the program's logs on the machine; the hook on the machine without a package step ("no venv/pip sync"), an open item rated "[MED]"; difference between units | UN-05, UN-06, UN-10, DD-01 |
| IS-156 | SMAP L662, L696-725 | the controls as the map lists them: the watcher is a "file-integrity monitor"; the audit rules watch `.env`, `config/`, units, keys and `sudoers`; "git push (ssh) + interactive ssh are NOT wrapped" | SE-04, SE-08, SE-13 |
| IS-157 | SMAP L1717-1718, L1805-1806 | 20-Jun-2026: the copy protection first as detection only ("Rama's choice"), then the block, with "Rama's go-ahead" | SE-35, section 4 |

### 2.13 Practices, runbooks and calendars

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-160 | `docs/campaign_practices.md` L1571 | "THERE IS NO PARTIAL DEPLOY" | DH-10, DH-30, IC-12 |
| IS-161 | `docs/campaign_practices.md` L1693-1694 | "No push before 18:15 IST"; "the book is flat, and Rama flattens MANUALLY" | DH-02, IC-07, section 4 |
| IS-162 | `docs/campaign_practices.md` L1660 | "The VM is not a git checkout" | DH-03 |
| IS-163 | `docs/chatgpt_project_clarification.md` L380-397 | the rules for a deploy, 10-Jul-2026: restarts "never 09:15–15:30"; "`scripts/deploy_preflight.py` refuses a mid-session deploy"; a tag and a copy of both database files before a risky deploy; "Schema bumps apply at the next boot" | DH-01, DH-02, DH-06, DH-09, DD-01, IC-07, IC-10 |
| IS-164 | `docs/chatgpt_project_clarification.md` L368 | the log rotation is retention only, beside a plain "FileHandler" | UN-06, IC-04 |
| IS-165 | `docs/phase_c_cutover_runbook.md` L14-15 | July 2026: no push from 09:15 to 17:05 on a trading day | DH-02, IC-07 |
| IS-166 | `docs/ops/offmarket_deploy_plan_03jul2026.md` L18, L46-68 | the plan of 03-Jul-2026 for one push: never from 15:30 to 17:05 ("Hard exclusion"), 09:15 to 15:30 to be avoided; when each part takes effect: the crontab "immediately on push", scripts at their "next invocation" | DH-02, DH-36, IC-07 |
| IS-167 | `docs/DEPLOY_CALENDAR_28-JUL_TO_04-AUG.txt` L942-958 | no push from 18:05 to 18:25; a push that raises the version of the database "IMMEDIATELY BEFORE an off-market boot" | DH-02, DH-06, IC-07, IC-10 |
| IS-168 | `docs/RUNBOOK.md` L103-125 | taking code back: "TEMPORARY" by hand on the machine, "DURABLE" by a revert that is pushed | DH-09 |
| IS-169 | `docs/monitoring_prevention_checklist.md` L36-37 | the deploy gate "blocks a deploy ONLY on a BLOCKER-class failure (DB integrity / schema parity / trading correctness)" | DH-07, IC-09 |
| IS-170 | `docs/audit/monitoring_hardening_15jul2026.md` L126-129 | the same gate as built: integrity, foreign keys, version | DH-07, DH-33, IC-09 |
| IS-171 | `docs/expected_alarms.md` L92-110 | evening jobs that refuse the database after a push with a new version | DH-06 |
| IS-172 | `docs/expected_alarms.md` L219-245 | the four jobs of the private tool were removed from the live crontab on 04-Aug-2026 | DH-11, IC-11 |
| IS-173 | `docs/audit/HANDOFF_30-Aug-2026_night.md` L49-58 | the approval of one push: bound to one commit and a window from 18:00 to 23:00 | DH-02, IC-07 |
| IS-174 | `docs/audit/ROLLBACK_AND_ATTENDANCE_23-Aug-2026.md` L107-118, L265-278, L314-347 | the way back: to the last commit that is proven to start | DH-09 |
| IS-175 | `docs/chatgpt_project_clarification.md` L384-385 | "Source of truth for CODE = the PC / `origin`"; "Source of truth for RUNTIME STATE = the VM" | DH-10, IC-12 |
| IS-176 | `docs/RUNBOOK.md` L94-99 | the settings folder is restored by a copy from a backup | DH-10 |

### 2.14 Audits, investigations and decisions

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-180 | `docs/decisions/ACTIONS_not_decisions.md` L17 | log-in only through the private network: "REFUSED 27-Jul-2026, deliberately"; by whom is not said | SE-07, section 4 |
| IS-181 | `docs/decisions/ACTIONS_not_decisions.md` L19 | the guard before a push: "DO NOT arm as-is" | DH-01, IC-08 |
| IS-182 | `docs/decisions/ACTIONS_not_decisions.md` L239-262 | the window after a push with a new version of the database; two ways out, neither decided | DH-06, IC-10 |
| IS-183 | `docs/audit/pre_receive_hook_investigation_20jul2026.md` L1-60, L152-175 | the investigation of the hook before a push: its comparison of the crontab "WOULD FALSELY REJECT EVERY PUSH TODAY"; the market-hours guard "is the valuable part"; in the dry run the guard still refuses; four options, none recommended | DH-01, IC-08 |
| IS-184 | `docs/audit/sweep_done_17jul2026.md` L113, L116 | the market-hours guard was moved to the hook before the push; "NOT ARMED — Rama's call"; "Arming turns on two controls, one untested" | DH-01, IC-08, section 4 |
| IS-185 | `docs/audit/integrity_audit_2026.md` L3187, L3197-3198 | the audit of August 2026: "The deployed-tree-vs-HEAD invariant has no enforcement"; "the deploy path was built for speed (hook checkout) and its integrity was inherited from discipline, never from a check." | DH-03 |
| IS-186 | `docs/audit/integrity_audit_2026.md` L3160-3162 | "push-immediately-before-boot is a PROCEDURE (calendar rule), not code"; "the hook has no time gate" | DH-06, IC-10 |
| IS-187 | `docs/audit/integrity_audit_2026.md` L4297-4301 | the log-in service on 1-Aug-2026: no password, no `root`; one `root` key with a fixed command; nothing checks the effective settings after an update of the packages; the message on log-in attempts as `root` has a name with the hour, so the longer waits "can never engage for this finding" | SE-07, SE-12, IC-15 |
| IS-188 | `docs/audit/ct_guard_invariant_and_secwatcher_18jul2026.md` L104-140 | the state of the monitor between two passes: "NOT A BUG" | UN-33 |
| IS-189 | `docs/audit/ROLLBACK_AND_ATTENDANCE_23-Aug-2026.md` L755-779 | exit code 5 was added on the machine by hand; the folder of additions to the unit is not watched | UN-04, SE-04, UN-37, IC-01 |
| IS-190 | `docs/architectural_audit_2026-06-01.md` L457 | "Logrotate may not match any files, meaning old logs accumulate past 30 days." | UN-06 |
| IS-191 | `docs/architectural_audit_2026-06-01.md` L485 | "any entity that can reach the webhook port can inject signals" | UN-05 |
| IS-192 | `docs/crash_test_info_04jun2026.md` L323, L326 | "No nginx/reverse proxy — direct internet-facing."; "known gap, mitigated by Oracle Cloud security group + iptables" | IC-06 |
| IS-193 | `docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md` L21 | the guide on the listener's address: "Doc contradiction (flag for G1)"; "The doc describes an intended-but-unimplemented" | IC-06 |
| IS-194 | `docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md` L196 | the audit rules: "forensic **record-only**, not a blocker" | SE-41 |
| IS-195 | `docs/audit/q8_vm_security_breach_forensics_14jul2026.md` L62, L76, L84 | the user of the services may use `sudo` without a password; passwords for log-in are off by a file of the system image; the provider's console as the way in | UN-03 |
| IS-196 | `docs/audit/operator_backup_and_ssh_27jul2026.md` L91-141 | log-in, firewall and the way in after a mistake, July 2026 | SE-07 |
| IS-197 | `docs/audit/alert_stream_fixes_26jul2026.md` L41-103 | the approval of a changed key as it was used in July 2026 | SE-03 |
| IS-198 | `docs/audit/security_items_scoped_25jul2026.md` L43, L72 | the rights of `.env`: 600 | DD-08 |
| IS-199 | `docs/web_claude/03_audit_responses/deep_system_audit_2026-04-24_closure.md` L209 | "add DEPLOYMENT.md note requiring slew mode" | DD-06 |
| IS-200 | `docs/MASTER_PENDING_30-Jul-2026.md` L203-214 | the entry on the paths of DEP: closed, "NO EDIT MADE" | DD-05 |
| IS-201 | `docs/approvals/preflight/21-Jun-2026/AUTHENTIC/README.md` L22-25 | `ntplib` was not installed on the machine ("optional install to enable"), so the clock check was skipped; the report calls the skipped checks "all correct" | DD-02 |
| IS-202 | `docs/audit/audit_05jul2026.md` L211 | the folder of additions to the unit: "one more `watched_files` row" | SE-04 |
| IS-203 | `docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md` L204, L211 | the copy protection knows three programs only; a file that is fetched by a web page "would bypass copy-protection entirely" | SE-08 |
| IS-204 | `scripts/capture_metrics_baseline.py` L121-126 | 29-Jun-2026: "psutil is absent from the VM venv"; load, memory and open files "stay -1.0 -- separate ticket, intentionally untouched here" | DD-02 |

### 2.15 Locked decisions

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-205 | `docs/locked_decisions.yaml` L195-205 | question 2: "NO ENCRYPTION ANYWHERE" | SE-10, section 4 |
| IS-206 | `docs/locked_decisions.yaml` L1971 | a file of failed messages: "operator uses logrotate" | IC-04 |
| IS-207 | `docs/locked_decisions.yaml` L2151 | a second log: "file rotated by operator/logrotate" | IC-04 |

### 2.16 Tests (names, and the text at the lines cited, as stated expectations; not run)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-210 | `tests/unit/test_fix065_market_hours_guard.py` L107, L124 | "test_guard_is_wired_into_pre_receive_not_post_receive"; "test_unparseable_clock_fails_open" | DH-01, DH-31, IC-08 |
| IS-211 | `tests/unit/test_deploy_assert.py` L10, L18, L28 | "test_clean_db_has_no_blocker"; "test_monitoring_degraded_warns_but_does_not_block"; "test_missing_db_is_a_blocker" | DH-07, DH-33, IC-09 |
| IS-212 | `tests/unit/test_t4_deploy_preflight.py` L39, L48, L63, L70 | "test_evaluate_fail_when_market_open_and_gated"; "test_evaluate_market_open_ok_when_not_gated"; "test_evaluate_clock_skew_boundary_inclusive"; "test_evaluate_tz_check_failure_never_blocks" | DH-32 |
| IS-213 | `tests/unit/test_secret_scan.py` L57, L62, L81, L146 | "test_real_dotenv_file_blocked"; "test_env_example_nonplaceholder_credential_blocked"; "test_xlsx_unparseable_fails_closed"; "test_env_example_nonsecret_default_allowed" | DH-05, DH-34 |
| IS-214 | `tests/unit/test_security_monitor.py` L95, L259, L321, L326, L344, L369, L394, L438 | "test_authkeys_change_is_critical"; "test_copy_switch_seeds_silently_then_alerts_on_disable"; "test_is_outbound_copy", where a remote source counts as a copy to the outside; "test_copy_bypass_flags_unauthorized_outbound"; "test_copy_bypass_ignores_inbound_sink"; "test_copy_bypass_silent_within_token_window"; "test_send_writes_sentinel_when_telegram_disabled" | SE-02, SE-31, SE-36, IC-14 |
| IS-215 | `tests/unit/test_security_monitor_realert.py` L82, L185, L201, L214 | "def test_repeat_of_an_unchanged_condition_is_never_critical"; "def test_a_monitoring_gap_is_treated_as_a_clear"; "def test_a_changed_condition_gets_a_new_identity_and_full_severity"; "def test_every_live_finding_key_carries_its_identity" | SE-12, SE-14, SE-30 |
| IS-216 | `tests/unit/test_holiday_calendar_reminder.py` L76, L99, L143, L231, L261 | "test_the_current_year_is_always_due_and_next_year_only_in_the_window"; "test_the_phase_vocabulary_is_CLOSED_and_carries_no_date"; "test_the_committed_security_yaml_actually_reaches_the_behaviour"; "test_the_final_escalation_says_it_is_the_last_one"; "test_the_check_is_actually_WIRED_into_run_pass" | SE-14, SE-37 |
| IS-217 | `tests/unit/test_ni15_baseline_survives_none.py` L51, L141 | "test_delete_then_recreate_with_different_content_alerts"; "test_a_permanently_unreadable_path_never_alerts_and_never_crashes" | SE-39 |
| IS-218 | `tests/unit/test_copy_gate.py` L69, L79, L91, L97, L160 | "test_timelock_overrides_even_a_valid_token"; "test_timelock_overrides_even_protection_off"; "test_session_limit_blocks"; "test_no_token_blocks"; "test_send_alert_emails_when_telegram_unavailable" | SE-09, SE-33 |
| IS-219 | `tests/unit/test_config_auditor.py` L208 | the exit codes 3 and 4: "stops cleanly, no restart loop" | IC-01 |

### 2.17 Approved project records and Rama's recorded answers

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-230 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L112 | Rama, 05-Nov-2026 (A01-04): "NO — repeated failures should not restart indefinitely; retain a start limit."; for the new system three attempts in total | IC-01 |
| IS-231 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L82 | Rama, 05-Nov-2026 (A01-02): a missing credential name at a live start was meant to give "EXIT 5 (invalid configuration)" | DD-08 |
| IS-232 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L187 | Rama, 05-Nov-2026 (A01-09): OPEN, whether a missing or broken holiday file was meant to stop the start | SE-37 |
| IS-233 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L292 | Rama, 05-Nov-2026 (A01-16): OPEN for the lock beside the private folder for temporary files; for the new system "Use a reliable single-instance control." | context; no record |
| IS-234 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L352 | Rama, 05-Nov-2026 (A01-20): OPEN; "The deployment documents establish intended configuration only, not the actual historical VM state." | DD-07 |
| IS-235 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L554 | Rama, 08-Nov-2026 (A02-09): OPEN; for the new system "Need a broader check & alert required" | SE-04 |
| IS-236 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L614 | Rama, 09-Nov-2026 (A02-13): OPEN, whether the address of the listener was meant to rest on the token in the address alone | UN-05 |
| IS-237 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L794 | Rama, 10-Nov-2026 (A03-04): OPEN, whether an automatic restart after 15:30 was meant to apply a new version of the database | DH-06 |
| IS-238 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L809 | Rama, 10-Nov-2026 (A03-05): OPEN; accepted input: "A verified, recoverable backup is a mandatory precondition for any schema migration." | DH-06 |
| IS-239 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1424 | Rama, 11-Nov-2026 (A03-46): OPEN, among others for the retention of the record of copies | SE-08 |
| IS-240 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L3103 | Rama, 19-Nov-2026 (A06-06): OPEN, how the requests reached port 5000 | UN-05 |
| IS-241 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L3118 | Rama, 19-Nov-2026 (A06-07): OPEN, which network path was intended; accepted input: "The future system should have one explicitly approved production network route." | UN-05 |
| IS-242 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L4195 | Rama, 25-Nov-2026 (A07-29): OPEN, whether an environment file or an overlay that changed values existed | DH-10 |
| IS-243 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L8440 | Rama, 23-Dec-2026 (A16-06): OPEN, neither reading of the guard before a push that would reject every push | DH-01 |
| IS-244 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1499 | Rama, 11-Nov-2026 (A03-51): OPEN, whether an off-box copy of the backups was intended | SE-08 |
| IS-245 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1469 | Rama, 11-Nov-2026 (A03-49): OPEN, for the parts of the monthly restore drill | context; no record |

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

| IC | Sources in conflict | Subject | Recorded in |
|---|---|---|---|
| IC-01 | the map of the system and a test text of 2026 (not restarted: "3 4") against the unit's own line (3, 4 and 5); both texts are older than code 5; the unit's comment explains 0 to 4 only; Rama's recollection wants a start limit (IS-148, IS-219; IS-003 to IS-006; IS-189; IS-230) | which ends of the trading program are not started again | UN-09 |
| IC-02 | the guide `DEPLOYMENT.md` (without `.env` the service starts and each call fails) against the set-up text of April 2026 (the manager reports the file as not found) (IS-105; IS-130) | what happens without `.env` | UN-02 |
| IC-03 | the installer's header, its closing lines and the token watcher's unit (the trading service waits for the token watcher) against the installer's own step "start on boot" and the April text (start at boot; enabled by Rama by hand after the first run) and against `DEPLOYMENT.md` (enabled only after the paper trial; a start by the token "is NOT implemented") (IS-022, IS-025, IS-008; IS-124, IS-125; IS-104, IS-106) | who starts the trading service, and whether the units are enabled | UN-04, DD-05 |
| IC-04 | the log rotation file (the program rotates by size, logrotate only deletes after 30 days) against the project description and the map (a plain file, "a cron deletes") and two locked decisions (the operator's logrotate rotates two files) (IS-026, IS-027; IS-164, IS-147; IS-206, IS-207) | who rotates and who deletes the logs | UN-06 |
| IC-05 | the installer and PATHS (iptables, kept by `netfilter-persistent`) against `DEPLOYMENT.md`, the older guide and the note on the external monitor (UFW) (IS-020, IS-023, IS-141; IS-110, IS-122, IS-028) | which firewall tool is used | UN-05, UN-07 |
| IC-06 | `DEPLOYMENT.md` (the program listens on the loopback address behind a web server; port 5000 denied) against the setting's comment, the installer and two reports (all addresses; the firewall is the protection) (IS-110, IS-111; IS-112, IS-023, IS-192, IS-193) | the address of the webhook | UN-05, DD-05 |
| IC-07 | the guard (09:15 to 15:30 on weekdays, holidays included), the check on the PC (the exchange's session, with holidays), the project description (no "mid-session deploy"; 09:15 to 15:30 is its time for restarts), a runbook of July 2026 and a plan for one push (to 17:05), the README (after 17:05, before 08:15), the standing rule of August 2026 (not before 18:15), a calendar (not from 18:05 to 18:25) and a night report (18:00 to 23:00, the window of one approval) (IS-035, IS-038; IS-049; IS-163; IS-165, IS-166; IS-140; IS-161; IS-167; IS-173) | when a push is allowed | DH-02 |
| IC-08 | the rule of April 2026, the guard's own text and its test (no push in market hours) against the notes of July 2026 (the file with this guard is not to be put in place as it stands, because of the crontab check in it); the older header and maps, "by choice", speak of the crontab check only (IS-131, IS-035, IS-210; IS-181, IS-183, IS-184; IS-033, IS-142, IS-146) | whether the closed time is enforced by a program or by discipline | DH-01 |
| IC-09 | the docstring of the deploy check and a checklist ("trading/capital correctness" is one of the blocking classes) against the report of its making and its tests (integrity, foreign keys, version) (IS-045, IS-169; IS-170, IS-211) | what the deploy check checks | DH-07 |
| IC-10 | the project description (a new version of the database "at the next boot") against a calendar and an audit (such a push only directly before an off-market start; a "PROCEDURE", not code) and a list of decisions (two ways out, neither decided) (IS-163; IS-167, IS-186; IS-182) | how a push with a new version of the database is to be made | DH-06 |
| IC-11 | the tool's README (its cron lines are in the committed crontab) against the map (in the live crontab only) and a later text (removed from the live crontab) (IS-051; IS-154; IS-172) | whether the cron lines of the AI tool still exist | DH-11 |
| IC-12 | the operator's guide in its general part (settings are edited on the machine) against the same guide for two settings of a strategy file (commit, push, restart), the project description (the PC is the source of code; settings are part of it) and the rule that everything that is committed rides with the next push (IS-128; IS-135, IS-175, IS-160) | where a setting is changed | DH-10 |
| IC-13 | the gate, the wrapper and the map's description (a copy that a PC starts is found afterwards) against the map's own note of June 2026 (the newer `scp` "may evade" the rule) (IS-083, IS-086, IS-149; IS-152) | whether a copy that a PC starts is found | SE-02 |
| IC-14 | the copy gate's function (an alert file also when Telegram is disabled) against the notifier (the switch silences all alerts, without an alert file); the monitor's text and test follow the first, the operator's guide keeps CRITICAL mails apart (IS-099; IS-098; IS-066, IS-214; IS-133) | what is sent when Telegram is switched off | SE-06 |
| IC-15 | the log-in setting ("No root keys exist") against the audit of August 2026 (one key of `root`, with a fixed command) (IS-096; IS-187) | whether `root` had a key | SE-07 |
| IC-16 | the April text (3.14.3) against two guides (3.11) and the map (3.12); the project's rule wants one frozen version and names none (IS-129; IS-120, IS-123; IS-153; IS-134) | the Python version of the machine | DD-04 |
| IC-17 | `DEPLOYMENT.md` and the README (the single point of truth; "how a change actually reaches the VM") against the hook, the map and the rebuild guide (a push replaces the files and the crontab) (IS-103, IS-140; IS-030, IS-146, IS-123) | which text describes the way of a change to the machine | DD-05 |
| IC-18 | the header of the test list (no test packages on the machine) against the map (`pytest` in the machine's environment); the April text says both: "tests don't run in production", and a step that installs the list on the machine and runs the tests there (IS-102; IS-153; IS-126) | whether the test packages belong on the machine | DD-09 |

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama or name Rama in them; where a file does not say who decided, the row says so. They are HISTORICAL and are not decisions of this project.

| Date in the legacy file | What it says | Row | AUDIT record |
|---|---|---|---|
| April 2026 | question 2 of the locked decisions: no encryption anywhere in the system (`docs/v2_design_spec.md` L3, L11: the decisions were made "in dialogue with the system owner", Rama) | IS-205 | SE-10 |
| 19-Jun-2026 | the monitor only alerts; log-in by key only is the barrier | IS-060 | SE-32, SE-07 |
| 19-Jun-2026 | of the proposed log-in settings only the one against `root`; two others deliberately not set | IS-096 | SE-40, SE-07 |
| 20-Jun-2026 | the copy protection: detection only first, the block later on the same day | IS-157 | SE-35 |
| 14-Jul-2026 | no closed hours for the log-in, because they are the time in which Rama deploys | IS-150 | SE-40 |
| 17-Jul-2026 | whether the hook with the market-hours guard is put in place is "Rama's call" | IS-184 | DH-01 |
| 26-Jul-2026 | only Rama can commit the holiday file of the next year; the time reserved for it | IS-064 | SE-37, SE-14 |
| 27-Jul-2026 | log-in through the private network only: refused; the text names Rama's phone and does not say who refused | IS-180 | SE-07 |
| 02-Aug-2026 | no push before 18:15; the book is flat, and Rama flattens by hand | IS-161 | DH-02 |

What the Open Issues Register records of Rama's answers on A17's subject in this project stands in the rows IS-230 to IS-245 and in the entries of the AUDIT's section 11.3. Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | `config/security.yaml` and the webhook part of `config/system_config.yaml` with their comments; the package lists; excluded: the files of D-07 | sections 2.6, 2.7, 2.10 |
| Documents: manuals, legacy technical records, README files | `DEPLOYMENT.md`, the guides for set-up, recovery and configuration, the deployment texts of April 2026, the README, `PATHS.md`, `docs/SYSTEM_MAP.md`, the runbooks, plans and calendars, the campaign practices, the project description, the project's engineering rules | sections 2.10, 2.11, 2.12, 2.13 |
| Comments and docstrings | A17's 31 files; the notifier, the evening check and the metrics program at the interface | sections 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 2.14 |
| Function and variable names | `NoNewPrivileges`, `RestartPreventExitStatus`, `realert_backoff_multipliers`, `clear_token`: used where a text explains them | sections 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 2.14 |
| Log and alert texts | the hooks' output, the installer's closing lines, the texts of the monitor, the gate and the key approval | sections 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 2.14 |
| Earlier recorded decisions | `docs/locked_decisions.yaml`, `docs/decisions/`, the audits and investigations of April and of June to September 2026 | sections 2.14, 2.15 |
| Tests, read and not run | `tests/unit/`: names, and the text at the lines cited, as stated expectations | section 2.16 |
| Rama's answers in this project | the Open Issues Register | section 2.17 |
