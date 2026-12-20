"""C06: STUDY refined by the AUDIT.

Reads (git show 35a0516): the AUDIT (section 2.1 table, column A; section 2.2 table, the 197 points; each part's
n.2.1 table; section 13.2, records observations, and its quotation of RESOLUTION section 10), and the git history of
the STUDY and its nine evidence files.
Writes raw/C06_study_refined.txt.

Reading rules (stated so that the checker can judge them):
- 2.2 data row: a table row of section 2.2 that is neither the header nor a separator; the key is its first cell.
- The disposition cell of 2.2 is split into part entries at ";;" (AUDIT 2.2 opening text, line 188); each entry
  starts "AU<k>: ".
- Disposition words: CONFIRMED, NARROWED, EXTENDED, CORRECTED, in capitals, as whole words. A word inside
  parentheses (any depth) or inside «...» or "..." is not counted (such words name another part's or check's
  verdict, for example "(AU4; CONFIRMED by the AU4 check ...)"). The opening word is the first disposition word
  of the entry if the entry text starts with it.
- The part's own row: the n.2.1 data row whose first cell starts with the key. The 2.2 cell "quotes, shortened where
  it ends in '…', the cell of the part's own row" (line 188): compared after whitespace normalisation, as equal, or
  as a prefix where the 2.2 text ends in "…" (the "…" removed).
- Record IDs: every A11 record ID (FP, RQ, SB, XF, GT, SH, LC) in a cell; each is looked up among the AUDIT record
  blocks and the n.4 MATCH table rows (lib.audit_ids).
- 13.2 rows: table rows (with or without the "> " quotation prefix) inside each "#### Part AU<k>" block, with the
  sub-block named by the last line before them that starts "The draft's" or "The check's"; a row is listed when it
  names a STUDY statement (P<n>-S<nnn>, P<n>-M<nn>, P<n>-AP<nn>, P<n> AP-<nn>), an evidence file of the STUDY
  (EV-P<n>) or the word STUDY.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C06_study_refined.txt")
A = lib.show_lines(lib.AUDIT)
recs = lib.parse_audit_records(A)
ids = lib.audit_ids(A, recs)
WORDS = ["CONFIRMED", "NARROWED", "EXTENDED", "CORRECTED"]
WRE = re.compile(r"\b(" + "|".join(WORDS) + r")\b")
IDRE = re.compile(lib.ID_RE)


def outside(s):
    """The text with parenthesised parts (any depth), «...» and "..." quotations removed."""
    res = []
    depth = 0
    guil = 0
    inq = False
    for ch in s:
        if ch == "(" and not inq:
            depth += 1
            continue
        if ch == ")" and depth and not inq:
            depth -= 1
            continue
        if ch == "«":
            guil += 1
            continue
        if ch == "»" and guil:
            guil -= 1
            continue
        if ch == '"' and not depth and not guil:
            inq = not inq
            continue
        if depth == 0 and guil == 0 and not inq:
            res.append(ch)
    return "".join(res)


def words_in(s):
    found = []
    for m in WRE.finditer(outside(s)):
        if m.group(1) not in found:
            found.append(m.group(1))
    return found


# ---------------------------------------------------------------- A. section 2.1, column A
s21, e21 = lib.section_range(A, "### 2.1 ")
colA = {}
for ln, c in lib.table_rows(A, s21, e21):
    m = re.match(r"(AU\d) \(section", c[0])
    if m:
        colA[m.group(1)] = int(c[1])
    elif c[0].startswith("Keys (each once)"):
        colA["total"] = int(c[1])
out.w("# C06 STUDY refined by the AUDIT (AUDIT at 35a0516)")
out.w("")
out.w("## A. AUDIT 2.1 column A (points for the AUDIT), by part, lines %d-%d:" % (s21 + 1, e21), colA)

# ---------------------------------------------------------------- B. section 2.2 rows
s22, e22 = lib.section_range(A, "### 2.2 ")
rows = lib.table_rows(A, s22, e22)
out.w("")
out.w("## B. AUDIT 2.2 data rows (lines %d-%d): %d" % (s22 + 1, e22, len(rows)))
keys = [c[0] for ln, c in rows]
expected = ["A-%03d" % i for i in range(1, 198)]
out.w("keys equal A-001 to A-197 in order, each once:", keys == expected)
dups = sorted(set(k for k in keys if keys.count(k) > 1))
out.w("duplicated keys:", dups or "none")
out.w("cells per row (distinct counts):", sorted(set(len(c) for ln, c in rows)))

# part rows n.2.1
part_rows = {}
for part in lib.PARTS:
    sec = lib.PART_SECTION[part]
    rng = lib.section_range(A, "#### %d.2.1 " % sec)
    for ln, c in lib.table_rows(A, rng[0], rng[1]):
        m = re.match(r"(A-\d{3})\b", c[0])
        if m:
            part_rows.setdefault(m.group(1), []).append((part, ln, c))

per_part = {p: 0 for p in lib.PARTS}
cat_count = {"single": 0, "combined": 0, "none": 0}
combo_count = {}
open_count = {}
word_rows = {w: [] for w in WORDS}
problems = []
explained = []
pipe_rows = []
table = []
for ln, c in rows:
    key, place, manifest, disp, reccell = c[0], c[1], c[2], c[3], c[4]
    pm = re.match(r"(AU\d), (\d+\.2\.1)$", place)
    part = pm.group(1) if pm else "?"
    if part in per_part:
        per_part[part] += 1
    entries = [x.strip() for x in disp.split(";;")]
    if len(entries) != 1:
        problems.append((key, ln, "more than one part entry in the disposition cell: %d" % len(entries)))
    em = re.match(r"(AU\d): (.*)$", entries[0])
    if not em or em.group(1) != part:
        problems.append((key, ln, "disposition entry does not start with the part of the place cell"))
        text = entries[0]
    else:
        text = em.group(2)
    found = words_in(text)
    om = re.match(r"(?:\*\*)?(" + "|".join(WORDS) + r")\b", text)
    opening = om.group(1) if om else None
    if len(found) == 1:
        cat = "single"
    elif len(found) > 1:
        cat = "combined"
    else:
        cat = "none"
    cat_count[cat] += 1
    if cat == "combined":
        combo_count["+".join(found)] = combo_count.get("+".join(found), 0) + 1
    open_count[opening or "(no opening word)"] = open_count.get(opening or "(no opening word)", 0) + 1
    for w in found:
        word_rows[w].append(key)
    rids = IDRE.findall(reccell)
    rids_u = []
    for r in rids:
        if r not in rids_u:
            rids_u.append(r)
    missing = [r for r in rids_u if r not in ids]
    if missing:
        problems.append((key, ln, "record ID(s) in the 2.2 record cell not found in the AUDIT: %s" % missing))
    if not rids_u:
        recnote = reccell
    else:
        recnote = ", ".join("%s=%s" % (r, (ids[r]["result"] if r in ids else "NOT FOUND"))
                            for r in rids_u)
    # the part's own row
    pr = part_rows.get(key, [])
    own = "NOT FOUND"
    rec_eq = "n/a"
    if len(pr) == 1:
        p2, ln2, c2 = pr[0]
        # a part row with more than four cells has an unescaped "|" inside its disposition text (in a code span):
        # the disposition is then cells 3 to the last but one, joined again with "|"; the record cell is the last
        own_disp_raw = "|".join(c2[2:-1]) if len(c2) > 4 else (c2[2] if len(c2) > 2 else "")
        own_disp = lib.norm_ws(own_disp_raw)
        own_rec = c2[-1] if len(c2) >= 4 else ""
        if len(c2) > 4:
            pipe_rows.append((key, ln2, len(c2)))
        t = lib.norm_ws(text)
        if t == own_disp:
            own = "EQUAL (line %d)" % ln2
        elif t.endswith("…") and own_disp.startswith(t[:-1].rstrip()):
            own = "PREFIX, 2.2 shortened with '…' (line %d)" % ln2
        elif own_disp.startswith(t):
            own = "PREFIX WITHOUT '…' (line %d)" % ln2
            problems.append((key, ln, "2.2 disposition is a shortened quote of the part's own row (line %d) without"
                             " the '…' marker" % ln2))
        else:
            own = "DIFFERS (line %d)" % ln2
            problems.append((key, ln, "2.2 disposition differs from the part's own row, line %d" % ln2))
        own_ids = []
        for r in IDRE.findall(own_rec):
            if r not in own_ids:
                own_ids.append(r)
        extra = [r for r in rids_u if r not in own_ids]
        lost = [r for r in own_ids if r not in rids_u]
        named = set(IDRE.findall(own_disp_raw))
        if not extra and not lost:
            rec_eq = "EQUAL"
        elif not lost and all(r in named for r in extra):
            rec_eq = "2.2 ADDS %s, each named in the part row's disposition cell" % extra
            explained.append((key, ln, ln2, extra))
        else:
            rec_eq = "DIFFERS: part row %s" % own_ids
            problems.append((key, ln, "record IDs differ from the part's own row (line %d): 2.2 %s, part %s"
                             % (ln2, rids_u, own_ids)))
    else:
        problems.append((key, ln, "part's own row found %d times" % len(pr)))
    phrase = text if len(text) <= 90 else text[:90] + "..."
    table.append((key, ln, part, cat, "+".join(found) or "-", opening or "-", own, rec_eq, recnote, phrase))

out.w("")
out.w("## C. Keys per part: counted in 2.2 against 2.1 column A")
okA = True
for p in lib.PARTS:
    eq = per_part[p] == colA.get(p)
    okA = okA and eq
    out.w(p, per_part[p], "/", colA.get(p), "EQUAL" if eq else "DIFFERS")
out.w("total", sum(per_part.values()), "/", colA.get("total"),
      "EQUAL" if sum(per_part.values()) == colA.get("total") else "DIFFERS")

out.w("")
out.w("## D. Disposition words per key (outside parentheses and quotations)")
out.w("keys with exactly one disposition word:", cat_count["single"])
out.w("keys with more than one disposition word (combined):", cat_count["combined"])
for k in sorted(combo_count):
    out.w("   ", k, combo_count[k])
out.w("keys with none of the four words:", cat_count["none"])
out.w("opening word of the entry:", ", ".join("%s %d" % (k, open_count[k]) for k in sorted(open_count)))
for w in WORDS:
    out.w("keys carrying %s (%d):" % (w, len(word_rows[w])), ", ".join(word_rows[w]))

# ---------------------------------------------------------------- D2. the AUDIT's own kind rule (14.3)
# AUDIT 14.3 (line 12779): "the kind is the first of these words found in the entry, in this order: disposition in
# AU<k>, cited only, not applicable, reference only, stays as recorded, allocation note, OPEN FOR RAMA, CORRECTED,
# EXTENDED, NARROWED, CONFIRMED, pointer, read in full, answered, then a record outcome"; corrected at CC-029: an entry
# whose words "cited only" describe how another record or item is cited ("cited only by", "FH-37 cited only", "cited
# only for") is counted by its own outcome. Applied here, case as written, to (i) the 2.2 entry text and (ii) the
# part's own row's full disposition cell.
ORDER = [("disposition in AU<k>", r"disposition in AU\d"),
         ("cited only", r"(?<![A-Z]{2}-\d\d )(?<![A-Z]{2}-\d\d, )cited only(?! by| for)"),
         ("not applicable", r"not applicable"), ("reference only", r"reference only"),
         ("stays as recorded", r"stays as recorded"), ("allocation note", r"allocation note"),
         ("OPEN FOR RAMA", r"OPEN FOR RAMA"), ("CORRECTED", r"CORRECTED"), ("EXTENDED", r"EXTENDED"),
         ("NARROWED", r"NARROWED"), ("CONFIRMED", r"CONFIRMED"), ("pointer", r"pointer"),
         ("read in full", r"read in full"), ("answered", r"answered")]


def kind143(t):
    for name, pat in ORDER:
        if re.search(pat, t):
            return name
    return "record outcome or other"


s143, e143 = lib.section_range(A, "### 14.3 ")
stated143 = None
for ln143, c in lib.table_rows(A, s143, e143):
    if c[0].startswith("A (points"):
        stated143 = (ln143, c[3])
kinds_22 = {}
kinds_own = {}
kind_rows = []
for ln, c in rows:
    key = c[0]
    em = re.match(r"(AU\d): (.*)$", c[3].split(";;")[0].strip())
    t22 = em.group(2) if em else c[3]
    k1 = kind143(t22)
    kinds_22[k1] = kinds_22.get(k1, 0) + 1
    pr = part_rows.get(key, [])
    k2 = kind143("|".join(pr[0][2][2:-1]) if len(pr[0][2]) > 4 else pr[0][2][2]) if len(pr) == 1 else "NOT FOUND"
    kinds_own[k2] = kinds_own.get(k2, 0) + 1
    if k1 != k2 or k1 not in ("CONFIRMED", "EXTENDED", "NARROWED", "CORRECTED"):
        kind_rows.append((key, ln, k1, k2))
out.w("")
out.w("## D2. Outcome kind per key by the AUDIT's own 14.3 rule (first word found, in the 14.3 order)")
out.w("14.3 row A as stated (line %s): %s" % (stated143[0] if stated143 else "?", stated143[1] if stated143 else "?"))
out.w("counted on the 2.2 entry texts:", "; ".join("%s %d" % (k, v) for k, v in
                                                   sorted(kinds_22.items(), key=lambda x: (-x[1], x[0]))))
out.w("counted on the parts' own rows (full disposition cells):",
      "; ".join("%s %d" % (k, v) for k, v in sorted(kinds_own.items(), key=lambda x: (-x[1], x[0]))))
out.w("keys whose kind is not one of the four words, or differs between the 2.2 text and the part's own row"
      " (key | 2.2 line | kind on 2.2 | kind on the part's own row):")
for kr in kind_rows:
    out.w("   ", " | ".join(str(x) for x in kr))
out.w("every key has exactly one kind on each reading: True (one row per key; kind143 returns one value)")

# ---------------------------------------------------------------- D3. opening word per part (parts' own rows)
out.w("")
out.w("## D3. Opening disposition word of the part's own row (its Disposition cell), per part")
alltot = {}
for p in lib.PARTS:
    cnt = {}
    for key, lst in part_rows.items():
        for (pp, ln2, c2) in lst:
            if pp != p:
                continue
            om = re.match(r"(?:\*\*)?(" + "|".join(WORDS) + r")\b", c2[2])
            k = om.group(1) if om else "(none)"
            cnt[k] = cnt.get(k, 0) + 1
            alltot[k] = alltot.get(k, 0) + 1
    out.w(p, "; ".join("%s %d" % (k, cnt[k]) for k in sorted(cnt)), "| total", sum(cnt.values()))
out.w("all parts:", "; ".join("%s %d" % (k, alltot[k]) for k in sorted(alltot)), "| total", sum(alltot.values()))
for label, pat in [("AU4 8.2.1 count line", "Count: 44 lines, 44 dispositions"),
                   ("AU4 8.6 row A", "| A (points for the AUDIT, STUDY section 18) | 44 |"),
                   ("AU3 7.6 row A", "| A points for the AUDIT (P3-AP01 to P3-AP29) |"),
                   ("AU7 11.6 row A", "| Slice section A (points) |")]:
    fl = lib.find_line(A, pat)
    out.w("stated,", label, "(line %s):" % fl, (A[fl - 1][:200] + " ...") if fl else "NOT FOUND")

out.w("")
out.w("## E. Per key: key | 2.2 line | part | category | words | opening word | 2.2 cell against the part's own"
      " row | record IDs against the part's own row | record(s) with their AUDIT result | disposition text (first"
      " 90 characters)")
for t in table:
    out.w(" | ".join(str(x) for x in t))

out.w("")
out.w("## F. Problems found in B to E:", len(problems))
for p in problems:
    out.w("   ", p)
out.w("record cells where 2.2 names more records than the part row's Record(s) cell, every added ID being named in"
      " the part row's own disposition cell (key | 2.2 line | part row line | added IDs):", len(explained))
for x in explained:
    out.w("   ", " | ".join(str(y) for y in x))
srec = set()
for t in table:
    for r in IDRE.findall(t[8]):
        srec.add(r)
out.w("distinct record IDs named in the 2.2 record cells:", len(srec), "; all found in the AUDIT:",
      all(r in ids for r in srec))
nore = [t[0] for t in table if not IDRE.findall(t[8])]
out.w("keys whose 2.2 record cell names no record ID:", nore or "none")
out.w("part rows with an unescaped '|' inside the disposition text (key | line | cells):", pipe_rows or "none")
cmp = {}
for t in table:
    k = t[6].split(" (line")[0]
    cmp[k] = cmp.get(k, 0) + 1
out.w("2.2 disposition cell against the part's own row, summary:",
      "; ".join("%s %d" % (k, cmp[k]) for k in sorted(cmp)))
rcmp = {}
for t in table:
    k = "EQUAL" if t[7] == "EQUAL" else ("2.2 ADDS" if t[7].startswith("2.2 ADDS") else t[7])
    rcmp[k] = rcmp.get(k, 0) + 1
out.w("2.2 record IDs against the part's own row, summary:", "; ".join("%s %d" % (k, rcmp[k]) for k in sorted(rcmp)))

# ---------------------------------------------------------------- G. 13.2 observations naming the STUDY
s132, e132 = lib.section_range(A, "### 13.2 ")
STRE = re.compile(r"\bP[1-7]-(?:S\d{3}|M\d{2}|AP\d{2})\b|\bP[1-7] AP-\d{2}\b|\bEV-P[1-7]\b|\bSTUDY\b")
out.w("")
out.w("## G. AUDIT 13.2 (lines %d-%d): table rows that name a STUDY statement, an EV-P<n> file or the STUDY"
      % (s132 + 1, e132))
out.w("part | sub-block | line | first cell | STUDY references named (distinct, in order) | second and third"
      " cells (first 110 characters)")
part = None
sub = None
count_g = {}
total_rows = 0
res10 = None
for i in range(s132, e132):
    ln = A[i]
    m = re.match(r"^#### Part (AU\d)", ln)
    if m:
        part = m.group(1)
        sub = None
        continue
    if ln.startswith("#### RESOLUTION section 10"):
        res10 = i
        part = None
        continue
    if part is None:
        continue
    if ln.startswith("The draft's") or ln.startswith("The check's"):
        sub = ln.split("(")[0].strip().rstrip(":")
        continue
    q = ln[2:] if ln.startswith("> ") else ln
    c = lib.split_row(q)
    if not c or all(set(x) <= set("-: ") and x for x in c):
        continue
    nxt = A[i + 1][2:] if A[i + 1].startswith("> ") else A[i + 1]
    nc = lib.split_row(nxt)
    if nc and all(set(x) <= set("-: ") and x for x in nc):
        continue
    total_rows += 1
    refs = []
    for mm in STRE.finditer(" | ".join(c)):
        if mm.group(0) not in refs:
            refs.append(mm.group(0))
    if not refs:
        continue
    key = (part, sub)
    count_g[key] = count_g.get(key, 0) + 1
    rest = " | ".join(c[1:3])
    out.w(part, "|", sub, "|", i + 1, "|", c[0], "|", ", ".join(refs), "|",
          rest[:110] + ("..." if len(rest) > 110 else ""))
out.w("table rows read in the seven part blocks:", total_rows)
out.w("rows listed, per part and sub-block:")
for k in sorted(count_g, key=lambda x: (x[0], str(x[1]))):
    out.w("   ", k[0], "|", k[1], "|", count_g[k])
out.w("rows listed in all:", sum(count_g.values()))

# ---------------------------------------------------------------- H. RESOLUTION section 10 as quoted in 13.2
out.w("")
out.w("## H. RESOLUTION section 10 (records observations for the AUDIT commit), as AUDIT 13.2 quotes it")
if res10 is not None:
    for i in range(res10, e132):
        mm = re.match(r"^> (\d)\. (.*)$", A[i])
        if mm:
            t = mm.group(2)
            refs = []
            for x in STRE.finditer(t):
                if x.group(0) not in refs:
                    refs.append(x.group(0))
            out.w("item", mm.group(1), "| line", i + 1, "| names the STUDY or a STUDY statement:",
                  "yes (" + ", ".join(refs) + ")" if refs else "no", "|", t[:150] + ("..." if len(t) > 150 else ""))
else:
    out.w("RESOLUTION section 10 quotation NOT FOUND")

# ---------------------------------------------------------------- I. 2.2 keys with CORRECTED
out.w("")
out.w("## I. 2.2 keys whose disposition carries CORRECTED (outside parentheses):", len(word_rows["CORRECTED"]))
for t in table:
    if "CORRECTED" in t[4].split("+"):
        out.w("   ", t[0], "| line", t[1], "|", t[2], "|", t[8], "|", t[9])

# ---------------------------------------------------------------- J. the STUDY and its evidence files unchanged
out.w("")
out.w("## J. History of the STUDY and its nine evidence files at 35a0516 (git log --format=%h)")
files = [lib.STUDY] + [lib.A11DIR + "evidence/" + x for x in [
    "A11_SOURCE_FILE_INVENTORY_2026-12-12.md", "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
    "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
    "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
    "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md", "A11_CNC_GTT_PROTECTION_2026-12-12.md",
    "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
    "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md", "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md"]]
allok = True
for f in files:
    log = lib.git("log", "--format=%h", "--abbrev=7", lib.COMMIT, "--", f).decode().split()
    diff = lib.git("diff", "--stat", "5b97a5a", lib.COMMIT, "--", f).decode().strip()
    ok = bool(log) and log[0] == "5b97a5a" and diff == ""
    allok = allok and ok
    out.w(f.split("/")[-1], "| commits:", " ".join(log), "| last:", log[0] if log else "-",
          "| diff 5b97a5a..35a0516:", "none" if diff == "" else diff.replace("\n", " / "), "|",
          "UNCHANGED SINCE 5b97a5a" if ok else "CHANGED")
out.w("all ten unchanged since 5b97a5a:", allok)

# ---------------------------------------------------------------- K. where the AUDIT names A-097 and A-015
out.w("")
out.w("## K. Every AUDIT line that names A-097 or A-015 (line | section | first 160 characters)")
secs = lib.heading_sections(A)
for key in ["A-097", "A-015"]:
    hits = [i for i, x in enumerate(A) if re.search(r"\b%s\b" % key, x)]
    out.w(key, "lines:", len(hits))
    for i in hits:
        out.w("   ", i + 1, "|", secs[i], "|", A[i][:160])
out.close()
print("rows", len(rows), "single", cat_count["single"], "combined", cat_count["combined"], "none",
      cat_count["none"], "problems", len(problems), "G rows", sum(count_g.values()))
