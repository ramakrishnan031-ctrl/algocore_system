"""Finds 'SHORT L12-15, L20' and '`path` L12' citations in the A15 evidence files. Import only."""
import re,os,glob
ROOT="/home/user/a15/plain/"
EV="/home/user/a15/study/ev/"
SH={}
def load():
    for f in sorted(glob.glob(EV+"A15_*.md")):
        for l in open(f,encoding="utf-8"):
            if l.startswith("- Short names"):
                base=""
                m=re.search(r"\(`([\w/]+/)`\)",l)
                if m: base=m.group(1)
                elif "all in `ops/control_tower/`" in l: base="ops/control_tower/"
                elif "all in `ops_dashboard/backend/`" in l: base="ops_dashboard/backend/"
                for s,p in re.findall(r"\b([A-Z][A-Z0-9]{2,3}) `([\w./\-]+)`",l):
                    q=p if os.path.exists(ROOT+p) else base+p
                    assert os.path.exists(ROOT+q),(f,s,p,base)
                    assert SH.get(s,q)==q,(s,SH.get(s),q)
                    SH[s]=q
load()
ALL=[os.path.relpath(os.path.join(d,f),ROOT) for d,_,fs in os.walk(ROOT) for f in fs]
BYNAME={}
for p in ALL: BYNAME.setdefault(os.path.basename(p),[]).append(p)
SET=set(ALL)
AMB={}
def full(p):
    if p in SET: return p
    c=[q for q in ALL if q.endswith("/"+p)]
    if len(c)==1: return c[0]
    if len(c)>1:
        AMB.setdefault(p,sorted(c)); return "AMBIGUOUS:"+p
    return "NOTFOUND:"+p
R=r"L\d+(?:-\d+)?(?:(?:, | and |, and )L\d+(?:-\d+)?)*"
P=re.compile(r"(?:\b("+"|".join(sorted(SH,key=len,reverse=True))+r")(?: `[^`]+`)?|`([\w./\-]+\.\w+)`),? ("+R+")")
def rng(t): return [(int(a),int(b or a)) for a,b in re.findall(r"L(\d+)(?:-(\d+))?",t)]
def find(text):
    for m in P.finditer(text):
        p=SH[m.group(1)] if m.group(1) else full(m.group(2))
        for r in rng(m.group(3)): yield p,r
if __name__=="__main__":
    print(len(SH),SH)
