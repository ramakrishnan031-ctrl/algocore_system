"""Print the KNOWN DEFECT words of the "Result and classification" field (draft wording and markers removed) of the
records of one part, with this checker's class, for reading.
Usage: python3 -I -B h_kdshow.py <part> [<class filter>]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h_sec14 as H  # noqa: E402


def main():
    part = sys.argv[1]
    for p, rid, b in H.blocks():
        if p != part:
            continue
        t = re.sub(r"\s+", " ", H.clean(H.field(b, "Result and classification")))
        hits = [m.start() for m in re.finditer(r"KNOWN DEFECT|\(a\)|contested", t)]
        snip = " ... ".join(t[max(0, h - 40):h + 130] for h in hits[:3]) or t[:200]
        print("%s: %s" % (rid, snip[:520]))


if __name__ == "__main__":
    main()
