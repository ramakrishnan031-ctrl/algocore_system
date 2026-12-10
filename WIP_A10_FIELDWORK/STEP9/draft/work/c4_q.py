import sys, re, collections, json
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
A = load("AUDIT"); AL_=A.split("\n")
O = load("OIR"); ents=json.load(open("oir_entries.json")); afr_map=json.load(open("afr_map.json"))
# summary batch/item vs AFR
OL=O.split("\n")
for ln,c in [(ln,c) for ln,c in table_rows(OL,5907,6571) if re.match(r"^A10-\d\d$", c[0])]:
    m=re.search(r"batch-(\d) item (\d+)", c[1]); rid=re.match(r"^((?:AE|AS|AL|AX)-\d+)", c[1]).group(1)
    if rid in afr_map and afr_map[rid] and (afr_map[rid][0],afr_map[rid][1],afr_map[rid][2])!=(m.group(1),m.group(2),c[0]): print("SUMMARY MISMATCH", c[0], rid)
print("summary rows batch/item checked")
# AUDIT questions: section 11 bullets and sections 5.8/6.8/7.8/8.8
def qs(sec):
    s,e=section_range(AL_, sec); out=[]
    for i in range(s-1,e):
        m=re.match(r"^- \*\*([A-Z0-9-]+?)\s*\(([^)]*)\)[.:]?\*\*:? ?(.*)$", AL_[i])
        if m: out.append((i+1,m.group(1),m.group(2),m.group(3)))
    return out
for sec in ["### 5.8","### 6.8","### 7.8","### 8.8"]:
    for x in qs(sec): print(sec, x[0], x[1], x[2], "|", x[3][:80])
s11=[]
for sec in ["### 11.1","### 11.2","### 11.3","### 11.4"]:
    s,e=section_range(AL_,sec)
    for i in range(s-1,e):
        m=re.match(r"^- \*\*([A-Z0-9-]+?)\s*\(([^)]*)\)[.:]?\*\*:? ?(.*)$", AL_[i])
        if m: s11.append((sec,i+1,m.group(1),m.group(2),m.group(3)))
print("section 11 questions:", len(s11))
# compare n.8 vs 11 texts
n8={}
for sec in ["### 5.8","### 6.8","### 7.8","### 8.8"]:
    for x in qs(sec): n8[(sec[4],x[1])]=x[3]
sec11={}
for (sec,ln,qid,ref,txt) in s11: sec11[({"### 11.1":"5","### 11.2":"6","### 11.3":"7","### 11.4":"8"}[sec],qid)]=(ln,txt,ref)
for k,v in n8.items():
    t11=sec11[(k[0],k[1])][1]
    print("n.8 vs 11", k, "EQUAL" if v==t11 else "DIFF")
    if v!=t11: print("   n8:", v[-200:], "\n   11:", t11[-200:])
qmap={"A10-01":("5","Q5"),"A10-02":("5","Q6"),"A10-03":("5","Q4"),"A10-04":("5","Q3"),"A10-06":("5","Q2"),"A10-07":("5","Q1"),
      "A10-17":("6","AS-Q1"),"A10-23":("6","AS-Q2"),"A10-32":("7","Q1"),"A10-33":("7","Q2"),"A10-34":("7","Q2"),"A10-27":("8","Q1"),"A10-41":("8","Q2")}
for eid,(p,q) in qmap.items():
    qf=ents[eid]["Question or discrepancy"][1]
    aud=n8[(p,q)]
    quotes=re.findall(r"“([^”]+)”|\"([^\"]+)\"", qf)
    quotes=[a or b for a,b in quotes]
    res=[(qq[:60], qq in aud) for qq in quotes]
    print(eid, q, res)
# entries holding two answer fields
for eid,ent in ents.items():
    qf=ent["Question or discrepancy"][1]
    if "two answer fields" in qf or "(a)" in qf and "(b)" in qf: print("TWO/MULTI fields:", eid, qf[:220])
