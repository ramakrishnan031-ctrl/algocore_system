"""Builds the SI evidence file: si_tpl.md + tables counted from the clone and from the citations (read-only; text only).
usage: python3 -I -B build_si.py LEGACY EVIDENCE_DIR TPL ITF OUT"""
import ast,subprocess,hashlib,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from frag16 import frags
LEG,EV,TPL,ITF,OUT=sys.argv[1:6]
def info(p):
    b=open(os.path.join(LEG,p),"rb").read()
    blob=subprocess.run(["git","-C",LEG,"rev-parse","HEAD:"+p],capture_output=True,text=True).stdout.strip()
    t=b.decode("utf-8","replace").split("\n"); py=p.endswith(".py")
    N=list(ast.walk(ast.parse(b.decode("utf-8")))) if py else []
    nd=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in N); nc=sum(isinstance(n,ast.ClassDef) for n in N)
    return b.count(b"\n"),len(b),nd if py else None,nc if py else None,blob[:8],hashlib.sha256(b).hexdigest()[:16]
own=[("config/cron_registry.yaml","the declared jobs and the officer's settings","DG, HB"),
("core/cron_registry.py","loads and validates the registry; what is due, expected and by which sign","DG, HB, OF"),
("deploy/cron/trading-system.cron","the generated crontab, committed","DG"),
("scripts/generate_crontab.py","generates the crontab; round-trip and comparison modes","DG"),
("scripts/check_cron_drift.py","daily drift check at 18:00","OF"),
("scripts/cron_officer.py","briefing at 09:20 and evening report at 18:50","OF"),
("scripts/cron_report_render.py","text and HTML of the officer's reports","OF"),
("scripts/cron_watchdog.py","checks the two watchers, started by a systemd timer","OF"),
("utils/cron_heartbeat.py","writes heartbeats; the common trading-day guard","HB")]
f=lambda x:"—" if x is None else str(x)
r=[(p,)+info(p)+(ro,ev) for p,ro,ev in own]
T1="\n".join(f"| `{p}` | {l} | {b} | {f(d)} | {f(c)} | `{bl}` | `{sh}` | {ro} | {ev} |" for p,l,b,d,c,bl,sh,ro,ev in r)
M,S,amb,T=frags(EV,LEG,9); assert not amb,amb
import json
# ranges that a statement gives after a job's name or for a file named earlier in it (final check, F-A03); the merged cell must equal the helper's
CELL={p:[tuple(x) for x in v] for p,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"cells16.json"))).items()}
ADD={**CELL,"scripts/preflight/orchestrator.py":[(184,184)]}
def merge(p,extra,gap=9):
    have=[[int(n) for n in re.findall(r"\d+",x)] for x in M.get(p,"").split(", ") if x]; out=[]
    for a,b in sorted([(h[0],h[-1]) for h in have]+extra):
        if out and a<=out[-1][1]+gap: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return ", ".join(f"L{a}-{b}" if b>a else f"L{a}" for a,b in out)
itf=[l.split("|") for l in open(ITF,encoding="utf-8").read().strip().split("\n")]
listed=[x[0] for x in itf]; assert len(set(listed))==len(listed)
A16={x[0] for x in own}
need={p for p in S if p not in A16 and not p.startswith(("docs/","tests/")) and p not in("PATHS.md","UNPUSHED_LEDGER.md","DEPLOYMENT.md","deploy/tools/claude/README.md","config/accounts.csv")}
print("cited, not listed:",need-set(listed)); print("listed, not cited:",set(listed)-need)
assert not need-set(listed)
def ids(v):
    out=[]
    for pre in("DG","HB","OF"):
        g=sorted({x[3:] for x in v if re.match(pre+r"-[SU]\d",x)})
        if g: out.append(pre+"-"+", ".join(g))
    if "HB, section 6" in v: out.append("HB section 6")
    return "; ".join(out) or "named only"
rows=[]
for p,ow,why in itf:
    l,b,d,c,bl,sh=info(p); fr=merge(p,ADD.get(p,[])) or "named, no line cited"
    if p in CELL: assert fr==", ".join(f"L{x}-{y}" if y>x else f"L{x}" for x,y in CELL[p]),(p,fr,CELL[p])
    rows.append(f"| `{p}` | {l} | `{bl}` | {ow} | {fr} | {why} | {ids(S.get(p,[]))} |")
TESTS=[("test_generate_crontab.py","splitting and rebuilding nine stored lines; it reads neither REG nor CRON"),("test_cron_registry.py","loading, due and expected jobs, the officer's times; the crontab's shell and `.env` lines"),("test_check_cron_drift_content.py","the comparison of the live crontab"),("test_f3_cron_drift_markers.py","markers in the drift check"),("test_cron_officer.py","classification, reports, change log"),("test_cron_officer_phase3.py","unknown crontab lines, counts, the roster check, the test of the alert path, a report that survives a failing part"),("test_cron_officer_revision.py","the revised layouts and times"),("test_cron_officer_preflight_banner.py","the pre-flight line of the briefing"),("test_cron_officer_security.py","the security part of the report"),("test_cron_heartbeat_contract.py","the signature of `record_heartbeat` and of its stand-ins in other tests"),("test_cron_alerts.py","messages of the timer jobs; the common guard"),("test_f2_functional_status.py","storing and reading the functional status, and the line about failed e-mails"),("test_s1_market_day_guard.py","no `market_day_only` job is without a guard name in its text (HB-S006); no exceptions are named"),("test_s5_benign_functional.py","functional results that are no fault"),("test_sentinel_retention_scope.py","the file pattern of one shell job")]
allt=subprocess.run(["git","-C",LEG,"ls-files","tests/unit"],capture_output=True,text=True).stdout.split()
KW=re.compile(r"cron_registry|cron_heartbeat|cron_officer|check_cron_drift|generate_crontab|cron_report_render|cron_watchdog|trading-system\.cron|skip_if_non_trading_day")
txt={p:open(os.path.join(LEG,p),encoding="utf-8",errors="replace").read() for p in allt if p.endswith(".py")}
nt=sum(1 for p in txt if KW.search(txt[p]))
T3="\n".join(f"| `tests/unit/{p}` | {len(re.findall(r'^\s*(?:async )?def test_',txt['tests/unit/'+p],re.M))} | {w} |" for p,w in TESTS)
nj=len({t for t in T.values() if t not in A16})
t=open(TPL,encoding="utf-8").read()
for k,v in {"@@T1@@":T1,"@@T2@@":"\n".join(rows),"@@T3@@":T3,"@@TL@@":f"{sum(x[1] for x in r):,}","@@TB@@":f"{sum(x[2] for x in r):,}","@@TD@@":str(sum(x[3] or 0 for x in r)),"@@TC@@":str(sum(x[4] or 0 for x in r)),"@@NI@@":str(len(rows)),"@@NJ@@":str(nj),"@@NT@@":str(nt)}.items():
    assert k in t,k; t=t.replace(k,v)
assert "@@" not in t; open(OUT,"w",encoding="utf-8").write(t); print("interfaces",len(rows),"tests",nt,"job programs of others",nj,"bytes",len(t.encode()))
