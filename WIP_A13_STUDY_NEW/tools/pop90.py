import re,sys,glob
sys.argv=[sys.argv[0],"items"]+sys.argv[1:]
exec(open("/home/user/a13_work/s2/tools/afr_read.py").read().split('if __name__')[0])
T="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
# owner rows read from the records themselves
def rec(t): return glob.glob(f"{T}{t}_*/{t}_RECONCILED_TOPIC_RECORD_*.md")[0]
def aud(t): return glob.glob(f"{T}{t}_*/{t}_AUDIT_*.md")[0]
pop={}
for t in ["A%02d"%i for i in range(1,11)]:
    for n,l in enumerate(open(rec(t),encoding="utf-8"),1):
        if re.match(r"\| *A13 *\|",l):
            c=cells(l.rstrip("\n"))
            ids=[]
            for x in re.findall(r"\b([A-Z]{1,2}-?\d+(?:\.\d+)?[a-z]?)\b",c[1]):
                if x not in ids: ids.append(x)
            pop[t]=(n,ids,c)
if __name__=="__main__":
    tot=0
    for t,(n,ids,c) in pop.items():
        ids=[i for i in ids if i in rows[t] or print("  not in AFR",t,i)] if True else ids
        tot+=len(pop[t][1]); print(t,"record line",n,len(pop[t][1]))
    print("TOTAL",tot)
