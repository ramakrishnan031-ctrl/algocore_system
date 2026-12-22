import subprocess,hashlib,os,re,sys
LEG="/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"; OUT="/home/user/a13_work/s2/study/evidence/A13_SOURCE_FILE_INVENTORY_2026-12-22.md"
def info(p):
    b=open(os.path.join(LEG,p),"rb").read()
    blob=subprocess.run(["git","-C",LEG,"rev-parse","HEAD:"+p],capture_output=True,text=True).stdout.strip()
    t=b.decode("utf-8","replace").split("\n")
    d=sum(1 for l in t if re.match(r"\s*(async )?def ",l)) if p.endswith(".py") else None
    c=sum(1 for l in t if l.startswith("class ")) if p.endswith(".py") else None
    return b.count(b"\n"),len(b),d,c,blob[:8],hashlib.sha256(b).hexdigest()[:16]
own=[("capital/kill_switch.py","the kill states, their storage, raising, clearing, the API-failure count and the HARD_KILL flatten","KW"),("deploy/resume.sh","the operator's stop, clear and start","RR"),("scripts/clear_kill_switch.py","clears the stored kill without starting trading","KW, RR")]
r=[(p,)+info(p)+(ro,ev) for p,ro,ev in own]
T1="\n".join(f"| `{p}` | {l} | {b} | {'—' if d is None else d} | {'—' if c is None else c} | `{bl}` | `{sh}` | {ro} | {ev} |" for p,l,b,d,c,bl,sh,ro,ev in r)
tl=sum(x[1] for x in r); tb=sum(x[2] for x in r); td=sum(x[3] or 0 for x in r); tc=sum(x[4] or 0 for x in r)
sys.path.insert(0,"/home/user/a13_work/s2/tools")
from frag import frags
M,S=frags("/home/user/a13_work/s2/study/evidence",LEG,10)
# line references that stand without a file abbreviation, or in a table, in the KW, TB and RR files (checked by hand, helper B line B-048)
ADD={"main.py":([(360,378),(657,685),(688,724),(727,752),(756,817),(820,843),(1764,1772),(2476,2476),(3005,3010),(3952,3955),(3960,3961)],["TB-S010"]),"broker/order_monitor.py":([(530,588)],[]),"orders/eod_squareoff.py":([(1736,1887)],[])}
def merge(p,extra,gap=10):
    have=[tuple(int(n) for n in re.findall(r"\d+",x)) for x in M[p].split(", ")]
    out=[]
    for a,b in sorted([(h[0],h[-1]) for h in have]+extra):
        if out and a<=out[-1][1]+gap: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return ", ".join(f"L{a}-{b}" if b>a else f"L{a}" for a,b in out)
for p,(rng,st) in ADD.items():
    M[p]=merge(p,rng); S[p]+= [s for s in st if s not in S[p]]
itf=[l.split("|") for l in open("/home/user/a13_work/s2/tools/itf.txt",encoding="utf-8").read().strip().split("\n")]
A13={x[0] for x in own}; listed=[x[0] for x in itf]
assert len(set(listed))==len(listed)
need={p for p in S if p not in A13 and not p.startswith("docs/")}
extra={x[0] for x in itf if len(x)>3}
assert need-set(listed)==set(),("not listed",need-set(listed))
assert set(listed)-need==extra-need,("no citation",set(listed)-need-extra)
def ids(v):
    v=sorted(set(v))
    out=[]
    for pre in("KW","TB","RR"):
        g=[x for x in v if x.startswith(pre)]
        if g: out.append(pre+"-"+", ".join(x[3:] for x in g))
    return "; ".join(out)
rows=[]
for x in itf:
    p,ow,why=x[:3]; l,b,d,c,bl,sh=info(p)
    if len(x)>3 and p not in need: frag,st=x[3],x[4]
    else: frag,st=(M[p] or "named, no line cited"),ids(S[p])
    rows.append(f"| `{p}` | {l} | `{bl}` | {ow} | {frag} | {why} | {st} |")
T2="\n".join(rows)
t=open("/home/user/a13_work/s2/tools/iv_tpl.md",encoding="utf-8").read()
for k,v in {"@@T1@@":T1,"@@T2@@":T2,"@@TL@@":f"{tl:,}","@@TB@@":f"{tb:,}","@@TD@@":str(td),"@@TC@@":str(tc),"@@NI@@":str(len(rows))}.items(): t=t.replace(k,v)
assert "@@" not in t
open(OUT,"w",encoding="utf-8").write(t); print("own",len(r),tl,tb,td,tc,"interfaces",len(rows))
