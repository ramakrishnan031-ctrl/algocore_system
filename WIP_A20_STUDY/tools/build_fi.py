import sys,os,glob,ast,subprocess,hashlib,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cites
R="/home/user/a20/plain/"; C="/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"; B="970aabf3c78d777d9d34549e021f7c8e756c7bdb"
EV="/home/user/a20/study/ev/"
os.environ["TZ"]="Asia/Kolkata"
def git(*a): return subprocess.run(["git","-C",C,*a],capture_output=True,text=True).stdout.strip()
def size(p): return format(p,",")
SC=cites.SH; INV={v:k for k,v in SC.items()}
WHAT={"PKG":("the package text and the exported names","PF"),"BAS":("the contract of a check: weights, results, context","PF"),"ORC":("the entry point: arguments, phases, order of a run","PF"),"AFX":("the automatic repair and its permitted actions","PF"),"SNT":("the result file: fields, reading, writing","PF"),"RPT":("combination of results and the four texts","PF"),"DLV":("e-mail file and Telegram","PF"),"HOOK":("missed phases at a start of the trading program","PF"),"CKI":("the check lists of the three phases","PF, RC"),"BRK":("token, instruments, address, calendar, broker calls","RC"),"CIN":("configuration files, limits, strategies, job list","RC"),"CSN":("seven rows from the configuration auditor","RC"),"DBC":("file, version, journal mode, write lock","RC"),"ENG":("health and number pages, capital, clock","RC"),"REC":("folders, waiting alerts, yesterday's log","RC"),"SEC":("security monitor, copy lock, recovery module","RC"),"SVC":("states of services, and their start","RC"),"SIG":("signal receiver, signals, queue","RC"),"STA":("kill switch, positions, orders, leftovers","RC"),"VMH":("memory, disks, clock","RC"),"PMH":("the deprecated predecessor","PD")}
paths=sorted(p for k,p in SC.items() if p.startswith("scripts/preflight/"))+["scripts/premarket_healthcheck.py"]
rows=[];T=[0]*4
for p in paths:
    b=open(R+p,"rb").read(); t=ast.parse(b.decode())
    d=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in ast.walk(t)); c=sum(isinstance(n,ast.ClassDef) for n in ast.walk(t))
    v=(b.count(b"\n"),len(b),d,c)
    for i,x in enumerate(v): T[i]+=x
    blob=git("rev-parse",f"{B}:{p}")[:8]; h,dt=git("log","-1","--date=format-local:%d-%b-%Y","--abbrev=8","--format=%h %ad",B,"--",p).split(" ")
    mode=git("ls-tree",B,p).split(" ")[0]; assert mode=="100644"
    k=INV[p]; rows.append(f"| {k} | `{p}` | {v[0]} | {v[1]:,} | {d} | {c} | {dt} `{h}` | `{blob}` | `{hashlib.sha256(b).hexdigest()[:16]}` | {WHAT[k][0]} | {WHAT[k][1]} |")
OWN={"OFF":"A16","CRR":"A16","REG":"A16","CRON":"A16","HCS":"A15","HG":"A01","ARV":"A04","MAIN":"A01","LOG":"A15","ACR":"A01","CAU":"A02","SCH":"A03","CRT":"A14","SPR":"A06","DBR":"A15","SYH":"A15","PFY":"A02","SYC":"A02","SCY":"A02"}
WHY={"OFF":"reads the result file and the markers; sends A20's Telegram text","CRR":"the banner; two text helpers that RPT uses","REG":"the three declared jobs; the message ban","CRON":"the three declared lines","HCS":"the two pages that Phases B and C ask","HG":"the calendar","ARV":"the public address; tested as a module","MAIN":"calls HOOK; starts the health server","LOG":"the log records of A20","ACR":"the account label","CAU":"the seven groups of rows 33 to 39","SCH":"the three tables without a writer","CRT":"writes the alert file","SPR":"what it gives to the number page","DBR":"reads the three tables","SYH":"readiness from the tables","PFY":"the floor for the cash","SYC":"the two limits; the receiver's port","SCY":"copy lock and its hours"}
import re
got={}
stm={}
for f in sorted(glob.glob(EV+"*.md")):
    if "SOURCE_FILE" in f or "PRIOR_TOPIC" in f: continue
    for l in open(f,encoding="utf-8"):
        s=re.match(r"- ([A-Z]{2}-[SU]\d+)",l)
        for p,r in cites.find(l):
            got.setdefault(p,set()).add(r)
            if s: stm.setdefault(p,[]).append(s.group(1))
def join(rs):
    out=[]
    for a,b in sorted(rs):
        if out and a<=out[-1][1]+8: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return ", ".join(f"L{a}" if a==b else f"L{a}-{b}" for a,b in out)
def short(ids):
    ids=sorted(set(ids)); g={}
    for i in ids: g.setdefault(i[:4],[]).append(i[4:])
    return "; ".join(f"{k}{v[0]}"+("".join(", S"[:2]+k[3]+x for x in v[1:])) for k,v in g.items())
OWNX={"core/state_store.py":("A03","how the predecessor's database test ends on an older database"),"signals/webhook_receiver.py":("A06","the receiver's own queue numbers")}
io=[]
for p in sorted(x for x in got if x not in paths and not x.startswith("docs/") and not x.startswith("tests/")):
    k=INV.get(p); ow,why=(OWN[k],WHY[k]) if k else OWNX[p]
    n=open(R+p,encoding="utf-8").read().count("\n")
    io.append(f"| `{p}`{' ('+k+')' if k else ''} | {n:,} | `{git('rev-parse',B+':'+p)[:8]}` | {ow} | {join(got[p])} | {why} | {short(stm.get(p,[])) or '—'} |")
tests=["test_preflight.py","test_preflight_parity.py","test_preflight_groups.py","test_preflight_broker.py","test_preflight_config_rest.py","test_preflight_state_security.py","test_preflight_engine.py","test_preflight_signals.py","test_preflight_render.py","test_preflight_deliver.py","test_preflight_startup_hook.py","test_config_auditor.py","test_diary4_tier_multiplier.py","test_generate_crontab.py","test_cron_officer_revision.py","test_sentinel_retention_scope.py"]
AB={"test_preflight.py":"BAS, ORC, AFX, SNT, RPT, first checks","test_preflight_parity.py":"the five taken-over checks against PMH","test_preflight_groups.py":"services, database, configuration","test_preflight_broker.py":"BRK","test_preflight_config_rest.py":"rest of CIN","test_preflight_state_security.py":"STA, SEC","test_preflight_engine.py":"ENG","test_preflight_signals.py":"SIG and the watch","test_preflight_render.py":"RPT's texts","test_preflight_deliver.py":"DLV","test_preflight_startup_hook.py":"HOOK","test_config_auditor.py":"CSN among others","test_diary4_tier_multiplier.py":"row 32 among others","test_generate_crontab.py":"the declared line of Phase A","test_cron_officer_revision.py":"the way the markers are read","test_sentinel_retention_scope.py":"names the package in a text"}
tr=[]
for t in tests:
    s=open(R+"tests/unit/"+t,encoding="utf-8").read(); tr.append(f"| `tests/unit/{t}` | {s.count(chr(10))} | {len(re.findall(r'def test_',s))} | {AB[t]} |")
tpl=open("/home/user/a20/study/tools/fi_tpl.md",encoding="utf-8").read()
for a,b in (("@@FILES@@","\n".join(rows)),("@@IFACE@@","\n".join(io)),("@@TESTS@@","\n".join(tr)),("@@L@@",f"{T[0]:,}"),("@@B@@",f"{T[1]:,}"),("@@D@@",str(T[2])),("@@C@@",str(T[3])),("@@NI@@",str(len(io))),("@@NT@@",str(len(tr)))): 
    assert a in tpl,a; tpl=tpl.replace(a,b)
open(EV+"A20_SOURCE_FILE_INVENTORY_2026-12-24.md","w",encoding="utf-8").write(tpl); print("files",len(rows),"iface",len(io),"tests",len(tr),T)
