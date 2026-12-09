import re, csv, collections
A=open('/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md',encoding='utf-8').read().split('\n')
man={r['item']:r for r in csv.DictReader(open('/home/claude/a10_fieldwork/AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv',encoding='utf-8'),delimiter='\t')}
def rows(start,end):
    s=next(i for i,l in enumerate(A) if l.startswith(start)); e=next(i for i,l in enumerate(A) if l.startswith(end))
    out=[]
    for i in range(s,e):
        l=A[i]
        if l.startswith('|') and not l.startswith('|---') and not l.startswith('| Item'):
            out.append((i+1,[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]))
    return out
for name,(a,b) in {'2.2':('### 2.2','### 2.3'),'2.3':('### 2.3','### 2.4'),'2.4':('### 2.4','### 2.5')}.items():
    R=rows(a,b); items=[c[0] for _,c in R]
    bad=[x for x in items if x not in man]
    dup=[k for k,v in collections.Counter(items).items() if v>1]
    partmis=[]
    for n,c in R:
        pcol=c[1] if name!='2.4' else c[2]
        p=pcol.split()[0]
        if c[0] in man and man[c[0]]['part']!=p: partmis.append((n,c[0],p,man[c[0]]['part']))
    print(name,'rows',len(R),'not in manifest',bad,'dups',dup,'part mismatches',partmis)
    if name=='2.4':
        kinds=collections.Counter()
        for n,c in R:
            d=c[3]; p=c[2].split()[0]
            k='pointer' if d.startswith('pointer') else ('inline' if d.startswith('inline') else 'record')
            kinds[(p,k)]+=1
        print('  by kind', {p:(kinds[(p,'record')],kinds[(p,'pointer')],kinds[(p,'inline')]) for p in ['AE','AS','AL','AX']}, 'totals', sum(v for (p,k),v in kinds.items() if k=='record'), sum(v for (p,k),v in kinds.items() if k=='pointer'), sum(v for (p,k),v in kinds.items() if k=='inline'))
