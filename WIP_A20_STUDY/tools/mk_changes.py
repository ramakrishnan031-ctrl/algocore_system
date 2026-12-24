import re,subprocess,glob
C="/home/user/a20/wipclone"; A="274dbae4b7bfc171b77666ddfc4cee9b13fd671f"; V="2fc74dcc686668e21b61fa0c9b1b5e6ffee1f230"; Q="/home/user/a20/pkg/package/"
def sh(c,p): return subprocess.run(["git","-C",C,"show",f"{c}:WIP_A20_STUDY/{p}"],capture_output=True,text=True,check=True).stdout
def st(t): return {m.group(1):l for l in t.split("\n") for m in [re.match(r"- ((?:PF|RC|PD|FI|PI)-[SUP]\d+)\b",l)] if m}
ch=[];new=[];O={};N={};F={};c2=[]
for f in sorted(glob.glob(Q+"built/A20_*.md")):
    n=f.split("/")[-1]
    if "STUDY" in n: continue
    old=subprocess.run(["git","-C",C,"show",f"{A}:WIP_A20_STUDY/ev/{n}"],capture_output=True,text=True,check=True).stdout
    a,b,z=st(old),st(sh(V,"ev/"+n)),st(open(f,encoding="utf-8").read()); O.update(a);N.update(b);F.update(z)
    assert set(b)==set(z); c2+=[k for k in b if b[k]!=z[k]]
    assert not [k for k in a if k not in b]
    ch+=[k for k in b if k in a and a[k]!=b[k]]; new+=[k for k in b if k not in a]
assert len(ch)==21 and new==["RC-S046","RC-S047","RC-P09"],(len(ch),new)
def wrap(t,ind):
    import textwrap
    return "\n".join(textwrap.wrap(t,148,initial_indent=ind,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False))
import difflib
P1=[]; nl=0
fs=[("root/A20_STUDY_2026-12-24.md","A20_STUDY_2026-12-24.md")]+[("ev/"+f.split("/")[-1],f.split("/")[-1]) for f in sorted(glob.glob(Q+"built/A20_*.md")) if "STUDY" not in f]
for p,n in fs:
    x=sh(V,p).split("\n"); y=open(Q+"built/"+n,encoding="utf-8").read().split("\n"); P1.append(n)
    ops=[o for o in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if o[0]!="equal"]
    if not ops: P1+=["  no line changed",""]; continue
    for _,i1,i2,j1,j2 in ops:
        nl+=max(i2-i1,j2-j1)
        P1+=["  BEFORE"]+[wrap(l,"    ") for l in x[i1:i2]]+["  NOW"]+[wrap(l,"    ") for l in y[j1:j2]]+[""]
print("REV1 changed statements",len(c2),c2,"changed or new lines",nl)
L=["TRADING_SYSTEM-v2_redesign (algocore_system)","A20 STUDY, REVISION 1: WHAT CHANGED AFTER CHATGPT'S FIRST REVIEW, AND WHAT CLAUDE'S OWN CHECK PASS HAD CHANGED BEFORE","Date (IST): 24-Dec-2026. Working material for ChatGPT's review; it does not go to main (D-17).","",
"PART 1 lists every line that differs between the first submitted package and Revision 1. PART 2 is the list of the first package, unchanged.","","PART 1. REVISION 1, AFTER CHATGPT'S FIRST REVIEW (two required corrections)","",*P1,"PART 2. CLAUDE'S OWN CHECK, BEFORE THE FIRST SUBMISSION","","Made by a script: the statements of the first assembled text (temporary branch wip/a20-study, commit 274dbae4) against those of the","files as first submitted. 19 statements and 2 points changed, 2 statements and 1 point new, none removed.",""]
for k in ch: L+=[k,"  BEFORE",wrap(O[k][2:],"    "),"  NOW",wrap(N[k][2:],"    "),""]
for k in new: L+=[k+" (new)",wrap(N[k][2:],"    "),""]
L.append("END")
open(Q+"A20_STUDY_CHANGES_REV1_2026-12-24.txt","w",encoding="utf-8").write("\n".join(L)+"\n")
print(len(ch),len(new),len(L))
