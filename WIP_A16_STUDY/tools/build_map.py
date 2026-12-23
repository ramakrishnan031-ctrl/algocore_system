"""build_map.py STUDYDIR OLDSTUDYDIR CHECK_A CHECK_B OUT : findings-resolution map for Revision 2.
Takes the helpers' line for each finding, and for every completion checks that the named words stand at the named place."""
import re,sys,glob,os
sd,od,ca,cb,out=sys.argv[1:6]
F={"KW":"KILL_SWITCH","TB":"TRIGGERS","RR":"HALT_RESUME","IV":"SOURCE_FILE","IH":"PRIOR_TOPIC"}
def load(d):
    T={"STUDY":open(glob.glob(d+"/A13_STUDY*.md")[0],encoding="utf-8").read().split("\n")}
    for k,v in F.items(): T[k]=open(glob.glob(d+"/evidence/A13_"+v+"*.md")[0],encoding="utf-8").read().split("\n")
    return T
N,O=load(sd),load(od)
def block(T,pl):
    m=re.fullmatch(r"((?:KW|TB|RR|IV|IH)-[SUP]\d+)",pl)
    if m:
        L=T[pl[:2]]; r=[]; on=False
        for l in L:
            if re.match(r"^- (?:KW|TB|RR|IV|IH)-[SUP]\d+[ :]",l) or l.startswith("#") or (on and l==""): on=bool(re.match(r"^- "+re.escape(pl)+r"[ :]",l))
            if on: r.append(l)
        return "\n".join(r)
    m=re.fullmatch(r"(STUDY|KW|TB|RR|IV|IH) (\d+(?:\.\d+)?)",pl); assert m,pl
    L=T[m[1]]; n=m[2]; r=[]; on=False
    for l in L:
        h=re.match(r"^(#+) (\d+(?:\.\d+)?)\.? ",l)
        if h: on=(h[2]==n) or ("." not in n and h[2].startswith(n+"."))
        if on: r.append(l)
    return "\n".join(r)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"map_done.py"),encoding="utf-8").read())
bad=0
def chk(i,lst):
    global bad
    for pl,ph in lst:
        b=block(N,pl)
        if not b: print("NO PLACE",i,pl); bad+=1
        elif ph not in b: print("NOT THERE",i,pl,repr(ph)); bad+=1
R=[]
for f in(ca,cb):
    for l in open(f,encoding="utf-8"):
        m=re.match(r"^([AB]-\d{3}) \| (CARRIED|PARTLY|MISSING) \| ([^|]*) \|",l)
        if m: R.append((m[1],m[2],m[3].strip()))
assert len(R)==215 and len({r[0] for r in R})==215
P=[r[0] for r in R if r[1]=="PARTLY"]; assert sorted(P)==sorted(DONE),set(P)^set(DONE)
for i in DONE: chk(i,DONE[i])
for i,_,l in Q2: chk(i,l)
for i,_,l in NINE: chk(i,l)
# places named in the lines: they must exist, and the ones changed after the second pass are listed
ids=set(); changed=set()
for r in R:
    for s in re.findall(r"\b((?:KW|TB|RR|IV|IH)-[SUP]\d+)\b",r[2]):
        ids.add(s)
        if not block(N,s): print("GONE",r[0],s); bad+=1
        if block(N,s)!=block(O,s): changed.add(s)
g=lambda l: "; ".join(f'{p}: "{w}"' for p,w in l)
o=["A13 STUDY, Revision 2: where the content of each finding stands in the final text","Date: 22-Dec-2026. Working record for the review; not for main (D-17). It replaces the resolution list of Revision 1.","",
"HOW IT WAS MADE","- The list of Revision 1 was wrong in method: it tested only whether the text at a named place had changed. It called every finding applied, also where a part of the content was missing.",
"- For this map the two helpers compared the whole content of each of the 215 findings with the corrected text (before their last remarks were applied). Result: 178 CARRIED, 37 PARTLY, 0 MISSING.",
"- Claude verified each missing part in the code or in the record and wrote it in. For each completion below, a script checked that the quoted words stand at the named place of the final text.",
"- The places of the CARRIED lines are the helpers' own; a script checked that every statement ID named there still exists. No sentence of a carried finding was taken out afterwards. Words in brackets are the helpers' notes; \"line Q2-n\" is the remark of the same helper in part 3.",
"- Places: STUDY n.n = section of the STUDY; KW, TB, RR, IV, IH = statement or section of the evidence file with these letters.","",
"PART 1: CHATGPT'S NINE CORRECTIONS"]
o+=[f"{i} | {t} | {g(l)}" for i,t,l in NINE]
o+=["","PART 2: THE 215 FINDINGS","Fields: finding | result of the comparison | where the content stands | completed afterwards at (words that now stand there)"]
o+=[f"{i} | {s if s=='CARRIED' else 'PARTLY, now completed'} | {p} | {g(DONE[i]) if i in DONE else '-'}" for i,s,p in R]
o+=["","PART 3: THE HELPERS' 21 FURTHER REMARKS (all applied)"]
o+=[f"{i} | {t} | {g(l)}" for i,t,l in Q2]
o+=["",f"COUNTS: {len(R)} findings = {len(R)-len(P)} carried in full at the comparison + {len(P)} completed afterwards; {len(Q2)} further remarks applied; {len(NINE)} corrections of ChatGPT.",
"Statements named above whose text was completed after the comparison: "+", ".join(sorted(changed))+"."]
if bad: sys.exit(f"BAD {bad}")
open(out,"w",encoding="utf-8").write("\n".join(o)+"\n"); print("OK",len(R),len(P),len(Q2),len(NINE),"ids",len(ids),"changed",len(changed))
