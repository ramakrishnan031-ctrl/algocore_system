import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
S=statements()
def show(pre,a,b,skip=()):
    for i in range(a,b+1):
        k=f"{pre}-S{i:03d}"
        if k in S and k not in skip: print(L[S[k][0]][S[k][1]-1][:int(sys.argv[4]) if len(sys.argv)>4 else 900])
show(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
