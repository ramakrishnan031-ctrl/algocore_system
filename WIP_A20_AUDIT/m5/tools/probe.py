import sys; sys.path.insert(0,'/home/user/a20/m5/tools')
from m5lib import *
R=records();M=match_rows();S=section13();A=afr_rows();G=groups();s,e=oir();P_,U_=points();ST=statements();I,IC=is_rows()
print(len(R),len(M),len(S),len(A),[ (g['id'],g['n'],g['ids']) for g in G],list(e),len(P_),len(U_),len(ST),len(I),len(IC))
print({k:len([x for x in ST if x[:2]==k]) for k in EV}); print(P_['PF-P01'],U_)
print(A['TR-01'][1]); print(G[0]['text']); print(e['A20-01']['f']); print(s)
