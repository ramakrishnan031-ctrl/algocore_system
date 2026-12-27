# Reading aid: full text around "A15" of named record lines. Usage: linesof.py KIND TOPIC:l1,l2 ... ; W = width on each side
import re,sys,os
args=sys.argv[1:]; sys.argv=["x"]
import mentions15 as M
W=int(os.environ.get("W","260")); kind=args[0]
for a in args[1:]:
    t,ns=a.split(":"); f=M.files(kind,t if kind in("rec","audit","study","ev") else None)[0]
    L=open(f,encoding="utf-8").read().split("\n")
    for n in map(int,ns.split(",")):
        l=L[n-1]; out=[]; last=-1
        for m in re.finditer(r"\bA15\b",l):
            s=max(0,m.start()-W); e=min(len(l),m.end()+W)
            if s<=last: out[-1]=(out[-1][0],e)
            else: out.append((s,e))
            last=e
        print(f"{t} L{n}: "+" ||| ".join(l[s:e] for s,e in out)+"\n")
