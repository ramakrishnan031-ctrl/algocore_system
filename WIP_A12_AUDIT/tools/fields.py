import sys
sys.path.insert(0,'/home/user/a12_work/audit/tools')
from records import parse
recs={r['id']:r for r in parse(['part_AM.md','part_EQ.md','part_AR.md','part_EJ.md'])}
ids=sys.argv[2:]; fl=sys.argv[1].split(',')
for i in ids:
    for f in fl: print(i,f,'::',recs[i]['fields'].get(f,'')[:900])
    print()
