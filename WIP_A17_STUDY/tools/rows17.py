exec(open("/home/user/a17/study/tools/oth17.py").read().split('print("OWNER lines"')[0].replace("m=sys.argv[1]",""))
import re
ot={tuple(l.split("|")[:2]) for l in open("map/ot26.txt")} if os.path.exists("map/ot26.txt") else set("x")
ot26=[('A01','C14'),('A02','F-06'),('A02','F-26'),('A02','K-15'),('A03','H-18'),('A03','N-08'),('A03','N-13'),('A03','E-15'),('A03','E-16'),('A03','G-03'),('A03','G-16'),('A03','G-28'),('A03','G-29'),('A03','Z-25'),('A04','CL-02'),('A04','TT-01'),('A04','TT-12'),('A04','TT-13'),('A04','TT-14'),('A05','IN-12'),('A05','IR-14'),('A05','XC-09'),('A06','WI-24'),('A06','XA-05'),('A08','FC-03'),('A12','EJ-04')]
A=[];B=[];C=[]
for t,c,n,l in rows:
    k=c.strip("* `")
    rid=re.fullmatch(r"[A-Z]{1,3}-?\d+[a-z]?",k); 
    if k=="A17" : B.append((t,n)); continue
    if re.match(r"(A\d\d(, | and |\b))*.*\bA17\b",k): C.append((t,k,n)); continue
    if rid:
        if (t,k) in cov or (t,k) in ot26: continue
        A.append((t,k,n))
    else: C.append((t,k[:50],n))
print("rows",len(rows)); print("record rows not covered",len(A),A); print("own hand-off rows A17",len(B),B); print("other rows",len(C)); 
for x in C: print("  ",x)
