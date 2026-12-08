import re
from src import *
L15,_=a15()
rows,hdr,_=afr_rows()
ents,summ,_=oir_entries()
RL=RECT.split('\n')
def unesc(s): return s.replace('\\|','|')
# group per finding from AFR treat cell
gmap={}
for k,c in rows.items():
    t=c[13]
    ms=re.findall(r'A09 batch (\d), group ([A-Z]{2}-[A-Z]), T3: treatment OPEN \(Open Issues Register (A09-\d\d)\)',t)
    if c[10].startswith('ISSUE'):
        if not ms: print('NO TREAT MATCH',k,t[:200]); gmap[k]=('PD-D','A09-40'); continue
        gs={(g,e) for b,g,e in ms}
        if len(gs)!=1: print('multi',k,gs)
        gmap[k]=list(gs)[0]
    if c[10].startswith('ISSUE') and not re.fullmatch(r'A09 batch \d, group [A-Z]{2}-[A-Z], T3: treatment OPEN \(Open Issues Register A09-\d\d\)',t): print('CELL',k,t)
# summary-table AUDIT IDs for A09-37..66
smap={}
for e,c in summ.items():
    if int(e[4:])>=37:
        for x in re.findall(r'[A-Z]{2}-\d+',c[1]): smap.setdefault(x,set()).add(e)
print('gmap',len(gmap),'agree with summary',all(smap.get(k)=={v[1]} for k,v in gmap.items()))
n=0;bad=0
for l in RL:
    m=re.match(r'\| ((?:PD|PS|RE|FL|LR|GA|XC)-\d+) \| (.*) \|$',l)
    if not m: continue
    c=[unesc(x.strip()) for x in re.split(r'(?<!\\)\|',l)[1:-1]]
    k=c[0]
    if len(c)==4 and re.match(r'[A-Z]{2}-[A-Z] \(A09-\d\d\)',c[3]):
        n+=1
        if c[1]!=L15[k]['head']: bad+=1; print('HEAD',k,c[1],'|',L15[k]['head'])
        t=c[2]; full=L15[k]['title']
        if t.endswith(' (…)'):
            if not full.startswith(t[:-4]): bad+=1; print('TITLE prefix',k)
        elif t!=full: bad+=1; print('TITLE',k,'\n R',t,'\n A',full)
        g,e=re.match(r'([A-Z]{2}-[A-Z]) \((A09-\d\d)\)',c[3]).groups()
        if gmap[k]!=(g,e): bad+=1; print('GROUP',k,c[3],gmap[k])
print('issue rows',n,'bad',bad)
