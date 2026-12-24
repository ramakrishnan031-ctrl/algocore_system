"""Corrections of the separate self-check pass (24-Dec-2026): three more rows of CS and the STUDY."""
import glob,os
EV="/home/user/a14/study/ev/"; ST=os.path.join("/home/user/a14/study","root","A14_STUDY_2026-12-24.md")
CS=glob.glob(EV+"A14_ALERT_CALL*.md")[0]
E=[
(CS,"| `reconstruct_excursions.py` L402, L505 | A15 | file | reconstruction failed, or ended by an error; counts, error |",
    "| `reconstruct_excursions.py` L402, L505 | A15 | file | reconstruction failed, a trade vanished, or more than five windows shorter than a minute (L81, L389-401); ended by an error; counts, error |"),
(CS,"the Telegram message of `monitoring_canary.py` is a WARNING (L297), that of `strategy_registry_officer.py` a WARNING or INFO (L201).",
    "the Telegram message of `monitoring_canary.py` is a WARNING (L297), that of `strategy_registry_officer.py` a WARNING or INFO (L201). `gemini_log_review.py` gives its file CRITICAL (L276) and its Telegram message `WARN` (L285) on purpose (L261-266)."),
(CS,"`reconstruct_excursions.py` L402 and L505. At the other ten",
    "`reconstruct_excursions.py` L402 and L505 (whose text at L387 names Telegram as well). At the other ten"),
# ---- STUDY
(ST,"- 87 files of other topics are cited by line","- 89 files of other topics are cited by line"),
# 2
(ST,"which looks once a minute for files that the first program has written (NS-S001; SW-S001, SW-S014, SW-S020).",
    "which looks once a minute for files that the first program has written (NS-S001; SW-S001, SW-S014, SW-S020). Besides, the trading program's notifier has a small e-mail route of its own, for CRITICAL alerts that Telegram did not take and for the notices of the MIS square-off (NS-S050, NS-S054)."),
(ST,"- FACT: the word of severity decides everything. CRITICAL gets both ways. ERROR gets Telegram, and a line in a file when Telegram fails. Every other word gets Telegram only; when that fails, the text is gone (NS-S010, NS-S011, NS-S036).",
    "- FACT: the word of severity decides the way. CRITICAL gets both ways. ERROR gets Telegram, and a line in a file when Telegram fails. Every other word gets Telegram only; when that fails, A14's code keeps no text of it (NS-S010, NS-S011, NS-S036)."),
(ST,"up to 8 seconds, and longer in some cases (NS-S023, NS-S024, NS-S028). At eleven rows of the CS file the message stands before the action it goes with, the cancellation or closing of orders among them (CS-S050).",
    "up to 8 seconds, and longer in some cases (NS-S023, NS-S024, NS-S028). Only the MIS notices have threads of their own, and the pass waits for them up to 5 seconds each (CM-S030, CM-S031). At 13 places of the trading program the message stands before the action it goes with, the cancellation or closing of orders among them (CS-S050)."),
(ST,"Four of them do not fit the function they call, so the message of three of them cannot go out in that form, and five more places have no notifier (CS-S040 to CS-S042).",
    "Four of them do not fit the function they call and fail every time: two of these events leave no message (an order that ended partly filled, a signal that is too old), the other two go out by another call. Five more places have no notifier (CS-S040 to CS-S042)."),
(ST,"- FACT: \"success\" is a weak word in this code. A notifier that is switched off answers success without sending; the notices of the MIS square-off are written down as accepted when nothing was sent;",
    "- FACT: \"success\" does not always mean that something was sent. A notifier that is switched off answers success without sending; the notices of the MIS square-off are written down as accepted also when nothing was sent;"),
(ST,"- FACT, by reading: five kinds of error end the watcher; after five starts within 300 seconds its service stays down, and one bad file is enough. A mail or network error of about four minutes gives a file up for good, and nobody looks at such files (SW-S027, SW-S040, SW-S041, SW-S063).",
    "- FACT, by reading: every error that leaves a pass ends the watcher; after five starts within 300 seconds its service stays down, and one bad file is enough (SW-S015, SW-S040, SW-S041). A mail or network error of about four minutes gives a file up for good, and no program looks at such files (SW-S027, SW-S063)."),
(ST,"- FACT: nothing joins an alert to its trade, order or signal, or the traces of one alert to each other. The database table that was made for alerts has no writer (SR-S002, SR-S010, SR-S011).",
    "- FACT: no identifier joins an alert to its trade, order or signal, unless the producer writes one into the text; of the traces of one alert only the alert file and the watcher's log share a name. The database table that was made for alerts has no writer (SR-S002, SR-S010, SR-S011)."),
(ST,"- FACT: no code asks whether a person has seen an alert (NS-S019).",
    "- FACT: no code of A14 asks whether a person has seen an alert (NS-S019). One producer, the control tower (A15), has a mark with which the operator stops the repetition of a finding (CS-S065)."),
# 3
(ST,"| the trading program, 31 places in other files, two in A14's own |","| the trading program; 31 places in other Python files and one shell file; two in A14's own |"),
(ST,"| carries critical states of the MIS square-off, and tests itself twice a day | the trading program |",
    "| carries critical states of the MIS square-off; sends a self-test at each start and one before the pass | the trading program |"),
# 4.1
(ST,"| 7 Second way | CRITICAL only, when no target was reached, in the trading program only: an e-mail by the notifier itself | NS-S050 to NS-S052 |",
    "| 7 Second way | CRITICAL only, when every target that was tried failed, in the trading program only: an e-mail by the notifier itself | NS-S050 to NS-S052 |"),
(ST,"| 10 End | the file is renamed `.delivered`, or `.failed` after five passes with an error | SW-S006, SW-S026 |",
    "| 10 End | the file is renamed `.delivered`, or `.failed`: after five passes with an error, or at once when it cannot be read | SW-S006, SW-S022, SW-S026 |"),
(ST,"\"Delivered\" means that the Telegram service answered 200, or that the mail server took the message (SW-S006; NS-S021).",
    "\"Delivered\" means that the Telegram service answered 200, that the mail server took the message, or that a switched-off notifier took the file (NS-S021; SW-S006, SW-S037)."),
# 4.2
(ST,"| first way of the jobs, the tools and the watcher; it names its target in the form that the code calls \"legacy\" | NS-S003, NS-S005 |",
    "| first way of the jobs and the tools, second way of the watcher; it names its target in the form that the code calls \"legacy\" | NS-S003, NS-S005 |"),
# 5.1
(ST,"| ERROR | message | a line in the failed-alerts log; nobody is told |","| ERROR | message | a line in the failed-alerts log; no other way is used |"),
(ST,"A CRITICAL log line is not an alert; 237 calls outside A14's files write one (SR-S006; CS-S063).",
    "A CRITICAL log line is not an alert; 237 calls outside A14's files write one (NS-S010; FI-S003; SR-S006; CS-S063)."),
# 5.2
(ST,"| object: success, targets reached and not reached, path of the file |","| object: success, tier, targets reached and not reached, path of the alert file, whether a failed-alerts line was written |"),
(ST,"| `send_alert_recorded` | notifier or none, logger, severity, title, text, source module | – | true or false; raises nothing |",
    "| `send_alert_recorded` | notifier or none, logger, severity, title, text, source module | the other values of `send()` | true or false; raises nothing |"),
(ST,"| context, folder, subject, plain and HTML text | the path; file errors go to the caller |","| context, folder, subject, content type, plain and HTML text | the path; file errors go to the caller |"),
# 5.3
(ST,"The e-mail has a subject, the text, and a line with severity, module, time and identifier (SW-S024).",
    "The e-mail has a subject, the text, severity, module, time and identifier, and the context (SW-S024)."),
(ST,"- FACT, priority: none beyond the tier. Messages go out in the order of their calls; one limiter of 20 requests a minute serves all tiers, so a CRITICAL waits behind earlier INFO messages (NS-S001, NS-S025).",
    "- FACT, priority: none beyond the tier. There is no queue: each thread sends its own message at once. One limiter of 20 requests a minute serves all tiers; when it is full, a CRITICAL waits like an INFO message (NS-S001, NS-S025)."),
(ST,"It shows one line for each file, so the content of a report does not reach its reader that way (SW-S023, SW-S025).",
    "It shows the title and the first line of the text of each file, so the content of a report does not reach its reader that way (SW-S023, SW-S025)."),
(ST,"- FACT, escalation: none. No code asks for a person's answer or repeats an alert that nobody has answered (NS-S019).",
    "- FACT, escalation: none. No code of A14 asks for a person's answer or repeats an alert because nobody has answered (NS-S019). The control tower's mark belongs to a finding, not to a message (CS-S065)."),
# 6.1
(ST,"| the program's start (token), pre-flight (token and target), the canary and the evening report (token) |",
    "| the program's start (token), pre-flight (token and target), the canary and the evening report of the cron officer (token) |"),
# 7.1
(ST,"| one request to Telegram | 5 s for the connection and again for each wait for data | NS-S024 |",
    "| one request to Telegram | at most 5 s for the connection, and again for each wait for data | NS-S024 |"),
(ST,"| one whole send, all targets | 8 s, not counting the writing of the alert file, the failed-alerts line and the e-mail route | NS-S023, NS-S024 |",
    "| one whole send, all targets | 8 s, not counting the writing of the alert file, the failed-alerts line and the e-mail route; a last request can go beyond it | NS-S023, NS-S024 |"),
# 7.2
(ST,"| Time limit, refused connection, unknown address, 429 or 5xx to the end | gives the message up | by tier (section 5.1); the reason is written nowhere |",
    "| Time limit, refused connection, unknown address, 429 or 5xx to the end | gives the message up | by tier (section 5.1); the reason is written nowhere, except a warning for the end of the 8 seconds and for a full limiter |"),
(ST,"| Errors that leave a pass of the watcher | the program ends and is started again, at most five times in 300 s | from then on no alert e-mails |",
    "| Errors that leave a pass of the watcher | the program ends; its service allows five starts in 300 s | while the cause stays, no alert e-mails; the files wait |"),
# 7.3
(ST,"the job alert comes after the job's work and its heartbeat, and its errors change nothing (CM-S001). The scheduler itself does not wait for A14's code.",
    "the job alert comes after the job's work and its heartbeat, and its errors change nothing (CM-S001)."),
# 8
(ST,"files with the ending `.flag` in one folder, and nothing else. It reads no log, no database and no process (SW-S006, SW-S020; SR-S006).",
    "files with the ending `.flag` in one folder, and nothing else. It reads no log and no database (SW-S006, SW-S020; SR-S006)."),
(ST,"- FACT, the service: it starts the watcher with the machine, runs it in a loop of one pass a minute, starts it again after an error (10 seconds; at most five starts in 300 seconds), and gives it 35 seconds to stop.",
    "- FACT, the service, as its unit file declares it: when enabled, it starts the watcher with the machine; it runs it in a loop of one pass a minute, starts it again after an error (10 seconds; at most five starts in 300 seconds), and gives it 35 seconds to stop."),
(ST,"- FACT, boundary with A17: the installer copies and enables the unit and does not start it (SW-S055).",
    "- FACT, boundary with A17: the installer is written to copy and enable the unit and not to start it (SW-S055)."),
# 9.1
(ST,"A failed job gives CRITICAL when the registry calls it critical or cannot be read, otherwise ERROR;",
    "A failed job gives CRITICAL when the registry calls it critical or gives no answer, otherwise ERROR;"),
(ST,"also a wrong option, and for one job the code that means \"differences found\" (CM-S005).",
    "also a wrong option, and for one job the code that means that it has found differences (CM-S005)."),
(ST,"- FACT: no alert comes for a job that never started,","- FACT: by this way no alert comes for a job that never started,"),
# 9.2
(ST,"- FACT: two self-tests a day announce that the way works. A missing one means nothing by the module's own text; no program looks at their result (CM-S020, CM-S023, CM-S036).",
    "- FACT: a self-test at each start and one before the pass announce that the way works. A missing one means nothing by the module's own text; no program looks at their result (CM-S020, CM-S023, CM-S036)."),
# 9.3
(ST,"The events and decisions belong to the owners named; A14's part is the same for all: file, Telegram, watcher (section 4.1).",
    "The table follows the owner of the place, as the tables of the CS file do; in brackets stands the topic of the event when it is another one. The events and decisions belong to these topics; A14's part is the same for all: file, Telegram, watcher (section 4.1)."),
(ST,"| A01 | start ended by invalid strategy files; evening exit held back by an identity conflict or an unprotected delivery position; evidence recorder not built; webhook not reachable after the start (file only) |",
    "| A01 | start ended by invalid strategy files (A07); evening exit held back by an identity conflict or an unprotected delivery position (A12); evidence recorder not built (A15); webhook not reachable after the start, file only (A06) |"),
(ST,"| A04 | broker session no longer valid; token not renewed; an order whose cancellation failed; the broker refuses the machine's address |\n| A09 | daily loss limit; capital differs from the broker's |\n| A10 | a stop that is wrong after a fill; an emergency exit after a failed stop |\n| A11 | protective orders of delivery positions; a target that could not be placed |\n",
    "| A04 | broker session no longer valid; token not renewed |\n| A10 | a stop that is wrong after a fill; an emergency exit after a failed stop (A11) |\n| A11 | protective orders of delivery positions; the loop that places missing targets fails again and again |\n"),
(ST,"| A12 | outside close, stop missing at the broker, emergency exit refused, too much sold, double entry, missed square-off, evening difference to the broker; the MIS states above |",
    "| A12 | outside close; stop missing at the broker; emergency exit refused; too much sold; a cover position that cannot be closed; double entry; double exit order; capital differs from the broker's (A09); recovery at the start failed; missed square-off; evening difference to the broker; the MIS states above |"),
(ST,"| A13 | soft kill for other than two scheduled reasons; hard kill: position not closed, unknown product, cover order; failure reported by a part; three failed broker calls |",
    "| A13 | soft kill for other than two scheduled reasons; hard kill: position not closed, unknown product, cover order; failure reported by a part; three failed broker calls; daily loss limit (A09); an order whose cancellation failed, the broker refuses the machine's address (A04) |"),
(ST,"| A15, A16, A17, A18, A20 | trading service not running, disk space, evidence failure, open findings, reconstruction, evening and briefing reports, schedule drift, watching jobs, security findings, shadow recorder, pre-flight and health check |",
    "| A15 | parts built at the start differ from the expected list; evidence failure; trading service not running; watching paths down (file); disk space; open findings; reconstruction and log review failed (files); evening report |\n| A16 | schedule drift; a watching job without a sign (file); briefing and evening report; end of a critical job |\n| A17, A18, A20 | security findings; the shadow recorder ended by an error (file); pre-flight and the older health check |"),
(ST,"Statements: CS 2.1 to CS 2.5; CS-S070.\n","Statements: CS 2.1 to CS 2.5; CM-S003, CM-S024. The files of ten direct writers give no word, so their e-mails say CRITICAL; this is also so for the list of new strategies (A07), which the Telegram message calls WARNING or INFO (CS-S070).\n"),
# 10
(ST,"- FACT: four programs read the result of a send; the others do not. For two of the four, the canary and the liveness probe, a switched-off notifier looks like success (CS-S080).",
    "- FACT: four programs read the result of a send; the others do not. For three of the four a switched-off notifier looks like success, and nothing goes out; two of these, the canary and the liveness probe, watch the system (CS-S080)."),
# 11
(ST,"- FACT, identifiers: the alert file has one of its own, which the e-mail shows. No other trace has it. No trace names a trade,",
    "- FACT, identifiers: the alert file has one of its own, which the single e-mail shows. Of the other traces only the watcher's log has it, in the name of the file. No trace names a trade,"),
(ST,"with the switch off the notifier writes \"suppressed\", the caller's record \"delivered\" (NS-S063).",
    "with the switch off the notifier writes `suppressed_disabled`, the caller's record `delivered` (NS-S063)."),
(ST,"the canary, pre-flight and the evening report count waiting files.","the canary, pre-flight and the evening report of the system manager count waiting files."),
(ST,"are the only lasting record. Basis: the declared removal jobs (SR-S005).","are the only lasting record. Basis: the declared removal jobs (SR-S005), if they ran (SR-U02)."),
(ST,"- FACT, metrics: A14 has none. It counts nothing and gives no numbers to another program (SR-S001; NS-S001).",
    "- FACT, metrics: A14 gives no counts of alerts to another program. The watcher keeps a counter of tries for each file, and its marker holds two numbers, which the two programs that look at the marker do not read (SW-S034, SW-S036, SW-S062)."),
]
if __name__=="__main__":
    bad=[(p[-60:],a[:90],open(p,encoding="utf-8").read().count(a)) for p,a,b in E if open(p,encoding="utf-8").read().count(a)!=1]
    if bad: raise SystemExit("\n".join(map(str,bad)))
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E),"study",sum(p==ST for p,a,b in E))
