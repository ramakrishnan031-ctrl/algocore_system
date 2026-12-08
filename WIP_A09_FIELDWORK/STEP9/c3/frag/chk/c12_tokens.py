import re
exec(open('c11_stmts.py').read().split("cnt=collections")[0])
from src import *
def norm(s): return re.sub(r'\s+',' ',s.replace('“','"').replace('”','"').replace('’',"'"))
BIG=norm(STU+AUD+'\n'.join(EV.values())+OIR+AFR+TCR+DR+SI)
RL=RECT.split('\n')
s=next(i for i,l in enumerate(RL) if l.startswith('## 3. A09 in brief')); e=next(i for i,l in enumerate(RL) if l.startswith('## 9. Method'))
miss=[]
for i in range(s,e):
    l=RL[i]
    if l.startswith('|'): continue
    toks=set(re.findall(r'`([^`]+)`',l))
    toks|=set(re.findall(r'(?<![\w.])(\d+(?:[.,]\d+)*\s?%?)(?![\w])',l))
    toks|=set(re.findall(r'\bL\d+(?: to L\d+)?',l))
    for t in toks:
        tn=norm(t)
        if tn in BIG: continue
        if re.fullmatch(r'L(\d+) to L(\d+)',t):
            a,b=re.findall(r'\d+',t)
            if f'L{a}' in BIG and (f'L{a}-{b}' in BIG or f'L{a} to L{b}' in BIG or f'L{a}-L{b}' in BIG): continue
        miss.append((i+1,t))
for x in miss: print(x)
print(len(miss))
