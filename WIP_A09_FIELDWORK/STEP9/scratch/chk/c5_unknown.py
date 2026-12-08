import re
from src import *
L15,_=a15(); rows,_,_=afr_rows()
RL=RECT.split('\n')
s=next(i for i,l in enumerate(RL) if l.startswith('| Record | Result, as headed in AUDIT 15 (b)'))
n=0
for l in RL[s+2:]:
    if not l.startswith('|'): break
    c=[x.strip().replace('\\|','|') for x in re.split(r'(?<!\\)\|',l)[1:-1]]
    k=c[0]; n+=1
    assert c[1]==L15[k]['head'],(k,c[1],L15[k]['head'])
    t=c[2]; full=L15[k]['title']
    ok = full.startswith(t[:-4]) if t.endswith(' (…)') else t==full
    if not ok: print('TITLE',k)
    print(k,'| REC:',c[3],'\n    AFR:',rows[k][12][:400])
print(n)
