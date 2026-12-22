import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from tables import *
for i in ("AM-02","AM-06","EQ-13","EQ-21","AM-10","AM-12","EQ-22","AR-24","EJ-13"):
    print(i,'|',split_title(R[i]['title'])); print('  R:',R[i]['f']['Result and classification'][1]); print('  S:',R[i]['f']['Severity or impact'][1])
sv=[len(R[i]['f']['Severity or impact'][1]) for i in R]; print(sum(sv),max(sv))
print(corr()[0]); print(t_points()[0]); print(t_unk()[0])
k=Counter(split_title(R[i]['title'])[1] for i in R); print(k)
