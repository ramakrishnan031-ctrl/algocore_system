import re,sys
t=open("/home/user/a12_work/audit/r1/A12_AUDIT_CHECKER_FINDINGS_2026-12-21.txt").read()
a,b=int(sys.argv[1]),int(sys.argv[2])
for l in t.split("\n"):
    m=re.match(r"C-(\d{3}) \|",l)
    if m and a<=int(m[1])<=b:
        f=[x.strip() for x in re.split(r" \| ",l)]
        print(f[0],f[1][0],"|",f[2][:90],"|",f[3][:300],"=>",f[-1][:170])
