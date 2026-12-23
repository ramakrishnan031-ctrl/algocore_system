"""chk.py STUDYDIR LEGACY : statement refs, abbreviation line bounds, template marks."""
import re,sys,glob,os
root,leg=sys.argv[1:3]
AB={"MSQ":"orders/mis_autosquareoff.py","FEE":"orders/full_entry_engine.py","OMGR":"orders/order_manager.py","FXT":"core/effect_telemetry.py","MIG":"core/migrations.py","OPL":"orders/order_protocol_limit.py","PS":"capital/position_sizer.py","ET":"signals/entry_throttle.py","EG":"screening/entry_gate.py","GTT":"orders/cnc_gtt.py","CTL":"strategies/control.py","MBL":"core/mis_blocklist.py","SCR":"screening/secondary_screener.py","INV":"capital/invariant.py","KS":"capital/kill_switch.py","MAIN":"main.py","SU":"utils/startup_checks.py","RSH":"deploy/resume.sh","CKS":"scripts/clear_kill_switch.py","PH":"broker/position_helpers.py","CON":"core/constants.py","EVT":"core/events.py","EXC":"core/exceptions.py","SS":"core/state_store.py","SCH":"core/schema.sql","CFG":"config/system_config.yaml","ZA":"broker/zerodha_adapter.py","RL":"broker/rate_limiter.py","OP":"orders/order_placer.py","ORC":"orders/order_reconciler.py","EOD":"orders/eod_squareoff.py","TRM":"orders/tgt_retry_manager.py","SP":"signals/signal_processor.py","WHR":"signals/webhook_receiver.py","RE":"capital/risk_engine.py","SM":"scripts/system_manager.py","OM":"broker/order_monitor.py","TM":"broker/token_monitor.py","TA":"core/time_authority.py","CSP":"broker/clock_skew_probe.py","LF":"data/live_feed.py","FM":"capital/fund_manager.py","DH":"capital/drift_handler.py","SG":"capital/strategy_governor.py","CGM":"orders/cnc_gtt_monitor.py","RPL":"scripts/reconcile_pnl.py","BL":"config/broker_limits.yaml","CL":"core/config_loader.py","TW":"deploy/token_watcher.sh","UNIT":"deploy/systemd/trading-system.service","LP":"scripts/liveness_probe.py","HS":"scripts/healthcheck_server.py","PFS":"scripts/preflight/checks/state.py","PFA":"scripts/preflight/autofix.py","DR":"reports/daily_report.py"}
N={k:(sum(1 for _ in open(os.path.join(leg,v),encoding="utf-8",errors="replace")) if os.path.exists(os.path.join(leg,v)) else None) for k,v in AB.items()}
print("missing files",[k for k,v in N.items() if v is None])
files=sorted(glob.glob(root+"/*.md")+glob.glob(root+"/evidence/*.md"))
ID=r"(?:KW|TB|RR|IV|IH|SY)-[SUP]\d{2,3}"
defs={};cites={};uses={};lines=0
for f in files:
    b=os.path.basename(f)
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        m=re.match(r"^- ("+ID+r")[ :]",l)
        if m and "/evidence/" in f: defs.setdefault(m.group(1),[]).append(b+":%d"%n)
        for c in re.findall(ID,l): cites.setdefault(c,set()).add(b+":%d"%n)
        for m in re.finditer(r"\b([A-Z]{2,4}) (L\d+(?:-\d+)?(?:(?:, |; | and )L\d+(?:-\d+)?)*)",l):
            a=m.group(1)
            if a not in AB:
                if a not in("AFR","OIR","DR","CTI","TCR"): print("ABBR?",b,n,m.group(0)[:50])
                continue
            uses[a]=uses.get(a,0)+1
            for x in re.findall(r"L(\d+)(?:-(\d+))?",m.group(2)):
                lines+=1; s=int(x[0]); e=int(x[1] or s)
                if e<s or e>(N[a] or 0): print("BOUND",b,n,a,x)
        if re.search(r"\{\{|\}\}|\{[a-z_]+\}|TODO|XXX",l): print("MARK",b,n,l[:80])
print("FILES",len(files),"DEFINED",len(defs),"CITED",len(cites),"LINE REFS",lines)
for k,v in defs.items():
    if len(v)>1: print("DUP",k,v)
for k in sorted(cites):
    if k not in defs: print("UNDEF",k,sorted(cites[k])[:4])
