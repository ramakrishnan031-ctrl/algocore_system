import sys; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *
exp={1:[f'P1-S{i:03d}' for i in range(1,132)]+[f'P1-M{i:02d}' for i in range(1,8)],
2:[f'P2-S{i:03d}' for i in range(1,145)]+[f'P2-M{i:02d}' for i in range(1,8)],
3:[f'P3-S{i:03d}' for i in range(1,135)]+[f'P3-M{i:02d}' for i in range(1,7)]+[f'P3A-S{i:03d}' for i in range(1,22)]+['P3A-M01'],
4:[f'P5-S{i:03d}' for i in range(1,93) if i not in (54,55,56,57)]+[f'P5-M{i:02d}' for i in range(1,8)],
5:['P5-S054','P5-S055','P5-S056','P5-S057']}
allstarts={}
for k in range(1,7):
    s=starts(EV[k]); 
    for x,i in s: allstarts.setdefault(x,[]).append((k,i))
for k,ids in exp.items():
    got=[x for x,_ in starts(EV[k])]
    miss=[x for x in ids if x not in got]; extra=[x for x in got if x not in ids]
    dup=sorted({x for x in got if got.count(x)>1})
    print(k,'expected',len(ids),'starts',len(got),'missing',miss,'extra',extra,'dup',dup)
# cross-file duplicates
print('cross-file', {x:v for x,v in allstarts.items() if len({a for a,_ in v})>1})
# order check
for k,ids in exp.items():
    got=[x for x,_ in starts(EV[k])]
    seen=[];[seen.append(x) for x in got if x not in seen]
    sids=[x for x in seen if '-S' in x]
    exps=[x for x in ids if '-S' in x]
    print(k,'S-order same as draft order:', sids==exps)
print([ (k,i) for k,i in allstarts['P2-S054']])
