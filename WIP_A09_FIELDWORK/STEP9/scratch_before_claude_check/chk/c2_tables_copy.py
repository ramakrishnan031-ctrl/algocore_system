import re
from src import *
RL=RECT.split('\n')
# lines of tables in record that should be identical to AUDIT lines
def tbl(lines,hdr_start):
    s=next(i for i,l in enumerate(lines) if l.startswith(hdr_start))
    out=[]
    for l in lines[s:]:
        if not l.startswith('|'): break
        out.append(l)
    return out
for h in ['| Part (section) | Items','| Part | "minor" only','| Group (STUDY section) |']:
    a=tbl(AL,h)
    hr=h.replace('Part (section) | Items','Part (AUDIT section) | Items allocated')
    r=tbl(RL,hr)
    print(h, len(a),len(r), 'body equal' if a[2:]==r[2:] else 'DIFF')
    if a[2:]!=r[2:]:
        for x,y in zip(a,r):
            if x!=y: print(' A:',x); print(' R:',y)
