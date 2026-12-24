"""Prints one or more AUDIT records (heading layout or row layout), shortened. Usage: python3 -I -B rec.py N TOPIC:ID ..."""
import sys,re,glob
N=int(sys.argv[1]); TW="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
for a in sys.argv[2:]:
    t,x=a.split(":"); f=glob.glob(TW+f"*/{t}_AUDIT_20*.md")[0]; L=open(f,encoding="utf-8").read().split("\n"); done=False
    for i,l in enumerate(L):
        if re.match(rf"(#+ +(?:\d[\d.]* +)?|- |\*\*)[`*]*{x}\b",l):
            j=i+1
            while j<len(L) and not re.match(r"#{1,6} ",L[j]) and not re.match(r"- \*\*[A-Z]{1,3}-?\d+",L[j]): j+=1
            s=re.sub(r"\s+"," "," ".join(L[i:j])); print(f"== {t} {x} L{i+1}: {s[:N]}\n"); done=True; break
    if not done:
        for i,l in enumerate(L):
            if l.startswith("|") and re.match(rf"\| *[`*]*{x}\b",l): print(f"== {t} {x} L{i+1} (row): {l[:N]}\n"); break
