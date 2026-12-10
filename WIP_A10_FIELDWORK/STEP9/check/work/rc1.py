# Checker's independent re-check of step-9 C1 (AUDIT records vs Audit Findings Register).
import sys,re,collections;sys.path.insert(0,'.')
import lib
A=lib.lines('AUDIT'); F=lib.lines('AFR'); B=lib.blocks()
def res(k):
    s,e,L=B[k]
    for l in L:
        m=re.match(r'- \*\*Result and classification[^*]*:\*\* (.*)',l)
        if m: return m.group(1)
    for l in L:
        if 'Result' in l and l.startswith('- **'): return l
res_={k:res(k) for k in B}
kind=collections.Counter(); bypart=collections.defaultdict(collections.Counter)
for k,r in res_.items():
    t='ISSUE' if r and r.startswith('ISSUE') else ('UNKNOWN' if r and r.startswith('UNKNOWN') else 'OTHER:'+(r or '')[:40])
    kind[t]+=1; bypart[k[:2]][t]+=1
print('blocks',len(B),dict(kind)); print({p:dict(c) for p,c in bypart.items()})
# match tables
mt=collections.defaultdict(list)
for sec in ('5.4','6.4','7.4','8.4'):
    s=[i for i,l in enumerate(A) if l.startswith('### '+sec)][0]; e=[i for i,l in enumerate(A) if i>s and l.startswith('### ')][0]
    for i in range(s,e):
        m=re.match(r'\| ((?:AE|AS|AL|AX)-\d+) \|',A[i])
        if m: mt[sec].append((m.group(1),i+1))
print('match rows',{k:len(v) for k,v in mt.items()},sum(len(v) for v in mt.values()))
print('AS-21 row', [A[n-1][:160] for k,n in mt['6.4'] if k=='AS-21'])
# AFR table
s=1846; rows={}
for i in range(1846,1900):
    l=F[i]
    if not l.startswith('| '): break
    cells=re.split(r'(?<!\\)\|',l)[1:-1]
    rows[cells[0].strip()]=(i+1,[c.strip() for c in cells])
print('AFR rows',len(rows),'cols',collections.Counter(len(c) for _,c in rows.values()))
ids=set(rows); want={k for k,r in res_.items() if r and (r.startswith('ISSUE') or r.startswith('UNKNOWN'))}
print('one-to-one', ids==want, sorted(ids^want))
st=collections.Counter(c[14] for _,c in rows.values()); print('status',st)
print('UNKNOWN treatment', {k:c[13] for k,(n,c) in rows.items() if c[14].startswith('UNKNOWN')})
# title / classification
bad=[]
for k,(n,c) in rows.items():
    head=A[B[k][0]-1]; title=re.sub(r'^##### \S+ — ','',head)
    if c[3]!=title: bad.append((k,'title',c[3][:60],title[:60]))
    r=res_[k]; cl=re.sub(r' \(AUDIT line \d+\)$','',c[10]); cl0=cl.split(' (…)')[0]
    if not r.startswith(cl0[:80]): bad.append((k,'class',cl0[:80],r[:80]))
print('title/class mismatches',len(bad),bad[:6])
# AUDIT line refs
refs=0; badref=[]
for k,(n,c) in rows.items():
    for j,cell in enumerate(c):
        for m in re.finditer(r'\(AUDIT line (\d+)\)',cell):
            refs+=1; N=int(m.group(1))
            txt=cell[:m.start()].strip()
            txt=re.sub(r'^(?:the record gives the code path and the behaviour in one field: |in the same field as the code path)','',txt)
            seg=txt.split(' (…)')[0].strip()
            seg=re.split(r' \(AUDIT line \d+\)',seg)[-1].strip(' ;')
            probe=seg[:50]
            if probe and probe not in A[N-1]: badref.append((k,j,N,probe))
print('AUDIT line refs',refs,'not matched',len(badref)); [print(' ',x) for x in badref[:12]]
for k in ('AE-15','AS-13','AS-14','AL-10','AX-03'): print(k, rows[k][0], rows[k][1][12][:260])
