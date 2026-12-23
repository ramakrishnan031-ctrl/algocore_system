##### SE-01 — The unit of the security watcher forbids new privileges, and three of the watcher's questions are asked through `sudo`; under the committed unit they get no answer, and no answer is read as "nothing found" (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** SEV L28 and the calls of `sudo -n` in SMN L309, L345 and L542: the number of sessions, the start time and user of a session, and the copies without permission; also the name of the other side in the message on a switched-off protection.
- **Issue category:** consistency across components; failure handling (examined: intended against actual, logic and calculation).
- **Intended behaviour and source:** too many sessions are to raise an alert (IS-071); "A raw scp run without a token is caught by the auditd bypass check" (IS-081), and CPG and CGD rely on it (IS-083, IS-086); the settings and the functions name these calls as made through `sudo`, with an empty answer "on any error" (IS-078); the check itself is "Best-effort: silently no-ops if auditd/ausearch is unavailable" (IS-068). HISTORICAL.
- **Actual code path:** SEV L19-21, L28; SMN L302-323, L342-364, L537-549, L772-794, L824-865.
- **Actual behaviour and effective value:** FACT: the unit sets `NoNewPrivileges=true`; the functions call `sudo -n` and turn each failure into an empty answer, without a line in the log. INTERPRETATION, by the manuals of systemd, sudo and the Linux kernel: a process with this flag and its children cannot become `root` through `sudo`. Under the committed unit check 7 then always counts zero, check 9 finds no copy, and the pass ends, when no other check finds something, with the last-run file "clean" and a fresh state file, which four readers take as a sign of health (SG-S070, SG-S072). FACT: check 9 also moves its mark forward when the question failed, so the copies of that time are never looked at later.
- **Evidence:** UL-S025; SG-S022, SG-S024, SG-S033, SG-S072, SG-S083; own reading of SMN L300-323, L824-865 and SEV.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; INTERPRETATION; HISTORICAL. (a) holds (two checks with their calls) and (b) holds by the manuals for each pass under this unit. Reading 1: the documented set-up is the committed unit, the settings file says without a condition that such a copy "is caught" and such a session count raises an alert; then (c) and (d) hold. Reading 2: the functions' own texts foresee an empty answer when the source cannot be asked, so (d) fails for the copies and for the sessions; and texts of July 2026 show calls of `sudo` by the monitor's code that ran, and an outside place in its store (SG-S083), so that the installed unit may have differed and (c) is not established. Both stated; not given.
- **Severity or impact:** two of the ten checks may never have worked under the service manager, with every sign of health; the copy protection then has no second line (SE-02).
- **Owner:** A17.
- **Cross-reference:** SG-P01; SE-02, SE-13 (what was installed); UN-33.
- **Rama:** the contested reading (section 11.2).

##### SE-02 — A copy that a PC starts is said to be found afterwards; by the rules and the check as written it is not, for `sftp`, `rsync` and the present form of `scp`; and a copy started on the machine is missed for `rsync` without a user name and for `scp` with a certain letter in an option (ISSUE)
- **Area and flow:** copies from the machine to a PC that the PC starts; AUD L45-47; SMN L510-528.
- **Issue category:** intended against actual (conflicting sources, IC-13); logic and calculation (the reading of options) (examined: consistency across components).
- **Intended behaviour and source:** "A PC-INITIATED pull cannot be intercepted here -- security_monitor's auditd bypass check detects those" (IS-083); "detected post-hoc" (IS-086); the map calls a pull by a PC "detect+alert only" (IS-149); against it the map's own note of June 2026 that the newer `scp` "may evade" the rule (IS-152) (IC-13). Inbound pushes do "NOT false-fire" (IS-069); the audit rules' text says that the check looks for "a host:path destination" (IS-097), while a test wants a remote source counted too (IS-214). HISTORICAL.
- **Actual code path:** AUD L45-47; SMN L510-528, L824-865.
- **Actual behaviour and effective value:** INTERPRETATION, by the release notes of OpenSSH: since version 9.0 `scp` uses the SFTP protocol; the machine then runs the server's SFTP part, as for `sftp` itself, and none of the three rules names that part, so there is no record to look at. FACT: for `rsync` only `user@host:` or `::` counts as a copy to the outside; `host:/path` and the server form that a PC starts do not. FACT: for `scp` a word of options with a `t` in it counts as inbound, `-oPort=…` or `-lt` too, and one with an `f`, such as `-rf`, as outbound. FACT: a copy that brings a file in counts as outbound when it names a remote source, as the test wants and the audit rules' text does not. INTERPRETATION, by the manuals of the log-in service and of `rsync`: CGD's sentence that a copy started by a PC runs "the real binary by absolute path" and never meets the wrapper holds for the SFTP service only; `rsync` and the older `scp` are looked up in the search path of the session, so they can meet the wrapper and be refused, in both directions (SG-S055). FACT: when the check is asked after a gap of more than about ten minutes, the older records are not read.
- **Evidence:** SG-S022, SG-S023, SG-S055, SG-S067.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: for `scp`, (d) fails, because the map says itself that the newer copy may pass unseen and put the better record off, and (c) is not established, since the version on the machine is unknown (SG-U03); for `sftp` started by a PC, (a) fails (no rule names the server's part); for `rsync` started by a PC, (c) is not established (such a copy may meet the wrapper first, SG-S055). Not given.
- **Severity or impact:** the text of the gate and of the settings promises more than the machine can see; whoever holds a log-in key can copy without a trace in the copy record.
- **Owner:** A17.
- **Cross-reference:** SG-P02; IC-13; SE-01, SE-08; OIR A02-09 (not asked again).
- **Rama:** not needed to classify.

##### SE-03 — The approval of a log-in key also accepts, without naming them, every other change that the monitor has not yet reported (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `ASK --apply`, which runs SMN with `--baseline`.
- **Issue category:** logic and calculation; intended against actual (examined: flow and state).
- **Intended behaviour and source:** "It ALWAYS sends a Telegram so a re-baseline can NEVER happen silently" (IS-074); on the other side the mode is to "capture current state as known-good (no alerts). Run once at setup." (IS-063); it is to be run "After ANY legitimate SSH key rotation" (IS-072), as it was in July 2026 (IS-197); the tool's text speaks of the key file alone, and the second process is there so that the message on the changed key file "clears now" (IS-079). HISTORICAL.
- **Actual code path:** ASK L107-139; SMN L1300-1333, L1376-1382.
- **Actual behaviour and effective value:** FACT: the second process runs all ten checks, stores the present content of each watched file, each address of the whole log-in log and the present switch of the copy protection as known, and drops the findings. The message to Rama names the keys only; the findings that were dropped are written nowhere, and ASK prints "ok" for the second process. FACT: a change of the trading unit, of the log-in settings or of `config/system_config.yaml`, and a copy without permission, that fell into the time since the last pass is then never reported. INTERPRETATION: with the unit's passes one minute apart the window is short; it is long after a stop of the monitor.
- **Evidence:** SG-S010, SG-S034, SG-S046, SG-S047; own reading of ASK L107-139.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; INTERPRETATION; HISTORICAL. (a) and (b) hold: whenever another change is waiting, it is accepted without a word. Reading 1: "a re-baseline can NEVER happen silently" covers what the step does, and it re-baselines everything, while the tool's own text speaks of the key file alone; then (c) and (d) hold. Reading 2: the sentence means the keys, for which the message is sent, and the text of `--baseline` wants no alerts; then (d) fails. Both stated; not given.
- **Severity or impact:** a change that should raise a CRITICAL message can pass for good through the very step that follows a suspicious or a rightful change of keys.
- **Owner:** A17.
- **Cross-reference:** SG-P03; A03 G-08 (two runs at one time, and a damaged state that is accepted silently: kept); SE-05, SE-06; SG-P12.
- **Rama:** the contested reading (section 11.2).

##### SE-04 — The watched list leaves out most of what decides how the machine runs, among it the controls' own files, and one of its CRITICAL entries cannot raise a message under the unit's user (ISSUE)
- **Area and flow:** the list of watched files (SEC L125-134), check 6, the switch check and the audit rules.
- **Issue category:** weakness (coverage); consistency across components (examined: intended against actual, failure handling).
- **Intended behaviour and source:** the files are compared by content (IS-073), with severities by file (IS-061); the audit rules are the record of who and when (IS-097); the map describes the watcher as a "file-integrity monitor" and the audit rules as a watch on `.env`, `config/`, units, keys and `sudoers` (IS-156). An audit of July 2026 asks to add the folder of additions to the list (IS-202), and a text of August 2026 notes that it is not watched (IS-189). No source says that the list is complete or why another file is left out; Rama's input for the new system: "Need a broader check & alert required" (IS-235). HISTORICAL.
- **Actual code path:** SEC L125-134; SMN L721-769, L797-821; AUD L15-34.
- **Actual behaviour and effective value:** FACT: not in the list: the units of the token watcher, alert watcher, watchman, watchdog and dashboard; the folders of additions, whose files change a unit without changing the listed one; the folder of `sudo` rules; the hooks; the crontab; the script that `root` runs; the key files of other users; the ban and audit settings; the closed hours, permission time and session limit in `config/security.yaml`; the monitor, the gate, the wrapper and its links, and the files below `data_store/security/`, which are believed as they are found: a permission or a list of accepted keys written by hand counts. The audit rules record some of these for a person who asks; no program reads those records. FACT: `/etc/sudoers` stands in the list as CRITICAL; the program's own comment says that the unit's user cannot read it, it is skipped, and the name goes to a place in the state file that nothing reads.
- **Evidence:** SG-S017, SG-S031, SG-S040, SG-S058, SG-S067 to SG-S069; UL-S055.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered, for the entry of `/etc/sudoers`: (d) fails (the program's text says that it "stays skipped"). Not given; for the files outside the list no mechanism exists.
- **Severity or impact:** a change of a file that starts programs as `root` or that switches a control off can go unseen; the additions to the trading unit that legacy texts describe were of this kind.
- **Owner:** A17 (the program and the rules); A02 (the settings file).
- **Cross-reference:** SG-P04; A02 F-07 (the reader of the file, kept); OIR A02-09 (not asked again); UN-03, SE-01.
- **Rama:** not needed.

##### SE-05 — A changed file is reported in one pass only and, for WARNING and INFO, handed to the sender once; when nothing else is found, the monitor calls itself clean a minute later (ISSUE)
- **Area and flow:** checks 1 and 6 of SMN, the sending, the state and the last-run file.
- **Issue category:** failure handling; flow and state (examined: logic and calculation).
- **Intended behaviour and source:** "IT DOES NOT GO QUIET" for a condition that stays (IS-065); a file for the mail for each CRITICAL (IS-066). For a WARNING or INFO that fails, the notifier's own rule is "drop on failure", after its repetitions for a time-out or a busy service (IS-098). HISTORICAL.
- **Actual code path:** SMN L639, L759, L1146-1196, L1199-1221, L1279-1288, L1387-1394.
- **Actual behaviour and effective value:** FACT: the pass that sees the change stores the new content as the known one, so the next pass no longer finds the change, and the repetition of lasting messages never applies to it; only a key that is not accepted, or too many keys, are found again. The state notes the message as sent before it is handed over, and the result changes nothing. For CRITICAL the alert file for the mail remains as a second way. For WARNING, which covers a new address, changed settings of lower rank, too many sessions and failed log-ins, a refused or failed message is lost except for a line in the journal. When nothing else is found, the last-run file, which the control tower shows, says "clean" from the next minute on.
- **Evidence:** SG-S013, SG-S016, SG-S026 to SG-S028, SG-S030.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails for the repetition (the rule's text ties it to a condition that is found again, and a changed content counts as one event), and for the lost WARNING (d) fails (the notifier's rule drops it on purpose). Not given.
- **Severity or impact:** a change that nobody read at once leaves no standing sign; the reader of the control tower sees a clean monitor.
- **Owner:** A17; A14 (the sender); A15 (the control tower's reading).
- **Cross-reference:** SG-P05; A02 K-20 (kept); SE-06; SE-30.
- **Rama:** not needed.

##### SE-06 — With Telegram switched off in the settings the copy gate's messages can be neither sent nor written for the mail, and the approval of a key prints "sent" for a message that was not (ISSUE)
- **Area and flow:** CPG L268-300 with RCP; ASK L57-67, L132-139; the notifier's switch (A14).
- **Issue category:** consistency across components; intended against actual (conflicting sources, IC-14); failure handling (examined: logic and calculation).
- **Intended behaviour and source:** the gate writes an alert file "when Telegram did NOT deliver (notifier missing/ unconfigured, disabled, or the send failed)" (IS-099); ASK "ALWAYS sends a Telegram" (IS-074); on the other side the switch "silences ALL alerts (main app AND cron) with no exceptions" and "no sentinel" (IS-098), and the operator's guide calls the CRITICAL mails "a separate path" (IS-133). HISTORICAL.
- **Actual code path:** CPG L280-300; ASK L57-67; `alerts/telegram_notifier.py` L271-297, L373-382 (A14); SMN L1199-1221.
- **Actual behaviour and effective value:** FACT: when the switch is off, the notifier's two names are in the environment and the command is typed in `PROJ`, the notifier answers with success; the gate takes that as delivered and writes no file, against its own text. Without the names it writes the file; from another folder the switch is not seen (A02 K-16, kept). The committed file has the switch on. The monitor asks another way and writes the file for a CRITICAL. FACT: the gate writes its alert file relative to the folder in which the command was typed, so outside `PROJ` the mail program does not find it. FACT: ASK prints "sent" whenever the call did not end with an exception, also when Telegram refused the message or is switched off; a WARNING of ASK has no second way.
- **Evidence:** SG-S027, SG-S048, SG-S057; own reading of CPG L268-300 and ASK L57-67.
- **Result and classification:** ISSUE (the switched-off case is latent: it needs another setting than the committed one). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails for the switched-off case (the notifier's text wants silence, IC-14); for the folder (c) is not established (from which folder the command is typed is not stated); for the printed word "sent" (a) fails (the result is not looked at). Not given.
- **Severity or impact:** a permission, a refusal by the closed hours or a new accepted key can pass without any message while the screen says otherwise; the copy record still holds the gate's lines.
- **Owner:** A17; A14 (the notifier's answer and its switch).
- **Cross-reference:** SG-P05; IC-14; A02 K-16 (kept); A03 G-36 (MATCH for the gate as well, kept; it does not speak of the switch); SE-05, SE-31.
- **Rama:** not needed to classify.

##### SE-07 — "Key-only" log-in is named in three files as the real barrier, but no file of the baseline sets it and no check proves it (ISSUE)
- **Area and flow:** the log-in service; SSHD, JAIL, SMN, SEC.
- **Issue category:** weakness (an unproved assumption); intended against actual (examined: consistency across components).
- **Intended behaviour and source:** "key-only SSH is the gate" (IS-060, IS-070); "SSH is key-only" (IS-095); one setting only, by Rama's decision, with the sentence "No root keys exist" (IS-096), which an audit of August 2026 contradicts (IS-187; IC-15). A log-in through the private network only was refused in July 2026 (IS-180, IS-196), so the key is the one barrier. HISTORICAL.
- **Actual code path:** SSHD L6-13; JAIL L3-14; SMN L634-719.
- **Actual behaviour and effective value:** FACT: SSHD sets `PermitRootLogin no` and nothing on passwords. No program asks the log-in service for its effective settings; the watched list would report a changed file, and a setting that comes from another file of the same folder or from an update of the packages would not be seen. The monitor counts log-ins with a key only, so a log-in with a password would not appear in check 2. HISTORICAL: the setting was found on the machine in July and August 2026, in a file of the system image.
- **Evidence:** SG-S003, SG-S015, SG-S065, SG-S085, SG-U05.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (no mechanism sets or checks it).
- **Severity or impact:** on a new machine or after a change of the image's file the barrier on which the other controls lean can be missing without a sign; the monitor would then report no log-in with a password as a new address.
- **Owner:** A17.
- **Cross-reference:** SG-P06; IC-15; DH-08; SE-13.
- **Rama:** not needed.

##### SE-08 — A copy permission is tied to nothing but time, and the gate and the monitor count the same sessions by different rules (ISSUE)
- **Area and flow:** RCP and CPG L118-242; SMN L772-794.
- **Issue category:** weakness (width of the permission); consistency across components (examined: logic and calculation).
- **Intended behaviour and source:** "every off-box copy leaves a deliberate, attributable trail" (IS-084); by the map `git` and `ssh` "are NOT wrapped" (IS-156), and a report of the dashboard project says that a download by a web page "would bypass copy-protection entirely" (IS-203); a permission for 15 minutes (IS-085); more sessions than the limit raise an alert, never a block (IS-071), while at the gate they refuse the copy (IS-082). How long the record of copies was to be kept, and whether a copy of the backups off the machine was intended, is OPEN (IS-239, IS-244). HISTORICAL.
- **Actual code path:** CPG L118-165, L201-242; RCP L46-99; CGD L25-37; SMN L776-793.
- **Actual behaviour and effective value:** FACT: the permission holds an ID, a reason that may be missing, a user and two times; it names no target, file, direction or number. During its time each copy by each user who can run the gate passes, outside the closed hours and with at most two addresses, and the monitor leaves out every copy of that time, those that go past the wrapper too. FACT: the wrapper, the audit rules and check 9 know three programs only; data that leaves by another one (`ssh`, `git`, `curl`, a page of the dashboard) leaves no line in the copy record. FACT: when the line for a permitted copy cannot be written, the copy goes on and only an error line in the log remains. The user is noted from a name in the environment. FACT: the gate counts different addresses, the monitor connections, both with the limit 2; three sessions from one PC are an alert for the one and one address for the other. FACT: where `sudo` gives no answer the gate counts zero and its third rule lets pass. FACT: a copy that brings a file in is refused under the same rules as one to the outside, although the text speaks of outbound copies.
- **Evidence:** SG-S022, SG-S029, SG-S040, SG-S051 to SG-S056.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (the parts do what their steps say; the width contradicts no source in words).
- **Severity or impact:** one permission covers any number of copies by anyone who can run the gate; the record holds the command of a copy through the wrapper, but nothing of a copy past it in the permitted time, which raises no message either.
- **Owner:** A17.
- **Cross-reference:** SG-P08; A03 G-29 (kept); OIR A03-46 (not asked again); SE-01, SE-02, SE-09; SE-33, SE-34.
- **Rama:** not needed.

##### SE-09 — A withdrawal that could not be carried out is reported as done, and a permission that was withdrawn still excuses copies for the monitor (ISSUE)
- **Area and flow:** RCP L102-113, CPG L193-198, SMN L582-609.
- **Issue category:** failure handling; flow and state (examined: consistency across components).
- **Intended behaviour and source:** "revoke (delete) the active token now" (IS-084); the closed hours stand above a valid permission (IS-080, IS-218). HISTORICAL.
- **Actual code path:** RCP L102-113; CPG L193-198; SMN L582-609, L843-856.
- **Actual behaviour and effective value:** FACT: `clear_token` gives back whether the file was removed; the caller does not look at it, writes the line of the withdrawal into the copy record, sends the message and prints that it is done. The permission then holds until its time is over. FACT: the monitor builds the permitted times from the issue lines only and adds 180 seconds before and after each permitted copy; so a copy past the wrapper raises nothing after a withdrawal, in the closed hours that begin during a permission, and for three minutes after a permitted copy.
- **Evidence:** SG-S022, SG-S057; own reading of RCP L102-113 and SMN L582-609.
- **Result and classification:** ISSUE (the failed removal is latent: it needs a file that cannot be removed). FACT; HISTORICAL. KNOWN DEFECT considered: for the failed removal (c) is not established (no source speaks of the case, and the file belongs to the same user); for the monitor (a) fails (it has no mechanism for withdrawals). Not given.
- **Severity or impact:** at most 15 minutes after a withdrawal, three minutes after the end of a permission; the operator believes that the way is closed.
- **Owner:** A17.
- **Cross-reference:** SG-P09; SE-08.
- **Rama:** not needed.

##### SE-10 — When too many sessions are found, the monitor sends the addresses to a public service on the internet without encryption, and the address of that service is in no settings file (ISSUE)
- **Area and flow:** SMN L376-409 within check 7.
- **Issue category:** weakness (a call to the outside that the settings do not declare) (examined: failure handling, consistency across components).
- **Intended behaviour and source:** the program's header names a "per-IP breakdown enriched with best-effort GeoIP"; a comment says that a free service is asked because no list of places is installed, and that the look-up "never blocks or delays the alert on lookup failure" (IS-077). No text of the settings file speaks of it. The decision "NO ENCRYPTION ANYWHERE" (IS-205) concerns stored data and says nothing on this call. HISTORICAL.
- **Actual code path:** SMN L376-409.
- **Actual behaviour and effective value:** FACT: a plain request carries the address of the connected side, one address after the other before the message is built, with two seconds for the connection and two for each wait, so that a slow service delays the message; one answer is kept for 30 days, an empty one too; private addresses are not asked for. It is the one call of the program to the outside besides the alerts, and a report or an approval by hand can start it as well. FACT: nothing in `config/security.yaml` names or switches it.
- **Evidence:** SG-S019, SG-S020.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (the call works as its comment says; that the settings do not name it contradicts no mechanism).
- **Severity or impact:** no trading effect; the address of the operator's connection leaves the machine readable for the network, and the answer, which nobody proves, stands in the alert.
- **Owner:** A17; A02 (the register of settings, which does not hold the address).
- **Cross-reference:** SG-P10; SE-01 (whether check 7 ever counted under the unit).
- **Rama:** not needed.

##### SE-11 — When the monitor cannot read its settings, the keys or the log-in log, it goes on with built-in values or an empty list, sends no message about it and, when nothing else is found, calls the pass clean (ISSUE (latent))
- **Area and flow:** SMN L118-210, L654-662, L1279-1333; the readers of the same settings file in A15 and A20.
- **Issue category:** failure handling; consistency across components (examined: intended against actual).
- **Intended behaviour and source:** "an empty allow-list makes check_authorized_keys skip the unexpected-key test entirely"; "silently disabling the check is worse than a wrong value" (IS-072); on the other side the program "NEVER crashes its caller" (IS-060). For a log that cannot be read no source was found. HISTORICAL.
- **Actual code path:** SMN L131-133, L177-183, L188-210, L243-257, L616-620, L654-667, L1279-1305, L1328-1333, L1349-1388.
- **Actual behaviour and effective value:** FACT, the settings: a missing file gives a warning line in the log, a damaged one an error line, an empty one no line; none gives a message, and the built-in values that then apply hold no accepted key. If the operator's own list exists it still fills the gap; if that is missing or damaged as well, the test for a foreign key is left out without a word. FACT, the keys: when `ssh-keygen` gives no answer, the list of keys is empty, and the tests for a foreign key and for too many keys find nothing, without a line in the log; a change of the file is still reported. FACT, the log: when it cannot be read, checks 2 to 5 work on an empty list and find nothing. FACT, in these cases and when a check ends with an error: the last-run file gives the full number of checks, because the number is the length of the list, and, when no other check finds something, "clean". FACT: an operator's list or a state file that is no JSON object, or a state with bytes that are no UTF-8, ends each pass with an error before a message is sent; the last-run file then grows old. That the settings are read without validation, and that the readers of the file treat a missing one differently, is A02 F-07 and stays there.
- **Evidence:** SG-S011, SG-S012, SG-S014, SG-S030, SG-S071, SG-S073 and row 1 of its table of the ten checks; own reading of SMN L188-257, L616-620, L1295-1402.
- **Result and classification:** ISSUE (latent: it needs a file that is damaged, missing or not readable). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails in part (the program's rule is to go on), and (a) fails for the silence (no mechanism reports it). Not given.
- **Severity or impact:** the strongest of the monitor's tests, or all tests of log-ins, can be off while it reports itself as clean.
- **Owner:** A17; A02 (the settings file).
- **Cross-reference:** A02 F-07, A03 G-09 (kept); SE-01, SE-05, SE-32.
- **Rama:** not needed.

##### SE-12 — Several of the monitor's rules for reading text cut or widen what they compare: the names of conditions, IPv6 addresses, `sudo` commands and the time of a line (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** SMN L83-89, L657-662, L671-718, L789 and the memory of messages.
- **Issue category:** logic and calculation; intended against actual (examined: failure handling, flow and state).
- **Intended behaviour and source:** "every Finding.key encodes the IDENTITY of the condition"; every "change to what is wrong produces a DIFFERENT key" (IS-065), and a test guards that (IS-215); each repeated message promises the same: when anything about the condition changes, it "gets a new alert identity and fires at full severity again" (IS-065); a new address is reported (IS-061, IS-071); `sudo` commands outside the list are reported (IS-061). HISTORICAL.
- **Actual code path:** SMN L83-89, L260-283, L660, L671-698, L710, L715, L789, L1060, L1146-1196.
- **Actual behaviour and effective value:** FACT: the name of the condition "a key that is not accepted" is cut after 40 characters, less than one fingerprint, and the test fixes this cut form. INTERPRETATION: when one such key is present and a second is added that stands behind it in the sorted list, the name stays the same and the new state counts as a repetition of the old one. FACT: the change of the key file and the number of keys are reported by conditions of their own. The name of a `sudo` condition holds no user, the list of addresses is cut after 60 characters. FACT: from an IPv6 address only the leading digits are kept, so a second address with the same beginning is known; an address that begins with a letter is not seen. A `sudo` command is compared by the beginning of its first word, so an entry covers every longer name, and arguments, among them the file that is read or the service that is stopped, are neither compared nor shown. FACT: the names of the two log-in counts hold the hour, so a spike that lasts is sent every hour as a new one, and the longer waits never apply; an audit of August 2026 says the same of the attempts as `root` (IS-187). FACT: a line of the log-in log without an ISO time at its start is counted in every window, so with the older form of the time "the last hour" and "the last 15 minutes" are the whole file (latent: it needs such a log).
- **Evidence:** SG-S014, SG-S015, SG-S018, SG-S026; own reading of SMN L640-718, L1040-1196.
- **Result and classification:** ISSUE; KNOWN DEFECT contested, for the names of conditions only. FACT; INTERPRETATION; HISTORICAL. (a) and (b) hold: two states with the same beginning always share a name. Reading 1: the promise is that a new state is reported at once in full, and the condition for the changed file does that; the cut form is what the test asks for; then (d) fails. Reading 2: the sentence says "every" name, and each repeated message promises the same; the second key is a change of what is wrong, and its own finding is lowered to a repetition; then (c) and (d) hold. Both stated; not given. For IPv6 addresses (a), (b) and (d) hold, but (c) is not established: no source shows such a log-in. For the commands (d) fails: the key is named "prefixes", although its comment says "exact VM paths" (SEC L30). For the hourly names (d) fails: a comment and a test know them (SMN L1060; `tests/unit/test_security_monitor_realert.py` L283-285). For the time of a line (c) is not established.
- **Severity or impact:** a second foreign key, a log-in or a command that should be reported can pass as known; a lasting wave of failed log-ins sends a message each hour.
- **Owner:** A17.
- **Cross-reference:** SE-05, SE-30; SG-P05.
- **Rama:** the contested reading (section 11.2).

##### SE-13 — Which of the security controls were in force on the machine is not established (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the watcher's unit, the wrapper, the log-in, ban and audit settings and the files under `data_store/security/` at the baseline.
- **Issue category:** none (a gap of evidence).
- **Intended behaviour and source:** the map's list of controls (IS-156). HISTORICAL.
- **Actual code path:** none; no file of the machine is in the baseline.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: whether the installed unit had the setting of SE-01; which controls stood on the day of the baseline; the versions of the log-in service and the copy programs; the rights and content of the monitor's own files; whether passwords were off. HISTORICAL: texts of June to August 2026 describe them as installed and running.
- **Evidence:** SG-U01 to SG-U05; SG-S080 to SG-S086.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** the records of this part speak of the committed files only.
- **Owner:** A17.
- **Cross-reference:** A03 G-30 (kept); UN-10, DH-12.
- **Rama:** not asked.

##### SE-14 — The reminder for the holiday file promises "at most TWO CRITICAL notices" and no "further warning after this one", and gives a third on 1 January (ISSUE (minor))
- **Area and flow:** SMN check 10, the texts of its messages and its three phases.
- **Issue category:** intended against actual (a message against the code and the settings' comment) (examined: consistency across components).
- **Intended behaviour and source:** the settings file and the comment above the function: a phase has three values, so the check "can raise at most three CRITICALs per file per year" (IS-064); the messages: "This is the SECOND and LAST escalation", no "further warning after this one" and "you get at most TWO CRITICAL notices" (IS-064). HISTORICAL.
- **Actual code path:** SMN L905-954, L986-990, L1002, L1012-1017.
- **Actual behaviour and effective value:** FACT: for a file that stays missing the check gives a first notice from 15 December, a final one from 28 December and, on 1 January, a third with the name of the phase for the current year, each as CRITICAL. FACT: the two texts to Rama count two and call the second one the last.
- **Evidence:** SG-S025; own reading of SMN L883-1018 and SEC L66-84.
- **Result and classification:** ISSUE (minor: texts only; no message is lost). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails (the settings' comment wants the third). Not given.
- **Severity or impact:** minor; whoever takes the second message at its word does not expect another one.
- **Owner:** A17.
- **Cross-reference:** SE-37, SE-30.
- **Rama:** not needed.
