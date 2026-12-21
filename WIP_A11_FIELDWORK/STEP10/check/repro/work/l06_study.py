#!/usr/bin/env python3
"""A11 step 10, drafting helper, l06: the STUDY's sections 2 to 14 by subsection, for Part A of the record, and
the AUDIT's refinements of STUDY statements.
Reads the STUDY and the AUDIT at 10a51ac (pinned). Writes raw/L06_study.txt only.
Per STUDY subsection (### heading, or the ## section where it has none): its line range, the labels its bullets
open with, the STUDY statement IDs it names (P<n>-S<nnn>, ranges "X to Y" expanded), and the opening of its first
bullet (to 330 characters).
Refinement flags (unit: STUDY statement IDs): an ID named in an AUDIT 2.2 manifest cell (cell 3) whose point's
disposition (cell 4, markers removed) is EXTENDED, NARROWED or CORRECTED by AUDIT 14.3's order or by its opening
word; and an ID named in an AUDIT 13.2 table row.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402

SID = re.compile(r"\bP([1-7])-S(\d{3})\b")
RANGE = re.compile(r"\bP([1-7])-S(\d{3}) to P([1-7])-S(\d{3})\b")
LABELS = ["FACT and INTERPRETATION", "FACT", "INTERPRETATION", "UNKNOWN / NOT ESTABLISHED", "HISTORICAL",
          "OPEN QUESTION", "KNOWN DEFECT"]
KORDER = ["disposition in AU", "cited only", "not applicable", "reference only", "stays as recorded",
          "allocation note", "OPEN FOR RAMA", "CORRECTED", "EXTENDED", "NARROWED", "CONFIRMED", "pointer",
          "read in full", "answered"]
FOUR = ["CONFIRMED", "EXTENDED", "NARROWED", "CORRECTED"]


def ids_in(text):
    out = set()
    for m in RANGE.finditer(text):
        if m.group(1) == m.group(3):
            for n in range(int(m.group(2)), int(m.group(4)) + 1):
                out.add("P%s-S%03d" % (m.group(1), n))
    for m in SID.finditer(text):
        out.add("P%s-S%s" % (m.group(1), m.group(2)))
    return out


def compress(ids):
    by = {}
    for s in ids:
        by.setdefault(s[:2], []).append(int(s[4:]))
    parts = []
    for p in sorted(by):
        ns = sorted(by[p])
        start = prev = ns[0]
        for n in ns[1:] + [None]:
            if n is not None and n == prev + 1:
                prev = n
                continue
            parts.append("%s-S%03d" % (p, start) if start == prev else "%s-S%03d to %s-S%03d" % (p, start, p, prev))
            if n is not None:
                start = prev = n
    return ", ".join(parts)


def kind(cell):
    c = cell.replace("FH-37 cited only", "FH-37 c-only").replace("FH-37, cited only", "FH-37, c-only")
    for w in KORDER:
        if w in c:
            return w
    return "other"


def opening(cell):
    body = re.sub(r"^AU\d: ", "", cell)
    best, pos = None, None
    for w in FOUR:
        k = body.find(w)
        if k >= 0 and (pos is None or k < pos):
            best, pos = w, k
    return best or "none"


def refinements(A):
    ref = {}
    a, b = lib.subsection_bounds(A, "2.2")
    for i in range(a, b):
        s = A[i]
        if not s.startswith("| A-"):
            continue
        c = lib.split_row(s)
        d = lib.strip_markers(c[3].strip())
        k, o = kind(d), opening(d)
        if k in ("EXTENDED", "NARROWED", "CORRECTED") or o in ("EXTENDED", "NARROWED", "CORRECTED"):
            for sid in ids_in(c[2]):
                ref.setdefault(sid, []).append("%s %s (AUDIT line %d)" % (c[0].strip(), k if k in (
                    "EXTENDED", "NARROWED", "CORRECTED") else o, i + 1))
    a2, b2 = lib.subsection_bounds(A, "13.2")
    part = ""
    for i in range(a2, b2):
        s = A[i]
        if s.startswith("#### "):
            part = s[5:].strip()
        t = s[2:] if s.startswith("> ") else s
        if not t.startswith("|") or lib.is_sep_row(t):
            continue
        first = lib.split_row(t)[0].strip()
        for sid in ids_in(t):
            ref.setdefault(sid, []).append("13.2 %s row %s (AUDIT line %d)" % (part, first[:20], i + 1))
    return ref


def main():
    S = lib.lines_of("STUDY")
    A = lib.lines_of("AUDIT")
    ref = refinements(A)
    out = ["L06 study: STUDY sections 2 to 14 by subsection, with AUDIT refinement flags",
           "Inputs: STUDY SHA-256 %s; AUDIT SHA-256 %s (both at 10a51ac)" % (lib.sha_of("STUDY"), lib.sha_of("AUDIT")),
           ""]
    heads = []
    for i, l in enumerate(S):
        if l.startswith("## ") or l.startswith("### "):
            heads.append((i, l))
    sel = []
    for j, (i, l) in enumerate(heads):
        m = re.match(r"^##+ (\d+)(?:\.(\d+))?\.? ", l)
        if not m:
            continue
        sec = int(m.group(1))
        if sec < 2 or sec > 14:
            continue
        end = heads[j + 1][0] if j + 1 < len(heads) else len(S)
        sel.append((i, end, l))
    all_ids = set()
    flagged = set()
    for i, end, l in sel:
        body = S[i + 1:end]
        text = "\n".join(body)
        ids = ids_in(text)
        all_ids |= ids
        labs = []
        first = ""
        for b in body:
            if b.startswith("- "):
                for lab in LABELS:
                    if b[2:].startswith(lab):
                        if lab not in labs:
                            labs.append(lab)
                        break
                if not first:
                    first = b[2:]
            elif b.strip() and not first and not b.startswith("|"):
                first = b
        out.append("== %s (STUDY lines %d to %d)" % (l.strip(), i + 1, end))
        out.append("labels: %s" % (", ".join(labs) if labs else "-"))
        out.append("IDs (%d): %s" % (len(ids), compress(ids) if ids else "-"))
        fl = sorted(x for x in ids if x in ref)
        for x in fl:
            flagged.add(x)
            out.append("REFINED %s: %s" % (x, "; ".join(ref[x])))
        out.append("first: %s" % first[:330])
        out.append("")
    out.append("subsections listed: %d" % len(sel))
    out.append("distinct STUDY statement IDs named in sections 2 to 14: %d" % len(all_ids))
    out.append("of them with a refinement flag: %d: %s" % (len(flagged), compress(flagged) if flagged else "-"))
    out.append("all IDs with a refinement flag (any STUDY section): %d" % len(ref))
    for x in sorted(ref, key=lambda s: (s[:2], int(s[4:]))):
        out.append("  %s: %s" % (x, "; ".join(ref[x])))
    lib.write_raw("L06_study.txt", out)


if __name__ == "__main__":
    main()
