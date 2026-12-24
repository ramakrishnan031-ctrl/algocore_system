"""refcheck.py: every statement ID that is cited exists, and every ID is defined once."""
import re,glob,sys
D={};fs=glob.glob("/home/user/a20/study/ev/*.md")+glob.glob("/home/user/a20/study/"+"root"+"/*.md")
for f in fs:
    for l in open(f,encoding="utf-8"):
        m=re.match(r"- ((?:PF|RC|PD|FI|PI)-[SUP]\d+)\b",l)
        if m: D.setdefault(m.group(1),[]).append(f.split("/")[-1])
dup={k:v for k,v in D.items() if len(v)>1}; bad=[];n=0
for f in fs:
    for i,l in enumerate(open(f,encoding="utf-8"),1):
        l2=l
        for m in re.finditer(r"\b(PF|RC|PD|FI|PI)-([SUP])(\d+)((?:(?:, | and | to |; )(?:[SUP])?\d{2,3}\b(?!-))*)",l2):
            ids=[(m.group(2),m.group(3))]+[(x or m.group(2),y) for x,y in re.findall(r"(?:, | and | to |; )([SUP]?)(\d{2,3})\b",m.group(4))]
            for a,b in ids:
                n+=1; k=f"{m.group(1)}-{a}{b}"
                if k not in D: bad.append((f.split("/")[-1][:30],i,k))
print("defined",len(D),"dup",dup,"cited",n,"missing",bad[:20])
