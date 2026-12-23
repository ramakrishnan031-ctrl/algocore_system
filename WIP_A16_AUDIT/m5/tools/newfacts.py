"""Candidates: code lines that an AUDIT record gives as actual behaviour and that no STUDY evidence statement names."""
import sys; sys.path.insert(0,'/home/user/a16_work/m5/tools')
from m5lib import *
R=records()
txt=T['AUDIT']+T['DG']+T['HB']+T['OF']+T['SI']
names="|".join(sorted({m for m in re.findall(r"\b([A-Z][A-Z0-9]{1,6}) L\d",txt)},key=len,reverse=True))
pat=re.compile(r"(?:\b(%s)|`([\w./-]+\.\w+)`) (L\d+(?:-\d+)?(?:, L\d+(?:-\d+)?)*)"%names)
def refs(t):
    out=[]
    for m in pat.finditer(t):
        f=m[1] or m[2].split('/')[-1]
        for a,b in re.findall(r"L(\d+)(?:-(\d+))?",m[3]): out.append((f,int(a),int(b or a)))
    return out
ev={}
for k in ('DG','HB','OF','SI'):
    for f,a,b in refs(T[k]): ev.setdefault(f,[]).append((a,b))
print(names)
for k,r in R.items():
    un=[]
    for fld in ("Actual code path","Actual behaviour and effective value"):
        for f,a,b in refs(r['f'][fld][1]):
            if not any(x<=b and a<=y for x,y in ev.get(f,[])): un.append(f"{f} L{a}-{b}")
    if un: print(k,sorted(set(un)))
