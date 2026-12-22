import re,sys
D="/home/user/a12_work/audit/draft/"
want=sys.argv[1].split(","); fld=sys.argv[2]
for w in want:
    t=open(D+f"part_{w[:2]}.md").read()
    m=re.search(rf"(?ms)^##### {w} .*?(?=^##### |^#### |^### |^## |\Z)",t)
    if not m: print(w,"none"); continue
    r=m.group(0)
    print("##",r.split("\n")[0][:300])
    for l in r.split("\n"):
        if re.search(fld,l[:60]): print("  ",l[:1500])
