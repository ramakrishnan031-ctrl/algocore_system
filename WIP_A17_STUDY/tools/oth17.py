import re,sys
exec(open("/home/user/a17/study/tools/items17.py").read().split('if __name__=="__main__"')[0])
cov={(t,x) for t,x in POP}
print("POP",len(POP),{t:sum(1 for a,_ in POP if a==t) for t in dict.fromkeys(a for a,_ in POP)})
W=300
TT_=["A%02d"%i for i in list(range(1,14))+[16]]
own=[];rows=[];other=[]
for t in TT_:
    L=open(aud(t),encoding="utf-8").read().split("\n"); cur=None
    for n,l in enumerate(L,1):
        h=re.match(r"^#{2,6} \**([A-Z]{1,3}-?\d+[a-z]?)\b",l)
        if re.match(r"^#{1,6} ",l): cur=h.group(1) if h else None
        if not re.search(r"\bA17\b",l): continue
        if re.match(r"^(- |\* )?\**Owner",l.strip()):
            own.append((t,cur,n,l)); continue
        r=re.match(r"^\| *\**([^|]+?)\** *\|",l)
        if r: rows.append((t,r.group(1),n,l)); continue
        other.append((t,cur,n,l))
print("OWNER lines",len(own),"not covered",sum((t,c) not in cov for t,c,_,_ in own))
print("ROWS",len(rows),"OTHER",len(other))
m=sys.argv[1]
def ctx(l,w=W):
    out=[]
    for k in re.finditer(r"\bA17\b",l): 
        a,b=max(0,k.start()-w),k.end()+w
        if out and a<out[-1][1]: out[-1][1]=b
        else: out.append([a,b])
    return " … ".join(l[a:b].strip() for a,b in out)
if m=="own":
    for t,c,n,l in own:
        if (t,c) not in cov: print(t,c,"L%d"%n,ctx(l,260)); 
if m=="rows":
    for t,c,n,l in rows:
        k=c.strip("* `"); 
        if (t,k) in cov: continue
        print(t,"[%s]"%k[:60],"L%d"%n,"|",ctx(l,int(sys.argv[2]))[:int(sys.argv[3])])
if m=="other":
    for t,c,n,l in other:
        if (t,c) in cov: continue
        print(t,c,"L%d"%n,"|",ctx(l,int(sys.argv[2]))[:int(sys.argv[3])])
