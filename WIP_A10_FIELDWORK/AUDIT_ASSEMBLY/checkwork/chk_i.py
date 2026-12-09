# Assembly checker: recount results per part from record result fields and MATCH table rows.
import re, collections
A=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md',encoding='utf-8').read().split('\n')
def sec_bounds(start, end):
    s=next(i for i,l in enumerate(A) if l.startswith(start)); e=next(i for i,l in enumerate(A) if l.startswith(end)); return s,e
res={}
for p,(a,b,c) in {'AE':('### 5.3 ','### 5.4 ','### 5.5 '),'AS':('### 6.3 ','### 6.4 ','### 6.5 '),'AL':('### 7.3 ','### 7.4 ','### 7.5 '),'AX':('### 8.3 ','### 8.4 ','### 8.5 ')}.items():
    s,e=sec_bounds(a,b); cur=None
    for i in range(s,e):
        l=A[i]
        m=re.match(r'^##### ((?:AE|AS|AL|AX)-\d+) ',l)
        if m: cur=m.group(1); res[cur]=None; continue
        if cur and l.startswith('- **Result and classification'):
            body=l.split(':**',1)[1].strip()
            if body.startswith('UNKNOWN'): res[cur]='UNKNOWN'
            elif body.startswith('ISSUE'): res[cur]='ISSUE'
            elif body.startswith('MATCH'): res[cur]='MATCH'
            else: res[cur]='?'+body[:40]
    # AS-32 records observation
    s2,e2=sec_bounds(b,c)
    for i in range(s2,e2):
        m=re.match(r'^\| *((?:AE|AS|AL|AX)-\d+) *\|',A[i])
        if m:
            row=A[i]
            # result column: look for leading result word in any cell after the first
            cells=[x.strip() for x in re.split(r'(?<!\\)\|',row)[1:-1]]
            r='MATCH' if any(x.startswith('MATCH') for x in cells) else '?'
            if any(x.startswith('ISSUE') for x in cells): r='ISSUE?'
            res[m.group(1)]=r
for k,v in res.items():
    if v is None: res[k]='NONE'
c=collections.Counter((k[:2],v) for k,v in res.items())
for p in ['AE','AS','AL','AX']:
    print(p, {v:c[(p,v)] for v in ['ISSUE','UNKNOWN','MATCH','NONE'] if c[(p,v)]}, [k for k,v in res.items() if k.startswith(p) and v not in ('ISSUE','UNKNOWN','MATCH')])
tot=collections.Counter(v for v in res.values()); print('ALL',dict(tot), 'IDs', len(res))
