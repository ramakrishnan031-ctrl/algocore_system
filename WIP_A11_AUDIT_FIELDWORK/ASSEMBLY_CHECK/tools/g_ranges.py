"""Find ranges of local IDs ("AU2-IS-012 to AU2-IS-030", "AU2-IS-012 to -030") in the drafts' sections 1 to 9 and the
checks, and test whether the endpoint-wise mapped IS range denotes the same set of sources. Also locate them in the AUDIT.
Usage: python3 -I -B g_ranges.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402

RX = re.compile(r"\b(AU([1-7])(C?)-IS-)(\d{3})(\s*(?:to|-|–)\s*)(?:AU[1-7]C?-IS-)?-?(\d{3})\b")


def main():
    isrows, mapping, _ = G.parse_is()
    audit = open(G.F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
    bad = good = 0
    for p in sorted(G.DRAFTS):
        for origin, rel in (("draft", G.DRAFTS[p]), ("check", G.CHECKS[p])):
            txt = G.read(rel).split("\n")
            for n, ln in enumerate(txt):
                for m in RX.finditer(ln):
                    pre, a, b = m.group(1), int(m.group(4)), int(m.group(6))
                    if b <= a:
                        continue
                    ids = ["%s%03d" % (pre, x) for x in range(a, b + 1)]
                    mapped = [mapping.get(i, "?") for i in ids]
                    nums = [int(x[3:]) for x in mapped if x.startswith("IS-")]
                    ma, mb = mapping.get(ids[0], "?"), mapping.get(ids[-1], "?")
                    if not (ma.startswith("IS-") and mb.startswith("IS-")):
                        rng = []
                    else:
                        lo, hi = int(ma[3:]), int(mb[3:])
                        rng = list(range(lo, hi + 1)) if lo <= hi else []
                    same = sorted(nums) == rng
                    if same:
                        good += 1
                        continue
                    bad += 1
                    # where in the AUDIT (only drafts' sections are carried)
                    where = ""
                    if origin == "draft":
                        pat = "%s to %s" % (ma, mb)
                        hits = [str(i + 1) for i, l in enumerate(audit) if pat in l]
                        where = "AUDIT lines with '%s': %s" % (pat, ",".join(hits[:6]))
                    print("RANGE %s %s L%d: %s -> %s to %s; sources %s; %s" % (p, origin, n + 1, m.group(0), ma, mb,
                          ",".join(mapped), where))
    print("ranges denoting the same set:", good, "; ranges that do not:", bad)


if __name__ == "__main__":
    main()
