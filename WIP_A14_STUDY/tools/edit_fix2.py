# Corrections of 24-Dec-2026, 22:35 IST, found while preparing the ledger of inherited items.
import sys
EV="/home/user/a14/study/ev/"
def edit(name, pairs):
    p=EV+name; t=open(p,encoding="utf-8").read()
    for a,b in pairs:
        n=t.count(a); assert n==1,(name,n,a[:90])
        t=t.replace(a,b)
    open(p,"w",encoding="utf-8").write(t); print("ok",name,len(pairs))

edit("A14_CRITICAL_FILES_WATCHER_AND_SERVICE_2026-12-24.md",[
("- SW-S036 FACT, three readers of the marker: the briefing of the cron officer (OFF L154-170), the monitoring canary (`scripts/monitoring_canary.py` L113-122) and the deployment test as a warning (`scripts/deploy_assert.py` L70-75).",
 "- SW-S036 FACT, two programs read the marker: the monitoring canary, which then counts its path as failed (`scripts/monitoring_canary.py` L113-122), and the deployment test, as a warning that never stops (`scripts/deploy_assert.py` L70-75). The comments at AW L409-411 and L441-442 name the cron officer as a reader. Its function for this line (OFF L154-170) is called only from `build_eod_summary` (OFF L208-266, call at L262), which only tests call (A16, CW-01); the report that the officer really sends does not read the marker (OFF L682-745)."),
("| Renaming a delivered file fails | file error, single way only (L642) | L641 |\n",
 "| Renaming a delivered file fails | file error, single way only (L642) | L641 |\n| The marker cannot be removed, or the file of the counters cannot be written | file error (L153-158, L454-455) | L715, L719 |\n| The counters or the sign-in state are JSON but not an object (the program itself writes only objects) | attribute error (L148, L335) | L354, L592-L718 |\n"),
("Mails of other files that went out in the same pass can still be unmarked when the error leaves the loop over the results (L637-641); they are then sent again at each new start.",
 "Mails of other files that went out in the same pass can still be unmarked when the error leaves the loop over the results (L637-641); they are then sent again at each new start. The error at L715 or L719 comes after the sending: the sent files are marked by then, a start with no waiting file goes on normally (L510-513), and the limit of five tries does not work while the counters cannot be written."),
("- SW-S027 FACT: one try per pass",
 "- SW-S027 FACT: the two kinds of error in the table are classes of the watcher itself (L171-176), outside the project's list of error classes (A01, M-19). One try per pass"),
("| Account, folder, environment | one ordinary account of the machine, the project folder, the environment file of the project | L14-18 |",
 "| Account, folder, environment | one ordinary account of the machine, the project folder, the environment file of the project, named without the sign that would make it optional | L14-18 |"),
("The watcher ends with 0 when another process holds its lock (SW-S012) and after a stop signal; it is then not started again.",
 "The watcher ends with 0 when another process holds its lock (SW-S012) and after a stop signal; it is then not started again. A start without the environment file does not reach the program, so the alert e-mails are down as well; what follows from it for this and the other units stands in A17's record UN-02."),
])
edit("A14_STORED_TRACES_READERS_HISTORY_AND_LEGACY_TEXTS_2026-12-24.md",[
("| marker `alert_watcher_degraded.json` | AW | mail way refused since the latest pass | removed by AW | three programs (SW-S036) |",
 "| marker `alert_watcher_degraded.json` | AW | mail way refused in the latest pass | removed by AW | two programs (SW-S036) |"),
("| briefing of the cron officer (A16), OFF L154-170 | the marker | present | line in the report |",
 "| evening report of the cron officer (A16), OFF L588-617, L656-663 | whether the Telegram service knows the bot's token; a test file that the officer writes into the alert folder and removes | either fails | the line \"alert path: DEAD\", and the report becomes CRITICAL |"),
("- SR-S031 FACT: none of these programs looks at `.failed` files, at the failed-alerts log or at the records `alert_send`.",
 "- SR-S031 FACT: none of these programs looks at `.failed` files, at the failed-alerts log or at the records `alert_send`. The officer's check \"alert path\" tries neither the mail sign-in nor the target of the messages and does not look at the marker, at waiting files or at the watcher's service, so it can say `ALIVE` while the mail way is down. The officer's function that does read the marker is used by tests only (SW-S036)."),
("the canary proves the bot's token, not that the target can be reached (`scripts/monitoring_canary.py` L95-110).",
 "the canary and the cron officer prove the bot's token, not that the target can be reached (`scripts/monitoring_canary.py` L95-110; OFF L595-607)."),
])
edit("A14_CRON_ALERTS_AND_MIS_SQUARE_OFF_NOTICES_2026-12-24.md",[
("For `reconcile_positions` the code 2 means",
 "Python's own way to end a program is an exception too, so `--help` or a mistyped option that is read inside the timer's block also ends as FAILED with the job's alert (A16, JR-16). For `reconcile_positions` the code 2 means"),
("No production code reads them, or asks whether MSN's thread is alive (L283-286); they end with the process.",
 "No production code reads them, or asks whether MSN's thread is alive (L283-286); they end with the process. MSN has no function to stop its thread; its threads are daemon threads, so they do not hold the end of the program (L250-253, L274-275, L396-397; A01, C19)."),
])
edit("A14_SEND_PATH_AND_SETTINGS_2026-12-24.md",[
("it has no queue, no thread and no schedule of its own.",
 "it has no queue, no thread and no schedule of its own, and no memory of earlier messages: an equal message is sent again each time."),
])
