import sys, re, json
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
R=lines("AFR"); s,e=section_range(R,"### A10 treatment decisions")
bul={}
for i in range(s-1,e):
    m=re.match(r"^- \*\*((?:AE|AS|AL|AX)-\d+) — (.*?)\*\* (.*)$", R[i])
    if m: bul[m.group(1)]=(i+1,m.group(2),m.group(3))
print("bullets:", len(bul), sorted(bul))
considered={"AE-02","AE-03","AE-04","AE-06","AE-07","AE-08","AE-11","AE-16","AE-36","AS-02","AS-05","AS-06","AS-07","AS-09","AS-10","AS-12","AS-15","AL-01","AL-02","AL-04","AL-06","AL-08","AX-01","AX-02"}
print(len(considered))
for rid,(ln,t,txt) in sorted(bul.items()):
    m=re.search(r"The finding's classification is unchanged, and ([^.]*)\.", txt)
    kd=m.group(1) if m else "(no clause)"
    tag="CONSIDERED" if rid in considered else "-"
    print(f"{rid} L{ln} [{tag}] {kd}")
