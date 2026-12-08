import re
from src import *
b=afr_treat_block()
ents,summ,_=oir_entries()
G=[];batch=None
for l in b:
    m=re.match(r'Batch (\d) of A09',l)
    if m: batch=m.group(1)
    if l.startswith('- **Group '):
        m=re.match(r'- \*\*Group ([A-Z]{2}-[A-Z]) — (.*?) \((\d+) findings?: ([^)]*)\)\.\*\* (.*)$',l)
        g,t,n,ids,rest=m.groups()
        oi=re.search(r'\(Open Issues Register (A09-\d\d)\)',rest).group(1)
        ch=rest[len("Rama's choice: "):rest.index(' (Open Issues Register')]
        # quote: last "..." after 'decision):' or 'input):'
        qm=re.search(r'(?:not a design decision|consideration input)\): "(.*)"\s*$',rest)
        q=qm.group(1) if qm else None
        fut=rest.find('Future-system'); 
        if fut<0: fut=rest.find('future-system suggestion'); 
        earlier=rest[:fut] if fut>=0 else rest
        G.append(dict(batch=batch,g=g,t=t,n=int(n),ids=[x.strip() for x in ids.split(',')],ch=ch,oi=oi,q=q,earlier=earlier,rest=rest))
print(len(G),sum(x['n'] for x in G),len({i for x in G for i in x['ids']}))
for x in G:
    if x['q'] is None: print('NOQUOTE',x['g'],x['rest'][-300:])
    if len(x['ids'])!=x['n']: print('N mismatch',x['g'])
RL=RECT.split('\n')
s=next(i for i,l in enumerate(RL) if l.startswith('| Batch, group — subject'))
rows=[]
for l in RL[s+2:]:
    if not l.startswith('|'): break
    rows.append([c.strip().replace('\\|','|') for c in re.split(r'(?<!\\)\|',l)[1:-1]])
print('rows',len(rows))
def norm(s): return s.replace('“','"').replace('”','"').replace('’',"'")
for x,r in zip(G,rows):
    exp0=f"{x['batch']}, {x['g']} — {x['t']}"
    if r[0]!=exp0: print('C0',x['g'],r[0],'|',exp0)
    if r[1]!=f"{', '.join(x['ids'])} ({x['n']})": print('C1',x['g'])
    if r[2]!=f"{x['ch']} ({x['oi']})": print('C2',x['g'],r[2])
    ear=set(re.findall(r'\bA0[1-8] [A-Z]{1,3}-\d+\b|\bA0[1-8]-\d+\b',x['earlier']))
    got=set(c.strip() for c in r[3].split(',')) if r[3]!='—' else set()
    if ear!=got: print('C3',x['g'],'rec-only',got-ear,'src-only',ear-got)
    # any earlier-topic items in earlier text written without topic prefix after a topic? list all "XX-nn" not A09
    t=r[4]
    q=norm(x['q'] or '')
    if t.endswith(' (…)'):
        if not q.startswith(norm(t[:-4])): print('C4 prefix',x['g'],t[:80],'|',q[:80])
    elif norm(t)!=q: print('C4',x['g'])
    # OIR entry ids agree
    if set(re.findall(r'[A-Z]{2}-\d+',summ[x['oi']][1]))!=set(x['ids']): print('OIR ids',x['g'])
    if ents[x['oi']]['title'].find(x['g'])<0: print('OIR title lacks group',x['oi'],ents[x['oi']]['title'])
    # check that the "earlier" text says unchanged/not reopened
    if ear and not re.search(r'unchanged|not reopened|stay as recorded|stays as recorded',x['earlier']): print('NO unchanged wording',x['g'],x['earlier'][:300])
# treat-open table
s=next(i for i,l in enumerate(RL) if l.startswith('| Entry | Batch, group | Findings | Status'))
rows2=[]
for l in RL[s+2:]:
    if not l.startswith('|'): break
    rows2.append([c.strip().replace('\\|','|') for c in re.split(r'(?<!\\)\|',l)[1:-1]])
print('treat rows',len(rows2))
for x,r in zip(G,rows2):
    st=ents[x['oi']]['Status'].split(' New-system input:')[0]
    if r!=[x['oi'],f"{x['batch']}, {x['g']}",', '.join(x['ids']),st]: print('TO',x['g'],r)
import collections
print(collections.Counter(r[3] for r in rows2))
print('--- bare IDs in earlier text that are not A09 part IDs and not caught')
for x in G:
    e=x['earlier']
    caught=set(m.span() for m in re.finditer(r'\bA0[1-8] [A-Z]{1,3}-\d+\b',e))
    for m in re.finditer(r'(?<![A-Z0-9] )\b([A-Z]{1,3}-\d+)\b',e):
        tok=m.group(1)
        if tok[:2] in ('PD','PS','RE','FL','LR','GA','XC') and len(tok.split('-')[0])==2: continue
        if re.match(r'(D|A0\d|TG|T|G|IC|IS|RS|CD|P)\-?\d*',tok): 
            if tok.startswith(('D-','IC-','IS-','RS-','CD-')): continue
        ctx=e[max(0,m.start()-25):m.end()+5]
        if re.search(r'A0[1-8] '+re.escape(tok),ctx): continue
        print(x['g'],tok,'|',ctx)
