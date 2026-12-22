import re,sys
t=open(f"/home/user/a12_work/audit/draft/part_{sys.argv[1]}.md").read()
a,b=int(sys.argv[2]),int(sys.argv[3])
for r in re.split(r"(?m)^##### ",t)[1:]:
    rid=r.split()[0]; n=int(rid[3:])
    if not a<=n<=b: continue
    print("#####",r.split("\n")[0])
    for f in ("Actual behaviour and effective value","Result and classification","Severity or impact","Cross-reference","Rama"):
        m=re.search(rf"- \*\*{f}:\*\* (.*)",r); print(f"[{f[:4]}] {m[1]}")
