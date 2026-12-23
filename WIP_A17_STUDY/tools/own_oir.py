exec(open("/home/user/a17/study/tools/items17.py").read().split('if __name__=="__main__"')[0])
import re
cov=set(POP); out=[]
for t in ["A%02d"%i for i in list(range(1,14))+[16]]:
    for x,(n,ls) in blocks(t).items():
        tx="\n".join(ls)
        if tx.startswith("|"): continue
        m=re.search(r"\*\*Owner[^*]*\*\*(.*?)(?=\n- \*\*|\n#|\n\n\*\*|\Z)",tx,re.S)
        if m and re.search(r"\bA17\b",m.group(1)): out.append((t,x,n))
print("owner fields naming A17",len(out),"covered",sum((a,b) in cov for a,b,_ in out)); print([f"{a} {b}" for a,b,_ in out if (a,b) not in cov])
f=R+"doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md"
E={};cur=None
for l in open(f,encoding="utf-8"):
    if l.startswith("## ") or l.startswith("### "):
        h=re.match(r"### (\S+) — (.*)",l); cur=None
        if h: cur=h.group(1); E[cur]=[h.group(2).strip(),{}]
    elif cur:
        r=re.match(r"\| ([^|]+) \| (.*) \|$",l.rstrip())
        if r: E[cur][1].setdefault(r.group(1),r.group(2))
own=[k for k,v in E.items() if re.search(r"\bA17\b",v[1].get("Owner",""))]
print("OIR",len(E),"own",len(own),own); print("other",[k for k,v in E.items() if k not in own and re.search(r"\bA17\b"," ".join(v[1].values())+v[0])])
P=r"\bdeploy|\bunit\b|service file|systemd|\bhook|copy[- ]protect|copy gate|security (monitor|watcher)|requirements\.txt|installed|logrotate|firewall|\bNTP\b|time zone|\.env\b|ssh|security\.yaml|pinned|chrony|resume\.sh"
for k,v in E.items():
    if k in own: continue
    m=re.search(P,v[0],re.I)
    if m: print("SUBJ",k,"|",v[0][:230],"|",v[1].get("Status","")[:80])
print("-----")
P2=r"deploy/(hooks|systemd|security|install|logrotate|setup|tools)|security_monitor|copy_gate|request_copy|approve_ssh|deploy_assert|deploy_preflight|DEPLOYMENT\.md|requirements\.txt|trading-system\.service|post-receive|pre-receive|copy-guard|security\.yaml|token-watcher\.service"
for k,v in E.items():
    if k in own: continue
    t=" ".join(v[1].values())+v[0]; m=[x.group(0) for x in re.finditer(P2,t)]
    if m: print(k,"|",v[0][:150],"|",sorted(set(m)),"|",v[1].get("Status","")[:110])
tot=0;c=0;L2=[]
for t in ["A%02d"%i for i in list(range(1,14))+[16]]:
    L=open(aud(t),encoding="utf-8").read().split("\n"); cur=None; i=0
    while i<len(L):
        l=L[i]
        if re.match(r"^#{1,6} ",l):
            h=re.match(r"^#{2,6} \**([A-Z]{1,3}-?\d+[a-z]?)\b",l); cur=h.group(1) if h else None
        if re.match(r"^- \*\*Owners?\b",l):
            j=i+1
            while j<len(L) and L[j].strip() and not re.match(r"^(- \*\*|#|\|)",L[j]): j+=1
            if re.search(r"\bA17\b"," ".join(L[i:j])):
                tot+=1; ok=(t,cur) in cov; c+=ok
                if not ok: L2.append((t,cur,i+1))
        i+=1
print("OWNER FIELDS",tot,"covered",c,"other",len(L2),L2)
