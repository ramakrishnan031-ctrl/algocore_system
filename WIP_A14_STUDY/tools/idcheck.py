"""Every statement ID cited in the A14 files must exist, and every ID must be defined once."""
import re,glob,os,sys
W="/home/user/a14/study"; EV=W+"/ev/"; RT=os.path.join(W,"root","")
files=sorted(glob.glob(EV+"*.md"))+sorted(glob.glob(RT+"*.md"))
PFX={"SEND_PATH":"NS","CRITICAL_FILES":"SW","CRON_ALERTS":"CM","ALERT_CALL":"CS","STORED":"SR","SOURCE_FILE":"FI","PRIOR":"PI","STUDY":"ST"}
def pfx(p):
    b=os.path.basename(p)
    for k,v in PFX.items():
        if k in b: return v
defs={}; cites={}
for p in files:
    me=pfx(p); t=open(p,encoding="utf-8").read().split("\n")
    for n,l in enumerate(t,1):
        m=re.match(r"\s*(?:[-*]\s+)?(?:\*\*)?((?:NS|SW|CM|CS|SR|FI|PI|ST)-[SUPQ]\d{2,3})\b",l)
        if m and m.group(1).startswith(me+"-"):
            defs.setdefault(m.group(1),[]).append((os.path.basename(p)[4:20],n))
        for c in re.findall(r"\b((?:NS|SW|CM|CS|SR|FI|PI|ST)-[SUPQ]\d{2,3})\b",l):
            cites.setdefault(c,[]).append((os.path.basename(p)[4:20],n))
bad=[(c,v[:3]) for c,v in cites.items() if c not in defs]
dup=[(c,v) for c,v in defs.items() if len(v)>1]
print("files",len(files),"ids defined",len(defs),"ids cited",len(cites),"undefined",len(bad),"defined twice",len(dup))
for b in bad: print("UNDEF",b)
for d in dup: print("DUP",d)
# ranges such as S020-S028
import itertools
for p in files:
    me=pfx(p); 
    ids=[c for c in defs if c.startswith(me+"-")]
    print(me,len(ids),"S",len([i for i in ids if "-S" in i]),"U",len([i for i in ids if "-U" in i]),"P",len([i for i in ids if "-P" in i]), os.path.basename(p), len(open(p,encoding='utf-8').read()))
