"""changes.py : what the separate check changed, first assembled text (c8c2d820) against the present files."""
import re,subprocess,glob,difflib
C="/home/user/a14/wipclone"; A="c8c2d820"; W="/home/user/a14/study/"
def old(p): return subprocess.run(["git","-C",C,"show",f"{A}:WIP_A14_STUDY/{p}"],capture_output=True,text=True,check=True).stdout.split("\n")
PAT=re.compile(r"- ((?:NS|SW|CM|CS|SR|FI|PI)-[SUP]\d+)\b")
def kind(l):
    m=PAT.match(l)
    return m.group(1) if m else ("row" if l.startswith("|") else "other")
def pairs(x,y):
    out=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if op=="equal": continue
        a,b=x[i1:i2],y[j1:j2]
        out.append((op,a,b,j1+1))
    return out
if __name__=="__main__":
    ts=set();tp=set();tr=0
    for f in sorted(glob.glob(W+"ev/*.md"))+[W+"root/A14_STUDY_2026-12-24.md"]:
        rel=f[len(W):]; x,y=old(rel),open(f,encoding="utf-8").read().split("\n")
        ox={kind(l):l for l in x if PAT.match(l)}; oy={kind(l):l for l in y if PAT.match(l)}
        ch=[k for k in oy if k in ox and ox[k]!=oy[k]]; new=[k for k in oy if k not in ox]; gone=[k for k in ox if k not in oy]
        ps=pairs(x,y); rows=[(len([l for l in a if l.startswith("|")]),len([l for l in b if l.startswith("|")])) for _,a,b,_ in ps]
        oth=[(len([l for l in a if kind(l)=="other"]),len([l for l in b if kind(l)=="other"])) for _,a,b,_ in ps]
        print(rel.split("/")[-1],"\n  changed",len(ch),ch,"\n  new",new,"gone",gone,"\n  rows old/new",sum(r[0] for r in rows),sum(r[1] for r in rows),"other lines old/new",sum(o[0] for o in oth),sum(o[1] for o in oth),"blocks",len(ps))
