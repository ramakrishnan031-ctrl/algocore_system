"""Print the "Severity or impact" field (draft wording and markers removed) of the records named, with the words
"latent" and "minor" in context, for reading.
Usage: python3 -I -B h_sevshow.py <ID> [<ID> ...]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h_sec14 as H  # noqa: E402


def main():
    want = set(sys.argv[1:])
    for part, rid, b in H.blocks():
        if rid not in want:
            continue
        s = H.clean(H.field(b, "Severity or impact"))
        s = re.sub(r"\s+", " ", s)
        hits = [m.start() for m in re.finditer(r"latent|minor", s, re.I)]
        print("%s: %s" % (rid, " ... ".join(s[max(0, h - 90):h + 60] for h in hits)[:900]))


if __name__ == "__main__":
    main()
