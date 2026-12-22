"""frag.py STUDY_EVIDENCE_DIR LEGACY [GAP]: files, line ranges and statements cited in the KW, TB and RR files (read-only)."""
import re,sys,glob,os,subprocess
def frags(ev,leg,gap=8):
    src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"chk.py"),encoding="utf-8").read()
    AB=eval(re.search(r"^AB=(\{.*\})$",src,re.M).group(1))
    tr=set(subprocess.run(["git","-C",leg,"ls-files"],capture_output=True,text=True).stdout.split("\n"))
    LN=r"L\d+(?:-\d+)?(?:(?:, | and |; )L\d+(?:-\d+)?)*"
    R={};S={}
    for k in("KILL_SWITCH","TRIGGERS","HALT_RESUME"):
        f=glob.glob(ev+"/A13_"+k+"*.md"); assert len(f)==1,(k,f)
        cur=None;sec=""
        for l in open(f[0],encoding="utf-8"):
            if l.startswith("#"): sec=l; cur=None
            m=re.match(r"^- ((?:KW|TB|RR)-[SU]\d{2,3})[ :]",l)
            if m: cur=m.group(1)
            elif l.startswith("- ") : cur=None if re.match(r"^- (KW|TB|RR)-P",l) else cur
            who=[cur] if cur else []
            if not cur and l.startswith("| "): who=re.findall(r"(?:KW|TB|RR)-[SU]\d{2,3}",l.rstrip().rstrip("|").split("|")[-1])[:1]
            if not who: continue
            hits=[(AB[a],x) for a,x in re.findall(r"\b([A-Z]{2,4}) ("+LN+")",l) if a in AB]
            hits+=[(p,x) for p,x in re.findall(r"`([\w./-]+\.\w+)`,? ("+LN+")",l)]
            hits+=[(p,"") for p in re.findall(r"`([\w./-]+/[\w.-]+\.\w+)`",l)]
            for p,x in hits:
                if p not in tr:
                    print("NOT TRACKED",who,p,x); continue
                S.setdefault(p,[]); 
                for w in who:
                    if w not in S[p]: S[p].append(w)
                for a,b in re.findall(r"L(\d+)(?:-(\d+))?",x): R.setdefault(p,[]).append((int(a),int(b or a)))
    M={}
    for p in S:
        out=[]
        for a,b in sorted(R.get(p,[])):
            if out and a<=out[-1][1]+gap: out[-1][1]=max(out[-1][1],b)
            else: out.append([a,b])
        M[p]=", ".join(f"L{a}-{b}" if b>a else f"L{a}" for a,b in out)
    return M,S
if __name__=="__main__":
    M,S=frags(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 8)
    for p in sorted(M): print(p,"|",len(M[p].split(", ")),"|",M[p][:300],"|",len(S[p]))
