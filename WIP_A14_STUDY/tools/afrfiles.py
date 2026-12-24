import re,sys
sys.path.insert(0,"/home/user/a14/open/tools"); sys.argv=["x","/home/user/algocore_system","A14"]
import owntext, rows as R, final_c as F
A=R.afr(); W=owntext.run(); H=F.handed()
FP=re.compile(r"telegram_notifier|alerts/critical|critical\.py|alerts/delivery|delivery\.py|cron_alerts|mis_squareoff_notifier|alert_watcher|alert-watcher|alerts/__init__|write_critical_sentinel|send_alert_recorded|alert_job_result|TelegramNotifier")
P=re.compile(r"\bA14\b")
fal={"Q23","B-34","B-093"}
known=set((t,x) for t,s in H.items() for x in s)|set((t,x) for t,r in W.items() for x in r if x not in fal)
n=0
for k,c in A.items():
    s=" | ".join(c); m=sorted(set(FP.findall(s)))
    if m:
        n+=1
        print(("K " if k in known else "- "),k[0],k[1],"|",c[10][:28],"|",c[14][:40],"|",",".join(m),"|",c[3][:190])
print(n)
