"""Part A of the record: label of each clause against the labels of the statements it cites."""
import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
ST=statements()
def lab(k):
    d,n=ST[k]; t=L[d][n-1]
    return re.findall(r"\b(FACT|INTERPRETATION|HISTORICAL|OPEN QUESTION|UNKNOWN / NOT ESTABLISHED)\b",t[:len(t)])
S=open(sys.argv[1]).read(); A=S[S.index("## 3. A12 in brief"):S.index("## 6. Refinements")]
for l in A.split("\n"):
    if l.startswith("|") or not l.strip(): continue
    l2=re.sub(r"\[refined:.*?\.\]","",l)
    parts=re.split(r"\b(FACT|INTERPRETATION|HISTORICAL)\b(?=[ :(])",l2)
    for a,b in zip(parts[1::2],parts[2::2]):
        for k in sorted(expand(b,r"(?:EM|RC|SN|INV)-S")):
            ls=lab(k); first=re.search(r"%s (?:FACT|INTERPRETATION|HISTORICAL|OPEN QUESTION)"%k,L[ST[k][0]][ST[k][1]-1])
            f=first[0].split()[-1] if first else "?"
            if f!=a: print(a,"cites",k,f,"|",sorted(set(ls)),"|",b[max(0,b.find(k)-110):b.find(k)] if k in b else "(range) "+b[:80])
