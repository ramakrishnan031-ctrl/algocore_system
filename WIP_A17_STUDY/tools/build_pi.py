"""build_pi.py: builds the inherited-items ledger from the registers, the approved records and the map files. Read-only on the records."""
import re,sys,glob,os
W="/home/user/a17/study/tools/"; OUT="/home/user/a17/study/ev/A17_PRIOR_TOPIC_HANDOFFS_2026-12-23.md"
exec(open(W+"items17.py").read().split('if __name__=="__main__"')[0])
AL="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION"
def rd(f): return [l.split("|") for l in open(W+"map/"+f,encoding="utf-8").read().split("\n") if l.strip()]
def cut(s,n):
    s=re.sub(r"\s+"," ",s).strip().replace("|","/")
    if len(s)<=n: return s
    s=s[:n]; s=s[:s.rfind(" ")].rstrip(" ,;:(")
    if s.count("`")%2: s=s[:s.rfind("`")].rstrip(" ,;:(")
    return s+" …"
ALL={}
def lines(t):
    if t not in ALL: ALL[t]=open(aud(t),encoding="utf-8").read().split("\n")
    return ALL[t]
def auditrow(t,i):
    for l in lines(t):
        if re.match(rf"\| \**{re.escape(i)}\** \|",l):
            c=[x.strip() for x in re.split(r"(?<!\\) \| ",l.strip().strip("|").strip())]
            return c
    return None
def afr(t,i,n=150):
    r=AFR.get((t,i))
    if r:
        c=r[1]; k=re.sub(r"^ISSUE with","ISSUE, with",c[10]); k=cut(k,70) if "Basis" not in k else cut(k.split("Basis")[0].rstrip(". "),70).rstrip(" …")+" …"
        return cut(c[3],n),k,c[14].strip().rstrip("."),True
    c=auditrow(t,i); assert c,(t,i)
    m=[x for x in c if re.search(r"\bMATCH\b",x)]
    cl=cut(m[-1],60) if m else "AUDIT row"
    return cut(c[1],n),cl+" (AUDIT row; no AFR finding)","—",False
m=rd("own101.txt"); want=list(POP); got=[(x[0],x[1]) for x in m]
assert sorted(want)==sorted(got),set(want)^set(got)
TA=[];cnt={};fnd=0;per={}
for k,(t,i,s,st,d) in enumerate(m,1):
    a=afr(t,i); fnd+=a[3]; cnt[d]=cnt.get(d,0)+1; per[t]=per.get(t,0)+1
    TA.append(f"| {k} | {t} {i} | {a[0]} | {a[1]}{'; status '+a[2] if a[2]!='—' else ''} | {s} | {st} | {d} |")
print("OWN",len(m),"in AFR",fnd,"not",len(m)-fnd,cnt,per)
f="/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md"
E={};cur=None
for l in open(f,encoding="utf-8"):
    if l.startswith("## ") or l.startswith("### "):
        h=re.match(r"### (\S+) — (.*)",l); cur=None
        if h: cur=h.group(1); E[cur]=[h.group(2).strip(),{}]
    elif cur:
        r=re.match(r"\| ([^|]+) \| (.*) \|$",l.rstrip())
        if r: E[cur][1].setdefault(r.group(1),r.group(2))
own=[k for k,v in E.items() if re.search(r"\bA17\b",v[1].get("Owner",""))]
oth=[k for k,v in E.items() if k not in own and re.search(r"\bA17\b"," ".join(v[1].values())+v[0])]
print("OIR entries",len(E),"owner",len(own),"other fields",oth)
mo=rd("oir14.txt"); assert [x[0] for x in mo]==own,set(own)^{x[0] for x in mo}
def stat(s):
    s=re.sub(r"Not an? (?:approved )?V2 design decision[^.]*\.","",s); p=[]
    for lab,txt in re.findall(r"(History(?: \([^)]*\))?(?: for each[^:(]*| for \(a\)[^:(]*)?|KNOWN DEFECT reading and history|Treatment|New-system input): (.*?)(?=(?:\. (?:Treatment|New-system input|History)[ :])|$)",s):
        x=re.sub(r"\([^()]*\)","",txt)
        v="; ".join(dict.fromkeys(re.findall(r"AGREED in part|OPEN QUESTION in part|ANSWERED BY RAMA|OPEN QUESTION|AGREED|not asked",x))); p.append(re.sub(r" \(.*","",lab)+": "+v)
    return "; ".join(p) or cut(s,150)
TO=[];fc={}
for x in mo:
    e=E[x[0]]; t=x[0][:3]; ids=[]
    for i in re.findall(r"\b([A-Z]{1,2}-?\d+[a-z]?)\b",e[0].split(":")[0].split("(")[0]):
        if (t,i) in AFR and i not in ids: ids.append(i)
    cl="; ".join(f"{i}: {afr(t,i)[1]}" for i in ids) or "no finding of its own"
    
    st=stat(e[1]["Status"]); fc[st]=fc.get(st,0)+1
    TO.append(f"| {x[0]} | {cut(e[0],130)} | {st} | {cl} | {x[1]} | {x[2]} |")
[print("   ",v,k) for k,v in fc.items()]
FU=[f"| {x[0]} | {cut(E[x[0]][0],110)} | {stat(E[x[0]][1]['Status'])} | {x[1]} | {x[2]} |" for x in rd("further17.txt")]
[print("  ",r) for r in FU]
ot=rd("ot26.txt"); TT=[];co={}
for k,(t,i,b,side,s,d) in enumerate(ot,1):
    a=afr(t,i,120); co[d]=co.get(d,0)+1
    TT.append(f"| {k} | {t} {i} | {a[0]} | {a[1]}{'; status '+a[2] if a[2]!='—' else ''} | {b} | {side} | {s} | {d} |")
print("OT",len(ot),co,"no AFR",[x[0]+" "+x[1] for x in ot if (x[0],x[1]) not in AFR])
MA=[]
for k,(t,i,s_) in enumerate(rd("match19.txt"),1):
    h=[(n,l) for n,l in enumerate(lines(t),1) if l.startswith(f"| {i} |") and re.search(r"\bA17\b",l)]
    assert h,(t,i); n,l=h[0]; c=[y.strip() for y in l.strip("| ").split(" | ")]
    assert "MATCH" in l,(t,i)
    MA.append(f"| {k} | {t} {i} | L{n} | {cut(c[2] if i=="S-54" else c[1],130)} | {s_} |")
[print("  ",r) for r in MA]
MO=[];cm={}
B={}
for k,(t,i,sub,touch,s_,d) in enumerate(rd("more36.txt"),1):
    if t not in B: B[t]=blocks(t)
    n,ls=B[t][i]; r=AFR.get((t,i)); assert (t,i) not in {(x[0],x[1]) for x in m}|{(x[0],x[1]) for x in ot},(t,i)
    assert sub or r,(t,i); cm[d]=cm.get(d,0)+1
    MO.append(f"| {k} | {t} {i} | L{n} | {sub or cut(r[1][3],130)} | {touch} | {s_} | {d} |")
print("MORE",len(MO),cm)
t=open(W+"pi_tpl.md",encoding="utf-8").read()
for k,v in {"@@OWN@@":TA,"@@OIR@@":TO,"@@OT@@":TT,"@@FU@@":FU,"@@MA@@":MA,"@@MO@@":MO}.items():
    assert t.count(k)==1,k; t=t.replace(k,"\n".join(v))
f=lambda c:f"R {c.get('R',0)}, A {c.get('A',0)}, C {c.get('C',0)}"
for k,v in {"@@NOWN@@":len(m),"@@NOIR@@":len(own),"@@NOT@@":len(ot),"@@NMA@@":len(MA),"@@NMO@@":len(MO),"@@CMO@@":f(cm),"@@FND@@":fnd,"@@NF@@":len(m)-fnd,"@@CNT@@":f(cnt),"@@COT@@":f(co),"@@PER@@":", ".join(f"{a} {b}" for a,b in per.items())}.items(): t=t.replace(k,str(v))
assert "@@" not in t
open(OUT,"w",encoding="utf-8").write(t); print("WRITTEN",t.count("\n"))
