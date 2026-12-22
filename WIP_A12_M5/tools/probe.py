import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
R=records();M=match_rows();S12=section12();A=afr_rows();G=groups();s,e=oir();P_,U_=points();S=statements();I,C=is_rows()
print(len(R),len(M),len(S12),len(A),len(G),len(s),len(e),len(P_),len(U_),len(S),len(I),len(C))
from collections import Counter
print(Counter(k[:2] for k in S),Counter(k[:4] for k in P_),Counter(k[:4] for k in U_))
print({k:v[:12] for k,v in SHA.items()})
print([ (g['id'],g['n'],len(g['ids'])) for g in G])
