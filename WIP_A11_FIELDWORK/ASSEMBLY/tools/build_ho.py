"""Build the body of the A11 prior-topic handoffs evidence file (EV-HO).

Reads ledger Revision 3, the seven assembled evidence files and the seven checks' sections C.
Writes ASSEMBLY/tools/blocks/ho_body.md and prints counts. Nothing else is written.
"""
import re
import sys

BASE = "/home/user/a11_fieldwork"
LEDGER = BASE + "/inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt"
EV = BASE + "/ASSEMBLY/evidence/"
FILES = {
    "P1": "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
    "P2": "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
    "P3": "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
    "P4": "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
    "P5": "A11_CNC_GTT_PROTECTION_2026-12-12.md",
    "P6": "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
    "P7": "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md",
}
CHECKS = {p: BASE + "/%s/A11_%s_CHECK.md" % (p, p) for p in FILES}
OUT = BASE + "/ASSEMBLY/tools/blocks/ho_body.md"

ITEM_RE = r"(L1-\d{3}|L2-\d\d|R-\d\d|A0\d [A-Z]{2}-\d\d)"
SID_RE = re.compile(r"P\d-[SM]\d{2,3}(?: to P\d-[SM]\d{2,3})?")
LABELS = ["UNKNOWN / NOT ESTABLISHED", "OPEN FOR RAMA", "OPEN QUESTION", "INTERPRETATION", "HISTORICAL", "FACT"]
EXCL_START = ("Check (", "Resolution (", "Draft wording", ">", "(corrected at", "(added at check", "Check wording")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read().split("\n")


# ---------------------------------------------------------------- ledger
L = read(LEDGER)


def find(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix):
            return i
    raise SystemExit("not found: " + prefix)


s_l1 = find("2. TABLE L1")
s_l2 = find("3. TABLE L2")
s_l3 = find("4. TABLE L3")
s_l4 = find("5. TABLE L4")
s_6 = find("6. RECONCILIATION")
s_7 = find("7. THE M1 RECORDS")
s_8 = find("8. A10 CLOSURE ITEMS")
s_end = find("END OF LEDGER")


def blocks(a, b, rx):
    out = []
    i = a
    while i < b:
        m = re.match(rx, L[i])
        if m:
            j = i + 1
            while j < b and L[j].strip() != "" and not re.match(rx, L[j]):
                j += 1
            out.append((m.group(1), i + 1, L[i:j]))
            i = j
        else:
            i += 1
    return out


L1 = blocks(s_l1, s_l2, r"^(L1-\d{3})  ")
L2 = blocks(s_l2, s_l3, r"^(L2-\d\d)  ")
M1 = blocks(s_7, s_8, r"^(R-\d\d)  ")
s_l4a = find("(a) Owner field names A11", s_l4)
s_l4b = find("(b) Other fields mention A11", s_l4)
L4 = blocks(s_l4a, s_l4b, r"^(A\d\d-\d\d) \(OIR")
L4B = L[s_l4b:s_6]
# M2 paragraph
m2_i = find("M2  ", s_6)
m3_i = find("M3  ", s_6)
m2_text = " ".join(x.strip() for x in L[m2_i:m3_i])
m2_list_txt = m2_text.split("on no A11 owner row: ", 1)[1].split(". Proposed:", 1)[0]
M2 = []
for seg in m2_list_txt.split("; "):
    seg = seg.strip()
    seg = re.sub(r"^and ", "", seg)
    mm = re.match(r"(A0\d [A-Z]{2}-\d\d) (.*)$", seg)
    if not mm:
        raise SystemExit("M2 parse: " + seg)
    M2.append((mm.group(1), mm.group(2)))
m1_i = find("M1  ", s_6)
M1_PARA = L[m1_i:m2_i]
M2_PARA = L[m2_i:m3_i]
M3_6 = L[m3_i:s_7 - 1]
while M3_6 and (M3_6[-1].strip() == "" or set(M3_6[-1].strip()) == {"="}):
    M3_6.pop()
SEC8 = L[s_8 - 1:s_end]
SEC8 = [x for x in SEC8 if x.strip() and set(x.strip()) != {"="}]
s8_line = s_8 + 1

# ---------------------------------------------------------------- annex 3 (plan) parts for M1/M2
PLAN = read(BASE + "/inputs/A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt")
a3 = [i for i, x in enumerate(PLAN) if x.startswith("ANNEX 3")][0]
a3_text = " ".join(x.strip() for x in PLAN[a3:a3 + 30])
M1_PARTS = {}
for mm in re.finditer(r"(R-\d\d) A\d\d [A-Z]+-\d\d (P\d)(?: \(([^)]*)\))?", a3_text):
    rid, prim, extra = mm.group(1), mm.group(2), mm.group(3) or ""
    M1_PARTS[rid] = (prim, re.findall(r"P\d", extra), extra)
M2_PARTS = {}
m2p = a3_text.split("M2 pointers (all options;", 1)[1]
for mm in re.finditer(r"(A0\d) ([A-Z]{2}-\d\d) ((?:P\d)(?:, P\d)*)", m2p):
    M2_PARTS[mm.group(1) + " " + mm.group(2)] = re.findall(r"P\d", mm.group(3))
a3_line = a3 + 1

# ---------------------------------------------------------------- evidence files
EVL = {p: read(EV + f) for p, f in FILES.items()}


def indent(s):
    return len(s) - len(s.lstrip(" "))


def label_of(rest):
    rest = rest.strip()
    if rest.startswith("["):
        inner = rest[1:rest.index("]")] if "]" in rest else rest[1:]
        found = [l for l in LABELS if l in inner]
    else:
        head = rest.split("(", 1)[0].split(":", 1)[0]
        found = [l for l in LABELS if l in head]
    if "UNKNOWN / NOT ESTABLISHED" in found and "UNKNOWN / NOT ESTABLISHED" in rest[:30]:
        pass
    return found


LABEL = {}
CORR = {}  # statement -> list of marker texts
for p, lines in EVL.items():
    cur = None
    for x in lines:
        m = re.match(r"^- (P\d-[SM]\d{2,3})\s+(.*)$", x)
        if m:
            cur = m.group(1)
            LABEL.setdefault(cur, label_of(m.group(2)))
            continue
        if x.startswith("#") or (x.startswith("- ") and not m) or x.startswith("**"):
            cur = None
            continue
        st = x.strip()
        if cur and (st.startswith("(corrected at check") or st.startswith("(corrected at E4")):
            CORR.setdefault(cur, []).append(st.strip("()"))


def expand(tok):
    if " to " not in tok:
        return [tok]
    a, b = tok.split(" to ")
    pa, na = a[:4], int(a[4:])
    pb, nb = b[:4], int(b[4:])
    if pa != pb or nb < na or nb - na > 60:
        return [a, b]
    w = len(a) - 4
    return ["%s%0*d" % (pa, w, n) for n in range(na, nb + 1)]


def section_of(lines, i):
    for k in range(i, -1, -1):
        m = re.match(r"^#{2,3} (\d+(?:\.\d+)?)\b", lines[k])
        if m:
            return m.group(1)
    return "?"


MARK_RES = [
    r"Fields corrected at check: P\d CHECK section C, (?:C\.3 \(\d\)|L1-\d{3}|L2-\d\d|R-\d\d)",
    r"Answer corrected at check: P\d CHECK section C, (?:L1-\d{3}|L2-\d\d|R-\d\d)",
    r"(?<!Fields )(?<!Answer )corrected at check: P\d CHECK A, P\d-[SM]\d{2,3}",
    r"corrected at E4: Round \d record, section \d+(?:, (?:P-\d|H5-\d|citation fix|S\d{3} and S\d{3}))?(?: \(F-\d\))?",
    r"reworded at E4: Round \d record, section \d+(?:, inherited items)?",
    r"added at check, Round \d record, section \d+",
    r"Owner text restored as ledger Revision 3 gives it: P2 CHECK section C, C\.3 \(3\); Round 2 record, section 8",
]


def markers(text):
    out = []
    for rx in MARK_RES:
        for mm in re.finditer(rx, text):
            s = mm.group(0).strip().rstrip(".,; ")
            if s not in out:
                out.append(s)
    return out


ENTRIES = {}  # item -> list of dict(part, sec, line, sids, text, holder)


def parse_entries(p):
    lines = EVL[p]
    st = [i for i, x in enumerate(lines) if re.match(r"^## \d+\. Inherited items", x)][0]
    en = [i for i in range(st + 1, len(lines)) if lines[i].startswith("## ")][0]
    hdr = re.compile(r"^(\*\*|\s*- )(?:M2, )?" + ITEM_RE + r"\b")
    i = st
    holder = None
    while i < en:
        x = lines[i]
        mh = re.match(r"^- (P\d-[SM]\d{2,3})\s", x)
        if mh:
            holder = mh.group(1)
        elif x.startswith("#"):
            holder = None
        m = hdr.match(x)
        if not m:
            i += 1
            continue
        item = m.group(2)
        ind = indent(x)
        bold = m.group(1) == "**"
        j = i + 1
        while j < en:
            y = lines[j]
            if y.startswith("#") or hdr.match(y):
                break
            if bold and y.startswith("**"):
                break
            if not bold and y.strip() and indent(y) <= ind:
                break
            j += 1
        blk = lines[i:j]
        incl = []
        excl = False
        for y in blk:
            s = y.strip()
            if s.startswith(EXCL_START):
                excl = True
                if s.startswith("(corrected at") or s.startswith("(added at check"):
                    incl_marker = s
                continue
            if re.match(r"^\s*- ", y) or y.startswith("**"):
                excl = False
            if not excl:
                incl.append(y)
        text = " ".join(s.strip() for s in incl)
        fulltext = " ".join(s.strip() for s in blk)
        sids = []
        for t in SID_RE.findall(text):
            if t not in sids:
                sids.append(t)
        held = holder if (ind > 0 and holder) else None
        mk = markers(fulltext if (bold or not held) else text)
        ENTRIES.setdefault(item, []).append(dict(part=p, sec=section_of(lines, i), line=i + 1, sids=sids,
                                                 text=text, holder=held, markers=mk, bold=bold))
        i = j if not bold else j
    return


for p in FILES:
    parse_entries(p)

# ---------------------------------------------------------------- checks, section C
CHK = {}
CHK_GENERAL = {}
for p, path in CHECKS.items():
    lines = read(path)
    a = [i for i, x in enumerate(lines) if x.startswith("## C.")][0]
    b = [i for i in range(a + 1, len(lines)) if lines[i].startswith("## ")][0]
    CHK_GENERAL[p] = (a + 1, b, lines[a:b])
    header = None
    for i in range(a, b):
        x = lines[i]
        if x.startswith("| ") and i + 1 < b and lines[i + 1].startswith("|---"):
            header = [c.strip() for c in re.split(r"(?<!\\)\|", x)[1:-1]]
            continue
        if x.startswith("| ") and header and not x.startswith("|---"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", x)[1:-1]]
            m = re.search(r"(L1-\d{3}|L2-\d\d|R-\d\d)", cells[0]) or re.search(r"(A0\d [A-Z]{2}-\d\d)", cells[0])
            if not m:
                continue
            parts = ["%s: %s" % (h, c) for h, c in zip(header[1:], cells[1:])]
            CHK.setdefault((p, m.group(1)), []).append((i + 1, cells[0], "; ".join(parts)))


def bullets(lines):
    """Join section-C bullets (lines starting '- ') with their continuation lines."""
    out = []
    cur = None
    for x in lines:
        if x.startswith("- "):
            if cur:
                out.append(cur)
            cur = x[2:].strip()
        elif cur is not None and x.startswith("  "):
            cur += " " + x.strip()
        else:
            if cur:
                out.append(cur)
            cur = None
    if cur:
        out.append(cur)
    return out


P3_QUAL = {}
_, _, p3c = CHK_GENERAL["P3"]
for bl in bullets(p3c):
    if bl.startswith("Answers (A11-side facts)"):
        for mm in re.finditer(r"\((i|ii|iii|iv)\) (.*?)(?= \((?:i|ii|iii|iv)\) |$)", bl):
            q = mm.group(2).strip()
            for it in re.findall(r"L1-\d{3}", q.split(":", 1)[0]):
                P3_QUAL.setdefault(it, []).append("(%s) %s" % (mm.group(1), q))
    if bl.startswith("M1 records:"):
        sent = re.search(r"R-07 stays UNKNOWN.*?are right\.", bl)
        if sent:
            P3_QUAL.setdefault("R-07", []).append(sent.group(0))
    if bl.startswith("M2 pointer A05 HA-03:"):
        P3_QUAL.setdefault("A05 HA-03", []).append(bl)
P4_QUAL = {}
_, _, p4c = CHK_GENERAL["P4"]
for bl in bullets(p4c):
    if bl.startswith("M1 records"):
        sent = re.search(r"R-07 and R-16 stay UNKNOWN[^;]*", bl)
        P4_QUAL["R-07"] = [sent.group(0)]
        P4_QUAL["R-16"] = [sent.group(0)]
    if bl.startswith("M2 pointers"):
        P4_QUAL["A05 HA-03"] = [bl]
        P4_QUAL["A08 FC-16"] = [bl]

C130 = {"L1-016", "L1-034", "L1-088", "R-19", "R-10"}
R6_PREC = ('precision note accepted at E4 (Round 6 record, section 2: "The precision notes on L1-016, L1-034, L1-088, '
           'R-19 and R-10 follow the corrections above and are accepted."; ledger row C130)')
P7_CORR = {"L1-085": "P7-S113", "R-08": "P7-S114", "R-06": "P7-S114"}


def check_text(p, item):
    rows = CHK.get((p, item))
    if rows:
        return " / ".join('row "%s" (check L%d): %s' % (c0, ln, t) for ln, c0, t in rows)
    if p == "P3":
        q = P3_QUAL.get(item, [])
        base = "general verdict (section 1, item (h))"
        return base + ("; item-specific: " + " ".join('"%s"' % s for s in q) if q else "; no item-specific qualification")
    if p == "P4":
        q = P4_QUAL.get(item, [])
        base = "general verdict (section 1, item (h))"
        return base + ("; item-specific: " + " ".join('"%s"' % s for s in q) if q else "; no item-specific qualification")
    return "NO CHECK ROW FOUND"


def labels_for(sids, holder):
    labs = []
    ids = []
    for t in sids:
        ids += expand(t)
    if holder:
        ids.append(holder)
    for s in ids:
        for l in LABEL.get(s, []):
            if l not in labs:
                labs.append(l)
    order = ["FACT", "INTERPRETATION", "HISTORICAL", "UNKNOWN / NOT ESTABLISHED", "OPEN QUESTION", "OPEN FOR RAMA"]
    return [l for l in order if l in labs], ids


def disposition(item, e, kind, unk=False):
    labs, ids = labels_for(e["sids"], e["holder"])
    corr_cited = []
    for s_ in ids:
        if s_ in CORR and s_ not in corr_cited:
            corr_cited.append(s_)
    t = e["text"]
    if kind == "M2":
        d = "pointer to " + (", ".join(e["sids"]) if e["sids"] else "(no statement)")
        if labs:
            d += " (labels of the statements: %s)" % ", ".join(labs)
    elif unk or re.search(r"stays? UNKNOWN|remains UNKNOWN|record stays UNKNOWN", t):
        d = "stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: %s)" % (
            ", ".join(labs) or "none")
    else:
        d = "answered (labels of the statements cited: %s)" % (", ".join(labs) or "none found")
    extra = []
    if e["markers"]:
        extra.append("answer text or fields changed: " + "; ".join(e["markers"]))
    if e["part"] == "P7" and item in P7_CORR:
        h = P7_CORR[item]
        mk = CORR.get(h, [])
        extra.append("answer text corrected at check (P7 CHECK section C, Result: \"Three A11-side answer texts are "
                     "corrected, all as in section A: L1-085, R-08 and R-06 (minor).\"; %s: %s; upheld at E4, Round 8 "
                     "record, section 2)" % (h, "; ".join(mk)))
    if e["part"] == "P5" and item in C130:
        extra.append(R6_PREC)
    if corr_cited:
        extra.append("cited statements corrected at check or at E4: " + ", ".join(corr_cited))
    return d + ("; " + "; ".join(extra) if extra else "")


def is_unk(block, kind):
    if kind == "M1":
        return block[0].split("]", 1)[1].strip().startswith("UNKNOWN")
    for x in block:
        st = x.strip()
        if st.startswith("Classification: UNKNOWN") or st.startswith("Status: UNKNOWN"):
            return True
    return False


def parts_l(block):
    q = [x for x in block if "A11 receiving-side question [" in x]
    if not q:
        return []
    return re.findall(r"P\d", q[0].split("[", 1)[1].split("]", 1)[0])


COUNT = {}
REPORT = []
used = set()


def emit_parts(item, ledger_parts, kind, out, unk=False):
    ents = ENTRIES.get(item, [])
    found_parts = [e["part"] for e in ents]
    order = ledger_parts + [p for p in found_parts if p not in ledger_parts]
    if ledger_parts:
        out.append("- A11 parts: %s." % ", ".join(
            ("%s (primary)" % p if k == 0 else "%s (added side)" % p) for k, p in enumerate(ledger_parts)))
    for p in order:
        es = [e for e in ents if e["part"] == p]
        if not es:
            out.append("- %s: NO ENTRY FOUND in EV-%s (reported to Claude)." % (p, p))
            REPORT.append("%s: no entry in EV-%s although the ledger or annex names %s" % (item, p, p))
            continue
        for e in es:
            used.add((item, p, e["line"]))
            where = "EV-%s s.%s (L%d%s)" % (p, e["sec"], e["line"], ", within %s" % e["holder"] if e["holder"] else "")
            note = "" if p in ledger_parts else " (entry present; part not named for this item in the ledger or annex 3)"
            if note:
                REPORT.append("%s: entry in EV-%s, part not named in the ledger or annex 3" % (item, p))
            out.append("- %s%s: %s. Statements holding the A11 side: %s." % (
                p, note, where, ", ".join(([e["holder"]] if e["holder"] else []) + e["sids"]) or "none cited"))
            out.append("  Check (%s CHECK section C): %s" % (p, check_text(p, item)))
            out.append("  A11-side disposition: %s." % disposition(item, e, kind, unk))


out = []
# 2. L1
out.append("## 2. The 100 L1 items")
out.append("")
out.append("Ledger Revision 3, section 2 (table L1, from L%d); one entry per item, in ledger order." % (s_l1 + 1))
out.append("")
for iid, ln, blk in L1:
    out.append("### " + blk[0].rstrip())
    out.append("")
    out.append("- Ledger: Revision 3 L%d (table L1). Original topic and ID: %s." % (ln, blk[0].split("  ", 1)[1].split(" — ")[0].strip()))
    for x in blk[1:]:
        out.append("- " + x.strip())
    emit_parts(iid, parts_l(blk), "L1", out, is_unk(blk, "L1"))
    out.append("")
COUNT["L1"] = len(L1)
# 3. L2
out.append("## 3. The 9 L2 items")
out.append("")
out.append("Ledger Revision 3, section 3 (table L2, from L%d); basis as the ledger states it (L%d-L%d): \"%s\"" % (
    s_l2 + 1, s_l2 + 3, s_l2 + 6, " ".join(x.strip() for x in L[s_l2 + 2:s_l2 + 6])))
out.append("")
for iid, ln, blk in L2:
    out.append("### " + blk[0].rstrip())
    out.append("")
    out.append("- Ledger: Revision 3 L%d (table L2). Original topic and ID: %s." % (ln, blk[0].split("  ", 1)[1].split(" — ")[0].strip()))
    for x in blk[1:]:
        out.append("- " + x.strip())
    emit_parts(iid, parts_l(blk), "L2", out, is_unk(blk, "L2"))
    out.append("")
COUNT["L2"] = len(L2)
# 4. M1
out.append("## 4. The 54 M1 records")
out.append("")
out.append("Ledger Revision 3, section 6, M1 (L%d), as the ledger gives it:" % (m1_i + 1))
out.append("")
for x in M1_PARA:
    out.append("> " + x.strip())
out.append("")
out.append("D-52 D3 (a) applies the D-42 form: A11 examines its own side of each record; each record keeps its topic, ID, "
           "owner, classification and status. Parts: the plan's annex 3 (plan L%d onwards), primary first. Records: "
           "ledger Revision 3, section 7 (from L%d)." % (a3_line, s_7 + 1))
out.append("")
for iid, ln, blk in M1:
    out.append("### " + blk[0].rstrip())
    out.append("")
    out.append("- Ledger: Revision 3 L%d (section 7). Original topic and ID: %s." % (ln, re.match(r"R-\d\d  (A\d\d [A-Z]+-\d+)", blk[0]).group(1)))
    for x in blk[1:]:
        out.append("- " + x.strip())
    prim, extra_p, extra_txt = M1_PARTS[iid]
    lp = [prim] + [p for p in extra_p if p != prim]
    out.append("- Plan annex 3: %s%s." % (prim, " (%s)" % extra_txt if extra_txt else ""))
    emit_parts(iid, lp, "M1", out, is_unk(blk, "M1"))
    out.append("")
COUNT["M1"] = len(M1)
# 5. M2
out.append("## 5. The 6 M2 pointers")
out.append("")
out.append("Ledger Revision 3, section 6, M2 (L%d), as the ledger gives it:" % (m2_i + 1))
out.append("")
for x in M2_PARA:
    out.append("> " + x.strip())
out.append("")
for iid, txt in M2:
    out.append("### %s %s" % (iid, txt))
    out.append("")
    lp = M2_PARTS.get(iid, [])
    out.append("- Ledger: Revision 3 L%d (section 6, M2). Plan annex 3: %s." % (m2_i + 1, ", ".join(lp)))
    emit_parts(iid, lp, "M2", out)
    out.append("")
COUNT["M2"] = len(M2)
# 6. L4
out.append("## 6. The 25 L4 Open Issues Register entries")
out.append("")
out.append("Ledger Revision 3, section 5 (table L4 (a), from L%d), copied unchanged; each entry stays with its topic, "
           "and nothing is re-asked. \"A11 side\" lists where the assembled evidence files cite the entry ID in "
           "their final text (not in a Check, Resolution or draft-wording line): the statement or the inherited-item "
           "entry that holds it." % (s_l4a + 1))
out.append("")
hdr_l4 = [x for x in L[s_l4:s_l4a] if x.strip() and set(x.strip()) != {"="}]
for x in hdr_l4[1:]:
    out.append("> " + x.strip())
out.append("")


def oir_sites(oid):
    rx = re.compile(r"(?<![\w-])" + re.escape(oid) + r"(?!\d)")
    sites = []
    for p, lines in EVL.items():
        cur = None
        curent = None
        excl = False
        for i, x in enumerate(lines):
            s = x.strip()
            m = re.match(r"^- (P\d-[SM]\d{2,3})\s", x)
            if m:
                cur, curent, excl = m.group(1), None, False
            elif x.startswith("#") or x.startswith("**"):
                cur, curent, excl = None, None, False
                mb = re.match(r"^\*\*" + ITEM_RE, x)
                if mb:
                    curent = mb.group(1)
            elif re.match(r"^\s*- (?:M2, )?" + ITEM_RE + r"\b", x):
                curent = re.match(r"^\s*- (?:M2, )?" + ITEM_RE, x).group(1)
                if indent(x) == 0:
                    cur = None
                excl = False
            elif x.startswith("- "):
                cur, curent, excl = None, None, False
            if s.startswith(EXCL_START):
                excl = True
                continue
            if excl:
                continue
            if rx.search(x):
                where = cur or (("(entry %s)" % curent) if curent else None) or "(in the section's text)"
                sites.append("EV-%s s.%s %s" % (p, section_of(lines, i), where))
    seen = []
    for s in sites:
        if s not in seen:
            seen.append(s)
    return seen


for iid, ln, blk in L4:
    out.append("### " + blk[0].rstrip())
    out.append("")
    out.append("- Ledger: Revision 3 L%d (table L4 (a)). Topic: %s." % (ln, iid[:3]))
    for x in blk[1:]:
        out.append("- " + x.strip())
    sites = oir_sites(iid)
    out.append("- A11 side: %s." % ("; ".join(sites) if sites else "no part cites this entry ID (the A11 side of a related "
                                                                      "item or record, if any, is under that item in sections 2 to 4)"))
    out.append("")
COUNT["L4"] = len(L4)
out.append("### Entries of L4 (b), outside the 25 (copied as the ledger gives them, L%d-L%d)" % (s_l4b + 1, s_6 - 2))
out.append("")
for x in L4B:
    if x.strip() and set(x.strip()) != {"="}:
        out.append("> " + x.rstrip())
out.append("")
# 7. M3-M6 and section 8
out.append("## 7. Reconciliation notes M3 to M6 and ledger section 8 (A10 closure items)")
out.append("")
out.append("Copied unchanged from ledger Revision 3, section 6 (M3 to M6, L%d-L%d) and section 8 (L%d-L%d); facts only, "
           "nothing is resolved here." % (m3_i + 1, m3_i + len(M3_6), s8_line, s_end))
out.append("")
for x in M3_6:
    out.append("> " + x.rstrip())
out.append("")
for x in SEC8:
    out.append("> " + x.rstrip())
out.append("")

# completeness: every evidence entry used?
for item, es in ENTRIES.items():
    for e in es:
        if (item, e["part"], e["line"]) not in used:
            REPORT.append("evidence entry not placed: %s in EV-%s L%d" % (item, e["part"], e["line"]))

conv = []
for p in FILES:
    a, b, lines = CHK_GENERAL[p]
    conv.append("- %s CHECK section C (%s, L%d-L%d), its text other than the table rows:" % (
        p, CHECKS[p].replace(BASE + "/", ""), a, a + len(lines) - 1))
    conv.append("")
    for x in lines[1:]:
        if x.startswith("|") or not x.strip():
            continue
        conv.append("  > " + x.rstrip())
    conv.append("")
with open(BASE + "/ASSEMBLY/tools/blocks/ho_conv_h.md", "w", encoding="utf-8") as f:
    f.write("\n".join(conv) + "\n")
with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("COUNTS", COUNT)
print("ENTRIES", sum(len(v) for v in ENTRIES.values()), {p: sum(1 for v in ENTRIES.values() for e in v if e["part"] == p) for p in FILES})
print("M2", [m[0] for m in M2], M2_PARTS)
print("REPORT", len(REPORT))
for r in REPORT:
    print("  ", r)
nochk = [l for l in out if "NO CHECK ROW FOUND" in l]
import os
HEAD = BASE + "/ASSEMBLY/tools/blocks/ho_head.md"
if os.path.exists(HEAD) and "--write" in sys.argv:
    head = open(HEAD, encoding="utf-8").read()
    convh = open(BASE + "/ASSEMBLY/tools/blocks/ho_conv_h.md", encoding="utf-8").read()
    body = open(OUT, encoding="utf-8").read()
    doc = head.replace("@@CONV_H@@\n", convh) + "\n" + body
    with open(EV + "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md", "w", encoding="utf-8") as f:
        f.write(doc)
    print("WROTE EV-HO", doc.count("\n"), "lines")
print("NOCHECK", len(nochk))
