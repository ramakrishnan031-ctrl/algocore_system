"""Read-only check: each non-part section of the AUDIT (the header block and sections 1, 2, 3, 4, 12, 13, 14, 15, 16) equals
its fragment in tools/frag/ as secins.py inserts it (the fragment without trailing newlines, then a blank line).
Usage: python3 -I -B verify_secs.py      Prints one line per section and 'ALL EQUAL' or the sections that differ.
Writes nothing.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")


def section(audit, n):
    ms = list(re.finditer(r"^## %d\. .*$" % n, audit, re.M))
    if len(ms) != 1:
        return None
    m = ms[0]
    nxt = re.search(r"^## ", audit[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(audit)
    return audit[m.start():end]


def main():
    audit = C.read(AUDIT)
    bad = []
    a = audit.index("**Purpose and scope:**")
    b = re.search(r"^## 1\. ", audit, re.M).start()
    hdr = C.read(os.path.join(C.TOOLS, "frag", "header.md")).rstrip("\n") + "\n\n"
    ok = audit[a:b] == hdr
    print("header: %s" % ("equal" if ok else "DIFFERS"))
    if not ok:
        bad.append("header")
    for n in (1, 2, 3, 4, 12, 13, 14, 15, 16):
        frag = C.read(os.path.join(C.TOOLS, "frag", "sec%d.md" % n)).rstrip("\n")
        s = section(audit, n)
        want = frag + ("\n\n" if n != 16 else "\n")
        ok = s == want
        print("section %d: %s (%d characters)" % (n, "equal" if ok else "DIFFERS", len(s or "")))
        if not ok:
            bad.append(str(n))
    print("ALL EQUAL" if not bad else "DIFFER: " + ", ".join(bad))


if __name__ == "__main__":
    main()
