"""mentions15.py KIND [TOPIC]: every line that names A15, per source, with the heading it stands under. Read-only.
KIND: rec (approved records), audit, study, ev, oir, afr, other. Environment: W = characters on each side, M = matches of a line, CNT=1 = counts only."""
import re, glob, sys, os
root = "/home/user/algocore_system"; TW = root + "/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"; REG = root + "/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
P = re.compile(r"\bA15\b")
def files(kind, topic=None):
    if kind == "other":
        done = {f for k in ("rec", "audit", "study", "ev", "oir", "afr") for f in files(k)}
        f = [x for x in sorted(glob.glob(root + "/**/*", recursive=True)) if os.path.isfile(x) and x not in done and re.search(r"\.(md|txt|py|json|yaml|csv)$", x)]
    else:
        g = {"rec": TW + "*/A*_RECONCILED_TOPIC_RECORD_*.md", "audit": TW + "*/A*_AUDIT_20*.md", "study": TW + "*/A*_STUDY_20*.md", "ev": TW + "*/evidence/*.md", "oir": REG + "OPEN_ISSUES*.md", "afr": REG + "AUDIT_FINDINGS*.md"}[kind]
        f = sorted(glob.glob(g))
    return [x for x in f if not topic or os.path.basename(x).startswith(topic)]
def lines(f):
    cur = None; out = []
    for n, l in enumerate(open(f, encoding="utf-8", errors="replace"), 1):
        h = re.match(r"#{2,6} +(.*)", l)
        if h: cur = h.group(1).strip()[:90]
        if P.search(l): out.append((n, cur, l.rstrip("\n")))
    return out
if __name__ == "__main__":
    kind = sys.argv[1]; topic = sys.argv[2] if len(sys.argv) > 2 else None
    W = int(os.environ.get("W", "150")); tot = 0
    for f in files(kind, topic):
        L = lines(f); tot += len(L)
        if not L: continue
        print("==", os.path.basename(f), len(L))
        if os.environ.get("CNT"): continue
        for n, cur, l in L:
            for m in list(P.finditer(l))[:int(os.environ.get("M", "3"))]:
                a = max(0, m.start() - W); print(f"  L{n} [{cur}] …{l[a:m.end() + W]}…")
    print("TOTAL", kind, tot)
