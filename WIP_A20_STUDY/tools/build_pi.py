"""build_pi.py: builds the A20 inherited-items ledger from the registers, the approved records and Claude's texts. Read-only on the records."""
import re,glob
W="/home/user/a20/study/tools/"; OUT="/home/user/a20/study/ev/A20_PRIOR_TOPIC_HANDOFFS_2026-12-24.md"
root="/home/user/algocore_system"
exec(open("/mnt/project-files/a20/opening/tools/make_handoffs.py").read().split("L = []")[0].replace("root, out, hm = sys.argv[1:4]","pass"))
def rd(f): return [l.split("|") for l in open(W+f,encoding="utf-8").read().split("\n") if l.strip()]
def cut(s,n):
    s=re.sub(r"\s+"," ",s).strip().replace("|","/")
    if len(s)<=n: return s
    s=s[:n]; s=s[:s.rfind(" ")].rstrip(" ,;:(")
    if s.count("`")%2: s=s[:s.rfind("`")].rstrip(" ,;:(")
    return s+" …"
def fin(t,i,n=150):
    c=afr.get((t,i))
    if c:
        k=cut(re.split(r"\. ?(?:Basis|FACT|KNOWN)",c[10])[0],75); st=cut(re.sub(r" \((?:no treatment)[^)]*\)","",c[14]).rstrip("."),75)
        return cut(re.sub(r"^UNKNOWN: ","",c[3]),n),k+"; status "+st,True
    return cut(MATCH[(t,i)],n),"MATCH; no AFR row",False
m=rd("pi_side.txt"); want=[(t,i) for t,(ln,ids) in own.items() for i in ids]
assert [(x[0],x[1]) for x in m]==want,[a for a in zip([(x[0],x[1]) for x in m],want) if a[0]!=a[1]][:3]
f=lambda c:", ".join(f"{k} {c.get(k,0)}" for k in "RAC")
def tab(rows):
    T=[];cnt={};fnd=0
    for k,(t,i,d,side,s) in enumerate(rows,1):
        a=fin(t,i); fnd+=a[2]; cnt[d]=cnt.get(d,0)+1
        T.append(f"| {k} | {t} {i} | {a[0]} | {a[1]} | {side} | {s} | {d} |")
    return T,cnt,fnd
TA,cnt,fnd=tab(m); nunk=sum(1 for x in want if x in afr and afr[x][10].startswith("UNKNOWN"))
ot=rd("pi_owner.txt"); exp=[(t,x) for t,v in ownr.items() for x in v if (t,x) not in want]
assert [(x[0],x[1]) for x in ot]==exp,(exp,)
TT,co,_=tab(ot)
E={}
o=open(REG+"OPEN_ISSUES_REGISTER_2026-11-05.md",encoding="utf-8").read()
for b in re.split(r"(?m)^(?=### |## )",o):
    h=re.match(r"### (A\d\d-\d+) +— (.*)",b)
    if h: E[h.group(1)]=(h.group(2),{c[0]:c[1] for c in (cells(l) for l in b.splitlines() if l.startswith("|")) if len(c)==2})
oi=rd("pi_oir.txt"); assert [x[0] for x in oi]==[k for k,v in E.items() if re.search(r"\bA20\b",v[1]["Owner"])]
def stat(s):
    p=[]
    for lab,tx in re.findall(r"(History(?: \([^)]*\))?|Decision|Treatment|New-system input): (.*?)(?=(?:\. (?:Treatment|New-system input)[ :])|$)",s):
        v=re.findall(r"AGREED in part|OPEN QUESTION in part|OPEN QUESTION|AGREED",re.sub(r"\([^()]*\)","",tx)); p.append(re.sub(r" \(.*","",lab)+": "+"; ".join(dict.fromkeys(v)))
    return "; ".join(p)
TO=[f"| {k} | {cut(E[k][0] if len(E[k][0])>40 else E[k][0]+': '+E[k][1]['Question or discrepancy'],170)} | {stat(E[k][1]['Status'])} | {side} | {s} |" for k,side,s in oi]
mo=rd("pi_more.txt"); MO=[]
for k,(t,i,txt,s) in enumerate(mo,1):
    fl=glob.glob(TW+t+"_*/"+t+"_AUDIT_20*.md")[0]
    h=[n for n,l in enumerate(open(fl,encoding="utf-8"),1) if re.match(rf"\| \**{i}\** \|",l) and re.search(r"\bA20\b",l) and "MATCH" in l]
    assert len(h)>=1 and (t,i) not in want+exp,(t,i,h)
    MO.append(f"| {k} | {t} {i} | L{h[0]} | {txt} | {s} |")
rows=pro=hr=0
for fl in glob.glob(TW+"*/A*_AUDIT_20*.md"):
    for l in open(fl,encoding="utf-8"):
        if re.search(r"\bA20\b",l):
            if l.startswith("|"):
                rows+=1; c=[x.strip() for x in l.strip().strip("|").split(" | ")]
                hr+=bool(re.match(r"A20\b",c[0]) or (len(c)>1 and re.match(r"A20\b",c[1])))
            else: pro+=1
t=open(W+"pi_tpl.md",encoding="utf-8").read()
V={"OWN":TA,"OIR":TO,"OT":TT,"MO":MO}
for k,v in V.items():
    assert t.count(f"\n@@{k}@@\n")==1,k; t=t.replace(f"\n@@{k}@@\n","\n"+"\n".join(v)+"\n")
S={"NOWN":len(m),"NOIR":len(oi),"NOT":len(ot),"NMO":len(mo),"PER":", ".join(f"{a} {len(b[1])}" for a,b in own.items()),"FND":fnd,"NISS":fnd-nunk,"NUNK":nunk,"NF":len(m)-fnd,"CNT":f(cnt),"COT":f(co),"OIRN":len(E),"NAFR":len(named),"AFRL":", ".join(f"{a} {b}" for a,b in named),"AROW":rows,"APRO":pro,"A20R":hr}
for k,v in S.items(): assert f"@@{k}@@" in t,k; t=t.replace(f"@@{k}@@",str(v))
assert "@@" not in t
open(OUT,"w",encoding="utf-8").write(t); print(S); print("LINES",t.count("\n"))
