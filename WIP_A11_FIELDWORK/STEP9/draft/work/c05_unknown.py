"""C05: UNKNOWN / NOT ESTABLISHED.

Reads (git show 35a0516): the AUDIT (the 14 UNKNOWN blocks; section 2.3; the parts' sections n.2.2), the STUDY
(section 17), the Audit Findings Register A11 rows of the 14. Writes raw/C05_unknown.txt.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C05_unknown.txt")
A = lib.show_lines(lib.AUDIT)
S = lib.show_lines(lib.STUDY)
recs = lib.parse_audit_records(A)
block_ids = {r["id"] for r in recs}
# MATCH rows in n.4 (as in C01)
match_rows = set()
for part in lib.PARTS:
    s, e = lib.section_range(A, "### %d.4 " % lib.PART_SECTION[part])
    for i in range(s, e):
        c = lib.split_row(A[i])
        if c and re.fullmatch(lib.ID_RE, c[0]):
            match_rows.add(c[0])
all_ids = block_ids | match_rows

# ---- A. the 14 ----
R = lib.show_lines(lib.AFR)
fs_, fe_ = lib.section_range(R, "### A11 findings")
reg = {}
for i in range(fs_, fe_):
    c = lib.split_row(R[i])
    if c and re.fullmatch(lib.ID_RE, c[0]):
        reg[c[0]] = (c, i + 1)
unk = [r for r in recs if r["result"] == "UNKNOWN / NOT ESTABLISHED"]
out.w("# C05 UNKNOWN / NOT ESTABLISHED")
out.w("## A. The 14 UNKNOWN blocks: ID | heading line | result line | register line | treatment cell | status cell")
ok14 = 0
for r in unk:
    c, ln = reg[r["id"]]
    good = (c[13] == "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)" and
            c[14] == "UNKNOWN / NOT ESTABLISHED (no treatment)" and c[10].startswith("UNKNOWN / NOT ESTABLISHED"))
    ok14 += good
    out.w(r["id"], "|", r["line"], "|", r["fields"]["Result and classification"][0], "|", ln, "|", c[13], "|", c[14],
          "|", "OK" if good else "DIFFERENT")
out.w("blocks:", len(unk), "; register rows as expected:", ok14)

# ---- B. STUDY 17 items and AUDIT 2.3 ----
s17, e17 = lib.section_range(S, "## 17. ")
su = {}
for i in range(s17, e17):
    m = re.match(r"^- \*\*(A11-U-\d\d)\*\* — (.*)$", S[i])
    if m:
        su[m.group(1)] = (i + 1, m.group(2))
s23, e23 = lib.section_range(A, "### 2.3 ")
du = {}
for i in range(s23, e23):
    c = lib.split_row(A[i])
    if c and re.fullmatch(r"D-U-\d\d", c[0]):
        mu = re.match(r"(A11-U-\d\d)", c[2])
        du[c[0]] = (i + 1, mu.group(1) if mu else None, c[1], c[3], c[4])
out.w("")
out.w("## B. STUDY section 17 items (lines %d-%d): %d; AUDIT 2.3 keys: %d" % (s17 + 1, e17, len(su), len(du)))
out.w("STUDY item | STUDY line | AUDIT key | 2.3 line | part and place | records named | records not found as"
      " AUDIT records | disposition (start)")
traced = 0
for uid in sorted(su):
    keys = [k for k, v in du.items() if v[1] == uid]
    if not keys:
        out.w(uid, "|", su[uid][0], "| NO AUDIT 2.3 KEY")
        continue
    k = keys[0]
    ln, _, place, disp, recs_cell = du[k]
    ids = re.findall(lib.ID_RE, recs_cell)
    missing = [x for x in ids if x not in all_ids]
    traced += 1
    out.w(uid, "|", su[uid][0], "|", k, "|", ln, "|", place, "|", ", ".join(ids) or recs_cell[:60], "|",
          missing or "none", "|", disp[:110])
out.w("STUDY items traced to an AUDIT 2.3 key:", traced, "of", len(su), "; 2.3 keys not tied to a STUDY item:",
      sorted(k for k, v in du.items() if v[1] not in su) or "none")

# ---- C. STUDY 17 map of the parts' items against the parts' n.2.2 lists ----
mp = []
for i in range(s17, e17):
    c = lib.split_row(S[i])
    if not c or c[0] in ("List", "---") or set(c[0]) <= set("-"):
        continue
    lst, items = c[0], c[1]
    if lst == "P2-S207":
        mp.append(("P2-S207", "", re.findall(r"U-\d\d", items), i + 1))
        continue
    if lst.startswith("P3-S112"):
        for m in re.finditer(r"S(\d+) (U-\d\d(?: and U-\d\d)?)", items):
            mp.append(("P3-S%s" % m.group(1), "", re.findall(r"U-\d\d", m.group(2)), i + 1))
        continue
    if lst.startswith("P4-S135"):
        m = re.search(r"S135 (U-\d\d)", items)
        mp.append(("P4-S135", "", [m.group(1)], i + 1))
        items = items[m.end():]
        stmt = "P4-S185"
    else:
        stmt = lst
    for m in re.finditer(r"\(([a-z]|\d+)\)(?: to \(([a-z])\))? (U-\d\d(?: and U-\d\d)?)", items):
        lo, hi = m.group(1), m.group(2)
        letters = [lo] if not hi else [chr(x) for x in range(ord(lo), ord(hi) + 1)]
        for L in letters:
            mp.append((stmt, "(%s)" % L, re.findall(r"U-\d\d", m.group(3)), i + 1))
out.w("")
out.w("## C. STUDY section 17 map: part items: %d" % len(mp))
PART_OF_STMT = {"P1": "AU1", "P2": "AU2", "P3": "AU3", "P4": "AU4", "P5": "AU5", "P6": "AU6", "P7": "AU7"}
DEFAULT_STMT = {"AU1": "P1-S158", "AU2": "P2-S206", "AU4": "P4-S185", "AU5": "P5-S117", "AU6": "P6-S137",
                "AU7": "P7-S116", "AU3": None}
part_rows = {}
for part in lib.PARTS:
    sec = lib.PART_SECTION[part]
    s, e = lib.section_range(A, "#### %d.2.2 " % sec)
    stmt = DEFAULT_STMT[part]
    rows = {}
    for i in range(s, e):
        c = lib.split_row(A[i])
        if not c or set(c[0]) <= set("-: ") or c[0] in ("Item", "H34 item", "H34 statement") or \
                c[0].startswith("P1-S158 item") or c[0].startswith("H34 item (P2"):
            continue
        f = c[0]
        f = re.sub(r"^H34 ", "", f)
        m = re.match(r"^(P\d-S\d+)\s*(\(([a-z0-9]+)\)(?: to \(([a-z0-9]+)\))?)?", f)
        if m:
            stmt = m.group(1)
            if m.group(2):
                lo, hi = m.group(3), m.group(4)
                if hi:
                    if lo.isdigit():
                        keys = ["(%d)" % x for x in range(int(lo), int(hi) + 1)]
                    else:
                        keys = ["(%s)" % chr(x) for x in range(ord(lo), ord(hi) + 1)]
                else:
                    keys = ["(%s)" % lo]
            else:
                keys = [""]
        else:
            m2 = re.match(r"^\(([a-z0-9]+)\)", f)
            if not m2:
                continue
            keys = ["(%s)" % m2.group(1)]
        result = " | ".join(c[1:])
        for k in keys:
            rows[(stmt, k)] = (i + 1, result)
    part_rows[part] = rows
found = 0
notfound = []
for stmt, k, us, sl in mp:
    part = PART_OF_STMT[stmt[:2]]
    hit = part_rows[part].get((stmt, k))
    if hit:
        found += 1
        res = hit[1]
        kept = "UNKNOWN / NOT ESTABLISHED" in res
        rec = re.findall(lib.ID_RE, res)
        out.w(stmt, k, "| U:", ",".join(us), "| STUDY line", sl, "| AUDIT", part, "line", hit[0], "|",
              "UNKNOWN kept" if kept else "other disposition: " + res[:80], "| records:", ", ".join(rec) or "-")
    else:
        notfound.append((stmt, k))
        out.w(stmt, k, "| U:", ",".join(us), "| STUDY line", sl, "| NOT FOUND in", part, "n.2.2")
out.w("part items traced to a row of their part's n.2.2 list:", found, "of", len(mp), "; not found:",
      notfound or "none")
for part in lib.PARTS:
    n = sum(1 for (stmt, k, us, sl) in mp if PART_OF_STMT[stmt[:2]] == part)
    out.w("  ", part, "STUDY map items", n, "; n.2.2 rows read (keyed)", len(part_rows[part]))

# ---- D. AUDIT 2.3 part-level table: "Table rows in that subsection" against a count of the table data rows ----
out.w("")
out.w("## D. AUDIT 2.3 part-level table ('Table rows in that subsection') against the data rows counted in n.2.2")
out.w("(a data row: a line starting '|' that is neither a separator row nor the header row just above one)")
stated = {}
for i in range(s23, e23):
    c = lib.split_row(A[i])
    if c and c[0] in lib.PARTS and len(c) >= 3 and c[2].isdigit():
        stated[c[0]] = (int(c[2]), i + 1)
d_eq = 0
for part in lib.PARTS:
    sec = lib.PART_SECTION[part]
    s, e = lib.section_range(A, "#### %d.2.2 " % sec)
    data = 0
    tables = 0
    for i in range(s, e):
        if not A[i].lstrip().startswith("|"):
            continue
        c = lib.split_row(A[i])
        if all(set(x) <= set("-: ") for x in c):
            tables += 1
            continue
        nxt = lib.split_row(A[i + 1]) if i + 1 < e and A[i + 1].lstrip().startswith("|") else None
        if nxt and all(set(x) <= set("-: ") for x in nxt):
            continue
        data += 1
    st = stated.get(part, (None, None))
    eq = st[0] == data
    d_eq += eq
    out.w(part, "| n.2.2 lines %d-%d | tables %d | data rows counted %d | stated %s (2.3 line %s) | %s" %
          (s + 1, e, tables, data, st[0], st[1], "EQUAL" if eq else "DIFFERENT"))
out.w("parts equal:", d_eq, "of", len(lib.PARTS))
out.close()
print("done", traced, found, len(mp))
