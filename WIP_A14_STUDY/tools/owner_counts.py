"""Count the alert calls of the CS tables by owner topic. Rows: notes/N2b_HANDLER_ROWS.txt (FILE|LINE|...); owners: CS tables (file) and MAIN's ranges."""
import re,collections
W="/home/user/a14/study/"
import glob
cs=open(glob.glob(W+"ev/A14_ALERT_CALL*.md")[0],encoding="utf-8").read().split("## 3. Calls that send nothing")[0]
short={"KSW":"capital/kill_switch.py","OPL":"orders/order_placer.py","ORR":"orders/order_reconciler.py","MIS":"orders/mis_autosquareoff.py","OFF":"scripts/cron_officer.py","HBT":"utils/cron_heartbeat.py"}
rows=[l.rstrip("\n").split("|") for l in open(W+"notes/N2b_HANDLER_ROWS.txt",encoding="utf-8") if "|" in l]
own=[]  # (file, a, b, owner)
sec=None
for l in cs.split("\n"):
    m=re.match(r"### (2\.\d) ",l)
    if m: sec=m.group(1); continue
    if not l.startswith("|") or sec is None or l.startswith(("|---","| Lines","| File")): continue
    cells=[x.strip() for x in l.strip("|").split("|")]
    c,o=cells[0],cells[1]
    cur=None
    for p in re.split(r";\s*",c):
        fm=re.search(r"`([\w/]+\.(?:py|sh))`",p); sm=re.search(r"\b(KSW|OPL|ORR|MIS|OFF|HBT)\b",p)
        if fm:
            cur=fm.group(1)
            if sec=="2.4" and not cur.startswith("scripts/"): cur="scripts/"+cur
        elif sm: cur=short[sm.group(1)]
        elif sec=="2.1": cur="main.py"
        for a,b in re.findall(r"L(\d+)(?:-(\d+))?",p): own.append((cur,int(a),int(b) if b else int(a),o))
cnt=collections.Counter(); files=collections.defaultdict(set); miss=[]
OWNFN={("scripts/copy_gate.py",319),("scripts/request_copy.py",58),("scripts/request_copy.py",75),("scripts/request_copy.py",91),("scripts/request_copy.py",110)}
allf=set()
for r in rows:
    f,n=r[0],int(r[1])
    if (f,n) in OWNFN or r[3]=="notify_critical": continue   # copy_gate's own function; MIS's call of its sink
    allf.add(f); hit=[o for (ff,a,b,o) in own if ff==f and a<=n<=b]
    if not hit: miss.append((f,n)); continue
    o=re.match(r"A\d\d",hit[0]).group(0); cnt[o]+=1; files[o].add(f)
print("rows",len(rows),"missing",miss)
for o in sorted(cnt): print(o,cnt[o],len(files[o]),sorted(files[o]))
print("sum",sum(cnt.values()),"distinct files",len(allf))
