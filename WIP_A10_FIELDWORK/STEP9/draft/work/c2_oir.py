import sys, re, collections, json
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
O = lines("OIR")
s,e = section_range(O, "## A10 — ")
print("OIR A10 section lines", s, e)
# summary rows
summ = [(ln,c) for ln,c in table_rows(O,s,e) if re.match(r"^A10-\d\d$", c[0])]
print("summary rows:", len(summ), "unique:", len(set(c[0] for ln,c in summ)))
# entries
ents = collections.OrderedDict(); cur=None
for i in range(s-1,e):
    l=O[i]
    m=re.match(r"^### (A10-\d\d) — (.*)$", l)
    if m: cur=m.group(1); ents[cur]={"_line":i+1,"_title":m.group(2)}; continue
    if cur and l.startswith("| ") and not l.startswith("| Field") :
        c=split_row(l)
        if len(c)>=2: ents[cur][c[0].strip()]=(i+1,"|".join(c[1:]).strip())
print("entries:", len(ents))
afr_map=json.load(open("afr_map.json"))
inv=collections.defaultdict(list)
for rid,v in afr_map.items():
    if v: inv[v[2]].append(rid)
for eid,ent in ents.items():
    ids=re.findall(r"\(((?:AE|AS|AL|AX)-\d+)", ent["_title"])
    q=ent.get("Question or discrepancy",(0,""))[1]
    named=sorted(set(re.findall(r"\b((?:AE|AS|AL|AX)-\d+)\b", q.split(":")[0])))
    pointing=sorted(inv.get(eid,[]))
    flag = "" if (ids==pointing) else "  <-- CHECK"
    print(eid, ent["_line"], "title IDs", ids, "| rows pointing", pointing, "| Q-head IDs", named, flag)
json.dump({k:{kk:(vv if isinstance(vv,(str,int)) else list(vv)) for kk,vv in v.items()} for k,v in ents.items()}, open("oir_entries.json","w"))
# summary row 'AUDIT IDs' column
for ln,c in summ:
    sid=re.findall(r"^((?:AE|AS|AL|AX)-\d+)", c[1])
    print(c[0], ln, c[1][:90], "|", c[3][:160])
