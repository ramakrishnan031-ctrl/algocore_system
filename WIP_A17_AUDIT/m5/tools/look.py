import sys; sys.path.insert(0,'/home/user/a13_work/m5/tools')
from m5lib import *
R,M,S,A,G=records(),match_rows(),section11(),afr_rows(),groups(); summ,ent=oir(); PT,UN=points(); ST=statements(); I,C=is_rows()
print(len(R),len(M),len(S),len(A),len(G),len(summ),len(ent),len(PT),len(UN),len(ST),len(I),len(C))
for k,v in SHA.items(): print(k,v)
print(PT['KW-P01'],UN['RR-U02']); 
for k in ('KE-04','KE-15','KE-20','KE-22','RV-10','BK-05','KE-19'): print(k, R[k]['title'][-60:],'|',R[k]['f']['Result and classification'][1][:200])
print(M['KE-39']); 
for g in G: print(g['id'],g['n'],g['ids'],g['text'][:60])
print(list(ent['A13-01']['f']))
