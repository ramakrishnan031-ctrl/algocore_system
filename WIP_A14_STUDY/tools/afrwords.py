import re,sys
sys.path.insert(0,"/home/user/a14/open/tools"); sys.argv=["x","/home/user/algocore_system","A14"]
import owntext, rows as R, final_c as F
A=R.afr(); W=owntext.run(); H=F.handed()
fal={"Q23","B-34","B-093"}
known=set((t,x) for t,s in H.items() for x in s)|set((t,x) for t,r in W.items() for x in r if x not in fal)
FP=re.compile(r"\balert(?:s|ed|ing)?\b|[Tt]elegram|[Nn]otif(?:y|ier|ies|ication)|[Ss]entinel|e-?mail|SMTP|message to the operator|operator (?:is|gets|learns)|no message",)
n=0
for k,c in A.items():
    if k in known: continue
    s=" | ".join(c[i] for i in (1,2,3,8))
    m=FP.findall(s)
    if m: n+=1; print(k[0],k[1],"|",c[10][:10],"|",",".join(sorted(set(x.lower() for x in m)))[:60],"|",c[3][:230])
print(n, len(A))
