import sys; sys.path.insert(0,'/home/user/a17/m5/tools')
from m5lib import *
R,M,S,A,G=records(),match_rows(),section12(),afr_rows(),groups(); summ,ent=oir(); PT,UN=points(); ST=statements(); I,C=is_rows()
print(len(R),len(M),len(S),len(A),len(G),len(summ),len(ent),len(PT),len(UN),len(ST),len(I),len(C))
from collections import Counter
print(Counter(k[:2] for k in ST), Counter(k[:2] for k in PT), Counter(k[:2] for k in UN))
for k,r in R.items(): 
    if list(r['f'])!=FIELDS: print(k,list(r['f']))
print(M['UN-30']); print([l for n,l in section('AUDIT','### 5.3 ')][:6])
for k in list(PT)[:3]+list(UN)[:2]: print(k,PT.get(k) or UN.get(k))
