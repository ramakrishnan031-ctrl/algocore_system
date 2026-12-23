"""frag17.py EVIDENCE_DIR LEGACYCOPY CLONE: files, line ranges and statements cited in the UL, HD, SG and DK files (read-only; text only)."""
import re,sys,glob,os,subprocess
AB={"SMAP":"docs/SYSTEM_MAP.md"}
LN=r"L\d+(?:-\d+)?(?:(?:, | and |; | to )L\d+(?:-\d+)?)*"
COMMIT="970aabf3c78d777d9d34549e021f7c8e756c7bdb"
def tracked(clone): return set(subprocess.run(["git","-C",clone,"ls-tree","-r","--name-only",COMMIT],capture_output=True,text=True).stdout.split("\n"))
def frags(ev,clone,gap=8):
    tr=tracked(clone); R={};S={};unk=set()
    for k in("UNITS","HOOKS","SECURITY","DEPENDENCIES"):
        f=glob.glob(ev+"/A17_"+k+"*.md"); assert len(f)==1,(k,f); cur=None
        for l in open(f[0],encoding="utf-8"):
            if l.startswith("#"): cur=None
            m=re.match(r"^- ((?:UL|HD|SG|DK)-[SUP]\d{2,3})[ :]",l)
            if m: cur=m.group(1)
            elif l.startswith("- "): cur=None
            if not cur: continue
            hits=[(AB[a],x) for a,x in re.findall(r"\b([A-Z]{4}) ("+LN+")",l) if a in AB]
            for p,x in re.findall(r"`([\w./-]+)`,?(?: \(| )("+LN+")",l):
                if p in tr: hits.append((p,x))
                elif "/" in p: unk.add(p)
            for p in re.findall(r"`([\w./-]+)`",l):
                if p in tr: hits.append((p,""))
            for p,x in hits:
                S.setdefault(p,[])
                if cur not in S[p]: S[p].append(cur)
                for a,b in re.findall(r"L(\d+)(?:-(\d+))?",x): R.setdefault(p,[]).append((int(a),int(b or a)))
    M={}
    for p in S:
        out=[]
        for a,b in sorted(R.get(p,[])):
            if out and a<=out[-1][1]+gap: out[-1][1]=max(out[-1][1],b)
            else: out.append([a,b])
        M[p]=", ".join(f"L{a}-{b}" if b>a else f"L{a}" for a,b in out)
    return M,S,unk,tr
if __name__=="__main__":
    M,S,unk,tr=frags(sys.argv[1],sys.argv[2])
    for p in sorted(M): print(p,"|",M[p][:160],"|",", ".join(S[p])[:120])
    print("NOT TRACKED",sorted(unk))
