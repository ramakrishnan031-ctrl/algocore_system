import sys,re,json
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L=lines("AUDIT"); R=audit_records(L)
s,e=section_range(L,"## 11.")
out={}
for i in range(s-1,e):
    m=re.match(r"^- \*\*((?:AE|AS|AL|AX)-\d+)\*\* — (.*?) — (.*)$", L[i])
    if m:
        rid,res,head=m.groups()
        res0=re.sub(r"\s*\((POINT FOR CLAUDE|CONFLICT)[^)]*(\([^)]*\)[^)]*)*\)","",res).strip()
        res0=re.sub(r"(\s*\((POINT FOR CLAUDE|CONFLICT|added at check)[^()]*(?:\([^()]*\)[^()]*)*\))+$","",res0).strip().rstrip(".")
        out[rid]={"line":i+1,"res":res0,"rawres":res,"head":head}
print(len(out))
for rid,v in out.items():
    f=R[rid]["fields"].get("Result and classification")
    rf=f[1] if f else ""
    op=rf.split(". ")[0]
    same = op.startswith(v["res"].split(" (no severity")[0]) 
    print(rid, v["line"], "|11:", v["res"], "|field:", op[:120], "| title==head:", v["head"]==R[rid]["title"])
json.dump(out,open("sec11.json","w"),indent=0)
