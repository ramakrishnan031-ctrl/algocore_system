import re,collections
from src import *
b=sec(AL,lambda l:l.startswith('## Appendix A'),lambda l:l.startswith('## Appendix B'))
ents=[]
for l in b:
    if not l.startswith('- **'): continue
    m=re.match(r'- \*\*(.+?)\*\* \(part (\w\w), section ([\d.]+); records (.*?)\): (.*)$',l)
    if not m: print('NOPARSE',l[:150]); continue
    ents.append(m.groups())
print(len(ents))
kinds=collections.Counter('AP' if e[0].startswith('A09-AP') else 'U' if e[0].startswith('A09-U') else 'earlier' for e in ents)
print(kinds, collections.Counter(e[1] for e in ents))
# disposition words
W=collections.Counter()
for e in ents:
    d=e[4]
    for w in ['NOT CONFIRMED','CONFIRMED','EXTENDED','NARROWED','SPLIT']:
        pass
    found=set()
    dd=d
    if 'NOT CONFIRMED' in dd: found.add('NOT CONFIRMED'); dd=dd.replace('NOT CONFIRMED','')
    if re.search(r'CONFIRMED',dd): found.add('CONFIRMED')
    if re.search(r'EXTENDED|\bextended\b',dd): found.add('EXTENDED')
    if re.search(r'NARROWED|\bnarrowed\b',dd): found.add('NARROWED')
    if re.search(r'SPLIT',dd): found.add('SPLIT')
    if re.search(r'WIDENED|\bwidened\b',dd): found.add('WIDENED')
    for f in found: W[f]+=1
print(W)
# uppercase-only counting
W2=collections.Counter()
for e in ents:
    dd=e[4].replace('NOT CONFIRMED','#NC#')
    for w,pat in [('NOT CONFIRMED','#NC#'),('CONFIRMED','CONFIRMED'),('EXTENDED','EXTENDED'),('NARROWED','NARROWED'),('SPLIT','SPLIT'),('WIDENED','WIDENED')]:
        if pat in dd: W2[w]+=1
print('upper only',W2)
# compare to record table
RL=RECT.split('\n')
s=next(i for i,l in enumerate(RL) if l.startswith('| Entry | Owning part (AUDIT section)'))
rows=[]
for l in RL[s+2:]:
    if not l.startswith('|'): break
    rows.append([c.strip() for c in l.split('|')[1:-1]])
print('rows',len(rows))
order=['PD','PS','RE','FL','LR','GA','XC']
for e,r in zip(ents,rows):
    iid,part,secn,recs,disp=e
    if r[0]!=iid: print('ID',r[0],iid)
    if r[1]!=f'{part} ({secn})': print('PART',iid,r[1])
    ids=[]
    for x in re.findall(r'(?<![A-Z0-9] )\b(?:PD|PS|RE|FL|LR|GA|XC)-\d+\b',recs):
        if x not in ids: ids.append(x)
    got=[x.strip() for x in r[2].split(',')] if r[2] else []
    if got!=ids: print('RECS',iid,'rec',got,'src',ids,'|',recs[:200])
for e,r in zip(ents,rows):
    dd=e[4]; got=[x.strip() for x in r[3].split(';')]
    exp=[]
    for m in re.finditer(r'NOT CONFIRMED|CONFIRMED|EXTENDED|NARROWED|SPLIT|WIDENED|widened|narrowed|extended',dd):
        w=m.group(0).upper()
        if w not in exp: exp.append(w)
    if got!=exp: print('KW',e[0],got,exp)
    if 'not confirmed' in dd.lower().replace('NOT CONFIRMED',''): pass
# entries whose cell says a STUDY fact is wrong
for e in ents:
    if re.search(r'wrong|incorrect|NOT CONFIRMED',e[4]): print('WRONG?',e[0],e[4][:300])
