"""Replace one non-part section of the AUDIT (or its header block) with its fragment, by script.
Usage: python3 -I -B secins.py <N>      (N in 1, 2, 3, 4, 12, 13, 14, 15, 16: frag/sec<N>.md replaces '## N.' up to the
                                         next '## ' heading)
       python3 -I -B secins.py header   (frag/header.md replaces the lines from '**Purpose and scope:**' to the line
                                         before '## 1.')
The fragment must begin with the section's own '## N.' heading (same title as the skeleton). Part sections 5 to 11 are
never touched here (partbuild.py makes them). Stops if the heading is not found exactly once.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")


def main():
    which = sys.argv[1]
    audit = C.read(AUDIT)
    if which == "header":
        frag = C.read(os.path.join(C.TOOLS, "frag", "header.md"))
        a = audit.index("**Purpose and scope:**")
        b = re.search(r"^## 1\. ", audit, re.M).start()
        audit = audit[:a] + frag.rstrip("\n") + "\n\n" + audit[b:]
    else:
        n = int(which)
        if 5 <= n <= 11:
            raise SystemExit("STOP: part sections are made by partbuild.py only")
        frag = C.read(os.path.join(C.TOOLS, "frag", "sec%d.md" % n))
        if not frag.startswith("## %d. " % n):
            raise SystemExit("STOP: fragment does not begin with its '## %d.' heading" % n)
        ms = list(re.finditer(r"^## %d\. .*$" % n, audit, re.M))
        if len(ms) != 1:
            raise SystemExit("STOP: heading '## %d.' found %d times" % (n, len(ms)))
        m = ms[0]
        if m.group(0) != frag.split("\n", 1)[0]:
            raise SystemExit("STOP: heading differs from the skeleton: %r" % m.group(0))
        nxt = re.search(r"^## ", audit[m.end():], re.M)
        end = m.end() + nxt.start() if nxt else len(audit)
        audit = audit[:m.start()] + frag.rstrip("\n") + "\n\n" + audit[end:]
        if not nxt:
            audit = audit.rstrip("\n") + "\n"
    with open(AUDIT, "w", encoding="utf-8") as f:
        f.write(audit)
    print("section %s written (%d characters in the AUDIT)" % (which, len(audit)))


if __name__ == "__main__":
    main()
