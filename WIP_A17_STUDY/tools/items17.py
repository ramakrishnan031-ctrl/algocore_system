"""items.py: for every item of the A17 owner rows, its Audit Findings Register row and the passages of its AUDIT record that name A17. Read-only."""
import re,glob,os,sys
R="/home/user/algocore_system/"; T=R+"doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
def cells(l): return [x.strip() for x in re.split(r"(?<!\\)\|",l.rstrip("\n"))[1:-1]]
def rec(t): return glob.glob(f"{T}{t}_*/{t}_RECONCILED_TOPIC_RECORD_*.md")[0]
def aud(t): return glob.glob(f"{T}{t}_*/{t}_AUDIT_2*.md")[0]
POP=[]
for t in ["A%02d"%i for i in list(range(1,14))+[16]]:
    for l in open(rec(t),encoding="utf-8"):
        if re.match(r"\| *\**A17\** *\|",l):
            for x in re.findall(r"(?<![\w-])([A-Z]{1,3}-?\d+[a-z]?)(?![\w-])"," ; ".join(cells(l)[1:])): POP.append((t,x))
AFR={};sec=None
for n,l in enumerate(open(R+"doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md",encoding="utf-8"),1):
    m=re.match(r"## (A\d\d)",l)
    if m: sec=m.group(1)
    if l.startswith("|") and sec:
        c=cells(l)
        for x in c[:4]:
            m=re.match(r"\**([A-Z]{1,3}-?\d+[a-z]?)\**$",x)
            if m: AFR.setdefault((sec,m.group(1)),(n,c)); break
def blocks(t):
    """AUDIT: map record id -> (line, text) by heading, bold bullet or table row."""
    L=open(aud(t),encoding="utf-8").read().split("\n"); out={}; cur=None
    for n,l in enumerate(L,1):
        h=re.match(r"^#{2,6} \**([A-Z]{1,3}-?\d+[a-z]?)\b",l)
        if re.match(r"^#{2,6} ",l): cur=None
        if h: cur=h.group(1); out.setdefault(cur,(n,[]))
        if cur: out[cur][1].append(l)
        r=re.match(r"^\| *\**([A-Z]{1,3}-?\d+[a-z]?)\** *\|",l)
        if r and r.group(1) not in out: out[r.group(1)]=(n,[l])
    return out
if __name__=="__main__":
    print("POP",len(POP),"IN AFR",sum(p in AFR for p in POP)); B={}
    want=sys.argv[1:] 
    for t,x in POP:
        if want and t not in want: continue
        B.setdefault(t,blocks(t)); a=AFR.get((t,x)); b=B[t].get(x)
        print(f"\n### {t} {x}")
        if a: print("AFR L%d:"%a[0]," || ".join(v[:330] for v in a[1][2:]))
        else: print("no AFR row")
        if b:
            tx=" ".join(s.strip() for s in b[1]); print("AUD L%d len %d"%(b[0],len(tx)))
            if not a: print("   TEXT:",tx[:700])
            for m in re.finditer(r"[^.;|]*\bA17\b[^.;|]*",tx): print("   A17:",m.group(0).strip()[:330])
        else: print("no AUDIT block")
