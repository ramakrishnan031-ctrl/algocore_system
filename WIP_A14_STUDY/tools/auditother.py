"""AUDIT lines that name A14 outside the records of the ledger. Usage: python3 -I -B auditother.py [TOPIC...]"""
import re,sys,glob,os
want=sys.argv[1:]
sys.path.insert(0,"/home/user/a14/open/tools"); sys.argv=["x","/home/user/algocore_system","A14"]
import owntext, rows as R, final_c as F
W=owntext.run(); H=F.handed(); fal={"Q23","B-34","B-093"}
known={}
for t,s in H.items(): known.setdefault(t,set()).update(s)
for t,r in W.items(): known.setdefault(t,set()).update(x for x in r if x not in fal)
TW="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
P=re.compile(r"\bA14\b"); ID=r"[A-Z]{1,3}-?\d+[a-z]?"
def run(want=()):
    out=[]
    for f in sorted(glob.glob(TW+"*/A*_AUDIT_20*.md")):
        t=os.path.basename(f)[:3]; cur=None; sec=None
        if want and t not in want: continue
        for n,l in enumerate(open(f,encoding="utf-8"),1):
            h=re.match(r"#{2,6} +(?:\d[\d.]* +)?[`*]*("+ID+r")\b",l)
            if h: cur=h.group(1)
            elif re.match(r"#{1,6} ",l): cur=None; sec=re.sub(r"^#+ ","",l).strip()[:70]
            if not P.search(l): continue
            if l.startswith("|"):
                m=re.match(r"[`*]*("+ID+r")\b",R.cells(l)[0]); i=m.group(1) if m else None
                if i in known.get(t,()): continue
                k="row"
            else:
                if cur in known.get(t,()): continue
                k="prose"
            out.append((t,n,k,cur or sec,l.rstrip("\n")))
    return out
if __name__=="__main__":
    for t,n,k,c,l in run(want):
        i=P.search(l).start(); print(f"{t} L{n} {k} [{c}] {re.sub(r'\s+',' ',l[max(0,i-170):i+230])}")
