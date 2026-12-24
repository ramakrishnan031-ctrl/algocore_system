"""Every line that names A14 as a topic, per source, with the record (ID) it stands in. Read-only. Usage: python3 -I -B mentions.py KIND [TOPIC]
KIND: rec (approved records), audit, study, ev, oir, afr, index, other"""
import re,glob,sys,os
root="/home/user/algocore_system"; TW=root+"/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"; REG=root+"/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
P=re.compile(r"\bA14\b"); ID=r"[A-Z]{1,3}-?\d+[a-z]?"
def files(kind,topic=None):
    g={"rec":TW+"*/A*_RECONCILED_TOPIC_RECORD_*.md","audit":TW+"*/A*_AUDIT_20*.md","study":TW+"*/A*_STUDY_20*.md","ev":TW+"*/evidence/*.md","oir":REG+"OPEN_ISSUES*.md","afr":REG+"AUDIT_FINDINGS*.md"}[kind]
    f=sorted(glob.glob(g))
    return [x for x in f if not topic or os.path.basename(x).startswith(topic)]
def lines(f):
    cur=None; out=[]
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        h=re.match(r"#{2,6} +(.*)",l)
        if h: cur=h.group(1).strip()[:90]
        if P.search(l): out.append((n,cur,l.rstrip("\n")))
    return out
if __name__=="__main__":
    kind=sys.argv[1]; topic=sys.argv[2] if len(sys.argv)>2 else None
    W=int(os.environ.get("W","150"))
    for f in files(kind,topic):
        L=lines(f); print("==",os.path.basename(f),len(L))
        if os.environ.get("CNT"): continue
        for n,cur,l in L:
            for m in list(P.finditer(l))[:int(os.environ.get("M","3"))]:
                a=max(0,m.start()-W); print(f"  L{n} [{cur}] …{l[a:m.end()+W]}…")
