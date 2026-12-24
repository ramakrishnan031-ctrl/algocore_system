##### DD-01 — No step of any route brings the machine's packages up to the committed list after a push, and the start compares one of the ten versions only (ISSUE)
- **Area and flow:** REQ, the push route, the start checks of the trading program.
- **Issue category:** weakness (a missing step); consistency across components (examined: intended against actual, failure handling).
- **Intended behaviour and source:** the pins are to follow the environment: "Update pins after each venv rebuild; record exact versions from `pip freeze`" (IS-100); kiteconnect "DO NOT upgrade without full regression test" (IS-101); the message of April 2026 for a hook that installed the list says "every push re-syncs the venv" (HD-S031); the audit of 05-Jul-2026 lists the missing package step of the installed hook as an open item, "[MED]" (IS-155). A later text wants code and settings to come by a push and names no package step (IS-163). HISTORICAL.
- **Actual code path:** POST L30-41; REQ L3; `utils/startup_checks.py` L1309-1350, L1625-1628 (A01); the commands of three guides.
- **Actual behaviour and effective value:** FACT: the step that installed the list was in a hook file that was deleted on 17-Jul-2026 (by the message of the deletion no longer the installed hook, HISTORICAL) and has no successor; only the header of REQ (L3) and guides name the command, for a person to type. A push that raises a version or adds a package changes the list on the machine and nothing else. FACT: the start compares `kiteconnect` and passes when the list is missing or has no such line; the other nine are compared by no program. INTERPRETATION: a missing package shows as an error at the import: for seven of them before the program begins its work, for the web server late in the start (DK-S008). FACT: the error texts of two scripts tell the operator to install a package without a version, against the pinned list. HISTORICAL: on 04-Aug-2026 the list of pre-approved commands of the PC's AI tool held five that install packages on the machine directly, outside each route; whether one of them was run is not said (`docs/audit/r12_allowlist_enumeration_04aug2026.md` L80).
- **Evidence:** HD-S030 to HD-S032; DK-S001, DK-S007, DK-S008.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (at the baseline no mechanism installs or compares the packages).
- **Severity or impact:** the first start after such a push fails or runs on versions that were not tested; in April 2026 a missing package stopped the service before the market opened (HD-S031, HISTORICAL).
- **Owner:** A17 (the lists and the route); A01 (the start check); A04 and A05 (the two texts).
- **Cross-reference:** HD-P04, DK-P02; A01 W-24, A04 CL-18 (kept); DD-03, DD-10; DH-08.
- **Rama:** Q-04 (section 11.1).

##### DD-02 — Two packages that the programs import stand in no list; without one of them the two clock checks marked CRITICAL are skipped, without the other false numbers are stored (ISSUE)
- **Area and flow:** `ntplib` and `psutil`; REQ; the checks before the market (A20) and the metrics program (A15).
- **Issue category:** consistency across components; failure handling (examined: intended against actual).
- **Intended behaviour and source:** REQ is the list of the packages that run the system (IS-100); an audit of April 2026 rated the same kind of gap, for `requests`, as "HIGH" (IS-134). A report of June 2026 records `ntplib` as missing on the machine and "optional" (IS-201); a comment of 29-Jun-2026 records `psutil` as absent from the machine and leaves the -1 "untouched" (IS-204). HISTORICAL.
- **Actual code path:** REQ; `scripts/preflight/checks/vm_health.py` L43-60, L118-139; `scripts/preflight/checks/engine.py` L309-330; `scripts/premarket_healthcheck.py` L122; `scripts/capture_metrics_baseline.py` L67-156.
- **Actual behaviour and effective value:** FACT: each import stands in a `try`. An environment made from REQ has neither package. Without `ntplib` both clock checks give "skipped"; without `psutil` the program stores -1 for load, memory and open files as if they were measured. The trading program's own clock check at the start does not need the package (DK-S054).
- **Evidence:** DK-S002, DK-S003, DK-S054.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails (the programs' texts foresee the missing package and skip). Not given.
- **Severity or impact:** on a machine that is set up by the list two checks that count as CRITICAL test nothing, each day; a wrong clock is then found only by the trading program's own check, at its next start.
- **Owner:** A17 (the list); A20 (the checks); A15 (the metrics).
- **Cross-reference:** DK-P03; DD-07, DD-10; A06 PQ-09, A05 CA-16 (kept).
- **Rama:** not needed.

##### DD-03 — The lists fix the ten packages that the project names and none of those that come with them, so two installations of the same list can differ (ISSUE)
- **Area and flow:** REQ, RQD; an installation at another time.
- **Issue category:** weakness (repeatability); intended against actual (examined: consistency across components).
- **Intended behaviour and source:** "pinned runtime dependencies"; "record exact versions from `pip freeze`" (IS-100); for the test packages "PINNED AND CAPPED", because an open limit had brought another version unseen (IS-102); the project's rule: "Pin all dependency versions" (IS-134). HISTORICAL.
- **Actual code path:** REQ L1-15; RQD L1-27.
- **Actual behaviour and effective value:** FACT: ten names with one exact version each; no name below the first level, no checksum, no lock file. INTERPRETATION: `pip freeze` lists every installed package, so a list made as the header says would hold them; the installer chooses the newest fitting version of the lower packages on the day. The dashboard's list (A15) is a second environment with five equal pins and another version of `pytest`. FACT: two comments of REQ are out of date: L9 names three programs that import `requests`, where nine files outside the tests do, and L13 names a module that was deleted on 01-Jul-2026. HISTORICAL: at a repair on 03-Aug-2026 `cryptography`, a package of the lower level, moved from 46.0.7 to 50.0.0, and a list of open work placed it in REQ, where it never stood (`docs/MASTER_PENDING_01-Aug-2026.md` L959).
- **Evidence:** DK-S001, DK-S004 to DK-S006.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (a list has no mechanism for what it does not name).
- **Severity or impact:** a rebuilt machine or the PC can run on other library versions than those on which the system was proven, without a sign.
- **Owner:** A17.
- **Cross-reference:** DK-P04; A05 LF-20, HA-10, CA-16 and A06 WI-22, WI-23, WD-16 (what a library does in its installed version, kept); DD-01, DD-10.
- **Rama:** not needed.

##### DD-04 — The Python version is fixed by no file that a program reads, and the guides name two versions, neither of them the one that later texts found on the machine (ISSUE)
- **Area and flow:** the environment `VENV`, the guides, the tests on the PC.
- **Issue category:** intended against actual; consistency across components (conflicting sources, IC-16); weakness.
- **Intended behaviour and source:** the project's rule: "Freeze Python version" (IS-134); the versions: 3.14.3 (IS-129, April 2026, an earlier machine); 3.11 (IS-120, IS-123); 3.12 on the machine (IS-153). HISTORICAL.
- **Actual code path:** none; REQ and RQD name no Python version, and three units and the crontab name only the folder of the environment (`VENV`).
- **Actual behaviour and effective value:** FACT: no file that a program reads states a version, and no program compares it. HISTORICAL: the machine had 3.12.3 in July 2026, the PC 3.11.9, so the tests ran on another version than the system.
- **Evidence:** DK-S010 to DK-S012.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (a rule and guides, no mechanism).
- **Severity or impact:** a rebuild by the guide gives another Python than the one on which the system ran.
- **Owner:** A17.
- **Cross-reference:** DK-P01; IC-16; A01 B-41, A07 HG-17 (UNKNOWN, kept); DD-05, DD-10; DH-08.
- **Rama:** not needed.

##### DD-05 — The guide that calls itself the "single point of truth" for the deploy, and to which the README sends every reader, describes the first deploy of the second half of April 2026 and a plan of May 2026: it does not say that a push replaces the running files and the crontab, and several of its commands work against the present files (ISSUE)
- **Area and flow:** DEP and the four other guides.
- **Issue category:** intended against actual (text against files; conflicting sources, IC-03, IC-06, IC-17) (examined: consistency across components).
- **Intended behaviour and source:** DEP is "the single point of truth for the post-F.1 deploy story" (IS-103); the README: "how a change actually reaches the VM" (IS-140); the units are to be enabled "only after Gate D" of the paper trial (IS-104); a start by the token "is NOT implemented" (IS-106); the program "binds to" the loopback address (IS-110) and the port must be closed before production (IS-111). Against it the hook, the installer, the unit of the token watcher, the settings and the rebuild guide (IC-03, IC-06, IC-17). HISTORICAL.
- **Actual code path:** DEP L4-403.
- **Actual behaviour and effective value:** FACT: the guide names neither hooks nor INS, nor six of the eight unit files, the security files, the installation of the Python packages or the time zone; its commands enable nothing, copy the PC's `.env` over the machine's (DEP L124-128), replace the whole crontab by hand from `/tmp`, forbid port 5000 by `ufw` while INS opens it by `iptables`, and speak of the paper trial. FACT: the committed settings bind the listener to all addresses and the check of the signature is off (IS-112, IS-113); no program sets up a web server; the guide itself holds a configuration for one and the commands to install it by hand (DEP L312-377). FACT: the last changes of July 2026 corrected paths only, and a list of open work closed the item on these paths with "NO EDIT MADE" (IS-200). No other guide names itself as the newer one, and the map names a different guide as the detail.
- **Evidence:** DK-S040 to DK-S049.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (a guide, no mechanism).
- **Severity or impact:** a person who follows it on a machine that already runs installs the log rotation of UN-06 and copies the PC's `.env` over the machine's without a comparison or a way back (HISTORICAL: in August 2026 the PC's file held 5 names, the machine's 24, DK-U04). HISTORICAL: by texts of July 2026 `ufw` was not active on the machine, or not there (`PATHS.md` L263; `docs/audit/audit_b_phase9_ops_phase10_security_16jul2026.md` L134), so the guide's step against port 5000 could leave the rule of INS as it is; whether the port was protected otherwise is A06's record.
- **Owner:** A17; A06 (the network path); A02 (the listener's setting).
- **Cross-reference:** DK-P05; A02 X-01, A06 WI-09, WA-01 (kept); OIR A02-13, A06-06, A06-07 (not asked again); UN-02, UN-04, UN-06, DD-06, DD-08; DH-09.
- **Rama:** Q-05 (section 11.1).

##### DD-06 — The guide forbids steps of the clock, but the service that it expects sets the clock in one step from a difference of 0.4 seconds on, and the line that it gives for chrony allows steps at any time (ISSUE (latent))
- **Area and flow:** DEP L243-272.
- **Issue category:** intended against actual; logic and calculation (examined: failure handling).
- **Intended behaviour and source:** "slew mode required"; "`systemd-timesyncd` slews drift < 1s by default"; for chrony "`-1` as the second argument disables stepping after the initial sync"; "never step at runtime" (IS-109), wanted by an audit of April 2026 (IS-199). HISTORICAL.
- **Actual code path:** DEP L243-272; no file sets a time service up.
- **Actual behaviour and effective value:** INTERPRETATION, by the published source of systemd 255.4 (section 14.1): `systemd-timesyncd` corrects a difference below 0.4 seconds slowly and sets the clock in one step for a larger one, also in market hours; so the guide's sentence on it is not right, and the service that it expects first does not meet its rule. INTERPRETATION, by the manual of chrony: a negative number removes the limit on the number of updates, so with `makestep 1.0 -1` the clock is set in one step whenever it is more than a second off, also in market hours; the reverse of the sentence. FACT: no installer and no program sets a time service or its way of correcting; for the first service the guide gives a look at the state.
- **Evidence:** DK-S052, DK-S053; the source of section 14.1.
- **Result and classification:** ISSUE (latent: it needs a clock that is off by 0.4 seconds or more, or by more than a second under chrony with this line). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (sentences and a line in a guide; no file of the project sets a time service), and for chrony (c) is not established (no source shows it on the machine). Not given.
- **Severity or impact:** by the guide's own reason a step can disturb the order of the candles and the waiting times of the running program.
- **Owner:** A17.
- **Cross-reference:** DK-P07; DD-07, DD-10; A05 CA-03, HA-06, A08 FC-02, RT-36 (what a step does to candles, caches and the retest clock, kept).
- **Rama:** not needed.

##### DD-07 — Several parts are right only when the machine is set to Indian time; one line of one guide sets it, no installer or program does or checks it, and a unit states it as a fact (ISSUE (latent))
- **Area and flow:** the watchdog's timer, the crontab, the log rotation, two checks of the monitor; the zone of the machine.
- **Issue category:** weakness (an assumption that nothing proves); consistency across components (examined: intended against actual).
- **Intended behaviour and source:** "OnCalendar uses the system timezone (the VM is Asia/Kolkata)" (IS-012); one set-up guide has the command (IS-120), one of April 2026 expects the zone (IS-125), the map states it (IS-153); Rama's answer: OPEN, the guides show the intended set-up only (IS-234). HISTORICAL.
- **Actual code path:** CWT L1-10; INS; SMN L354-356, L490-494, L552; `scripts/check_tz.sh` on the PC only.
- **Actual behaviour and effective value:** FACT: neither INS nor DEP nor the rebuild guide sets the zone, and no program compares it on the machine. The trading program takes its times from one place that adds Indian time itself; direct readers of the machine's clock remain (A01 B-34), among them the holiday check at the start and the year of the holiday file (A01 C10a, kept): on a machine set to UTC they see the day before from midnight to 05:30 Indian time, which by A01 concerns only a start outside the allowed hours. INTERPRETATION: on a machine that is set to UTC the timer of 19:30 fires at 01:00 Indian time of the next day, each crontab line five and a half hours late, and the monitor's check of copies finds no record inside its window; nothing would name the zone as the cause.
- **Evidence:** UL-S018, UL-S030; DK-S050, DK-S051.
- **Result and classification:** ISSUE (latent: it needs a machine with another zone, which is what a new image has as a rule). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (no mechanism sets or checks the zone, and a machine with another zone lies outside the documented set-up).
- **Severity or impact:** after a rebuild by the guide all scheduled work moves; HISTORICAL texts show the right zone on the old machine.
- **Owner:** A17.
- **Cross-reference:** DK-P08, UL-P07; A01 B-34, B-41, C10a, A03 E-36, A04 TT-16, A08 VO-09, A12 EJ-04, A16 JR-43 (kept); OIR A01-20 (not asked again); DH-08.
- **Rama:** not asked again (A01-20, OPEN).

##### DD-08 — The names of the environment variables differ between the guides and the code: a file made by the older guide does not pass the start checks, the guide for a rebuild leaves out a name that the start needs, and nothing checks the rights of the file (ISSUE)
- **Area and flow:** `PROJ/.env` as the guides describe it; names only (D-07).
- **Issue category:** consistency across components; failure handling (examined: intended against actual).
- **Intended behaviour and source:** the names and the command `chmod 600` in the older guide (IS-121; found as set in July 2026, IS-198); the names in DEP (IS-105); the rebuild guide (IS-123); by Rama's recollection a missing name at a live start was to give exit 5 (IS-231). HISTORICAL.
- **Actual code path:** `docs/06_deployment_guide.md` L48-60; DEP L110-141; `docs/disaster_recovery.md` L226; `main.py` L219-232, L2425-2430 (A01).
- **Actual behaviour and effective value:** FACT: the older guide writes two broker names without the account, which the start requires with it, and one name for the one-time code that no program reads; the rebuild guide leaves out `WEBHOOK_SECRET`. The start check names what is missing and ends the program. FACT: only written steps set the rights of the file, and no program looks at them; HISTORICAL texts found them right on five days.
- **Evidence:** DK-S020 to DK-S025.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (guides).
- **Severity or impact:** time lost in a rebuild; the start stops with a message, so no trading with a wrong file follows.
- **Owner:** A17; A02 (the template and the register of names); A01 (the start check).
- **Cross-reference:** DK-P09; A02 F-14, F-15 (kept); OIR A01-02, A07-29 (not asked again); UN-02; DH-08.
- **Rama:** not needed.

##### DD-09 — The test packages are not to be on the machine, but the texts show them there, and the dashboard's list for the machine holds one of them (ISSUE (minor))
- **Area and flow:** RQD; `ops_dashboard/backend/requirements.txt` (A15).
- **Issue category:** intended against actual (conflicting sources, IC-18) (examined: consistency across components).
- **Intended behaviour and source:** "Production VMs should NOT install this file" (IS-102); "tests don't run in production", but the same text installs the list on the machine and runs the tests there (IS-126), and another text of April 2026 calls `pytest` there a legitimate addition (`docs/web_claude/05_deployment/step4a_systemd_restart_test.txt` L44-46); the map of June 2026 lists `pytest` in the machine's environment (IS-153). HISTORICAL.
- **Actual code path:** RQD L3; `ops_dashboard/backend/requirements.txt`.
- **Actual behaviour and effective value:** FACT: nothing prevents or notices such an installation, and the dashboard's list, which its own guide installs on the machine, has `pytest` in another version than RQD (HISTORICAL: named in July 2026 and left as a decision, `docs/audit/batch1_done_16jul2026.md` L85). For `pytest-cov` no caller was found.
- **Evidence:** DK-S005, DK-S006, DK-S009.
- **Result and classification:** ISSUE (minor: no effect on trading). FACT; HISTORICAL. KNOWN DEFECT: not considered (a list and its header, no mechanism).
- **Severity or impact:** minor.
- **Owner:** A17 (RQD); A15 (the dashboard's list).
- **Cross-reference:** IC-18; DD-10.
- **Rama:** not needed.

##### DD-10 — The installed packages, the Python version, the time service and the zone, the names in `.env` and a web server before the webhook are not established for the baseline (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the machine's environment on the day of the baseline.
- **Issue category:** none (a gap of evidence).
- **Intended behaviour and source:** REQ (IS-100), the map (IS-153). HISTORICAL.
- **Actual code path:** none; no `pip freeze` and no output of the machine is in the baseline.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED. HISTORICAL: texts of June to August 2026 name six packages with the list's versions, Python 3.12.3, Indian time, a synchronised clock without the service's name, and 24 names in the file.
- **Evidence:** DK-U01 to DK-U05; DK-S003, DK-S009, DK-S012.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** findings of other topics that rest on the installed version of a library stay as they are.
- **Owner:** A17.
- **Cross-reference:** A01 B-41, A07 HG-17, A05 XC-08, A06 WI-22 (kept); UN-10, DH-12, SE-13.
- **Rama:** not asked.
