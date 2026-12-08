import re,collections
from src import *
RL=RECT
b41=sec(AL,lambda l:l.startswith('### 4.1 '),lambda l:l.startswith('### 4.2 '))
rows=[l for l in b41 if l.startswith('| A0')]
ids=[]
for l in rows:
    c=[x.strip() for x in l.split('|')[1:-1]]
    ids.append(c[0])
print(len(ids)); print(ids[:5])
# record list
m=re.search(r'\*\*The 76 owner-row items\*\* \(AUDIT 4.1\): (.*?)\. Each is counted once',RL)
rec=[]
for grp in m.group(1).split('; '):
    t=grp[:3]; rest=grp[4:]
    for x in re.split(r', | and ',rest):
        x=x.strip()
        if x: rec.append(t+' '+x)
print(len(rec))
norm=lambda s: s.split(' (')[0]
srcids=[norm(x) for x in ids]
print('rec-src',set(rec)-set(srcids),'src-rec',set(srcids)-set(rec))
print(collections.Counter(x[:3] for x in rec))
b42=sec(AL,lambda l:l.startswith('### 4.2 '),lambda l:l.startswith('### 4.3 '))
e=[ [x.strip() for x in l.split('|')[1:-1]] for l in b42 if l.startswith('| A0')]
print(len(e)); print([c[0] for c in e])
b43=sec(AL,lambda l:l.startswith('### 4.3 '),lambda l:l.startswith('### 4.4 '))
r=[ [x.strip() for x in l.split('|')[1:-1]] for l in b43 if re.match(r'\| (A0|D-)',l)]
print(len(r), collections.Counter(c[0][:3] if c[0].startswith('A0') else c[0] for c in r))
b44=sec(AL,lambda l:l.startswith('### 4.4 '),lambda l:l.startswith('## 5. '))
print('\n'.join(b44)[:3000])
