#!/usr/bin/env python3
"""A11 step 10, drafting helper: L02, the AUDIT's 333 records (record section 9; check R1).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l02_records.py
Input: the AUDIT at 10a51ac (git show; SHA-256 checked against inputs/COMMITTED_PINS.tsv).
Rule (AUDIT 14, opening paragraph, AUDIT line 12735): records are counted from the part sections: each
"##### <ID> — " block in n.3 and n.4 by the first word of its "Result and classification" field, and each row of an
n.4 table whose first cell is a record ID of the part (MATCH); kept draft wordings and markers are not read.
Output: raw/L02_records.txt: one line per record (source order), per-part counts, the comparison with AUDIT 14.1
(its table and its "Record IDs by part" lists), uniqueness and completeness, and the MATCH IDs per part.
Field mapping: ID = the heading's ID or the row's first cell; result = first word of the block's "Result and
classification" field, or of the row's last cell; heading note = the last parenthetical group of the heading after
the markers and kept draft wordings are left out (blocks only).
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402


def main():
    L = lib.lines_of("AUDIT")
    recs = lib.audit_records(L)
    out = ["L02 AUDIT records (A11_AUDIT_2026-12-16.md at %s, SHA-256 %s)" % (lib.COMMIT[:7], lib.sha_of("AUDIT")),
           "unit: records (blocks and n.4 table rows); convention: AUDIT 14 opening paragraph (line 12735)", "",
           "A. One line per record: ID | part | place | kind | AUDIT line | result (first word) | heading note"]
    for r in recs:
        note = ""
        if r["kind"] == "block":
            subj, note = lib.last_paren_group(lib.strip_markers(r["heading"]))
            note = note or "(none)"
        out.append("%s | %s | %s | %s | %d | %s | %s" % (r["id"], r["part"], r["where"], r["kind"], r["line"],
                                                     lib.record_result(r), note))
    # uniqueness
    ids = [r["id"] for r in recs]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    out += ["", "B. Uniqueness: %d records, %d distinct IDs, IDs twice: %s" % (len(ids), len(set(ids)),
                                                                          ", ".join(dup) or "none")]
    # 14.1 table and lists
    a, b = lib.subsection_bounds(L, "14.1")
    table = {}
    lists = {}
    for i in range(a, b + 1):
        l = L[i - 1]
        if l.startswith("| AU") or l.startswith("| Total"):
            c = lib.split_row(l)
            table[c[0]] = (c[1], c[2], c[3], c[4], i)
        m = re.match(r"^- (AU\d): (.*)$", l)
        if m:
            lists[m.group(1)] = ([x.strip() for x in m.group(2).split(",")], i)
    out += ["", "C. Per part: script count (ISSUE / UNKNOWN / MATCH / records) against AUDIT 14.1's table row"]
    tot = [0, 0, 0, 0]
    allok = True
    trows = []
    for au, n, pre in lib.PARTS:
        pr = [r for r in recs if r["part"] == au]
        trows.append("| %s (section %d) | %d | %d | %d | %d |" % (
            au, n, sum(1 for r in pr if lib.record_result(r) == "ISSUE"),
            sum(1 for r in pr if lib.record_result(r) == "UNKNOWN / NOT ESTABLISHED"),
            sum(1 for r in pr if lib.record_result(r) == "MATCH"), len(pr)))
        cI = sum(1 for r in pr if lib.record_result(r) == "ISSUE")
        cU = sum(1 for r in pr if lib.record_result(r) == "UNKNOWN / NOT ESTABLISHED")
        cM = sum(1 for r in pr if lib.record_result(r) == "MATCH")
        other = [r["id"] for r in pr if lib.record_result(r) not in ("ISSUE", "UNKNOWN / NOT ESTABLISHED", "MATCH")]
        t = table.get(au)
        ok = t is not None and (str(cI), str(cU), str(cM), str(len(pr))) == t[:4]
        allok = allok and ok and not other
        tot = [tot[0] + cI, tot[1] + cU, tot[2] + cM, tot[3] + len(pr)]
        out.append("%s: script %d / %d / %d / %d; 14.1 (AUDIT line %s) %s / %s / %s / %s; %s; other results: %s" % (
            au, cI, cU, cM, len(pr), t[4] if t else "-", *(t[:4] if t else ("-",) * 4), "EQUAL" if ok else "DIFF",
            ", ".join(other) or "none"))
        lst = lists.get(au)
        sids = [r["id"] for r in pr]
        if lst:
            missing = [x for x in lst[0] if x not in sids]
            added = [x for x in sids if x not in lst[0]]
            out.append("   %s IDs against 14.1's list (AUDIT line %d): %d listed, %d found; not found: %s; not listed: %s"
                       % (au, lst[1], len(lst[0]), len(sids), ", ".join(missing) or "none", ", ".join(added) or "none"))
            allok = allok and not missing and not added
    t = table.get("Total")
    out.append("Total: script %d / %d / %d / %d; 14.1 (AUDIT line %s) %s / %s / %s / %s" % (
        *tot, t[4] if t else "-", *(t[:4] if t else ("-",) * 4)))
    out.append("FP-41 among the records: %s (AUDIT 14.1: retired, not counted)" % ("YES" if "FP-41" in ids else "no"))
    out.append("Completeness and counts against 14.1: %s" % ("ALL EQUAL" if allok else "DIFFERENCE (see above)"))
    out.append("BEGIN TABLE L02_TOTALS")
    out.append("| Part | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Records |")
    out.append("|---|---|---|---|---|")
    out.extend(trows)
    out.append("| Total | %d | %d | %d | %d |" % tuple(tot))
    out.append("END TABLE L02_TOTALS")
    out += ["", "D. MATCH records per part (ID | place | kind | AUDIT line)"]
    mrows = []
    for au, n, pre in lib.PARTS:
        ms = [r for r in recs if r["part"] == au and lib.record_result(r) == "MATCH"]
        out.append("%s (%d): %s" % (au, len(ms), ", ".join(r["id"] for r in ms)))
        blocks = [r for r in ms if r["kind"] == "block"]
        if blocks:
            out.append("   of which blocks in %d.4: %s" % (n, ", ".join("%s (line %d)" % (r["id"], r["line"])
                                                                   for r in blocks)))
        mrows.append("| %s (section %d.4) | %d | %s | %s |" % (
            au, n, len(ms), ", ".join(r["id"] for r in ms if r["kind"] == "row"),
            ", ".join("%s (AUDIT line %d)" % (r["id"], r["line"]) for r in blocks) or "-"))
    out.append("BEGIN TABLE L02_MATCH")
    out.append("| Part | MATCH records | IDs, rows of the n.4 tables | IDs, blocks in n.4 whose result field begins with "
               "MATCH |")
    out.append("|---|---|---|---|")
    out.extend(mrows)
    out.append("END TABLE L02_MATCH")
    allm = [r for r in recs if lib.record_result(r) == "MATCH"]
    out.append("MATCH records: %d; of them n.4 table rows: %d; n.4 blocks: %d" % (
        len(allm), sum(1 for r in allm if r["kind"] == "row"), sum(1 for r in allm if r["kind"] == "block")))
    out += ["", "E. Result as the heading's note opens, against the result field (blocks only): differences"]
    nd = 0
    for r in recs:
        if r["kind"] != "block":
            continue
        subj, note = lib.last_paren_group(lib.strip_markers(r["heading"]))
        res = lib.record_result(r)
        key = {"ISSUE": "ISSUE", "UNKNOWN / NOT ESTABLISHED": "UNKNOWN", "MATCH": "MATCH"}.get(res, res)
        if note is None or key not in note:
            nd += 1
            out.append("%s: result field %s; heading note: %s" % (r["id"], res, note))
    out.append("records whose heading note does not contain the result word: %d" % nd)
    out += ["", "F. Record fields found in the blocks (canonical name: blocks with it); blocks missing a field"]
    blocks = [r for r in recs if r["kind"] == "block"]
    for fn in lib.FIELD_NAMES:
        have = [r["id"] for r in blocks if fn in r["fields"]]
        miss = [r["id"] for r in blocks if fn not in r["fields"]]
        out.append("%s: %d of %d blocks; missing in: %s" % (fn, len(have), len(blocks), ", ".join(miss) or "none"))
    rep = ["%s: %s" % (r["id"], k) for r in blocks for k in r["fields"] if "(repeat" in k]
    out.append("repeated field names: %s" % ("; ".join(rep) or "none"))
    variants = {}
    for r in blocks:
        for k, v in r["names"].items():
            variants.setdefault(v, 0)
            variants[v] += 1
    out.append("field names as written (count): " + "; ".join("%s (%d)" % (k, variants[k]) for k in sorted(variants)))
    lib.write_raw("L02_records.txt", out)
    print("records %d; distinct %d; totals %s; %s" % (len(ids), len(set(ids)), tot,
                                                     "ALL EQUAL" if allok else "DIFFERENCE"))


if __name__ == "__main__":
    main()
