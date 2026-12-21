#!/usr/bin/env python3
"""A11 step 10, drafting helper, l05: the 197 points for the AUDIT (AUDIT section 2.2) as disposed, and the
AUDIT section 13.2 rows that name a STUDY statement.
Reads the AUDIT at 10a51ac (pinned). Writes raw/L05_points.txt only.
Two counting conventions, each named:
 (K) AUDIT 14.3's convention (AUDIT line 12779): the kind of an entry is the first of these words found in it, in
     this order: disposition in AU<k>, cited only, not applicable, reference only, stays as recorded, allocation
     note, OPEN FOR RAMA, CORRECTED, EXTENDED, NARROWED, CONFIRMED, pointer, read in full, answered; then a record
     outcome. With 14.3's own note (AUDIT line 12793): words "cited only" that describe how another record or item
     is cited (A-011's and A-130's "FH-37 cited only") do not decide the kind.
 (O) Opening word (S9-P01, the parts' own convention): the first of CONFIRMED, EXTENDED, NARROWED, CORRECTED by
     position in the cell after its "AU<k>:" prefix.
Markers and kept draft wordings are removed before reading (lib.strip_markers), as AUDIT 14 does.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402

KORDER = ["disposition in AU", "cited only", "not applicable", "reference only", "stays as recorded",
          "allocation note", "OPEN FOR RAMA", "CORRECTED", "EXTENDED", "NARROWED", "CONFIRMED", "pointer",
          "read in full", "answered"]
FOUR = ["CONFIRMED", "EXTENDED", "NARROWED", "CORRECTED"]
STUDY_ID = re.compile(r"\bP[1-7]-S\d{3}\b")


def kind_14_3(cell):
    c = cell.replace("FH-37 cited only", "FH-37 c-only").replace("FH-37, cited only", "FH-37, c-only")
    for w in KORDER:
        if w in c:
            return w
    return "record outcome or other"


def opening_word(cell):
    best, pos = None, None
    for w in FOUR:
        k = cell.find(w)
        if k >= 0 and (pos is None or k < pos):
            best, pos = w, k
    return best or "none of the four words"


def main():
    L = lib.lines_of("AUDIT")
    a, b = lib.subsection_bounds(L, "2.2")
    rows = []
    for i in range(a, b):
        s = L[i]
        if not s.startswith("| A-"):
            continue
        c = lib.split_row(s)
        rows.append((i + 1, c))
    out = ["L05 points: AUDIT section 2.2 (the 197 points for the AUDIT) and section 13.2 rows naming a STUDY "
           "statement", "Input: AUDIT at 10a51ac, SHA-256 %s" % lib.sha_of("AUDIT"),
           "2.2 bounds: AUDIT lines %d to %d" % (a + 1, b), ""]
    keys = [c[0].strip() for _, c in rows]
    out.append("rows with a key A-nnn: %d; distinct keys: %d; keys A-001..A-197 all present: %s" % (
        len(rows), len(set(keys)), "yes" if sorted(keys) == ["A-%03d" % n for n in range(1, 198)] else "NO"))
    out.append("cells per row: %s" % sorted(set(len(c) for _, c in rows)))
    out.append("field mapping: cell 1 Key; 2 Part and place; 3 Manifest line (shortened); 4 Disposition or outcome, "
               "as the part states it; 5 Record(s)")
    out.append("")
    kcount, ocount, bypart = {}, {}, {}
    table, combined = [], []
    sid_map = {}
    for ln, c in rows:
        key, place, mline, disp, recs = [x.strip() for x in c[:5]]
        part = place.split(",")[0].strip()
        d = lib.strip_markers(disp)
        k = kind_14_3(d)
        body = re.sub(r"^AU\d: ", "", d)
        o = opening_word(body)
        kcount[k] = kcount.get(k, 0) + 1
        ocount[o] = ocount.get(o, 0) + 1
        bypart[part] = bypart.get(part, 0) + 1
        nfour = sum(1 for w in FOUR if w in body)
        if nfour >= 2:
            combined.append(key)
        sids = sorted(set(STUDY_ID.findall(mline)))
        for sid in sids:
            sid_map.setdefault(sid, []).append((key, k, o, ln))
        point = mline.split(" / ")[0].strip()
        table.append((key, part, place, point, k, o, recs, ln, sids))
    out.append("COUNTS (unit: 2.2 rows = points, one row per key; AUDIT line 188: every key is in exactly one row)")
    out.append("by part (first part named in cell 2): " + "; ".join("%s %d" % (p, bypart[p]) for p in sorted(bypart)))
    out.append("convention K (AUDIT 14.3 order): " + "; ".join(
        "%s %d" % (w, kcount[w]) for w in KORDER + ["record outcome or other"] if w in kcount) +
        "; total %d" % sum(kcount.values()))
    out.append("convention O (opening word): " + "; ".join(
        "%s %d" % (w, ocount[w]) for w in FOUR + ["none of the four words"] if w in ocount) +
        "; total %d" % sum(ocount.values()))
    out.append("cells naming two or more of the four words (after markers removed, any position): %d: %s" % (
        len(combined), ", ".join(combined)))
    diff = [t for t in table if not (t[4] == t[5])]
    out.append("keys whose kind differs between K and O: %d" % len(diff))
    out.append("")
    out.append("BEGIN TABLE L05_NOT_CONFIRMED")
    out.append("| Key | Part and place | STUDY point (manifest line, to its first \" / \") | Kind, AUDIT 14.3 order "
               "| Opening word | Record(s) | AUDIT line |")
    out.append("|---|---|---|---|---|---|---|")
    n = 0
    for key, part, place, point, k, o, recs, ln, sids in table:
        if k == "CONFIRMED" and o == "CONFIRMED":
            continue
        n += 1
        out.append("| %s | %s | %s | %s | %s | %s | %d |" % (key, place, point, k, o, recs, ln))
    out.append("END TABLE L05_NOT_CONFIRMED")
    out.append("rows in L05_NOT_CONFIRMED (kind or opening word other than CONFIRMED): %d" % n)
    out.append("")
    out.append("STUDY statement IDs named in a 2.2 manifest cell, with key, kind (K), opening word (O) and AUDIT line:")
    for sid in sorted(sid_map, key=lambda x: (x[:2], int(x[4:]))):
        out.append("  %s: %s" % (sid, "; ".join("%s %s/%s L%d" % t for t in sid_map[sid])))
    out.append("")
    # A-137
    for key, part, place, point, k, o, recs, ln, sids in table:
        if key == "A-137":
            out.append("A-137: AUDIT line %d; kind K %s; opening word %s; records %s" % (ln, k, o, recs))
            out.append("A-137 disposition cell (first 600 characters, markers kept): " +
                       [c for l2, c in rows if l2 == ln][0][3].strip()[:600])
    out.append("")
    # 13.2 rows naming a STUDY statement
    a2, b2 = lib.subsection_bounds(L, "13.2")
    part = ""
    hits = []
    for i in range(a2, b2):
        s = L[i]
        if s.startswith("#### "):
            part = s[5:].strip()
        t = s[2:] if s.startswith("> ") else s
        if not t.startswith("|") or lib.is_sep_row(t):
            continue
        c = lib.split_row(t)
        sids = sorted(set(STUDY_ID.findall(t)), key=lambda x: (x[:2], int(x[4:])))
        if sids:
            hits.append((i + 1, part, c[0].strip(), sids))
    out.append("13.2 bounds: AUDIT lines %d to %d" % (a2 + 1, b2))
    out.append("BEGIN TABLE L05_13_2_STUDY")
    out.append("| AUDIT line | Part (13.2 heading) | Row (first cell) | STUDY statement IDs as written (a range gives "
               "its two ends) |")
    out.append("|---|---|---|---|")
    for ln, p, first, sids in hits:
        out.append("| %d | %s | %s | %s |" % (ln, p, first[:60], ", ".join(sids)))
    out.append("END TABLE L05_13_2_STUDY")
    out.append("13.2 table rows naming at least one STUDY statement ID (P1-S001 form): %d" % len(hits))
    lib.write_raw("L05_points.txt", out)


if __name__ == "__main__":
    main()
