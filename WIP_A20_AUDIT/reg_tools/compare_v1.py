"""compare_v1.py OLD_BUILT NEW_BUILT : Revision 1 against the version that ChatGPT reviewed first."""
import sys, hashlib
O, N = sys.argv[1] + "/", sys.argv[2] + "/"; ok = True
def show(x, y):
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]: i += 1
    j = 0
    while j < min(len(x), len(y)) - i and x[-1 - j] == y[-1 - j]: j += 1
    return x[i:len(x) - j], y[i:len(y) - j]
for f, want in (("AUDIT_FINDINGS_REGISTER_2026-11-06.md", 2), ("OPEN_ISSUES_REGISTER_2026-11-05.md", 0), ("TOPIC_COMPLETION_REGISTER_2026-11-04.md", 0)):
    a, b = (open(p + f, encoding="utf-8").read().split("\n") for p in (O, N)); assert len(a) == len(b), f
    d = [k for k in range(len(a)) if a[k] != b[k]]; ok &= len(d) == want
    print(f"{f}: {len(d)} line(s) differ" + ("; byte-identical" if not d and hashlib.sha256(open(O + f, "rb").read()).digest() == hashlib.sha256(open(N + f, "rb").read()).digest() else ""))
    for k in d:
        x, y = show(a[k], b[k]); lab = "revision history" if k == 4 else a[k][:32]
        ok &= k == 4 or a[k].startswith("**How this section is built:**")
        print(f"  line {k + 1} ({lab})\n    before: (…){x}(…)\n    now:    (…){y}(…)")
print("RESULT: PASS (only the revision-history line and the paragraph \"How this section is built\" of the Audit Findings Register changed)" if ok else "RESULT: FAIL")
