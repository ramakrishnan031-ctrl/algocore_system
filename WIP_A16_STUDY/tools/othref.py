"""othref.py: A16 references outside the owner rows, OIR Owner fields and AUDIT Owner lines: Audit Findings Register rows and RECONCILED TOPIC RECORD lines. Read-only."""
import re,glob,os,sys
exec(open("/home/user/a16_work/study/tools/items.py").read().split('if __name__=="__main__"')[0])
cov={(t,x) for t,x in POP}
ot={tuple(l.split("|")[:2]) for l in open("/home/user/a16_work/study/tools/map/ot28.txt") if l.strip()} if os.path.exists("/home/user/a16_work/study/tools/map/ot28.txt") else set()
ma={tuple(l.split("|")[:2]) for l in open("/home/user/a16_work/study/tools/map/match22.txt") if l.strip()} if os.path.exists("/home/user/a16_work/study/tools/map/match22.txt") else set()
n=0
for k,v in AFR.items():
    if re.search(r"\bA16\b"," ".join(v[1])):
        n+=1
        if k not in cov: print("AFR not in (a):",k,"in (c)" if k in ot|ma else "NEW")
print("AFR rows naming A16",n)
T="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION"
for i in range(1,14):
    t="A%02d"%i
    for f in glob.glob(f"{T}/{t}_*/{t}_RECONCILED*.md"):
        L=open(f,encoding="utf-8").read().split("\n"); h=[(n,l) for n,l in enumerate(L,1) if re.search(r"\bA16\b",l)]
        print("##",t,len(h))
        for n,l in h:
            ids=re.findall(r"\b([A-Z]{1,2}-\d{2}|C\d{1,2}[a-z]?)\b",l); new=[x for x in dict.fromkeys(ids) if (t,x) not in cov|ot|ma]
            m=re.search(r"\bA16\b",l).start(); print("  L%d"%n,"| new:",new[:12],"|",l[max(0,m-150):m+110].replace("\n"," "))
