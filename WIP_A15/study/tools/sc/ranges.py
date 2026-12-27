"""ranges.py EVFILE-KEY [SECTION ...]: adds the ranges that chk.py printed for this evidence file to tools/fi/second.txt (short names of A15's own files only)."""
import sys,re,subprocess
sys.path.insert(0,"/home/user/a15/study/tools/fi")
import cites15 as c
out=subprocess.run([sys.executable,"-B","/home/user/a15/study/tools/sc/chk.py",*sys.argv[1:],"-a"],capture_output=True,text=True).stdout
A15=set(x.strip() for x in open("/home/user/a15/study/tools/a15_paths_from_index.txt"))
P="/home/user/a15/study/tools/fi/second.txt"
got={}; prev=None; gap=False
for l in out.split("\n"):
    if l.strip()=="…": gap=True; continue
    m=re.match(r"   (\S+?):(\d+)  ?",l) or re.match(r"   (\S+?):(\d+)$",l)
    if not m: prev=None; gap=False; continue
    k,n=m.group(1),int(m.group(2))
    if k not in c.SH:
        q=c.full(k)
        if q.startswith(("NOT","AMB")) or q not in A15: prev=None; continue
        k=q
    s=got.setdefault(k,set())
    if gap and prev and prev[0]==k and n>prev[1]: s.update(range(prev[1],n))
    elif prev and prev[0]==k and 0<n-prev[1]<=2: s.update(range(prev[1],n))
    s.add(n); prev=(k,n); gap=False
L=open(P).read().split("\n"); have={}
for i,l in enumerate(L):
    if l.startswith("#") or "|" not in l: continue
    k,r=[x.strip() for x in l.split("|",1)]; have[k]=(i,r)
def fmt(s):
    s=sorted(s); o=[]; a=b=None
    for x in s:
        if a is None: a=b=x
        elif x<=b+1: b=x
        else: o.append((a,b)); a=b=x
    if a is not None: o.append((a,b))
    return ", ".join(f"{a}-{b}" if a!=b else str(a) for a,b in o)
for k,s in got.items():
    if k in have:
        i,r=have[k]
        if r=="all": continue
        for x in r.split(","):
            x=x.strip()
            if x: a,_,b=x.partition("-"); s.update(range(int(a),int(b or a)+1))
        L[i]=f"{k} | {fmt(s)}"
    else: L.append(f"{k} | {fmt(s)}")
open(P,"w").write("\n".join(x for x in L if x)+"\n"); print({k:len(s) for k,s in got.items()})
