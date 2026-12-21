"""AUDIT records of A01-A11 whose Owner line names A12, split by whether an owner-row handoff covers them. Read-only.
Usage: python3 -I -B owner_text_a12.py <algocore_system_dir> <out_tsv>
Rule: in each <topic>_AUDIT_*.md, a line matching OWNER_RE (a bullet or bold 'Owner...:' line) that contains the
token 'A12' is attributed to the record ID of the nearest preceding Markdown heading (first ID-like token in it).
Covered = the ID is in that topic's A12 owner row (A01-A10 records) or, for A11, is cited in the rows under
'Owner topic A12' of the A11 AUDIT's section 13.1. Writes topic, ID, covered(Y/N), heading (100), owner (160).
"""
import glob
import os
import re
import sys

OWNER_RE = re.compile(r"^\s*[-*]*\s*\**Owner[^|]*?\**:")
ID_RE = re.compile(r"\b([A-Z]{1,3}-\d{1,3}[a-z]?|C\d{1,2}[a-z]?|L1-\d{3})\b")
A12_RE = re.compile(r"\bA12\b")


def owner_row_ids(rec_path):
    ids = set()
    for line in open(rec_path, encoding="utf-8"):
        if line.startswith("| A12 |"):
            ids |= set(ID_RE.findall(line.split("|")[2]))
            for m in re.finditer(r"\b([A-Z]+)-(\d+) to \1-(\d+)", line):
                for n in range(int(m.group(2)), int(m.group(3)) + 1):
                    ids.add(f"{m.group(1)}-{n:02d}")
    return ids


def a11_section_ids(audit_path):
    ids, on = set(), False
    for line in open(audit_path, encoding="utf-8"):
        if line.startswith("#### Owner topic A12"):
            on = True
            continue
        if on and line.startswith("#### "):
            break
        if on:
            ids |= set(ID_RE.findall(line))
    return ids


def main():
    root, out = sys.argv[1], sys.argv[2]
    tw = os.path.join(root, "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION")
    rows = []
    for t in [f"A{n:02d}" for n in range(1, 12)]:
        audit = glob.glob(os.path.join(tw, f"{t}_*/{t}_AUDIT_*.md"))[0]
        if t == "A11":
            covered = a11_section_ids(audit)
        else:
            covered = owner_row_ids(glob.glob(os.path.join(tw, f"{t}_*/{t}_RECONCILED_TOPIC_RECORD_*.md"))[0])
        heading, hid = "", ""
        for line in open(audit, encoding="utf-8"):
            if line.startswith("#"):
                heading = line.strip("# \n")
                m = ID_RE.search(heading)
                hid = m.group(1) if m else ""
                continue
            if OWNER_RE.match(line) and A12_RE.search(line):
                rows.append((t, hid or "(no ID)", "Y" if hid in covered else "N", heading[:100],
                             line.strip()[:160].replace("\t", " ")))
    with open(out, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write("\t".join(r) + "\n")
    tot = len(rows)
    cov = sum(1 for r in rows if r[2] == "Y")
    uniq_n = len({(r[0], r[1]) for r in rows if r[2] == "N"})
    print(f"OWNER LINES NAMING A12 {tot}; COVERED BY OWNER ROW / 13.1 {cov}; NOT COVERED {tot - cov} "
          f"({uniq_n} distinct topic+ID)")
    for t in [f"A{n:02d}" for n in range(1, 12)]:
        n_all = sum(1 for r in rows if r[0] == t)
        n_nc = len({r[1] for r in rows if r[0] == t and r[2] == "N"})
        print(f"{t}: owner lines {n_all}; not covered (distinct IDs) {n_nc}")


if __name__ == "__main__":
    main()
