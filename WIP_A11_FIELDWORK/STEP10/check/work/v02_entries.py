#!/usr/bin/env python3
"""V02 (check R2): the Open Issues Register's A11 entries and the Audit Findings Register's A11 entries at 10a51ac6,
independently, against the record's Part B, C and D tables. Raw output: check/raw/V02_entries.txt.

OIR: section '## A11 - ' (summary table rows '| A11-nn |' and the detail entries '### A11-nn - ' with their field
tables). AFR: section '## A11 - ' (treatment decisions: group lines '- **Group <G> - <title> (<n> findings: ...).**'
and per-record lines '- **<ID> (item k; group <G> - <title>).**'; findings table rows, 15 cells, cell 14 = treatment,
cell 15 = status). Record: tables L07_OIR_Q, L07_OIR_B22, L07_OIR_CLOSURE, L14_GROUPS, L14_UNKNOWN, the treatment
and OIR columns of L09_ISSUES_AU1..AU7 and L08_UNKNOWN_RECORDS.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(s)


def section(lns, title_start):
    st = None
    for i, ln in enumerate(lns, 1):
        if ln.startswith(title_start):
            st = i
            break
    en = len(lns)
    for j in range(st + 1, len(lns) + 1):
        if lns[j - 1].startswith("## "):
            en = j - 1
            break
    return st, en


def parse_oir():
    L = lib.lines("OIR")
    st, en = section(L, "## A11 ")
    summary = {}
    sdup = []
    detail = {}
    ddup = []
    i = st
    cur = None
    while i <= en:
        ln = L[i - 1]
        m = re.match(r"^### (A11-\d\d) \u2014 (.*)$", ln)
        if m:
            cur = m.group(1)
            if cur in detail:
                ddup.append(cur)
            detail[cur] = {"line": i, "heading": m.group(2), "fields": {}}
        elif cur is None and ln.startswith("| A11-"):
            c = lib.split_row(ln)
            if c[0] in summary:
                sdup.append(c[0])
            summary[c[0]] = {"line": i, "ids": c[1], "raised": c[2], "status": c[3]}
        elif cur is not None and ln.startswith("| ") and not ln.startswith("| Field") and not ln.startswith("|---"):
            c = lib.split_row(ln)
            if len(c) >= 2:
                detail[cur]["fields"].setdefault(c[0], (i, c[1]))
        i += 1
    return L, st, en, summary, sdup, detail, ddup


def parse_afr():
    L = lib.lines("AFR")
    st, en = section(L, "## A11 ")
    td_st = td_en = fd_st = None
    for i in range(st, en + 1):
        if L[i - 1].startswith("### A11 treatment decisions"):
            td_st = i
        if L[i - 1].startswith("### A11 findings"):
            fd_st = i
            td_en = i - 1
    groups = {}  # group -> dict(title, records list, choice, lines)
    member = {}  # record -> (group, line, form)
    mdup = []
    choice_counts = {}
    for i in range(td_st, td_en + 1):
        ln = L[i - 1]
        m = re.match(r"^- \*\*Group (B\d\d-TG\d+) \u2014 (.*) \((\d+) findings?: ([^)]*)\)\.\*\* Rama's choice: ([^.]*)\.", ln)
        if m:
            g, title, n, ids, choice = m.groups()
            ids = [x.strip() for x in ids.split(",")]
            groups.setdefault(g, {"title": title, "records": [], "choice": set(), "lines": [], "n": int(n)})
            groups[g]["records"] += ids
            groups[g]["choice"].add(choice)
            groups[g]["lines"].append(i)
            choice_counts[choice] = choice_counts.get(choice, 0) + 1
            for x in ids:
                if x in member:
                    mdup.append(x)
                member[x] = (g, i, "group line")
            continue
        m = re.match(r"^- \*\*((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d) \(item (\d+); group (B\d\d-TG\d+) \u2014 (.*)\)\.\*\* "
                     r"Rama's choice for the group: ([^.]*)\.", ln)
        if m:
            rid, item, g, title, choice = m.groups()
            groups.setdefault(g, {"title": title, "records": [], "choice": set(), "lines": [], "n": None})
            groups[g]["records"].append(rid)
            groups[g]["choice"].add(choice)
            groups[g]["lines"].append(i)
            if groups[g]["title"] != title:
                groups[g].setdefault("title_variants", set()).add(title)
            choice_counts[choice] = choice_counts.get(choice, 0) + 1
            if rid in member:
                mdup.append(rid)
            member[rid] = (g, i, "record line")
    rows = {}
    rdup = []
    for i in range(fd_st, en + 1):
        ln = L[i - 1]
        if lib.ID_RX.match(ln[2:9] if ln.startswith("| ") else ""):
            c = lib.split_row(ln)
            if lib.ID_RX.fullmatch(c[0]):
                if c[0] in rows:
                    rdup.append(c[0])
                rows[c[0]] = {"line": i, "cells": c}
    return L, st, en, td_st, td_en, fd_st, groups, member, mdup, choice_counts, rows, rdup


STD_RX = re.compile(r"^A11 batch (B\d\d), group (B\d\d-TG\d+), (T\d): carried forward as a Phase 2 input "
                    r"\(\"A11 treatment decisions\", above\)$")


def main():
    out("V02 ENTRIES (check R2) - step10-checker")
    out("OIR, AFR: git show %s (SHA-256 checked against inputs/COMMITTED_PINS.tsv); record SHA-256 %s" % (
        lib.COMMIT, lib.RECORD_SHA))
    out("")
    OL, ost, oen, summ, sdup, det, ddup = parse_oir()
    out("A. OIR A11 SECTION (OIR lines %d to %d)" % (ost, oen))
    sids = sorted(summ)
    dids = sorted(det)
    exp = ["A11-%02d" % k for k in range(1, 86)]
    out("summary rows: %d (lines %d to %d); duplicates: %s; equal to A11-01..A11-85: %s" % (
        len(summ), min(v["line"] for v in summ.values()), max(v["line"] for v in summ.values()), sdup or "none",
        sids == exp))
    out("detail entries: %d; duplicates: %s; equal to A11-01..A11-85: %s" % (len(det), ddup or "none", dids == exp))
    five = ["Question or discrepancy", "Impact", "Evidence", "Owner", "Next action"]
    miss = [(k, f) for k in dids for f in five + ["Status"] if not det[k]["fields"].get(f, (0, ""))[1].strip()]
    out("entries lacking a non-empty field among the five of Document 05 section 11.2 and Status: %s" % (miss or "none"))
    out("")

    R = lib.record_lines()
    tabs = {lib.table_name(t): t for t in lib.tables(R) if lib.table_name(t)}

    out("B. RECORD L07_OIR_Q (A11-01 to A11-61) AGAINST THE OIR")
    t = tabs["L07_OIR_Q"]
    ok_q = True
    seen = []
    for ln, c in t["rows"]:
        e = c[0]
        seen.append(e)
        s = summ.get(e)
        d = det.get(e)
        if s is None or d is None:
            ok_q = False
            out("  line %d %s: NOT IN THE OIR" % (ln, e))
            continue
        ids_mine = sorted(set(m.group(0) for m in lib.ID_RX.finditer(s["ids"])))
        ids_rec = sorted(x.strip() for x in c[4].split(",") if x.strip() and x.strip() != "-")
        head = d["heading"]
        hm = re.match(r"^Batch (B\d\d), (.*?): (.*)$", head)
        f_status = c[5] == s["status"]
        f_line = c[6] == str(d["line"])
        f_ids = ids_rec == ids_mine
        f_kind = s["ids"].startswith(c[1])
        f_batch = bool(hm) and c[2] == "%s, %s" % (hm.group(1), hm.group(2))
        f_subj = bool(hm) and c[3] == hm.group(3)
        if not all((f_status, f_line, f_ids, f_kind, f_batch, f_subj)):
            ok_q = False
            out("  line %d %s: status %s, OIR line %s, records %s, kind %s, batch/label %s, subject %s" % (
                ln, e, f_status, f_line, f_ids, f_kind, f_batch, f_subj))
            if not f_status:
                out("    record: %s" % c[5])
                out("    OIR   : %s (OIR line %d)" % (s["status"], s["line"]))
            if not f_ids:
                out("    record ids: %s; OIR summary ids: %s" % (ids_rec, ids_mine))
            if not (f_batch and f_subj):
                out("    record: %s | %s; OIR heading: %s" % (c[2], c[3], head))
    exp_q = ["A11-%02d" % k for k in range(1, 62)]
    out("  rows %d; equal to A11-01..A11-61 once each, in order: %s; RESULT: %s" % (
        len(seen), seen == exp_q, "ALL FIELDS EQUAL" if ok_q and seen == exp_q else "DIFFERENCES"))
    reorder = 0
    qual = 0
    for ln, c in t["rows"]:
        s = summ.get(c[0])
        src_order = [m.group(0) for m in lib.ID_RX.finditer(s["ids"])]
        if src_order != sorted(src_order):
            reorder += 1
            out("  reordered: record line %d %s: summary cell (OIR line %d): %s" % (ln, c[0], s["line"], s["ids"]))
        if re.search(r"MATCH, no batch|MATCH records?|linked|already treated", s["ids"]):
            qual += 1
            out("  qualifier: record line %d %s: record cell: %s" % (ln, c[0], c[4]))
    out("  records column: the OIR summary cell's IDs, sorted and without the cell's words: rows whose source order"
        " differs from sorted order: %d of %d; summary cells carrying qualifying words beside IDs (for example"
        " 'MATCH, no batch'): %d" % (reorder, len(t["rows"]), qual))
    out("")

    out("C. RECORD L07_OIR_B22 (A11-62 to A11-83) AGAINST THE OIR")
    t = tabs["L07_OIR_B22"]
    ok_b = True
    seen = []
    for ln, c in t["rows"]:
        e = c[0]
        seen.append(e)
        s = summ.get(e)
        d = det.get(e)
        st_d = d["fields"].get("Status", (0, ""))[1]
        f_head = c[1] == d["heading"]
        f_rec = c[2] == s["ids"]
        f_status = c[3] == st_d
        f_line = c[4] == str(d["line"])
        if not all((f_head, f_rec, f_status, f_line)):
            ok_b = False
            out("  line %d %s: heading %s, summary cell %s, status %s, line %s" % (ln, e, f_head, f_rec, f_status, f_line))
            if not f_status:
                out("    record: %s" % c[3])
                out("    OIR   : %s" % st_d)
            if not f_rec:
                out("    record: %s" % c[2])
                out("    OIR   : %s" % s["ids"])
    exp_b = ["A11-%02d" % k for k in range(62, 84)]
    out("  rows %d; equal to A11-62..A11-83 once each, in order: %s; RESULT: %s" % (
        len(seen), seen == exp_b, "ALL FIELDS EQUAL" if ok_b and seen == exp_b else "DIFFERENCES"))
    b22_open = sum(1 for e in exp_b if "Rama answered OPEN" in summ[e]["status"])
    out("  summary Status cells of A11-62..A11-83 containing 'Rama answered OPEN': %d of 22" % b22_open)
    out("")

    out("D. RECORD L07_OIR_CLOSURE (all 85) AGAINST THE OIR (field lines; Status to its first sentence)")
    t = tabs["L07_OIR_CLOSURE"]
    ok_c = True
    seen = []
    for ln, c in t["rows"]:
        e = c[0]
        seen.append(e)
        d = det[e]
        bad = []
        for k, f in enumerate(five):
            exp_cell = "present (L%d)" % d["fields"][f][0] if f in d["fields"] else "MISSING"
            if c[1 + k] != exp_cell:
                bad.append((f, c[1 + k], exp_cell))
        st_full = d["fields"]["Status"][1]
        if not (st_full.startswith(c[6]) and c[6].strip()):
            bad.append(("Status", c[6], st_full[:120]))
        else:
            # "to its first sentence": the record's cell should end where the first sentence ends
            rest = st_full[len(c[6]):]
            if rest and not rest.startswith(" "):
                bad.append(("Status cut", c[6][-30:], rest[:30]))
        if bad:
            ok_c = False
            out("  line %d %s: %s" % (ln, e, bad))
    out("  rows %d; equal to A11-01..A11-85 once each, in order: %s; RESULT: %s" % (
        len(seen), seen == exp, "ALL FIELDS EQUAL" if ok_c and seen == exp else "DIFFERENCES"))
    out("")

    # ---- AFR ----
    AL, ast, aen, tds, tde, fds, groups, member, mdup, ccounts, rows, rdup = parse_afr()
    out("E. AFR A11 SECTION (AFR lines %d to %d; treatment decisions %d to %d; findings from %d)" % (ast, aen, tds, tde, fds))
    out("findings rows: %d; duplicates: %s" % (len(rows), rdup or "none"))
    # AUDIT ISSUE and UNKNOWN records from V01's convention, re-derived here from the AUDIT headings in n.3 (blocks)
    AU = lib.lines("AUDIT")
    issue, unknown = [], []
    for part, sec, pfx in lib.PARTS:
        for sub in ("3", "4"):
            s0, e0 = lib.find_section(AU, "%d.%s" % (sec, sub))
            for i in range(s0, e0 + 1):
                m = re.match(r"^##### (%s-\d\d) \u2014 " % pfx, AU[i - 1])
                if m:
                    blk = []
                    for j in range(i + 1, e0 + 1):
                        if AU[j - 1].startswith("##### ") or AU[j - 1].startswith("### "):
                            break
                        blk.append(AU[j - 1])
                    res = ""
                    for k2, b in enumerate(blk):
                        mm = re.match(r"^- (?:\*\*)?Result and classification:(?:\*\*)?\s*(.*)$", b)
                        if mm:
                            res = mm.group(1)
                            break
                    if res.startswith("ISSUE"):
                        issue.append(m.group(1))
                    elif res.startswith("UNKNOWN"):
                        unknown.append(m.group(1))
    out("AUDIT ISSUE blocks %d, UNKNOWN blocks %d; AFR rows = ISSUE + UNKNOWN, each once: %s; AFR only: %s; AUDIT only: %s"
        % (len(issue), len(unknown), sorted(rows) == sorted(issue + unknown), sorted(set(rows) - set(issue + unknown)) or "-",
           sorted(set(issue + unknown) - set(rows)) or "-"))
    ncells = {}
    for rid, r in rows.items():
        ncells[len(r["cells"])] = ncells.get(len(r["cells"]), 0) + 1
    out("cells per findings row: %s" % ncells)
    std = [rid for rid in issue if STD_RX.match(rows[rid]["cells"][13])]
    nonstd = [rid for rid in issue if rid not in std]
    out("ISSUE rows whose cell 14 has the standard form 'A11 batch <B>, group <G>, <T>: carried forward as a Phase 2 "
        "input (\"A11 treatment decisions\", above)': %d; other wording: %d %s" % (
            len(std), len(nonstd), [(x, rows[x]["line"], rows[x]["cells"][13]) for x in nonstd]))
    st15 = {}
    for rid in issue:
        st15[rows[rid]["cells"][14]] = st15.get(rows[rid]["cells"][14], 0) + 1
    out("cell 15 of the ISSUE rows: %s" % st15)
    u14 = {}
    u15 = {}
    for rid in unknown:
        u14[rows[rid]["cells"][13]] = u14.get(rows[rid]["cells"][13], 0) + 1
        u15[rows[rid]["cells"][14]] = u15.get(rows[rid]["cells"][14], 0) + 1
    out("cells 14 and 15 of the UNKNOWN rows: %s; %s" % (u14, u15))
    out("treatment groups: %d; records named: %d (distinct %d); duplicates: %s; ISSUE records in no group: %s; "
        "group members that are not ISSUE records: %s" % (
            len(groups), sum(len(g["records"]) for g in groups.values()), len(member), mdup or "none",
            sorted(set(issue) - set(member)) or "none", sorted(set(member) - set(issue)) or "none"))
    out("Rama's choice clauses (list lines): %s" % ccounts)
    cell_vs_group = []
    for rid in issue:
        m = STD_RX.match(rows[rid]["cells"][13]) or re.match(r"^A11 batch (B\d\d), group (B\d\d-TG\d+), (T\d)",
                                                             rows[rid]["cells"][13])
        if not m or m.group(2) != member[rid][0] or m.group(1) != member[rid][0][:3]:
            cell_vs_group.append((rid, rows[rid]["cells"][13][:80], member.get(rid)))
    out("ISSUE rows whose cell-14 batch and group differ from the treatment answer naming them: %d %s" % (
        len(cell_vs_group), cell_vs_group or ""))
    out("")

    out("F. RECORD L14_GROUPS AGAINST THE AFR")
    t = tabs["L14_GROUPS"]
    ok_g = True
    seen = []
    for ln, c in t["rows"]:
        g = c[0]
        seen.append(g)
        G = groups.get(g)
        if G is None:
            ok_g = False
            out("  line %d %s: NOT AN AFR GROUP" % (ln, g))
            continue
        recs_rec = [x.strip() for x in c[2].split(",")]
        f_title = c[1] == G["title"]
        f_recs = recs_rec == G["records"]
        f_choice = len(G["choice"]) == 1 and c[3] == list(G["choice"])[0]
        cells14 = [rows[x]["cells"][13] for x in G["records"]]
        nstd = sum(1 for x in cells14 if STD_RX.match(x))
        exp14 = "standard form, all %d" % len(G["records"]) if nstd == len(G["records"]) else None
        f_14 = (c[4] == exp14) if exp14 else (c[4] != "standard form, all %d" % len(G["records"]))
        st = set(rows[x]["cells"][14] for x in G["records"])
        f_15 = len(st) == 1 and c[5] == list(st)[0]
        if not all((f_title, f_recs, f_choice, f_14, f_15)):
            ok_g = False
            out("  line %d %s: title %s, records %s, choice %s, cell 14 %s, cell 15 %s" % (
                ln, g, f_title, f_recs, f_choice, f_14, f_15))
            if not f_14:
                out("    record cell 14: %s; AFR cells 14: %s" % (c[4], cells14))
            if not f_recs:
                out("    record: %s; AFR: %s" % (recs_rec, G["records"]))
            if not f_title:
                out("    record: %s; AFR: %s" % (c[1], G["title"]))
    out("  rows %d; AFR groups %d; same groups in the same order: %s; RESULT: %s" % (
        len(seen), len(groups), seen == list(groups), "ALL FIELDS EQUAL" if ok_g and seen == list(groups)
        else "DIFFERENCES"))
    out("")

    out("G. RECORD L14_UNKNOWN AGAINST THE AFR")
    t = tabs["L14_UNKNOWN"]
    ok_u = True
    seen = []
    for ln, c in t["rows"]:
        rid = c[0]
        seen.append(rid)
        r = rows[rid]
        f = (c[1] == str(r["line"]), c[2] == r["cells"][13], c[3] == r["cells"][14])
        if not all(f):
            ok_u = False
            out("  line %d %s: line/cell14/cell15 equal %s" % (ln, rid, f))
    out("  rows %d; equal to the 14 UNKNOWN records in AUDIT order: %s; RESULT: %s" % (
        len(seen), seen == unknown, "ALL FIELDS EQUAL" if ok_u and seen == unknown else "DIFFERENCES"))
    out("")

    out("H. RECORD L09 TREATMENT AND OIR COLUMNS, L08 AFR STATUS AND OIR COLUMNS")
    naming = {}
    for e, s in summ.items():
        for m in lib.ID_RX.finditer(s["ids"]):
            naming.setdefault(m.group(0), [])
            if e not in naming[m.group(0)]:
                naming[m.group(0)].append(e)
    ok_h = True
    n_rows = 0
    afr_vs_summ = []
    for part, sec, pfx in lib.PARTS:
        for ln, c in tabs["L09_ISSUES_%s" % part]["rows"]:
            n_rows += 1
            rid = c[0]
            m = re.match(r"^A11 batch (B\d\d), group (B\d\d-TG\d+), (T\d[^:]*):", rows[rid]["cells"][13])
            exp_t = "%s, %s" % (m.group(2), m.group(3)) if m else "?"
            exp_o = ", ".join(sorted(naming.get(rid, []))) or "-"
            f1 = c[3] == exp_t
            f2 = c[4] == exp_o
            if not (f1 and f2):
                ok_h = False
                out("  L09 line %d %s: treatment %s (record %s, AFR %s); OIR %s (record %s, summary %s)" % (
                    ln, rid, f1, c[3], exp_t, f2, c[4], exp_o))
            afr_e = sorted(set(re.findall(r"A11-\d\d", " ".join(rows[rid]["cells"][12:15]))))
            if afr_e != sorted(naming.get(rid, [])):
                afr_vs_summ.append((rid, afr_e, sorted(naming.get(rid, []))))
    out("  L09 rows checked: %d; treatment and OIR columns: %s" % (n_rows, "ALL EQUAL" if ok_h else "DIFFERENCES"))
    out("  ISSUE records whose AFR cells 13 to 15 name the same A11 entries as the OIR summary rows naming them: %d of "
        "%d; the others (%d): " % (n_rows - len(afr_vs_summ), n_rows, len(afr_vs_summ)))
    for x in afr_vs_summ:
        out("    %s\tAFR cells 13-15: %s\tOIR summary: %s" % x)
    ok_l8 = True
    for ln, c in tabs["L08_UNKNOWN_RECORDS"]["rows"]:
        rid = c[0]
        exp_o = ", ".join(sorted(naming.get(rid, []))) or "-"
        f = (c[4] == rows[rid]["cells"][14], c[5] == exp_o)
        if not all(f):
            ok_l8 = False
            out("  L08 line %d %s: AFR status / OIR entries equal %s (record %s | %s; mine %s | %s)" % (
                ln, rid, f, c[4], c[5], rows[rid]["cells"][14], exp_o))
    out("  L08 rows: AFR status and OIR columns: %s" % ("ALL EQUAL" if ok_l8 else "DIFFERENCES"))
    out("")
    out("I. A11-84 AND A11-85 (section 22) - statuses as recorded (compared in V08 with the deviations table)")
    for e in ("A11-82", "A11-84", "A11-85"):
        out("  %s summary status (OIR line %d): %s" % (e, summ[e]["line"], summ[e]["status"]))
        out("  %s Status row (OIR line %d): %s" % (e, det[e]["fields"]["Status"][0], det[e]["fields"]["Status"][1]))
    out("")
    out("SUMMARY: OIR 85 entries each once: %s; L07_OIR_Q: %s; L07_OIR_B22: %s; L07_OIR_CLOSURE: %s; AFR 208 rows = "
        "AUDIT ISSUE+UNKNOWN: %s; L14_GROUPS: %s; L14_UNKNOWN: %s; L09 columns: %s; L08 columns: %s" % (
            sids == exp and dids == exp and not sdup and not ddup, ok_q, ok_b, ok_c,
            sorted(rows) == sorted(issue + unknown) and not rdup, ok_g, ok_u, ok_h, ok_l8))
    h = lib.write_raw("V02_entries.txt", OUT)
    print("V02 written: %d lines, SHA-256 %s" % (len(OUT), h))
    print(OUT[-1])


if __name__ == "__main__":
    main()
