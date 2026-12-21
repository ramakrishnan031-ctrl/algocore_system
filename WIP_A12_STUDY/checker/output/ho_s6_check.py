"""Helper B scratch: compare HO section 6 rows with the AUDIT records (read-only).

Usage: python3 -I -B ho_s6_check.py <algocore_root> <ho_file>
For each HO section 6 row: checks the short heading against the record heading and prints
the HO "A12 named for" text next to the Owner line's words around the token A12.
Writes nothing.
"""
import os
import re
import sys

TOPIC_DIR = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION"
TOKEN = re.compile(r"(?<![A-Za-z0-9_-])A12(?![0-9])")
OWNER_LINE = re.compile(r"^\s*(?:[-*+]\s+(?:\*\*)?Owner[^:]*:|\*\*Owner[^*]*\*\*)")
HEAD = re.compile(r"^(#{1,6})\s+(.*)$")
REC_ID = re.compile(r"^([A-Z]{1,4}(?:-[A-Z]{1,3})?-?\d+[a-z]?)\s+[—-]\s*(.*)$")


def split_row(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def audit(root, topic):
    base = os.path.join(root, TOPIC_DIR)
    for d in sorted(os.listdir(base)):
        if d.startswith(topic + "_"):
            for f in sorted(os.listdir(os.path.join(base, d))):
                if f.startswith(topic + "_AUDIT") and f.endswith(".md"):
                    return os.path.join(base, d, f)


def main(argv):
    root, ho_file = argv[1], argv[2]
    found = {}
    for i in range(1, 12):
        t = "A%02d" % i
        with open(audit(root, t), encoding="utf-8") as fh:
            cur_id, cur_head = None, None
            for l in fh:
                m = HEAD.match(l)
                if m:
                    txt = m.group(2).strip()
                    r = REC_ID.match(txt)
                    if r:
                        cur_id, cur_head = r.group(1), r.group(2)
                    else:
                        cur_id, cur_head = "(no ID)", txt
                    continue
                if OWNER_LINE.match(l) and TOKEN.search(l):
                    found.setdefault((t, cur_id), []).append((cur_head, l.strip()))
    with open(ho_file, encoding="utf-8") as fh:
        ho = fh.read().split("\n")
    s6 = next(i for i, l in enumerate(ho) if l.startswith("## 6."))
    s7 = next(i for i, l in enumerate(ho) if l.startswith("## 7."))
    for l in ho[s6:s7]:
        if not re.match(r"^\| \d+ \|", l):
            continue
        c = split_row(l)
        recs = found.get((c[1], c[2]), [])
        hh = c[3].replace("…", "").strip()
        ok = any(h.startswith(hh) for h, _ in recs)
        ctx = []
        for _, ol in recs[:2]:
            for mm in TOKEN.finditer(ol):
                ctx.append(ol[max(0, mm.start() - 90):mm.start() + 50])
                break
        print("%s %s %s | head_ok=%s | named_for=[%s] | OWNER: %s" % (
            c[0], c[1], c[2], ok, c[4][:70], " ## ".join(ctx)[:260]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
