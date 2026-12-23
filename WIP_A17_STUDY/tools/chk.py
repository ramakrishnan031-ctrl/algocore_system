"""chk.py STUDYDIR LEGACY : statement refs, abbreviation line bounds, template marks."""
import re,sys,glob,os
root,leg=sys.argv[1:3]
AB={"TSV":"deploy/systemd/trading-system.service","TKV":"deploy/systemd/token-watcher.service","SEV":"deploy/systemd/security-watcher.service","CWS":"deploy/systemd/cron-watchdog.service","CWT":"deploy/systemd/cron-watchdog.timer","INS":"deploy/install_vm_services.sh","LRT":"deploy/logrotate/trading-system","UPT":"deploy/setup_uptimerobot.md","POST":"deploy/hooks/post-receive","PRE":"deploy/hooks/pre-receive","PCM":"deploy/hooks/pre-commit","MHG":"deploy/hooks/market_hours_guard.sh","SSC":"deploy/hooks/secret_scan.py","CGD":"deploy/security/bin/copy-guard","RQC":"deploy/security/bin/request-copy","ICP":"deploy/security/install_copy_protection.sh","JAIL":"deploy/security/jail.local","SSHD":"deploy/security/sshd_config.d/99-trading-security.conf","AUD":"deploy/security/trading-security.rules","SMN":"scripts/security_monitor.py","CPG":"scripts/copy_gate.py","RCP":"scripts/request_copy.py","ASK":"scripts/approve_ssh_keys.py","DAS":"scripts/deploy_assert.py","DPF":"scripts/deploy_preflight.py","DEP":"DEPLOYMENT.md","REQ":"requirements.txt","RQD":"requirements-dev.txt","TCS":"deploy/tools/claude/.claude/settings.json","TCA":"deploy/tools/claude/AGENTS.md","TRD":"deploy/tools/claude/README.md","SMAP":"docs/SYSTEM_MAP.md"}
N={k:(sum(1 for _ in open(os.path.join(leg,v),encoding="utf-8",errors="replace")) if os.path.exists(os.path.join(leg,v)) else None) for k,v in AB.items()}
print("missing files",[k for k,v in N.items() if v is None])
files=sorted(glob.glob(root+"/*.md")+glob.glob(root+"/ev/*.md"))
ID=r"(?:UL|HD|SG|DK|FI|PI)-[SUP]\d{2,3}"
defs={};cites={};uses={};lines=0
for f in files:
    b=os.path.basename(f)
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        m=re.match(r"^- ("+ID+r")[ :]",l)
        if m and "/ev/" in f: defs.setdefault(m.group(1),[]).append(b+":%d"%n)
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
    # backtick paths with line ranges
    T=open(f,encoding="utf-8").read()
    for m in re.finditer(r"`([\w./-]+\.\w+|PATHS\.md)`,? \(?((?:L\d+(?:-\d+)?(?:, | and |; )?)+)",T):
        q=os.path.join(leg,m.group(1))
        if not os.path.exists(q): 
            if "/" in m.group(1): print("NOPATH",b,m.group(1))
            continue
        nn=sum(1 for _ in open(q,encoding="utf-8",errors="replace"))
        for x in re.findall(r"L(\d+)(?:-(\d+))?",m.group(2)):
            lines+=1
            if int(x[1] or x[0])>nn or int(x[1] or x[0])<int(x[0]): print("BOUND",b,m.group(1),x,nn)
print("FILES",len(files),"DEFINED",len(defs),"CITED",len(cites),"LINE REFS",lines)
for k,v in defs.items():
    if len(v)>1: print("DUP",k,v)
for k in sorted(cites):
    if k not in defs: print("UNDEF",k,sorted(cites[k])[:4])
