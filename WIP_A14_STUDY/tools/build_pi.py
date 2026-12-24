"""build_pi.py: builds the A14 ledger of inherited items from the registers, the approved records and Claude's texts. Read-only on the records. Usage: python3 -I -B build_pi.py"""
import sys,re,os,subprocess
W="/home/user/a14/study/tools/"; sys.path.insert(0,W)
import pi_base as b, pi_lists as PL, mentions as M
OUT="/home/user/a14/study/ev/A14_PRIOR_TOPIC_HANDOFFS_2026-12-24.md"
rd=lambda f:[l.split("|") for l in open(W+f,encoding="utf-8").read().split("\n") if l.strip()]
def cut(s,n):
    s=re.sub(r"\s+"," ",s).strip().replace("|","/")
    if len(s)<=n: return s
    s=s[:n]; s=s[:s.rfind(" ")].rstrip(" ,;:(")
    if s.count("`")%2: s=s[:s.rfind("`")].rstrip(" ,;:(")
    if s.count("(")>s.count(")"): s=s[:s.rfind("(")].rstrip(" ,;:(")
    return s+" …"
def klass(s):
    s=re.split(r"[;.,]? ?(?:\(?\bFACT\b|HISTORICAL|INTERPRETATION|Basis|KNOWN DEFECT considered|KNOWN DEFECT: not|Settling)",s)[0].rstrip(" ;.,(:")
    m=re.match(r"(ISSUE|UNKNOWN / NOT ESTABLISHED)(?: \(([^)]*)\)?)?(.*)",s); k,br,re_=m.group(1),m.group(2),m.group(3)
    if br and (len(br)>24 or not re.match(r"minor|latent|with",br)): br=None
    r=re.sub(r"^[,;]? ?","",re_); kd=re.search(r"KNOWN DEFECT (?:contested|\(provisional\)?)",s)
    out=k+(f" ({br})" if br else "")
    if kd: out+="; "+kd.group(0).replace("(provisional","(provisional)").replace("))",")")
    return out
def stat(s):
    if s.startswith("AGREED in part"): return "AGREED in part; OPEN QUESTION in part"
    if s.startswith("T1 AGREED"): return "T1 AGREED, Phase 2"
    if s.startswith("UNKNOWN"): return "no treatment"
    assert s.strip() in ("AGREED","OPEN QUESTION"),s
    return s.strip()
def fin(t,x,n=112):
    r=b.A.get((t,x))
    if r:
        f=re.sub(r"^UNKNOWN: ","",r[3]); f=re.sub(r" \((?:ISSUE|MATCH)[^)]*\)?$","",f)
        return cut(f,n),klass(r[10])+"; "+stat(r[14]),r[10].startswith("UNKNOWN")
    k,s,ti=b.result(t,x); assert "MATCH" in k or "MERGED" in k,(t,x,k)
    return cut(re.sub(r" \((?:MATCH)[^)]*\)?$","",ti),n),(k if "MERGED" in k else "MATCH")+"; no row",None
def tab(f,want):
    m=rd(f); assert [(x[0],x[1]) for x in m]==want; T=[]; cnt={}; kind={}
    for k,(t,i,d,side,s) in enumerate(m,1):
        a=fin(t,i); cnt[d]=cnt.get(d,0)+1; kind[(t,i)]=a[2]
        T.append(f"| {k} | {t} {i} | {a[0]} | {a[1]} | {side} | {s} | {d} |")
    return T,", ".join(f"{q} {cnt.get(q,0)}" for q in "RAC"),kind
TO,cO,kO=tab("pi_side.txt",b.OWNER); TA,cA,kA=tab("pi_a11.txt",b.A11); TT,cT,kT=tab("pi_owner.txt",b.TEXT)
# Open Issues Register
REG=M.REG; o=open(M.files("oir")[0],encoding="utf-8").read(); E={}
cells=lambda l:[c.strip() for c in l.strip().strip("|").split(" | ")]
for bl in re.split(r"(?m)^(?=### |## )",o):
    h=re.match(r"### (A\d\d-\d+) +— (.*)",bl)
    if h: E[h.group(1)]=(h.group(2),{c[0]:" | ".join(c[1:]) for c in (cells(l) for l in bl.splitlines() if l.startswith("|")) if len(c)>=2})
oi=rd("pi_oir.txt"); assert [x[0] for x in oi]==b.OIR==[k for k,v in E.items() if re.search(r"\bA14\b",v[1]["Owner"])]
def ostat(s):
    p=[]
    for lab,tx in re.findall(r"(History(?: \([^)]*\))?|Decision|Treatment|New-system input): (.*?)(?=(?:\. (?:Treatment|New-system input)[ :])|$)",s):
        v=re.findall(r"AGREED in part|OPEN QUESTION in part|OPEN QUESTION|AGREED",re.sub(r"\([^()]*\)","",tx)); p.append(re.sub(r" \(.*","",lab)+": "+"; ".join(dict.fromkeys(v)))
    return "; ".join(p) or cut(s,60)
TI=[f"| {k} | {cut(E[k][0] if len(E[k][0])>40 else E[k][0]+': '+E[k][1].get('Question or discrepancy',''),150)} | {ostat(E[k][1]['Status'])} | {side} | {s} |" for k,side,s in oi]
v=PL.verify(); n=PL.n
def out(script):
    r=subprocess.run([sys.executable,"-I","-B",W+script],capture_output=True,text=True); assert r.returncode==0,r.stderr[-400:]; return r.stdout.strip().split("\n")
fl=out("afrfiles.py"); nf=int(fl[-1]); nin=sum(l.startswith("K ") for l in fl); rest=[" ".join(l.split()[1:3]) for l in fl[:-1] if l.startswith("- ")]
assert rest==["A03 G-21","A03 G-27","A03 G-59","A16 SD-01"],rest
wl=out("afrwords.py"); nw,na=map(int,wl[-1].split()); wd={}
for l in wl[:-1]: t,x=l.split()[:2]; wd.setdefault(t,[]).append(x)
assert sum(map(len,wd.values()))==nw
s0,s1,s2=(set(k) for k in (kO,kA,kT)); ao=[x for x in b.AFR if x in s0]; aa=[x for x in b.AFR if x in s1]; at=[x for x in b.AFR if x in s2]; assert len(ao)+len(aa)+len(at)==len(b.AFR) and not (s0&s1) and not (s2&(s0|s1))
per={}
for t,x in b.OWNER: per[t]=per.get(t,0)+1
inl=v["aud"]-v["audother"]
S={"NOWN":len(b.OWNER),"NA11":len(b.A11),"NOIR":len(oi),"NTXT":len(b.TEXT),"NAFR":len(b.AFR),"PER":", ".join(f"{a} {c}" for a,c in per.items()),"NDIS":len(kO),
"FND":sum(x is not None for x in kO.values()),"NISS":sum(x is False for x in kO.values()),"NUNK":sum(x is True for x in kO.values()),"NMAT":sum(x is None for x in kO.values()),"CNT":cO,
"A11I":sum(x is False for x in kA.values()),"A11M":sum(x is None for x in kA.values()),"CA11":cA,"OIRN":len(E),"CTXT":cT,"AFRL":", ".join(f"{a} {c}" for a,c in b.AFR),"AFRO":len(ao),"AFRA":len(aa),"AFRT":len(at),
"NREC":v["rec"],"NOL":v["oir"],"NAL":v["afr"],"NAUD":v["aud"],"NSTU":sum(v["study"].values()),"NEV":sum(v["ev"].values()),"NPAR":len(PL.AFR["par"]),
"OILET":", ".join(f"L{x}" for x in PL.OIR["letter"]),"AROW":v["audrow"],"APRO":v["aud"]-v["audrow"],"AIN":inl,"AOUT":v["audother"],
"PSTU":", ".join(f"{a} {c}" for a,c in v["study"].items()),"PEV":", ".join(f"{a} {c}" for a,c in v["ev"].items()),"NFIL":nf,"NFIN":nin,"AFRT0":f"{na:,}","NWOR":nw,"WORL":"; ".join(f"{t} "+", ".join(x) for t,x in wd.items())}
for i,k in enumerate(("own","item","bound","letter","oth"),1): S[f"R{i}"]=n(PL.REC[k]); S[f"RP{i}"]=PL.show(PL.REC[k])
S.pop("RP5")
for i,k in enumerate(("hand","bound","oth"),1): S[f"U{i}"]=n(PL.AUD[k]); S[f"UP{i}"]=PL.show(PL.AUD[k])
t=open(W+"pi_tpl.md",encoding="utf-8").read()
# the rows of the 33 other lines must name exactly the lines of the list
seg=t.split("| Record, lines |")[1].split("### 5.2")[0]; got=set()
for l in seg.split("\n"):
    if l.startswith("| A"):
        for p in l.split("|")[1].split(";"):
            tt=p.split()[0]; got|={(tt,int(x)) for x in re.findall(r"L(\d+)",p)}
assert got=={(a,x) for a,c in PL.REC["oth"].items() for x in c},got^{(a,x) for a,c in PL.REC["oth"].items() for x in c}
seg=t.split("| AFR lines |")[1].split("### 5.3")[0]; assert sorted(int(x) for l in seg.split("\n") if l.startswith("| L") for x in re.findall(r"L(\d+)",l.split("|")[1]))==PL.AFR["par"]
for k,x in {"OWN":TO,"A11":TA,"OIR":TI,"TXT":TT}.items():
    assert t.count(f"\n@@{k}@@\n")==1,k; t=t.replace(f"\n@@{k}@@\n","\n"+"\n".join(x)+"\n")
for k,x in S.items(): assert f"@@{k}@@" in t,k; t=t.replace(f"@@{k}@@",str(x))
assert "@@" not in t,re.findall(r"@@\w+@@",t)
open(OUT,"w",encoding="utf-8").write(t); print({k:x for k,x in S.items() if len(str(x))<60}); print("LINES",t.count("\n"),"CHARS",len(t))
