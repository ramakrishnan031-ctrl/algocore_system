"""For each AU6 local source ID, the AU6 records (draft sections 3 and 4) whose text names it.
Usage: python3 -I -B g_au6.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402


def main():
    txt = G.read(G.DRAFTS["AU6"])
    lines = txt.split("\n")
    s3 = next(i for i, l in enumerate(lines) if l.startswith("## 3"))
    s5 = next(i for i, l in enumerate(lines) if l.startswith("## 5"))
    cites = {}
    cur = None
    for l in lines[s3:s5]:
        m = re.match(r"^##### (SH-\d\d)\b", l)
        if m:
            cur = m.group(1)
        m2 = re.match(r"^\| (SH-\d\d) \|", l)
        rec = m2.group(1) if m2 else cur
        if rec is None:
            continue
        for x in re.findall(r"\bAU6C?-IS-\d{3}\b", l):
            cites.setdefault(x, set()).add(rec)
    ids = sorted(set(re.findall(r"\bAU6-IS-\d{3}\b", txt)))
    none = []
    for i in ids:
        recs = sorted(cites.get(i, []))
        if recs:
            print("%s\t%s" % (i, ", ".join(recs)))
        else:
            none.append(i)
    print("no record cites:", " ".join(none))


if __name__ == "__main__":
    main()
