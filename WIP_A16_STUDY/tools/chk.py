"""chk.py STUDYDIR LEGACY : statement refs, abbreviation line bounds, template marks."""
import re,sys,glob,os
root,leg=sys.argv[1:3]
AB={"REG":"config/cron_registry.yaml","CRG":"core/cron_registry.py","GEN":"scripts/generate_crontab.py","CRON":"deploy/cron/trading-system.cron","HBT":"utils/cron_heartbeat.py","OFF":"scripts/cron_officer.py","RND":"scripts/cron_report_render.py","DRF":"scripts/check_cron_drift.py","WDG":"scripts/cron_watchdog.py","POST":"deploy/hooks/post-receive","PRE":"deploy/hooks/pre-receive","PCM":"deploy/hooks/pre-commit","WSV":"deploy/systemd/cron-watchdog.service","WTM":"deploy/systemd/cron-watchdog.timer"}
N={k:(sum(1 for _ in open(os.path.join(leg,v),encoding="utf-8",errors="replace")) if os.path.exists(os.path.join(leg,v)) else None) for k,v in AB.items()}
print("missing files",[k for k,v in N.items() if v is None])
files=sorted(glob.glob(root+"/*.md")+glob.glob(root+"/ev/*.md"))
ID=r"(?:DG|HB|OF|SI|HT|SY)-[SUP]\d{2,3}"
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
print("FILES",len(files),"DEFINED",len(defs),"CITED",len(cites),"LINE REFS",lines)
for k,v in defs.items():
    if len(v)>1: print("DUP",k,v)
for k in sorted(cites):
    if k not in defs: print("UNDEF",k,sorted(cites[k])[:4])
