"""mk_changes.py : list of what Claude's separate check changed, first assembled text (wip commit c8c2d820) against the submitted files."""
import glob,re,runpy,textwrap,difflib
g=runpy.run_path("/home/user/a14/pkg/tools/changes_lib.py",run_name="x"); W=g["W"]; PAT=g["PAT"]; old=g["old"]
OUT="/home/user/a14/pkg/package/A14_STUDY_OWN_CHECK_CHANGES_2026-12-25.txt"
wrap=lambda t,ind: "\n".join(textwrap.wrap(t,150,initial_indent=ind,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False)) or ind
FI="A14_SOURCE_FILE_INVENTORY_2026-12-24.md"; ST="A14_STUDY_2026-12-24.md"
S1=[];S2=[];S3=[];S4=[];n=dict(s=0,p=0,new=0,rows=0,rnew=0,st=0,stn=0)
def rel(f): return f[len(W):]
def sim(a,b): return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
for f in sorted(glob.glob(W+"ev/*.md")):
    nm=f.split("/")[-1]; x=old(rel(f)); y=open(f,encoding="utf-8").read().split("\n")
    if nm==FI: continue
    ox={PAT.match(l).group(1):l for l in x if PAT.match(l)}; oy={PAT.match(l).group(1):l for l in y if PAT.match(l)}
    for k in oy:
        if k not in ox: S2+=[f"{k} (new)",wrap(oy[k][2:],"    "),""]; n["new"]+=1
        elif ox[k]!=oy[k]: S1+=[k,"  BEFORE",wrap(ox[k][2:],"    "),"  NOW",wrap(oy[k][2:],"    "),""]; n["p" if "-P" in k else "s"]+=1
    sec=""; rx=[l for l in x if l.startswith("|")]; ry=[l for l in y if l.startswith("|")]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,rx,ry,autojunk=False).get_opcodes():
        if op=="equal": continue
        a,b=rx[i1:i2],ry[j1:j2]
        # pair by similarity, the rest is new
        used=set()
        for l in b:
            c=[(1.0,b.index(l))] if len(a)==len(b) else [(sim(l,q),i) for i,q in enumerate(a) if i not in used]
            c=max(c) if c else (0,None)
            if c[0]>=0.35: used.add(c[1]); S3+=[f"{nm[4:-14]}, table row","  BEFORE",wrap(a[c[1]],"    "),"  NOW",wrap(l,"    "),""]; n["rows"]+=1
            else: S3+=[f"{nm[4:-14]}, table row (new)",wrap(l,"    "),""]; n["rnew"]+=1
        assert len(used)==len(a),(nm,a)
x=old("root/"+ST); y=open(W+"root/"+ST,encoding="utf-8").read().split("\n")
for op,a,b,j in g["pairs"](x,y):
    if any("@@CHECK@@" in l for l in a): S4+=[f"line {j}: section 1.5 (the report on this check) written",""]; continue
    if len(a)==1 and a[0].startswith("**Status:**"): continue
    n["st"]+=len(a); n["stn"]+=len(b)-len(a)
    S4+=[f"line {j}" + (f" to {j+len(b)-1}" if len(b)>1 else ""),"  BEFORE"]+[wrap(l,"    ") for l in a]+["  NOW"]+[wrap(l,"    ") for l in b]+[""]
print(n)
L=["TRADING_SYSTEM-v2_redesign (algocore_system)","A14 STUDY: WHAT CLAUDE'S OWN SEPARATE CHECK CHANGED BEFORE THE SUBMISSION","Date (IST): 25-Dec-2026. Working material for ChatGPT's review; it does not go to main (D-17).","",
"Made by a script from the first assembled text (temporary branch wip/a14-study, commit c8c2d820, 24-Dec-2026, 22:48 IST) and the submitted",
f"files. Evidence files: {n['s']} statements, {n['p']} points and {n['rows']} table rows changed; {n['new']} statements and {n['rnew']} rows added; none removed. The list of cited files",
f"in the FI file followed (FI-S010 and its table) and is not repeated here. STUDY: {n['st']} lines changed, {n['stn']} added, and section 1.5 written.",
"The last sentence of the status line of all eight files, and the label line of the NS file (section 0), were also brought into their usual form.","",
"PART 1. STATEMENTS AND POINTS CHANGED","",*S1,"PART 2. STATEMENTS ADDED","",*S2,"PART 3. TABLE ROWS OF THE EVIDENCE FILES","",*S3,"PART 4. LINES OF THE STUDY","",*S4,"END"]
t="\n".join(L)+"\n"; open(OUT,"w",encoding="utf-8").write(t); print(len(t),"chars",t.count("\n"),"lines")
