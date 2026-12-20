#!/usr/bin/env python3
"""C05 UNKNOWN / NOT ESTABLISHED -- the step9-checker's own script (nothing imported, copied or adapted from
draft/work/).

Sources, all at 35a0516 through lib.show (pins checked): the AUDIT's 14 UNKNOWN / NOT ESTABLISHED record blocks,
section 2.3 (the 18 UNKNOWN items D-U-01 to D-U-18 and the table of the part-level H34 lists) and the parts'
subsections n.2.2 (5.2.2 to 11.2.2); the STUDY section 17 (items A11-U-01 to A11-U-18 and the map of the parts'
items); the Audit Findings Register's A11 rows.
Output: raw/V05_unknown.txt
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

ls = lib.lines(lib.AUDIT)
sections, subs, blocks, match_rows = lib.audit_structure(ls)
block_by_id = {b.id: b for b in blocks}
match_by_id = {}
for rid, ln, cells, sb in match_rows:
    match_by_id.setdefault(rid, ln)
order = {p: k for k, p in enumerate(lib.PART_ORDER)}


def idkey(x):
    return (order[lib.PREFIX_PART[x[:2]]], x)


def ids_in(s):
    out = set("%s-%s" % m for m in lib.ID_RE.findall(s or ""))
    # ranges "XF-19 to XF-23", "SB-22 to SB-29"
    for a, b in re.findall(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) to ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})\b", s or ""):
        if a[:2] == b[:2]:
            for n in range(int(a[3:]), int(b[3:]) + 1):
                out.add("%s-%02d" % (a[:2], n))
    return sorted(out, key=idkey)


def tokens_in(s):
    return sorted(set("%s-%s" % m for m in lib.ID_RE.findall(s or "")), key=idkey)


def where(rid):
    if rid in block_by_id:
        b = block_by_id[rid]
        return "%s block line %d (%s)" % (b.part, b.line, lib.result_word(b))
    if rid in match_by_id:
        return "MATCH row line %d" % match_by_id[rid]
    return "NOT IN THE AUDIT"


def short(s, n=110):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n - 3] + "..."


out = []
out.append("V05 UNKNOWN / NOT ESTABLISHED (step9-checker, work/v05_unknown.py; the checker's own script)")
out.append("Inputs at 35a0516 (git show, pins checked): AUDIT %s; STUDY %s; AUDIT_FINDINGS_REGISTER %s" % (
    lib.sha8(lib.show_bytes(lib.AUDIT)), lib.sha8(lib.show_bytes(lib.STUDY)), lib.sha8(lib.show_bytes(lib.AFR))))
out.append("")

# ------------------------------------------------------------------ A. the 14 UNKNOWN blocks
afr_rows, _s, _e = lib.afr_a11_rows()
afr = {c[0]: (ln, c) for ln, c in afr_rows}
unk = sorted([b for b in blocks if lib.result_word(b) == "UNKNOWN"], key=lambda b: idkey(b.id))
out.append("A. THE UNKNOWN / NOT ESTABLISHED RECORD BLOCKS")
nA_ok = 0
for b in unk:
    ln, txt = b.field("Result and classification")
    t = lib.strip_markers(lib.strip_draft(txt)).strip()
    row = afr.get(b.id)
    if row:
        rl, c = row
        cls_ok = lib.norm(c[10]).startswith("UNKNOWN / NOT ESTABLISHED")
        tr_ok = lib.norm(c[13]) == "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)"
        st_ok = lib.norm(c[14]) == "UNKNOWN / NOT ESTABLISHED (no treatment)"
        ok = cls_ok and tr_ok and st_ok and t.startswith("UNKNOWN / NOT ESTABLISHED")
        nA_ok += 1 if ok else 0
        out.append("%s %s heading line %d; result field line %d: %s" % (b.part, b.id, b.line, ln, short(t, 70)))
        out.append("  AFR line %d: classification %r; treatment %r; status %r -> %s" % (
            rl, short(c[10], 40), c[13], c[14], "AS SPECIFIED" if ok else "CHECK"))
    else:
        out.append("%s %s heading line %d: NO AFR ROW" % (b.part, b.id, b.line))
per = {}
for b in unk:
    per[b.part] = per.get(b.part, 0) + 1
out.append("UNKNOWN blocks: %d (%s); AFR rows as specified (classification UNKNOWN / NOT ESTABLISHED, treatment "
           "'Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)', status 'UNKNOWN / NOT ESTABLISHED (no "
           "treatment)'): %d" % (len(unk), ", ".join("%s %d" % (p, per.get(p, 0)) for p in lib.PART_ORDER), nA_ok))
out.append("")

# ------------------------------------------------------------------ STUDY 17
st = lib.lines(lib.STUDY)
s17 = next(i for i, l in enumerate(st, 1) if l.startswith("## 17. "))
e17 = next(i for i, l in enumerate(st, 1) if i > s17 and l.startswith("## ")) - 1
study_items = {}
study_map = {}   # (list, item) -> set of U numbers
map_rows = []
for i in range(s17, e17 + 1):
    l = st[i - 1]
    m = re.match(r"^- \*\*A11-U-(\d\d)\*\* — (.*)$", l)
    if m:
        study_items[int(m.group(1))] = (i, m.group(2))
        continue
    if l.startswith("| ") and not l.startswith("|---") and not l.startswith("| List "):
        c = lib.split_row(l)
        map_rows.append((i, c))


def expand_items(spec):
    """'(b) to (h)' -> ['(b)', ..., '(h)']; '(1)' -> ['(1)']; 'S112' -> ['S112']."""
    m = re.fullmatch(r"\(([a-z])\) to \(([a-z])\)", spec)
    if m:
        return ["(%s)" % chr(c) for c in range(ord(m.group(1)), ord(m.group(2)) + 1)]
    return [spec]


for i, c in map_rows:
    lst, body = c[0], c[1]
    if lst.startswith("P2-S207"):
        study_map[("P2-S207", "-")] = (i, set(int(x) for x in re.findall(r"U-(\d\d)", body)))
        continue
    for part_ in body.split("; "):
        m = re.match(r"^(\([a-z0-9]+\)(?: to \([a-z0-9]+\))?|S\d{3}|HISTORICAL legacy texts:) (.*)$", part_)
        if not m:
            continue
        us = set(int(x) for x in re.findall(r"U-(\d\d)", m.group(2)))
        spec = m.group(1)
        if spec.startswith("S"):
            pfx = lst.split(",")[0].split("-")[0]       # "P3" or "P4"
            key_list = "%s-%s" % (pfx, spec)
            study_map[(key_list, "-")] = (i, us)
            continue
        base = lst if not lst.startswith("P4-S135") else "P4-S185"
        for it in expand_items(spec):
            study_map[(base, it)] = (i, us)
out.append("B. STUDY SECTION 17 (lines %d to %d): items A11-U-01 to A11-U-%02d: %d; map entries: %d" % (
    s17, e17, max(study_items), len(study_items), len(study_map)))
mc = {}
for (lst, it) in study_map:
    k = lst.split("-")[0]
    mc[k] = mc.get(k, 0) + 1
out.append("map entries per part list: " + ", ".join("%s %d" % (k, mc[k]) for k in sorted(mc)))
out.append("")

# ------------------------------------------------------------------ AUDIT 2.3
s23 = next(i for i, l in enumerate(ls, 1) if l.startswith("### 2.3 "))
e23 = next(i for i, l in enumerate(ls, 1) if i > s23 and l.startswith("### ")) - 1
du = {}
stated_rows = {}
for i in range(s23, e23 + 1):
    l = ls[i - 1]
    if not l.startswith("| ") or l.startswith("|---"):
        continue
    c = lib.split_row(l)
    if re.fullmatch(r"D-U-\d\d", c[0]):
        du[int(c[0][4:])] = (i, c)
    elif c[0] in lib.PART_ORDER:
        stated_rows[c[0]] = (i, c[1], c[2])


def subsection_bounds(key):
    s = next(i for i, l in enumerate(ls, 1) if l.startswith("#### " + key + " "))
    e = next(i for i, l in enumerate(ls, 1) if i > s and (l.startswith("#### ") or l.startswith("### ") or
                                                          l.startswith("## "))) - 1
    return s, e


def table_rows(s, e):
    """Data rows of every table between s and e: list of (line, header cells, cells)."""
    rows = []
    hdr = None
    for i in range(s, e + 1):
        l = ls[i - 1]
        if not l.startswith("|"):
            hdr = None
            continue
        if l.startswith("|---"):
            continue
        nxt = ls[i] if i < len(ls) else ""
        if nxt.startswith("|---"):
            hdr = lib.split_row(l)
            continue
        rows.append((i, hdr, lib.split_row(l)))
    return rows


part_rows = {}
for part, sec, _p in lib.PARTS:
    s, e = subsection_bounds("%d.2.2" % sec)
    part_rows[part] = (s, e, table_rows(s, e))


def rec_cells(hdr, cells):
    """Text of the record columns and the result column of a part row."""
    txt = []
    for k, h in enumerate(hdr or []):
        hl = h.lower()
        if ("record" in hl or "result" in hl) and k < len(cells):
            txt.append(cells[k])
    return " ".join(txt)


def result_cell(hdr, cells):
    for k, h in enumerate(hdr or []):
        if "result" in h.lower() and k < len(cells):
            return cells[k]
    return ""


out.append("C. AUDIT 2.3 (lines %d to %d): THE 18 UNKNOWN ITEMS, EACH TRACED" % (s23, e23))
n_pref = n_recs_exist = n_part_row = n_rec_same = n_disp_found = 0
for n in sorted(du):
    i, c = du[n]
    key, place, manifest, disp, recs = c[0], c[1], c[2], c[3], c[4]
    mm = re.match(r"^A11-U-(\d\d) / (AU\d) / (.*)$", manifest)
    pm = re.match(r"^(AU\d), (\d+\.\d+\.\d+)$", place)
    out.append("%s (line %d) %s; manifest %s" % (key, i, place, short(manifest, 60)))
    ok_num = mm and int(mm.group(1)) == n and pm and mm.group(2) == pm.group(1)
    # manifest text a prefix of the STUDY item?
    si = study_items.get(n)
    pref = None
    if mm and si:
        mt = lib.norm(mm.group(3)).rstrip(".").rstrip("…").strip()
        stt = lib.norm(si[1].replace("**", ""))
        pref = stt.startswith(mt)
    out.append("  A11-U number = D-U number and part = place: %s; manifest text a prefix of STUDY A11-U-%02d "
               "(line %s): %s" % ("YES" if ok_num else "NO", n, si[0] if si else "-",
                                  "YES" if pref else "NO"))
    n_pref += 1 if pref else 0
    rids = ids_in(recs)
    exist = [(r, where(r)) for r in rids]
    missing = [r for r, w in exist if w == "NOT IN THE AUDIT"]
    n_recs_exist += 1 if not missing else 0
    out.append("  records (2.3): %s" % ("; ".join("%s = %s" % x for x in exist) if exist else
                                         "none: " + short(recs, 90)))
    # the part's own row
    prow = None
    if pm:
        prs = part_rows[pm.group(1)][2]
        cand = [x for x in prs if re.match(r"^" + key + r"\b", x[2][0])]
        if len(cand) == 1:
            prow = cand[0]
    if prow:
        n_part_row += 1
        pl, ph, pc = prow
        # record IDs written anywhere in the part row (as tokens; a range "A to B" gives its two ends), against
        # the record IDs written in 2.3's "Record(s)" cell
        ptok = tokens_in(" ".join(pc[1:]))
        rtok = tokens_in(recs)
        same = set(ptok) == set(rtok)
        n_rec_same += 1 if same else 0
        rng = re.findall(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2} to (?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})\b", " ".join(pc))
        dtext = lib.norm(re.sub(r"^AU\d: ", "", disp))
        trunc = dtext.endswith("…")
        dcore = dtext.rstrip("…").strip()
        found = dcore in lib.norm(" ".join(pc))
        n_disp_found += 1 if found else 0
        out.append("  part row line %d (%s): record IDs written in the row %s -> %s%s; 2.3 disposition text%s found "
                   "in the part row: %s" % (pl, pm.group(2), ", ".join(ptok) or "none", "SAME as 2.3" if same else
                                            "DIFFERENT (2.3: %s)" % ", ".join(rtok),
                                            "" if not rng else "; the row writes the range %s, which 2.3 gives by "
                                            "its two ends" % "; ".join(rng),
                                            " (cut short with '…' in 2.3)" if trunc else "",
                                            "YES" if found else "NO"))
        out.append("  part row result cell: " + short(result_cell(ph, pc), 100))
        if not found:
            out.append("    2.3: " + short(dtext, 100))
    else:
        out.append("  part row: NOT FOUND in %s" % place)
out.append("18 items: manifest a prefix of the STUDY item %d; all named records in the AUDIT %d; part row found %d; "
           "records same as the part row %d; disposition text found in the part row %d" % (
               n_pref, n_recs_exist, n_part_row, n_rec_same, n_disp_found))
out.append("")

# ------------------------------------------------------------------ D. part-level H34 lists, row counts
out.append("D. THE PARTS' n.2.2 SUBSECTIONS: TABLE ROWS COUNTED AGAINST AUDIT 2.3 (lines %s)" % ", ".join(
    str(stated_rows[p][0]) for p in lib.PART_ORDER if p in stated_rows))
for part in lib.PART_ORDER:
    s, e, rows = part_rows[part]
    du_rows = [r for r in rows if r[2][0].startswith("D-U-")]
    st_ = stated_rows.get(part)
    hdrs = sorted(set(r[0] for r in rows) and set(tuple(r[1] or []) for r in rows))
    out.append("%s %s (lines %d to %d): data rows %d (D-U rows %d, other rows %d), tables %d; 2.3 states %s "
               "-> %s" % (part, st_[1].split(" ")[0] if st_ else "?", s, e, len(rows), len(du_rows),
                          len(rows) - len(du_rows), len(hdrs), st_[2] if st_ else "?",
                          "EQUAL" if st_ and str(len(rows)) == st_[2] else "DIFFERENT"))
out.append("")

# ------------------------------------------------------------------ E. STUDY 17 map items -> part rows
LIST_PART = {"P1": "AU1", "P2": "AU2", "P3": "AU3", "P4": "AU4", "P5": "AU5", "P6": "AU6", "P7": "AU7"}


def find_row(lst, it):
    part = LIST_PART[lst[:2]]
    rows = part_rows[part][2]
    if part == "AU7" and lst == "P7-S116":
        return [r for r in rows if r[2][0].startswith("P7-S116 (1) to (11)")]
    if part == "AU3":
        return [r for r in rows if re.match(r"^H34 " + re.escape(lst) + r"\b", r[2][0])]
    if part == "AU4":
        if lst == "P4-S135":
            return [r for r in rows if r[2][0].startswith("P4-S135 ")]
        return [r for r in rows if r[2][0].startswith("P4-S185 " + it)]
    if part == "AU2" and lst == "P2-S207":
        return [r for r in rows if r[2][0].startswith("P2-S207 ")]
    if part == "AU6":
        return [r for r in rows if r[2][0].startswith(it + " ") or r[2][0].startswith("P6-S137 " + it + " ")]
    return [r for r in rows if r[2][0].startswith(it + " ")]


out.append("E. STUDY 17 MAP ITEMS -> THE PART'S H34 ROW (row found; result kept; U mapping where the row gives one; "
           "records or disposition)")
nE = nE_found = nE_res = nE_umap = nE_umap_same = nE_rec = 0
missing_recs = set()
for (lst, it) in sorted(study_map, key=lambda k: (k[0][:2], k[0], len(k[1]), k[1])):
    i, us = study_map[(lst, it)]
    nE += 1
    rows = find_row(lst, it)
    label = lst + ("" if it == "-" else " " + it)
    if len(rows) != 1:
        out.append("%s (STUDY line %d, U %s): part row found %d times" % (label, i, sorted(us), len(rows)))
        continue
    nE_found += 1
    rl, rh, rc = rows[0]
    res = result_cell(rh, rc)
    res_ok = "UNKNOWN / NOT ESTABLISHED" in res
    nE_res += 1 if res_ok else 0
    # U mapping given by the row?
    row_txt = " ".join(rc)
    if lst == "P7-S116":
        row_us = {int(it.strip("()"))}       # "the D-U row of the same number"
    else:
        row_us = set(int(x) for x in re.findall(r"\bU-(\d\d)\b", rc[0] + " " + (rc[1] if len(rc) > 1 and
                                                                                  rh and "map" in rh[1].lower()
                                                                                  else "")))
    if row_us:
        nE_umap += 1
        nE_umap_same += 1 if row_us == us else 0
    rids = ids_in(rec_cells(rh, rc))
    for r in rids:
        if where(r) == "NOT IN THE AUDIT":
            missing_recs.add(r)
    recd = ", ".join(rids) if rids else ("disposition: " + short(rec_cells(rh, rc), 60))
    if rids or rec_cells(rh, rc).strip():
        nE_rec += 1
    out.append("%s (STUDY line %d, U %s) -> %s line %d; result %s; U in row %s%s; %s" % (
        label, i, ",".join("%02d" % u for u in sorted(us)), LIST_PART[lst[:2]], rl,
        "kept" if res_ok else "NOT KEPT: " + short(res, 40), ",".join("%02d" % u for u in sorted(row_us)) or "-",
        "" if not row_us else (" (= STUDY)" if row_us == us else " (DIFFERS FROM STUDY)"), recd))
out.append("map items %d; part row found %d; result UNKNOWN / NOT ESTABLISHED kept %d; rows giving a U mapping %d, "
           "equal to the STUDY's %d; rows naming records or a disposition %d; record IDs named but not in the "
           "AUDIT: %s" % (nE, nE_found, nE_res, nE_umap, nE_umap_same, nE_rec, sorted(missing_recs) or "none"))
out.append("")

# ------------------------------------------------------------------ F. the UNKNOWN blocks seen from 2.3 and the lists
out.append("F. WHERE EACH UNKNOWN BLOCK IS NAMED IN 2.3 AND THE PARTS' n.2.2 TABLES")
for b in unk:
    in23 = ["D-U-%02d" % n for n in sorted(du) if b.id in ids_in(du[n][1][4])]
    inrows = []
    for part in lib.PART_ORDER:
        for rl, rh, rc in part_rows[part][2]:
            if b.id in ids_in(" ".join(rc)):
                inrows.append("%s line %d" % (part, rl))
    out.append("%s: 2.3 %s; n.2.2 rows %s" % (b.id, ", ".join(in23) or "none", ", ".join(inrows) or "none"))
lib.write_raw("V05_unknown.txt", out)
print("unknown blocks %d (AFR as specified %d); study items %d, map %d; D-U %d (prefix %d, part row %d, recs same %d,"
      " disp found %d); map items found %d/%d" % (len(unk), nA_ok, len(study_items), len(study_map), len(du), n_pref,
                                                  n_part_row, n_rec_same, n_disp_found, nE_found, nE))
