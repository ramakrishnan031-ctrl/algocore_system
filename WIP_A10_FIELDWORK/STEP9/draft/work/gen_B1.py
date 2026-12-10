import sys,re,json
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
R=lines("AFR"); s,e=section_range(R,"### A10 treatment decisions")
bul={}
for i in range(s-1,e):
    m=re.match(r"^- \*\*((?:AE|AS|AL|AX)-\d+) — (.*?)\*\* (.*)$", R[i])
    if m: bul[m.group(1)]=(i+1,m.group(3))
amap=json.load(open("afr_map.json"))
order=["AE-02","AE-03","AE-04","AE-06","AE-07","AE-08","AE-11","AE-16","AE-36","AS-02","AS-05","AS-06","AS-07","AS-08","AS-09","AS-10","AS-12","AS-15","AL-01","AL-02","AL-04","AL-06","AL-08","AX-01","AX-02"]
rows=[]
for r in order:
    ln,txt=bul[r]
    m=re.search(r"The finding's classification is unchanged, and ([^.]*)\.", txt)
    rows.append(f"| {r} | {m.group(1)} (Audit Findings Register line {ln}) | {amap[r][2]} |")
src=open("sec_B1_src.md").read()
assert "@@KD_TABLE@@" in src
open("sec_B1.md","w").write(src.replace("@@KD_TABLE@@","\n".join(rows)))
print(len(rows))
