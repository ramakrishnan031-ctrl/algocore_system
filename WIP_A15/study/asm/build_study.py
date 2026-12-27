"""Builds root/A15_STUDY_2026-12-27.md from the parts in asm/st (numeric order) and fills the inserts."""
import re,glob,os,subprocess
W="/home/user/a15/study/"; OUT=W+"root/A15_STUDY_2026-12-27.md"
parts=sorted(glob.glob(W+"asm/st/*_*.md"),key=lambda f:int(os.path.basename(f).split("_")[0]))
t="\n\n".join(open(f,encoding="utf-8").read().strip("\n") for f in parts)+"\n"
ev={os.path.basename(f):open(f,encoding="utf-8").read() for f in sorted(glob.glob(W+"ev/*.md"))}
assert len(ev)==13
# points
have=[x for s in ev.values() for x in re.findall(r"^(?:- |\| )([A-Z]{2}-P\d{3})\b",s,re.M)]
assert len(have)==len(set(have)),"point defined twice"
rows=["| Area | Point | IDs |","|---|---|---|"]; named=[]; prev=None
for l in open(W+"asm/st/points.txt",encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    a,p,i=[x.strip() for x in l.split(" | ")]
    for x in i.split(","):
        m=re.fullmatch(r"\s*([A-Z]{2})-P(\d{3})(?: to \1-P(\d{3}))?",x); assert m,x
        ids=[f"{m.group(1)}-P{n:03d}" for n in range(int(m.group(2)),int(m.group(3) or m.group(2))+1)]
        assert ids[0] in have and ids[-1] in have,x
        named+=[k for k in ids if k in have]
    rows.append(f"| {a if a!=prev else ''} | {p} | {i} |"); prev=a
assert sorted(named)==sorted(have),(set(have)-set(named),[x for x in named if named.count(x)>1])
# evidence files
F=[("LOGGING_EVIDENCE","CL","log files, evidence contract, telemetry, removal of traces, rules of the tools underneath"),("A15_REPORTS_2","RP","trade review, retired report, status words"),("MONITORING_AND","SP","the 17 scripts"),("CONTROL_TOWER","CT","the Control Tower"),("FRAME_AND_READERS","DB","the dashboard's frame, settings and readers (called DB1)"),("ROUTES_AND","DB","all addresses and services (called DB2)"),("DASHBOARD_PAGES","DP","all pages (called DP1)"),("DOCUMENTS_TESTS","DP","documents, dated reports, tests, listed files (called DP2)"),("COMPONENT_CHAINS","CH","the chain of every component; every metric from source to display"),("SOURCE_INVENTORY","FI","ledger of the 230 files, files of other topics, second reading, sources of intent"),("PART_1","PI","counts, handoff map, items of A01 to A07"),("PART_2","PI","items of A08 to A20, Open Issues Register"),("PART_3","PI","other records, Audit Findings Register, mentions, differences")]
fr=["| File in `evidence/` | IDs | Content |","|---|---|---|"]
for k,i,c in F:
    n=[f for f in ev if k in f]; assert len(n)==1,k; fr.append(f"| `{n[0]}` | {i} | {c} |")
assert len({r.split('|')[1] for r in fr[2:]})==13
# second reading and changes since the first version of the eight files
fi=next(s for f,s in ev.items() if "SOURCE_INVENTORY" in f)
m=re.search(r"Together ([\d,]+) of the 35,295 lines of the first category and ([\d,]+) of the 17,487",fi)
pt=re.compile(r"^- ([A-Z]{2}-[SU]\d{3})\b.*$",re.M); chg=new=0
for f,s in ev.items():
    if any(k in f for k in ("COMPONENT","SOURCE_INV","INHERITED")): continue
    o=subprocess.run(["git","-C","/home/user/a15/wipclone","show","e6004b1:WIP_A15/study/ev/"+f],capture_output=True,text=True,check=True).stdout
    a={x.group(1):x.group(0) for x in pt.finditer(o)}; b={x.group(1):x.group(0) for x in pt.finditer(s)}
    assert not set(a)-set(b); new+=len(set(b)-set(a)); chg+=sum(a[k]!=b[k] for k in a)
for a,b in (("@@POINTS@@","\n".join(rows)),("@@FILES@@","\n".join(fr)),("@@TWICE@@",m.group(1)),("@@TWICEP@@",m.group(2)),("@@CHG@@",str(chg)),("@@NEW@@",str(new))):
    assert t.count(a)==1,a; t=t.replace(a,b)
assert "@@" not in t
nums=[int(x) for x in re.findall(r"^## (\d+)\.",t,re.M)]; assert nums==list(range(1,19)),nums
open(OUT,"w",encoding="utf-8").write(t)
print("STUDY lines",t.count("\n"),"characters",len(t),"points",len(have),"changed",chg,"new",new)
