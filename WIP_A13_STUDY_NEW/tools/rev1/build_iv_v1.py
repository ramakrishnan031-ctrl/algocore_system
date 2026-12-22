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
itf=[l.split("|") for l in open("/home/user/a13_work/s2/tools/itf.txt",encoding="utf-8").read().strip().split("\n")]
rows=[]
for p,ow,frag,why,st in itf:
    l,b,d,c,bl,sh=info(p); rows.append(f"| `{p}` | {l} | `{bl}` | {ow} | {frag} | {why} | {st} |")
T2="\n".join(rows)
t=open("/home/user/a13_work/s2/tools/iv_tpl.md",encoding="utf-8").read()
for k,v in {"@@T1@@":T1,"@@T2@@":T2,"@@TL@@":f"{tl:,}","@@TB@@":f"{tb:,}","@@TD@@":str(td),"@@TC@@":str(tc),"@@NI@@":str(len(rows))}.items(): t=t.replace(k,v)
assert "@@" not in t
open(OUT,"w",encoding="utf-8").write(t); print("own",len(r),tl,tb,td,tc,"interfaces",len(rows))
