import sys,re; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *; from text import blocks
B={}
for k in (1,2,3,4): B.update(blocks(EV[k],True))
for pat in sys.argv[1:]:
    hits=[s for s,l in B.items() if re.search(pat,' '.join(l))]
    print(pat,'->',hits)
