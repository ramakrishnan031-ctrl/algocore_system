"""view.py KIND TOPIC [ID…]: prints an inherited item (finding, actual behaviour, Owner text) with the A15 statements of the draft map. Read-only.
KIND: owner, a11, text, afr. Environment: N = characters of the actual behaviour, S = characters of a statement."""
import sys, re, os, glob
kind, T = sys.argv[1], sys.argv[2]; want = sys.argv[3:]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/home/user/a15/pi"); os.chdir("/home/user/a15/pi")
import lists15 as B
N = int(os.environ.get("N", "300")); S = int(os.environ.get("S", "260")); F = int(os.environ.get("F", "230"))
ST = {}
for f in glob.glob("/home/user/a15/study/ev/*.md"):
    for l in open(f, encoding="utf-8"):
        m = re.match(r"- ([A-Z]{2}-[SUPQ]\d{2,3})\b[:,]? ?(.*)", l)
        if m: ST[m.group(1)] = m.group(2)
W = B.W; seen = set()
for l in open(f"{HERE}/map_{kind}.txt"):
    p = l.split()
    if len(p) < 4 or p[0] != T or (want and p[1] not in want): continue
    a = B.A.get((p[0], p[1])); o = W.get(p[0], {}).get(p[1])
    sq = lambda s, n: re.sub(r"\s+", " ", s)[:n]
    if a: print(f"### {p[1]} [{p[2]}] {sq(a[3], F)}\n  C: {a[10][:60]} | {a[14][:40]}\n  ACT: {sq(a[8], N)}")
    else:
        ti, k = B.audit_title(p[0], p[1]); print(f"### {p[1]} [{p[2]}] ({k}) {sq(ti or '?', F + N)}")
    if o: print("  OWN:", sq(o[1], int(os.environ.get('O', '260'))))
    for i in ([] if p[3] == "-" else p[3].split(",")):
        if i in seen: print(f"   {i} (above)")
        else: print(f"   {i} {ST.get(i, '??')[:S]}"); seen.add(i)
