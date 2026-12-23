import sys; sys.path.insert(0,'/home/user/a16_work/registers/tools')
from a16lib import *
import collections
R,extra=records(); S=section11()
isu={i for i in S}
print(len(R),len(extra),extra[:3],len(S)); RR={i:R[i] for i in R if i in S}
print([i for i in S if i not in R], [i for i in R if i not in S][:60])
print([(i,[k for k in FIELDS if k not in R[i]['f']],[k for k in R[i]['f'] if k not in FIELDS]) for i in RR if set(R[i]['f'])!=set(FIELDS)])
bad=[(i,R[i]['title'][-80:],S[i]['result']) for i in RR if R[i]['title']!=S[i]['finding']+f" ({S[i]['result']})"]; print(len(bad),bad[:8])
print({k:max(len(R[i]['f'][k][1]) for i in RR) for k in FIELDS})
print(collections.Counter(S[i]['result'] for i in S))
print(list(RR)==list(S))
for i in ('CW-20',): 
  for k,v in R[i]['f'].items(): print(k,v)
print([ (i,R[i]['f']['Cross-reference'][1]) for i in ('JR-04','JR-05','CW-16','JR-14','JR-18')])
