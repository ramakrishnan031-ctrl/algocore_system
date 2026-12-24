"""Every quoted passage of three words or more in the evidence files and the STUDY is looked for in the baseline's text files and commit texts.
Reads text only. Line breaks, comment marks, quotation marks and emphasis marks are ignored on both sides."""
import re,os,sys,glob,subprocess
P="/home/user/a14/plain"; W="/home/user/a14/study/"; G="/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"
def norm(s):
    s=s.replace("—","-").replace("–","-").replace("--","-").replace("’","'").replace("→","->")
    s=re.sub(r'[`*"“”#>|]|\\\\',' ',s); s=re.sub(r"\s+"," ",s); return s.strip().lower()
blob=[]
for d,_,fs in os.walk(P):
    for f in fs:
        fp=os.path.join(d,f)
        if os.path.getsize(fp)>6_000_000: continue
        try: t=open(fp,encoding="utf-8").read()
        except Exception: continue
        blob.append((fp[len(P)+1:],norm(t)))
log=subprocess.run(["git","-C",G,"log","--format=%h %s%n%b","970aabf3"],capture_output=True,text=True).stdout
blob.append(("COMMIT TEXTS",norm(log)))
tot=bad=0
A="/home/user/algocore_system/doc"
rec=[]
for d,_,fs in os.walk(A):
    for f in fs:
        if f.endswith(".md"): rec.append((f,norm(open(os.path.join(d,f),encoding="utf-8").read())))
for f in sorted(glob.glob(W+"ev/*.md"))+sorted(glob.glob(W+"root/*.md")):
    for ln,line in enumerate(open(f,encoding="utf-8"),1):
        seg=line.split('"')
        if len(seg)%2==0: print("ODD QUOTES",os.path.basename(f)[4:24],ln); continue
        for q in seg[1::2]:
            n=norm(q)
            if len(n.split())<2 or len(n)<6: continue
            tot+=1
            parts=[x.strip(" .,;") for x in re.split(r"\.\.\.|…|\[[^\]]*\]",n) if x.strip(" .,;")] or [n]
            hit=None
            for name,b in blob+rec:
                if all(x in b for x in parts): hit=name; break
            if not hit:
                bad+=1; print("NOT FOUND",os.path.basename(f)[4:24],ln,"|",q[:170])
            elif "-v" in sys.argv: print("ok",os.path.basename(f)[4:20],ln,"|",q[:80],"|",hit)
print("quotes",tot,"not found",bad)
