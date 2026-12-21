#!/usr/bin/env python3
"""V08 (check R8): the step-9 carry-over (N1 to N5, S9-P01, S9-P04, S9-X02, S9-X03) and the deviation pointers.

Own code. Inputs: the record (SHA-256 checked); the AUDIT, OIR, TCR and Decision Register (lib.load, SHA-256 checked);
the plan, Revision 1, section 6, and Claude's step-10 notes (inputs/provenance, SHA-256 checked against
PROVENANCE_PINS.tsv); my R2 parser (v02_entries.parse_oir). Output: check/raw/V08_carry.txt.
A. N1 to N5: committed value (AUDIT line), the record's committed and candidate cells, the plan's section 6 values;
B. every place outside 23.1 that quotes or counts one of the five cells (my scan) against L20_PLACES;
C. recommendation words in 23.1;
D. S9-P01, S9-P04, S9-X02, S9-X03 in 23.2 and in the TCR's step-9 text;
E. the deviation table L17_DEVIATIONS: IDs, groups, and each row's date, label and status at the place it gives;
   each C-19 to C-44 named in exactly one OIR entry's question or evidence field.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import v02_entries as V2  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


R = lib.record_lines()
TABLES = lib.tables(R)


def norm(s):
    s = s.replace("\\|", "|").replace("\u2019", "'").replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", s).strip()


def found(q, text):
    t = norm(text)
    pos = 0
    for f in [p.strip(" ;,") for p in re.split(r"\s*\(\u2026\)\s*|\.\.\.", norm(q)) if p.strip(" ;,")]:
        i = t.find(f, pos)
        if i < 0:
            return False
        pos = i + len(f)
    return True


def prov(rel):
    p = os.path.join(lib.ROOT, "inputs", rel)
    with open(p, "rb") as f:
        b = f.read()
    exp = None
    with open(os.path.join(lib.ROOT, "inputs", "PROVENANCE_PINS.tsv"), encoding="utf-8") as f:
        for x in f:
            c = x.rstrip("\n").split("\t")
            if c[0] == rel:
                exp = c[1]
    if hashlib.sha256(b).hexdigest() != exp:
        raise SystemExit("provenance file differs from its pin: " + rel)
    return b.decode("utf-8")


def tab(name):
    return [x for x in TABLES if lib.table_name(x) == name][0]


def main():
    out("V08 STEP-9 CARRY-OVER AND DEVIATION POINTERS - check R8 (step10-checker, own scripts); record SHA-256 %s" %
        lib.RECORD_SHA)
    A = lib.lines("AUDIT")
    plan = prov("provenance/step10/plan/A11_STEP10_PLAN_REV1_FOR_CHATGPT_REVIEW_2026-12-20.txt")
    notes = prov("provenance/step9/commit2/A11_STEP10_NOTES_AUDIT_CORRECTION_CANDIDATES_2026-12-20.txt")
    out("")
    # A ---------------------------------------------------------------------------------------------------------
    out("A. N1 TO N5")
    t = tab("L18_CELLS")
    sec6 = plan[plan.find("6. AUDIT CORRECTION CANDIDATES"):plan.find("Q-2 decides only")]
    pv = {"N1": ["15 -> 14"], "N2": ["2 -> 7"], "N3": ["AU4: CONFIRMED (KNOWN DEFECT considered, not given)"],
          "N4": ["CONFIRMED 131", "no \"answered\""], "N5": ["\"L1-1735\" -> \"L1-1734\""]}
    lines_ = {"N1": 434, "N2": 436, "N3": 305, "N4": 12783, "N5": 9560}
    for ln, c in t["rows"]:
        n = c[0]
        in_plan = all(norm(v) in norm(sec6) for v in pv[n])  # the plan wraps its lines
        in_rec = all(norm(v) in norm(c[5]) for v in pv[n])
        line_ok = int(c[1]) == lines_[n] and ("line %d" % lines_[n]) in sec6
        committed_in_line = c[4] in A[lines_[n] - 1]
        in_notes = found(re.sub(r"^Candidate: ", "", c[5]), notes)
        out("A\t%s\tline %s (plan section 6: %s)\tcommitted value %s at AUDIT line %d\tplan's candidate %s: in the plan "
            "%s, in the record's cell %s\trecord's candidate cell found in Claude's step-10 notes: %s" % (
                n, c[1], "yes" if line_ok else "NO", "present" if committed_in_line else "NOT present", lines_[n],
                pv[n], "yes" if in_plan else "NO", "yes" if in_rec else "NO", "yes" if in_notes else "NO"))
    out("")
    # B ---------------------------------------------------------------------------------------------------------
    out("B. PLACES OUTSIDE 23.1 THAT QUOTE OR COUNT ONE OF THE FIVE CELLS (my scan) against L20_PLACES")
    s231 = [i for i, x in enumerate(R, 1) if x.startswith("### 23.1")][0]
    s232 = [i for i, x in enumerate(R, 1) if x.startswith("### 23.2")][0]
    pats = {
        "N1": [r"AUDIT lines? 434\b", r"lines 434 and 436", r"\bN1\b", r"^\| AU1 \| 5\.2\.2 UNKNOWN items allocated"],
        "N2": [r"AUDIT lines? 436\b", r"lines 434 and 436", r"\bN2\b", r"^\| AU3 \| 7\.2\.2 UNKNOWN items allocated"],
        "N3": [r"\bA-097\b", r"AUDIT line 305\b", r"Resting-exit cancel's result not read", r"\bN3\b"],
        "N4": [r"AUDIT line 12783\b", r"CONFIRMED 130\b", r"answered 1\b", r"OPEN FOR RAMA, preserved 1", r"\bN4\b"],
        "N5": [r"AUDIT line 9560\b", r"L1-1735", r"\bN5\b"],
    }
    mine = {}
    for i, x in enumerate(R, 1):
        if s231 <= i < s232:
            continue
        cells = [n for n, ps in pats.items() if any(re.search(p, x) for p in ps)]
        if cells:
            mine[i] = cells
    t20 = tab("L20_PLACES")
    theirs = {}
    for ln, c in t20["rows"]:
        ex = c[3].replace("\\|", "|").strip("\u2026 ")
        ex = ex.strip("\u2026")
        hits = [i for i, x in enumerate(R, 1) if norm(ex) in norm(x) and not (s231 <= i < s232)]
        for i in hits:
            theirs.setdefault(i, set()).update(z.strip() for z in c[1].split(","))
    out("B my scan: %d lines: %s" % (len(mine), {k: v for k, v in sorted(mine.items())}))
    out("B L20_PLACES: %d rows, at record lines %s" % (len(t20["rows"]), {k: sorted(v) for k, v in
                                                                          sorted(theirs.items())}))
    only_mine = sorted(set(mine) - set(theirs))
    only_theirs = sorted(set(theirs) - set(mine))
    out("B lines in my scan and not in L20_PLACES: %s" % only_mine)
    for i in only_mine:
        out("B-mine\t%d\t%s\t%s" % (i, mine[i], lib.excerpt(R[i - 1], 0, 200)[:200]))
    out("B lines in L20_PLACES and not in my scan: %s" % only_theirs)
    out("")
    # C ---------------------------------------------------------------------------------------------------------
    out("C. RECOMMENDATION WORDS IN 23.1 (lines %d to %d)" % (s231, s232 - 1))
    for i in range(s231, s232):
        for m in re.finditer(r"\b(recommend\w*|should|propos\w*|prefer\w*|better|advis\w*|suggest\w*|ought|best)\b",
                             R[i - 1], re.I):
            out("C\t%d\t%s\t%s" % (i, m.group(1), lib.excerpt(R[i - 1], m.start() - 90, m.end() + 90)[:200]))
    out("")
    # D ---------------------------------------------------------------------------------------------------------
    out("D. S9-P01, S9-P04, S9-X02, S9-X03")
    tcr = lib.lines("TCR")[205]
    for k in ("S9-P01", "S9-P04", "S9-X02", "S9-X03"):
        ls = [i for i, x in enumerate(R, 1) if k in x]
        out("D\t%s\trecord lines %s\tin 23.2: %s" % (k, ls, any(s232 <= i for i in ls)))
    for ph in ("two readings that the committed text does not decide", "five", "correction candidates"):
        out("D TCR line 206 holds %r: %s" % (ph, ph in tcr))
    out("")
    # E ---------------------------------------------------------------------------------------------------------
    out("E. THE DEVIATION TABLE (L17_DEVIATIONS)")
    t17 = tab("L17_DEVIATIONS")
    rows = t17["rows"]
    ids = [c[0] for _, c in rows]
    cn = [x for x in ids if re.fullmatch(r"C-\d+", x)]
    out("E rows %d; C-n IDs %d, each once: %s; C-1 to C-44 all present: %s; 'unnumbered' %d; AUDIT 15.4 rows %d" % (
        len(rows), len(cn), len(cn) == len(set(cn)), sorted(cn, key=lambda z: int(z[2:])) == ["C-%d" % k for k in
                                                                                         range(1, 45)],
        ids.count("unnumbered"), sum(1 for x in ids if x.startswith("AUDIT 15.4 row"))))
    groups = {}
    for _, c in rows:
        groups[c[1]] = groups.get(c[1], 0) + 1
    out("E groups as written: %s" % groups)
    files = {"Open Issues Register": "OIR", "OIR": "OIR", "AUDIT": "AUDIT", "TCR": "TCR", "Decision Register": "DR",
             "Topic Completion Register": "TCR"}
    L, st, en, summary, sdup, detail, ddup = V2.parse_oir()
    bad = []
    n_ok = 0
    for ln, c in rows:
        where = c[5]
        texts = []
        for m in re.finditer(r"(Open Issues Register|OIR|AUDIT|TCR|Topic Completion Register|Decision Register)"
                             r"[^|;]*?lines? (\d+)(?: to (\d+))?", where):
            short = files[m.group(1)]
            a = int(m.group(2))
            b = int(m.group(3) or a)
            texts.append(" ".join(lib.lines(short)[a - 1:b]))
        for m in re.finditer(r"\((?:OIR|Open Issues Register) line (\d+)\)", where):
            a = int(m.group(1))
            texts.append(lib.lines("OIR")[a - 1])
        for e in re.findall(r"\bA11-\d\d\b", where):
            if e in detail:
                texts.append(" ".join(v for _, v in detail[e]["fields"].values()))
        if "D-55 (3)" in c[4]:
            texts.append(lib.lines("DR")[771])
        if "OIR line 6576" in c[4]:
            texts.append(lib.lines("OIR")[6575])
        if "TCR" in c[1]:
            texts.append(lib.lines("TCR")[205])
        if "AUDIT 1.11" in where:
            texts.append(" ".join(lib.lines("AUDIT")[80:185]))  # the subsection headings the date cells quote
        T = " ".join(texts)
        res = {}
        res["label"] = found(re.sub(r"^one of the four writes recorded together: ", "", c[3]), T)
        st_q = re.findall(r"\"([^\"]+)\"", c[4])
        if st_q:
            res["status"] = all(found(q, T) for q in st_q)
        else:
            res["status"] = found(c[4], T)
        if c[2].startswith("as in the label"):
            res["date"] = True
        else:
            toks = re.findall(r"[0-9]{2}-[A-Z][a-z]{2}-[0-9]{4}|[0-9]{2}[:][0-9]{2}|Round [0-9]+", c[2])
            res["date"] = all(tk in T or tk.replace("-2026", "") in T for tk in toks)
        if all(res.values()):
            n_ok += 1
        else:
            bad.append((ln, c[0], {k: v for k, v in res.items() if not v}, c[2][:60], c[3][:80], c[4][:80]))
    out("E rows whose date, label and status are found at the place the row gives: %d of %d" % (n_ok, len(rows)))
    for b in bad:
        out("E-\t%d\t%s\tnot found: %s\tdate %r\tlabel %r\tstatus %r" % b)
    # each C-19 to C-44 in exactly one entry's question or evidence field
    owner = {}
    for e, d in detail.items():
        for fname in ("Question or discrepancy", "Evidence"):
            if fname not in d["fields"]:
                continue
            v = d["fields"][fname][1]
            got = set()
            for m in re.finditer(r"\bC-(\d+)(?: (?:to|and) C-(\d+))?\b", v):
                a = int(m.group(1))
                b = int(m.group(2) or a)
                if m.group(2) and " and " in m.group(0):
                    got |= {a, b}
                else:
                    got |= set(range(a, b + 1))
            for k in got:
                owner.setdefault(k, set()).add(e)
    out("E the OIR A11 entries whose question or evidence field names each of C-19 to C-44 (ranges expanded):")
    for k in range(19, 45):
        out("E-owner\tC-%d\t%s" % (k, sorted(owner.get(k, set()))))
    grp = {k: ("A11-82" if k <= 37 else "A11-84" if k <= 39 else "A11-85") for k in range(19, 45)}
    one = [k for k in range(19, 45) if owner.get(k) == {grp[k]}]
    out("E named in exactly the entry of its group: %d of 26; others: %s" % (
        len(one), {("C-%d" % k): sorted(owner.get(k, set())) for k in range(19, 45) if k not in one}))
    h = lib.write_raw("V08_carry.txt", OUT)
    print("V08: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
