"""chk.py EVFILE-KEY [SECTION ...] [-a]: prints every statement of the evidence file with the source lines that it cites (masked, text only).
Ranges in tools/fi/second.txt (already read twice) are named and not printed, unless -a is given."""
import sys,re,os,glob
sys.path.insert(0,"/home/user/a15/study/tools/fi"); sys.path.insert(0,"/home/user/a15/study/tools")
import cites15 as c
from mread_lib import mask
W="/home/user/a15/study/"
args=[a for a in sys.argv[1:] if not a.startswith("-")]; ALLP="-a" in sys.argv
f=[p for p in sorted(glob.glob(W+"ev/A15_*.md")) if args[0] in p]; assert len(f)==1,f
secs=args[1:]
SEC2={}
for l in open(W+"tools/fi/second.txt"):
    if l.startswith("#") or "|" not in l: continue
    k,rg=[x.strip() for x in l.split("|",1)]
    if not rg: continue
    p=c.SH.get(k,k); SEC2[p]=[(1,10**9)] if rg=="all" else [tuple(int(x) for x in (r.split("-") if "-" in r else (r,r))) for r in rg.split(",")]
def done(p,a,b): return any(x<=a and b<=y for x,y in SEC2.get(p,[]))
CACHE={}
def src(p):
    if p not in CACHE: CACHE[p]=open(c.ROOT+p,encoding="utf-8",errors="replace").read().split("\n")
    return CACHE[p]
names="|".join(sorted(c.SH,key=len,reverse=True))
TOK=re.compile(r"(?:\b("+names+r")(?: `[^`]+`)?|`([\w./\-]+\.\w+)`)?,?( \(| )?("+c.R+")")
def deffile(h):
    m=re.search(r"\b("+names+r")\b",h)
    if m: return c.SH[m.group(1)]
    m=re.search(r"([\w/]+\.(?:html|py|js|md|yaml))",h)
    if m:
        q=c.full(m.group(1)); 
        if not q.startswith(("NOT","AMB")): return q
    return None
cur=None; s="0"; d2=None
W2=170
PR=set()
for l in open(f[0],encoding="utf-8"):
    l=l.rstrip("\n")
    m=re.match(r"(#{2,3}) (\d+(?:\.\d+)?)",l)
    if m:
        s=m.group(2); d=deffile(l)
        if m.group(1)=="##": d2=d; cur=d
        else: cur=d or d2
        if not secs or any(s==x or s.startswith(x+".") for x in secs): print("\n"+"="*8,l,"  [default file:",cur,"]")
        continue
    if secs and not any(s==x or s.startswith(x+".") for x in secs): continue
    if not l.strip() or l.startswith("**"): continue
    print("\n@@ "+l)
    seen=set(); loc=cur
    # a statement can open with its own file: "FACT, `x.py` (14 lines)"
    m0=re.match(r"- [A-Z]{2}-S\d+ [A-Z ,]+?`([\w./\-]+\.\w+)`",l)
    if m0:
        q=c.full(m0.group(1))
        if not q.startswith(("NOT","AMB")): loc=q
    for m in TOK.finditer(l):
        p=c.SH[m.group(1)] if m.group(1) else (c.full(m.group(2)) if m.group(2) else loc)
        if p is None or p.startswith(("NOT","AMB")): continue
        for a,b in c.rng(m.group(4)):
            if (p,a,b) in seen: continue
            seen.add((p,a,b))
            t=src(p)
            if b>len(t): print(f"   !! {p} L{a}-{b} beyond end {len(t)}"); continue
            nm=c_inv.get(p,os.path.basename(p)) if (c_inv:={v:k for k,v in c.SH.items()}) else p
            if done(p,a,b) and not ALLP: continue
            rng=range(a,b+1)
            if b-a>44: rng=list(range(a,a+16))+[None]+list(range(b-9,b+1))
            for i in rng:
                if i is None: print("      …"); continue
                x=mask(t[i-1]).rstrip()
                if x.strip() and (p,i) not in PR: PR.add((p,i)); print(f"   {nm}:{i}  {x[:W2]}")
