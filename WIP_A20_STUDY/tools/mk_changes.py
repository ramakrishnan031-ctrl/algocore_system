import re,subprocess,glob
C="/home/user/a20/wipclone"; A="274dbae4b7bfc171b77666ddfc4cee9b13fd671f"; Q="/home/user/a20/pkg/package/"
def st(t): return {m.group(1):l for l in t.split("\n") for m in [re.match(r"- ((?:PF|RC|PD|FI|PI)-[SUP]\d+)\b",l)] if m}
ch=[];new=[];O={};N={}
for f in sorted(glob.glob(Q+"built/A20_*.md")):
    n=f.split("/")[-1]
    if "STUDY" in n: continue
    old=subprocess.run(["git","-C",C,"show",f"{A}:WIP_A20_STUDY/ev/{n}"],capture_output=True,text=True,check=True).stdout
    a,b=st(old),st(open(f,encoding="utf-8").read()); O.update(a);N.update(b)
    assert not [k for k in a if k not in b]
    ch+=[k for k in b if k in a and a[k]!=b[k]]; new+=[k for k in b if k not in a]
assert len(ch)==21 and new==["RC-S046","RC-S047","RC-P09"],(len(ch),new)
def wrap(t,ind):
    import textwrap
    return "\n".join(textwrap.wrap(t,148,initial_indent=ind,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False))
L=["TRADING_SYSTEM-v2_redesign (algocore_system)","A20 STUDY: WHAT CLAUDE'S OWN CHECK PASS CHANGED IN THE EVIDENCE FILES","Date (IST): 24-Dec-2026. Working material for ChatGPT's review; it does not go to main (D-17).","",
"Made by a script: the statements of the first assembled text (temporary branch wip/a20-study, commit 274dbae4) against those of the","submitted files. 19 statements and 2 points changed, 2 statements and 1 point new, none removed.",""]
for k in ch: L+=[k,"  BEFORE",wrap(O[k][2:],"    "),"  NOW",wrap(N[k][2:],"    "),""]
for k in new: L+=[k+" (new)",wrap(N[k][2:],"    "),""]
L.append("END")
open(Q+"A20_STUDY_OWN_CHECK_CHANGES_2026-12-24.txt","w",encoding="utf-8").write("\n".join(L)+"\n")
print(len(ch),len(new),len(L))
