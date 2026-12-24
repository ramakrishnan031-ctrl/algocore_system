"""compare_v1.py V1_BUILT_DIR NEW_BUILT_DIR : what Revision 1 of the A17 register change alters against the version ChatGPT reviewed first."""
import sys
from pathlib import Path
A, B = Path(sys.argv[1]), Path(sys.argv[2])
AF, OF, TF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
OLD = "Treatment options, as for A09 to A13 and A16: T1, agree with the finding and carry it forward as a Phase 2 input; T2, "
NEW = ("Treatment options, as for A09 to A13 and A16, but with A17's own wording of T1: T1, agree to carry the finding forward as a Phase 2 input for "
       "examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation; T2, ")
bad = 0
def chk(n, c):
    global bad
    bad += not c; print("PASS" if c else "FAIL", n)
for f in (OF, TF): chk(f"{f}: byte for byte the version reviewed first", (A / f).read_bytes() == (B / f).read_bytes())
a, b = ((d / AF).read_text(encoding="utf-8").split("\n") for d in (A, B))
d = [k for k in range(min(len(a), len(b))) if a[k] != b[k]]
chk(f"{AF}: the same number of lines, one line changed (line {d[0] + 1 if d else 0})", len(a) == len(b) and len(d) == 1)
chk(f"{AF}: that line differs only in its T1 wording and lead-in", len(d) == 1 and a[d[0]].startswith(OLD) and b[d[0]] == NEW + a[d[0]][len(OLD):])
print("RESULT:", "PASS" if not bad else f"FAIL ({bad})")
