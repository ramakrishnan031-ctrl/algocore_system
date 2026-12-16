"""Check IS-file section 4 (RS rows): one row per IS row whose source or quote names Rama; cells equal the IS row.
Usage: python3 -I -B g_rs.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402


def main():
    isrows, mapping, islines = G.parse_is()
    rs = {}
    for n, ln in enumerate(islines):
        m = re.match(r"^\| (RS-\d\d) \|", ln)
        if m:
            rs[m.group(1)] = (n + 1, G.split_md(ln))
    want = [k for k, v in sorted(isrows.items()) if re.search(r"\bRama", v["cells"][2] + " " + v["cells"][4])]
    got = [c[1] for _, c in rs.values()]
    print("IS rows naming Rama in source or quote:", len(want), want)
    print("RS rows:", len(rs), "missing:", sorted(set(want) - set(got)), "extra:", sorted(set(got) - set(want)))
    for k, (ln, c) in sorted(rs.items()):
        isn = c[1]
        r = isrows[isn]["cells"]
        flags = []
        if c[2] != r[1]:
            flags.append("KIND")
        if c[3] != r[2]:
            flags.append("SRC")
        if c[4] != r[3]:
            flags.append("DATE")
        q = c[5].rstrip("…")
        if not r[4].startswith(q):
            flags.append("QUOTE_NOT_PREFIX")
        if c[6] != r[5]:
            flags.append("LABEL")
        m = re.match(r"parts: ([A-Z0-9, ]+)\.", r[6])
        if not m or m.group(1) != c[7]:
            flags.append("PARTS %s vs %s" % (c[7], m.group(1) if m else "?"))
        print(k, "L%d" % ln, isn, "; ".join(flags) or "OK")


if __name__ == "__main__":
    main()
