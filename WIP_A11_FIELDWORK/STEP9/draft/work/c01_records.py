"""C01: AUDIT records against the Audit Findings Register's A11 section.

Reads (git show 35a0516): the AUDIT (record blocks '##### <ID> — ' in n.3 and n.4, MATCH table rows in n.4,
section 14.1) and the Audit Findings Register (A11 header lines, A11 findings table rows).
Writes raw/C01_records.txt.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C01_records.txt")
A = lib.show_lines(lib.AUDIT)
recs = lib.parse_audit_records(A)
blocks = {}
dup_blocks = []
for r in recs:
    if r["id"] in blocks:
        dup_blocks.append(r["id"])
    blocks.setdefault(r["id"], r)

out.w("# C01 records; AUDIT", lib.AUDIT, "at", lib.COMMIT)
out.w("## A. Record blocks ('##### <ID> — ' headings):", len(recs), "; duplicated block IDs:", dup_blocks or "none")

# place of each block
place_anom = []
for r in recs:
    sec = lib.PART_SECTION[r["part"]]
    if r["section"] not in ("%d.3" % sec, "%d.4" % sec):
        place_anom.append((r["id"], r["line"], r["section"]))
out.w("blocks outside their part's n.3 / n.4:", place_anom or "none")
noresult = [(r["id"], r["line"]) for r in recs if r["result"] in (None, "?")]
out.w("blocks without a readable result word:", noresult or "none")

# block list
out.w("")
out.w("## A1. Every block: ID | part | section | heading line | 'Result and classification' line | result word")
for r in recs:
    rf = r["fields"].get("Result and classification")
    out.w(r["id"], "|", r["part"], "|", r["section"], "|", r["line"], "|", rf[0] if rf else "-", "|", r["result"])

# result against place: MATCH blocks in n.3, ISSUE/UNKNOWN blocks in n.4
out.w("")
out.w("## A2. Result against place")
for r in recs:
    sec = lib.PART_SECTION[r["part"]]
    if r["section"] == "%d.3" % sec and r["result"] == "MATCH":
        out.w("MATCH block in n.3:", r["id"], r["line"])
    if r["section"] == "%d.4" % sec and r["result"] != "MATCH":
        out.w("non-MATCH block in n.4:", r["id"], r["line"], r["result"])
out.w("(end of A2)")

# MATCH table rows in n.4 (outside record blocks)
block_ranges = [(r["line"] - 1, r["end"]) for r in recs]


def in_block(i):
    return any(s <= i < e for s, e in block_ranges)


rows = []
rows_in_blocks = []
for part in lib.PARTS:
    sec = lib.PART_SECTION[part]
    s, e = lib.section_range(A, "### %d.4 " % sec)
    pref = [k for k, v in lib.PREFIX_PART.items() if v == part][0]
    for i in range(s, e):
        cells = lib.split_row(A[i])
        if not cells:
            continue
        if re.fullmatch(pref + r"-\d{2}", cells[0]):
            item = (cells[0], part, i + 1, cells[-1][:60])
            (rows_in_blocks if in_block(i) else rows).append(item)
out.w("")
out.w("## B. MATCH table rows in n.4 (first cell a record ID of the part), outside record blocks:", len(rows))
for it in rows:
    out.w(it[0], "|", it[1], "| line", it[2], "| last cell starts:", it[3])
out.w("table rows inside record blocks (not counted):", [(x[0], x[2]) for x in rows_in_blocks] or "none")
row_ids = [x[0] for x in rows]
dup_rows = sorted(set(x for x in row_ids if row_ids.count(x) > 1))
both = sorted(set(row_ids) & set(blocks))
out.w("duplicated row IDs:", dup_rows or "none", "; IDs both a block and a row:", both or "none")
nonmatch_rows = [x for x in rows if not x[3].startswith("MATCH")]
out.w("rows whose last cell does not start with MATCH:", [(x[0], x[2], x[3]) for x in nonmatch_rows] or "none")

# counts per part
count = {p: {"ISSUE": 0, "UNKNOWN / NOT ESTABLISHED": 0, "MATCH": 0} for p in lib.PARTS}
ids_by_part = {p: set() for p in lib.PARTS}
for r in recs:
    count[r["part"]][r["result"]] += 1
    ids_by_part[r["part"]].add(r["id"])
match_blocks = {p: 0 for p in lib.PARTS}
for r in recs:
    if r["result"] == "MATCH":
        match_blocks[r["part"]] += 1
for it in rows:
    count[it[1]]["MATCH"] += 1
    ids_by_part[it[1]].add(it[0])

# AUDIT 14.1
s14, e14 = lib.section_range(A, "### 14.1 ")
t141 = {}
lists141 = {}
for i in range(s14, e14):
    c = lib.split_row(A[i])
    if c and c[0] in lib.PARTS + ["Total"] and len(c) >= 5 and c[1].isdigit():
        t141[c[0]] = (int(c[1]), int(c[2]), int(c[3]), int(c[4]), i + 1)
    m = re.match(r"^- (AU\d): (.*)$", A[i])
    if m:
        lists141[m.group(1)] = (set(x.strip() for x in m.group(2).split(",")), i + 1)

out.w("")
out.w("## C. Counts by part: counted (blocks + n.4 rows) against AUDIT 14.1")
out.w("part | ISSUE counted/14.1 | UNKNOWN counted/14.1 | MATCH counted/14.1 (of which blocks) | records counted/14.1"
      " | 14.1 line | result")
tot = [0, 0, 0, 0]
for p in lib.PARTS:
    c = count[p]
    rc = c["ISSUE"] + c["UNKNOWN / NOT ESTABLISHED"] + c["MATCH"]
    t = t141[p]
    ok = (c["ISSUE"], c["UNKNOWN / NOT ESTABLISHED"], c["MATCH"], rc) == t[:4]
    tot = [tot[0] + c["ISSUE"], tot[1] + c["UNKNOWN / NOT ESTABLISHED"], tot[2] + c["MATCH"], tot[3] + rc]
    out.w(p, "|", "%d/%d" % (c["ISSUE"], t[0]), "|", "%d/%d" % (c["UNKNOWN / NOT ESTABLISHED"], t[1]), "|",
          "%d/%d (%d)" % (c["MATCH"], t[2], match_blocks[p]), "|", "%d/%d" % (rc, t[3]), "|", t[4], "|",
          "EQUAL" if ok else "DIFFERENT")
T = t141["Total"]
out.w("Total |", "%d/%d" % (tot[0], T[0]), "|", "%d/%d" % (tot[1], T[1]), "|", "%d/%d" % (tot[2], T[2]), "|",
      "%d/%d" % (tot[3], T[3]), "|", T[4], "|", "EQUAL" if tuple(tot) == T[:4] else "DIFFERENT")
out.w("")
out.w("## C1. Record IDs by part against the 14.1 lists")
for p in lib.PARTS:
    lst, ln = lists141[p]
    out.w(p, "14.1 line", ln, "| listed", len(lst), "| counted", len(ids_by_part[p]), "| listed not counted:",
          sorted(lst - ids_by_part[p]) or "none", "| counted not listed:", sorted(ids_by_part[p] - lst) or "none")
fp41 = [i + 1 for i, ln in enumerate(A) if re.match(r"^(##### FP-41 |\| FP-41 \|)", ln)]
out.w("FP-41 as a block or an n.4 row:", fp41 or "none")

iu = {r["id"]: r for r in recs if r["result"] in ("ISSUE", "UNKNOWN / NOT ESTABLISHED")}
out.w("ISSUE + UNKNOWN blocks:", len(iu), "; ISSUE", sum(1 for r in iu.values() if r["result"] == "ISSUE"),
      "; UNKNOWN", sum(1 for r in iu.values() if r["result"] != "ISSUE"))
out.w("UNKNOWN / NOT ESTABLISHED block IDs:",
      ", ".join(r["id"] for r in recs if r["result"] == "UNKNOWN / NOT ESTABLISHED"))

# ---------------- register ----------------
R = lib.show_lines(lib.AFR)
s, e = lib.section_range(R, "### A11 findings")
hdr = None
reg = []
for i in range(s, e):
    c = lib.split_row(R[i])
    if not c:
        continue
    if c[0] == "Finding ID":
        hdr = (c, i + 1)
        continue
    if re.fullmatch(lib.ID_RE, c[0]):
        reg.append((c, i + 1))
out.w("")
out.w("## D. Audit Findings Register, A11 findings table: header line", hdr[1], "; columns", len(hdr[0]))
out.w("columns:", " | ".join(hdr[0]))
out.w("rows:", len(reg), "; rows with a column count other than", len(hdr[0]), ":",
      [(c[0], ln, len(c)) for c, ln in reg if len(c) != len(hdr[0])] or "none")
reg_ids = [c[0] for c, ln in reg]
dup_reg = sorted(set(x for x in reg_ids if reg_ids.count(x) > 1))
out.w("duplicated register IDs:", dup_reg or "none")
out.w("register IDs not ISSUE/UNKNOWN blocks:", sorted(set(reg_ids) - set(iu)) or "none")
out.w("ISSUE/UNKNOWN blocks not in the register:", sorted(set(iu) - set(reg_ids)) or "none")
out.w("MATCH IDs entered in the register:",
      sorted(set(reg_ids) & (set(row_ids) | {r["id"] for r in recs if r["result"] == "MATCH"})) or "none")
order_ok = reg_ids == [r["id"] for r in recs if r["result"] in ("ISSUE", "UNKNOWN / NOT ESTABLISHED")]
out.w("register row order equals the AUDIT block order:", order_ok)

CELL_FIELD = {2: "Area and flow", 4: "Issue category", 6: "Intended behaviour and source", 7: "Actual code path",
              8: "Actual behaviour and effective value", 9: "Evidence and reasoning",
              10: "Result and classification", 11: "Severity or impact"}
LINE_REF = re.compile(r"\(AUDIT lines? ([0-9][0-9 ,\-–and]*)\)\s*$")


def unesc(x):
    return x.replace("\\|", "|")


def opening_check(cell, field_text):
    """cell text (without its line reference) against the field text: pieces split at '(…)' found in order,
    the first piece at the start. Returns (ok, mode) where mode is 'raw' or 'draft-stripped'."""
    pieces = [lib.norm_ws(p) for p in unesc(cell).split("(…)")]
    pieces = [p for p in pieces if p]
    for mode, ft in (("raw", field_text), ("draft-stripped", lib.strip_draft(field_text))):
        pos = 0
        ok = True
        for k, p in enumerate(pieces):
            j = ft.find(p, pos)
            if j < 0 or (k == 0 and j != 0):
                ok = False
                break
            pos = j + len(p)
        if ok:
            return True, mode
    return False, "-"


stat = {"title_equal": 0, "title_equal_after_draft_strip": 0, "title_diff": [],
        "class_word_equal": 0, "class_word_diff": [], "rec_cell_ok": 0, "rec_cell_diff": [],
        "lineref_ok": 0, "lineref_bad": [], "lineref_missing": [], "open_ok": 0, "open_draft": [], "open_bad": [],
        "status": {}}
out.w("")
out.w("## E. Row by row (only differences are listed in full; every row's verdict at the end)")
verdicts = []
for c, ln in reg:
    rid = c[0]
    r = iu.get(rid)
    if not r:
        verdicts.append((rid, ln, "NO BLOCK"))
        continue
    v = []
    # finding against title
    f = unesc(c[3])
    f_cut = lib.norm_ws(f[:-len("(…)")]) if f.endswith("(…)") else None
    if f == r["title"]:
        stat["title_equal"] += 1
    elif f_cut is not None and f_cut == lib.strip_draft(r["title"]):
        stat["title_equal_after_draft_strip"] += 1
        v.append("title = AUDIT title with its kept draft wording replaced by '(…)'")
        out.w("TITLE: kept draft wording replaced by '(…)'", rid, "register line", ln, "AUDIT line", r["line"])
    else:
        stat["title_diff"].append(rid)
        v.append("TITLE DIFFERS")
        out.w("TITLE DIFFERS", rid, "register line", ln, "AUDIT line", r["line"])
        out.w("   register:", f)
        out.w("   AUDIT   :", r["title"])
    # AUDIT record cell
    exp = "%s, %s" % (r["section"], rid)
    if c[5] == exp:
        stat["rec_cell_ok"] += 1
    else:
        stat["rec_cell_diff"].append((rid, c[5], exp))
        v.append("RECORD CELL DIFFERS")
    # classification word
    cw = lib.RESULT_RE.match(c[10])
    if cw and cw.group(1) == r["result"]:
        stat["class_word_equal"] += 1
    else:
        stat["class_word_diff"].append((rid, c[10][:40], r["result"]))
        v.append("CLASSIFICATION WORD DIFFERS")
    # status
    st = c[14]
    stat["status"].setdefault((r["result"], st), []).append(rid)
    # field cells: line refs and openings
    for col, fname in CELL_FIELD.items():
        cell = c[col]
        fld = r["fields"].get(fname)
        m = LINE_REF.search(cell)
        text = cell[:m.start()].rstrip() if m else cell
        if fld is None:
            if col == 9:
                out.w("no evidence field:", rid, "| cell:", cell[:160])
                v.append("no-evidence-field")
            else:
                stat["lineref_missing"].append((rid, fname, "no field"))
                v.append("NO FIELD " + fname)
            continue
        if m:
            nums = [int(x) for x in re.findall(r"\d+", m.group(1))]
            if nums[0] == fld[0]:
                stat["lineref_ok"] += 1
            else:
                stat["lineref_bad"].append((rid, fname, nums, fld[0]))
                v.append("LINE REF DIFFERS " + fname)
                out.w("LINE REF DIFFERS", rid, fname, "cell", m.group(0), "field line", fld[0])
            if len(nums) > 1:
                out.w("multi-line ref:", rid, fname, m.group(0), "field line", fld[0])
        elif col in (6, 7, 8, 9, 10, 11):
            stat["lineref_missing"].append((rid, fname, "no (AUDIT line N)"))
            v.append("NO LINE REF " + fname)
        ok, mode = opening_check(text, fld[1])
        if ok and mode == "raw":
            stat["open_ok"] += 1
        elif ok:
            stat["open_draft"].append((rid, fname))
        else:
            stat["open_bad"].append((rid, fname))
            v.append("OPENING DIFFERS " + fname)
            out.w("OPENING DIFFERS", rid, fname, "register line", ln, "field line", fld[0])
            out.w("   cell :", lib.norm_ws(unesc(text))[:300])
            out.w("   field:", fld[1][:300])
    verdicts.append((rid, ln, "; ".join(v) if v else "OK"))

out.w("")
out.w("## F. Summary of the row checks (rows:", len(reg), ")")
out.w("finding = record title, exactly:", stat["title_equal"],
      "; equal after the AUDIT's kept draft wording is removed (register ends '(…)'):",
      stat["title_equal_after_draft_strip"], "; different:", stat["title_diff"] or "none")
out.w("'AUDIT record' cell = '<section>, <ID>':", stat["rec_cell_ok"], "; different:", stat["rec_cell_diff"] or "none")
out.w("classification cell's result word = block result word:", stat["class_word_equal"], "; different:",
      stat["class_word_diff"] or "none")
out.w("'(AUDIT line N)' references equal to the field line:", stat["lineref_ok"], "; different:",
      stat["lineref_bad"] or "none")
out.w("cells without a field or a line reference:", stat["lineref_missing"] or "none")
out.w("cell openings found in the field text (raw):", stat["open_ok"], "; only after removing kept draft wording:",
      len(stat["open_draft"]), stat["open_draft"] or "", "; not found:", stat["open_bad"] or "none")
out.w("status by result:")
for (res, st), ids in sorted(stat["status"].items()):
    out.w("  ", res, "|", st, "|", len(ids))
reg_res = {"ISSUE": 0, "UNKNOWN / NOT ESTABLISHED": 0}
reg_part = {p: {"ISSUE": 0, "UNKNOWN / NOT ESTABLISHED": 0} for p in lib.PARTS}
for c, ln in reg:
    w = lib.RESULT_RE.match(c[10]).group(1)
    reg_res[w] += 1
    reg_part[lib.part_of(c[0])][w] += 1
out.w("register rows by classification word:", reg_res)
out.w("register rows by part (ISSUE/UNKNOWN):",
      ", ".join("%s %d/%d" % (p, reg_part[p]["ISSUE"], reg_part[p]["UNKNOWN / NOT ESTABLISHED"]) for p in lib.PARTS))
out.w("")
out.w("## G. Register A11 header lines")
hs, he = lib.section_range(R, "## A11 ")
for i in range(hs, he):
    if R[i].startswith("**Entries:**") or R[i].startswith("**Source:**"):
        out.w("line", i + 1, ":", R[i][:400] + (" ..." if len(R[i]) > 400 else ""))
cs, ce = lib.section_range(R, "### A11 counts")
for i in range(cs, ce):
    if R[i].startswith("|"):
        out.w("counts line", i + 1, ":", R[i][:300])
out.w("")
out.w("## H. Verdict per register row: ID | register line | verdict")
for v in verdicts:
    out.w(v[0], "|", v[1], "|", v[2])
out.close()
print("blocks", len(recs), "rows", len(rows), "register", len(reg))
