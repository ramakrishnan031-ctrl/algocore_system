"""Builds ev/A15_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md from the read-only clone, the plain copy and the evidence files."""
import sys,os,re,ast,glob,subprocess,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cites15 as c, what
R=c.ROOT; C="/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"; H="/home/user/a15/hist/snap.git"; B="970aabf3c78d777d9d34549e021f7c8e756c7bdb"
W="/home/user/a15/study/"; EV=c.EV; os.environ["TZ"]="Asia/Kolkata"
IDX="/home/user/algocore_system/doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md"
def git(d,*a):
    r=subprocess.run(["git","-C",d,*a],capture_output=True,text=True); assert r.returncode==0,(a,r.stderr); return r.stdout.strip()
TREE={}
for l in git(C,"ls-tree","-r","-l",B).split("\n"):
    m=re.match(r"(\d+) blob (\w+) +(\d+)\t(.*)",l); TREE[m.group(4)]=(m.group(1),m.group(2),int(m.group(3)))
idx=open(IDX,encoding="utf-8").read()
SOWN={f:t for t,f in re.findall(r"^\| (A\d\d|S1 only) \| `([^`]+)` \|",idx,re.M)}
assert len(SOWN)==88,len(SOWN)
SIX={"core/logger.py","core/evidence_contract.py","core/effect_telemetry.py","core/daily_stats.py","core/evidence_artefact_manifest.txt","deploy/systemd/trading-watchman.service"}
RULE={p for p in TREE if p.startswith(("reports/","ops/","ops_dashboard/")) or p in SIX or (p.startswith("scripts/") and SOWN.get(p[8:])=="A15")}
LIST=[l.strip() for l in open(W+"tools/a15_paths_from_index.txt") if l.strip()]
assert RULE==set(LIST) and len(LIST)==230
assert sum(1 for v in SOWN.values() if v=="A15")==17
G=dict(l.rstrip("\n").split("\t")[:2] for l in open(W+"tools/cat.tsv"))
CAT={"core+unit":"FULL READ","scripts":"FULL READ","reports":"FULL READ","ops":"FULL READ","dash backend":"FULL READ","dash deployment":"FULL READ","html":"PAGE/FUNCTIONAL READ","doc-dash":"HISTORICAL/INTENT READ","doc-reports":"HISTORICAL/INTENT READ","dash tests":"TEST-INTENT READ","stylesheet":"INVENTORY ONLY","image":"INVENTORY ONLY","gitignore":"INVENTORY ONLY","empty marker":"INVENTORY ONLY"}
def cat(p):
    if p.endswith("/__init__.py"): return "FULL READ"      # package markers are programs
    if p.endswith("/.gitkeep"): return "INVENTORY ONLY"
    if G[p]=="js": return "PAGE/FUNCTIONAL READ" if p.endswith("components.js") else "THIRD-PARTY INVENTORY ONLY"
    return CAT[G[p]]
# last change of every file in one pass over the history
last={}; cur=None; n=0
for l in subprocess.run(["git","-C",H,"log","--date=format-local:%d-%b-%Y","--abbrev=8","--format=@%h %ad","--name-only",B],capture_output=True,text=True).stdout.split("\n"):
    if l.startswith("@"): cur=l[1:]; n+=1
    elif l and l not in last: last[l]=cur
NCOM=n
INFO={}
for p in LIST:
    mode,blob,size=TREE[p]; assert mode=="100644",p
    b=open(R+p,"rb").read(); assert len(b)==size,p
    assert git(C,"hash-object",R+p)==blob,p
    d=k=None
    if p.endswith(".py"):
        t=ast.parse(b.decode("utf-8-sig")); d=sum(isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)) for x in ast.walk(t)); k=sum(isinstance(x,ast.ClassDef) for x in ast.walk(t))
    ln=0 if p.endswith(".webp") else b.count(b"\n")+(1 if b and not b.endswith(b"\n") else 0)
    INFO[p]=dict(lines=ln,bytes=size,d=d,k=k,blob=blob[:8],last=last[p],cat=cat(p))
TL=sum(v["lines"] for v in INFO.values()); assert TL==82867,TL
EXPECT={"FULL READ":89,"PAGE/FUNCTIONAL READ":34,"HISTORICAL/INTENT READ":23,"TEST-INTENT READ":49,"INVENTORY ONLY":33,"THIRD-PARTY INVENTORY ONLY":2}
cnt=collections.Counter(v["cat"] for v in INFO.values()); assert dict(cnt)==EXPECT,cnt
LN={k:sum(v["lines"] for v in INFO.values() if v["cat"]==k) for k in EXPECT}
CTX={
"FULL READ":("five core files and the watchman's unit (6 files, 1,710 lines), 17 scripts (6,388), `reports/` (5, 5,144), `ops/` (14, 1,335), the dashboard's backend (46, 20,692), its unit file (1, 26)","the programs and declarations of A15 (D-76, D2)","every line was read in full once; a second reading covers the parts in section 5"),
"PAGE/FUNCTIONAL READ":("33 page templates (17,276) and `components.js` (211)","what a page shows, from where, how it refreshes, and what a person can do (D-76, D3)","text, expressions, comments and scripts were read; style attributes, class lists, drawing coordinates and embedded pictures were passed over; no statement on how a page looks"),
"HISTORICAL/INTENT READ":("19 documents of the dashboard (2,803) and 4 dated reports (293)","what was said and wanted at their time","read in full; they do not govern this project and do not override the code; no figure in them was taken as a fact about the machine"),
"TEST-INTENT READ":("49 files in `ops_dashboard/tests/`","the behaviour that the tests ask for and the parts they cover","read for that purpose, not run; whether a test is right or good is A19's; a test is no proof of a run"),
"INVENTORY ONLY":("the stylesheet (6,813 lines), two pictures, `.gitignore` (16), 29 folder markers (one of them with 1 line)","no program and no text about behaviour","name, type and size; the rules of the stylesheet that hide or cut something were counted (DP-S146); the pictures were not opened"),
"THIRD-PARTY INVENTORY ONLY":("`htmx.min.js` (1 line) and `alpine.min.js` (5 lines)","bought-in libraries, not studied (D-76, D3)","name, size and version text; where they came from is UNKNOWN / NOT ESTABLISHED (DP-S150)")}
cats=[f"| {k} | {EXPECT[k]} | {LN[k]:,} | {CTX[k][0]} | {CTX[k][1]} | {CTX[k][2]} |" for k in EXPECT]
assert LN["INVENTORY ONLY"]==6813+16+1 and LN["THIRD-PARTY INVENTORY ONLY"]==6
# descriptions of documents and tests from the DP2 file
dp2=open(EV+"A15_DOCUMENTS_TESTS_AND_OTHER_FILES_2026-12-27.md",encoding="utf-8").read()
WH=dict(what.W)
for a,n_,w,s in re.findall(r"^\| `([^`]+)` \| ([\d,]+) \| (.+?) \| (DP-S[^|]+) \|$",dp2,re.M):
    p="ops_dashboard/"+a if (R and os.path.exists(R+"ops_dashboard/"+a)) else a
    if p in INFO: assert INFO[p]["lines"]==int(n_.replace(",","")),p; WH[p]=(w,s.strip())
for a,n_,w in re.findall(r"^\| `(reports/[^`]+)` \| ([\d,]+) \| ([^|]+) \|$",dp2,re.M):
    assert INFO[a]["lines"]==int(n_.replace(",","")),a; WH[a]=(w.strip(),"DP-S125" if "patterns" in a else "DP-S123, S124")
for a,n_,t_,w,s in re.findall(r"^\| `([^`]+\.py)` \| ([\d,]+) \| (\d+) \| (.+?) \| (DP-S[^|]+) \|$",dp2,re.M):
    p="ops_dashboard/tests/"+a; assert INFO[p]["lines"]==int(n_.replace(",","")),p
    tn=len(re.findall(r"^\s*(?:async )?def test_",open(R+p,encoding="utf-8").read(),re.M)); assert tn==int(t_),(p,tn,t_)
    WH[p]=(w+(f"; {t_} tests" if t_!="0" else ""),s.strip())
for p in LIST:
    if p.endswith(".gitkeep") and p not in WH: WH[p]=("empty folder marker","DP-S148")
miss=[p for p in LIST if p not in WH]; assert not miss,miss
INVS={v:k for k,v in c.SH.items()}
no=[0]
def table(ps):
    out=["| No. | File | Short name | Lines | Bytes | Defs | Last change | Blob | Category | What it is | Evidence |","|---|---|---|---|---|---|---|---|---|---|---|"]
    for p in ps:
        v=INFO[p]; no[0]+=1; h,dt=v["last"].split(" ")
        de="" if v["d"] is None else f"{v['d']} + {v['k']}"
        out.append(f"| {no[0]} | `{os.path.basename(p)}` | {INVS.get(p,'')} | {v['lines']:,} | {v['bytes']:,} | {de} | {dt} `{h}` | `{v['blob']}` | {v['cat']} | {WH[p][0]} | {WH[p][1]} |")
    return "\n".join(out)
def short(ps,strip):
    out=["| No. | File | Type | Lines | Bytes | Last change | Blob | Category | What it is | Evidence |","|---|---|---|---|---|---|---|---|---|---|"]
    for p in ps:
        v=INFO[p]; no[0]+=1; h,dt=v["last"].split(" "); ty={"md":"text","py":"Python","css":"stylesheet","js":"script","webp":"picture"}.get(p.rsplit(".",1)[-1],"marker" if p.endswith(".gitkeep") else "list of patterns")
        out.append(f"| {no[0]} | `{p[len(strip):]}` | {ty} | {v['lines']:,} | {v['bytes']:,} | {dt} `{h}` | `{v['blob']}` | {v['cat']} | {WH[p][0]} | {WH[p][1]} |")
    return "\n".join(out)
S=sorted(LIST); used=set()
def take(f):
    r=[p for p in S if p not in used and f(p)]; used.update(r); return r
def sec(title,ps,fn=table,*a): return f"### {title}\n\n"+fn(ps,*a)
def sub(ps): return f"{len(ps)} files, {sum(INFO[p]['lines'] for p in ps):,} lines"
parts1=[]; parts2=[]
def add(dst,num,name,f,fn=table,*a):
    ps=take(f); dst.append(sec(f"{num} {name}: {sub(ps)}",ps,fn,*a))
F=lambda p: INFO[p]["cat"]=="FULL READ"
add(parts1,"2.1","`core/` and `deploy/systemd/`",lambda p:p in SIX)
add(parts1,"2.2","`reports/`, programs",lambda p:p.startswith("reports/") and F(p))
add(parts1,"2.3","`scripts/`",lambda p:p.startswith("scripts/"))
add(parts1,"2.4","`ops/` and `ops/control_tower/`",lambda p:p.startswith("ops/"))
add(parts1,"2.5","`ops_dashboard/backend/` (with `config/`) and `ops_dashboard/deployment/`",lambda p:F(p) and (os.path.dirname(p) in("ops_dashboard/backend","ops_dashboard/backend/config","ops_dashboard/deployment")))
add(parts1,"2.6","`ops_dashboard/backend/readers/`",lambda p:p.startswith("ops_dashboard/backend/readers/"))
add(parts1,"2.7","`ops_dashboard/backend/api/`",lambda p:p.startswith("ops_dashboard/backend/api/"))
add(parts1,"2.8","`ops_dashboard/backend/services/`",lambda p:p.startswith("ops_dashboard/backend/services/"))
add(parts1,"2.9","`ops_dashboard/frontend/templates/` and the project's own script in `static/`",lambda p:INFO[p]["cat"]=="PAGE/FUNCTIONAL READ")
add(parts2,"3.1","Documents (paths below `ops_dashboard/`)",lambda p:INFO[p]["cat"]=="HISTORICAL/INTENT READ" and p.startswith("ops_dashboard/"),short,"ops_dashboard/")
add(parts2,"3.2","Dated reports (paths below `reports/`)",lambda p:INFO[p]["cat"]=="HISTORICAL/INTENT READ",short,"reports/")
add(parts2,"3.3","Tests (names below `ops_dashboard/tests/`)",lambda p:INFO[p]["cat"]=="TEST-INTENT READ",short,"ops_dashboard/tests/")
add(parts2,"3.4","Listed only (full paths)",lambda p:True,short,"")
assert len(used)==230 and no[0]==230
# files of other topics
OWN={"main.py":"A01","core/time_authority.py":"A01","core/market_windows.py":"A01","core/events.py":"A01","core/account_registry.py":"A01","core/config_loader.py":"A02","core/config_snapshotter.py":"A02","core/state_store.py":"A03","core/schema.sql":"A03","core/analytics_schema.sql":"A03","core/db_connect.py":"A03","config/cron_registry.yaml":"A16","deploy/cron/trading-system.cron":"A16","utils/cron_heartbeat.py":"A16","capital/kill_switch.py":"A13","orders/order_placer.py":"A10","orders/order_manager.py":"A10","orders/slippage_recorder.py":"A11","orders/eod_squareoff.py":"A12","orders/order_reconciler.py":"A12","run_tests.py":"A19","orders/cnc_gtt_monitor.py":"A11","orders/sl_breach_monitor.py":"A11"}
def owner(p):
    if p in OWN: return OWN[p]
    for pre,o in (("config/","A02"),("alerts/","A14"),("broker/","A04"),("capital/","A09"),("signals/","A06"),("screening/","A07"),("tests/","A19")):
        if p.startswith(pre): return o
    if p.startswith("scripts/"): return SOWN[p[8:]]
    raise SystemExit("no owner for "+p)
WHY={
"alerts/telegram_notifier.py":"which switch the notifier reads; the page reads another key",
"broker/order_monitor.py":"the number under which an execution record is stored",
"broker/zerodha_adapter.py":"refuses delivery orders while the switch is off; compared with a page",
"capital/fund_manager.py":"rows of the capital ledger that pages and readers use",
"capital/kill_switch.py":"clears an old stop at the start; word of an event",
"capital/position_sizer.py":"the engine's own limit, compared with the pages",
"capital/risk_engine.py":"the engine's own limits, compared with the pages",
"config/cron_registry.yaml":"declared jobs and their marks (critical, monitored)",
"config/scoring_weights.yaml":"the least score; the mode of the V3 gate",
"config/system_config.yaml":"settings that pages and services show",
"core/account_registry.py":"the account label in the evidence records",
"core/config_loader.py":"what a stored copy of the settings holds",
"core/config_snapshotter.py":"when a copy of the settings is stored, and its hash",
"core/events.py":"the number in the fill event",
"core/market_windows.py":"the watchman's window",
"core/schema.sql":"tables, columns and state words that A15's programs read or write",
"core/state_store.py":"the store's own queries, compared with those of A15",
"deploy/cron/trading-system.cron":"the declared times of the jobs; what removes files",
"main.py":"sets up the log, starts the health address, connects the recorder",
"orders/eod_squareoff.py":"word of an event; how a failed close is found",
"orders/order_manager.py":"writes the times and columns that pages read",
"orders/cnc_gtt_monitor.py":"the one word that an exit by a broker trigger (GTT) leaves",
"orders/sl_breach_monitor.py":"the word for the cause of a closure that it stores",
"orders/order_placer.py":"the order path's own test of the spread, compared with a page",
"orders/order_reconciler.py":"makes a logger with a name that LOG routes",
"orders/slippage_recorder.py":"the one writer of the execution table",
"run_tests.py":"which tests the declared run takes",
"screening/entry_gate.py":"what the waiting states of a signal mean",
"screening/secondary_screener.py":"hands decisions to the evidence recorder",
"scripts/db_retention.py":"how long rows are kept",
"scripts/eod_broker_reconcile.py":"writes two comparisons with the broker that the trade review calls missing",
"scripts/fetch_daily_candles.py":"the form in which candle times are stored",
"scripts/forward_shadow_record.py":"the only user of the daily statistics",
"scripts/output_retention.py":"removes log files and outputs",
"scripts/preflight/checks/__init__.py":"the services that the check before the market tests",
"scripts/preflight/checks/engine.py":"reads the health address",
"scripts/preflight/checks/recovery.py":"reads a log file",
"scripts/preflight/checks/services.py":"leaves the watchman out of its test",
"scripts/preflight/checks/signals.py":"reads the counters of the health address",
"scripts/preflight/orchestrator.py":"writes a marker file and a report",
"scripts/reconcile_positions.py":"the one writer of the table behind screen 22",
"signals/signal_processor.py":"hands decisions to the evidence recorder; its counters",
"signals/webhook_receiver.py":"addresses that answer to the dashboard; form of a stored time",
"utils/cron_heartbeat.py":"writes the heartbeat of a job",
}
P2=re.compile(c.P.pattern.replace(",? (",",? \\(?("))
TAG=(("LOGGING_EVIDENCE","CL"),("A15_REPORTS_2","RP"),("MONITORING_AND","SP"),("CONTROL_TOWER","CT"),("FRAME_AND","DB1"),("ROUTES_AND","DB2"),("DASHBOARD_PAGES","DP1"),("DOCUMENTS_TESTS","DP2"))
got=collections.defaultdict(set); where=collections.defaultdict(lambda: collections.defaultdict(set))
EXTRA=[("LOGGING_EVIDENCE","CL-S030","signals/signal_processor.py",[(443,443),(582,612),(1202,1202),(1427,1427),(1663,1663),(1716,1716),(2241,2241),(2319,2319),(2543,2543),(2599,2599)]),("LOGGING_EVIDENCE","CL-S030","screening/secondary_screener.py",[(650,650),(676,692)]),("DOCUMENTS_TESTS","DP-S127","run_tests.py",[(18,18)]),("A15_REPORTS_2","RP-S082","scripts/output_retention.py",[(108,110)])]
docs=collections.defaultdict(set)
for f in sorted(glob.glob(EV+"A15_*.md")):
    tag=next((t for k,t in TAG if k in f),None)
    if not tag: continue
    s="0"
    for l in open(f,encoding="utf-8"):
        m=re.match(r"#{2,3} (\d+(?:\.\d+)?)",l)
        if m: s=m.group(1)
        for m in P2.finditer(l):
            p=c.SH[m.group(1)] if m.group(1) else c.full(m.group(2))
            if p in INFO or p.startswith(("NOTFOUND:","AMBIGUOUS:")): continue
            if tag=="CL" and p=="config/expected_managers.yaml": continue      # CL-S040: the lines named there are lines of ETL
            if "(" in m.group(0): print("in brackets:",tag,s,m.group(0)[:80])
            if p.startswith("docs/") or p in ("PATHS.md","UNPUSHED_LEDGER.md"): docs[p].update(c.rng(m.group(3))); continue
            for r in c.rng(m.group(3)): got[p].add(r)
            where[p][tag].add(s)
        for k,sid,p,rs in EXTRA:
            if k in f and l.startswith("- "+sid+" "):
                assert os.path.basename(p) in l and all(f"L{a}" in l for a,_ in rs),(sid,p); got[p].update(rs); where[p][tag].add(s)
for p,rs in got.items():
    n_=open(R+p,encoding="utf-8").read().count("\n")
    for a,b in rs: assert 1<=a<=b<=n_,(p,a,b,n_)
def join(rs):
    out=[]
    for a,b in sorted(rs):
        if out and a<=out[-1][1]+8: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return ", ".join(f"L{a}" if a==b else f"L{a}-{b}" for a,b in out)
key=lambda x: tuple(int(i) for i in x.split("."))
io=[]
for p in sorted(got):
    assert p in WHY,("no reason",p)
    k=INVS.get(p); wh="; ".join(f"{t} {', '.join(sorted(where[p][t],key=key))}" for _,t in TAG if t in where[p])
    io.append(f"| `{p}`{' ('+k+')' if k else ''} | {open(R+p,encoding='utf-8').read().count(chr(10)):,} | `{TREE[p][1][:8]}` | {owner(p)} | {join(got[p])} | {WHY[p]} | {wh} |")
assert set(WHY)==set(got),(set(WHY)-set(got),set(got)-set(WHY))
# second reading
sr=["| File | Lines read again |","|---|---|"]; full_=[]; tw=collections.Counter(); oth=[]
for l in open(W+"tools/fi/second.txt"):
    if l.startswith("#") or "|" not in l: continue
    k,rg=[x.strip() for x in l.split("|",1)]
    p=c.SH.get(k,k)
    if not rg: continue
    if p not in INFO: oth.append(p); continue          # files of other topics: their lines stand in section 4
    nl=INFO[p]["lines"]; ct=INFO[p]["cat"]
    if rg=="all": full_.append((k,nl)); tw[ct]+=nl; continue
    rr=[tuple(int(x) for x in (r.split("-") if "-" in r else (r,r))) for r in rg.replace(" ","").split(",")]
    for a,b in rr: assert 1<=a<=b<=nl,(k,a,b,nl)
    seen=set(); [seen.update(range(a,b+1)) for a,b in rr]; tw[ct]+=len(seen)
    nm=f"{k} (`{os.path.basename(p)}`" if k!=p else f"`{p[len('ops_dashboard/'):]}`"
    sr.append(f"| {nm}{', ' if k!=p else ' ('}{nl:,} lines) | {', '.join(f'L{a}' if a==b else f'L{a}-{b}' for a,b in rr)} |")
sr.insert(2,f"| whole files | {', '.join(k for k,_ in full_)} |")
a2=tw["FULL READ"]; a3=tw["PAGE/FUNCTIONAL READ"]; a4=sum(tw.values())-a2-a3
second="\n".join(sr)+f"\n\nTogether {a2:,} of the {LN['FULL READ']:,} lines of the first category and {a3:,} of the {LN['PAGE/FUNCTIONAL READ']:,} lines of the pages were read twice; of documents and tests {a4:,} lines. Of the files of other topics (section 4), the schedule, the job registry and MAIN were read again at the cited places."
# intent
D="docs/audit/"
INT=[
("Whole system, several subjects",["docs/SYSTEM_MAP.md","PATHS.md",D+"audit_05jul2026.md",D+"full_system_audit_04july2026.md",D+"audit_b_phase9_ops_phase10_security_16jul2026.md",D+"integrity_audit_2026.md","docs/MASTER_PENDING_01-Aug-2026.md","docs/crash_test_info_04jun2026.md","docs/chatgpt_project_clarification.md","UNPUSHED_LEDGER.md"]),
("Log files",["docs/locked_decisions.yaml","docs/v2_design_spec.md",D+"batch2_done_17jul2026.md","docs/symbol_logging_audit_2026-05-09.md","docs/architectural_audit_2026-06-01.md"]),
("Effect telemetry",[D+"effect_verification_contract_01aug2026.md",D+"effect_telemetry_phaseB_build_01aug2026.md","config/expected_managers.yaml",D+"flip_push_plan_04aug2026.md"]),
("Reports, journal, lists, best and worst prices",["docs/report_data_contract.md","docs/closure_source_contract.md","docs/web_claude/01_module_instructions/module_35_36_preflight_dailyreview.txt","docs/web_claude/01_module_instructions/module_40_daily_review_full_spec.txt","docs/web_claude/01_module_instructions/modules_38_39_40_final.txt",D+"daily_report_redesign_phase0_data_audit_30jun2026.md",D+"daily_report_classification_fix_18jul2026.md",D+"daily_report_ledger_order_25jul2026.md",D+"trade_review_txt_retirement_STOP_25jul2026.md",D+"silent_failure_gaps_2026-07-25.md",D+"batch3_done_17jul2026.md","docs/screened_stocks_csv_workflow.md",D+"mae_mfe_structure_13jul2026.md",D+"true_mfe_13jul2026.md","docs/slippage_intelligence.md","docs/phase_c_cutover_runbook.md"]),
("Control Tower",[D+"mk3_fk_enforcement_25jul2026.md",D+"alert_stream_fixes_26jul2026.md",D+"day_reconstruction_15jul2026.md"]),
("Dashboard",["docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md",D+"q9_gui_state_report_14jul2026.md",D+"opening_capital_double_count_25jul2026.md",D+"capital_snapshot_redirect_25jul2026.md",D+"capital_snapshot_verify_2026-07-25.md",D+"fixture_blindness_investigation_17jul2026.md",D+"approval_final_19aug/INDEX.md",D+"GUI_CLOSURE_PACK_19-Aug-2026.md",D+"GUI_CLOSURE_DECISION_MATRIX_19-Aug-2026.md",D+"GUI_FINAL_CLOSURE_19-Aug-2026.md",D+"GUI_LAYOUT_ASSURANCE_REVIEW_19-Aug-2026.md",D+"VISUAL_APPROVAL_LEDGER_19-Aug-2026.md"]),
("Programs that use a language model",["GEMINI.md",D+"gemini_watchman_alerts_21jul2026.md",D+"queue_items_decidable_25jul2026.md",D+"backup_retention_and_telegram_delivery_22jul2026.md",D+"eod_email_findings_06aug2026.md","docs/06_deployment_guide.md","docs/first_day_live_runbook.md"]),
("Health address, probes, canary, disk, metrics",[D+"liveness_alarm_17jul2026.md",D+"healthcheck_threads_25jul2026.md",D+"s4_boot_outage_17jul2026.md",D+"service_window_configurable_25jul2026.md",D+"monitoring_hardening_15jul2026.md",D+"p1_health_require_hmac_done_17jul2026.md",D+"system_health_audit_15jul2026.md",D+"db_schema_review_15jun2026.md",D+"monday_preboot_readiness_19jul2026.md","docs/monitoring_prevention_checklist.md","docs/expected_alarms.md"]),
("System Manager",[D+"registry_seed_state_split_10aug2026.md",D+"ledger10_deployed_tree_check_03aug2026.md","docs/CONFIG_GUIDE.md"]),
]
def nl(p):
    assert p in TREE,p; return open(R+p,encoding="utf-8",errors="replace").read().count("\n")
intent="\n".join(f"| {s} | "+"; ".join(f"`{p}` ({nl(p):,})" for p in ps)+" |" for s,ps in INT)
nc15=len(subprocess.run(["git","-C",H,"log","--format=%h",B,"--",*LIST],capture_output=True,text=True).stdout.split())
npy=[p for p in LIST if p.endswith(".py")]
tpl=open(W+"tools/fi/fi_tpl.md",encoding="utf-8").read()
for p,rs in docs.items():
    n_=open(R+p,encoding="utf-8").read().count("\n")
    for a,b in rs: assert 1<=a<=b<=n_,(p,a,b,n_)
NW="zero one two three four five six seven eight nine ten eleven twelve".split()
raw=lambda rs: ", ".join(f"L{a}" if a==b else f"L{a}-{b}" for a,b in sorted(rs))
dl="; ".join(f"`{p}` ({raw(docs[p])})" for p in sorted(docs))
for a,b in (("@@L@@",f"{TL:,}"),("@@B@@",f"{sum(v['bytes'] for v in INFO.values()):,}"),("@@NPY@@",str(len(npy))),("@@D@@",f"{sum(INFO[p]['d'] for p in npy):,}"),("@@C@@",str(sum(INFO[p]['k'] for p in npy))),("@@NTREE@@",f"{len(TREE):,}"),("@@CATS@@","\n".join(cats)),("@@LEDGER1@@","\n\n".join(parts1)),("@@LEDGER2@@","\n\n".join(parts2)),("@@NI@@",str(len(io))),("@@IFACE@@","\n".join(io)),("@@NDOC@@",NW[len(docs)]),("@@DOCS@@",dl),("@@SECOND@@",second),("@@INTENT@@",intent),("@@NCOM@@",f"{NCOM:,}"),("@@NC15@@",str(nc15))):
    assert a in tpl,a; tpl=tpl.replace(a,b)
assert "@@" not in tpl
out=EV+"A15_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md"
open(out,"w",encoding="utf-8").write(tpl if tpl.endswith("\n") else tpl+"\n")
print("chars",len(tpl),"lines",tpl.count("\n"),"commits",NCOM,nc15,"other files",len(io),"twice",a2,"docs cited",len(docs))
