"""Prints, for each A20 owner-row item, the AUDIT record's lines that name A20 (shortened). Usage: a20side.py CLONE"""
import glob,re,sys
R=sys.argv[1]+"/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
for f in sorted(glob.glob(R+"*/A*_RECONCILED_TOPIC_RECORD_*.md")):
    for l in open(f,encoding="utf-8"):
        if l.startswith("|") and re.match(r"\|\s*\**A20\**\s*\|",l): print("ROW",f.split("/")[-1][:3],l.strip()[:900])
for f in sorted(glob.glob(R+"*/A*_AUDIT_20*.md")):
    t=f.split("/")[-1][:3]; cur=None
    for l in open(f,encoding="utf-8"):
        m=re.match(r"#{4,6} ([A-Z]{1,3}-?\d+[a-z]?)\b(.*)",l)
        if m: cur=m.group(1)
        elif l.startswith("#"): cur=None
        if "A20" in l and re.search(r"\bA20\b",l) and cur:
            i=l.find("A20"); print(t,cur,"|",l[max(0,i-160):i+330].replace("\n"," "))
