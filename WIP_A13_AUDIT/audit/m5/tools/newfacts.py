"""Candidates: code lines that an AUDIT record gives as actual behaviour and that no STUDY evidence statement names."""
import sys; sys.path.insert(0,'/home/user/a13_work/m5/tools')
from m5lib import *
R=records()
names="KS|RSH|CKS|MAIN|SU|SS|SCH|CON|TA|FXT|PH|ZA|OM|TM|OP|OMGR|ORC|EOD|MIS|MSQ|TRM|CGM|WHR|SP|RE|FM|DH|SG|LF|HS|LP|SM|DR|PFS|PFA|TW|UNIT|CFG|RL|EVT|MIG|INV"
pat=re.compile(r"\b(%s) (L\d+(?:-\d+)?(?:, L\d+(?:-\d+)?)*)"%names)
def refs(t):
    out=[]
    for m in pat.finditer(t):
        for a,b in re.findall(r"L(\d+)(?:-(\d+))?",m[2]): out.append((m[1].replace('MSQ','MIS'),int(a),int(b or a)))
    return out
ev={}
for k in ('KW','TB','RR','IV'):
    for f,a,b in refs(T[k]): ev.setdefault(f,[]).append((a,b))
for k,r in R.items():
    un=[]
    for fld in ("Actual code path","Actual behaviour and effective value"):
        for f,a,b in refs(r['f'][fld][1]):
            if not any(x<=b and a<=y for x,y in ev.get(f,[])): un.append(f"{f} L{a}-{b}")
    if un: print(k,sorted(set(un)))
