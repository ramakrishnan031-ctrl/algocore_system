"""Helper B scratch: re-derive counts C4 and C5 (read-only).

Usage: python3 -I -B ho_c4_c5_count.py <algocore_root> <ho_file>
C4: in each A01-A11 AUDIT, lines that are a bullet or bold "Owner...:" line containing
    the token A12; attributed to the record ID of the nearest preceding heading (or the
    heading text when it carries no record ID); covered when that ID is in the topic's
    A12 owner row (A01-A10) or is cited in the A11 AUDIT 13.1 "Owner topic A12" rows.
C5: the Open Issues Register split at "### <ID> — " headings (an entry ends at the next
    "## " or "### " heading); OWNER when its Owner row has the token A12, MENTION when
    another line of the entry (title included) has it.
Also lists the HO section 6 and section 7 table rows and compares them with the output.
Writes nothing; prints a report.
"""
import os
import re
import sys

TOPIC_DIR = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION"
OIR_REL = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md"
TOKEN = re.compile(r"(?<![A-Za-z0-9_-])A12(?![0-9])")
OWNER_LINE = re.compile(r"^\s*(?:[-*+]\s+(?:\*\*)?Owner[^:]*:|\*\*Owner[^*]*\*\*)")
HEAD = re.compile(r"^(#{1,6})\s+(.*)$")
REC_ID = re.compile(r"^([A-Z]{1,4}(?:-[A-Z]{1,3})?-?\d+[a-z]?)\s+[—-]")


def split_row(line):
    s = line.strip().strip("|")
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def expand(token):
    token = token.strip()
    m = re.match(r"^([A-Z]+)-(\d+) to ([A-Z]+)-(\d+)$", token)
    if m and m.group(1) == m.group(3):
        w = len(m.group(2))
        return ["%s-%0*d" % (m.group(1), w, n) for n in range(int(m.group(2)), int(m.group(4)) + 1)]
    return [token]


def owner_items(cell):
    items = []
    if re.match(r"^[A-Z]+ \(", cell):
        for g in re.findall(r"[A-Z]+ \(([^)]*)\)", cell):
            for t in g.split(","):
                items.extend(expand(t))
        return items
    for part in cell.split(";"):
        for t in re.split(r",(?![^()]*\))", part):
            if t.strip():
                items.extend(expand(t))
    return items


def topic_file(root, topic, kind):
    base = os.path.join(root, TOPIC_DIR)
    for d in sorted(os.listdir(base)):
        if d.startswith(topic + "_"):
            for f in sorted(os.listdir(os.path.join(base, d))):
                if f.startswith("%s_%s" % (topic, kind)) and f.endswith(".md"):
                    return os.path.join(base, d, f)
    return None


def main(argv):
    root, ho_file = argv[1], argv[2]
    owner = {}
    for i in range(1, 11):
        t = "A%02d" % i
        with open(topic_file(root, t, "RECONCILED_TOPIC_RECORD"), encoding="utf-8") as fh:
            for ln in fh:
                if re.match(r"^\| *A12 *\|", ln):
                    owner[t] = set(owner_items(split_row(ln)[1]))
                    break
    # A11 13.1 rows: IDs cited in the rows under "#### Owner topic A12"
    a11 = topic_file(root, "A11", "AUDIT")
    with open(a11, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    s = next(i for i, l in enumerate(lines) if l.startswith("#### Owner topic A12"))
    e = next(i for i in range(s + 1, len(lines)) if lines[i].startswith("#### "))
    a11_ids = set()
    a11_rows = 0
    for l in lines[s:e]:
        if re.match(r"^\| *A12", l):
            a11_rows += 1
            a11_ids.update(re.findall(r"\b[A-Z]{2,3}-\d{2,3}\b", l))
    owner["A11"] = a11_ids
    print("A11 13.1 rows:", a11_rows, "IDs cited:", len(a11_ids))
    # C4
    total = covered = 0
    per = {}
    nc_list = []
    for i in range(1, 12):
        t = "A%02d" % i
        with open(topic_file(root, t, "AUDIT"), encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        cur = None
        for l in lines:
            m = HEAD.match(l)
            if m:
                txt = m.group(2).strip()
                r = REC_ID.match(txt)
                cur = r.group(1) if r else "§" + txt[:40]
                continue
            if OWNER_LINE.match(l) and TOKEN.search(l):
                total += 1
                cid = cur or "§(none)"
                if cid in owner.get(t, set()):
                    covered += 1
                else:
                    per[t] = per.get(t, 0) + 1
                    nc_list.append((t, cid))
    distinct = sorted(set(nc_list))
    print("C4 OWNER LINES NAMING A12", total, "COVERED", covered, "NOT COVERED", total - covered,
          "distinct", len(distinct))
    print("C4 per topic not covered", per)
    print("C4 not covered list", ["%s %s" % x for x in nc_list])
    # HO section 6 rows
    with open(ho_file, encoding="utf-8") as fh:
        ho = fh.read().split("\n")
    s6 = next(i for i, l in enumerate(ho) if l.startswith("## 6."))
    s7 = next(i for i, l in enumerate(ho) if l.startswith("## 7."))
    s8 = next(i for i, l in enumerate(ho) if l.startswith("## 8."))
    rows6 = [split_row(l) for l in ho[s6:s7] if re.match(r"^\| \d+ \|", l)]
    print("HO section 6 rows", len(rows6))
    ho6 = [(c[1], c[2]) for c in rows6]
    print("HO6 (topic,ID):", ho6)
    # C5
    with open(os.path.join(root, OIR_REL), encoding="utf-8") as fh:
        oir = fh.read().split("\n")
    entries = []
    cur = None
    for l in oir:
        m = re.match(r"^### (\S+) — ", l)
        if m:
            cur = {"id": m.group(1), "lines": [l]}
            entries.append(cur)
            continue
        if l.startswith("## ") or l.startswith("### "):
            cur = None
            continue
        if cur is not None:
            cur["lines"].append(l)
    own, men = [], []
    for en in entries:
        orow = [l for l in en["lines"] if re.match(r"^\| *Owner *\|", l)]
        if any(TOKEN.search(l) for l in orow):
            own.append(en["id"])
        elif any(TOKEN.search(l) for l in en["lines"]):
            men.append(en["id"])
    print("C5 ENTRIES", len(entries), "OWNER", len(own), "MENTION", len(men))
    print("C5 OWNER", own)
    print("C5 MENTION", men)
    rows7 = [split_row(l) for l in ho[s7:s8] if re.match(r"^\| \d+ \|", l)]
    print("HO section 7 rows", len(rows7))
    print("HO7 IDs", [c[1] for c in rows7])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
