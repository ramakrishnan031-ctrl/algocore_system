import sys,re,json
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
R=lines("AFR"); s,e=section_range(R,"### A10 treatment decisions")
bul={}
for i in range(s-1,e):
    m=re.match(r"^- \*\*((?:AE|AS|AL|AX)-\d+) — (.*?)\*\* (.*)$", R[i])
    if m: bul[m.group(1)]=(i+1,m.group(2),m.group(3))
ents=json.load(open("oir_entries.json")); afr_map=json.load(open("afr_map.json"))
def cons(txt):
    m=re.search(r"Phase 2 consideration \((.*?)\): \"(.*?)\"(?=[ ]|$)", txt)
    # find the parenthetical source: from 'Phase 2 consideration (' to the matching '): "'
    i=txt.find("Phase 2 consideration (")
    if i<0: return None,None
    j=txt.find('): "', i)
    src=txt[i+len("Phase 2 consideration ("):j]
    k=j+4
    # consideration ends at '"' followed by space+capital or end, take up to the first '." ' or '"' before ' In ' etc: use the closing quote that is followed by ' ' and an uppercase letter or end of string
    # nesting-aware close (fixed 10-Dec-2026 at the self-check: an inner quote followed by ")" ended two texts early)
    depth=0
    for j in range(k,len(txt)):
        if txt[j]!='"': continue
        prev=txt[j-1]
        if prev in " (\u2014[": depth+=1
        elif depth>0: depth-=1
        else: return src, txt[k:j]
    return src, txt[k:]
out={}
diffs=0
for rid,(ln,title,txt) in bul.items():
    src_a,c_a=cons(txt)
    eid=afr_map[rid][2]
    res=ents[eid]["Resolution"][1]
    src_o,c_o=cons(res)
    same = c_a==c_o
    if not same: diffs+=1; print("DIFF", rid, eid, "\n  AFR:", (c_a or "")[:200], "\n  OIR:", (c_o or "")[:200])
    cf_a = "carried forward, not approved" in src_a if src_a else False
    out[rid]={"eid":eid,"afr_line":ln,"oir_line":ents[eid]["Resolution"][0],"src_afr":src_a,"src_oir":src_o,"text":c_a,"same_text":same,"src_same":src_a==src_o}
    if src_a!=src_o: print("SRC DIFF", rid, "\n  AFR:", src_a[:300], "\n  OIR:", src_o[:300])
print("compared", len(out), "text diffs", diffs)
# AX-06
src,c=cons(ents["A10-41"]["Resolution"][1]); out["AX-06"]={"eid":"A10-41","oir_line":ents["A10-41"]["Resolution"][0],"src_oir":src,"text":c}
print("A10-41 src:", src[:400]); print("A10-41 text:", c[:300])
json.dump(out,open("considerations.json","w"),ensure_ascii=False,indent=0)
# carry-forward marker counts
import collections
print(collections.Counter(("CARRIED FORWARD — NOT APPROVED; Phase 2 consideration only." in (v.get("src_afr") or v.get("src_oir") or "")) for v in out.values()))
