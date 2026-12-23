"""edit.py FILE EDITS.py: exact replacements; each old text must occur exactly once."""
import sys,runpy
t=open(sys.argv[1],encoding='utf-8',newline='').read(); E=runpy.run_path(sys.argv[2])['E']
for a,b in E:
    assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
open(sys.argv[1],'w',encoding='utf-8',newline='').write(t); print('EDITS',len(E))
