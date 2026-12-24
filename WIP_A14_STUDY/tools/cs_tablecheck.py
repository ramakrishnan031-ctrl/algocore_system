"""Checks that every alert call found by handlers.py stands in the first column of the CS tables, and the reverse. Usage: python3 -I -B cs_tablecheck.py CSFILE ROWS"""
import re,sys,collections
short={"KSW":"capital/kill_switch.py","OPL":"orders/order_placer.py","ORR":"orders/order_reconciler.py","MIS":"orders/mis_autosquareoff.py","OFF":"scripts/cron_officer.py","HBT":"utils/cron_heartbeat.py"}
txt=open(sys.argv[1],encoding="utf-8").read().split("## 3. Calls that send nothing")[0]
rows=collections.defaultdict(set)
for l in open(sys.argv[2],encoding="utf-8"):
    f,ln,*_=l.split("|"); rows[f].add(int(ln))
sec=None; tab=collections.defaultdict(set); own=[]
for l in txt.split("\n"):
    m=re.match(r"### (2\.\d) (.*)",l)
    if m: sec=m.group(1); continue
    if not l.startswith("|") or sec is None or l.startswith(("|---","| Lines","| File")): continue
    c=l.split("|")[1]
    parts=re.split(r";\s*",c); cur=None
    for p in parts:
        fm=re.search(r"`([\w/]+\.(?:py|sh))`",p); sm=re.search(r"\b(KSW|OPL|ORR|MIS|OFF|HBT)\b",p)
        if fm:
            cur=fm.group(1)
            if sec=="2.4" and cur!="deploy/token_watcher.sh" and not cur.startswith("scripts/"): cur="scripts/"+cur
        elif sm: cur=short[sm.group(1)]
        elif sec=="2.1": cur="main.py"
        for a,b in re.findall(r"L(\d+)(?:-(\d+))?",p):
            tab[cur].add((int(a),int(b) if b else int(a)))
miss=0
for f in sorted(rows):
    for ln in sorted(rows[f]):
        if not any(a<=ln<=b for a,b in tab.get(f,())): print("NOT IN TABLE",f,ln); miss+=1
for f in sorted(tab, key=str):
    for a,b in sorted(tab[f]):
        if not any(a<=ln<=b for ln in rows.get(f,())): print("NO CALL AT",f,a,b)
print("calls",sum(len(v) for v in rows.values()),"table entries",sum(len(v) for v in tab.values()),"missing",miss)
