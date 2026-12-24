import sys,os,glob,ast,subprocess,hashlib,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cites
R="/home/user/a14/plain/"; C="/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"; B="970aabf3c78d777d9d34549e021f7c8e756c7bdb"
EV="/home/user/a14/study/ev/"; os.environ["TZ"]="Asia/Kolkata"
def git(*a): return subprocess.run(["git","-C",C,*a],capture_output=True,text=True).stdout.strip()
SC=cites.SH; INV={v:k for k,v in SC.items()}
WHAT={"INI":("package marker: one comment line","S1 item"),"TN":("the notifier: tiers, requests, retries, limiter, failed-alerts log, e-mail route, text of a message","NS"),"CRT":("writes, lists, reads and renames alert files","SW"),"DEL":("a send whose result is always recorded","NS, CS"),"CRA":("alert policy at the end of a scheduled job","CM"),"MSN":("e-mail and Telegram notices for the MIS square-off, self-tests","CM"),"AW":("the watcher: sends alert files by e-mail, Telegram way, state files","SW"),"AWU":("the unit that keeps the watcher running","SW")}
rows=[];T=[0]*4
for k in cites.OWN8:
    p=SC[k]; b=open(R+p,"rb").read()
    if p.endswith(".py"):
        t=ast.parse(b.decode()); d=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in ast.walk(t)); c=sum(isinstance(n,ast.ClassDef) for n in ast.walk(t))
    else: d=c=0
    v=(b.count(b"\n"),len(b),d,c)
    for i,x in enumerate(v): T[i]+=x
    blob=git("rev-parse",f"{B}:{p}")[:8]; h,dt=git("log","-1","--date=format-local:%d-%b-%Y","--abbrev=8","--format=%h %ad",B,"--",p).split(" ")
    mode=git("ls-tree",B,p).split(" ")[0]; assert mode=="100644",(p,mode)
    assert git("hash-object",R+p)==git("rev-parse",f"{B}:{p}"),p
    rows.append(f"| {k} | `{p}` | {v[0]} | {v[1]:,} | {d} | {c} | {dt} `{h}` | `{blob}` | `{hashlib.sha256(b).hexdigest()[:16]}` | {WHAT[k][0]} | {WHAT[k][1]} |")
def owner(p):
    A={"main.py":"A01","core/time_authority.py":"A01","core/account_registry.py":"A01","core/config_loader.py":"A02","config/system_config.yaml":"A02","config/cron_registry.yaml":"A16","core/state_store.py":"A03","core/schema.sql":"A03","core/logger.py":"A15","core/evidence_contract.py":"A15","core/effect_telemetry.py":"A15","core/mis_squareoff_timing.py":"A12","data/live_feed.py":"A05","capital/kill_switch.py":"A13","deploy/token_watcher.sh":"A04","deploy/cron/trading-system.cron":"A16","utils/cron_heartbeat.py":"A16","requirements.txt":"A17","orders/order_placer.py":"A10","orders/eod_squareoff.py":"A12","orders/mis_autosquareoff.py":"A12","orders/order_reconciler.py":"A12"}
    if p in A: return A[p]
    for pre,o in (("broker/","A04"),("capital/","A09"),("signals/","A06"),("reports/","A15"),("ops/","A15"),("ops_dashboard/","A15"),("scripts/preflight/","A20"),("orders/","A11")):
        if p.startswith(pre): return o
    S={"A03":"backup_retention backup_restore_drill output_retention db_retention","A04":"auto_refresh_token","A05":"refresh_instruments fetch_fno_ban fetch_daily_candles","A07":"compute_strategy_metrics strategy_registry_officer","A12":"eod_broker_reconcile eod_cleanup eod_verify reconcile_pnl reconcile_positions","A15":"capture_metrics_baseline disk_monitor gemini_data_integrity_check gemini_log_review gemini_premarket_brief gemini_trade_coach gemini_watchman gemini_weekly_patterns generate_screened_stocks_csv liveness_probe monitoring_canary reconstruct_excursions system_manager trade_journal","A16":"check_cron_drift cron_officer cron_watchdog","A17":"approve_ssh_keys copy_gate deploy_assert request_copy security_monitor","A18":"forward_shadow_record","A20":"premarket_healthcheck"}
    b=os.path.basename(p)[:-3]
    for o,l in S.items():
        if p.startswith("scripts/") and b in l.split(): return o
    raise SystemExit("no owner for "+p)
WHY={"main.py":"makes the notifier, wires its users, own holiday message, alert sites","core/config_loader.py":"classes of the alert settings","config/system_config.yaml":"the alert settings and the MIS times","core/logger.py":"log files; hands nothing to the alert code","core/time_authority.py":"the clock's steps and their missing alert","core/account_registry.py":"the account label in subjects","core/schema.sql":"the table `telegram_alerts`","config/cron_registry.yaml":"which jobs are critical or alert on their own","deploy/cron/trading-system.cron":"removal of traces; folder and variables of the jobs","utils/cron_heartbeat.py":"calls CRA at the end of a job; carries no result back","core/mis_squareoff_timing.py":"the times that MSN derives","orders/mis_autosquareoff.py":"the producer of MSN's notices","broker/clock_skew_probe.py":"says that the second step is a Telegram message","capital/fund_manager.py":"a callback that MAIN does not give","requirements.txt":"the version of the request library","scripts/monitoring_canary.py":"tests the watcher; own alert site","scripts/output_retention.py":"removal of the watcher's logs","scripts/system_manager.py":"counts pending files; own alert site","scripts/deploy_assert.py":"names the marker of the watcher","scripts/backup_restore_drill.py":"names the table `telegram_alerts` in a list of expected tables","ops/control_tower/runner.py":"its log set-up writes no fields","ops/control_tower/cli.py":"the operator's mark on a finding","scripts/eod_cleanup.py":"a job whose end goes to CRA","scripts/fetch_daily_candles.py":"a job whose end goes to CRA","scripts/generate_screened_stocks_csv.py":"a job whose end goes to CRA","scripts/trade_journal.py":"a job whose end goes to CRA","reports/daily_trade_review.py":"a sheet about alerts that is rebuilt from trades","scripts/preflight/checks/config_integrity.py":"checks two alert settings","scripts/preflight/report.py":"the severity words of the pre-flight report","scripts/disk_monitor.py":"alert call site; removes old files of `logs/`","scripts/gemini_log_review.py":"alert call sites; reads A14's log records","scripts/gemini_watchman.py":"alert call site; reads A14's log records","scripts/preflight/checks/recovery.py":"counts pending alert files","scripts/preflight/checks/services.py":"checks the state of the watcher's unit","ops_dashboard/backend/api/system.py":"the alerts page's data","ops_dashboard/backend/readers/host_reader.py":"lists the alert files","ops_dashboard/backend/readers/log_reader.py":"reads log files for the pages","ops_dashboard/backend/services/controls.py":"shows a setting that does not exist","ops_dashboard/backend/services/operations.py":"shows a setting that does not exist","ops_dashboard/backend/services/live_activity.py":"reads the table and the failed-alerts log","ops_dashboard/backend/services/system_health.py":"counts alert files","ops_dashboard/backend/config/gui_config.yaml":"lists the watcher's unit","ops_dashboard/frontend/templates/alerts.html":"what the alerts page shows","ops_dashboard/frontend/templates/controls.html":"what the controls page shows"}
sec={}; got={}
TAG={"SEND_PATH":"NS","CRITICAL_FILES":"SW","CRON_ALERTS":"CM","CALL_SITES":"CS","STORED_TRACES":"SR"}
for f in sorted(glob.glob(EV+"*.md")):
    tag=next((v for k,v in TAG.items() if k in f),None)
    if not tag: continue
    s="0"
    for l in open(f,encoding="utf-8"):
        m=re.match(r"#{2,3} (\d+(?:\.\d+)?)",l)
        if m: s=m.group(1)
        for p,r in cites.find(l):
            got.setdefault(p,set()).add(r); sec.setdefault(p,{}).setdefault(tag,set()).add(s)
def join(rs):
    out=[]
    for a,b in sorted(rs):
        if out and a<=out[-1][1]+8: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return ", ".join(f"L{a}" if a==b else f"L{a}-{b}" for a,b in out)
key=lambda x: tuple(int(i) for i in x.split("."))
def where(p): return "; ".join(f"{t} {', '.join(sorted(sec[p][t],key=key))}" for t in ("NS","SW","CM","CS","SR") if t in sec[p])
own=[SC[k] for k in cites.OWN8]; io=[]; miss=[]
for p in sorted(got):
    if p in own or p.startswith("docs/") or p.startswith("tests/") or "/tests/" in p or p in ("PATHS.md","UNPUSHED_LEDGER.md"): continue
    n=open(R+p,encoding="utf-8").read().count("\n"); k=INV.get(p)
    why=WHY.get(p) or ("alert call site" + ("s" if len(got[p])>1 else "") if any(s.startswith("2") for s in sec[p].get("CS",())) else None)
    if not why: miss.append(p); why="?"
    io.append(f"| `{p}`{' ('+k+')' if k else ''} | {n:,} | `{git('rev-parse',B+':'+p)[:8]}` | {owner(p)} | {join(got[p])} | {why} | {where(p)} |")
print("no reason:",miss)
AB=[("tests/unit/test_telegram_notifier.py","TN against its locks TG1 to TG12"),("tests/unit/test_critical.py","CRT against its locks CR1 to CR10"),("tests/unit/test_alert_watcher.py","AW against its locks AW1 to AW11"),("tests/integration/test_alerts_pipeline.py","from a CRITICAL send to the renamed file"),("tests/unit/test_alert_delivery_contract.py","DEL and its first two users"),("tests/unit/test_alert_delivery_phase1.py","the live feed and the held-back exit as users of DEL"),("tests/unit/test_alert_delivery_phase2.py","AW's Telegram way as a user of DEL"),("tests/unit/test_alert_send_audit_trail.py","the audit line of a send"),("tests/unit/test_cron_alerts.py","CRA and its call in HBT"),("tests/unit/test_fix131_telegram_rate_limit.py","limiter, retries, failed-alerts log, the table `telegram_alerts`"),("tests/unit/test_fix132_email_fallback.py","the e-mail route of TN"),("tests/unit/test_ma2_alert_send_deadline.py","the limit for one whole send"),("tests/unit/test_mis_squareoff_notifier.py","MSN; its head still names times from before 03-Sep-2026"),("tests/unit/test_main.py","the wiring; the messages for a holiday and for invalid strategy files, among others"),("tests/unit/test_s4_webhook_degrade.py","the alert file when the webhook does not answer"),("tests/unit/test_scheduled_report_severity.py","reports by schedule must name their severity"),("tests/unit/test_scheduled_kill_severity.py","severity of the soft kills by schedule"),("tests/unit/test_kill_alerts_delivery_carveout.py","the words of two messages at 15:15"),("tests/unit/test_sentinel_isolation.py","tests write no alert file into the real folder"),("tests/unit/test_sentinel_retention_scope.py","the removal takes `.delivered` files only")]
tr=[]
for t,a in AB:
    s=open(R+t,encoding="utf-8").read(); tr.append(f"| `{t}` | {s.count(chr(10)):,} | {len(re.findall(r'def test_',s))} | {a} |")
names=r"telegram_notifier|TelegramNotifier|alerts\.critical|alerts\.delivery|alerts\.cron_alerts|mis_squareoff_notifier|MisSquareoffNotifier|alert_watcher|write_critical_sentinel|send_alert_recorded|alert_job_result|alert-watcher|critical_alert_|failed_alerts"
nt=sum(1 for p in glob.glob(R+"tests/**/*.py",recursive=True)+glob.glob(R+"ops_dashboard/tests/**/*.py",recursive=True) if re.search(names,open(p,encoding="utf-8",errors="replace").read()))
tpl=open("/home/user/a14/study/tools/fi_tpl.md",encoding="utf-8").read()
for a,b in (("@@FILES@@","\n".join(rows)),("@@IFACE@@","\n".join(io)),("@@TESTS@@","\n".join(tr)),("@@L@@",f"{T[0]:,}"),("@@B@@",f"{T[1]:,}"),("@@D@@",str(T[2])),("@@C@@",str(T[3])),("@@NI@@",str(len(io))),("@@NT@@",str(len(tr))),("@@NTALL@@",str(nt))):
    assert a in tpl,a; tpl=tpl.replace(a,b)
open(EV+"A14_SOURCE_FILE_INVENTORY_2026-12-24.md","w",encoding="utf-8").write(tpl); print("files",len(rows),"iface",len(io),"tests",len(tr),nt,T,len(tpl))
