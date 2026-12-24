"""Common base for the A14 ledger: the ordered lists of inherited items, taken from the registers and records with the opening's parsers (read-only)."""
import sys, re, glob
CL="/home/user/algocore_system"
_src=open("/mnt/project-files/a14/opening/tools/make_inherited_rev1.py",encoding="utf-8").read().split('if __name__ == "__main__":')[0]
_src=_src.replace('/home/user/a14/open/tools','/mnt/project-files/a14/opening/tools').replace('open("/home/user/a14/open/built/TOPIC_COMPLETION_REGISTER_2026-11-04.md"','open("%s/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md"'%CL)
_argv=sys.argv; sys.argv=["x",CL,"/tmp/x","00:00"]; g={}
exec(compile(_src,"opening","exec"),g); sys.argv=_argv
A=g["A"]; W=g["W"]; OWN=g["OWN"]; R=g["R"]; audit_row=g["audit_row"]; result=g["result"]; ID=g["ID"]; O=g["O"]; AF=g["AF"]; HD=g["HD"]; C=g["C"]; a11=g["a11"]
def owner_order():
    out=[]
    for t,v in OWN.items():
        raw=" ".join(c[-1] if t in ("A12","A13","A16","A17") else (c[1] if t=="A10" else " ".join(c[1:])) for ln,c in v)
        if t=="A20": raw=v[0][1][-1].split("; AUDIT")[0]
        out+= [(t,x) for x in re.findall(ID,raw)]
    return out
OWNER=owner_order(); assert len(OWNER)==104
A11=[("A11",x) for x in a11]; assert len(A11)==20
TEXT=[(t,x) for t,v in C.items() for x in v]; assert len(TEXT)==46
OIR=[i for i,_ in O]; assert len(OIR)==15
AFR=[k for k,c in AF]; assert len(AFR)==15
if __name__=="__main__":
    for nm,l in (("OWNER",OWNER),("A11",A11),("TEXT",TEXT)):
        print("##",nm)
        for t,x in l:
            k,s,ti=result(t,x); print(f"{t} {x} | {k[:24]} | {s[:46]} | {ti[:260]}")
    print("## OIR",OIR); print("## AFR",AFR)
