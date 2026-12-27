"""why.py TOPIC ID…: the lines of an AUDIT record (and rows that name it) that mention A15. Read-only."""
import sys, re, glob, os
T = sys.argv[1]; W = int(os.environ.get("W", "260"))
TW = "/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
f = sorted(glob.glob(TW + f"{T}_*/{T}_AUDIT_20*.md"))[-1]; L = open(f, encoding="utf-8").read().split("\n")
IDP = r"[A-Z]{1,3}-?\d+(?:\.\d+)?[a-z]?"
for x in sys.argv[2:]:
    print("##", T, x); cur = None
    for n, l in enumerate(L, 1):
        h = re.match(r"#{2,6} +(?:\d[\d.]* +)?[`*]*(" + IDP + r")\b", l)
        if h: cur = h.group(1)
        elif re.match(r"#{1,6} ", l): cur = None
        if "A15" not in l: continue
        if cur == x or (l.startswith("|") and re.search(r"(?<![A-Z\d-])" + re.escape(x) + r"\b", l)) :
            for m in list(re.finditer("A15", l))[:3]:
                print(f"  L{n}{'' if cur == x else ' (row)'} …{l[max(0, m.start()-W):m.end()+W]}…")
