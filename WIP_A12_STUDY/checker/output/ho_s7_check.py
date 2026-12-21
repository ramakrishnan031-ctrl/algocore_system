"""Helper B scratch: compare HO section 7 rows with the Open Issues Register (read-only).

Usage: python3 -I -B ho_s7_check.py <algocore_root> <ho_file>
For each HO section 7 row: prints the HO status and short question/title next to the
register entry's Status row, title and the start of its Question row.
Writes nothing.
"""
import os
import re
import sys

OIR_REL = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md"


def split_row(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def main(argv):
    root, ho_file = argv[1], argv[2]
    with open(os.path.join(root, OIR_REL), encoding="utf-8") as fh:
        oir = fh.read().split("\n")
    ent = {}
    cur = None
    for l in oir:
        m = re.match(r"^### (\S+) — (.*)$", l)
        if m:
            cur = {"title": m.group(2)}
            ent[m.group(1)] = cur
            continue
        if l.startswith("## ") or l.startswith("### "):
            cur = None
            continue
        if cur is not None and l.startswith("|"):
            c = split_row(l)
            if len(c) >= 2 and c[0] not in ("Field", "---"):
                cur.setdefault(c[0], c[1])
    with open(ho_file, encoding="utf-8") as fh:
        ho = fh.read().split("\n")
    s7 = next(i for i, l in enumerate(ho) if l.startswith("## 7."))
    s8 = next(i for i, l in enumerate(ho) if l.startswith("## 8."))
    for l in ho[s7:s8]:
        if not re.match(r"^\| \d+ \|", l):
            continue
        c = split_row(l)
        e = ent.get(c[1], {})
        q = e.get("Question or discrepancy", "")
        if len(c) == 7:
            hq = c[3].replace("…", "").strip()
            qok = hq[:60] in q
            print("%s | HO item=[%s] | HO status=[%s] || OIR status=[%s] | Qmatch=%s" % (
                c[1], c[2], c[4], e.get("Status", "")[:170], qok))
            if not qok:
                print("    HOq=[%s]\n    OIRq=[%s]" % (hq[:120], q[:400]))
        else:
            ht = c[2].replace("…", "").strip()
            print("%s | HO title ok=%s | HO status=[%s] || OIR status=[%s]" % (
                c[1], e.get("title", "").startswith(ht), c[3], e.get("Status", "")[:170]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
