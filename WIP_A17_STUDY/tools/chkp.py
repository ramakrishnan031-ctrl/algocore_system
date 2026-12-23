"""chkp.py STUDYDIR LEGACY RECORDS: files named in backticks exist; line references behind them are in range."""
import re,sys,glob,os,subprocess
root,leg,rec=sys.argv[1:4]
tr=set(subprocess.run(["git","-C","/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot","ls-tree","-r","--name-only","970aabf3"],capture_output=True,text=True).stdout.split("\n"))
base={}
for p in tr: base.setdefault(os.path.basename(p),[]).append(p)
recf={os.path.basename(p):p for p in glob.glob(rec+"/00_EXISTING*/*.md")}
nl={}
def n(p):
    if p not in nl: nl[p]=sum(1 for _ in open(p,encoding="utf-8",errors="replace"))
    return nl[p]
bad=refs=named=0
for f in sorted(glob.glob(root+"/*.md")+glob.glob(root+"/ev/*.md")):
    last=None
    for i,l in enumerate(open(f,encoding="utf-8"),1):
        for m in re.finditer(r"`([\w./-]+\.(?:py|md|yaml|txt|sh|sql|service|timer|html|cron|csv|js))`(?:,? \(?((?:L\d+(?:-\d+)?(?:, |; | and )?)+))?",l):
            p,x=m.group(1),m.group(2)
            if re.match(r"A1[67]_",p) or re.search(r"^/|^PROJ/|\.env",p): continue
            named+=1
            if p in tr: q=os.path.join(leg,p)
            elif "/" not in p and p in recf: q=recf[p]
            elif "/" not in p and len(base.get(p,[]))>=1: q=os.path.join(leg,base[p][0])
            else: print("NO FILE",os.path.basename(f),i,p); bad+=1; continue
            if x:
                for a,b in re.findall(r"L(\d+)(?:-(\d+))?",x):
                    refs+=1
                    if int(b or a)>n(q) or (b and int(b)<int(a)): print("BOUND",os.path.basename(f),i,p,a,b,n(q)); bad+=1
print("PATHS NAMED",named,"LINE REFS",refs,"BAD",bad)
