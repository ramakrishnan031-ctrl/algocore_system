"""Additions found while writing the STUDY (24-Dec-2026): CM-S027, CM-S028, NS-S044, NS-S071, FI-S005."""
import glob
EV="/home/user/a14/study/ev/"; T="/home/user/a14/study/tools/"
f=lambda k: glob.glob(EV+"A14_"+k+"*.md")[0]
NS,CM=f("SEND_PATH"),f("CRON_ALERTS")
E=[
(CM,"MSN is therefore the only working way.\n","""MSN is therefore the only working way.
- CM-S027 FACT, what each word stands for and what MSN gets, by reading MIS (the decisions are A12's):

| Word | Raised when | Text passed | Lines | How often |
|---|---|---|---|---|
| `BROKER_STATE_UNAVAILABLE` | the broker's positions cannot be read at the start of a pass; the pass ends | pass, error | L453 | once a pass |
| `DEADLINE_BREACH_ANTICIPATED` | the time left is shorter than the estimate for the positions found; the pass goes on | pass, two times, number of symbols | L492 | once a pass |
| `CANCEL_FAILED` | what the first pass left at the broker is not settled; the protective orders cannot be read; a cancellation is not confirmed. No exit is placed for that symbol | pass, symbol, reason; in the last case what was restored | L773, L819, L852 | each symbol |
| `RECONCILIATION_UNKNOWN` | the position cannot be read again, before the second exit or after the exits | pass, symbol (only in the first case), error | L790, L1230 | each symbol; once a pass |
| `EXIT_REJECTED` | placing the exit order raises an error | pass, symbol, error, what was restored | L907 | each symbol |
| `MIS_REMAINS` | positions are open after the pass, before the cut-off | pass, number, symbols | L1242 | once a pass |
| `DEADLINE_BREACH` | the same at or after the cut-off; or flat, but only after the cut-off | pass, number, symbols; or a fixed text | L1242, L1255 | once a pass |

- CM-S028 FACT: MSN looks at no position and no order; a notice repeats the word and the text that MIS gave it. A pass that ends well gives no notice (L1250-1256), so silence can mean that all is well or that the notice did not go out. Whether the square-off was done and right is in A12's records, not in a notice.
"""),
(NS,"There is no `send_warning` and no `send_error`; one caller uses the first of these names (CS file).\n","There is no `send_warning` and no `send_error`; one caller uses the first of these names (CS file). In `send_alert` the word stands in a parameter named `level`, in `send()` in `severity`.\n"),
(NS,"Retries, waiting time, rate and the 8 seconds have no limits; the limiter raises a rate below 1 to 1 (TN L115).","Retries, waiting time, rate and the 8 seconds have no limits; the limiter raises a rate below 1 to 1 (TN L115). The section `smtp` has no key that turns it off (CFL L884-900): the e-mail of the watcher has no switch."),
(NS,"## 6. The e-mail route inside the notifier","""- NS-S044 FACT, the entry points with what must be given and what can be left out: `send()` (L348-356): severity, title, body, source module; `context`, `write_sentinel`. `send_alert`, `send_critical`, `send_info` (L317-342): the text; for the first the word `level`. `send_alert_recorded` (DEL L74-83): notifier (or none), logger, severity, title, body, source module. `write_critical_sentinel` (CRT L52-63): title, body, source module; `context`, folder, subject, content type, plain text, HTML text. `alert_job_result` (CRA L60-70): job, status; times, duration, message, criticality, settings folder. `notify_critical` (MSN L290-292): state, detail; the number of the event.

## 6. The e-mail route inside the notifier"""),
(T+"fi_tpl.md","- FI-S004 FACT, names that sound alike","- FI-S005 FACT, use: each of the seven files other than INI has a user in the production code: TN by MAIN, the jobs, CRA and AW; CRT by TN, AW and 16 direct callers; DEL at seven places; CRA by the timer of ten jobs; MSN by MAIN; AW by AWU (NS-S003, NS-S062; CS-S002; CM-S002, CM-S021; SW-S050). No text in the eight files calls one of them replaced or out of use (word search: \"deprecat\", \"obsolete\", \"superseded\", \"legacy\"); \"legacy\" stands only for one form of naming the target in TN (NS-S005).\n- FI-S004 FACT, names that sound alike"),
]
if __name__=="__main__":
    for p,a,b in E:
        t=open(p,encoding="utf-8").read(); assert t.count(a)==1,(p[-40:],t.count(a),a[:70]); open(p,"w",encoding="utf-8").write(t.replace(a,b))
    print("done",len(E))
