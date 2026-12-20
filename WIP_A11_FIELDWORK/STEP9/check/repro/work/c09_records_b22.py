"""C09: records observations, batch B22 and AUDIT 15.4.

Reads: the AUDIT at 35a0516 (13.2, the quotation of RESOLUTION section 10; 15.4 rows 1 to 18); the Open Issues
Register at 35a0516 (A11 discussion note, summary rows and entries A11-62 to A11-83); the Topic Completion Register
at 35a0516 (lines naming section E); provenance (inputs/provenance/step8/b22/, pinned): the B22 sheet (Revision 1),
Rama's answers, the read-back and Rama's confirmation.
Writes raw/C09_records_b22.txt.

Reading rules:
- Sheet items: lines "A<n> - ", "B<n> - ", "B8 to B20 - ", "C<n> - ", "F<n> - " and the section headings D and E;
  each item's control field is the text after "Record IDs covered by this answer:" (or "Record IDs covered (no
  answer):") up to the next blank line or "Answer", joined.
- Rama's answers: lines "- <item>: <answer>" in his answers file, and his section paragraphs for D and E.
- OIR entries: the summary row's second cell names the B22 item ("batch B22, item <x>", "items B8 to B20", "section
  D", "item F1", "item F2") and its records ("records: ..."); the entry's Status field is compared with "OPEN (Rama
  answered OPEN, 19-Dec-2026)".
- The OIR "records:" text and the sheet's control field are compared after whitespace normalisation.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C09_records_b22.txt")
P = lib.INPUTS + "/provenance/step8/b22/"
SHEET = P + "A11_STEP8_BATCH_B22_SHEET_FOR_RAMA_REV1_2026-12-19.txt"
ANS = P + "rama/REPLY_TO_CLAUDE_A11_STEP8_B22_RAMA_ANSWERS_2026-12-19.txt"
RB = P + "A11_STEP8_BATCH_B22_READBACK_FOR_RAMA_2026-12-19.txt"
CONF = P + "rama/REPLY_TO_CLAUDE_A11_STEP8_B22_READBACK_CONFIRMED_2026-12-19.txt"


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read().split("\n")


out.w("# C09 records observations, B22 and AUDIT 15.4 (AUDIT and registers at 35a0516; B22 provenance pinned)")
for p in (SHEET, ANS, RB, CONF):
    with open(p, "rb") as f:
        out.w("provenance read:", p.replace(lib.INPUTS + "/", "inputs/"), lib.sha256(f.read())[:8])

# ---------------------------------------------------------------- A. sheet items and control fields
S = read(SHEET)
items = []
cur = None
i = 0
while i < len(S):
    ln = S[i]
    m = re.match(r"^(A\d|B\d+|B8 to B20|C\d|F\d) - (.*)$", ln)
    md = re.match(r"^SECTION ([DE]) - (.*)$", ln)
    if m:
        cur = {"item": m.group(1), "title": m.group(2), "line": i + 1, "ctrl": None}
        items.append(cur)
    elif md:
        cur = {"item": md.group(1), "title": md.group(2), "line": i + 1, "ctrl": None}
        items.append(cur)
    mc = re.match(r"^\s+Record IDs covered(?: by this answer| \(no answer\)): (.*)$", ln)
    if mc and cur is not None:
        txt = [mc.group(1)]
        j = i + 1
        while j < len(S) and S[j].strip() and not S[j].strip().startswith("Answer"):
            txt.append(S[j].strip())
            j += 1
        cur["ctrl"] = lib.norm_ws(" ".join(txt))
    i += 1
out.w("")
out.w("## A. B22 sheet items (sheet line | item | control field)")
for it in items:
    out.w(it["line"], "|", it["item"], "|", (it["ctrl"] or "-")[:150])
out.w("items:", len(items))

# ---------------------------------------------------------------- B. Rama's answers, read-back, confirmation
R = read(ANS)
ans = {}
for k, ln in enumerate(R):
    m = re.match(r"^- (A\d|B\d|B8 to B20|C\d|F\d): (.*)$", ln.strip())
    if m:
        ans[m.group(1)] = (k + 1, m.group(2))
for k, ln in enumerate(R):
    if ln.startswith("3. SECTION D"):
        nxt = [x for x in R[k + 1:k + 4] if x.strip()]
        ans["D"] = (k + 1, nxt[0].strip() if nxt else "?")
    if ln.startswith("4. SECTION E"):
        nxt = [x for x in R[k + 1:k + 4] if x.strip()]
        ans["E"] = (k + 1, " ".join(x.strip() for x in nxt[:2]))
out.w("")
out.w("## B. Rama's answers file (line | item | answer as written)")
for it in items:
    a = ans.get(it["item"])
    out.w(it["item"], "|", a[0] if a else "-", "|", a[1][:120] if a else "NOT FOUND")
openall = all(ans.get(it["item"], (0, ""))[1].startswith("OPEN") for it in items if it["item"] not in ("D", "E"))
out.w("every answerable item except D and E answered starting 'OPEN':", openall)
out.w("D answer starts 'Please record OPEN':", ans.get("D", (0, ""))[1].startswith("Please record OPEN"))
out.w("E answer starts 'No answer is required':", ans.get("E", (0, ""))[1].startswith("No answer is required"))
RBL = read(RB)
pi = [k for k, x in enumerate(RBL) if x.startswith("So, per item (sheet order):")]
out.w("read-back 'So, per item' block at line:", pi[0] + 1 if pi else "NOT FOUND")
if pi:
    for x in RBL[pi[0] + 1:pi[0] + 14]:
        if x.strip():
            out.w("   ", x.strip()[:150])
C = read(CONF)
out.w("confirmation file says 'Confirmed as written.':", any(x.strip() == "Confirmed as written." for x in C))

# ---------------------------------------------------------------- C. OIR entries A11-62 to A11-83
O = lib.show_lines(lib.OIR)
summ, ents = lib.parse_oir_a11(O)
out.w("")
out.w("## C. Open Issues Register entries A11-62 to A11-83 (35a0516)")
out.w("entry | summary line | B22 item named | records equal to the sheet's control field | Status begins 'OPEN (Rama"
      " answered OPEN, 19-Dec-2026)' | Status (first 110 characters)")
emap = {}
probs = []
for n in range(62, 84):
    eid = "A11-%02d" % n
    s = summ.get(eid)
    e = ents.get(eid)
    if not s or not e:
        probs.append((eid, "missing summary row or entry"))
        out.w(eid, "| MISSING")
        continue
    c1 = s[0][1]
    m = (re.search(r"batch B22, item ([A-F]\d+)", c1) or re.search(r"batch B22, (items B8 to B20)", c1)
         or re.search(r"batch B22, (section D)", c1))
    item = m.group(1) if m else "?"
    item = {"items B8 to B20": "B8 to B20", "section D": "D"}.get(item, item)
    emap[item] = eid
    rm = re.search(r"records: (.*)$", c1)
    rec = lib.norm_ws(rm.group(1)) if rm else ""
    sheet = [it for it in items if it["item"] == item]
    ctrl = sheet[0]["ctrl"] if sheet else None
    req = (ctrl == rec)
    st = e["fields"].get("Status", (None, ""))
    stok = st[1].startswith("OPEN (Rama answered OPEN, 19-Dec-2026)")
    sst = s[0][3].startswith("OPEN (Rama answered OPEN, 19-Dec-2026)")
    if not (req and stok and sst):
        probs.append((eid, item, "records equal %s, entry Status %s, summary status %s" % (req, stok, sst)))
    out.w(eid, "|", s[1], "|", item, "|", req, "|", stok, "(summary: %s)" % sst, "|", st[1][:110])
    if not req:
        out.w("      OIR records :", rec[:200])
        out.w("      sheet ctrl  :", (ctrl or "-")[:200])
out.w("items with an entry:", len(emap), "| problems:", probs or "none")
answerable = [it["item"] for it in items if it["item"] != "E"]
out.w("answerable sheet items without an entry:", [x for x in answerable if x not in emap] or "none")
out.w("entries naming an item the sheet does not have:", [k for k in emap if k not in answerable] or "none")

# ---------------------------------------------------------------- D. RESOLUTION section 10 items -> A1 to A7
A = lib.show_lines(lib.AUDIT)
s132, e132 = lib.section_range(A, "### 13.2 ")
out.w("")
out.w("## D. RESOLUTION section 10 items (AUDIT 13.2) against items A1 to A7 and their entries")
r10 = lib.find_line(A, "#### RESOLUTION section 10", s132, e132)
for k in range(r10, e132):
    m = re.match(r"^> (\d)\. (.*)$", A[k])
    if m:
        n = m.group(1)
        it = "A" + n
        eid = emap.get(it, "-")
        cite = ""
        if eid != "-":
            cm = re.search(r"RESOLUTION section 10, item (\d)", summ[eid][0][1])
            cite = cm.group(1) if cm else "?"
        out.w("item", n, "| AUDIT line", k + 1, "| sheet item", it if any(x["item"] == it for x in items) else "none",
              "| entry", eid, "| entry cites RESOLUTION 10 item", cite or "-", "|", m.group(2)[:90])

# ---------------------------------------------------------------- E. AUDIT 15.4 rows
s154, e154 = lib.section_range(A, "### 15.4 ")
out.w("")
out.w("## E. AUDIT 15.4 rows (lines %d-%d): row | line | kind | status (first 120 characters) | B22 section | entry"
      % (s154 + 1, e154))
rows = [(ln, c) for ln, c in lib.table_rows(A, s154, e154) if c and c[0].isdigit()]
for ln, c in rows:
    r = int(c[0])
    sec = "C%d" % r if r <= 4 else ("D" if r in (5, 6, 7, 8, 9, 16, 17) else "E")
    eid = emap.get(sec, "- (no entry: section E, no answer)" if sec == "E" else "MISSING")
    out.w(r, "|", ln, "|", c[1], "|", c[-1][:120], "|", sec, "|", eid)
out.w("rows:", len(rows))
r14 = [c[-1] for ln, c in rows if int(c[0]) <= 4]
out.w("rows 1 to 4: every status says 'not approved by Rama':", all("not approved by Rama" in x for x in r14))
r5 = [c[-1] for ln, c in rows if int(c[0]) > 4]
out.w("rows 5 to 18: every status is 'open':", all(x.strip() == "open" for x in r5))
o_a11 = lib.section_range(O, "## A11 ")
hits = []
for k in range(o_a11[0], o_a11[1]):
    for mm in re.finditer(r"15\.4 rows? ([0-9 ,and]+)", O[k]):
        nums = [int(x) for x in re.findall(r"\d+", mm.group(1))]
        if any(x in (10, 11, 12, 13, 14, 15, 18) for x in nums):
            hits.append((k + 1, mm.group(0)[:60]))
out.w("OIR A11 lines naming 15.4 rows 10 to 15 or 18 (line, words):", hits or "none")
for reg, path in (("OIR", lib.OIR), ("TCR", lib.TCR)):
    L = lib.show_lines(path)
    for k, x in enumerate(L):
        for mm in re.finditer(r"section E \(AUDIT 15\.4 rows 10 to 15 and 18\)[^.;]*", x):
            out.w(reg, "line", k + 1, "|", mm.group(0)[:160])
        for mm in re.finditer(r"rows 10 to 15 and 18 shown, no answer required, within D-55 \(3\)", x):
            out.w(reg, "line", k + 1, "|", mm.group(0)[:160])
out.close()
print("items", len(items), "entries", len(emap), "problems", len(probs), "15.4 rows", len(rows))
