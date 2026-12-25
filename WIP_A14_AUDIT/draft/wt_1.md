##### WT-01 — Without the mail password the watcher neither refuses to start nor counts a mail error: it breaks off at the first alert, again at each new start, and then stays down (ISSUE; KNOWN DEFECT (provisional))
- **Area and flow:** the password of the watcher's mail sign-in, read from the variable that the settings name.
- **Issue category:** failure handling; intended against actual (conflicting sources).
- **Intended behaviour and source:** no locked decision names the case. Two texts do, and they differ (IC-08). The settings: "Resolved at boot", and an unset variable is an error, "fail-fast at alert_watcher boot rather than at first send" (IS-184). The watcher: "the outer except clauses categorize that as SmtpError so the watcher exits with the expected code path rather than crashing" (IS-151). The general rules give code 1 to a fault of the configuration at the start (IS-045, IS-164, IS-169). The deployment text of the same day warns of the state without the file of the variables, this one among them: "the service will start but every broker/notify call fails with a cryptic KeyError at first contact" (IS-294). HISTORICAL.
- **Actual code path:** CFL L923-949; AW L289-306, L582-602, L637-670, L762-773, L812-835; AWU L6-10, L32-33.
- **Actual behaviour and effective value:** FACT: at the start only the name of the variable is checked, not its value. The value is asked for at the first mail, after the connection to the mail server stands. A missing or empty variable then raises a value error. The clauses around it catch mail errors and file errors, and a value error is neither; so it leaves the pass, the loop and the program, with code 1. The service starts the watcher again after 10 seconds, the same file still waits, and by the numbers the unit stands in the state `failed` after about a minute. The alert file stays `.flag`. The watcher's own log has no line about the cause; the error text goes to the journal of the machine. While no file waits, the watcher runs as if all were well. During the pause after refused sign-ins the password is not needed and the way by Telegram works.
- **Evidence:** SW-S011, SW-S040, SW-S041, NS-S073; the lines named, read again; the order of the error classes, looked up in the text of Python's library (versions 3.12 and 3.13, the same at these places). Sufficient for the code. HISTORICAL: a comment of 25-Jul-2026 says that the variable was set on the machine (SYC L431-433).
- **Result and classification:** ISSUE; KNOWN DEFECT (provisional). FACT; HISTORICAL. KNOWN DEFECT test (A01 AUDIT section 1.6): (a) holds: the check of the value and the clauses around the call were written for this case; (b) holds: by the error classes none of the clauses catches a value error; (c) holds: both texts name the unset variable, and a value that a check exists to refuse belongs to the documented set-up (A01 C2 reads a missing token file in the same way); (d) holds: the end comes neither at the start nor as a mail error, by A01's rule the general entry "1=config error" does not stand for a case that other texts name, and the deployment text names a failure at first contact as the state to avoid. Given (provisional), for ChatGPT's review; the other reading is in section 17.2.
- **Severity or impact:** not minor: one missing line in the environment file takes away the whole way of the alert mails, and the first sign of it is an alert that is not sent. The daily canary signs in with the same settings and would name it in its Telegram report (A15).
- **Owner:** A14; A02 (the settings class).
- **Cross-reference:** SW-P01, NS-P11; WT-02, WT-08, TE-03; A02 F-14, A02 L-15, A17 UN-02 (all kept); IC-08.
- **Rama:** not needed.

##### WT-02 — An error that is neither a mail error nor a file error of the expected kind ends the whole watcher, and the file that causes it holds up all other alerts (ISSUE)
- **Area and flow:** one pass of the watcher; every error that the pass does not expect.
- **Issue category:** failure handling.
- **Intended behaviour and source:** a bad file is set aside and the others go on: "Watcher catches both and marks the sentinel .failed with a reason string" (IS-021; so also IS-040, IS-058); of the way by Telegram "one raising sentinel used to abort every remaining sentinel in the pass. Each is now attempted independently" (IS-155, IS-254). Against it, for an HTML report without a plain text: "rejected loudly so a render bug can't ship an unreadable email" (IS-149; so also IS-103, IS-266). IC-18. HISTORICAL.
- **Actual code path:** AW L192-204, L400, L423, L510-550, L560-570, L637-670, L711-719, L762-773, L812-835; CRT L98-128, L142-163.
- **Actual behaviour and effective value:** FACT: the table of section 7.1 gives each case, the way on which it ends the pass and what it holds up. All the places of that table at which a pass ends lie in the watcher's own steps, not in the mail library, and no clause above them catches the error. FACT: mails of other files that went out in the same pass can still be without their mark; they go out again at each new start. FACT: the only program part that writes alert files always writes an object with a context (CRT L98-107), and the two callers with HTML give a plain text, so none of the contents that block comes from the committed programs. What the committed set-up can bring is a file error of the disk.
- **Evidence:** SW-S015, SW-S022, SW-S040 to SW-S042; the lines named and every caller of the writing function, read again. Sufficient for the code; whether a case arose is not established (SW-U03).
- **Result and classification:** ISSUE, latent as to the contents of a file. FACT; HISTORICAL. KNOWN DEFECT considered: for the HTML file (d) fails, its sources want a loud end; for a content that is no object (c) fails, no source and no code names it, and no committed program writes it; for file errors of the disk (a) fails, no step for them was written at these places. Not given.
- **Severity or impact:** not minor: a single file, or a disk that refuses one renaming, takes the mail way away from every alert that follows.
- **Owner:** A14; A03 (the files).
- **Cross-reference:** SW-P01; WT-01, WT-08; A03 G-57 (the counters, kept), A03 E-02 (the `.tmp` file, kept); IC-18.
- **Rama:** not needed.

##### WT-03 — Any other mail or network error sets the waiting alerts aside for good after five passes, without the way by Telegram, and nothing looks at them again (ISSUE)
- **Area and flow:** mail errors other than a refused sign-in; the files `.failed`.
- **Issue category:** failure handling; flow and state (conflicting sources).
- **Intended behaviour and source:** two rules (IC-07). The older one: count the error, try again in the next pass, `.failed` after N tries (IS-019, IS-040, IS-047, IS-058); a person then reads the reason, "visible without any tooling — just ls and cat" (IS-023). The one of 15-Jul-2026: "a dead SMTP must never blind the operator", "Deliver anything email could not send this pass via the proven direct-Telegram channel" (IS-162); "delivery still reaches the operator (or a visible DEGRADED marker is published)" (IS-282; so also IS-281). A text of the same day names what is left over: "Accepted limitation (fast-follow, not blocking): non-auth persistent SMTP errors still use the existing retry ladder without the Telegram fallback" (IS-300). HISTORICAL.
- **Actual code path:** AW L602-614, L654-670, L677-696, L701-715; CRT L181-199.
- **Actual behaviour and effective value:** FACT: at the committed settings a file has five tries, one in each pass, 60 seconds apart. So an outage of about four minutes and the length of the passes is enough to end it as `.failed`. No marker is written for such an outage, and an older one is removed (A03 G-03). The log has an ERROR line "Abandoned" for single mails only; for a digest and for the limit of 30 seconds no line says that a file was given up. No program lists, counts, sends again or deletes `.failed` files (searched again over the whole repository). The programs that count waiting files count `.flag` only, so their number gets better when files are given up. INTERPRETATION: when the machine itself is without a network for longer than that, an alert of the notifier has lost its own Telegram message as well; afterwards neither way is tried again, and the file `.failed`, the failed-alerts line and the logs are all that is left.
- **Evidence:** SW-S026, SW-S027, SW-S035, SW-S063, SR-S030, SR-S031; the lines and the search repeated. Sufficient for the code. HISTORICAL: a text of 18-Jun-2026 counted no `.failed` file on its day (`docs/SYSTEM_MAP.md` L912-913). Whether one was ever made is not established (SW-U02).
- **Result and classification:** ISSUE: the sources conflict, and for these errors the code follows the older rule. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails, the counting works as its sources want it, and (d) fails. Not given.
- **Severity or impact:** not minor: an alert can end without having reached anyone, and nothing that somebody reads says so.
- **Owner:** A14; A15 and A20 (the counts of waiting files).
- **Cross-reference:** SW-P02, SR-P04; WT-04, WT-05, DV-05; A03 E-12 (how long such files are kept) and A03 G-03 (both kept); IC-07.
- **Rama:** not needed.

##### WT-04 — An error at the closing command of the mail session replaces the real result: a mail that was accepted counts as failed and goes out again, and a refused sign-in is no longer seen as one (ISSUE)
- **Area and flow:** the closing command of a mail session (`quit`), in the three places that send mails.
- **Issue category:** failure handling.
- **Intended behaviour and source:** a file becomes `.delivered` after "successful email send" (IS-019), and nothing goes out twice, "no double-send" (IS-060; test IS-340). A refused sign-in has a way of its own (IS-152). No source speaks of an error at the closing command. HISTORICAL.
- **Actual code path:** AW L289-306, L581-602; TN L834-851.
- **Actual behaviour and effective value:** FACT: in the watcher the closing command stands in a `finally` part. It runs after a success and after an error alike, and an error of its own takes the place of what was there. INTERPRETATION, by the text of Python's library: when the server has already closed the connection, this command raises an error of the class of mail errors. After an accepted mail the file then counts as failed, stays and is sent again, up to five times, and ends as `.failed` although its mail went out; in a digest this holds for all its files. After a refused sign-in the error that the watcher waits for is gone: the case counts as another mail error, with no way by Telegram, no marker and no pause, and ends as in WT-03. FACT: in the notifier's own mail route the closing command is the last one before the success; when it fails, an accepted mail gives the answer false and an ERROR line, and is not sent again.
- **Evidence:** SW-S029, NS-S050; the lines read again; the library's text (versions 3.12 and 3.13, the same at these places). Sufficient for the code. HISTORICAL: the refused sign-ins of July 2026 were seen as such (IS-251); INTERPRETATION: so the server of that time did not close the connection after a refusal. Whether the other case arose is not established (SW-U02, SW-U03).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. It rests on the weakness that the code itself shows. KNOWN DEFECT considered: (a) fails, no step for an error at the closing command was written. Not given.
- **Severity or impact:** not minor: a mail can go out twice, or the second way be missed. A repeated mail does no harm; a file `.failed` whose mail arrived says the opposite of what happened; a refused sign-in that is not seen as one costs the way by Telegram.
- **Owner:** A14.
- **Cross-reference:** SW-P06, NS-P10; WT-03, WT-05.
- **Rama:** not needed.

##### WT-05 — The limit of 30 seconds does not end the pass: the watcher goes on waiting until its last mail thread is finished, and a mail that gets through after the limit is sent again (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** single mails in worker threads; the stop of the service.
- **Issue category:** intended against actual; failure handling.
- **Intended behaviour and source:** "hard wall-time bound on a single SMTP batch"; "production value caps a watcher pass so a Gmail rate-limit window cannot stall the next pass" (IS-147); "but we stop waiting on it and the watcher pass proceeds" (IS-161; so also IS-160); the test's words, "the retry counter rather than hanging the watcher pass" (IS-341). The stop limit of the service rests on it: "let a worst-case in-flight SMTP batch drain on stop before systemd SIGKILLs" (IS-170; so also IS-302). HISTORICAL.
- **Actual code path:** AW L45-50, L615-696; AWU L27-30.
- **Actual behaviour and effective value:** FACT: after 30 seconds the watcher stops waiting for results and counts the open files as failed. All of this stands inside a `with` part for the thread pool. INTERPRETATION, by Python's documentation (SW-S028): at the end of that part Python waits until every thread is finished. A thread that hangs ends by the mail library's own limit, 30 seconds for each step of the session. So the pass lasts as long as its slowest mail, which can be minutes, and no other alert is looked at in that time. A mail that is taken after the limit has gone out, while its file counts as failed; it is sent again in the next pass. The digest and the way by Telegram have no limit for the whole pass. A stop of the service in such a time is cut off after 35 seconds, and the lock file stays. FACT: the test of the limit checks the counter and measures no time.
- **Evidence:** SW-S028, SW-S029, SW-S052; the lines and the test read again; the library's text (versions 3.12 and 3.13, the same at this place). Sufficient for the code. No text of the old project was found that tells of such a mail; whether one hung is not established (SW-U03).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT contested, on (c). (a), (b) and (d) hold: the limit is the step for the case, it cannot let the pass go on while a thread runs, and every source found wants the pass to go on. On one reading (c) holds as well: the code names the case, and a network can always stand still. On the other, that of A09, it is not established: nothing shows that the case arose, or how this mail server behaves when it holds a sender back. The label is not given.
- **Severity or impact:** not minor: waiting alerts come later by minutes; none is lost by this alone, but the hanging file loses one of its five tries (WT-03).
- **Owner:** A14.
- **Cross-reference:** SW-P06; WT-03, WT-04; A03 G-01 (the lock file after a kill, kept).
- **Rama:** KD-2 (section 14.2).

##### WT-06 — A digest gives the reader one line of each alert and marks every file as delivered, although the mail is called the lasting record (ISSUE)
- **Area and flow:** more than three waiting files in one pass.
- **Issue category:** consistency across components (conflicting sources); flow and state.
- **Intended behaviour and source:** two kinds of text (IC-17). The digest as it is: "Digest body: lists all alerts (newest first) with timestamps" (IS-249, 17-May-2026), an "alert list (title + first body line)", one line for each alert (IS-268, 18-Jun-2026). The mail as the record: "email is the authoritative record, so there is no archive" (IS-286, 23-Jun-2026; IS-289). HISTORICAL.
- **Actual code path:** AW L228-267, L552-594.
- **Actual behaviour and effective value:** FACT: of each alert the digest holds severity, title, time and the first line of the text, cut at 160 characters. Identifier, module, context and the rest of the text are missing, and no word says so. A report with an HTML text is treated in the same way: the evening report of the cron officer or a report of the pre-flight is then one line. All files become `.delivered`, and the declared job deletes them after seven days (A16); then this way holds the full text nowhere. FACT: for an alert of the notifier the full text was also given to Telegram, if Telegram took it; for a file that a program writes itself the mail can be the only message (SV-03). The limit of three is a setting (SYC L383).
- **Evidence:** SW-S023, SW-S025, SW-S026, SW-S062; the lines read again. Sufficient for the code. HISTORICAL: one digest, of 16 alerts, is reported for 18-Jun-2026 (`docs/SYSTEM_MAP.md` L912-914).
- **Result and classification:** ISSUE: the sources conflict, and the code follows the older pair. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails, two sources want this form. Not given.
- **Severity or impact:** not minor: the digest is used when many alerts come at once, and then the details stand in no mail.
- **Owner:** A14; A16 (the deletion).
- **Cross-reference:** SW-P07; SV-03, SV-34; A03 E-12 (kept); IC-17.
- **Rama:** not needed.

##### WT-07 — A message that the watcher sends by Telegram bears the time of the later sending, and nothing says that it is an older alert, perhaps one that was already received (ISSUE)
- **Area and flow:** the watcher's way by Telegram; what the message says.
- **Issue category:** weakness (examined: intended against actual).
- **Intended behaviour and source:** the alert file keeps the time of the alert, "ts (ISO IST)", and seven other fields (IS-016), and the mail is to show them (IS-042). For the way by Telegram the sources ask only that the alert arrives (IS-152, IS-162); none speaks of its time. HISTORICAL.
- **Actual code path:** AW L388-436; TN L858-914; CRT L98-107.
- **Actual behaviour and effective value:** FACT: the watcher hands over title, the first 3,500 characters of the text, severity and module; not the time, the identifier or the context. The notifier writes its own line "Time:" with the moment of the sending. So the message looks like any new alert. In the ordinary case the two times lie a minute or so apart. But a file that Telegram does not take stays and is tried in each pass without an end (SW-S033), so after a long outage alerts of hours or days ago go out as if they were of this minute. FACT: a CRITICAL of the notifier has its file also when Telegram had taken the message; on this way it then comes a second time, with a new time and no sign that it is the same alert.
- **Evidence:** SW-S032, SW-S033; the lines read again. Sufficient for the code; whether such messages went out is not established (SW-U02).
- **Result and classification:** ISSUE. FACT. It rests on the weakness that the code itself shows. KNOWN DEFECT considered: (a) fails, no step that would hand the time on was written. Not given.
- **Severity or impact:** not minor: for an alert about a position the time decides what a person does.
- **Owner:** A14.
- **Cross-reference:** SW-P08; SV-01, DV-02; TE-01 (identifiers).
- **Rama:** not needed.

##### WT-08 — After five quick failures the watcher stays down, and the daily canary, which the texts name as the one to say so, calls it stable (ISSUE)
- **Area and flow:** the state `failed` of the watcher's service and the programs that look at it.
- **Issue category:** consistency across components; intended against actual.
- **Intended behaviour and source:** ">5 failed starts in 300s trips the limiter and the unit enters failed (LOUD, surfaced by the monitoring canary) instead of looping silently" (IS-168; so also IS-255 and IS-302, "caught by the canary"). The canary's own text promises that the watcher "is a stable --loop daemon, NOT a systemd respawn loop" (IS-226), with two limits from the settings (IS-189). HISTORICAL.
- **Actual code path:** AWU L5-10, L32-33; `scripts/monitoring_canary.py` L113-122, L198-218, L227-254; `scripts/preflight/checks/services.py` L28-94; `scripts/system_manager.py` L480-486.
- **Actual behaviour and effective value:** FACT: the canary's test knows two signs: the state `auto-restart`, and a rise of the restart count by three or more at a rate above six an hour since its last run. The state `failed` is not looked at, and five restarts in a day lie far below the rate; the test then says "stable". Its count of waiting files speaks only above 20, and its sign-in test connects by itself, without the watcher. So up to 20 alerts can wait behind a dead watcher while the canary finds all in order. FACT, who does see it, by the declared times from Monday to Friday: pre-flight at 08:30 asks for the state, counts it as a failed check and tries to start the service; the system manager's report at 18:45 warns from the first waiting file; the dashboard shows the state. INTERPRETATION: between a failure and the next of these moments, over a weekend up to Monday morning, nothing says that the alert mails are down.
- **Evidence:** SW-S041, SW-S056, SW-S057, SR-S023, SR-S030; the lines and the declared times read again. Sufficient for the code; whether the state arose is not established (SW-U01).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails, in the canary no step for the state `failed` was written; the promise stands in the texts of the unit. Not given.
- **Severity or impact:** not minor: the mail is the second way of every CRITICAL alert, and it can be down for hours or days without a sign of its own.
- **Owner:** A15 (the canary); A14 (the unit and its text).
- **Cross-reference:** SW-P10; WT-01, WT-02; A03 G-05 (the heartbeat that is off, kept).
- **Rama:** not needed.

##### WT-09 — The way of the alert mails starts only when all eight settings files of the system are valid, although it uses one section of one of them (ISSUE, latent)
- **Area and flow:** the start of the watcher.
- **Issue category:** weakness (examined: intended against actual).
- **Intended behaviour and source:** the watcher is to be a way of its own: it "survives the trading process crashing because it's a separate process" (IS-003; so also IS-037, IS-145), and it "Must NOT import core.state_store (database may be locked when watcher runs)" (IS-046). A fault of the configuration ends it with code 1 (IS-045, IS-164). No source says on which settings it may depend. HISTORICAL.
- **Actual code path:** AW L791-804; CFL L2441-2516.
- **Actual behaviour and effective value:** FACT: at its start the watcher loads and checks all eight files. An error in any of them, a contradiction between two trading settings (CFL L2062-2080), or a missing holiday file of the current year ends it with code 1 and one line on the error output. It uses the section `alerts` of `system_config.yaml`. The trading program loads the same eight, so one fault keeps both from starting: the program, and the way by mail that would tell of it. A watcher that runs is not touched, because it reads its settings once. FACT: the strategy files are not among the eight, so the alert about an invalid strategy file (MAIN L288-357) does not suffer from this.
- **Evidence:** SW-S011, SW-S014; the lines read again. Sufficient for the code: the committed files are valid as far as A02 examined them.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL. It rests on the weakness that the code itself shows, not on a source that asks for less. KNOWN DEFECT considered: (a) fails, no step for this case was written. Not given.
- **Severity or impact:** none with valid files (latent). With one invalid file the first restart, for example after a restart of the machine, takes the mail way away together with the trading program.
- **Owner:** A14; A02 (the loader).
- **Cross-reference:** SW-P09; WT-08; A02 K-20 and A02 L-01 (the file of holidays that every load needs, the watcher's too), both kept.
- **Rama:** not needed.

##### WT-10 — The watcher replaces a left-over lock file without a word, although the decision asks for a line of CRITICAL (ISSUE, minor)
- **Area and flow:** the lock file at the start; the watcher's log.
- **Issue category:** intended against actual.
- **Intended behaviour and source:** the locked decision AW8: "INFO for normal operations, ERROR for SMTP failures, CRITICAL for lock issues" (IS-044); the build instruction: "CRITICAL for stale lock conflicts" (IS-059). For a second living watcher the decision AW3 wants "exit 0 silently" (IS-039). HISTORICAL.
- **Actual code path:** AW L109-132, L804-810.
- **Actual behaviour and effective value:** FACT: a lock file whose process no longer exists is deleted and written anew, and nothing is logged; the same with a lock file whose content is no number. The log is open by then. The program has no line of the step CRITICAL at all. A lock of a living process gives one line of INFO and the code 0.
- **Evidence:** SW-S012; the lines read again; a search for the word in the program. Sufficient.
- **Result and classification:** ISSUE (minor: no alert and no state is changed; what is lost is the trace that an earlier watcher was killed or that the machine stopped suddenly). FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, no such line was written. Not given.
- **Severity or impact:** minor, as said.
- **Owner:** A14.
- **Cross-reference:** SW-P04; WT-05; A03 G-01 (the lock itself, kept).
- **Rama:** not needed.

##### WT-14 — Whether the committed service was the installed one, which alert files it handled, and whether any of the cases above arose (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the watcher in operation.
- **Issue category:** not applicable (runtime evidence).
- **Intended behaviour and source:** one lasting watcher under the committed unit (IS-168, IS-169). HISTORICAL.
- **Actual code path:** AWU; AW; `deploy/install_vm_services.sh` L20, L31 (A17).
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: whether the unit was installed and running at the baseline and how often it restarted; how many alert files there were and how many became `.failed`; how long passes took. The baseline holds no log, no journal and no alert file. HISTORICAL: a text of 25-Jul-2026 reports the unit as active and enabled in this form since 16-Jul-2026, without a restart, and 82 files marked delivered, none waiting (`docs/audit/out_of_band_alert_path_verified_25jul2026.md` L43-49, L86). It proves nothing for the time after.
- **Evidence:** SW-U01, SW-U02, SW-U03; SW-S055, SR-S060.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. It stays so (Document 06, section 4.2).
- **Severity or impact:** the frequency of WT-01 to WT-08 cannot be stated.
- **Owner:** A14; A17 (the installation).
- **Cross-reference:** DV-10, TE-10; A17 UN-04 (the installer, kept).
- **Rama:** not needed; no recollection is asked for.
