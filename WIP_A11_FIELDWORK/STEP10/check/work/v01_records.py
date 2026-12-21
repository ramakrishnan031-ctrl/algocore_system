#!/usr/bin/env python3
"""V01 (check R1): the 333 AUDIT records, independently from the AUDIT at 10a51ac6, against the record's Part B rows
and lists. Raw output: check/raw/V01_records.txt. Deterministic; no timestamps.

AUDIT side (own parse; AUDIT section 14's stated convention, AUDIT line 12735): each '##### <ID> - ' block in the
part sections n.3 and n.4, its result = the first word of its 'Result and classification' field; each row of an n.4
table whose first cell is a record ID of the part = MATCH. Kept draft wordings and correction markers left out.
Record side: the tables named L02_TOTALS, L02_MATCH, L03_KD_PRINTED, L03_KD_DERIVED, L09_ISSUES_AU1..AU7 and
L08_UNKNOWN_RECORDS, located by their 'Source:' lines; every row and every ID compared field by field.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(s)


FIELD_RX = re.compile(r"^- (?:\*\*)?(Area and flow|Issue category|Intended behaviour and source|Actual code path|"
                      r"Actual behaviour and effective value|Evidence and reasoning|Evidence|Result and classification|"
                      r"Severity or impact|Owner|Cross-reference|Depends on|Rama)(?:\*\*)?:(?:\*\*)?")


def field_text(block_lines, name):
    """text of the bullet field '- **<name>:**' or '- <name>:' (its continuation lines joined), or None"""
    txt = None
    for i, ln in enumerate(block_lines):
        m = FIELD_RX.match(ln)
        if m and m.group(1) == name:
            parts = [ln[m.end():].strip()]
            for ln2 in block_lines[i + 1:]:
                if FIELD_RX.match(ln2) or ln2.startswith("#") or ln2.startswith("|"):
                    break
                parts.append(ln2.strip())
            txt = " ".join(p for p in parts if p)
            break
    return txt


def kd_class(res):
    """AUDIT 14.2's stated rule (AUDIT line 12764), applied to the result field (markers and draft wordings out)"""
    if res is None:
        return "no result field"
    t = res
    if not re.search(r"KNOWN DEFECT|\bnot considered\b|\(a\) (holds|fails)", t, re.I):
        return "not stated"
    # "not considered" where the field says so ((a) failing for want of a mechanism)
    if re.search(r"\bnot considered\b", t, re.I):
        return "not considered"
    # contested: the KNOWN DEFECT itself called contested, or (d) contested while no other condition fails or is
    # not established
    kd_contested = re.search(r"KNOWN DEFECT(?: \(provisional\))?(?: reading)? (?:is |stays |remains )?contested", t)
    d_contested = re.search(r"\(d\)[^;]{0,40}\bcontested\b", t)
    others_fail = re.search(r"\((?:a|b|c)\)[^;]{0,40}?\b(?:fails|not established)\b", t)
    if kd_contested or (d_contested and not others_fail):
        return "contested"
    # given: the field gives KNOWN DEFECT (provisional) for the record itself
    if re.search(r"KNOWN DEFECT \(provisional\)", t) and not re.search(
            r"not given|stays A\d\d's|A\d\d [A-Z]{2}-\d\d's KNOWN DEFECT", t):
        return "given"
    return "considered, not given"


NEG_RX = re.compile(r"(not\s+minor|\"minor\"\s+not\s+used|\"minor\"\s+not\s+given|not\s+latent|not\s+\"latent\"|"
                    r"no\s+\"?latent\"?\s+word|\"latent\"\s+is\s+not|no\s+severity\s+word|\"minor\"\s+is\s+not|"
                    r"nor\s+minor|not\s+\"minor\"|latent\s+kinds)", re.I)


def severity_words(sev):
    """'latent' / 'minor' uses for the record or a part, negated uses left out (INTERPRETATION of 14.2's rule)"""
    if not sev:
        return set(), []
    t = NEG_RX.sub(" ", sev)
    found = set()
    for w in ("latent", "minor"):
        if re.search(r"\b%s\b" % w, t, re.I):
            found.add(w)
    return found, []


def parse_audit():
    L = lib.lines("AUDIT")
    recs = {}  # id -> dict
    order = []
    dup = []
    for part, sec, pfx in lib.PARTS:
        for sub in ("3", "4"):
            st, en = lib.find_section(L, "%d.%s" % (sec, sub))
            i = st  # 1-based line of the heading
            while i <= en:
                ln = L[i - 1]
                m = re.match(r"^##### (%s-\d\d) \u2014 (.*)$" % pfx, ln)
                if m:
                    rid = m.group(1)
                    j = i + 1
                    while j <= en and not L[j - 1].startswith("##### ") and not L[j - 1].startswith("### "):
                        j += 1
                    block = L[i:j - 1]
                    res = field_text(block, "Result and classification")
                    res_c = lib.strip_markers(res) if res is not None else None
                    first = re.match(r"(ISSUE|UNKNOWN|MATCH)", res_c or "")
                    sev = field_text(block, "Severity or impact")
                    sev_c = lib.strip_markers(sev) if sev is not None else None
                    head = lib.strip_markers(m.group(2))
                    title, group = lib.last_group(head)
                    rec = {"id": rid, "part": part, "sub": "%d.%s" % (sec, sub), "kind": "block", "line": i,
                           "result": first.group(1) if first else "?", "res_text": res_c, "sev": sev_c,
                           "title": title, "group": group, "raw_head": m.group(2),
                           "markers": head != m.group(2).strip()}
                    if rid in recs:
                        dup.append((rid, recs[rid]["line"], i))
                    else:
                        recs[rid] = rec
                        order.append(rid)
                    i = j
                    continue
                if sub == "4" and ln.startswith("|"):
                    cells = lib.split_row(ln)
                    if cells and re.fullmatch(r"%s-\d\d" % pfx, cells[0]):
                        rid = cells[0]
                        rec = {"id": rid, "part": part, "sub": "%d.4" % sec, "kind": "row", "line": i,
                               "result": "MATCH", "res_text": cells[-1], "sev": None, "title": "", "group": "",
                               "raw_head": "", "markers": False}
                        if rid in recs:
                            dup.append((rid, recs[rid]["line"], i))
                        else:
                            recs[rid] = rec
                            order.append(rid)
                i += 1
    return L, recs, order, dup


def audit_14_1(L):
    st, en = lib.find_section(L, "14.1")
    tab = {}
    lists = {}
    for i in range(st, en + 1):
        ln = L[i - 1]
        if ln.startswith("| AU") or ln.startswith("| Total"):
            c = lib.split_row(ln)
            tab[c[0]] = (c[1], c[2], c[3], c[4], i)
        m = re.match(r"^- (AU\d): (.*)$", ln)
        if m:
            lists[m.group(1)] = ([x.strip() for x in m.group(2).split(",")], i)
    return tab, lists


def audit_14_2(L):
    st, en = lib.find_section(L, "14.2")
    rows = {}
    for i in range(st, en + 1):
        ln = L[i - 1]
        if ln.startswith("| AU") or ln.startswith("| Total") or ln.startswith("| Part"):
            rows[lib.split_row(ln)[0]] = (lib.split_row(ln), i, ln)
    return rows


def main():
    L, recs, order, dup = parse_audit()
    out("V01 RECORDS (check R1) - step10-checker")
    out("AUDIT: git show %s:%s (SHA-256 checked against inputs/COMMITTED_PINS.tsv)" % (lib.COMMIT,
                                                                                       lib.name_map()["AUDIT"]))
    out("Record: %s (SHA-256 %s)" % (os.path.relpath(lib.RECORD, lib.ROOT), lib.RECORD_SHA))
    out("")
    out("A. AUDIT SIDE (own parse)")
    by_part = {}
    for rid in order:
        r = recs[rid]
        by_part.setdefault(r["part"], []).append(r)
    tot = {"ISSUE": 0, "UNKNOWN": 0, "MATCH": 0}
    for part, sec, pfx in lib.PARTS:
        rs = by_part.get(part, [])
        c = {"ISSUE": 0, "UNKNOWN": 0, "MATCH": 0}
        for r in rs:
            c[r["result"]] = c.get(r["result"], 0) + 1
        for k in tot:
            tot[k] += c[k]
        out("%s: ISSUE %d, UNKNOWN %d, MATCH %d, records %d (blocks in %d.3: %d; blocks in %d.4: %d; rows in %d.4: %d)"
            % (part, c["ISSUE"], c["UNKNOWN"], c["MATCH"], len(rs), sec,
               sum(1 for r in rs if r["kind"] == "block" and r["sub"].endswith(".3")), sec,
               sum(1 for r in rs if r["kind"] == "block" and r["sub"].endswith(".4")), sec,
               sum(1 for r in rs if r["kind"] == "row")))
    out("Total: ISSUE %d, UNKNOWN %d, MATCH %d, records %d" % (tot["ISSUE"], tot["UNKNOWN"], tot["MATCH"],
                                                              sum(tot.values())))
    out("duplicated IDs in the AUDIT parse: %s" % (dup if dup else "none"))
    bad = [(r["id"], r["sub"], r["result"]) for r in recs.values()
           if (r["sub"].endswith(".3") and r["result"] == "MATCH") or (r["sub"].endswith(".4") and r["result"] != "MATCH")]
    out("anomalies (result against place): %s" % (bad if bad else "none"))
    out("")
    out("A1. every record (ID, part, place, kind, AUDIT line, result first word)")
    for rid in order:
        r = recs[rid]
        out("%s\t%s\t%s\t%s\tline %d\t%s" % (rid, r["part"], r["sub"], r["kind"], r["line"], r["result"]))
    out("")

    out("B. AGAINST AUDIT 14.1 (table and ID lists)")
    t141, l141 = audit_14_1(L)
    okall = True
    for part, sec, pfx in lib.PARTS:
        rs = by_part.get(part, [])
        c = {"ISSUE": 0, "UNKNOWN": 0, "MATCH": 0}
        for r in rs:
            c[r["result"]] = c.get(r["result"], 0) + 1
        printed = t141[part]
        mine = (str(c["ISSUE"]), str(c["UNKNOWN"]), str(c["MATCH"]), str(len(rs)))
        ok = mine == printed[:4]
        ids_printed = l141[part][0]
        ids_mine = sorted([r["id"] for r in rs])
        ok2 = sorted(ids_printed) == ids_mine
        okall = okall and ok and ok2
        out("%s\tprinted %s (AUDIT line %d)\tmine %s\t%s\tID list (AUDIT line %d) %s" % (
            part, "/".join(printed[:4]), printed[4], "/".join(mine), "EQUAL" if ok else "DIFFERENT", l141[part][1],
            "EQUAL" if ok2 else "DIFFERENT"))
    pt = t141["Total"]
    mt = (str(tot["ISSUE"]), str(tot["UNKNOWN"]), str(tot["MATCH"]), str(sum(tot.values())))
    out("Total\tprinted %s (AUDIT line %d)\tmine %s\t%s" % ("/".join(pt[:4]), pt[4], "/".join(mt),
                                                           "EQUAL" if mt == pt[:4] else "DIFFERENT"))
    out("RESULT B: %s" % ("ALL EQUAL" if okall and mt == pt[:4] else "DIFFERENCES"))
    fp41 = [i for i, ln in enumerate(L, 1) if "FP-41" in ln]
    out("FP-41 in the AUDIT: %d lines (%s); as a '##### ' heading: %s; as an n.4 row: %s" % (
        len(fp41), ", ".join(str(x) for x in fp41[:40]), "yes" if any(L[i - 1].startswith("##### FP-41") for i in fp41)
        else "no", "yes" if any(L[i - 1].startswith("| FP-41 ") for i in fp41) else "no"))
    out("")

    out("C. KNOWN DEFECT CLASS PER BLOCK (14.2's stated rule applied by this script; INTERPRETATION)")
    kd = {}
    for rid in order:
        r = recs[rid]
        if r["kind"] != "block":
            continue
        kd[rid] = kd_class(r["res_text"])
    p142 = audit_14_2(L)
    classes = ["given", "contested", "considered, not given", "not considered", "not stated"]
    for part, sec, pfx in lib.PARTS:
        ids = [rid for rid in order if recs[rid]["part"] == part and rid in kd]
        cnt = {k: [x for x in ids if kd[x] == k] for k in classes}
        other = [x for x in ids if kd[x] not in classes]
        row = p142[part][0]
        out("%s\tmine: given %d; contested %d (%s); considered, not given %d; not considered %d; not stated %d (%s);"
            " other %d %s" % (part, len(cnt["given"]), len(cnt["contested"]), ", ".join(cnt["contested"]),
                             len(cnt["considered, not given"]), len(cnt["not considered"]), len(cnt["not stated"]),
                             ", ".join(cnt["not stated"]), len(other), other))
        out("%s\tprinted (AUDIT line %d): given %s; contested %s; considered, not given %s; not considered %s; "
            "not stated %s" % (part, p142[part][1], row[1], row[2], row[3], row[4], row[5]))
    out("")
    out("C1. per block: ID, class (mine), the result field's KNOWN DEFECT words (first 200 characters from the first"
        " 'KNOWN DEFECT')")
    for rid in order:
        if rid not in kd:
            continue
        t = recs[rid]["res_text"] or ""
        k = t.find("KNOWN DEFECT")
        out("%s\t%s\t%s" % (rid, kd[rid], t[k:k + 200] if k >= 0 else "-"))
    out("")

    out("D. SEVERITY WORDS (the 'Severity or impact' field; negated uses out; INTERPRETATION) AGAINST 14.2's LISTS")
    sev_mine = {}
    for rid in order:
        r = recs[rid]
        if r["kind"] != "block":
            continue
        sev_mine[rid] = severity_words(r["sev"])[0]
    for part, sec, pfx in lib.PARTS:
        row = p142[part][0]
        lat_p = [x.strip() for x in row[6].split(":", 1)[1].split(",")] if ":" in row[6] else []
        lat_p = [x for x in lat_p if x and x != "-"]
        min_p = [x.strip() for x in row[7].split(":", 1)[1].split(",")] if ":" in row[7] else []
        min_p = [x for x in min_p if x and x != "-"]
        ids = [rid for rid in order if recs[rid]["part"] == part and rid in sev_mine]
        lat_m = [x for x in ids if "latent" in sev_mine[x]]
        min_m = [x for x in ids if "minor" in sev_mine[x]]
        out("%s\tlatent printed %d, derived %d; printed only: %s; derived only: %s" % (
            part, len(lat_p), len(lat_m), sorted(set(lat_p) - set(lat_m)) or "-", sorted(set(lat_m) - set(lat_p)) or "-"))
        out("%s\tminor printed %d, derived %d; printed only: %s; derived only: %s" % (
            part, len(min_p), len(min_m), sorted(set(min_p) - set(min_m)) or "-", sorted(set(min_m) - set(min_p)) or "-"))
    out("D1. 'Severity or impact' field of the records where printed and derived differ (first 300 characters)")
    for part, sec, pfx in lib.PARTS:
        row = p142[part][0]
        lat_p = set(x.strip() for x in row[6].split(":", 1)[1].split(",")) if ":" in row[6] else set()
        min_p = set(x.strip() for x in row[7].split(":", 1)[1].split(",")) if ":" in row[7] else set()
        for rid in order:
            if recs[rid]["part"] != part or rid not in sev_mine:
                continue
            a = ("latent" in sev_mine[rid]) != (rid in lat_p)
            b = ("minor" in sev_mine[rid]) != (rid in min_p)
            if a or b:
                out("%s\tline %d\t%s" % (rid, recs[rid]["line"], (recs[rid]["sev"] or "")[:300]))
    out("")

    # ---------------- record side ----------------
    R = lib.record_lines()
    tabs = {lib.table_name(t): t for t in lib.tables(R) if lib.table_name(t)}
    out("E. RECORD SIDE: tables found by their 'Source:' lines: %d" % len(tabs))
    occ = {}  # id -> list of (table, line)

    def note(rid, where):
        occ.setdefault(rid, []).append(where)

    # L02_TOTALS
    t = tabs["L02_TOTALS"]
    out("L02_TOTALS (record lines %d-%d):" % (t["start"], t["end"]))
    okt = True
    for ln, c in t["rows"]:
        key = c[0].split(" ")[0]
        if key == "Total":
            mine = (str(tot["ISSUE"]), str(tot["UNKNOWN"]), str(tot["MATCH"]), str(sum(tot.values())))
        else:
            rs = by_part[key]
            mine = (str(sum(1 for r in rs if r["result"] == "ISSUE")), str(sum(1 for r in rs if r["result"] == "UNKNOWN")),
                    str(sum(1 for r in rs if r["result"] == "MATCH")), str(len(rs)))
        ok = tuple(c[1:5]) == mine
        okt = okt and ok
        out("  line %d\t%s\trecord %s\tmine %s\t%s" % (ln, c[0], "/".join(c[1:5]), "/".join(mine),
                                                     "EQUAL" if ok else "DIFFERENT"))
    out("  RESULT L02_TOTALS: %s" % ("ALL EQUAL" if okt else "DIFFERENCES"))

    # L02_MATCH
    t = tabs["L02_MATCH"]
    out("L02_MATCH (record lines %d-%d):" % (t["start"], t["end"]))
    okm = True
    for ln, c in t["rows"]:
        part = c[0].split(" ")[0]
        rows_ids = [x.strip() for x in c[2].split(",") if x.strip() and x.strip() != "-"]
        blk = [x.strip() for x in c[3].split(",") if x.strip() and x.strip() != "-"]
        blk_ids = []
        for b in blk:
            m = re.match(r"(\w\w-\d\d) \(AUDIT line (\d+)\)", b)
            blk_ids.append((m.group(1), int(m.group(2))) if m else (b, None))
        for rid in rows_ids:
            note(rid, "L02_MATCH row %d (n.4 table row)" % ln)
        for rid, _ in blk_ids:
            note(rid, "L02_MATCH row %d (n.4 block)" % ln)
        m_rows = [r["id"] for r in by_part[part] if r["result"] == "MATCH" and r["kind"] == "row"]
        m_blks = [(r["id"], r["line"]) for r in by_part[part] if r["result"] == "MATCH" and r["kind"] == "block"]
        ok = (rows_ids == m_rows and blk_ids == m_blks and c[1] == str(len(m_rows) + len(m_blks)))
        okm = okm and ok
        out("  line %d\t%s\tcount record %s mine %d\trows equal: %s\tblocks (with AUDIT line) equal: %s\t%s" % (
            ln, part, c[1], len(m_rows) + len(m_blks), rows_ids == m_rows, blk_ids == m_blks,
            "EQUAL" if ok else "DIFFERENT"))
        if not ok:
            out("    record rows %s blocks %s" % (rows_ids, blk_ids))
            out("    mine   rows %s blocks %s" % (m_rows, m_blks))
    out("  RESULT L02_MATCH: %s" % ("ALL EQUAL" if okm else "DIFFERENCES"))

    # L09 ISSUE rows
    out("L09_ISSUES_AU1..AU7: field by field (result cell = heading's last group; finding = heading title, markers out)")
    oki = True
    n_rows = 0
    for part, sec, pfx in lib.PARTS:
        t = tabs["L09_ISSUES_%s" % part]
        ids_rec = []
        for ln, c in t["rows"]:
            n_rows += 1
            rid = c[0]
            ids_rec.append(rid)
            note(rid, "L09_ISSUES_%s line %d" % (part, ln))
            r = recs.get(rid)
            if r is None:
                oki = False
                out("  line %d\t%s\tNOT AN AUDIT RECORD" % (ln, rid))
                continue
            f1 = r["result"] == "ISSUE"
            f2 = c[1] == r["group"]
            f3 = c[2] == r["title"]
            f4 = r["part"] == part
            if not (f1 and f2 and f3 and f4):
                oki = False
                out("  line %d\t%s\tresult ISSUE:%s part:%s group:%s title:%s" % (ln, rid, f1, f4, f2, f3))
                if not f2:
                    out("    record group: %s" % c[1])
                    out("    AUDIT  group: %s (AUDIT line %d)" % (r["group"], r["line"]))
                if not f3:
                    out("    record title: %s" % c[2])
                    out("    AUDIT  title: %s (AUDIT line %d)" % (r["title"], r["line"]))
        mine = [r["id"] for r in by_part[part] if r["result"] == "ISSUE"]
        same = ids_rec == mine
        oki = oki and same
        out("  %s: rows %d, AUDIT ISSUE records %d, same IDs in the same order: %s%s" % (
            part, len(ids_rec), len(mine), same, "" if same else "; record only %s; AUDIT only %s" % (
                sorted(set(ids_rec) - set(mine)), sorted(set(mine) - set(ids_rec)))))
    out("  rows in all: %d; RESULT L09: %s" % (n_rows, "ALL FIELDS EQUAL" if oki else "DIFFERENCES"))
    marked = [rid for rid in order if recs[rid]["markers"] and recs[rid]["result"] == "ISSUE"]
    out("  ISSUE headings with markers or kept draft wordings left out (mine): %d: %s" % (len(marked), ", ".join(marked)))

    # L08_UNKNOWN_RECORDS
    t = tabs["L08_UNKNOWN_RECORDS"]
    out("L08_UNKNOWN_RECORDS (record lines %d-%d):" % (t["start"], t["end"]))
    oku = True
    ids_rec = []
    for ln, c in t["rows"]:
        rid = c[0]
        ids_rec.append(rid)
        note(rid, "L08_UNKNOWN_RECORDS line %d" % ln)
        r = recs.get(rid)
        if r is None:
            oku = False
            out("  line %d\t%s\tNOT AN AUDIT RECORD" % (ln, rid))
            continue
        f = (r["result"] == "UNKNOWN", c[1] == r["part"], c[2] == r["group"], c[3] == r["title"], c[6] == str(r["line"]))
        if not all(f):
            oku = False
            out("  line %d\t%s\tresult/part/group/subject/line equal: %s" % (ln, rid, f))
            out("    record: %s" % " | ".join(c))
            out("    AUDIT : %s | %s | %s | %s | %d" % (r["result"], r["part"], r["group"], r["title"], r["line"]))
    mine = [rid for rid in order if recs[rid]["result"] == "UNKNOWN"]
    out("  rows %d; AUDIT UNKNOWN records %d; same IDs, same order: %s" % (len(ids_rec), len(mine), ids_rec == mine))
    oku = oku and ids_rec == mine
    out("  RESULT L08_UNKNOWN_RECORDS: %s" % ("ALL FIELDS EQUAL" if oku else "DIFFERENCES"))

    # uniqueness and completeness over Part B rows and lists
    out("")
    out("F. UNIQUENESS AND COMPLETENESS OVER THE PART B ROWS AND LISTS (L02_MATCH lists, L09 rows, L08_UNKNOWN rows)")
    twice = {k: v for k, v in occ.items() if len(v) > 1}
    missing = [rid for rid in order if rid not in occ]
    added = sorted(k for k in occ if k not in recs)
    out("IDs placed: %d; AUDIT records: %d; IDs placed more than once: %d %s; AUDIT records not placed: %d %s; "
        "IDs placed that are not AUDIT records: %d %s" % (len(occ), len(order), len(twice), twice or "",
                                                           len(missing), missing or "", len(added), added or ""))
    wrong = [(rid, occ[rid][0], recs[rid]["result"]) for rid in occ if rid in recs and (
        ("L09" in occ[rid][0] and recs[rid]["result"] != "ISSUE") or ("L08" in occ[rid][0] and recs[rid]["result"] != "UNKNOWN")
        or ("L02_MATCH" in occ[rid][0] and recs[rid]["result"] != "MATCH"))]
    out("IDs placed under a result other than the AUDIT's: %d %s" % (len(wrong), wrong or ""))
    out("")

    # L03 tables
    out("G. L03_KD_PRINTED AGAINST AUDIT 14.2 (cell by cell)")
    t = tabs["L03_KD_PRINTED"]
    okp = True
    rec_rows = [(t["start"], t["header"])] + [(ln, c) for ln, c in t["rows"]]
    for ln, c in rec_rows:
        key = c[0]
        a = p142.get(key)
        ok = a is not None and a[0] == c
        okp = okp and ok
        out("  record line %d\t%s\tAUDIT line %s\t%s" % (ln, key, a[1] if a else "-", "EQUAL" if ok else "DIFFERENT"))
    out("  RESULT L03_KD_PRINTED: %s" % ("ALL EQUAL" if okp else "DIFFERENCES"))
    out("")
    out("H. L03_KD_DERIVED AGAINST THIS SCRIPT'S PLACEMENT (both INTERPRETATION of 14.2's stated rule)")
    t = tabs["L03_KD_DERIVED"]
    okd = True
    names = {"given": "given", "contested": "contested", "considered, not given": "considered, not given",
             "not considered": "not considered", "not stated": "not stated"}
    for ln, c in t["rows"]:
        cls = c[0]
        if cls == "Total":
            out("  line %d\tTotal\trecord %s/%s/%s\tmine %d/%d/%d" % (
                ln, c[1], c[2], c[3], len(kd), sum(1 for x in kd if recs[x]["result"] != "MATCH"),
                sum(1 for x in kd if recs[x]["result"] == "MATCH")))
            continue
        rec_ids = [x.strip() for x in c[4].split(",") if x.strip() and x.strip() != "-"]
        mine_ids = [x for x in order if x in kd and kd[x] == names.get(cls, cls)]
        ok = sorted(rec_ids) == sorted(mine_ids) and c[1] == str(len(mine_ids))
        okd = okd and ok
        out("  line %d\t%s\trecord %s IDs (%s/%s)\tmine %d\t%s" % (ln, cls, c[1], c[2], c[3], len(mine_ids),
                                                                 "EQUAL SETS" if ok else "DIFFERENT"))
        if not ok:
            out("    record only: %s" % sorted(set(rec_ids) - set(mine_ids)))
            out("    mine only:   %s" % sorted(set(mine_ids) - set(rec_ids)))
    out("  RESULT L03_KD_DERIVED: %s" % ("ALL EQUAL" if okd else "DIFFERENCES"))
    out("")

    out("I. FP-41 AND CLASSIFICATION TEXT IN THE RECORD")
    f41 = [(i, ln) for i, ln in enumerate(R, 1) if "FP-41" in ln]
    for i, ln in f41:
        k = ln.find("FP-41")
        out("  record line %d: ...%s..." % (i, ln[max(0, k - 80):k + 120]))
    labs = ("FACT", "HISTORICAL", "INTERPRETATION")
    in_rows = 0
    for part, sec, pfx in lib.PARTS:
        for ln, c in tabs["L09_ISSUES_%s" % part]["rows"]:
            if any(re.search(r"\b%s\b" % x, " | ".join(c[1:2])) for x in labs):
                in_rows += 1
    out("  L09 rows whose result cell carries a classification label (FACT, HISTORICAL or INTERPRETATION): %d of %d"
        % (in_rows, n_rows))
    cl = {}
    for rid in order:
        r = recs[rid]
        if r["kind"] != "block":
            continue
        labs_found = [x for x in ("FACT", "HISTORICAL", "INTERPRETATION", "UNKNOWN / NOT ESTABLISHED", "OPEN QUESTION",
                                  "KNOWN DEFECT") if x in (r["res_text"] or "")]
        cl[rid] = labs_found
    out("  AUDIT blocks whose result field names at least one Document 04 section 6 label: %d of %d" % (
        sum(1 for v in cl.values() if v), len(cl)))
    fhi = [rid for rid in cl if any(re.search(r"\b%s\b" % x, recs[rid]["res_text"] or "") for x in labs)]
    out("  AUDIT blocks whose result field names FACT, HISTORICAL or INTERPRETATION: %d of %d (ISSUE %d, UNKNOWN %d, "
        "MATCH blocks %d)" % (len(fhi), len(cl), sum(1 for x in fhi if recs[x]["result"] == "ISSUE"),
                              sum(1 for x in fhi if recs[x]["result"] == "UNKNOWN"),
                              sum(1 for x in fhi if recs[x]["result"] == "MATCH")))
    u_rows = 0
    for ln, c in tabs["L08_UNKNOWN_RECORDS"]["rows"]:
        if any(re.search(r"\b%s\b" % x, " | ".join(c[1:])) for x in labs):
            u_rows += 1
    out("  L08_UNKNOWN_RECORDS rows naming FACT, HISTORICAL or INTERPRETATION in any cell: %d of %d" % (
        u_rows, len(tabs["L08_UNKNOWN_RECORDS"]["rows"])))
    out("")
    out("J. AGAINST THE DRAFTING HELPER'S RAW FILES (read after this script's own results)")
    with open(os.path.join(lib.DRAFT, "raw", "L02_records.txt"), encoding="utf-8") as f:
        d2 = f.read().split("\n")
    dl = {}
    for ln in d2:
        c = [x.strip() for x in ln.split(" | ")]
        if len(c) >= 6 and lib.ID_RX.fullmatch(c[0]):
            dl[c[0]] = c
    diffs = []
    for rid in order:
        r = recs[rid]
        res = "UNKNOWN / NOT ESTABLISHED" if r["result"] == "UNKNOWN" else r["result"]
        mine = [rid, r["part"], r["sub"], r["kind"], str(r["line"]), res, r["group"]]
        theirs = dl.get(rid)
        if theirs is None or theirs[:6] != mine[:6] or (len(theirs) > 6 and theirs[6] != mine[6]):
            diffs.append((rid, mine, theirs))
    out("raw/L02_records.txt section A: %d record lines; IDs only there: %s; IDs only here: %s; lines that differ "
        "(ID, part, place, kind, line, result, heading note): %d" % (
            len(dl), sorted(set(dl) - set(recs)) or "-", sorted(set(recs) - set(dl)) or "-", len(diffs)))
    for d in diffs[:20]:
        out("  %s\tmine %s\ttheirs %s" % d)
    with open(os.path.join(lib.DRAFT, "raw", "L03_kd_severity.txt"), encoding="utf-8") as f:
        d3 = f.read().split("\n")
    kdiff = 0
    nk = 0
    for ln in d3:
        m = re.match(r"^(AU\d) (given|contested|considered, not given|not considered|not stated): derived (\d+) \[(.*?)\]",
                     ln)
        if m:
            nk += 1
            ids = [x.strip() for x in m.group(4).split(",") if x.strip()]
            mine_ids = [x for x in order if x in kd and recs[x]["part"] == m.group(1) and kd[x] == m.group(2)]
            if sorted(ids) != sorted(mine_ids):
                kdiff += 1
                out("  L03 %s %s: theirs %s; mine %s" % (m.group(1), m.group(2), ids, mine_ids))
    out("raw/L03_kd_severity.txt section B: %d part-and-class lines; lines whose ID set differs from mine: %d" % (nk, kdiff))
    out("")
    out("SUMMARY: AUDIT parse = 14.1: %s; L02_TOTALS: %s; L02_MATCH: %s; L09 fields: %s; L08 fields: %s; "
        "uniqueness/completeness: %s; L03_KD_PRINTED: %s; L03_KD_DERIVED: %s" % (
            okall and mt == pt[:4], okt, okm, oki, oku, not twice and not missing and not added and not wrong, okp, okd))
    h = lib.write_raw("V01_records.txt", OUT)
    print("V01 written: %d lines, SHA-256 %s" % (len(OUT), h))
    print(OUT[-1])


if __name__ == "__main__":
    main()
