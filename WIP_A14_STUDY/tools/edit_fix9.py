"""Corrections of the last full reading (24-Dec-2026): the readers of the log records, order at parts not at work, MSN's marks."""
import glob,os
EV="/home/user/a14/study/ev/"; ST=os.path.join("/home/user/a14/study","root","A14_STUDY_2026-12-24.md")
f=lambda k: glob.glob(EV+"A14_"+k+"*.md")[0]
SR,CS=f("STORED_TRACES"),f("ALERT_CALL")
E=[
(SR,"| general log viewer of the dashboard; no program evaluates it |","| the dashboard's log pages; two programs that hand log lines to a language model (SR-S034) |"),
(SR,"| MSN L361-368 | words of the two ways of a notice | the same; the copies in MSN's memory end with the process | the same |",
    "| MSN L361-368 | number, occasion and time; state and duration of each way | the same; the copies in MSN's memory end with the process | the dashboard's log pages; the second record also by the two programs of SR-S034 |"),
(SR,"The code and the sheet say so themselves (`reports/daily_trade_review.py` L2695-2706, L2770-2775).\n",
    "The code and the sheet say so themselves (`reports/daily_trade_review.py` L2695-2706, L2770-2775).\n- SR-S034 FACT, two programs of A15 read A14's records as text: `scripts/gemini_log_review.py` (L91, L116-153; declared 16:20) and `scripts/gemini_watchman.py` (L48, L124-158, L301-334; in market hours, every five minutes or at 20 lines). From `logs/system_<date>.log` they take each line with the word WARNING, ERROR or CRITICAL and hand it to a language model. The record `alert_send` is an INFO line, but it carries the word of severity as a field (TN L430-442; LOG L186-219), so the record of every WARNING, ERROR or CRITICAL alert is among these lines, also when the alert was delivered. INTERPRETATION: one alert can in this way lead to another, because the watchman sends an ERROR alert when the model's answer holds a word such as \"CRITICAL\" (L236-257); basis: the places named. Whether it happened is UNKNOWN (CS-U01).\n"),
(CS,"| words of alarm in a model's text; shortened text | each batch; DEBUG log line after an error |",
    "| words of alarm in a model's text; shortened text | each batch; what the model gets can hold the records of other alerts (SR-S034); DEBUG log line after an error |"),
(CS,"- CS-S051 FACT: at the other places of tables 2.1 to 2.3 that announce an action, the action comes first.",
    "- CS-S051 FACT: at the other places of tables 2.1 to 2.3 that are at work and announce an action, the action comes first. (Of the parts of CS-S043 that are not at work, `orders/sl_breach_monitor.py` also sends before its order, L185 and L221, although its text and its comment, L191 and L197, say that the exit has gone out.)"),
(ST,"Only the MIS notices have threads of their own, and the pass waits for them up to 5 seconds each (CM-S030, CM-S031).",
    "Only the MIS notices have threads of their own; the pass waits up to 5 seconds for each of their two ways (CM-S030, CM-S031)."),
(ST,"- FACT, repetition: A14 keeps no memory of earlier messages. Whatever holds back a repetition is the producer's; ten such marks are set before the result is known, so a message that failed also uses up the place of the next one (NS-S001; CS-S082).",
    "- FACT, repetition: the notifier keeps no memory of earlier messages; within A14 only the two self-tests of the MIS notices have a mark (NS-S001; CM-S023). Whatever else holds back a repetition is the producer's; ten such marks are set before the result is known, so a message that failed also uses up the place of the next one (CS-S082)."),
(ST,"At the other places that announce an action, the action comes first (CS-S051).",
    "At the other places that are at work and announce an action, the action comes first (CS-S051)."),
(ST,"briefing and evening report; end of a critical job |","briefing and evening report; a failed critical job (section 9.1) |"),
(ST,"so their e-mails say CRITICAL; this is also so for the list of new strategies (A07), which the Telegram message calls WARNING or INFO (CS-S070).",
    "so their e-mails say CRITICAL, also that with the list of new strategies (A07), which the Telegram message calls WARNING or INFO (CS-S070)."),
(ST,"| log records of the MIS notices | A14 | two words for each notice | the same | the same |",
    "| log records of the MIS notices | A14 | number, occasion, time; state and duration of each way | the same | the same |"),
(ST,"No program looks at `.failed` files, and none evaluates the failed-alerts log or the log records (SR-S012, SR-S020, SR-S030, SR-S031; SW-S063).",
    "No program looks at `.failed` files, and none evaluates the failed-alerts log. The notifier's log records of WARNING, ERROR and CRITICAL alerts are among the log lines that two programs of A15 hand to a language model, whose answer can lead to a further alert (SR-S012, SR-S020, SR-S030, SR-S031, SR-S034; SW-S063)."),
(ST,"CS 2.1 to CS 2.5; SR-S020 to SR-S033 |","CS 2.1 to CS 2.5; SR-S020 to SR-S034 |"),
(ST,"| A15 | the log set-up, the dashboard, the canary and the evening report as readers; 22 calls | NS-S033; SR-S020 to SR-S031 |",
    "| A15 | the log set-up; as readers the dashboard, the canary, the evening report and two programs with a language model; 22 calls | NS-S033; SR-S020 to SR-S034 |"),
]
if __name__=="__main__":
    bad=[(p[-60:],a[:90],open(p,encoding="utf-8").read().count(a)) for p,a,b in E if open(p,encoding="utf-8").read().count(a)!=1]
    if bad: raise SystemExit("\n".join(map(str,bad)))
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E))
