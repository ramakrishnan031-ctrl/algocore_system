##### DH-01 — No program refuses a push in market hours by default, although the rule is as old as April 2026: the only guard sits in a hook that is left out because of the second check in the same file (ISSUE)
- **Area and flow:** a push to `main` between 09:15 and 15:30 on a trading day (PRE L28-46, MHG, POST, DPF).
- **Issue category:** intended against actual (conflicting sources, IC-08); weakness (the guard shares one file with a check that refuses every push) (examined: failure handling).
- **Intended behaviour and source:** "Do not push code during market hours." and "NEVER git push during market." (IS-131); the guard "Rejects a push during 09:15-15:30 IST so a deploy cannot swap code under a live session" (IS-035), and a test wants it in this hook (IS-210); the project description of July 2026 says that DPF "refuses a mid-session deploy" (IS-163). On the other side the hook was "NOT INSTALLED by default" and out "by choice" since 23-Jun-2026 (IS-033, IS-142, IS-146), when it held only the check of the crontab; after the guard was added on 17-Jul-2026 its installation "turns on two controls, one untested" and is "Rama's call" (IS-184); an investigation of 20-Jul-2026 calls the guard "the valuable part" and finds that the second check, as it stands, "WOULD FALSELY REJECT EVERY PUSH" (IS-183), and the list of decisions says "DO NOT arm as-is" (IS-181). Rama chose neither reading of the second check (IS-243). HISTORICAL.
- **Actual code path:** PRE L18-23, L28-79; MHG L30-58; POST L30-41; DPF L105-139.
- **Actual behaviour and effective value:** FACT: POST, the hook that the files call live, looks at no clock. The market-hours check is in PRE, before the comparison of the crontab, which can never find the two texts equal (A16 SD-07). As committed, with the dry-run switch at 0, the installed file would refuse each push that does not carry the override text. With `CRON_GUARD_DRYRUN=1`, the first step that its header advises and that no file of the baseline sets, the second check only writes a line and the market-hours check still refuses (IS-183). Without the hook nothing refuses a push at 10:00. FACT: DPF is run by hand, on the PC, and prevents nothing: it prints a result and gives an end code that no other file reads. From 16-May to 17-Jul-2026 a guard stood in an older hook file, which "had NEVER been live" (IS-036, IS-151).
- **Evidence:** HD-S002, HD-S010 to HD-S018, HD-S023, HD-S030 to HD-S032, HD-S050; own reading of PRE.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (b) fails (a mechanism that is not wired; where it is called, it decides as its text says, DH-31), and (d) fails, because sources want the file left out as it stands. Not given. The contested reading of the second check stays with A16 SD-07 (OIR A16-06, OPEN).
- **Severity or impact:** a push in market hours replaces the files under the running program: modules that are loaded later, the next cron jobs and the security watcher use the new code at once (HD-S025). Whether it ever happened is not established here.
- **Owner:** A17 (hooks, guard); A16 (the comparison).
- **Cross-reference:** HD-P01, HD-P07; IC-08; A16 SD-07; DH-02, DH-31, DH-10.
- **Rama:** Q-02 (section 11.1).

##### DH-02 — The closed time for a push is written in at least eight texts with different limits, and the two programs that know one use different rules (ISSUE)
- **Area and flow:** MHG, DPF, and the rules for the operator.
- **Issue category:** consistency across components (examined: intended against actual).
- **Intended behaviour and source:** 09:15 to 15:30 on weekdays, holidays "deliberately NOT consulted" (IS-035, IS-038); the exchange's session with holidays (IS-049); no "mid-session deploy" (IS-163, which gives 09:15 to 15:30 for restarts); 09:15 to 17:05 (IS-165; IS-166, a plan for one push, with the first part only to be avoided); "After 17:05, before 08:15" (IS-140); "No push before 18:15 IST" (IS-161); not from 18:05 to 18:25 (IS-167); 18:00 to 23:00 (IS-173, the window of one approval). HISTORICAL; no source is chosen (IC-07). In September 2026 the form of the command itself was prescribed as well (IS-143).
- **Actual code path:** MHG L32-46; DPF L39-52, L85-93, L128-136.
- **Actual behaviour and effective value:** FACT: MHG has its two times written in the file and does not read the configuration, where the market times stand; DPF asks the machine's configuration and holiday list. On a weekday holiday the one refuses and the other passes. FACT: both protect the exchange's hours; the trading process may start from 08:00 and works on after 15:30, and no program looks at the evening jobs, for which the later texts moved the limit (HD-S014, HD-S053).
- **Evidence:** HD-S012 to HD-S014, HD-S051, HD-S053, HD-S074.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails (the sources differ from each other). Not given.
- **Severity or impact:** a person who follows the older text pushes into the hours in which the evening jobs run; at most times nothing would refuse it (DH-01).
- **Owner:** A17.
- **Cross-reference:** HD-P02; IC-07; DH-01, DH-06.
- **Rama:** Q-02 (section 11.1).

##### DH-03 — A checkout that fails is not noticed by the hook: the push ends with "Deployment complete." and the repository and the running folder no longer agree (ISSUE (latent))
- **Area and flow:** POST L30-39 after the push was accepted.
- **Issue category:** failure handling; flow and state (examined: logic and calculation).
- **Intended behaviour and source:** "runs on every push to main: checkout, then crontab auto-install", with "Deployment complete." as its last word (IS-030, IS-032); MHG knows the danger: "leaving bare != tree: a half-deploy, which is worse than no guard at all" (IS-037); an audit of August 2026: the integrity of the folder was "inherited from discipline, never from a check" (IS-185); "The VM is not a git checkout" (IS-162), so nobody sees the difference by a look at the folder. HISTORICAL.
- **Actual code path:** POST L31-39.
- **Actual behaviour and effective value:** FACT: the hook has no `set -e` and does not read the result of the checkout; it goes on, compares and installs the crontab from whatever files are there, and prints the closing line in each case but one (the folder cannot be entered). INTERPRETATION: after a failed or partial checkout, for want of room or rights or because a second push arrives in the meantime (the hook takes no lock), the branch stands at the new commit and the folder at the old one or between; git's own error text stands above the hook's "complete"; the hook writes no record of what it deployed (HD-S023). FACT: the first program that would notice is the evening check of A15 (IS-052), on the same day at the earliest; it reports and changes nothing.
- **Evidence:** HD-S020 to HD-S024, HD-U04.
- **Result and classification:** ISSUE (latent: it needs a failing checkout). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (no mechanism of the hook handles the case). Not given.
- **Severity or impact:** programs of two versions can start from one folder until someone reads git's text or the evening report; the crontab's side of the same closing line is A16 SD-06.
- **Owner:** A17.
- **Cross-reference:** HD-P03; A16 SD-06, SD-33 (kept); DH-10; DH-30.
- **Rama:** not needed.

##### DH-04 — The hook before a push runs the generator of the pushed commit on the machine before the push is accepted, and its short cut "push doesn't touch cron" is not what the line does (ISSUE (latent))
- **Area and flow:** PRE L48-55 if the hook is installed.
- **Issue category:** weakness (code of the commit is run by its own check); intended against actual (a comment) (examined: failure handling).
- **Intended behaviour and source:** the guard is to skip a push that "doesn't touch cron"; a drift "is UN-PUSHABLE" (IS-034). HISTORICAL.
- **Actual code path:** PRE L48-60.
- **Actual behaviour and effective value:** FACT: the test asks whether the registry could be unpacked from the pushed commit, not whether the push changes it. The three files are in every tree since 23-Jun-2026, so the comparison runs at each push; it is skipped, without a word, when the registry could not be unpacked: for a tree without one of the three files, for example when `main` is set back behind that day, or when the unpacking fails for another reason, for example for want of room. FACT: the generator that is run comes from the pushed commit. INTERPRETATION: whoever may push can run any code with the rights of the repository's owner before the check has decided; since an accepted push replaces the running files anyway, this adds little for the same person.
- **Evidence:** HD-S015, HD-S016, HD-S018.
- **Result and classification:** ISSUE (latent: the hook is not installed by default). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (b) fails (the hook is not wired by default, and the skipped comparison would refuse a good push, A16 SD-07). Not given.
- **Severity or impact:** none while the hook is out.
- **Owner:** A17.
- **Cross-reference:** HD-P07; A16 SD-07 (kept); DH-01.
- **Rama:** not needed.

##### DH-05 — The scanner before a commit does not look at everything that its text names: renamed files, comment lines and unreadable files pass, and when the list of files cannot be made the commit goes through (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** SSC, called by PCM in a clone where PCM was copied by hand.
- **Issue category:** intended against actual; failure handling; weakness (examined: logic and calculation).
- **Intended behaviour and source:** "Blocks a commit that stages a real credential", "PATTERN scan (any staged text file)" (IS-040), "BLOCK committing a real credential" (IS-039); a workbook that cannot be read is refused, "FAIL CLOSED" (IS-041, IS-213); on the other side "Deliberately conservative to avoid false positives" (IS-041). HISTORICAL.
- **Actual code path:** SSC L88-129, L132-169, L172-206; PCM L15-22.
- **Actual behaviour and effective value:** FACT: the list holds the files that git calls added, copied or modified. INTERPRETATION, by git's manual: with its default detection of renames, a file that is renamed in the same commit and keeps at least half of its content is none of these and is not read; a file that changes more counts as added and is read. The name `.env` is not tested for a renamed file either, also when its content did not change. FACT: a line that begins with `#`, a second assignment on one line, a name in quotation marks and a file that git does not hand over are not reported (the shape of a Telegram token is, outside a comment line, whatever its name); an error while the list is made lets the commit pass with a line of text, while the same scanner refuses a workbook that it cannot read; only the exact file name `.env` is refused by name. FACT: the scanner runs on the PC only and a user can pass it with an option of git; no hook on the server repeats it.
- **Evidence:** HD-S040 to HD-S047.
- **Result and classification:** ISSUE; KNOWN DEFECT contested, for the renamed file only. FACT; INTERPRETATION; HISTORICAL. (a), (b) and (d) hold with git's default setting, as long as half of the content stays the same. Reading 1: "any staged text file" names the kind of scan, which is "deliberately conservative"; then the case is not one that the text says it handles, (c) fails and no label is due. Reading 2: the text promises that each staged text file is read; a rename with a change is an everyday commit; (c) holds. Both stated; not given. The other gaps follow from the written rules.
- **Severity or impact:** a safeguard with known gaps; what follows from them is not looked for (D-07).
- **Owner:** A17.
- **Cross-reference:** HD-P05; DH-34 (what it does as written).
- **Rama:** the contested reading (section 11.2).

##### DH-06 — A push that raises the version of the database closes it for every program that opens it through the store until the next start of the trading program in the closed hours, and neither hook looks at the version, at a copy or at the time of that start (ISSUE)
- **Area and flow:** a push with a new version constant, the evening jobs after it, the next start.
- **Issue category:** flow and state; weakness (a rule that no program holds) (examined: consistency across components).
- **Intended behaviour and source:** "Schema bumps apply at the next boot" (IS-163); such a push only "IMMEDIATELY BEFORE an off-market boot" (IS-167); the rule "is a PROCEDURE (calendar rule), not code" (IS-186); two ways out, neither decided (IS-182; IC-10); evening jobs without their database are among the expected alarms (IS-171). Rama's accepted input: a verified backup before any migration (IS-238); whether an automatic restart was meant to apply a new version is OPEN (IS-237). HISTORICAL.
- **Actual code path:** POST L30-41; PRE L24-79; `core/state_store.py` L134-139, L326-355 (A03).
- **Actual behaviour and effective value:** FACT: neither hook reads the version, asks for a copy of the database or knows the time of the next start. FACT: from the checkout on, every new opening of the older database through the store is refused with a CRITICAL alert file; a program that needs the store stops, one that only records its heartbeat goes on without it (`utils/cron_heartbeat.py` L80-95), until `main.py` applies the change at a start outside the exchange's hours (A03 N-17, N-21). DAS, which compares the two versions, is called by no hook, and run in the project folder after such a push it reports the wanted state as a BLOCKER (DH-07). HISTORICAL: the night of 27-Jul-2026 is recorded as such a case.
- **Evidence:** HD-S023, HD-S025, HD-S026, HD-S057.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails (no mechanism of A17's files handles the case; the refusal of the store works as intended). Not given.
- **Severity or impact:** the evening reports and checks of that day that need the store fail together, each refused opening with an alert file of its own; after such a push in market hours the trading program itself cannot start again before 15:30, and each automatic try, ten seconds after the last, leaves a new alert file (A03 N-17, kept); a backup exists only if a person or the nightly job made it.
- **Owner:** A17 (the hooks); A03 (the store and the migration); A16 (the jobs).
- **Cross-reference:** HD-P10; A03 N-17, N-18, N-21, N-23, N-36 (kept); OIR A03-04, A03-05 (not asked again); IC-10; DH-02, DH-09.
- **Rama:** not needed to classify.

##### DH-07 — The deploy check says that it blocks failures of "trading/capital correctness", which it does not check, and its answer depends on the tree from which it is started (ISSUE)
- **Area and flow:** DAS, run by hand before a deploy.
- **Issue category:** intended against actual; failure handling (examined: consistency across components).
- **Intended behaviour and source:** it "BLOCKS a deploy only on a BLOCKER-class failure (database integrity · schema-version parity · trading/capital correctness)" (IS-045); the same in a checklist (IS-169); two end codes, 0 and 2 (IS-047); against it the report of its making lists integrity, foreign keys and version (IS-170) and its tests know no other blocker (IS-211) (IC-09). HISTORICAL.
- **Actual code path:** DAS L24-28, L37-75, L84-100.
- **Actual behaviour and effective value:** FACT: four things block: the file does not open, `quick_check`, foreign keys, the version. Nothing is asked about trades, positions or capital. FACT: a database without the table for its version ends the script with an error text and code 1, which the text does not list; INTERPRETATION: so does a file that is no database. HISTORICAL: on the PC it also ended with 1 although every check had passed, because its signs could not be printed in the console's character set (HD-S059). FACT: the version comes from the tree in which the script lies: in the project folder before a push it compares with the old code, after a push with the new one. The text says neither from which tree nor against which copy it is to be run. FACT: `analytics.db`, which every opener of the store needs (A03 Y-04), is not looked at. No program calls the script.
- **Evidence:** HD-S055 to HD-S059.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails for the third class (there is no mechanism for it), and (d) fails, since two sources describe the check without it. Not given.
- **Severity or impact:** "OK (blockers clear)" (DAS L94) can be read as an answer on trading correctness that nobody asked; run in the usual folder before the push, the version test says nothing about the commit that is to come.
- **Owner:** A17.
- **Cross-reference:** HD-P06; A03 N-36, Y-04, G-03, D-27, U-32 (kept); IC-09; DH-33.
- **Rama:** not needed.

##### DH-08 — No file describes or performs the whole way from an empty machine to the declared state: the rebuild guide leaves out the security files, the security watcher and the firewall, and the ban setting has no written way onto the machine (ISSUE)
- **Area and flow:** the routes of HD-S070 taken together: INS, DEP, ICP, the headers of units, hooks and settings, `docs/disaster_recovery.md`, `docs/06_deployment_guide.md`.
- **Issue category:** weakness (an incomplete route); consistency across components (examined: failure handling).
- **Intended behaviour and source:** the rebuild guide lists the steps after a loss of the machine and calls the hooks "all git-tracked and re-installable" (IS-123); the installer's comment speaks of image rebuilds (IS-024); the tool's README speaks of a rebuild that "restores governance" (IS-051); the project's own rules want "Everything automated and verified" (IS-134). For the ban setting no source gives a command; its file names a path (IS-095). HISTORICAL.
- **Actual code path:** `docs/disaster_recovery.md` L185-227; INS; ICP L35-71; JAIL L1; SSHD L2-4; AUD L8-9; LRT L13; the headers of POST, PRE, PCM, CWS.
- **Actual behaviour and effective value:** FACT: each file covers a part. Left out by the rebuild guide: SEV, the wrapper, the log-in, ban and audit settings, the firewall, INS and the log rotation. JAIL has neither an install nor a reload command in any file; SSHD has a way in and none back; ICP takes its links back and leaves its rules, as it says. No file lists the system's packages that A17's programs call (`iptables`, `netfilter-persistent`, `sudo`, the audit tools, the ban service, `sqlite3` stands in two guides only). FACT: no route tests its own result by itself (tests by hand: HD-S072); ICP prints what it finds and ends with "Done." also when it found none of its rules.
- **Evidence:** HD-S070 to HD-S072; SG-S060 to SG-S062, SG-S065, SG-S066; DK-S013, DK-S042, DK-S049; UL-S035.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (what is missing has no mechanism).
- **Severity or impact:** a machine that is rebuilt by the guide trades, but without its watcher, its copy protection, its ban and log-in settings; the premarket check names the missing watcher, ban and audit services (`scripts/preflight/checks/services.py` L85-94, A20), and no program names the missing wrapper, log-in setting or firewall rule.
- **Owner:** A17.
- **Cross-reference:** HD-P09, SG-P07; UN-04, UN-05, UN-08; DD-01, DD-04, DD-05; A03 J-01, J-19, J-22 (kept).
- **Rama:** Q-03 (section 11.1).

##### DH-09 — Taking a deploy back rests on texts only: the quick way is undone by the next push, the guide's table knows neither packages nor the database, and older code refuses a database that has grown (ISSUE)
- **Area and flow:** the return to an earlier commit after a bad deploy.
- **Issue category:** failure handling; weakness (examined: flow and state).
- **Intended behaviour and source:** the runbook's two ways, TEMPORARY by hand on the machine and DURABLE by a pushed revert (IS-168); the target is the last commit that is proven to start (IS-174) or a tag, with a copy of both databases first (IS-163); DEP's table (IS-108). HISTORICAL.
- **Actual code path:** none in A17's hooks; POST treats a revert like any other push.
- **Actual behaviour and effective value:** FACT: no program makes the tag, the copy or the return, and none stops a push while the temporary state stands; POST then overwrites it. FACT: DEP's table has units, log rotation, crontab and two settings files, below it a revert of the code; it names no packages, no database and no hook, and its copy of the crontab lies in `/tmp`. FACT: after a raised version of the database older code refuses to open it (A03), so neither way leads back then; two lines of the map say that a switch in the settings is the way in such a case (HD-S073).
- **Evidence:** HD-S070, HD-S073, HD-S074; DK-S046.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (no mechanism exists; the runbook states the limit of the quick way itself).
- **Severity or impact:** the return under time pressure depends on what one person remembers; the next push, whoever makes it, silently ends it.
- **Owner:** A17.
- **Cross-reference:** HD-P10; A03 J-19, J-45, N-18 (kept); OIR A03-05 (not asked again); DH-06, DD-05.
- **Rama:** not needed.

##### DH-10 — The operator's guide has settings edited on the machine, and the next push sets every edited tracked file back without a word (ISSUE)
- **Area and flow:** `config/*.yaml` and other tracked files on the machine; the checkout of POST.
- **Issue category:** consistency across components; flow and state (examined: failure handling).
- **Intended behaviour and source:** "Edit with" an editor on the machine, the change applies at the next restart (IS-127, IS-128); against it the same guide for two settings of a strategy file (IS-135), "Source of truth for CODE = the PC / `origin`" (IS-175) and no partial deploy (IS-160) (IC-12); after a loss the folder of settings comes back by a copy from a backup (IS-176). Whether files beside the committed ones changed values is OPEN (IS-242). HISTORICAL.
- **Actual code path:** POST L31; `docs/CONFIG_GUIDE.md` L12-21, L605-607, L625-627, L797-803.
- **Actual behaviour and effective value:** INTERPRETATION, by git's manual: `checkout -f` writes the committed text over a tracked file that was changed on the machine; the hook neither looks for such files before nor names them after. Until June and August 2026 this also held for two files that programs themselves wrote (HISTORICAL: for the first an incident of 21-Jun-2026 is named). FACT: since then the one is no longer in git, and for the other the program writes its state to another place (HD-S028). HISTORICAL: two edits of settings on the machine are dated, on 06-Jul and 29-Aug-2026 (HD-S076). FACT: the general part of the guide does not say that an edit must also be committed or that a push replaces it; only for two settings of a strategy file does the guide itself ask for "commit → push → restart" (IS-135); the evening check of A15 would report the edited file as a difference.
- **Evidence:** HD-S024, HD-S028, HD-S076.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (no mechanism protects an edit), and (d) fails, since one source wants the PC's text to win. Not given.
- **Severity or impact:** a limit or a switch that was changed on the machine, for example to trade less, returns to the committed value with the next unrelated push and applies from the next start.
- **Owner:** A17 (the hook); A02 (the settings and the guide's subject).
- **Cross-reference:** HD-S076; A07 XS-04, A03 J-45 (kept); OIR A07-29 (not asked again); IC-12; DH-30.
- **Rama:** not needed.

##### DH-11 — Three files keep the rules for an AI tool whose cron lines and folder were, by the message of a commit, taken off the machine on 04-Aug-2026, and the settings among them do not hold every limit that the charter calls enforced (ISSUE (minor))
- **Area and flow:** TCS, TCA, TRD.
- **Issue category:** intended against actual (texts against the baseline); consistency across components (the charter against the settings).
- **Intended behaviour and source:** the copies exist "so a VM rebuild restores governance"; the lines stand "in the PERSONAL TOOLING section" of the committed crontab (IS-051); the charter says that its limits "are ENFORCED" by the settings file (IS-050); the map says live crontab only (IS-154); a later text says removed (IS-172) (IC-11). HISTORICAL.
- **Actual code path:** TRD L3-35; `deploy/cron/trading-system.cron` (A16).
- **Actual behaviour and effective value:** FACT: the committed crontab has no such section and the registry no such job; that TRD still names them is A16 SD-14 and stays counted there. FACT: the settings do not hold every limit that the charter calls enforced: there is no rule for unit files or for a secret other than `.env`, and for Python files and databases the rules name the tool's own commands and `sqlite3` only; what the tool refuses by default is not in the files (TCA L9-20, TCS L4-19). FACT: TRD's last command writes the user's whole crontab from the committed file, which today equals what a push installs. FACT: no program of the baseline reads the three files; whether the tool applies its charter by itself depends on the tool (HD-S068).
- **Evidence:** HD-S065 to HD-S068.
- **Result and classification:** ISSUE (minor: left-over files). FACT; HISTORICAL. KNOWN DEFECT: not considered (texts for a tool that no committed job starts, no mechanism of the system).
- **Severity or impact:** minor; a rebuild by these texts sets up rules for a tool that no committed job starts.
- **Owner:** A17.
- **Cross-reference:** HD-P08; A16 SD-14 (kept); IC-11.
- **Rama:** not needed.

##### DH-12 — Which hooks were installed, which commit was deployed and whether the deploy checks were run is not established (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the state of the bare repository, the project folder and the operator's PC at the baseline.
- **Issue category:** none (a gap of evidence).
- **Intended behaviour and source:** the installed hook equals the file (IS-031); PCM in each clone (IS-039); DPF and DAS before a deploy (IS-048, IS-045). HISTORICAL.
- **Actual code path:** none; no copy of an installed hook, no log of a push and no output of a check is in the baseline.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED. HISTORICAL: the last statement on the live hook is of 02-Sep-2026; git's own log of the bare repository, which held a line for each push, is not in the repository. INTERPRETATION: of the 32 commits after the last recorded deployment (02-Sep-2026), the baseline included, production held at least the fourth, by a reading of 10-Sep-2026, and at most the sixteenth, by the messages of the last commits (HD-S075).
- **Evidence:** HD-U01 to HD-U04; HD-S002, HD-S003, HD-S075.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** for single days legacy texts name the commit that ran (HD-U04, HD-S075); for the day of the baseline none does.
- **Owner:** A17.
- **Cross-reference:** A16 SD-15, A06 WI-24, A09 XC-03, A03 E-16 (kept); UN-10.
- **Rama:** not asked.
