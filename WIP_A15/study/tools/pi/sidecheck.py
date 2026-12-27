"""sidecheck.py: every owner item has one side text with five fields, a valid disposition and existing statements. Read-only."""
import re, glob, os, collections
H="/home/user/a15/study/tools/pi/"; ST=set()
for f in glob.glob("/home/user/a15/study/ev/*.md"):
    for l in open(f,encoding="utf-8"):
        m=re.match(r"- ([A-Z]{2}-[SUPQ]\d{2,3})\b",l)
        if m: ST.add(m.group(1))
def exp(t):
    out=[]
    for p in [x.strip() for x in t.split(",") if x.strip() and x.strip()!="–"]:
        m=re.fullmatch(r"([A-Z]{2}-[SU]\d{3}) to ([A-Z]{2}-[SU]\d{3})",p)
        if m:
            a,b=m.groups(); out+=[f"{a[:4]}{i:03d}" for i in range(int(a[4:]),int(b[4:])+1)]; continue
        out.append(p)
    return out
def load(names,n):
    D=collections.OrderedDict()
    for nm in names:
        for k,l in enumerate(open(H+nm,encoding="utf-8"),1):
            p=l.rstrip("\n").split("|")
            if len(p)!=n: print("FIELDS",nm,k,len(p)); continue
            key=tuple(p[:2]) if n==5 else p[0]
            if key in D: print("DOUBLE",key)
            D[key]=p
            for i in exp(p[-1]):
                if i not in ST: print("NO STATEMENT",nm,k,i)
            if n==5 and p[2] not in "RAC": print("DISP",nm,k,p[2])
            if p[-2].rstrip().endswith("."): print("FULL STOP",nm,k)
    return D
own=load(sorted(os.path.basename(x) for x in glob.glob(H+"side_owner_*.txt")),5)
want=[tuple(l.split()[:2]) for l in open(H+"map_owner.txt") if l.strip()]
print("owner texts",len(own),"wanted",len(want),"missing",[x for x in want if x not in own][:20],"extra",[x for x in own if x not in want][:20])
print("order as in the map:", list(own)==want)
for nm,mp in (("side_a11.txt","map_a11.txt"),("side_text.txt","map_text.txt"),("side_afr.txt","map_afr.txt")):
    if os.path.exists(H+nm):
        d=load([nm],5); w=[tuple(l.split()[:2]) for l in open(H+mp) if l.strip()]
        print(nm,len(d),"wanted",len(w),"missing",[x for x in w if x not in d][:20],"extra",[x for x in d if x not in w][:20],"order",list(d)==w)
if os.path.exists(H+"side_oir.txt"):
    d=load(["side_oir.txt"],3); w=[l.split()[0] for l in open(H+"map_oir.txt") if l.strip()]
    print("side_oir.txt",len(d),"wanted",len(w),"missing",[x for x in w if x not in d],"extra",[x for x in d if x not in w],"order",list(d)==w)
print("D:",collections.Counter(p[2] for p in own.values()))
