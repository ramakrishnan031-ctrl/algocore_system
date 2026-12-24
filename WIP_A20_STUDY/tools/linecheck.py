"""Every named citation must exist in the file (length). Usage: linecheck.py FILE..."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cites
R="/home/user/a20/plain/"; n=bad=0; cache={}
for f in sys.argv[1:]:
    for i,l in enumerate(open(f,encoding="utf-8"),1):
        for p,(a,b) in cites.find(l):
            n+=1
            if p not in cache: cache[p]=open(R+p,encoding="utf-8").read().count("\n")+1 if os.path.exists(R+p) else None
            if cache[p] is None or not (0<a<=b<=cache[p]): bad+=1; print("BAD",os.path.basename(f),i,p,a,b,cache[p])
print("CITATIONS",n,"BAD",bad)
