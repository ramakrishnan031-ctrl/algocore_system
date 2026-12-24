p="/home/user/a14/study/ev/A14_STORED_TRACES_READERS_HISTORY_AND_LEGACY_TEXTS_2026-12-24.md"
t=open(p,encoding="utf-8").read()
def r(a,b):
    global t
    n=t.count(a); assert n==1,(n,a[:80]); t=t.replace(a,b)
r("A clock error between the two limits therefore writes a log line and no alert. The highest step reaches the operator by the alert of the soft kill.",
  "TMA itself writes no log line and the probe drops the result (L138-141), so a clock error between the two limits leaves neither a log line nor an alert. The highest step reaches the operator by the alert of the soft kill.")
r("| twelve more places that swallow an error of a send | the same commit | three were converted later (MAIN L1545, `data/live_feed.py` L494, AW L419); places that write nothing remain (CS file, tables) |",
  "| twelve more places that swallow an error of a send, and the watcher's Telegram way without any guard | the same commit | two of the twelve were converted the same day (MAIN L1545, `data/live_feed.py` L494; commit `37336bc6`), and the watcher (AW L419; commit `f62db55d`); places that write nothing remain (CS file, tables) |")
r("| 25-Jul | 37 of the 82 CRITICAL e-mails were one repeated alert about a sign-in key; \"80% of the CRITICAL stream is noise\"; one real event had passed unnoticed | `docs/audit/critical_alert_stream_audit_25jul2026.md` L9-21 |",
  "| 25-Jul | 37 of the 82 CRITICAL e-mails were one repeated alert about a sign-in key; \"80% of the CRITICAL stream is noise\"; one real event had passed unnoticed | the same text, L16-19; `docs/audit/critical_alert_stream_audit_25jul2026.md` L9-21, L144 |")
r("84 alerts, all delivered; 71 of them single signals and orders;","84 alerts, all delivered; 71 of them about single signals, orders and stops;")
open(p,"w",encoding="utf-8").write(t); print("ok")
