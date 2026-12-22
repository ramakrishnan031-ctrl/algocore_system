import sys
sys.path.insert(0,'/home/user/a12_work/audit/tools')
from records import parse
recs=parse(['part_AM.md','part_EQ.md','part_AR.md','part_EJ.md'])
for r in recs:
    if r['id'] in sys.argv[1:]:
        print(r['id'], '::', r['fields']['Result and classification'][:600]); print()
