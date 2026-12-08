import re
exec(open('c11_stmts.py').read().split("cnt=collections")[0])
from src import *
def norm(s): return re.sub(r'\s+',' ',s.replace('“','"').replace('”','"').replace('’',"'").replace('−','-'))
# STUDY sections by top-level number
def study_sec(n):
    s=next(i for i,l in enumerate(SL) if l.startswith(f'## {n}. '))
    e=next((i for i,l in enumerate(SL) if i>s and re.match(r'## \d+\. ',l)),len(SL))
    return '\n'.join(SL[s:e])
RL=RECT.split('\n')
secmap={'## 3. ':[2],'### 4.1 ':[3],'### 4.2 ':[4],'### 4.3 ':[5],'### 4.4 ':[6],'### 4.5 ':[7],'### 4.6 ':[8],'### 4.7 ':[9],'### 4.8 ':[10],'### 4.9 ':[11],'### 4.10 ':[12],'## 5. ':[13,14],'## 8. ':[15,1]}
cur=None;out=[]
for i,l in enumerate(RL):
    for k in secmap:
        if l.startswith(k): cur=k
    if l.startswith('## 6. ') or l.startswith('## 7. ') : cur=None
    if l.startswith('## 9.'): break
    if cur is None or l.startswith('#') or not l.strip(): continue
    ctx=''.join(study_sec(n) for n in secmap[cur])
    for m in re.finditer(r'(P0\d-S\d{3})(?: to (P0\d-S\d{3}))?',l):
        a=m.group(1); b=m.group(2) or a
        p=a[:3]; ra=int(a[5:]); rb=int(b[5:])
        for j in range(ra,rb+1):
            k='%s-S%03d'%(p,j)
            if k in S: ctx+=S[k]['body']
    for m in re.finditer(r'\[refined: AUDIT ([^\]]*)\]',l): ctx+=AUD
    C=norm(ctx)
    L=norm(l)
    toks=set(re.findall(r'`([^`]+)`',L))|set(re.findall(r'(?<![\w.\-])(\d+(?:[.,]\d+)*)(?![\w])',L))|set(re.findall(r'"([^"]+)"',L))
    for t in toks:
        if t in C: continue
        if re.fullmatch(r'\d+',t) and int(t)<=20: continue
        out.append((i+1,cur.strip(),t))
for x in out: print(x)
print(len(out))
