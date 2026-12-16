"""Show, for given IS numbers, where the IS row's quote and source differ from the defining local row.
Usage: python3 -I -B g_diff.py <outdir> IS-nnn [IS-nnn ...]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402


def firstdiff(a, b):
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return n


def main():
    defs, others = G.local_rows()
    byid = {r["id"]: r for r in defs}
    isrows, mapping, _ = G.parse_is()
    inv = {}
    for k, v in mapping.items():
        inv.setdefault(v, []).append(k)
    for isn in sys.argv[2:]:
        row = isrows[isn]
        c = row["cells"]
        ids = sorted(inv[isn], key=lambda x: (int(x[2]), x[3] == "C", int(x[-3:])))
        r0 = byid[ids[0]]
        print("==", isn, "L%d" % row["line"], ids, "IS cells", len(c), "local cells", r0["ncells"], "at", r0["rel"].split("/")[0], "L%d" % r0["line"])
        for name, a, b in (("src", G.unexpand(c[2]), r0["src"]), ("quote", c[4], r0["quote"])):
            if a != b:
                n = firstdiff(a, b)
                print("  %s differs at char %d (IS len %d, local len %d)" % (name, n, len(a), len(b)))
                print("    IS   : ...%s" % a[max(0, n - 60):n + 80].replace("\n", " "))
                print("    local: ...%s" % b[max(0, n - 60):n + 80].replace("\n", " "))


if __name__ == "__main__":
    main()
