"""Every inherited row marked A (retained or mixed) must be answered in an INH line or in a record of the units."""
import sys,re,glob
sys.path[:0]=['/home/user/a15/study/audit']
import m2
R=m2.table(); T={f:open(f,encoding='utf-8').read() for f in glob.glob('/home/user/a15/study/audit/u/*.txt')}
inh=[]
for f,t in T.items():
    for l in t.splitlines():
        if l.startswith('@@INH '): inh.append((f[-7:-4].strip('/'),l[6:]))
def names(s):
    o=[];top=None
    for m in re.finditer(r'\b(?:(A\d\d) )?([A-Z]{1,2}-?\d+[a-z]?|[A-Z]-Q-\d+)\b',s):
        if m.group(1): top=m.group(1)
        if top: o.append(top+' '+m.group(2))
    return o
have={}
for u,l in inh:
    for n in names(l.split(' | ')[0]): have.setdefault(n,[]).append(u)
A=[r for r in R if r['d']=='A' and r['k'] in('R','M')]
print('A rows',len(A),'answered',sum(r['item'] in have for r in A)); print('NOT ANSWERED',[(r['item'],r['u']) for r in A if r['item'] not in have])
an={r['item'] for r in A}; print('INH beyond A rows',sorted(n for n in have if n not in an))
