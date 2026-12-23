"""frag16.py EVIDENCE_DIR LEGACY [GAP]: files, line ranges and statements cited in the DG, HB and OF files (read-only; text only)."""
import re,sys,glob,os,subprocess
AB={"REG":"config/cron_registry.yaml","CRG":"core/cron_registry.py","GEN":"scripts/generate_crontab.py","CRON":"deploy/cron/trading-system.cron","HBT":"utils/cron_heartbeat.py","OFF":"scripts/cron_officer.py","RND":"scripts/cron_report_render.py","DRF":"scripts/check_cron_drift.py","WDG":"scripts/cron_watchdog.py","POST":"deploy/hooks/post-receive","PRE":"deploy/hooks/pre-receive","PCM":"deploy/hooks/pre-commit","WSV":"deploy/systemd/cron-watchdog.service","WTM":"deploy/systemd/cron-watchdog.timer"}
LN=r"L\d+(?:-\d+)?(?:(?:, | and |; | to )L\d+(?:-\d+)?)*"
def targets(leg):
    import yaml
    d={}
    for n,j in yaml.safe_load(open(os.path.join(leg,"config/cron_registry.yaml"),encoding="utf-8"))["jobs"].items():
        m=re.search(r"((?:scripts|ops|reports)/[\w/]+\.py)",j["command"]) or re.search(r"-m ([\w.]+)",j["command"])
        if m: d[n]=m.group(1) if m.group(1).endswith(".py") else m.group(1).replace(".","/")+".py"
    return d
def frags(ev,leg,gap=8):
    tr=set(subprocess.run(["git","-C",leg,"ls-files"],capture_output=True,text=True).stdout.split("\n"))
    base={}
    for p in tr: base.setdefault(os.path.basename(p),[]).append(p)
    T=targets(leg); R={};S={};amb=set()
    def full(p):
        if p in tr: return p
        c=[x for x in base.get(p,[]) if not x.startswith("tests/")]
        if p=="recovery.py": c=[x for x in c if "preflight/checks" in x]
        if len(c)==1: return c[0]
        amb.add((p,tuple(c))); return None
    for k in("DECLARATIONS","GUARDS","OFFICER"):
        f=glob.glob(ev+"/A16_"+k+"*.md"); assert len(f)==1,(k,f); cur=None
        for l in open(f[0],encoding="utf-8"):
            if l.startswith("#"): cur=None
            m=re.match(r"^- ((?:DG|HB|OF)-[SU]\d{2,3})[ :]",l)
            if m: cur=m.group(1)
            elif l.startswith("- "): cur=None
            row=re.match(r"^\| \d+ \| `(\w+)` \| (?:[CTM–]{3}) \|",l)
            hits=[(AB[a],x) for a,x in re.findall(r"\b([A-Z]{3,4}) ("+LN+")",l) if a in AB]
            for p,x in re.findall(r"`([\w./-]+)`,?(?: \(| )("+LN+")",l):
                if "." in p:
                    q=full(p)
                    if q: hits.append((q,x))
            who=cur
            if row:
                who="HB, section 6"; t=T.get(row.group(1)); rest=re.sub(r"\b[A-Z]{3,4} "+LN,"",l); rest=re.sub(r"`[\w./-]+\.py` "+LN,"",rest)
                for x in re.findall(LN,rest):
                    if t: hits.append((t,x))
                if t: hits.append((t,""))
            for p in re.findall(r"`([\w./-]+/[\w.-]+)`",l):
                if p in tr: hits.append((p,""))
            for p,x in hits:
                S.setdefault(p,[])
                if who and who not in S[p]: S[p].append(who)
                for a,b in re.findall(r"L(\d+)(?:-(\d+))?",x): R.setdefault(p,[]).append((int(a),int(b or a)))
    M={}
    for p in S:
        out=[]
        for a,b in sorted(R.get(p,[])):
            if out and a<=out[-1][1]+gap: out[-1][1]=max(out[-1][1],b)
            else: out.append([a,b])
        M[p]=", ".join(f"L{a}-{b}" if b>a else f"L{a}" for a,b in out)
    return M,S,amb,T
if __name__=="__main__":
    M,S,amb,T=frags(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 8)
    for p in sorted(M): print(p,"|",M[p][:200],"|",", ".join(S[p]))
    print("AMBIGUOUS",amb); print(len(set(T.values())),"targets")
