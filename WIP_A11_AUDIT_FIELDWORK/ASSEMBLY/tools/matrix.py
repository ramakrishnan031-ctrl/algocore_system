"""Build AUDIT section 2 (the audit coverage matrix) and section 4 (inherited items and register entries) by script from
the KEYS file and the assembled part sections (which already hold the checks' corrections).
Usage: python3 -I -B matrix.py [probe]
For each key of inputs/assembly/A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt the rows of the named part(s)' section n.2 whose
first cell begins with the key (A to F keys), or, for G and H keys, whose first cell names the manifest item (patterns
below), are found; where a part states a G line as a paragraph (AU5, AU6 statement ranges), that paragraph is found.
Writes ASSEMBLY/tools/frag/sec2.md, frag/sec4.md and frag/sec2_rows.tsv; 'probe' prints the unmatched keys only.
Every key gets exactly one row in 2.2 to 2.9; the script stops if a key is unmatched (other than G-98, the manifest's
total line, which has no part) or if a cell would be empty.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
KEYS = os.path.join(C.ROOT, "inputs", "assembly", "A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt")
RID = re.compile(r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}\b")
DISP = re.compile(r"\b(CONFIRMED|NARROWED|EXTENDED|CORRECTED|cited only|not applicable|reference only|allocation note|"
                  r"OPEN FOR RAMA|stays as recorded|disposition in AU\d|[Pp]ointer|MATCH|ISSUE|UNKNOWN|answered|"
                  r"read in full|covered)")
MISSING = []
SECNAME = {"A": "2.2", "D": "2.3", "B": "2.4", "C": "2.5", "E": "2.6", "F": "2.7", "G": "2.8", "H": "2.9"}


def part_n2(audit, part):
    n = C.SECTION_NO[part]
    m = re.search(r"^### %d\.2 .*$" % n, audit, re.M)
    nxt = re.search(r"^### %d\.3 " % n, audit[m.end():], re.M)
    return n, audit[m.start(): m.end() + nxt.start()]


def part_sub(audit, part, sub):
    n = C.SECTION_NO[part]
    m = re.search(r"^#{3,4} %d\.%s .*$" % (n, re.escape(sub)), audit, re.M)
    if not m:
        return ""
    nxt = re.search(r"^#{2,4} ", audit[m.end() + 1:], re.M)
    return audit[m.start(): m.end() + 1 + (nxt.start() if nxt else len(audit))]


def rows_of(txt):
    out = []
    sub = None
    for ln in txt.split("\n"):
        h = re.match(r"^#{3,5} (\d+\.\d+(?:\.\d+)*(?: \(\d\))?) ", ln)
        if h:
            sub = h.group(1)
        if ln.startswith("| ") and not ln.startswith("|---"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]]
            out.append((sub, cells, ln))
    return out


def paras_of(txt):
    out = []
    sub = None
    cur = []
    for ln in txt.split("\n") + [""]:
        h = re.match(r"^#{3,5} (\d+\.\d+(?:\.\d+)*(?: \(\d\))?) ", ln)
        if h:
            sub = h.group(1)
        if ln.strip() == "" or ln.startswith("|") or ln.startswith("#") or ln.startswith("- "):
            if cur:
                out.append((sub, " ".join(cur)))
            cur = [ln.strip()] if ln.startswith("- ") else []
        else:
            cur.append(ln.strip())
    return out


def load_keys():
    keys = []
    for ln in C.read(KEYS).split("\n"):
        if not ln or ln.startswith("#"):
            continue
        f = [x.strip() for x in ln.split(" | ")]
        keys.append({"key": f[0], "sec": f[1], "parts": f[2], "id": f[3] if len(f) > 3 else "", "item": f[4] if len(f) > 4 else "",
                     "rest": " | ".join(f[3:]), "line": ln})
    return keys


def clean(s, n=420):
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("\\|", "/").replace("|", "/")
    return s if len(s) <= n else s[:n].rstrip() + " …"


def norm(c):
    c = re.sub(r"[*`]", "", c).strip()
    c = re.sub(r"^G (?=STUDY|P\d-S|statement)", "", c)
    return re.sub(r"^STUDY ", "", c)


def first_cell_match(key, cells):
    c0 = re.sub(r"[*`]", "", cells[0]).strip()
    return re.match(r"^%s(?=$|[ :;,(])" % re.escape(key), c0) is not None


# G and H keys: the first-cell patterns of each part's own row (the parts name these lines in different forms)
GH = {
    "G-91": (r"^P1-S001",), "G-92": (r"^P2-S001", r"statement", r"^G P2"), "G-93": (r"^P3-S001", r"statement"),
    "G-94": (r"^Statement line: P4-S001", r"^P4-S001"), "G-95": (r"^P5-S001", r"statement"),
    "G-96": (r"^P6-S001", r"^G statement", r"statement"), "G-97": (r"^P7-S001", r"statement"),
    "G-99": (r"^EV-HO",),
    "H-1": (r"^H P7-S129", r"^P7-S129", r"^H \(STUDY section 19\)", r"^H STUDY section 19", r"^H \(section 19 line\)",
            r"^H$", r"^H "),
    "H-2": (r"^P7-S131",), "H-3": (r"^P7-S119",), "H-4": (r"^P4-S191", r"^H P4-S191", r"^P5-S121", r"^H "),
}
# G lines that a part states as a paragraph of its section n.2 (not a table row): the paragraph naming the range
GPARA = {"G-95": r"P5-S001 to P5-S123", "G-96": r"P6-S001 to P6-S143",
         "H-1": r"^- \"P7-S129, P7-S130, P7-S132 \| OPEN FOR RAMA", "H-4": r"^- \"P4-S191, P4-S193, P5-S121 \|"}


def disp_of(cells):
    for c in cells[1:]:
        if DISP.search(c):
            return c
    return " ; ".join(cells[1:])


def ids_of(text):
    seen = []
    for x in RID.findall(text):
        if x not in seen:
            seen.append(x)
    return seen


def main():
    probe = len(sys.argv) > 1 and sys.argv[1] == "probe"
    audit = C.read(AUDIT)
    prow, ppara = {}, {}
    for p in sorted(C.DRAFTS):
        n, t = part_n2(audit, p)
        prow[p] = (n, rows_of(t))
        ppara[p] = paras_of(t)
    keys = load_keys()
    res = []
    unmatched = []
    for k in keys:
        parts = re.findall(r"AU[1-7]", k["parts"])
        parts = [p for i, p in enumerate(parts) if p not in parts[:i]]
        found = []
        for p in parts:
            n, rows = prow[p]
            hits = [("row", r) for r in rows if first_cell_match(k["key"], r[1])]
            if not hits and k["sec"] == "G" and k["key"] not in GH:
                num = re.sub(r"^STUDY ", "", k["id"])
                hits = [("row", r) for r in rows if re.match(r"^%s(?![0-9.])" % re.escape(num), norm(r[1][0]))]
            if not hits and k["sec"] == "B" and k["item"]:
                # added-side rows (and some primary rows) name the item ID, not the key: the part's n.2.3 rows only
                rx = r"(?<![\w-])%s(?![\w-])" % re.escape(k["item"])
                hits = [("row", r) for r in rows if r[0] and r[0].startswith("%d.2.3" % n)
                        and re.search(rx, re.sub(r"[*`]", "", r[1][0]))]
            if not hits and k["key"] in GPARA:
                hits = [("para", (s, t)) for s, t in ppara[p] if re.search(GPARA[k["key"]], t)][:1]
            if not hits and k["key"] in GH:
                for pat in GH[k["key"]]:
                    hits = [("row", r) for r in rows if re.search(pat, re.sub(r"[*`]", "", r[1][0]).strip(), re.I)]
                    if hits:
                        break
            for h in hits:
                found.append((p, n, h))
        named_missing = [p for p in parts if p not in set(x[0] for x in found)]
        if named_missing:
            MISSING.append((k["key"], named_missing))
        if not found:
            unmatched.append(k)
        res.append((k, found))
    if probe:
        print("keys %d; unmatched %d; named parts without an entry: %s" % (len(keys), len(unmatched), MISSING or "none"))
        for k in unmatched[:60]:
            print("  " + k["line"][:150])
        return
    bad = [k["key"] for k in unmatched if k["key"] != "G-98"]
    if bad:
        raise SystemExit("STOP: unmatched keys: " + ", ".join(bad))

    def place(p, n, h):
        sub = h[1][0] if h[0] == "row" else h[1][0]
        return "%s, %s" % (p, sub or "%d.2" % n)

    def disp_cell(found, key=None):
        parts = []
        for p, n, h in found:
            if key is not None and key["sec"] == "C" and h[0] == "row":
                # the treatment is the manifest's (section C heading for C-01 to C-25; the line itself for C-b1 to C-b4);
                # the part's row gives the entry as quoted, then A11's side and the records (cells 3 onward)
                tr = ("reference only (manifest line)" if key["key"].startswith("C-b") else
                      "stays as recorded (manifest section C heading)")
                d = tr + "; A11's side: " + " ; ".join(h[1][1][2:])
            elif h[0] == "row":
                d = disp_of(h[1][1])
            else:
                d = h[1][1]
            parts.append("%s: %s" % (p, clean(d, 360)))
        return " ;; ".join(parts)

    def rec_cell(found):
        ids = []
        for p, n, h in found:
            txt = h[1][2] if h[0] == "row" else h[1][1]
            for x in ids_of(txt):
                if x not in ids:
                    ids.append(x)
        return ", ".join(ids) if ids else "no A11 record ID in the part's row (outcome in the disposition cell)"

    rows_by_sec = {s: [] for s in SECNAME}
    tsv = []
    for k, found in res:
        if k["key"] == "G-98" and not found:
            row = ("| %s | none (manifest total line; no part allocated) | %s | not a part item: the statement lines G-91 to "
                   "G-97 are dispositioned by the parts (each part's section n.2.6); the total is the manifest's and "
                   "STUDY section 20's, not recounted by the assembler (section 15.4) | none |" % (k["key"], clean(k["rest"], 160)))
            rows_by_sec["G"].append(row)
            tsv.append("%s\t0\t-" % k["key"])
            continue
        pl = "; ".join(place(p, n, h) for p, n, h in found)
        cells = [k["key"], pl, clean(k["rest"], 160), disp_cell(found, k), rec_cell(found)]
        if any(not c.strip() for c in cells):
            raise SystemExit("STOP: empty cell for key " + k["key"])
        rows_by_sec[k["sec"]].append("| " + " | ".join(cells) + " |")
        tsv.append("%s\t%d\t%s" % (k["key"], len(found), ";".join(place(p, n, h) for p, n, h in found)))
    with open(os.path.join(C.TOOLS, "frag", "sec2_rows.tsv"), "w", encoding="utf-8") as f:
        f.write("\n".join(tsv) + "\n")

    # 2.1 by part
    secs = ["A", "B", "C", "D", "E", "F", "G", "H"]
    cnt = {p: {s: 0 for s in secs} for p in C.DRAFTS}
    for k, found in res:
        for p in set(x[0] for x in found):
            cnt[p][k["sec"]] += 1
    out = ["## 2. Audit coverage matrix", "",
           "Made by script (ASSEMBLY/tools/matrix.py) from the coverage keys file (one key per manifest line, sections A to "
           "H, %d keys) and the assembled part sections 5 to 11, whose sections n.2 already carry the checks' "
           "corrections as the RESOLUTION upholds them. In 2.2 to 2.9 the first cell of each row is one key; every key "
           "is in exactly one row. The disposition cell quotes, shortened where it ends in \"…\", the cell of the part's "
           "own row that states the disposition or outcome (or the paragraph, where the part states the line as a "
           "paragraph); the full row is in the part section named in the second cell. Where a key names more than one "
           "part, each part's entry is given, separated by \";;\" (the added side reads \"disposition in AU<k>\")." % len(keys),
           "", "### 2.1 By part", "",
           "Keys naming each part, by manifest section (a key naming two parts counts in each; manifest sections: A points "
           "for the AUDIT, B inherited items and records, C Open Issues Register entries, D UNKNOWN items, E functions, F "
           "FH rows, G STUDY areas, flows and statement lines, H section 19 lines).", "",
           "| Part | A | B | C | D | E | F | G | H | Keys naming the part |", "|---|---|---|---|---|---|---|---|---|---|"]
    for p in sorted(C.DRAFTS):
        out.append("| %s (section %d) | %s | %d |" % (p, C.SECTION_NO[p], " | ".join(str(cnt[p][s]) for s in secs),
                                                    sum(cnt[p].values())))
    tot = {s: sum(1 for k in keys if k["sec"] == s) for s in secs}
    out.append("| Keys (each once) | %s | %d |" % (" | ".join(str(tot[s]) for s in secs), len(keys)))
    out.append("")
    hdr = "| Key | Part and place | Manifest line (shortened) | Disposition or outcome, as the part states it | Record(s) |"
    sep = "|---|---|---|---|---|"
    titles = {"A": "### 2.2 The 197 points for the AUDIT", "D": "### 2.3 The 18 UNKNOWN items and the part-level H34 lists",
              "B": "### 2.4 The 169 inherited items", "C": "### 2.5 The 29 Open Issues Register entries",
              "E": "### 2.6 The 140 functions", "F": "### 2.7 The 38 FH rows with their branches",
              "G": "### 2.8 The STUDY areas and flows", "H": "### 2.9 Section 19 lines"}
    for s in ["A", "D", "B", "C", "E", "F", "G", "H"]:
        out += [titles[s], ""]
        if s == "C":
            sr = sum(1 for r in rows_by_sec["C"] if "stays as recorded" in r)
            ro = sum(1 for r in rows_by_sec["C"] if "reference only" in r and "stays as recorded" not in r)
            out += ["Treatment as the manifest states it (section C heading and lines): \"stays as recorded\" %d rows; \"reference only\" %d rows "
                    "(the manifest: 25 and 4). Every register entry stays as recorded in the "
                    "register; A11 records its side only (section 4.2)." % (sr, ro), ""]
        if s == "F":
            out += ["Branch by branch for the FH rows A11 audits (FH-03 and FH-04 for their exit-leg branches only); FH-36, "
                    "FH-37 and FH-38 are cited only (D-49, D-52 D1) with the citing record, as each part's section n.2.5 "
                    "states.", ""]
        out += [hdr, sep] + rows_by_sec[s] + [""]
        if s == "D":
            out += ["The part-level H34 lists (STUDY section 17 map), item by item, are in each part's section n.2.2:", "",
                    "| Part | Place of the part's UNKNOWN items and H34 list | Table rows in that subsection |", "|---|---|---|"]
            for p in sorted(C.DRAFTS):
                n = C.SECTION_NO[p]
                t = part_sub(audit, p, "2.2")
                nrows = sum(1 for ln in t.split("\n") if ln.startswith("| ") and not ln.startswith("|---")) - \
                    sum(1 for ln in t.split("\n") if re.match(r"^\| (Item|Key|UNKNOWN|STUDY|H34|Manifest|ID)\b", ln))
                head = t.split("\n", 1)[0].lstrip("#").strip() if t else "%d.2.2 (not found)" % n
                out.append("| %s | %s | %d |" % (p, clean(head, 200), max(nrows, 0)))
            out.append("")
    # 2.10 focused questions
    out += ["### 2.10 The eight focused questions", "",
            "The direction's FOCUSED AUDIT QUESTIONS 1 to 8, with the parts' own answers (each part's section n.1.4 "
            "names the records that answer each question and sub-question; the record IDs below are those named on the "
            "part's lines for that question).", "",
            "| Question | Part and place | Records named |", "|---|---|---|"]
    qtitle = {1: "Entry-fill handoff and first protection", 2: "Protection failure, retries and emergency exits",
              3: "Smart target, breakeven and SL-breach managers", 4: "Structure exits, exit fills and position close",
              5: "CNC GTT protection", 6: "Slippage and shadow records", 7: "Cross-part and cross-topic lifecycle",
              8: "Configuration and intended behaviour"}
    qrows = {q: [] for q in qtitle}
    for p in sorted(C.DRAFTS):
        n = C.SECTION_NO[p]
        t = part_sub(audit, p, "1.4")
        items = []
        cur = None
        for ln in t.split("\n")[1:]:
            m = re.match(r"^(?:- |\| )(?:\*\*)?Q(\d)", ln)
            if m:
                cur = [int(m.group(1)), ln]
                items.append(cur)
            elif cur is not None and ln.startswith("  "):
                cur[1] += " " + ln.strip()
            elif not ln.strip() or ln.startswith("|---"):
                cur = None if not ln.strip() else cur
        byq = {}
        for q, txt in items:
            byq.setdefault(q, [])
            for x in ids_of(txt):
                if x not in byq[q]:
                    byq[q].append(x)
        for q, ids in byq.items():
            if q in qrows:
                qrows[q].append((p, n, ids))
    for q in sorted(qtitle):
        if not qrows[q]:
            out.append("| Q%d %s | none of the parts' sections n.1.4 names it | none |" % (q, qtitle[q]))
            continue
        for p, n, ids in qrows[q]:
            out.append("| Q%d %s | %s, section %d.1.4 | %s |" % (q, qtitle[q], p, n, ", ".join(ids) if ids else
                                                                "tables and sections named on the part's lines"))
    out.append("")
    with open(os.path.join(C.TOOLS, "frag", "sec2.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")

    # Section 4: the inherited items (B keys) and the register entries (C keys), full part rows, by part
    s4 = ["## 4. Inherited items and the register entries", "",
          "Made by script (ASSEMBLY/tools/matrix.py) from the parts' sections n.2.3. Each entry carries the part's own row "
          "in full (its cells separated by \" ‖ \"), with the original topic, ID, owner, classification, status and "
          "treatment as the part quotes them, unchanged, and A11's side as the part states it with the check's "
          "corrections. No other topic's record or register entry is changed, reclassified, answered or closed.", "",
          "### 4.1 The 169 inherited items, A11's side, by part", ""]
    for p in sorted(C.DRAFTS):
        ent = []
        for k, found in res:
            if k["sec"] != "B":
                continue
            for pp, n, h in found:
                if pp == p and h[0] == "row":
                    ent.append("- %s (%s, %s): %s" % (k["key"], p, h[1][0], " ‖ ".join(re.sub(r"\s+", " ", c) for c in h[1][1])))
        if ent:
            s4 += ["#### Part %s (section %d.2.3)" % (p, C.SECTION_NO[p]), ""] + ent + [""]
    s4 += ["### 4.2 The Open Issues Register entries", ""]
    for p in sorted(C.DRAFTS):
        ent = []
        for k, found in res:
            if k["sec"] != "C":
                continue
            for pp, n, h in found:
                if pp == p and h[0] == "row":
                    ent.append("- %s (%s, %s): %s" % (k["key"], p, h[1][0], " ‖ ".join(re.sub(r"\s+", " ", c) for c in h[1][1])))
        if ent:
            s4 += ["#### Part %s (section %d.2.3)" % (p, C.SECTION_NO[p]), ""] + ent + [""]
    sr = [r.split(" | ")[0][2:] for r in rows_by_sec["C"] if "stays as recorded (manifest" in r]
    ro = [r.split(" | ")[0][2:] for r in rows_by_sec["C"] if "reference only (manifest line)" in r]
    s4 += ["### 4.3 What stays as recorded", "",
           "Every inherited item and every register entry keeps its original topic, ID, owner, classification, status and "
           "treatment; the AUDIT records A11's side only (D-52; section 1.3: never change, reclassify, answer or close "
           "another topic's record or Open Issues Register entry). By the manifest's treatment, carried in section 2.5: \"stays as recorded\" %d entries "
           "(%s), each with A11's side as the part states it (section 4.2); \"reference only\" %d entries (%s), listed only. The manifest states 25 and 4 (section 14 compares)." %
           (len(sr), ", ".join(sr), len(ro), ", ".join(ro)), ""]
    with open(os.path.join(C.TOOLS, "frag", "sec4.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(s4) + "\n")
    print("named parts without an entry: %s" % (MISSING or "none"))
    print("keys %d; unmatched %d (%s); sec2.md and sec4.md written" % (len(keys), len(unmatched),
                                                                       ", ".join(k["key"] for k in unmatched)))


if __name__ == "__main__":
    main()
