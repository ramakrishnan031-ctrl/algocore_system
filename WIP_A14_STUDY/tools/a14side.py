"""Prints, per AUDIT record, the lines that name A14 (shortened). Usage: a14side.py [TOPIC...]"""
import glob,re,sys
R="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
want=sys.argv[1:]; n=0
for f in sorted(glob.glob(R+"*/A*_AUDIT_20*.md")):
    t=f.split("/")[-1][:3]
    if want and t not in want: continue
    cur=None
    for k,l in enumerate(open(f,encoding="utf-8"),1):
        m=re.match(r"#{3,6} ([A-Z]{1,3}-?\d+[a-z]?)\b(.*)",l)
        if m: cur=m.group(1)
        elif l.startswith("#"): cur=None
        if re.search(r"\bA14\b",l):
            n+=1; i=re.search(r"\bA14\b",l).start(); print(t,cur or "-",f"L{k}","T" if l.startswith("|") else "P","|",re.sub(r"\s+"," ",l[max(0,i-200):i+260]))
print("LINES",n)
