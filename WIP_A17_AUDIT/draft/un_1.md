##### UN-02 — Without the environment file the two units never reach their program, and what remains is an entry in the manager's journal and, for a start by the token watcher, a line in that watcher's log, while the guide promises a running service whose calls fail (ISSUE)
- **Area and flow:** `EnvironmentFile=` of the trading service and of the security watcher (TSV L13, SEV L18), at a start without `PROJ/.env`.
- **Issue category:** intended against actual (text against configuration); failure handling (examined: consistency across components).
- **Intended behaviour and source:** "the service will start but every broker/notify call fails with a cryptic `KeyError`" (DEP, IS-105); the set-up text of April 2026 expects the other end, "EnvironmentFile=... not found" (IS-130; IC-02). HISTORICAL.
- **Actual code path:** TSV L13, L33-35; SEV L18, L21-22; INS L18-31, which does not look for the file.
- **Actual behaviour and effective value:** FACT: neither path begins with the sign "-". INTERPRETATION, by the manual and the published source of systemd 255 (section 14.1): a file that cannot be read ends the start before the program is begun, the unit fails for want of a resource, and `Restart=on-failure` and `Restart=always` both try again, here every 10 and every 60 seconds, without a limit written in the units. So no exit code, no start check and no message of the program can follow; for the token watcher the service is then "activating", and it does nothing (UL-S014); the failed start that it tried itself stands as an error in its own log (`deploy/token_watcher.sh` L114-121). By the files of A14 and A15 the alert watcher and the watchman name the same file in the same way (DK-S022), so the mail path would be down as well; a cron line that cannot read the file is A16 SD-08.
- **Evidence:** UL-S002 to UL-S005, UL-S037; DK-S022, DK-S045.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (no mechanism for a missing file is written; the sentence stands in a guide). Not given.
- **Severity or impact:** whoever follows the guide looks for an error of a program that never started. On a new machine the trading service, the security watcher and by their units the mail path do not come up at all; after a loss of the file the security watcher stops within about a minute, each other service at its next start.
- **Owner:** A17.
- **Cross-reference:** UL-P02, DK-P06; A02 F-15, F-26 and A16 SD-08 (kept); DD-05 (the guide as a whole); IC-02.
- **Rama:** not needed.

##### UN-03 — The one service that runs as `root` executes a script and the Python code of a folder that an ordinary user and every push can write, and it is the one long-running unit of A17 without any restriction (ISSUE)
- **Area and flow:** the token watcher's unit (TKV) and what it starts.
- **Issue category:** weakness (rights); consistency across components (examined: intended against actual).
- **Intended behaviour and source:** the trading unit has a part "Security hardening" (IS-007), and SEV has the same four lines; for TKV no source gives a reason for `root` or for the missing lines. HISTORICAL.
- **Actual code path:** TKV L8-15; `deploy/token_watcher.sh` L57, L76-91 (A04).
- **Actual behaviour and effective value:** FACT: user and group are `root`; none of the four restrictions of TSV and SEV is set; the script lies in `PROJ`, below the home folder of the user `ubuntu`, and starts that user's Python with the project's code. INTERPRETATION: what the folder holds at the next start of the watcher runs with the rights of `root`, whoever wrote it, a push included; the watcher's own task, a start of one service, needs less. HISTORICAL: reports of July 2026 say that `ubuntu` could use `sudo` without a password anyway (IS-195), so on that machine the step from one user to the other was open without this unit too.
- **Evidence:** UL-S002, UL-S020 to UL-S022; HD-S024; SG-S085; own reading of `deploy/cron/trading-system.cron` L144-145.
- **Result and classification:** ISSUE (without an established intent: a weakness that the files themselves show). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (no mechanism promises a separation).
- **Severity or impact:** no wrong result by itself; it removes the last line between the project folder and the rights of `root`. The security monitor does not watch the script (SE-04); only the evening check of A15 names it, from Monday to Friday, when it differs from the deployed commit (IS-052).
- **Owner:** A17 (the unit); A04 (the script).
- **Cross-reference:** UL-P03; A03 E-13 (files of `root` under `logs/`, UNKNOWN, kept); A04 TT-17, TT-26 (kept); SE-04; UN-36.
- **Rama:** not needed.

##### UN-04 — The installer covers three of the units; for the security watcher no file of the baseline gives a way onto the machine (ISSUE)
- **Area and flow:** INS and the units that the map of the system lists as installed.
- **Issue category:** weakness (an incomplete route); intended against actual (examined: failure handling).
- **Intended behaviour and source:** INS says that it installs "trading-system + token-watcher systemd units" and the firewall rule (IS-020); it is called idempotent (IS-021); the map lists six units as installed (IS-148); the watchdog's header names its own commands and says "NOT installed by default" (IS-011); the security watcher is described as always on (IS-064), and its header names no command (IS-009). HISTORICAL.
- **Actual code path:** INS L12-65.
- **Actual behaviour and effective value:** FACT: it copies three units, the alert watcher's too, which its header does not name; it does not install SEV, CWS, CWT, the watchman's or the dashboard's unit, and neither log rotation, hooks nor security files. The units of the watchdog and the dashboard have commands in another file; for SEV and for the watchman's unit (A15) none was found in any file of the baseline, the guide for a rebuild included; for the watchman two older texts bring a unit of another name (`docs/06_deployment_guide.md` L108-126; `docs/first_day_live_runbook.md` L22). A rerun writes over the installed units, as the header says, without a comparison or a copy and without a word on what differed, so an edit made on the machine, like the one of 23-Aug-2026 (IS-189), is lost, and it restarts the token watcher at any hour. That the header says "Does NOT start trading-system directly" while the unit is enabled for the boot is A04 TT-25 and stays counted there.
- **Evidence:** UL-S027, UL-S031, UL-S033 to UL-S037, UL-S055, UL-S059.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (the installer does what its steps say; what is missing has no mechanism).
- **Severity or impact:** after a rebuild by the committed files the security watcher is missing. The premarket check reports it as CRITICAL each trading morning and tries to start a unit that is not there (`scripts/preflight/checks/services.py` L31-37, L65-94, A20); the readers of its files report it too (SG-S070); nothing installs it.
- **Owner:** A17.
- **Cross-reference:** UL-P04, SG-P07; A04 TT-25, A01 B-40 (kept); IC-03; DH-08 (the whole route for a new machine); UN-35.
- **Rama:** Q-03 (section 11.1).

##### UN-05 — The installer's firewall step puts an open rule at a fixed place, would undo a narrower rule at the next run, and rests on a package that nothing installs (ISSUE (latent))
- **Area and flow:** INS L34-47, the rule for TCP port 5000.
- **Issue category:** failure handling; logic and calculation (a fixed position); consistency across components (examined: weakness).
- **Intended behaviour and source:** "Insert an ACCEPT for tcp/5000 at position 5 (just before the REJECT)", whose place was "position 6 on this VM as of 2026-04-27" (IS-023); "inserts the firewall rule only if it is not already present" (IS-021); "Persist the live ruleset so it survives reboots and image rebuilds" (IS-024). Other texts use another tool or deny the port (IC-05, IC-06); an audit of June 2026: "any entity that can reach the webhook port can inject signals" (IS-191). Rama's answers on the network path are OPEN (IS-236, IS-240, IS-241). HISTORICAL.
- **Actual code path:** INS L12, L40-47, L50.
- **Actual behaviour and effective value:** FACT: the test and the insertion name no source address and the position is a number, not a search for the reject rule. INTERPRETATION: on a chain with fewer than four rules the insertion fails and the script ends there, with the units enabled and the watcher not restarted; behind an earlier reject rule the new one has no effect; a rule that a person has narrowed to one address, as the map reports for 05-Jul-2026 (IS-155), is not recognised, so a rerun adds the open rule again. FACT: `netfilter-persistent` is named by no list of packages. INTERPRETATION: the rules are saved on the machine's own disk, so they outlast a restart, but not a rebuild from a new image, which the comment also promises.
- **Evidence:** UL-S033, UL-S038, UL-S039, UL-S060; DK-S013.
- **Result and classification:** ISSUE (latent: it needs a rerun or another machine). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (b) fails (whether the step fails depends on the chain that it finds), and (c) is not established for a rerun after the narrowing. Not given.
- **Severity or impact:** an open port instead of a narrowed one after a rerun, with a success line; the port's own protection is A06's subject.
- **Owner:** A17; A06 (the network path); A02 (the setting's comment).
- **Cross-reference:** UL-P04; A06 WI-09, WA-01 and A02 X-01 (kept); OIR A06-06, A06-07, A02-13 (not asked again); IC-05, IC-06.
- **Rama:** not needed.

##### UN-06 — Read in the tool's source, the log rotation file removes each log, as A03 E-05 supposed, but only at the second daily run that sees it, and its third pattern is an error for the tool (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** LRT and the files in `PROJ/logs`.
- **Issue category:** intended against actual; logic and calculation (examined: consistency across components).
- **Intended behaviour and source:** "RETENTION-ONLY policy" (IS-026); "deleting files older than 30 days so the logs/ directory does not grow unbounded" (IS-027); the same in the project description (IS-164); an audit of June 2026 expects "old logs accumulate past 30 days" when it matches nothing (IS-190). For the journal, which receives the units' output, a text of April 2026 says "not our scope" (IS-132), and no file limits it. HISTORICAL.
- **Actual code path:** LRT L15-28.
- **Actual behaviour and effective value:** FACT: the options are `daily`, `rotate 0`, `maxage 30`, `notifempty`; `core/logger.py` L391-397 writes plain files (A03 E-05). INTERPRETATION, by the manual and the published source of logrotate 3.21.0, the version of Ubuntu 24.04 (section 14.1): a file that the tool sees for the first time is only noted; at the run of the next day a file that is not empty is renamed and, because of `rotate 0`, removed at once; `maxage` is looked at only for copies that such a rotation has made. So no log lives longer than about two days, and 30 days are never reached. That an installed stanza removes the logs instead of keeping them for 30 days, also under a program that still has the file open, is A03 E-05 and stays counted there; what this record adds is the first run, the third pattern, the main file's line and the reading in the tool's source. The third pattern, `cron-*.log`, matches only names that the first has already taken: the tool reports a "duplicate log entry", ends with an error code and still handles the files of the first two patterns. FACT: the file has no `su` line; INTERPRETATION: the distribution's own main file sets one (`su root adm`), so the tool's check of the folder's rights does not stop the run there.
- **Evidence:** UL-S007, UL-S040 to UL-S046; the sources of section 14.1.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; INTERPRETATION; HISTORICAL. (a) holds (the stanza is the mechanism), (b) holds by the tool's source, and (d) holds: no source wants the logs removed after a day. Reading 1: the documented set-up is the one of DEP, which installs the file with a dry run (IS-107); then the case arises on every day and (c) holds. Reading 2: an audit of 05-Jul-2026 found no log rotation for the program on the machine (IS-155), and logs of 15-Jun-2026 were still there on 17-Jul-2026 (A03 E-05); then the file was never part of the set-up and (c) is not established. Both stated; not given. A03 E-05 keeps its classification, which held (b) as not established; whether the two become one entry is for the issue sheet (section 14.3).
- **Severity or impact:** if installed: the text logs of the trading day, the first evidence after a fault, are gone about a day later. If not: a file whose words mislead whoever installs it.
- **Owner:** A17 (the file); A03 (the retention of the log family); A15 (the logger).
- **Cross-reference:** UL-P05; A03 E-05, E-06, E-45, G-20 (the four rules for one folder, kept); IC-04; UN-10 (whether it was installed).
- **Rama:** the contested reading (section 11.2).

##### UN-07 — The note on a monitor from outside asks for a page that the committed program offers on the loopback address only, so the described monitor cannot work, and no other committed file declares a watch from outside (ISSUE)
- **Area and flow:** UPT; the page `/health` on port 8080 (A15's server).
- **Issue category:** intended against actual (text against code); consistency across components (examined: failure handling).
- **Intended behaviour and source:** "External uptime monitoring for the trading system VM via the `/health` endpoint", with the port opened "If not already open" (IS-028); the older guide opens 8080 too (IS-120, IS-122); texts of July 2026 write of the outside monitor as in use (UL-S054). HISTORICAL.
- **Actual code path:** UPT L7-45; `scripts/healthcheck_server.py` L301 and `main.py` L4073-4080 (A15, A01).
- **Actual behaviour and effective value:** FACT: since `dd4f3f4` (08-Jul-2026) the server listens on the loopback address unless a caller names another one, and the only caller names none; UPT was not changed. INTERPRETATION: a service outside the machine cannot reach the page whatever the firewall says. FACT: no other committed file declares a watcher outside the machine; if the machine or its network fails, no program of the baseline reports it by itself; the programs that a person starts on the PC (the morning scripts, DPF) then end with an error (UL-S053).
- **Evidence:** UL-S050 to UL-S054.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (UPT is a note for a person; no mechanism fails).
- **Severity or impact:** whoever relies on the note believes in a watch that cannot see the machine; a stop of the whole machine in market hours, with a position open, is reported by no program of the baseline by itself.
- **Owner:** A17 (the note); A15 (the server and its address).
- **Cross-reference:** UL-P06; UN-10 (whether the monitor existed); IC-05.
- **Rama:** Q-01 (section 11.1).

##### UN-08 — The installer gives a script the executable right, which its unit does not need and the commit does not hold; until the next push the evening check then reports the project folder as changed, and the evening report becomes CRITICAL (ISSUE)
- **Area and flow:** INS L22-23; the mode of `deploy/token_watcher.sh` in git and in the project folder; the evening check of the deployed files. Beside it, and no part of the ISSUE: the mode of the source copies in `deploy/hooks/`.
- **Issue category:** consistency across components; flow and state (examined: failure handling).
- **Intended behaviour and source:** no source says why INS sets the right; its own line only names the step (INS L22). The evening check is to find a tree that differs from the commit (IS-052). For the hooks, the headers have `chmod +x` done on the copy that is installed (IS-031, IS-033, IS-039). HISTORICAL.
- **Actual code path:** INS L22-23; TKV L12; POST L31; `scripts/system_manager.py` L1112-1252, L1337-1349 (A15). For the hooks: PRE L39-44.
- **Actual behaviour and effective value:** FACT: the script is committed without the right (100644), and TKV starts it through `/bin/bash`, for which the file needs no such right, so INS L23 has no use. INTERPRETATION, by git's treatment of modes: the change makes the script a changed tracked file, although its text is the committed one, and the checkout of the next push to `main` sets the mode back. Until then the evening check, from Monday to Friday, reports that the tree "DIFFERS from HEAD" and that "the running code is NOT the audited code". FACT: when nothing else is found, this one report turns the title of the evening report from "clean" to "ACTION REQUIRED", its level from INFO to CRITICAL and the stored status of the job from SUCCESS to PARTIAL; it halts nothing.
  The hooks' files, separately: FACT: they are source copies, committed as 100644. INTERPRETATION, by git's manual: git runs a hook only from the `hooks` folder of a repository, unless a setting names another one, and no file of the baseline names such a setting (HD-S001). So git does not run the source copies, and their mode says nothing on an installed hook. The headers have the right set on the installed copy: file and header agree, and no difference is recorded. What was installed, and with which mode, is UNKNOWN / NOT ESTABLISHED (DH-12); that INS installs no hook stands in UN-04. When no executable copy of the guard MHG lies beside the installed hook, PRE runs the one in the deployed tree through `bash`, for which it needs only to be readable (HD-S011).
- **Evidence:** FI-S004; UL-S033; HD-S001, HD-S011, HD-S024; own reading of `scripts/system_manager.py` L1337-1349 and `deploy/cron/trading-system.cron` L144-145.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (INS L23 and the evening check each do what they say). Not "minor", because the level of a message and a stored status change (section 1.6).
- **Severity or impact:** a false alarm: after a run of INS the evening report is CRITICAL until the next push, for a script whose text is the committed one. No order, exit, start or halt depends on it.
- **Owner:** A17.
- **Cross-reference:** FI-P02; UN-04, DH-08, DH-12.
- **Rama:** not needed.

##### UN-09 — The trading unit's own words are out of date in three places: a paper mode, the way out of a HALT, and code 5 (ISSUE (minor))
- **Area and flow:** the texts of TSV that an operator reads on the machine.
- **Issue category:** intended against actual (text against code) (examined: consistency across components).
- **Intended behaviour and source:** "(paper/live mode)" (IS-001); "manual --resume required" (IS-005); the operator's guide starts a paused system by `deploy/resume.sh` and describes paper mode as an edit of this unit (IS-128; A04 TT-19, A01 R19). HISTORICAL.
- **Actual code path:** TSV L2, L19, L27-35.
- **Actual behaviour and effective value:** FACT: the committed command is live only; the comment for code 4 names an option of `main.py` and not the script that the later runbooks prescribe; code 5 has no line in the comment. The comment for code 4 is also in A04 TT-19 and the missing line for code 5 in A01 C4 (A01 IC-59); both stay counted there, and new here is the description of the unit. The map and a test, both older than code 5, still say "3 4" (IC-01; A01 C4).
- **Evidence:** UL-S010, UL-S011.
- **Result and classification:** ISSUE (minor: texts only). FACT; HISTORICAL. KNOWN DEFECT: not considered (a description and a comment, no mechanism).
- **Severity or impact:** minor; an operator who follows the comment uses the way that the runbooks replaced.
- **Owner:** A17.
- **Cross-reference:** UL-P01; A01 R19, C4 (A01 IC-59), A04 TT-19 (all kept); UN-32, UN-37.
- **Rama:** not needed.

##### UN-10 — What was installed, enabled and in force for units, firewall, log rotation and the outside monitor is not established (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the state of the machine at the baseline for the files of this part.
- **Issue category:** none (a gap of evidence).
- **Intended behaviour and source:** the files of this part and the map's table of services (IS-148, IS-155). HISTORICAL.
- **Actual code path:** none; no file taken from the machine is in the baseline (FI-S031).
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: which units were installed, with which text and which files of additions; the versions of the operating system, systemd and logrotate; whether INS ever ran in its committed form; the order of the firewall rules and the provider's own list of open ports; whether the log rotation file was installed; whether the outside monitor existed. HISTORICAL: legacy texts of July to September 2026 quote parts of this state (UL-S055 to UL-S062); the latest on an installed unit file is of 26-Aug-2026, and the last of all, written in the night before the baseline, says of the units only that the trading service was inactive. Both legacy machines were terminated later (Document 06, section 4.2).
- **Evidence:** UL-U01 to UL-U04; UL-S055 to UL-S062; FI-S031, FI-U01.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** the records of this part speak of the committed files only.
- **Owner:** A17.
- **Cross-reference:** A01 B-40, A03 E-14, A13 RV-16, A16 SD-15 (kept); DH-12, SE-13, DD-10.
- **Rama:** not asked: recollections of events are not asked for.
