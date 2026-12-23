"""grpc.py: group (c) of D-67: AUDIT records of A01 to A13 whose Owner text names A16 and that have no A16 owner-row entry; and table rows naming A16. Read-only."""
import re,glob,os,sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"items.py")).read().split('if __name__')[0])
cov={}
for t,x in POP: cov.setdefault(t,set()).add(x)
O=[];R2=[];sec_only=[]
for t in ["A%02d"%i for i in range(1,14)]:
    raw=open(aud(t),encoding="utf-8").read().split("\n"); J=[]
    for n,l in enumerate(raw,1):
        if J and J[-1][2] and re.match(r"^\s+\S",l) and not re.match(r"^\s*([-*|#]|\d+\.) ",l): J[-1][1]+=" "+l.strip()
        else: J.append([n,l,bool(re.match(r"^\s*(?:[-*] )?(?:\*\*)?Owner[^:|]{0,60}:",l))])
    hid=head=""
    for n,l,ow in J:
        m=re.match(r"^#{2,6} (.*)",l)
        if m: head=m.group(1); h=re.match(r"\**([A-Z]{1,3}-?\d{2}[a-z]?|IS-[\d.]+)\b",head); hid=h.group(1) if h else ""
        if ow and re.search(r"\bA16\b",l): O.append((t,hid,n,head,l.strip()))
        elif l.startswith("|"):
            c=cells(l); r=re.match(r"\**([A-Z]{1,3}-?\d{2,3}[a-z]?)\**$",c[0]) if c else None
            if r and re.search(r"\bA16\b",l): R2.append((t,r.group(1),n,c,l))
print("OWNER LINES",len(O)); u=[o for o in O if o[1] not in cov.get(o[0],())]; print(" covered",len(O)-len(u),"not",len(u))
for t,h,n,head,l in u: print("  O",t,h or "?","L%d"%n,"|",head[:170],"|",l[:260])
seen={(o[0],o[1]) for o in O}
v=[r for r in R2 if r[1] not in cov.get(r[0],()) and (r[0],r[1]) not in seen]
print("TABLE ROWS",len(R2),"not covered",len(v))
if len(sys.argv)>1:
    for t,i,n,c,l in v:
        last="A16" in c[-1]
        print("  R",t,i,"L%d"%n,"OWN" if last else "txt",len(c),"|"," | ".join(x[:110] for x in c[1:3]),"| LAST:",c[-1][-160:])
