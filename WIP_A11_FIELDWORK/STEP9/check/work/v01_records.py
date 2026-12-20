#!/usr/bin/env python3
"""C1 (step9-checker): AUDIT records against the Audit Findings Register's A11 section.
Sources: AUDIT (35a0516) sections 5.3-11.3, 5.4-11.4, 14.1; AFR A11 section (header lines, rows, counts).
Output: check/raw/V01_records.txt."""
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = []
P = out.append

als = lib.lines(lib.AUDIT)
sections, subs, blocks, mrows = lib.audit_structure(als)
P("V01 C1 - AUDIT records against the Audit Findings Register A11 section (step9-checker)")
P("AUDIT lines: %d; record blocks ('##### <ID> — '): %d; n.4 table rows with a part record ID: %d" % (
    len(als), len(blocks), len(mrows)))
P("")

# ---------------------------------------------------------------- A. blocks and MATCH rows by part / place / result
P("== A. Records by part, place and result (result = first word of the Result and classification field, draft "
  "wording removed; MATCH rows = n.4 table rows) ==")
by = defaultdict(Counter)
place = Counter()
ids_seen = Counter()
recs = {}
for b in blocks:
    rw = lib.result_word(b)
    by[b.part][rw] += 1
    place[(b.part, b.sub, rw)] += 1
    ids_seen[b.id] += 1
    recs[b.id] = ("block", b.sub, rw, b.line)
for rid, ln, cells, sb in mrows:
    by[lib.PREFIX_PART[rid[:2]]]["MATCH(row)"] += 1
    place[(lib.PREFIX_PART[rid[:2]], sb, "MATCH(row)")] += 1
    ids_seen[rid] += 1
    recs[rid] = ("row", sb, "MATCH", ln)
P("place counts (part, subsection, result): " + "; ".join("%s %s %s=%d" % (k[0], k[1], k[2], v)
                                                          for k, v in sorted(place.items(),
                                                                             key=lambda kv: str(kv[0]))))
exp141 = {"AU1": (20, 1, 19), "AU2": (32, 1, 18), "AU3": (31, 3, 12), "AU4": (37, 2, 22), "AU5": (27, 6, 18),
          "AU6": (30, 1, 28), "AU7": (17, 0, 8)}
tot = Counter()
P("part | ISSUE | UNKNOWN | MATCH (blocks + rows) | records | 14.1 (ISSUE, UNKNOWN, MATCH) | equal")
for part in lib.PART_ORDER:
    c = by[part]
    iss, unk = c["ISSUE"], c["UNKNOWN"]
    mat = c["MATCH"] + c["MATCH(row)"]
    others = {k: v for k, v in c.items() if k not in ("ISSUE", "UNKNOWN", "MATCH", "MATCH(row)")}
    tot.update({"ISSUE": iss, "UNKNOWN": unk, "MATCH": mat, "MATCHblocks": c["MATCH"]})
    P("%s | %d | %d | %d (%d blocks + %d rows) | %d | %s | %s%s" % (
        part, iss, unk, mat, c["MATCH"], c["MATCH(row)"], iss + unk + mat, exp141[part],
        "EQUAL" if (iss, unk, mat) == exp141[part] else "DIFFERENT", "" if not others else " other: %s" % others))
P("Total | %d | %d | %d (%d blocks) | %d | (194, 14, 125) = 333" % (
    tot["ISSUE"], tot["UNKNOWN"], tot["MATCH"], tot["MATCHblocks"], tot["ISSUE"] + tot["UNKNOWN"] + tot["MATCH"]))
dups = sorted(k for k, v in ids_seen.items() if v > 1)
P("duplicated record IDs: %s" % (dups or "none"))
P("FP-41 as a block or row: %s" % ("FP-41" in ids_seen))
# result against place
anom = [(b.id, b.sub, lib.result_word(b)) for b in blocks
        if (b.sub.endswith(".3") and lib.result_word(b) not in ("ISSUE", "UNKNOWN"))
        or (b.sub.endswith(".4") and lib.result_word(b) != "MATCH")
        or not (b.sub.endswith(".3") or b.sub.endswith(".4"))]
P("blocks whose result does not fit their place (n.3 ISSUE/UNKNOWN; n.4 MATCH): %s" % (anom or "none"))
P("MATCH blocks (block form in n.4): %s" % ", ".join("%s (L%d)" % (b.id, b.line) for b in blocks
                                                    if lib.result_word(b) == "MATCH"))
# 14.1 ID lists
s141 = [ln for ln in range(len(als)) if als[ln].startswith("### 14.1 ")][0] + 1
listed = {}
for i in range(s141, s141 + 40):
    m = re.match(r"^- (AU\d): (.*)$", als[i - 1])
    if m:
        listed[m.group(1)] = [x.strip() for x in m.group(2).split(",")]
for part in lib.PART_ORDER:
    mine = sorted([k for k in recs if lib.PREFIX_PART[k[:2]] == part])
    P("14.1 ID list %s: %d IDs; equal to the blocks and rows found: %s" % (
        part, len(listed.get(part, [])), "YES" if sorted(listed.get(part, [])) == mine else
        "NO (only 14.1: %s; only found: %s)" % (sorted(set(listed.get(part, [])) - set(mine)),
                                                sorted(set(mine) - set(listed.get(part, []))))))

# ---------------------------------------------------------------- B. register rows against the 208
P("")
P("== B. AFR A11 rows against the ISSUE and UNKNOWN blocks ==")
rls = lib.lines(lib.AFR)
rows, fstart, fend = lib.afr_a11_rows(rls)
P("AFR A11 findings table: heading L%d, counts heading L%d, rows %d" % (fstart, fend, len(rows)))
ncells = Counter(len(c) for _, c in rows)
P("cells per row: %s" % dict(ncells))
iu = {b.id: b for b in blocks if lib.result_word(b) in ("ISSUE", "UNKNOWN")}
row_ids = [c[0] for _, c in rows]
rc = Counter(row_ids)
P("ISSUE+UNKNOWN blocks: %d; register rows: %d; distinct row IDs: %d; row IDs repeated: %s" % (
    len(iu), len(rows), len(rc), sorted(k for k, v in rc.items() if v > 1) or "none"))
P("in the AUDIT (ISSUE/UNKNOWN) but not the register: %s" % (sorted(set(iu) - set(rc)) or "none"))
P("in the register but not an ISSUE/UNKNOWN block: %s" % (sorted(set(rc) - set(iu)) or "none"))
P("MATCH records in the register: %s" % (sorted(k for k in rc if recs.get(k, ("", "", ""))[2] == "MATCH") or "none"))
P("register order equals AUDIT order: %s" % (row_ids == [b.id for b in blocks if b.id in iu]))

# ---------------------------------------------------------------- C. row by row
P("")
P("== C. Row by row: finding vs title; classification vs result field; AUDIT line references; AUDIT record cell; "
  "status ==")
COLS = {2: "Area and flow", 4: "Issue category", 6: "Intended behaviour and source", 7: "Actual code path",
        8: "Actual behaviour and effective value", 9: "Evidence and reasoning", 10: "Result and classification",
        11: "Severity or impact"}
LINEREF = re.compile(r"AUDIT lines? (\d+)")
n_find_eq = n_class_word = n_class_prefix = n_refs = n_refs_ok = n_find_draft = 0
find_draft = []
noev = []
status_c = Counter()
status_by_res = Counter()
diffs = []
prefix_diffs = []
for ln, c in rows:
    rid = c[0]
    b = iu.get(rid)
    if b is None:
        diffs.append("%s L%d: no ISSUE/UNKNOWN block" % (rid, ln))
        continue
    res = lib.result_word(b)
    # finding vs title
    if lib.norm(c[3]) == lib.norm(b.title):
        n_find_eq += 1
    else:
        t2 = lib.norm(lib.strip_draft(b.title))
        c2 = lib.norm(re.sub(r"\s*\(…\)\s*$", "", c[3]))
        if c2 == t2:
            n_find_draft += 1
            find_draft.append("%s AFR L%d / AUDIT L%d: the cell is the title with its 'Draft wording: «...»' left out "
                              "and marked '(…)'" % (rid, ln, b.line))
        else:
            diffs.append("%s AFR L%d finding cell differs from the title (AUDIT L%d), even with the AUDIT's draft "
                         "wording left out:\n    AFR  (without '(…)'): %s\n    AUDIT (without draft): %s\n"
                         "    AUDIT title as committed: %s" % (rid, ln, b.line, c2, t2, b.title))
    # classification
    fl, ftxt = b.field("Result and classification")
    cell = c[10]
    cw = re.match(r"^\W*([A-Z]+)", cell)
    if cw and cw.group(1) == res:
        n_class_word += 1
    else:
        diffs.append("%s AFR L%d classification first word %s against the field's %s" % (
            rid, ln, cw.group(1) if cw else None, res))
    # line references, every field cell
    for ci, fname in COLS.items():
        cellt = c[ci]
        refs = [int(x) for x in LINEREF.findall(cellt)]
        if fname == "Evidence and reasoning" and b.field(fname)[0] is None:
            fname2 = [n for n in b.field_names() if n.startswith("Evidence")]
            fname = fname2[0] if fname2 else fname
        fln, ftext = b.field(fname)
        for r in refs:
            n_refs += 1
            if r == fln:
                n_refs_ok += 1
            elif fln is None:
                noev.append("%s AFR L%d col '%s': the block has no such field (its fields: %s); the cell: \"%s\"; "
                            "AUDIT line %d holds: \"%s\"" % (rid, ln, fname, ", ".join(b.field_names()), cellt[:200],
                                                           r, als[r - 1][:120]))
            else:
                diffs.append("%s AFR L%d col '%s': AUDIT line %d, field '%s' starts at L%s" % (
                    rid, ln, fname, r, fname, fln))
        # opening text (the cell minus "(…)" and the line reference) against the field text
        if ftext is not None:
            ct = re.sub(r"\s*\((?:AUDIT lines? [^)]*)\)\s*$", "", cellt)
            ct = re.sub(r"\s*\(…\)\s*$", "", ct)
            ct = lib.norm(ct)
            ft = lib.norm(lib.strip_draft(ftext))
            if fname == "Result and classification":
                if ft.startswith(ct):
                    n_class_prefix += 1
                else:
                    diffs.append("%s AFR L%d classification cell is not the opening of the field (L%s):\n"
                                 "    AFR  : %s\n    AUDIT: %s" % (rid, ln, fln, ct[:300], ft[:300]))
            elif not ft.startswith(ct) and not (ci == 9 and "no separate evidence" in ct):
                prefix_diffs.append("%s AFR L%d col '%s' (field L%s): cell opening not found at the start of the "
                                    "field:\n    AFR  : %s\n    AUDIT: %s" % (rid, ln, fname, fln, ct[:240],
                                                                             ft[:240]))
        elif cellt and ci not in (2, 4):
            if not (ci == 9 and re.search(r"no separate evidence", cellt)):
                prefix_diffs.append("%s AFR L%d col '%s': the block has no such field (fields: %s); cell: %s" % (
                    rid, ln, fname, ", ".join(b.field_names()), cellt[:160]))
    # AUDIT record cell
    m = re.match(r"^(\d+\.\d+), (\S+)$", c[5])
    if not m or m.group(1) != b.sub or m.group(2) != rid:
        diffs.append("%s AFR L%d 'AUDIT record' cell '%s' against block place %s" % (rid, ln, c[5], b.sub))
    status_c[c[14]] += 1
    status_by_res[(res, c[14])] += 1
P("finding cell equal to the record title (whitespace normalised): %d of %d" % (n_find_eq, len(rows)))
P("finding cell equal to the title once the title's 'Draft wording: «...»' is left out (the AFR's build rule, AFR "
  "L1907) and the cell's '(…)' is set aside: %d" % n_find_draft)
for x in find_draft:
    P("  " + x)
P("finding cell different from the title otherwise: %d (listed in C.1)" % (len(rows) - n_find_eq - n_find_draft))
P("classification cell's first word equal to the result field's first word: %d of %d" % (n_class_word, len(rows)))
P("classification cell (without '(…)' and the line reference) = opening of the result field: %d of %d" % (
    n_class_prefix, len(rows)))
P("'AUDIT line N' references in the eight field cells: %d; equal to the start line of that field at 35a0516: %d" % (
    n_refs, n_refs_ok))
P("references in a cell whose field the block does not have (the three records without a separate evidence field, "
  "AFR L1907): %d" % len(noev))
for x in noev:
    P("  " + x)
P("references different from the start line of an existing field: %d (listed in C.1)" % (
    n_refs - n_refs_ok - len(noev)))
P("status cells: %s" % dict(status_c))
P("status by result: %s" % {"%s/%s" % k: v for k, v in sorted(status_by_res.items())})
P("")
P("-- C.1 differences on the specified elements (finding, classification, line references, AUDIT record cell) --")
for d in diffs:
    P(d)
if not diffs:
    P("none")
P("")
P("-- C.2 beyond the specification: other field cells whose opening is not the start of the field (informational) --")
for d in prefix_diffs:
    P(d)
if not prefix_diffs:
    P("none")

# ---------------------------------------------------------------- D. header and counts
P("")
P("== D. AFR A11 header lines and counts table against the counts made here ==")
s_a11 = [i for i, l in enumerate(rls, 1) if l.startswith("## A11 — ")][0]
for i in range(s_a11, fstart):
    l = rls[i - 1]
    if l.startswith("**Entries:**"):
        P("AFR L%d: %s" % (i, l[:700]))
        m = re.search(r"ISSUE (\d+), (\d+), (\d+), (\d+), (\d+), (\d+) and (\d+); UNKNOWN / NOT ESTABLISHED (\d+), "
                      r"(\d+), (\d+), (\d+), (\d+), (\d+) and (\d+)", l)
        if m:
            vals = [int(x) for x in m.groups()]
            mine = [by[p]["ISSUE"] for p in lib.PART_ORDER] + [by[p]["UNKNOWN"] for p in lib.PART_ORDER]
            P("  per-part ISSUE/UNKNOWN stated %s; counted %s; equal: %s" % (vals, mine, vals == mine))
        m = re.search(r"14 UNKNOWN / NOT ESTABLISHED items \(([^)]*)\)", l)
        if m:
            st = sorted(x.strip() for x in re.split(r",| and ", m.group(1)) if x.strip())
            mine = sorted(k for k, b in iu.items() if lib.result_word(b) == "UNKNOWN")
            P("  UNKNOWN IDs stated %s; counted %s; equal: %s" % (st, mine, st == mine))
for i in range(fend, min(fend + 8, len(rls) + 1)):
    P("AFR L%d: %s" % (i, rls[i - 1][:400]))
lib.write_raw("V01_records.txt", out)
print("\n".join(out[:60]))
