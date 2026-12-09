import sys,difflib; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *; from text import blocks
m={'P1':1,'P2':2,'P3':3,'P3A':3,'P5':4}
want=sys.argv[1:]
for sid in want:
    p=sid.split('-')[0]; d=blocks(DR[p]); e=blocks(EV[m[p]],True)
    print('#####',sid)
    for l in difflib.unified_diff(d[sid],e[sid],lineterm='',n=0): print(l[:400])
