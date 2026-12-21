#!/usr/bin/env python3
"""A11 step 10, drafting helper, l18: the five AUDIT correction candidates N1 to N5 (record section 23.1).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l18_n_cells.py
Inputs: the AUDIT at 10a51ac (git show; SHA-256 checked by lib); the AUDIT at 35a0516 (git show, read-only), compared
byte for byte with the pinned AUDIT, because Claude's step-10 notes give AUDIT lines at 35a0516; Claude's step-10
notes (working material, D-17; inputs/provenance/step9/commit2/..., SHA-256 checked against inputs/PROVENANCE_PINS.tsv)
for the candidate values only.
Method: for each cell, the AUDIT line, the nearest heading above it, the cell's column name (from the table's header
row) and the committed value, as written; N5 is not a table cell: the clause of line 9560 that holds "L1-1735". The
candidate value: the notes' "Candidate:" line(s) of that item, as written.
Units: cells (5).
Output: raw/L18_n_cells.txt with table L18_CELLS.
"""
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402

NOTES = os.path.join(lib.F, "inputs", "provenance", "step9", "commit2",
                     "A11_STEP10_NOTES_AUDIT_CORRECTION_CANDIDATES_2026-12-20.txt")
NOTES_REL = "provenance/step9/commit2/A11_STEP10_NOTES_AUDIT_CORRECTION_CANDIDATES_2026-12-20.txt"


def esc(s):
    return s.replace("|", "\\|")


def heading_above(L, ln):
    for i in range(ln - 1, 0, -1):
        if L[i - 1].startswith("#"):
            return L[i - 1].lstrip("#").strip()
    return "-"


def header_above(L, ln):
    for i in range(ln - 1, 0, -1):
        s = L[i - 1]
        if s.startswith("|") and i < len(L) and lib.is_sep_row(L[i]):
            return lib.split_row(s)
    return []


def main():
    L = lib.lines_of("AUDIT")
    out = ["L18 N cells: AUDIT (SHA-256 %s) at %s" % (lib.sha_of("AUDIT"), lib.COMMIT[:7])]
    r = subprocess.run(["git", "-C", lib.REPO, "show", "35a0516:" + lib.P["AUDIT"]], capture_output=True)
    same = hashlib.sha256(r.stdout).hexdigest() == lib.sha_of("AUDIT") if r.returncode == 0 else False
    out.append("AUDIT at 35a0516 byte-identical to the pinned AUDIT at 10a51ac: %s" % ("yes" if same else "NO"))
    pin = None
    with open(os.path.join(lib.F, "inputs", "PROVENANCE_PINS.tsv"), encoding="utf-8") as f:
        for line in f:
            c = line.rstrip("\n").split("\t")
            if c and c[0] == NOTES_REL:
                pin = c[1]
    with open(NOTES, "rb") as f:
        nb = f.read()
    nsha = hashlib.sha256(nb).hexdigest()
    out.append("step-10 notes (working material): SHA-256 %s; pinned %s: %s" % (nsha, pin, "OK" if nsha == pin
                                                                                else "MISMATCH"))
    if nsha != pin:
        raise SystemExit("notes pin mismatch")
    N = nb.decode("utf-8").splitlines()
    cand = {}
    cur = None
    for s in N:
        m = re.match(r"^(N[1-5])\s", s)
        if m:
            cur = m.group(1)
            cand[cur] = []
            continue
        if cur and s.startswith("    "):
            cand[cur].append(s.strip())
        elif cur and not s.strip():
            cur = None
    spec = [("N1", 434, "Table rows in that subsection"), ("N2", 436, "Table rows in that subsection"),
            ("N3", 305, "Disposition or outcome, as the part states it"),
            ("N4", 12783, "Part entries by outcome kind"), ("N5", 9560, None)]
    out.append("")
    out.append("BEGIN TABLE L18_CELLS")
    out.append("| Cell | AUDIT line | Under the heading | Column (header row), or the clause | Committed value, as written "
               "| Candidate value (Claude's step-10 notes, working material), as written |")
    out.append("|---|---|---|---|---|---|")
    for nid, ln, col in spec:
        s = L[ln - 1]
        if col:
            hdr = header_above(L, ln)
            cells = lib.split_row(s)
            k = hdr.index(col) if col in hdr else -1
            val = cells[k] if 0 <= k < len(cells) else "NOT FOUND"
            first = cells[0] if cells else ""
            colname = "%s (row \"%s\")" % (col, first)
        else:
            m = re.search(r"[^;(]*\(L1-1735[^)]*\)", s)
            val = m.group(0).strip() if m else "NOT FOUND"
            colname = "the clause of the line that holds \"L1-1735\""
        cl = [x for x in cand.get(nid, []) if x.startswith("Candidate:")]
        ci = cand.get(nid, []).index(cl[0]) if cl else -1
        ctext = " ".join(cand[nid][ci:]) if ci >= 0 else "NOT FOUND"
        k2 = ctext.find("Label:")
        ctext = ctext[:k2].strip() if k2 >= 0 else ctext
        out.append("| %s | %d | %s | %s | %s | %s |" % (nid, ln, esc(heading_above(L, ln)), esc(colname), esc(val),
                                                         esc(ctext)))
    out.append("END TABLE L18_CELLS")
    lib.write_raw("L18_n_cells.txt", out)


if __name__ == "__main__":
    main()
