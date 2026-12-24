"""Lists every file cited by line in the evidence files, with ranges, and checks that each range lies inside the file. Reads text only."""
import sys,os,glob,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cites
R="/home/user/a14/plain/"; EV="/home/user/a14/study/ev/"
got={}; bad=0
for f in sorted(glob.glob(EV+"*.md")):
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        for p,r in cites.find(l):
            got.setdefault(p,set()).add(r)
            fp=R+p
            if not os.path.exists(fp): print("NOFILE",os.path.basename(f)[:20],n,p,r); bad+=1; continue
            t=open(fp,encoding="utf-8",errors="replace").read().count("\n")+1
            if r[1]>t or r[0]>r[1]: print("RANGE",os.path.basename(f)[:20],n,p,r,t); bad+=1
print("files",len(got),"bad",bad)
for p in sorted(got): print(p,len(got[p]))
