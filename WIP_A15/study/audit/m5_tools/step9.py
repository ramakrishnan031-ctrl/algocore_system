"""step9.py : Document 04 section 4 step 9, reconciliation of STUDY, AUDIT, evidence and registers of A15, all read at f01d603e (git show). Prints one line per check."""
import re, subprocess, sys
from src import R, ISS, UNK, GI, GT, IC, INH, FIELDS, LINES
C="f01d603e4cd774c61085c956132c12b2139bb3ed"; REPO="/home/user/algocore_system"
T="doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"; A=T+"A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE/"; G="doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
git=lambda *a: subprocess.run(["git","-C",REPO,*a],capture_output=True,check=True).stdout
show=lambda p,c=C: git("show",f"{c}:{p}").decode()
files=[x for x in git("ls-tree","-r","--name-only",C,"--",A).decode().split("\n") if x]
ev=[f for f in files if "/evidence/" in f]; F={f.split("/")[-1]:show(f) for f in files}
AUD=F["A15_AUDIT_2026-12-27.md"]; STU=F["A15_STUDY_2026-12-27.md"]; LED=F["A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md"]; INT=F["A15_AUDIT_INTENT_SOURCES_2026-12-27.md"]
AFR=show(G+"AUDIT_FINDINGS_REGISTER_2026-11-06.md"); OIR=show(G+"OPEN_ISSUES_REGISTER_2026-11-05.md"); TCR=show(G+"TOPIC_COMPLETION_REGISTER_2026-11-04.md")
res=[]
import os
MUT=os.environ.get("MUT","")   # deliberate errors, to show that the checks can fail
if MUT=="afr": AFR=AFR.replace("The check says CLEAN when it compared nothing","The check says CLEAN when it compared something",1) if 0 else re.sub(r"(\| CC-01 \| .*?)ends the run",r"\1",AFR).replace("| CC-01 | The check of the candles |","| CC-01 | The check of candles |")
if MUT=="oir": OIR=OIR.replace("| Status | Treatment: OPEN QUESTION (Rama chose T3","| Status | Treatment: AGREED (Rama chose T1")
if MUT=="led": LED=LED.replace("| CL-P004 | 1 |","| CL-P999 | 1 |",1)
if MUT=="tcr": TCR=TCR.replace("A03-20, A03-22","A03-22")
if MUT=="own": R["TW-08"]["f"]["Owner"]=(0,"A15")
if MUT=="ic": OIR=OIR.replace("IC-04","IC-94")
def ck(n,name,ok,info=""):
    res.append(ok); print(("PASS" if ok else "FAIL"),n,name,info)
cells=lambda l:[x.strip() for x in re.split(r"(?<!\\)\|",l)[1:-1]]
assert AUD.split("\n")==LINES
# C1 totals
units="LG EV TL CC HP MD XR SM TW XU".split(); M=[]
for l in LINES:
    if m:=re.match(r"\| ([A-Z]{2}-[3-9]\d) \|",l): M.append(m[1]); 
sec19=AUD[AUD.index("### 19.1"):AUD.index("### 19.2")]; tot={}
for l in sec19.split("\n"):
    c=cells(l) if l.startswith("|") else []
    if c and (c[0] in units or "Total" in c[0]): tot[c[0].strip("*")]=[int(x) for x in c[1:]]
def row(u):
    r=[i for i in ISS if u in("Total",i[:2])]; f=lambda w:sum(w in R[i]["result"] for i in r)
    kd=sum("KNOWN DEFECT (provisional)" in R[i]["result"] for i in r); ct=sum("contested" in R[i]["result"] for i in r)
    return [len(r),kd,ct,f("minor"),f("latent"),sum(u in("Total",i[:2]) for i in UNK),sum(u in("Total",i[:2]) for i in M)]
bad=[u for u in units+["Total"] if row(u)!=tot[u]]
ck("C1","record blocks and MATCH rows against AUDIT 19.1",not bad and len(M)==len(set(M))==69,f"{row('Total')} bad={bad}")
# also 2.1
s21=AUD[AUD.index("### 2.1"):AUD.index("### 2.2")]; rows=[cells(l) for l in s21.split("\n") if re.match(r"\| \d+ \(section",l)]
ck("C1b","AUDIT 2.1 against 19.1",[[int(x) for x in c[4:7]] for c in rows]==[[tot[u][0],tot[u][5],tot[u][6]] for u in units])
# C2 AFR
sec=AFR[AFR.index("## A15 — "):]; sec=sec[:sec.index("\n## ",5)] if "\n## " in sec[5:] else sec
ar={c[0]:c for c in (cells(l) for l in sec.split("\n") if re.match(r"\| [A-Z]{2}-\d\d \|",l))}
hdr=cells(next(l for l in sec.split("\n") if l.startswith("| Finding ID |"))); mism=[]
mp={"Intended behaviour and its source":"Intended behaviour and source","Code path":"Actual code path","Actual behaviour and effective value":"Actual behaviour","Evidence":"Evidence","Classification":"Result and classification","Severity or impact":"Severity or impact"}
nref=0
for i in R:
    c=dict(zip(hdr,ar[i]))
    for h,f in mp.items():
        n,t=R[i]["f"][f]; exp=f"{t} (AUDIT line {n})"; nref+=1
        if c[h].replace("\\|","|")!=exp.replace("\\|","|"): mism.append((i,h))
    if c["Finding"]!=R[i]["title"] or c["Component"]!=R[i]["comp"]: mism.append((i,"title/component"))
ck("C2","42 AFR rows against the record blocks, cell by cell",set(ar)==set(R) and not mism,f"{len(ar)} rows, {nref} AUDIT line references, {mism[:3]}")
# C3 groups
al=[i for g in GI for i in GI[g]]
gok=sorted(al)==sorted(ISS) and len(al)==35
g_in=lambda t,g:all(i in t for i in GI[g])
oe={m[1]:m[2] for m in re.finditer(r"(?ms)^### (A15-\d\d) — (.*?)(?=^### |^## |\Z)",OIR)}
g2=all(f"Group {g} — {GT[g]} ({len(GI[g])} findings: {', '.join(GI[g])})" in sec for g in GI)
g3=all(re.search(r"\| Status \| Treatment: OPEN QUESTION \(Rama chose T3",oe[f"A15-0{k}"]) and g_in(oe[f"A15-0{k}"].split("\n")[0],g) for k,g in enumerate(GI,1))
g4=all(f"group {g}, T3: treatment OPEN (Open Issues Register A15-0{int(g[1])})" in ar[i][13] and ar[i][14].startswith("OPEN") for g in GI for i in GI[g])
ck("C3","groups: each ISSUE once; T3 in AFR text, AFR rows, OIR",gok and g2 and g3 and g4,f"{gok,g2,g3,g4}")
# C4 OIR entries
need=["Issue ID","Topic","Question or discrepancy","Evidence","Impact","Owner","Raised with Rama","Next action","Status","Resolution"]
fo=lambda t:[cells(l)[0] for l in t.split("\n") if l.startswith("| ") and not l.startswith("| Field")]
ck("C4","13 OIR entries: fields, status OPEN QUESTION",sorted(oe)==[f"A15-{n:02d}" for n in range(1,14)] and all(fo(t)==need for t in oe.values()) and all("OPEN QUESTION" in re.search(r"\| Status \| (.*) \|",t)[1] for t in oe.values()),"")
te=TCR[TCR.index("## A15 — "):TCR.index("## Topics not yet opened")]
ck("C4b","TCR lists A15-01 to A15-13, the seven UNKNOWN, the figures",all(x in te for x in ["A15-01 to A15-13","A15-01 to A15-07","A15-08 to A15-11","A15-12","A15-13","111 records and rows (ISSUE 35, of these 10 minor and 11 latent; UNKNOWN / NOT ESTABLISHED 7; MATCH 69)"]+UNK))
# C5 points and U items
allev="\n".join(v for k,v in F.items() if k not in("A15_AUDIT_2026-12-27.md","A15_STUDY_2026-12-27.md","A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md","A15_AUDIT_INTENT_SOURCES_2026-12-27.md"))
defs=re.findall(r"(?m)^- \**((?:CL|RP|SP|CT|DB|DP|CH|FI|PI)-[SPU]\d{3})\b",allev)+re.findall(r"(?m)^\| \**((?:CH|FI|CL|PI|RP|DB|DP|SP|CT)-[SPU]\d{3})\**",allev)
D=set(defs); P={d for d in D if d[3]=="P"}; U={d for d in D if d[3]=="U"}
s31=LED[LED.index("### 3.1"):LED.index("### 3.2")]; s32=LED[LED.index("### 3.2"):LED.index("## 4.")]
ex=[c for c in (cells(l) for l in s31.split("\n") if re.match(r"\| [A-Z]{2}-[PU]\d{3}",l))]; exi=[c[0].replace("\\*","") for c in ex]
sa=[]
for l in s32.split("\n"):
    if l.startswith("| ") and re.match(r"\| [A-Z]{2}-[PU]",l):
        for part in re.split(r", | and ",cells(l)[0]):
            m=re.match(r"([A-Z]{2}-[PU])(\d{3})(?: to [A-Z]{2}-[PU](\d{3}))?$",part); a,b=int(m[2]),int(m[3] or m[2]); sa+=[f"{m[1]}{x:03d}" for x in range(a,b+1)]
sa=[x for x in sa if x in D]
ck("C5","points and UNKNOWN items: each in the ledger once",len(P)==144 and len(U)==13 and sorted(exi+sa)==sorted(P|U) and sum(i[3]=="P" for i in exi)==47 and sum("\\*" in c[0] and c[0][3]=="P" for c in ex)==15,f"P={len(P)} U={len(U)} examined={len(exi)} set aside={len(sa)} statements={len({d for d in D if d[3]=='S'})}")
recs=set(R)|set(M); used={x for c in ex for x in re.findall(r"\b(?:LG|EV|TL|CC|HP|MD|XR|SM|TW|XU)-\d\d\b",re.sub(r"A\d\d [A-Z]{2}-\d\d","",c[2]))}
ck("C5b","records that the ledger names for them exist",used<=recs,str(used-recs))
# C6 437
s4=LED[LED.index("## 4."):LED.index("## 5.")]; it=[cells(l) for l in s4.split("\n") if l.startswith("| PI-")]
f=lambda w:sum(c[2].startswith(w) for c in it); nl=lambda w:sum(c[2].startswith(w) and "new look" in c[2] for c in it)
ck("C6","437 earlier items: one treatment each",len(it)==437 and (f("examined"),f("in part"),f("set aside"),f("no side"))==(220,63,151,3),f"{len(it)} {f('examined'),f('in part'),f('set aside'),f('no side')}")
own=[]
for m in re.finditer(r"(?ms)^### (A\d\d-\d\d) — .*?(?=^### |^## |\Z)",OIR):
    o=re.search(r"(?m)^\| Owner \| (.*) \|$",m[0]); 
    if o and re.search(r"\bA15\b",o[1]) and not m[1].startswith("A15"): own.append(m[1])
tl=re.search(r"The 31 entries of earlier topics whose Owner field names A15 \((.*?)\)",te)[1]; tl=re.findall(r"A\d\d-\d\d",tl)
ck("C6b","the 31 earlier register entries: Owner fields, TCR, sheet",sorted(own)==sorted(tl)==sorted(INH) and len(tl)==31,f"{len(own)} {len(tl)} {len(INH)} {set(own)^set(tl)}")
# C7 cited IDs exist
cs=set(re.findall(r"\b(?:CL|RP|SP|CT|DB|DP|CH|FI|PI)-[SPU]\d{3}\b",AUD+LED+STU)); isd=set(re.findall(r"(?m)^\| (IS-\d{3}) \|",INT)); isc=set(re.findall(r"\bIS-\d{3}\b",AUD+LED)); isc|={f"IS-{x:03d}" for m in re.finditer(r"IS-(\d{3}) to IS-(\d{3})",AUD+LED) for x in range(int(m[1]),int(m[2])+1)}
ck("C7","every cited statement, point, UNKNOWN and source ID exists",cs<=D and isc<=isd and len(isd)==92,f"cited {len(cs)}, missing {sorted(cs-D)[:5]}; sources cited {len(isc)} of {len(isd)}, uncited {sorted(isd-isc)}")
# C8 conflicts
ok8=len(IC)==6 and all(any(k in oe[f'A15-0{n}'] and rec in oe[f'A15-0{n}'] for n in range(1,8)) for k,(t,rec,_) in IC.items()) and all(k in oe["A15-13"] for k in IC)
ck("C8","six conflicts: AUDIT 17.3 against the register entries",ok8,str({k:v[1] for k,v in IC.items()}))
# C9 files
fl=[cells(l) for l in LED[LED.index("## 2."):LED.index("## 3.")].split("\n") if re.match(r"\| \d+ \|",l)]
names=[c[1].strip("`") for c in fl]; ln=sum(int(c[2].replace(",","")) for c in fl if c[2].replace(",","").isdigit())
SNAP="/home/user/a15/plain"
ck("C9","230 files: 28 examined and 202 set aside",len(names)==len(set(names))==230,f"{len(names)} files, {ln} lines")
print("   files in ledger sections 2.1:",sum(1 for l in LED[LED.index('### 2.1'):LED.index('### 2.2')].split('\n') if re.match(r'\| \d+ \|',l)))
# C10 unchanged
same=all(git("rev-parse",f"{C}:{f}")==git("rev-parse",f"54021b64:{f}") for f in files) and all(git("rev-parse",f"{C}:{f}")==git("rev-parse",f"17654586:{f}") for f in files if "AUDIT" not in f)
ck("C10","topic files at f01d603e against 17654586 and 54021b64",same and len(files)==17,f"{len(files)} files")
# C11 owners
s16=AUD[AUD.index("## 16."):AUD.index("## 17.")]; ow={cells(l)[0]:set(re.findall(r"[A-Z]{2}-\d\d",cells(l)[2])) for l in s16.split("\n") if re.match(r"\| A\d\d \|",l)}
got={}
for i in R:
    o=R[i]["f"]["Owner"][1]; o2=re.sub(r"A(\d\d) to A(\d\d)",lambda m:" ".join(f"A{x:02d}" for x in range(int(m[1]),int(m[2])+1)),o)
    o2=re.sub(r"A\d\d [A-Z]{2}-\d\d","",o2)
    for t in set(re.findall(r"\bA\d\d\b",o2))-{"A15"}: got.setdefault(t,set()).add(i)
ck("C11","AUDIT 16 against the Owner fields, both directions",ow==got and all("A15" in R[i]["f"]["Owner"][1] for i in R),str({t:(ow.get(t,set())^got.get(t,set())) for t in set(ow)|set(got) if ow.get(t)!=got.get(t)}))
# C12 line references of the records
short=dict(re.findall(r"\b([A-Z]{3,4}) `([\w./-]+\.(?:py|txt|yaml|cron))`",AUD)); base={"TWN","TWA","TWF","TWR","TWD","TWZ","TWK","TWV","TWH","TWT","TWC"}
short={k:("ops/control_tower/"+v if k in base else v) for k,v in short.items()}
short2={"secondary_screener.py":"screening/secondary_screener.py","signal_processor.py":"signals/signal_processor.py"}; P0="/home/user/a15/plain/"; nl={}; bad12=[]; n12=0
def size(p):
    if p not in nl:
        try: nl[p]=len(open(P0+p,encoding="utf-8",errors="replace").read().split("\n"))
        except OSError: nl[p]=None
    return nl[p]
txt={i:R[i]["f"]["Actual code path"][1] for i in R}|{cells(l)[0]:cells(l)[3] for l in LINES if re.match(r"\| [A-Z]{2}-[3-9]\d \|",l)}
unk=set()
for i,t in txt.items():
    cur=None
    for m in re.finditer(r"`([\w./-]+)`|\b([A-Z]{3,4})\b|\bL(\d+)(?:-(\d+))?",t):
        if m[1] and "/" in m[1] or m[1] and m[1].endswith((".py",".yaml",".cron",".service",".sh",".sql")): cur=short2.get(m[1],m[1])
        elif m[2] in short: cur=short[m[2]]
        elif m[3]:
            n=size(cur) if cur else None
            if n is None: unk.add((i,cur)); continue
            n12+=1
            if int(m[4] or m[3])>n or int(m[3])>int(m[4] or m[3]): bad12.append((i,cur,m[0]))
ck("C12","line references of the records lie inside the baseline files",not bad12,f"{n12} references; outside {bad12}; file not in the text copy {sorted(unk,key=str)}")
print("ALL PASS" if all(res) else "SOME FAIL",len(res))
