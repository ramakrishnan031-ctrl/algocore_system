import re
D="/home/user/a12_work/audit/"
A=open(D+"assembled/A12_AUDIT_2026-12-21.md").read(); I=open(D+"assembled/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md").read()
n=0; ids=[]
for f in ("res1.txt","res2.txt"):
    for l in open(D+"resolution/"+f):
        l=l.rstrip("\n")
        if not l: continue
        p=l.split("~"); assert len(p)==4,l
        ids.append(p[0]); src=A; k=p[3]
        if k.startswith("I:"): src=I;k=k[2:]
        if k not in src: print(p[0],"|",p[1],"| NOT FOUND:",k); n+=1
exp=[f"C-{i:03d}" for i in range(1,150)]+[f"C{x}-{i:03d}" for x in "AB" for i in range(1,7)]
print(len(ids),ids==exp,"not found",n)
