import re,sys,glob
OUT="/home/user/a13_work/s2/study/evidence/A13_PRIOR_TOPIC_HANDOFFS_2026-12-22.md"; W="/home/user/a13_work/s2/tools/"
sys.argv=[sys.argv[0],"items"]
exec(open(W+"pop90.py").read().split('if __name__=="__main__"')[0])
def rd(f): return [l.split("|") for l in open(W+"map/"+f,encoding="utf-8").read().split("\n") if l.strip()]
def cut(s,n):
    s=re.sub(r"\s+"," ",s).strip().replace("|","/")
    if len(s)<=n: return s
    s=s[:n]; s=s[:s.rfind(" ")].rstrip(" ,;:(")
    if s.count("`")%2: s=s[:s.rfind("`")].rstrip(" ,;:(")
    return s+" …"
NA={("A01","S-05"):("The kill-switch auto-clears come before the detection","MATCH (IC-27 recorded); FACT; HISTORICAL"),("A01","C22"):("The 09:15 re-sync and the drift ladder","MATCH (A01's part; the consequence handed off)"),("A01","C27"):("Failure handling in the callbacks","MATCH (A01's part; the internals handed off)"),("A01","IS-9.14"):("Intent-source row: the April 2026 documents trigger kills through addresses that never existed","intent source (no classification)"),("A04","TT-39"):("The watcher's exit-4 and exit-3 branches","MATCH; FACT; INTERPRETATION"),("A06","PQ-12"):("Worker-side expiry: order of checks, limit, time zone, base","MATCH"),("A08","RT-31"):("The confirmation handoff","MATCH"),("A09","PD-20"):("The two default constants of the price rules","MATCH (A09 side)"),("A09","RE-18"):("Check 1 (KILL_SWITCH) and check 2 (SIZING_VALID)","MATCH"),("A10","AS-23"):("The persist-failure and registration-failure routes","MATCH, with a recorded conflict"),("A10","AL-15"):("Failure continuation after a commit or record failure","MATCH"),("A10","AX-06"):("Intent texts that differ from the code","MATCH, with a recorded conflict")}
def afr(t,i,n=150):
    r=rows.get(t,{}).get(i)
    if r:
        c=r[1]; k=re.sub(r"^ISSUE with","ISSUE, with",c[10]); k=cut(k,70) if "Basis" not in k else cut(k.split("Basis")[0].rstrip(". "),70).rstrip(" …")+" …"
        return cut(c[3],n),k,c[14].strip().rstrip("."),True
    x=NA.get((t,i)); assert x,(t,i); return x[0],x[1]+" (AUDIT row; no AFR finding)","—",False
# section 2
m=rd("own90.txt"); T=[];cnt={};per={};fnd=0
want=[(t,i) for t in pop for i in pop[t][1]]
got=[(x[0],x[1].split(" ")[0]) for x in m]
assert sorted(want)==sorted(got),(set(want)^set(got))
for k,(t,i,s,st,d) in enumerate(m,1):
    a=afr(t,i.split(" ")[0]); fnd+=a[3]; cnt[d]=cnt.get(d,0)+1; per[t]=per.get(t,0)+1
    T.append(f"| {k} | {t} {i} | {a[0]} | {a[1]}{'; status '+a[2] if a[2]!='—' else ''} | {s} | {st} | {d} |")
print("OWN",len(m),"in AFR",fnd,"not",len(m)-fnd,cnt,per)
# section 3
m11=rd("a11.txt"); T11=[f"| {k} | {a} | {b} | {c} | {s} | {d} |" for k,(a,b,c,s,d) in enumerate(m11,1)]
m12=rd("a12.txt"); T12=[]
for k,(i,b,c,s,d) in enumerate(m12,1):
    a=afr("A12",i) if i!="AUDIT 4.4, row 8" else ("","—","—",0)
    T12.append(f"| {k} | {i} | {b} | {a[1]}{'; status '+a[2] if a[2]!='—' else ''} | {c} | {s} | {d} |")
# OIR
f="/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md"
E={};cur=None
for l in open(f,encoding="utf-8"):
    if l.startswith("## ") or l.startswith("### "):
        h=re.match(r"### (\S+) — (.*)",l); cur=None
        if h: cur=h.group(1); E[cur]=[h.group(2).strip(),{}]
    elif cur:
        r=re.match(r"\| ([^|]+) \| (.*) \|$",l.rstrip())
        if r: E[cur][1].setdefault(r.group(1),r.group(2))
own=[k for k,v in E.items() if re.search(r"\bA13\b",v[1].get("Owner",""))]
mo=rd("oir.txt"); assert [x[0] for x in mo]==own,(own)
TO=[]
def stat(s):
    s=s.replace("Not an approved V2 design decision, treatment, architecture or implementation.","").replace("Not an approved V2 design decision.","")
    p=[]
    for lab,txt in re.findall(r"(History(?: \([^)]*\))?|Treatment|Decision|Reading|New-system input): (.*?)(?=(?:\. (?:Treatment|New-system input|History)[ :])|$)",s):
        v="; ".join(re.findall(r"AGREED in part|OPEN QUESTION in part|ANSWERED BY RAMA|OPEN QUESTION|AGREED",re.sub(r"\([^()]*\)","",txt))); p.append(lab.split(" (")[0]+": "+v)
    return "; ".join(p)
fc={}
for x in mo:
    e=E[x[0]]; t=x[0][:3]; ids=[]
    for i in re.findall(r"\b([A-Z]{1,2}-?\d+[a-z]?)\b",e[0].split(":")[0].replace("R-09","R-09")):
        if i in rows.get(t,{}) and i not in ids: ids.append(i)
    cl="; ".join(f"{i}: {afr(t,i)[1]}" for i in ids) or "no finding of its own"
    st=stat(e[1]["Status"]); fc[st]=fc.get(st,0)+1
    TO.append(f"| {x[0]} | {cut(e[0],130)} | {st} | {cl} | {x[1]} | {x[2]} |")
print("OIR",len(TO)); [print("   ",v,k) for k,v in fc.items()]
# owner text
# further register entries (context) and MATCH records
FU=[]
for x in rd("further.txt"):
    e=E[x[0]]; assert not re.search(r"\bA13\b",e[1].get("Owner","")),x[0]
    FU.append(f"| {x[0]} | {cut(e[0],150)} | {x[3] if len(x)>3 else stat(e[1]['Status'])} | {x[1]} | {x[2]} |")
print("FURTHER",len(FU),"not answered OPEN:",[x[0] for x in rd("further.txt") if "answered OPEN" not in E[x[0]][1]["Status"]]); [print("  ",r) for r in FU]
TT_="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION"
MA=[]
for k,(t,i,s_,d) in enumerate(rd("match.txt"),1):
    L=open(glob.glob(f"{TT_}/{t}_*/{t}_AUDIT_*.md")[0],encoding="utf-8").read().split("\n")
    h=[(n,l) for n,l in enumerate(L,1) if l.startswith(f"| {i} |") and re.search(r"\bA13\b",l)]
    assert h,(t,i); n,l=h[0]; c=[y.strip() for y in l.strip("| ").split(" | ")]
    assert "MATCH" in l,(t,i)
    sub=c[2] if t=="A01" else c[1]
    if (t,i)==("A01","B-09"): sub="Time-authority wiring: "+sub
    MA.append(f"| {k} | {t} {i} | L{n} | {cut(sub,130)} | {s_} |")
print("MATCH",len(MA)); [print("  ",r) for r in MA]
ot=rd("ot.txt"); TT=[]
for k,(t,i,b,s,d) in enumerate(ot,1):
    a=afr(t,i,120) if i in rows.get(t,{}) else ("(not in the register)","(AUDIT record; no AFR finding)","—",False)
    TT.append(f"| {k} | {t} {i} | {a[0]} | {a[1]}{'; status '+a[2] if a[2]!='—' else ''} | {b} | {s} | {d} |")
co={}
for x in ot: co[x[4]]=co.get(x[4],0)+1
print("OT",len(ot),co,"no AFR",[x[0]+" "+x[1] for x in ot if x[1] not in rows.get(x[0],{})])
t=open(W+"ih_tpl.md",encoding="utf-8").read()
for k,v in {"@@OWN@@":T,"@@A11@@":T11,"@@A12@@":T12,"@@OIR@@":TO,"@@OT@@":TT,"@@FU@@":FU,"@@MA@@":MA}.items():
    assert t.count(k)==1,k; t=t.replace(k,"\n".join(v))
t=t.replace("@@NMA@@",str(len(MA))).replace("@@NFU@@",str(len(FU))).replace("@@FND@@",str(fnd)).replace("@@NF@@",str(len(m)-fnd)).replace("@@CNT@@",f"R {cnt.get('R',0)}, A {cnt.get('A',0)}, C {cnt.get('C',0)}").replace("@@NOT@@",str(len(ot))).replace("@@COT@@",f"R {co.get('R',0)}, A {co.get('A',0)}, C {co.get('C',0)}")
assert "@@" not in t
open(OUT,"w",encoding="utf-8").write(t); print("WRITTEN",t.count("\n"))
