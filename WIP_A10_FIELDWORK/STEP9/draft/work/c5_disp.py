import sys,re,collections,json
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L=lines("AUDIT")
out={}
for sec in ["#### 5.2.1","#### 6.2.1","#### 7.2.1","#### 8.2.1","#### 5.2.2","#### 6.2.2","#### 7.2.2","#### 8.2.2"]:
    s,e=section_range(L,sec)
    rows=table_rows(L,s,e)
    hdr=rows[0][1]
    for ln,c in rows[1:]:
        d=dict(zip(hdr,c)); item=c[0]
        disp=d.get("Disposition") or d.get("Disposition (corrected at check)") or ""
        if not disp:
            for k in d:
                if k.lower().startswith("disposition"): disp=d[k]
        words=re.findall(r"\b(CONFIRMED|NOT CONFIRMED|EXTENDED|NARROWED|CORRECTED|SPLIT|REFINED|PARTLY CONFIRMED|ANSWERED|SUPERSEDED)\b", disp)
        out[item]={"sec":sec,"line":ln,"hdr":hdr,"words":words,"disp":disp,"rec":c[-1]}
print(len(out))
for k,v in out.items():
    print(k, v["sec"][5:], v["line"], "/".join(dict.fromkeys(v["words"])), "|", v["rec"][:70])
json.dump(out,open("disp.json","w"))
print(collections.Counter("/".join(dict.fromkeys(v["words"])) for v in out.values()))
