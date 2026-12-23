"""build_fi.py LEGACYCOPY CLONE EVDIR TPL ITF OUT: builds the FI evidence file (read-only; text only)."""
import ast,subprocess,hashlib,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from frag17 import frags,COMMIT
LEG,CL,EV,TPL,ITF,OUT=sys.argv[1:7]
g=lambda *a:subprocess.run(["git","-C",CL,*a],capture_output=True,text=True).stdout.strip()
def info(p):
    b=subprocess.run(["git","-C",CL,"show",COMMIT+":"+p],capture_output=True).stdout
    py=p.endswith(".py"); N=list(ast.walk(ast.parse(b.decode("utf-8")))) if py else []
    nd=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in N); nc=sum(isinstance(n,ast.ClassDef) for n in N)
    return b.count(b"\n"),len(b),nd if py else None,nc if py else None,g("rev-parse",COMMIT+":"+p)[:8],hashlib.sha256(b).hexdigest()[:16]
own=[("TSV","deploy/systemd/trading-system.service","the trading program as a service","UL"),
("TKV","deploy/systemd/token-watcher.service","the token watcher as a service, as root","UL"),
("SEV","deploy/systemd/security-watcher.service","the security monitor, started again every 60 seconds","UL, SG"),
("CWS","deploy/systemd/cron-watchdog.service","one run of the cron watchdog","UL"),
("CWT","deploy/systemd/cron-watchdog.timer","its daily time","UL"),
("INS","deploy/install_vm_services.sh","copies and enables three units; one firewall rule","UL"),
("LRT","deploy/logrotate/trading-system","log rotation or retention of the program's logs","UL"),
("UPT","deploy/setup_uptimerobot.md","a note on an external monitor","UL"),
("POST","deploy/hooks/post-receive","puts a pushed commit and the crontab in place","HD"),
("PRE","deploy/hooks/pre-receive","refuses a push by time or by crontab; not installed by default","HD"),
("MHG","deploy/hooks/market_hours_guard.sh","the time rule that PRE uses","HD"),
("PCM","deploy/hooks/pre-commit","starts the scanner before a commit on the PC","HD"),
("SSC","deploy/hooks/secret_scan.py","looks for credential patterns in staged files","HD"),
("CGD","deploy/security/bin/copy-guard","stands in front of three copy commands","SG"),
("RQC","deploy/security/bin/request-copy","starts RCP","SG"),
("ICP","deploy/security/install_copy_protection.sh","links and audit rules, in and out","SG"),
("JAIL","deploy/security/jail.local","ban setting for the log-in service","SG"),
("SSHD","deploy/security/sshd_config.d/99-trading-security.conf","no log-in as `root`","SG"),
("AUD","deploy/security/trading-security.rules","audit rules for files and copy commands","SG"),
("TCS","deploy/tools/claude/.claude/settings.json","allowed and forbidden actions of an AI tool on the machine","HD"),
("TCA","deploy/tools/claude/AGENTS.md","rules in words for the same tool","HD"),
("TRD","deploy/tools/claude/README.md","where the two files belong and what they are for","HD"),
("DEP","DEPLOYMENT.md","the guide of April 2026 (HISTORICAL)","DK"),
("REQ","requirements.txt","ten packages with versions","DK"),
("RQD","requirements-dev.txt","the test packages","DK"),
("SMN","scripts/security_monitor.py","ten checks and their messages","SG"),
("ASK","scripts/approve_ssh_keys.py","accepts the present log-in keys","SG"),
("CPG","scripts/copy_gate.py","decides about a copy; permission and record","SG"),
("RCP","scripts/request_copy.py","gives and withdraws a permission","SG"),
("DAS","scripts/deploy_assert.py","checks of the database and files after a deploy","HD"),
("DPF","scripts/deploy_preflight.py","checks before a push, on the PC","HD")]
f=lambda x:"—" if x is None else str(x)
want={l.split("|")[1] for l in open("/home/user/a17/inventory.txt") if l.startswith("A17|")}
assert want=={x[1] for x in own},want^{x[1] for x in own}
r=[(a,p)+info(p)+(g("log","-1","--format=%ad","--date=format:%d-%b-%Y",COMMIT,"--",p),ro,ev) for a,p,ro,ev in own]
T1="\n".join(f"| {a} | `{p}` | {l} | {b:,} | {f(d)} | {f(c)} | {dt} | `{bl}` | `{sh}` | {ro} | {ev} |" for a,p,l,b,d,c,bl,sh,dt,ro,ev in r)
M,S,unk,tr=frags(EV,CL)
A17={x[1] for x in own}
need={p for p in S if p not in A17 and not p.startswith(("docs/","tests/","ops_dashboard/docs/")) and p not in("PATHS.md","UNPUSHED_LEDGER.md","README.md")}
itf=[l.rstrip("\n").split("|") for l in open(ITF,encoding="utf-8") if l.strip()]
listed=[x[0] for x in itf]; assert len(set(listed))==len(listed)
print("cited, not listed:",need-set(listed)); print("listed, not cited:",set(listed)-need); assert not need-set(listed)
def ids(v):
    out=[]
    for pre in("UL","HD","SG","DK"):
        q=sorted({x[3:] for x in v if x.startswith(pre+"-")})
        if q: out.append(pre+"-"+", ".join(q))
    return "; ".join(out) or "named only"
NOOPEN={".env.example","config/accounts.csv"}
rows=[]
for p,ow,why,*ex in itf:
    ex=(ex+["",""])[:2]; assert S.get(p) or ex[1],p
    if p in NOOPEN: l,bl="not opened","—"
    else: l,b,d,c,bl,sh=info(p); bl=f"`{bl}`"
    rows.append(f"| `{p}` | {l} | {bl} | {ow} | {ex[0] or M.get(p) or 'named, no line cited'} | {why} | {'; '.join(x for x in((ids(S[p]) if p in S else ''),ex[1]) if x)} |")
TESTS=[("test_security_monitor.py","the checks and helpers of SMN"),("test_security_monitor_realert.py","the ladder of repeated messages"),("test_ni15_baseline_survives_none.py","an unreadable watched file keeps its known content"),("test_ni14_status_follows_severity.py","the control tower's status from the monitor's severity (A15)"),("test_holiday_calendar_reminder.py","the check of the holiday file"),("test_copy_gate.py","the decision, the permission, the record"),("test_system_manager_security.py","the evening check of the copy protection (A15)"),("test_cron_officer_security.py","the age of the monitor's file (A16)"),("test_preflight_state_security.py","the preflight's checks (A20)"),("test_control_tower_phase1a.py","the last-run file that SMN writes and the count of its checks, next to A15's tables"),("test_control_tower_phase1b.py","the reader of the last-run file (A15), among other things"),("test_deploy_assert.py","DAS with two small databases and with a missing one"),("test_registry_seed_state_split.py","that a state file below `data_store/` survives POST's step `git checkout -f` (A05, A16), among other things"),("test_generate_crontab.py","the crontab generator (A16); its test data still hold the AI tool's cron line"),("test_t4_deploy_preflight.py","DPF, `check_tz.sh`, `ist_now.sh`"),("test_secret_scan.py","patterns and exceptions of SSC"),("test_fix065_market_hours_guard.py","MHG and its use in PRE"),("test_fix136_batch9.py","the start check of the package version, among other things"),("test_system_manager_deployed_tree.py","whether the running folder equals the commit (A15)")]
rd=lambda p:subprocess.run(["git","-C",CL,"show",COMMIT+":tests/unit/"+p],capture_output=True,text=True).stdout
T3="\n".join(f"| `tests/unit/{p}` | {len(re.findall(r'^\s*(?:async )?def test_',rd(p),re.M))} | {w} |" for p,w in TESTS)
assert "| 0 |" not in T3
t=open(TPL,encoding="utf-8").read()
for k,v in {"@@T1@@":T1,"@@T2@@":"\n".join(rows),"@@T3@@":T3,"@@NF@@":str(len(r)),"@@TL@@":f"{sum(x[2] for x in r):,}","@@TB@@":f"{sum(x[3] for x in r):,}","@@TD@@":str(sum(x[4] or 0 for x in r)),"@@TC@@":str(sum(x[5] or 0 for x in r)),"@@NI@@":str(len(rows))}.items():
    assert k in t,k; t=t.replace(k,v)
assert "@@" not in t; open(OUT,"w",encoding="utf-8").write(t); print("interfaces",len(rows),"bytes",len(t.encode()))
