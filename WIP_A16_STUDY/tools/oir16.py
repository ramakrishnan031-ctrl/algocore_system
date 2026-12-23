import re,sys
f="/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md"
L=open(f,encoding="utf-8").read().split("\n")
ent=[];cur=None
for i,l in enumerate(L,1):
    if l.startswith("## ") or l.startswith("### "):
        if cur: ent.append(cur)
        m=re.match(r"### (\S+) — (.*)",l); cur=[m.group(1),m.group(2),i,[]] if m else None
    elif cur: cur[3].append((i,l))
if cur: ent.append(cur)
own=[];men=[]
def row(e,k):
    for i,l in e[3]:
        m=re.match(r"\| "+k+r" \| (.*) \|$",l)
        if m: return m.group(1)
    return ""
for e in ent:
    if re.search(r"\bA16\b",row(e,"Owner")): own.append(e)
    elif re.search(r"\bA16\b(?!-)",e[1]+"\n"+"\n".join(l for _,l in e[3])): men.append(e)
print("ENTRIES",len(ent),"OWNER",len(own),"MENTION",len(men))
w=int(sys.argv[1])
for e in own:
    print("==",e[0],"L%d"%e[2],e[1][:230]); print("  OWNER:",row(e,"Owner")[:200]); print("  STATUS:",row(e,"Status")[:w])
    for i,l in e[3]:
        m=re.match(r"\| ([^|]+) \| (.*) \|$",l)
        if m and m.group(1).strip() in("Question","Issue","What is open","Rama's answer","Rama's answers","Question or issue","Treatment","Decision"): print("  %s: %s"%(m.group(1),m.group(2)[:w]))
for e in men:
    print("--M",e[0],"L%d"%e[2],e[1][:200])
    for i,l in e[3]:
        if re.search(r"\bA16\b(?!-)",l): 
            k=l.find("A16"); print("   L%d …%s"%(i,l[max(0,k-130):k+130]))
