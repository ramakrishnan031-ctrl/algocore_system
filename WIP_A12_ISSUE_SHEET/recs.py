import re
t=open('/home/user/a12_work/issue_sheet/chatgpt_review.txt',encoding='utf-8').read()
s=t[t.index('P2 —'):t.index('TREATMENT GUIDANCE')]
CG={}
for m in re.finditer(r'(?ms)^(TG\d+) — ([^\n]*)\nRecommendation:\n(.*?)(?=^TG\d+ — |\Z)',s): CG[m[1]]=(m[2].strip(),m[3].strip())
