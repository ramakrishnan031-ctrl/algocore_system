"""handrows.py [TOPIC…]: the hand-off rows and lines of the AUDITs that name A15 (section titles with 'handoff', 'hand-off', 'cross-topic', 'By owner'), in full. Read-only."""
import sys, re, os
want = sys.argv[1:]; sys.argv = ["x"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auditother15 as AO
H = re.compile(r"hand-?offs?|cross-topic|by owner", re.I)
def rows(want=()): return [r for r in AO.run(want) if H.search(r[3])]
if __name__ == "__main__":
    R = rows(want); from collections import Counter
    print(len(R), dict(Counter(t for t, *_ in R)))
    if os.environ.get("CNT"): sys.exit()
    for t, n, k, c, l in R: print(f"{t} L{n} [{c.strip()[:40]}] {l}")
