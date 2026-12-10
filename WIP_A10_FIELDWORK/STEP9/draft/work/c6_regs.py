import sys,re
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
OLD="62d3e5e"
import difflib
for key in ["AFR","OIR","DR","TCR"]:
    a=show(PATHS[key],OLD).split("\n"); b=load(key).split("\n")
    print("=====",key, len(a), len(b))
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=="equal": continue
        print(f" {tag} old {i1+1}-{i2} new {j1+1}-{j2}")
        for l in a[i1:i2][:3]: print("   -", l[:150])
        for l in b[j1:j2][:3]: print("   +", l[:150])
