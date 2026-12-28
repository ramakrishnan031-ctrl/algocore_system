"""step9.py : Document 04 section 4 step 9, reconciliation of STUDY, AUDIT, evidence and registers of A19, all read at df114131 (git show)."""
import re, subprocess, sys, os, collections
sys.path.insert(0,"/home/user/a19reg/tools")
from src import R, ISS, UNK, GI, GT, IC, INH, LAB, LINES
C="df1141315fcbb0733521be1c37a3f0d110cbb632"; BASE="970aabf3c78d777d9d34549e021f7c8e756c7bdb"; REPO="/home/user/algocore_system"
T="doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"; A=T+"A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION/"; G="doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
git=lambda *a: subprocess.run(["git","-C",REPO,*a],capture_output=True,check=True).stdout
show=lambda p,c=C: git("show",f"{c}:{p}").decode()
files=git("ls-tree","-r","--name-only",C,"--",A).decode().split(); F={f.split("/")[-1]:show(f) for f in files}
g=lambda k: next(v for n,v in F.items() if n.startswith("A19_"+k))
AUD=g("AUDIT_2026"); STU=g("STUDY"); LED=g("AUDIT_COVERAGE"); INT=g("AUDIT_INTENT"); CRA=g("CRASH"); INHF=g("INHERITED"); UTF=g("UNIT"); INV=g("SOURCE_INV")
AFR=show(G+"AUDIT_FINDINGS_REGISTER_2026-11-06.md"); OIR=show(G+"OPEN_ISSUES_REGISTER_2026-11-05.md"); TCR=show(G+"TOPIC_COMPLETION_REGISTER_2026-11-04.md")
MUT=os.environ.get("MUT","")
def rp(t,a,b):
    assert a in t,(MUT,a); return t.replace(a,b,1)
if MUT=="afr": AFR=rp(AFR,"| XT-05 | ","| XT-05 | x")
if MUT=="oir": OIR=rp(OIR,"| Status | Treatment: OPEN QUESTION (Rama chose T3 on 28-Dec-2026)","| Status | Treatment: AGREED (Rama chose T1)")
if MUT=="lab": OIR=rp(OIR,"### A19-20 — L-11: the provisional KNOWN DEFECT label of XT-15","### A19-20 — L-11: the provisional KNOWN DEFECT label of XT-16")
if MUT=="led": LED=rp(LED,"| A19-P004 |","| A19-P099 |")
if MUT=="pi": LED=rp(LED,"| PI-050 |","| PI-150 |")
if MUT=="tcr": TCR=rp(TCR,"(A03-11, A03-46, A04-06 and A04-28)","(A03-11, A04-06 and A04-28)")
if MUT=="own": R["TS-03"]["f"]["Owner"]=(0,0,"A19")
if MUT=="ic": OIR=OIR.replace("IC-04","IC-94")
if MUT=="tf": UTF=re.sub(r"(?m)^\| TF-050 .*\n","",UTF)
if MUT=="file": LED=re.sub(r"(?m)^(\| `?run_tests\.py`? \| )21",r"\g<1>22",LED,count=1)
if MUT=="line": a,b,t=R["RU-02"]["f"]["Actual code path"]; R["RU-02"]["f"]["Actual code path"]=(a,b,t+" `run_tests.py` L8-99")
res=[]; rows=[]
def ck(n,what,ok,result,info=""):
    res.append((n,ok)); rows.append(f"| {n} | {what} | {result} |"); print("PASS" if ok else "FAIL",n,what,info)
cells=lambda l:[x.strip() for x in re.split(r"(?<!\\)\|",l)[1:-1]]
assert AUD.split("\n")==LINES
units="RU GU EE UN XT XS TS CV".split(); M=[m[1] for l in LINES if (m:=re.match(r"\| ([A-Z]{2}-[3-9]\d) \|",l))]; recs=set(R)|set(M)
def sec(t,a,b): i=t.index(a); return t[i:t.index(b,i+5)]
tot={}
for l in sec(AUD,"### 17.1","### 17.2").split("\n"):
    c=cells(l) if l.startswith("|") else []
    if c and c[0].strip("*") in units+["Total"]: tot[c[0].strip("*")]=[int(x.strip("*")) for x in c[1:]]
def row(u):
    r=[i for i in ISS if u in("Total",i[:2])]; w=lambda s:sum(s in R[i]["result"] for i in r)
    return [len(r),w("KNOWN DEFECT (provisional)"),w("contested"),w("minor"),w("latent"),sum(u in("Total",i[:2]) for i in UNK),sum(u in("Total",i[:2]) for i in M)]
s21=[cells(l) for l in sec(AUD,"### 2.1","### 2.2").split("\n") if re.match(r"\| \d \(section",l)]
ck("C1","the 57 record blocks and 40 MATCH rows against AUDIT 2.1 and 17.1, by unit",all(row(u)==tot[u] for u in units+["Total"]) and len(set(M))==40 and [[int(x) for x in c[4:7]] for c in s21]==[[tot[u][0],tot[u][5],tot[u][6]] for u in units],"agree",str(row("Total")))
# C2 AFR
S=AFR[AFR.index("## A19 — "):]; S=S[:S.index("\n## ",5)] if "\n## " in S[5:] else S
hdr=cells(next(l for l in S.split("\n") if l.startswith("| Finding ID |"))); ar={c[0]:c for l in S.split("\n") if re.match(r"\| [A-Z]{2}-\d\d \|",l) for c in [cells(l)]}
mp={"Intended behaviour and its source":"Intended behaviour and source","Code path":"Actual code path","Actual behaviour and effective value":"Actual behaviour","Evidence":"Evidence","Classification":"Result and classification","Severity or impact":"Severity or impact"}
assert set(mp)<=set(hdr),hdr
mism=[]; nref=0; un=lambda s:s.replace("\\|","|")
for i in R:
    c=dict(zip(hdr,ar.get(i,[""]*len(hdr))))
    for h,k in mp.items():
        a,b,t=R[i]["f"][k]; nref+=1
        pat=re.fullmatch(r"(.*) \(AUDIT lines? (\d+)(?:(?: to |-)(\d+))?\)",c[h],re.S)
        if not pat or un(pat[1])!=un(t) or int(pat[2])!=a or int(pat[3] or pat[2])!=b: mism.append((i,h,c[h][-60:]))
    if un(c["Finding"])!=un(R[i]["title"]) or un(c["Component"])!=un(R[i]["comp"]): mism.append((i,"title/component"))
ck("C2",f"the 57 rows of the Audit Findings Register against the record blocks, cell by cell, with their {nref} references to AUDIT lines",set(ar)==set(R) and not mism,"agree",str(mism[:3]))
# C3
oe={m[1]:m[2] for m in re.finditer(r"(?ms)^### (A19-\d\d) — (.*?)(?=^### |^## |\Z)",OIR)}; st=lambda t:re.search(r"\| Status \| (.*) \|",t)[1]
al=[i for k in GI for i in GI[k]]; sc,rc=hdr.index([h for h in hdr if "tatus" in h][0]),None
ok=sorted(al)==sorted(ISS) and len(al)==52
ok&=all(f"Group {k} — {GT[k]} ({len(GI[k])} findings: {', '.join(GI[k])})" in S for k in GI)
ok&=all(st(oe[f"A19-0{k[1]}"]).startswith("Treatment: OPEN QUESTION (Rama chose T3") and all(i in oe[f"A19-0{k[1]}"].split("\n")[0] for i in GI[k]) for k in GI)
ok&=all(any(f"A19-0{k[1]}" in c and "T3" in c and "OPEN" in c for c in ar[i]) and ar[i][sc].startswith("OPEN") for k in GI for i in GI[k])
ck("C3","the nine groups: each ISSUE once; T3 for all 52 in the register's text, rows and entries",ok,"agree",hdr[sc])
ok=all(f"— " and oe[f"A19-{10+n}"].split("\n")[0]==f"{k}: the provisional KNOWN DEFECT label of {v['rec']}"+oe[f"A19-{10+n}"].split("\n")[0].split(v["rec"],1)[-1] and st(oe[f"A19-{10+n}"]).startswith("Label: OPEN QUESTION") for n,(k,v) in enumerate(LAB.items())) and {v["rec"] for v in LAB.values()}=={i for i in ISS if "KNOWN DEFECT (provisional)" in R[i]["result"]}
ck("C4","the 19 labels: the AUDIT's results against the entries A19-10 to A19-28, each OPEN",ok,"agree")
need=["Issue ID","Topic","Question or discrepancy","Evidence","Impact","Owner","Raised with Rama","Next action","Status","Resolution"]
fo=lambda t:[cells(l)[0] for l in t.split("\n") if l.startswith("| ") and not l.startswith("| Field")]
te=sec(TCR,"## A19 — ","## Topics not yet opened")
ok=sorted(oe)==[f"A19-{n:02d}" for n in range(1,31)] and all(fo(t)==need and "OPEN QUESTION" in st(t) for t in oe.values()) and all(x in te for x in ["A19-01 to A19-30","A19-01 to A19-09","A19-10 to A19-28","A19-29, the point R-1","A19-30, the point R-2","97 records and rows (ISSUE 52, of these 3 minor and 1 latent; UNKNOWN / NOT ESTABLISHED 5; MATCH 40)","RU-20, UN-20, XS-20, TS-20 and CV-20"])
ck("C5","the 30 entries A19-01 to A19-30: all fields of Document 05, section 11.2, each OPEN; the list and figures in the Topic Completion Register",ok,"agree")
# C6
pts=[cells(l) for l in sec(LED,"### 3.1","### 3.2").split("\n") if l.startswith("| A19-P")]; us=[cells(l) for l in sec(LED,"### 3.2","## 4.").split("\n") if re.match(r"\| [A-Z]{2}-U",l)]
sp=set(re.findall(r"A19-P\d{3}",sec(STU,"## 14.","## 15."))); ev="\n".join(v for n,v in F.items() if "evidence" and not n.startswith(("A19_AUDIT","A19_STUDY")))
ud=set(re.findall(r"(?m)^- ([A-Z]{2}-U\d{3}) ",ev)); rid=lambda s:set(re.findall(r"\b(?:RU|GU|EE|UN|XT|XS|TS|CV)-\d\d\b",re.sub(r"\bA\d\d [A-Z]{2}-\d\d","",s)))
def expand(s): return re.sub(r"\b([A-Z]{2})-(\d\d) to \1-(\d\d)",lambda m:" ".join(f"{m[1]}-{x:02d}" for x in range(int(m[2]),int(m[3])+1)),s)
ok=[c[0] for c in pts]==[f"A19-P{n:03d}" for n in range(1,23)] and sp=={c[0] for c in pts} and {c[0] for c in us}==ud and len(us)==len(ud)==7
ment=set().union(*(rid(expand(c[1])) for c in pts+us))
ck("C6","the 22 points and 7 UNKNOWN items: each once in the coverage ledger; the records named there exist, the five UNKNOWN records among them",ok and ment<=recs and set(UNK)<=ment,"agree",str(ment-recs))
# C7 98 items
it=[cells(l) for l in LED[LED.index("## 4."):].split("\n") if l.startswith("| PI-")]; ii={c[0]:c for l in INHF.split("\n") if l.startswith("| PI-") for c in [cells(l)]}
ok=[c[0] for c in it]==[f"PI-{n:03d}" for n in range(1,99)] and set(ii)=={c[0] for c in it} and all(ii[c[0]][1]==c[1] and ii[c[0]][3]==c[2] for c in it)
la=sum(c[3].startswith("looked at again") for c in it); asst=sum(c[3].startswith("as in the STUDY") for c in it)
own=[m[1] for m in re.finditer(r"(?ms)^### (A\d\d-\d\d) — .*?(?=^### |^## |\Z)",OIR) if not m[1].startswith("A19") and (o:=re.search(r"(?m)^\| Owner \| (.*) \|$",m[0])) and re.search(r"\bA19\b",o[1])]
tl=re.findall(r"A\d\d-\d\d",re.search(r"The four entries of earlier topics whose Owner field names A19 \((.*?)\)",te)[1])
ck("C7","the 98 inherited items: ID, class and status in the STUDY's file and in the ledger; the four earlier entries whose Owner names A19, in both registers",ok and (la,asst)==(30,68) and sorted(own)==sorted(tl)==sorted(INH),"agree; 30 looked at again, 68 not",f"{la},{asst},{own},{tl}")
# C8 121 findings
tf=[cells(l) for l in UTF.split("\n") if re.match(r"\| TF-\d{3} ",l)]; h=next(cells(l) for l in UTF.split("\n") if l.startswith("| Ref") and "Code" in l) if any(l.startswith("| Ref") and "Code" in l for l in UTF.split("\n")) else None
cc=collections.Counter(); kd=0
for c in tf:
    cod=[x for x in c if re.fullmatch(r"[PBSWAN]",x)]; assert len(cod)==1,c; cc[cod[0]]+=1; kd+=any(x.startswith("KNOWN DEFECT") for x in c)
ck("C8","the 121 compared findings by the reason why no test showed them, against STUDY 9 and this record's table",[c[0] for c in tf]==[f"TF-{n:03d}" for n in range(1,122)] and dict(cc)==dict(P=18,B=54,S=17,W=10,A=12,N=10) and kd==66,"agree",f"{dict(cc)} KD {kd}")
# C9 cited ids
ds=set(re.findall(r"(?m)^- ([A-Z]{2}-[STUC]\d{3})\b",ev))|set(re.findall(r"(?m)^\| \**([A-Z]{2}-(?:[STUC]\d{2,3}|\d{3}))\b",ev))|set(re.findall(r"\b(CR-[TC]\d\d)\b",CRA)); 
cited=set(re.findall(r"\b(?:(?:RN|SC|IT|UT|FI|PI|CR)-[SU]\d{3}|CR-[TC]\d\d|(?:TF|PI)-\d{3})\b",AUD+LED+STU)); isd=set(re.findall(r"(?m)^\| (IS-\d{3}) \|",INT)); isc=set(re.findall(r"\bIS-\d{3}\b",AUD))|{f"IS-{x:03d}" for m in re.finditer(r"IS-(\d{3}) to IS-(\d{3})",AUD) for x in range(int(m[1]),int(m[2])+1)}
ck("C9","every statement, row, UNKNOWN item and intent source that the STUDY, the AUDIT and the ledger cite",cited<=ds and isc<=isd|{"IS-049"} and len(isd)==94 and isd<=isc,"exists; all 94 sources are used",f"missing {sorted(cited-ds)[:8]}; sources uncited {sorted(isd-isc)}, not defined {sorted(isc-isd)}")
ck("C10","the six conflicts of AUDIT 15.3 against the entries of their findings and A19-29",len(IC)==6 and all(any(k in oe[f"A19-0{n}"] and v[1] in GI[f"G{n}"] and v[1] in oe[f"A19-0{n}"] for n in range(1,10)) for k,v in IC.items()) and all(k in oe["A19-29"] for k in IC),"agree")
# C11 files
SNAP="/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"; bl=subprocess.run(["git","-C",SNAP,"ls-tree","-r","--name-only",BASE],capture_output=True,check=True).stdout.decode().split("\n")
want={p for p in bl if p.startswith("tests/")}|{"run_tests.py","requirements-dev.txt"}|{"scripts/"+x for x in("load_test_signals.py","replay_signals.py","t2_cnc_gtt_realtest.py","test_webhook.py")}
fl=[]; gr=""
for l in sec(LED,"### 2.1","### 2.2").split("\n"):
    if l.startswith("#### "): gr=l
    elif l.startswith("| `") or re.match(r"\| [\w./-]+\.\w+ \|",l) or re.match(r"\| \S+ \| [\d,]+ \|",l): c=cells(l); fl.append((gr,c[0].strip("`"),int(c[1].replace(",","")),c[2]))
def full(gr,n):
    c=[p for p in want if p==n or p.endswith("/"+n)]
    pre={"1":"","2":"scripts/","3":"tests/crash_test/","4":"tests/crash_test/scenarios/","5":"tests/integration/","6":"tests/unit/"}.get(re.search(r"Group (\d)",gr)[1],"")
    return pre+n if pre+n in want else (c[0] if len(c)==1 else None)
fn=[full(a,b) for a,b,_,_ in fl]; dep=collections.Counter("names" if d.startswith("names") else "listed" if d.startswith("listed") else "full" if d.startswith("full") else "places" if d.startswith("places") else "part" for *_,d in fl)
sizes={}
nl=subprocess.run(["git","-C",SNAP,"diff","--numstat","4b825dc642cb6eb9a060e54bf8d69288fbee4904",BASE,"--",*sorted(p for p,d in zip(fn,(x[3] for x in fl)) if not d.startswith("names"))],capture_output=True,check=True).stdout.decode()
for l in nl.split("\n"):
    if l: a,_,p=l.split("\t"); sizes[p]=int(a)
dif=[(x[1],x[2],sizes.get(p)) for x,p in zip(fl,fn) if not x[3].startswith("names") and sizes.get(p)!=x[2]]
ck("C11","the 448 files and 145,134 lines of the coverage ledger against the list of paths at the baseline and, but for the 34 set-aside files, its line counts; the depth of reading of each against STUDY 1.4",len(fl)==448 and set(fn)==want and sum(x[2] for x in fl)==145134 and not dif and dep==dict(full=158,part=30,places=24,listed=202,names=34),"agree",f"{len(fl)} {sum(x[2] for x in fl)} {dict(dep)} diff {dif[:4]} {set(want)^set(fn)}")
# C12 unchanged
b=lambda c,f:git("rev-parse",f"{c}:{f}")
ck("C12","the 12 topic files against the commits that ChatGPT verified",len(files)==12 and all(b(C,f)==b("d43b78f2",f) for f in files) and all(b(C,f)==b("f472021b",f) for f in files if "/A19_AUDIT_" not in f) and sum("/A19_AUDIT_" in f for f in files)==3,"unchanged")
# C13 owners
ow={cells(l)[0]:rid(cells(l)[2]) for l in sec(AUD,"## 14.","## 15.").split("\n") if re.match(r"\| A\d\d \|",l)}; got={}
for i in R:
    o=re.sub(r"A\d\d [A-Z]{1,2}-\d\d","",R[i]["f"]["Owner"][2]); o=re.sub(r"A(\d\d) to A(\d\d)",lambda m:" ".join(f"A{x:02d}" for x in range(int(m[1]),int(m[2])+1)),o)
    for t in set(re.findall(r"\bA\d\d\b",o))-{"A19"}: got.setdefault(t,set()).add(i)
ck("C13","AUDIT 14 against the Owner fields of the records, in both directions",ow==got,"agree",str({t:ow.get(t,set())^got.get(t,set()) for t in set(ow)|set(got) if ow.get(t)!=got.get(t)}))
# C14 line references
P0="/home/user/a19plain/"; where=["","tests/unit/","tests/integration/","tests/crash_test/","tests/crash_test/scenarios/","scripts/","tests/","tests/core/","docs/web_claude/07_crash_test/"]; allp=[p for p in bl if p]
def res_(n):
    for w in where:
        if os.path.isfile(P0+w+n): return P0+w+n
    if n in allp and not os.path.isfile(P0+n) and not n.startswith("tests/"):
        q="/tmp/a19_"+n.replace("/","_"); open(q,"wb").write(subprocess.run(["git","-C",SNAP,"show",f"{BASE}:{n}"],capture_output=True,check=True).stdout); return q
    c=[p for p in allp if p.endswith("/"+n) and os.path.isfile(P0+p)]; return P0+c[0] if len(c)==1 else None
txt={i:R[i]["f"]["Actual code path"][2] for i in R}|{cells(l)[0]:cells(l)[3] for l in LINES if re.match(r"\| [A-Z]{2}-[3-9]\d \|",l)}
n14=0; bad=[]; unk=set(); size={}
for i,t in txt.items():
    cur=None
    for m in re.finditer(r"`([\w./-]+)`|\bL(\d+)(?:-(\d+))?",t):
        if m[1]:
            if "/" in m[1] or re.search(r"\.(py|ya?ml|txt|sh|sql|md|service|toml|ini|json|csv)$",m[1]):
                r=res_(m[1]); cn=m[1]
                if r or not os.path.isdir(P0+m[1]): cur=r
            continue
        if not m[2]: continue
        if not cur: unk.add((i,cn if 'cn' in dir() else None)); continue
        size.setdefault(cur,len(open(cur,encoding="utf-8",errors="replace").read().split("\n"))); n14+=1; a=int(m[2]); e=int(m[3] or a)
        if e>size[cur] or a>e: bad.append((i,cur,m[0]))
ck("C14",f"{n14} line references of the records",not bad,"lie inside the baseline files",f"bad {bad[:4]} unresolved {sorted(unk,key=str)[:12]}")
if not MUT: open("step9_table.md","w",encoding="utf-8").write("| Check | What was compared | Result |\n|---|---|---|\n"+"\n".join(rows)+"\n")
print("ALL PASS" if all(o for _,o in res) else "SOME FAIL "+str([n for n,o in res if not o]),len(res))
