import re
D=open('/home/claude/a10_fieldwork/A10_INVESTIGATION_DIRECTION_REV1_2026-12-09.txt',encoding='utf-8').read().split('\n')
A=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md',encoding='utf-8').read().split('\n')
direc={}; owner=None
for l in D[120:310]:
    m=re.match(r'^(A0\d) -> A10 \((\d+)\)',l)
    if m: owner=m.group(1); continue
    m=re.match(r'^  - ([A-Z0-9]+-\d+[a-z]?|C36a) \| (.*)$',l)
    if m and owner:
        parts=[x.strip() for x in m.group(2).split(' | ')]
        direc[owner+' '+m.group(1)]=parts
print('direction items', len(direc))
def norm(s): return re.sub(r'\s+',' ',s.replace('"','').replace('…','(…)').replace('...','(…)')).strip()
def table(start,end):
    s=next(i for i,l in enumerate(A) if l.startswith(start)); e=next(i for i,l in enumerate(A) if l.startswith(end))
    return [(i+1,[x.strip() for x in re.split(r'(?<!\\)\|',A[i])[1:-1]]) for i in range(s,e) if A[i].startswith('|') and not A[i].startswith('|---')]
def key(c):
    m=re.match(r'^(A0\d) ([A-Z0-9]+-\d+[a-z]?|C36a)',c)
    if m: return m.group(1)+' '+m.group(2)
    m=re.match(r'^([A-Z0-9]+-\d+[a-z]?|C36a) \((A0\d)',c)
    if m: return m.group(2)+' '+m.group(1)
for p,(a,b) in {'AE':('#### 5.2.3','### 5.3'),'AS':('#### 6.2.3','### 6.3'),'AL':('#### 7.2.3','### 7.3'),'AX':('#### 8.2.3','#### 8.2.4')}.items():
    rows=table(a,b); eq=0; diff=[]
    for n,c in rows:
        k=key(c[0])
        if not k: continue
        d=direc.get(k)
        if d is None: diff.append((n,k,'NOT IN DIRECTION')); continue
        want=norm('; '.join(d))
        if p=='AX':
            got=c[0]
            diff.append((n,k,'AX label: '+got+' || direction: '+' | '.join(d)))
            continue
        got=norm(c[1])
        # compare ignoring the (…) elision text: check that each direction field's leading text appears
        ok=all(norm(f).split('(…)')[0].strip().rstrip(',;') in got for f in d)
        if ok: eq+=1
        else: diff.append((n,k,'GOT: '+got[:200]+' || WANT: '+want[:200]))
    print(p,'rows',len(rows)-1,'equal',eq)
    for x in diff: print('   ',x)
