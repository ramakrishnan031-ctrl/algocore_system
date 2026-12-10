import sys,re,collections
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L=lines("AUDIT")
derived=collections.defaultdict(lambda: collections.defaultdict(set))
for part,sec in [("AE","### 5.5"),("AS","### 6.5"),("AL","### 7.5"),("AX","### 8.5")]:
    s,e=section_range(L,sec)
    rows=table_rows(L,s,e); hdr=rows[0][1]
    print(part, sec, s, e, "rows", len(rows)-1, hdr)
    for ln,c in rows[1:]:
        to=c[0]; frm=c[-1]
        tops=re.findall(r"\bA(0[1-9]|1\d|20)\b", to)
        recs=set(re.findall(r"\b((?:AE|AS|AL|AX)-\d+)\b", frm))
        for t in tops: derived["A"+t][part]|=recs
s,e=section_range(L,"## 10.")
sec10={}
for ln,c in table_rows(L,s,e)[1:]:
    t=c[0]; parts={}
    for m in re.finditer(r"(AE|AS|AL|AX) \(([^)]*)\)", c[1]):
        parts[m.group(1)]=set(re.findall(r"(?:AE|AS|AL|AX)-\d+", m.group(2)))
    sec10[t]=parts
for t in sorted(set(derived)|set(sec10)):
    d={p:sorted(v) for p,v in derived.get(t,{}).items()}
    s10={p:sorted(v) for p,v in sec10.get(t,{}).items()}
    print(t, "SAME" if d==s10 else "DIFF", "\n   n.5:", d, "\n   10 :", s10)
