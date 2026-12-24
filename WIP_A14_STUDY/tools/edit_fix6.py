"""Corrections of the separate self-check pass (24-Dec-2026), evidence files."""
import glob
EV="/home/user/a14/study/ev/"
f=lambda k: glob.glob(EV+"A14_"+k+"*.md")[0]
NS,SW,CM,CS,SR=f("SEND_PATH"),f("CRITICAL_FILES"),f("CRON_ALERTS"),f("ALERT_CALL"),f("STORED_TRACES")
E=[
# --- NS
(NS,"An ERROR alert then leaves the warning of NS-S008 and the audit line; a CRITICAL alert also its file.",
    "An ERROR alert then leaves the audit line, and the warning of NS-S008 when the variable is unset; a CRITICAL alert also its file."),
(NS,"and all targets tried. An error while writing is swallowed and gives false.",
    "and all targets tried. A file error while writing is swallowed and gives false."),
(NS,"with outcome, severity, source module and title (DEL L74-125). It returns true when the notifier reported success.",
    "with outcome, severity, source module and title (DEL L74-125). The record is an ERROR line when the notifier raised an error or reported no success, and an INFO line otherwise (L97, L109, L120). It returns true when the notifier reported success."),
(NS,"`send_alert_recorded` (DEL L74-83): notifier (or none), logger, severity, title, body, source module. `write_critical_sentinel`",
    "`send_alert_recorded` (DEL L74-83): notifier (or none), logger, severity, title, body, source module; further values are passed on to `send()` (AW L425 gives `write_sentinel`). `write_critical_sentinel`"),
# --- SW
(SW,"otherwise \"[account label] <severity> — <title>\"; body: the text, then severity, module, time, identifier and the context. Name of the machine",
    "otherwise \"[account label] <severity> — <title>\"; body: the text, then severity, module, time, identifier and the context. The label is that of the primary account in `config/accounts.csv` (not opened), read once at the start, or the word UNKNOWN when it cannot be read (AW L72-75; `core/account_registry.py` L277-299). Name of the machine"),
(SW,"(b) an error while saying goodbye to the mail server, after the message was accepted, counts as a mail error (L289-306);",
    "(b) an error while saying goodbye to the mail server, after the message was accepted, counts as a mail error, for a single mail (L289-306) and for the digest (L586-587, L602);"),
(SW,"| A file whose JSON is not an object, or whose `context` is null | attribute error (L192, L253, L400) | L641, L568, L400 |\n| Renaming a delivered file fails | file error, single way only (L642) | L641 |\n",
    "| A file whose JSON is not an object, or whose `context` is null | attribute error (L192, L253, L400, L562) | single: L641; digest: L562 (not an object), L568 (`context` null); way by Telegram: L400 |\n| Renaming a delivered file fails | file error, single way only | L642 |\n"),
(SW,"| The counters or the sign-in state are JSON but not an object (the program itself writes only objects) | attribute error (L148, L335) | L354, L592-L718 |\n",
    "| The counters or the sign-in state are JSON but not an object (the program itself writes only objects) | attribute or type error (L148, L335) | L354, L592-L718 |\n| The folder of the alert files cannot be listed, or a file is gone while the list is made | file error (CRT L142-147) | L510, L705, L718 |\n| The mail server has refused 1,025 sign-ins in a row (by the pauses of SW-S031 at least 21 days) | the calculation of the pause gets a number that is too large (L362; the arithmetic was repeated with own numbers, without the legacy code) | L521, at each start with a waiting file |\n"),
(SW,"The cause is still there, so after five starts within 300 seconds the service stays in the state `failed` (AWU L6-10, L32-33). From then on no waiting file is sent until someone starts the service.",
    "If the cause is still there, the service stays in the state `failed` after five starts within 300 seconds (AWU L6-10, L32-33). From then on no waiting file is sent until the service is started again, by a person or by the pre-flight check (SW-S056); with the cause still there it then ends in the same way."),
(SW,"The watcher's own log has one ERROR line \"Abandoned\" for the single way and none for the digest (L665-668, L609-614).",
    "The watcher's own log has an ERROR line \"Abandoned\" only for mail and network errors of the single way (L661-668). For the digest (L609-614) and for the limit of 30 seconds (L688-696) no line says that a file was given up."),
(SW,"- SW-P12: texts that no longer fit: timer, exit code 2, subject form, log name (AW L5-30, L494-495, L756-760; SW-S014, SW-S054).",
    "- SW-P12: texts that no longer fit: timer, exit code 2, subject form, log name (AW L5-30, L494-495, L756-760; SW-S014, SW-S054); CRT L10-22, which calls the file a pure writer that never reads or changes existing files, while L135-199 list, read and rename them."),
# --- CM, SR
(CM,"For `reconcile_positions` the code 2 means \"mismatches found\" and 1 an error (L428-434);",
    "For `reconcile_positions` the code 2 means that differences to the broker were found and 1 that an error occurred (L428-434);"),
(SR,"| the job alert calls a correct job FAILED when its code 2 means \"differences found\" (AD-2) |",
    "| the job alert calls a correct job FAILED when its code 2 means that it has found differences (AD-2) |"),
# --- CS rows
(CS,"| `core/effect_telemetry.py` L212 | A15 | `send_critical` | a part that should exist was not built; one line | once per start |",
    "| `core/effect_telemetry.py` L212 | A15 | `send_critical` | the parts built at the start differ from the expected list (missing, unexpected or unknown); one line | once per start |"),
(CS,"| change of the database version refused; versions, two flags | folder of the database file; the program then ends |",
    "| change of the database version refused; versions, two flags | folder of the database file; the error then goes up to the program (L355) |"),
(CS,"| too much sold by the system, covered; text | once per symbol and process |",
    "| too much sold by the system, covered; text | once per symbol and day (the list is emptied daily, L1788-1794) |"),
(CS,"| copy pass denied, given, withdrawn, used; reason, sign-in name | reads the result (CS-S080) |",
    "| copy pass denied, given or withdrawn, a copy blocked; reason, sign-in name, arguments of the command | reads the result (CS-S080) |"),
(CS,"| keys approved; counts | errors swallowed; reports \"sent\" without reading the result |",
    "| keys approved; number and fingerprints | an error becomes a line of its output; reports \"sent\" without reading the result |"),
(CS,"| OFF L764 | A16 | `send`; severity of its caller | text of one kind of report | |",
    "| OFF L764 | A16 | `send`; WARNING | the machine's schedule differs from the registry; the differences | only with the option `--check-change` (L888-898), which no declared job, unit or script gives |"),
(CS,"once per kind and day, marked before the send (L97-98) |",
    "once per kind and day, marked before the send (L97-98); the marks are removed as soon as the service runs (L103, L140-141) |"),
(CS,"| `ops/control_tower/reporter.py` L55 | A15 | `send`; CRITICAL or WARNING | open findings; groups, reasons | errors go up to the runner, which ends with 1 |",
    "| `ops/control_tower/reporter.py` L55 | A15 | `send`; CRITICAL or WARNING | open findings: a CRITICAL at every daily run, a HIGH only when it is new or came back (L25-37); groups, reasons | 17:05; a finding that the operator has marked is left out (CS-S065); errors go up to the runner, which ends with 1 |"),
(CS,"one kind once per order (L310), one once a day (L428), others in each cycle",
    "one kind once per order (L310), one once a day and only in paper mode (L393-407, L428), others in each cycle"),
(CS,"ORR L2161 for a trade still pending; `disk_monitor.py` and `gemini_watchman.py` each run.",
    "ORR L2161 for a trade still pending; `disk_monitor.py` and `gemini_watchman.py` each run; `ops/control_tower/reporter.py` at each daily run while a CRITICAL finding is open and not marked (CS-S065)."),
(CS,"\n## 6. Direct use of the alert file\n","""- CS-S065 FACT, a mark set by a person: only one producer was found that has one (word search \"acknowledg\", \"acked\" and reading). With a command of the control tower (A15) the operator marks a finding (`ops/control_tower/cli.py` L1-8, L48-57), and `ops/control_tower/reporter.py` L25-37 then leaves this finding out of its messages. The mark belongs to the finding, not to a message, and nothing asks whether a message was read.

## 6. Direct use of the alert file
"""),
(CS,"- CS-P05: several messages for one event, and messages without a limit (CS-S060 to CS-S062).",
    "- CS-P05: several messages for one event, and messages without a limit (CS-S060 to CS-S062); the only mark with which a person can stop a repetition (CS-S065)."),
]
if __name__=="__main__":
    bad=[(p[-60:],a[:80],open(p,encoding="utf-8").read().count(a)) for p,a,b in E if open(p,encoding="utf-8").read().count(a)!=1]
    if bad: raise SystemExit("\n".join(map(str,bad)))
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E))
