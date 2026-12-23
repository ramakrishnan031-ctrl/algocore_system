import sys; sys.path.insert(0,'/home/user/a13_work/registers/tools')
from a13lib import *
R,extra=records(); S=section11(); print(len(R),len(extra),extra[:3],len(S),list(R)==list(S))
print([ (i,[k for k in FIELDS if k not in R[i]['f']]) for i in R if set(R[i]['f'])!=set(FIELDS)])
bad=[(i,R[i]['title'][-60:],S[i]['result']) for i in R if R[i]['title']!=S[i]['finding']+f" ({S[i]['result']})"]; print(len(bad),bad[:5])
import collections
print({k:max(len(R[i]['f'][k][1]) for i in R) for k in FIELDS})
print(collections.Counter(R[i]['f']['Owner'][1] for i in R).most_common(8))
for i in ('RV-07','RV-01','RV-15','BK-04','RV-14'): print(i,R[i]['f']['Rama'][1])
