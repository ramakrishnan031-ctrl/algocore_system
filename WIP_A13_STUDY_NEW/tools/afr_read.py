"""Read the Audit Findings Register tables. Usage: python3 -I -B afr_read.py heads|items"""
import re,sys
A="/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md"
L=open(A,encoding="utf-8").read().split("\n")
def cells(l): return [c.strip().replace("\\|","|") for c in re.split(r"(?<!\\)\|",l)[1:-1]]
topic=None;hdr=None;rows={}
infind=False
for n,l in enumerate(L,1):
    m=re.match(r"## (A\d\d) ",l)
    if m: topic=m.group(1);infind=False
    if l.startswith("### "): infind=l.strip()==f"### {topic} findings"; hdr=None
    if infind and l.startswith("|"):
        c=cells(l)
        if set("".join(c))<=set("-: "): continue
        if hdr is None: hdr=c; rows[topic]={"_h":(n,hdr)}; continue
        rows[topic][c[0].strip("*")]=(n,c)
if __name__=="__main__" and sys.argv[1]=="heads":
    for t in rows: print(t,rows[t]["_h"][0],len(rows[t])-1,[f"{i}:{h}" for i,h in enumerate(rows[t]["_h"][1])])
