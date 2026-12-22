"""Fill the counted passages of front.md from tool output: [FILECOV], [UNCITED], [ISROWS], [ISUNC], [ISUNCTEXT]."""
import re, subprocess, sys
D="/home/user/a12_work/audit/"; run=lambda *a: subprocess.run(["python3","-I","-B",*a],capture_output=True,text=True).stdout
order={"AM":0,"EQ":1,"AR":2,"EJ":3}
def rng(ids):
    out=[]; ids=sorted(set(ids),key=lambda x:(order[x[:2]],int(x[3:])))
    i=0
    while i<len(ids):
        j=i
        while j+1<len(ids) and ids[j+1][:2]==ids[j][:2] and int(ids[j+1][3:])==int(ids[j][3:])+1: j+=1
        out.append(ids[i] if i==j else (ids[i]+", "+ids[j] if j==i+1 else ids[i]+" to "+ids[j])); i=j+1
    return ", ".join(out)
p=D+"draft/front.md"; t=open(p,encoding="utf-8").read()
fc=run(D+"tools/file_cov.py",D+"draft"); rows=[]
for l in fc.splitlines():
    m=re.match(r"^([A-Z]+)\s+\d+\s+(.*)$",l)
    if m: rows.append(f"| {m[1]} | {rng(re.findall(r'[A-Z]{2}-[0-9]{2}',m[2]))} |")
assert len(rows)==13,len(rows)
unc=re.findall(r"[A-Z]{2}-\d\d",run(D+"tools/uncited.py",D+"draft").split("not named in a disposition table:")[1])
kinds={}
sys.path.insert(0,D+"tools")
from records import parse
iss={r["id"] for r in parse([D+"draft/part_%s.md"%x for x in ("AM","EQ","AR","EJ")])}
ui=[x for x in unc if x in iss]; um=[x for x in unc if x not in iss]
isf=open(D+"draft/IS_file.md",encoding="utf-8").read()
R=re.findall(r"(?m)^\| IS-(\d{3}) \|.*\| ([^|]*) \|$",isf); none=[]; only=[]
for n,c in R:
    if c.startswith("(searched"): none.append("IS-"+n)
    elif not re.search(r"\b(AM|EQ|AR|EJ)-\d\d",c): only.append("IS-"+n)
F="| File | Records |\n|---|---|\n"+"\n".join(rows)
rep={"[FILECOV]":F,
 "[UNCITED]":f"Named in no disposition row of sections 4 to 8 (step A2): ISSUE {rng(ui)}; MATCH {rng(um)}. The MATCH rows come from the parts' comparison of every statement with its sources (section 1.2); the ISSUE records were added in Revision 1 from the check's reading of the 13 files (section 15.2).",
 "[ISUNCTEXT]":f"{len(none)+len(only)} rows support no record: {len(none)} were searched only ({', '.join(none)}), and {len(only)} are named only in a part's search list or in section 4 ({', '.join(only)}); they are kept so that the search is visible.",
 "[ISUNC]":str(len(none)+len(only))}
for k,v in rep.items():
    assert t.count(k)==1,(k,t.count(k)); t=t.replace(k,v)
assert t.count("[ISROWS]")==2; t=t.replace("[ISROWS]",str(len(R)))
open(p,"w",encoding="utf-8").write(t); print(rep["[UNCITED]"]); print(rep["[ISUNCTEXT]"]); print(F)
