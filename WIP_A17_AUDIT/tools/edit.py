"""edit.py FILE EDITS.py : EDITS.py holds E=[(old,new),...]; each old must occur exactly once."""
import sys,runpy
f=sys.argv[1]; E=runpy.run_path(sys.argv[2])["E"]
t=open(f,encoding="utf-8").read(); bad=0
for i,(o,n) in enumerate(E):
    c=t.count(o)
    if c!=1: print("EDIT",i,"count",c,repr(o[:80])); bad+=1
    else: t=t.replace(o,n)
if bad: sys.exit("NOT WRITTEN")
open(f,"w",encoding="utf-8").write(t); print("OK",len(E),"edits")
