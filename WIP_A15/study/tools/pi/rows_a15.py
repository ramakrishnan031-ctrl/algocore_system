import glob, re, sys, json
root = sys.argv[1] if len(sys.argv) > 1 else "."
TW = root + "/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"; REG = root + "/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
cells = lambda l: [x.strip() for x in re.split(r"(?<!\\)\|", l.rstrip("\n"))[1:-1]]
ID = r"[A-Z]{1,3}-?\d+[a-z]?"
def afr():
    d, sec = {}, None
    for l in open(REG + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", encoding="utf-8"):
        m = re.match(r"## (A\d\d) ", l)
        if m: sec = m.group(1)
        if l.startswith("|") and sec:
            c = cells(l)
            if len(c) == 15 and re.match(ID, c[0]): d[(sec, c[0])] = c
    return d
def own(T="A15"):
    o = {}
    for f in sorted(glob.glob(TW + "*/A*_RECONCILED_TOPIC_RECORD_*.md")):
        t = f.split("/")[-1][:3]
        for i, l in enumerate(open(f, encoding="utf-8"), 1):
            c = cells(l) if l.startswith("|") else []
            if c and c[0].strip("* ") == T: o.setdefault(t, []).append((i, c))
    return o
if __name__ == "__main__":
    A = afr(); O = own()
    for t, v in O.items():
        for ln, c in v:
            txt = " | ".join(c[1:]); 
            print("##", t, ln, txt)
            for x in dict.fromkeys(re.findall(ID.replace("+[a-z]?", "+[a-z]?") , txt)):
                a = A.get((t, x)); print("   ", x, "|", (a[10][:40] + " | " + a[14][:110] + " | " + a[3][:200]) if a else "NOT IN AFR")
