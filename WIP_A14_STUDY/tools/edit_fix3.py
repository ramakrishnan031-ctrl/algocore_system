"""Third set of corrections of the A14 evidence files and of the ledger's texts (24-Dec-2026). Each old text must occur exactly once."""
import glob
EV="/home/user/a14/study/ev/"; T="/home/user/a14/study/tools/"
f=lambda k: glob.glob(EV+"A14_"+k+"*.md")[0]
NS,SW,CM,CS,SR=(f(k) for k in ("SEND_PATH","CRITICAL_FILES","CRON_ALERTS","ALERT_CALL","STORED"))
E=[
(NS,"In the other programs nothing remains (NS-S033).","In the other programs A14's code leaves nothing (NS-S033); a line that the caller writes itself can remain."),
(NS,"which raises a value error when the variable is empty (CFL L935-949); the three variables of section 6.","which raises a value error when the variable is empty (CFL L935-949). Its text promises this \"at alert_watcher boot rather than at first send\" (L936-938); the only calls in the watcher stand at the sending (AW L295, L582). The three variables of section 6 are read at the moment of that route."),
(SW,"- SW-P01: errors that end the watcher, five starts, then silence (SW-S040, SW-S041); the comment at L290-294.","- SW-P01: errors that end the watcher, five starts, then silence (SW-S040, SW-S041); the comment at L290-294, and the text at CFL L936-938 that promises the error at the start (NS-S073)."),
(CS,"So the e-mail calls these ten CRITICAL. That differs","So the e-mail calls these ten CRITICAL: in the subject and in the line under the text, or, where the caller gives a subject of its own (MAIN L351, `strategy_registry_officer.py` L213), in that line. That differs"),
(CS,"`refresh_instruments.py` L275-280, `compute_strategy_metrics.py` L8-9 and L219.","`refresh_instruments.py` L275-280 (with A05 IR-02), `compute_strategy_metrics.py` L8-9 and L219 (with A07 SL-10)."),
(SR,"The value is therefore always empty and the page shows \"UNKNOWN\" for the alert state.","The value is therefore always empty and the page shows \"UNKNOWN\" for the alert state (A02, K-17)."),
(SR,"- SR-P02: the alert state on the Controls page read from a key that does not exist (SR-S021).","- SR-P02: the alert state on the Controls page read from a key that does not exist (SR-S021; with A02 K-17)."),
(T+"pi_side.txt","Re-read. The switch is tested in `send()` only. Three ways do not pass it: this message, every direct alert file, and the e-mail half of MSN; the texts of TN and CRA say \"no exceptions\".","Re-read. The switch is tested in `send()` only. Three kinds of way do not pass it: this message, every direct alert file, and the e-mail half of MSN. TN says that it silences all alerts \"with no exceptions\", CRA \"fully silent\"."),
(T+"pi_side.txt","The names are looked up when used: an empty token name ends the start, an empty target name gives a warning at each send, an empty password name an error of the watcher.|NS-S008, NS-S051, NS-S073; SW-S040","An empty name of the token's variable ends the start; that of a target gives a warning at each send; an empty name for the watcher's mail password is refused by the model; for the three names of the notifier's own e-mail route nothing is tested.|NS-S008, NS-S051, NS-S071, NS-S073"),
(T+"pi_side.txt","A WARNING of `backup_retention.py`: when Telegram fails, nothing of it remains.","A WARNING of `backup_retention.py`: when Telegram fails, A14's code leaves nothing of it; the script's own printed report stays."),
(T+"pi_side.txt","A WARNING by `send_alert` with a fixed title; when it fails nothing remains but the watcher's own log.","A WARNING by `send_alert` with a fixed title; when it fails the lines of the token watcher's own log remain."),
(T+"pi_side.txt","Re-read: a WARNING by `send_alert` with a fixed title; when it fails a WARNING line of the script may remain, no text.","Re-read: a WARNING by `send_alert` with a fixed title; the script has written the reason into its own WARNING line before (L285)."),
(T+"pi_side.txt","The notice cannot refuse a signal, but the worker waits for it, up to 8 seconds, before the order.","The notice cannot refuse a signal, but the worker waits for it before the order, with the limit of 8 seconds."),
(T+"pi_side.txt","When Telegram fails nothing of the message remains. The alert file is written at every notice and has no word of severity, so its e-mail says CRITICAL.","When Telegram fails A14's code leaves nothing of that message. The same text stands in an alert file that is written at every notice; it has no word of severity, so the line under the text of its e-mail says CRITICAL."),
(T+"pi_side.txt","and no program evaluates that line; this answers the open point of A09's AUDIT, L3558.","and no program evaluates that line; this answers A14's half of the open point in A09's AUDIT, L3558."),
(T+"pi_side.txt","A WARNING that fails leaves nothing in these programs, not even the audit line.","A14's code leaves nothing of a WARNING that fails in these programs, not even the audit line."),
(T+"pi_side.txt","A failed WARNING or INFO leaves nothing in this program.","A14's code leaves nothing of a failed WARNING or INFO in this program."),
(T+"pi_owner.txt","MSN builds its times from four of these keys and two limits.","MSN builds its times from six of these keys."),
(T+"pi_tpl.md","no second own request to Telegram exists (CS-S002). Three kinds of way do not pass the switch (NS-S013). The meant scope: AUDIT","no other place sends a message to Telegram by a request of its own (CS-S002); the canary and the officer only ask whether the token is known (SR-S030). Three kinds of way do not pass the switch (NS-S013). The meant scope: AUDIT"),
(T+"pi_tpl.md","| nothing; no report evaluates that line (NS-S036; SR-S001) |","| by A14's code nothing; no program evaluates that line (NS-S036; SR-S001) |"),
]
if __name__=="__main__":
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E))
