#!/usr/bin/env python3
"""V03 (check R3, counts): my own counts of the committed files at 10a51ac6, and every count the record states
against them, with its unit and counting convention.

Own code (independent of the drafting helper's scripts and raw files, which are not read here except
draft/raw/L00_pins.txt for the one count the record makes of its own pin checks). Inputs: the pinned committed files
(lib.load: git show 10a51ac6:<path>, SHA-256 checked), the record (SHA-256 checked) and my R1/R2 parsers
(v01_records.py, v02_entries.py). Output: check/raw/V03_counts.txt.
Sections: A my counts; B the record's count statements, line by line, against mine; C tables of the record with
count or kind columns, row by row; D the count phrases of raw/V03_inventory.txt that no claim of B covers.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import v01_records as V1  # noqa: E402
import v02_entries as V2  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen twenty".split())}
WORDS.update({"thirty": 30, "forty": 40, "fifty": 50})


def num(s):
    s = s.strip().lower()
    if s.isdigit():
        return int(s)
    return WORDS.get(s)


R = lib.record_lines()
ALLTABS = lib.tables(R)
TABS = {}
for _t in ALLTABS:
    if lib.table_name(_t):
        TABS[lib.table_name(_t)] = _t


def tab_at(line):
    for t in ALLTABS:
        if t["start"] == line:
            return t
    raise KeyError(line)


RESULTS = []  # (record line, what, record's value, my value, verdict, note)


def claim(line, rx, mine, what, note=""):
    text = R[line - 1]
    m = re.search(rx, text)
    if not m:
        RESULTS.append((line, what, "(phrase not found)", str(mine), "NOT FOUND", note))
        return
    rv = m.group(1)
    rvn = num(rv) if num(rv) is not None else rv
    ok = rvn == mine or str(rv) == str(mine)
    RESULTS.append((line, what, rv, str(mine), "AGREE" if ok else "DIFFERENCE", note))


def claim_eq(line, rx, rec_value, mine, what, note=""):
    """the record's value is given (already parsed); the phrase must stand on the line"""
    text = R[line - 1]
    if not re.search(rx, text):
        RESULTS.append((line, what, "(phrase not found)", str(mine), "NOT FOUND", note))
        return
    ok = rec_value == mine
    RESULTS.append((line, what, str(rec_value), str(mine), "AGREE" if ok else "DIFFERENCE", note))


def expand(text, prefix_rx=r"(?:FP|RQ|SB|XF|GT|SH|LC)"):
    """IDs written in a text, ranges 'X-nn to X-mm' expanded"""
    ids = []
    for m in re.finditer(r"\b(%s)-(\d\d)(?: to \1-(\d\d))?" % prefix_rx, text):
        a = int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        for k in range(a, b + 1):
            ids.append("%s-%02d" % (m.group(1), k))
    return ids


def tables_in(L, st, en, quoted=False):
    """tables between lines st and en (1-based, inclusive) with absolute line numbers; quoted: lines may begin
    with '> ' (blockquote)"""
    seg = L[st - 1:en]
    if quoted:
        seg = [x[2:] if x.startswith("> |") else x for x in seg]
    ts = lib.tables(seg)
    for t in ts:
        t["start"] += st - 1
        t["end"] += st - 1
        t["rows"] = [(ln + st - 1, c) for ln, c in t["rows"]]
    return ts


def main():
    A = lib.lines("AUDIT")
    S = lib.lines("STUDY")
    out("V03 COUNTS - check R3 of step 10 (step10-checker, own scripts); record SHA-256 %s" % lib.RECORD_SHA)
    out("Committed files read at %s (SHA-256 checked against inputs/COMMITTED_PINS.tsv)." % lib.COMMIT_FULL)
    out("")
    out("A. MY COUNTS OF THE COMMITTED FILES")

    # ---- A1 pins and files -----------------------------------------------------------------------------------
    pins = lib.pins()
    out("A1 pinned committed files (inputs/COMMITTED_PINS.tsv): %d" % len(pins))
    topic = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_" \
            "TRADE_EXITS/evidence/"
    ev = lib.git("ls-tree", "--name-only", lib.COMMIT, topic).decode().split("\n")
    ev = [os.path.basename(x) for x in ev if x.strip()]
    ev_study = [x for x in ev if x.endswith("_2026-12-12.md")]
    out("A1 files in the topic's evidence/ at 10a51ac6 (git ls-tree): %d; of them dated 2026-12-12 (the STUDY's): %d;"
        " other: %s" % (len(ev), len(ev_study), ", ".join(x for x in ev if x not in ev_study)))
    st20, en20 = lib.find_section(S, "20")
    s20 = "\n".join(S[st20 - 1:en20])
    s20_files = sorted(set(re.findall(r"`(A11_[A-Z_]+_2026-12-12\.md)`", s20)))
    out("A1 STUDY section 20 (lines %d to %d): evidence files named: %d; first line of the section: %s" %
        (st20, en20, len(s20_files), S[st20 + 1][:60]))
    # Document 04 section 6
    D4 = lib.lines("D04")
    d4st = [i for i, x in enumerate(D4, 1) if x.startswith("## 6.")][0]
    d4en = [i for i, x in enumerate(D4, 1) if i > d4st and x.startswith("## ")][0]
    d4cls = [x for x in D4[d4st:d4en - 1] if re.match(r"^- [A-Z /]+ \u2014 ", x)]
    out("A1 Document 04 section 6 (line %d): classifications listed: %d (%s)" %
        (d4st, len(d4cls), "; ".join(x[2:].split(" \u2014 ")[0] for x in d4cls)))
    # STUDY parts and AUDIT parts
    sparts = [(i, x) for i, x in enumerate(S, 1) if re.match(r"^## [3-9]\. .*\(P[1-7]\)", x)]
    out("A1 STUDY sections 3 to 9 headed with a part P1 to P7: %d (lines %s)" %
        (len(sparts), ", ".join(str(i) for i, _ in sparts)))
    aparts = [(i, x) for i, x in enumerate(A, 1) if re.match(r"^## (?:[5-9]|1[01])\. Part AU[1-7] ", x)]
    out("A1 AUDIT sections 5 to 11 headed 'Part AU1' to 'Part AU7': %d (lines %s)" %
        (len(aparts), ", ".join(str(i) for i, _ in aparts)))
    # STUDY 19.1
    st191, en191 = lib.find_section(S, "19.1")
    ofr = [re.match(r"^- (P7-S\d{3}) ", x).group(1) for x in S[st191 - 1:en191] if re.match(r"^- P7-S\d{3} ", x)]
    exact3 = [i for i in range(st191, en191 + 1) if "Exactly three statements" in S[i - 1]]
    out("A1 STUDY 19.1 (lines %d to %d): statements listed: %d (%s); 'Exactly three statements' at line(s) %s" %
        (st191, en191, len(ofr), ", ".join(ofr), exact3))
    # STUDY 17 items
    st17, en17 = lib.find_section(S, "17")
    uitems = [(i, re.match(r"^- \*\*(A11-U-\d\d)\*\*", x).group(1)) for i, x in enumerate(S[st17 - 1:en17], st17)
              if re.match(r"^- \*\*A11-U-\d\d\*\*", x)]
    out("A1 STUDY 17 (lines %d to %d): items A11-U-nn: %d (%s to %s), each once: %s" %
        (st17, en17, len(uitems), uitems[0][1], uitems[-1][1], len(set(u for _, u in uitems)) == len(uitems)))
    # adopted proposals
    added = [re.match(r"^##### ([A-Z]{2}-\d\d) ", x).group(1) for x in A if x.startswith("##### ") and
             "(added at check" in x]
    l60 = expand(A[59])
    out("A1 AUDIT record headings with an '(added at check' marker: %d (%s); AUDIT line 60 lists: %d, same set: %s" %
        (len(added), ", ".join(added), len(set(l60) & set(added)), set(added) <= set(l60)))

    # ---- A2 AUDIT 2.1 and 2.2 ----------------------------------------------------------------------------------
    st21, en21 = lib.find_section(A, "2.1")
    t21 = tables_in(A, st21, en21)[0]
    colA = {c[0].split(" ")[0]: int(c[1]) for _, c in t21["rows"] if c[0].startswith("AU")}
    out("A2 AUDIT 2.1 column A (lines %d to %d): %s" % (t21["rows"][0][0], t21["rows"][-1][0],
                                                       ", ".join("%s %d" % kv for kv in colA.items())))
    st22, en22 = lib.find_section(A, "2.2")
    t22 = tables_in(A, st22, en22)[0]
    rows22 = t22["rows"]
    keys22 = [c[0] for _, c in rows22]
    out("A2 AUDIT 2.2 (lines %d to %d): rows %d, distinct keys %d, A-001 to A-197 all present: %s, in order: %s" %
        (rows22[0][0], rows22[-1][0], len(rows22), len(set(keys22)),
         set(keys22) == set("A-%03d" % k for k in range(1, 198)),
         keys22 == ["A-%03d" % k for k in range(1, 198)]))
    perpart = {}
    for _, c in rows22:
        p = c[1].split(",")[0].strip()
        perpart[p] = perpart.get(p, 0) + 1
    out("A2 2.2 rows by the part named (unit: points): %s; equal to 2.1 column A: %s" %
        (", ".join("%s %d" % (k, perpart[k]) for k in sorted(perpart)), perpart == colA))
    ORDER = ["disposition in AU", "cited only", "not applicable", "reference only", "stays as recorded",
             "allocation note", "OPEN FOR RAMA", "CORRECTED", "EXTENDED", "NARROWED", "CONFIRMED", "pointer",
             "read in full", "answered"]
    FOUR = ["CONFIRMED", "EXTENDED", "NARROWED", "CORRECTED"]

    def kind143(text):
        for w in ORDER:
            for m in re.finditer(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(w), text):
                if w == "cited only":
                    before = text[max(0, m.start() - 12):m.start()]
                    if re.search(r"[A-Z]{1,3}-\d+,? $", before) or text[m.end():m.end() + 3] == " by":
                        continue  # 14.3's note (AUDIT line 12793): "cited only" describing another item
                return w
        return "record outcome"

    def opening(text):
        best = None
        for w in FOUR:
            m = re.search(r"\b%s\b" % w, text)
            if m and (best is None or m.start() < best[0]):
                best = (m.start(), w)
        return best[1] if best else "none"

    kinds, opens, info22 = {}, {}, {}
    for ln, c in rows22:
        txt = lib.strip_markers(c[3])
        txt = re.sub(r"^AU\d: ", "", txt)
        k = kind143(txt)
        o = opening(txt)
        named = [w for w in FOUR if re.search(r"\b%s\b" % w, txt)]
        info22[c[0]] = (ln, k, o, named, c)
        kinds[k] = kinds.get(k, 0) + 1
        opens[o] = opens.get(o, 0) + 1
    out("A2 2.2 by AUDIT 14.3's order rule (AUDIT line 12779; 'cited only' of another item skipped, line 12793): %s" %
        "; ".join("%s %d" % (k, v) for k, v in sorted(kinds.items(), key=lambda x: -x[1])))
    single = {k: [key for key, v in info22.items() if v[1] == k] for k in kinds if kinds[k] < 3}
    out("A2   the kinds with fewer than 3 points: %s" % "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in
                                                                single.items()))
    out("A2 2.2 by the opening word (first of CONFIRMED, EXTENDED, NARROWED, CORRECTED after 'AU<k>:'; markers and "
        "kept draft wordings removed): %s; none: %s" %
        ("; ".join("%s %d" % (k, v) for k, v in sorted(opens.items(), key=lambda x: -x[1])),
         ", ".join(k for k, v in info22.items() if v[2] == "none")))
    comb = [k for k, v in info22.items() if len(v[3]) >= 2]
    comb_open = set(info22[k][2] for k in comb)
    comb_kind = {}
    for k in comb:
        comb_kind[info22[k][1]] = comb_kind.get(info22[k][1], 0) + 1
    out("A2 cells naming two or more of the four words: %d; their opening word: %s; their 14.3 kind: %s" %
        (len(comb), comb_open, comb_kind))
    differ = [k for k, v in info22.items() if v[1] != v[2]]
    out("A2 points where the two conventions differ: %d (the %d combined cells and %s)" %
        (len(differ), len([k for k in differ if k in comb]), ", ".join(k for k in differ if k not in comb)))
    notconf = [k for k, v in info22.items() if v[1] != "CONFIRMED" or v[2] != "CONFIRMED"]
    out("A2 points whose 14.3 kind or opening word is other than CONFIRMED: %d; CONFIRMED under both: %d" %
        (len(notconf), len(rows22) - len(notconf)))
    # ---- A3 AUDIT 13.2 rows naming a STUDY statement --------------------------------------------------------
    st132, en132 = lib.find_section(A, "13.2")
    t132 = tables_in(A, st132, en132, quoted=True)
    # every table row of 13.2, quoted or not, with or without a header above it (a lone row counts): a line that
    # begins "|" or "> |", is not a separator and is not a header (a line followed by a separator)
    sep = re.compile(r"^(?:> )?\|\s*:?-{3,}")
    all132 = []
    for i in range(st132, en132 + 1):
        x = A[i - 1]
        if re.match(r"^(?:> )?\|", x) and not sep.match(x) and not sep.match(A[i] if i < len(A) else ""):
            all132.append((i, lib.split_row(x[2:] if x.startswith(">") else x)))
    lone = [ln for ln, _ in all132 if ln not in set(l2 for t in t132 for l2, _ in t["rows"])]
    r132 = [(ln, c) for ln, c in all132 if re.search(r"\bP[1-7]-S\d{3}\b", " ".join(c))]
    out("A3 13.2 table rows found by line (quoted or not; headers left out): %d; of them outside a headed table: %d "
        "(lines %s)" % (len(all132), len(lone), lone[:12]))
    h132 = [(i, x) for i, x in enumerate(A[st132 - 1:en132], st132) if x.startswith("#### ")]
    rst = [i for i, x in enumerate(A[st132 - 1:en132], st132) if x.startswith("#### RESOLUTION section 10")][0]
    res10 = [(i, x) for i, x in enumerate(A[rst - 1:en132], rst) if re.match(r"^> \d\. ", x)]
    out("A3 AUDIT 13.2 (lines %d to %d): table rows (quoted rows included) %d; rows naming a STUDY statement ID: %d; "
        "'####' headings: %d; RESOLUTION section 10 items quoted: %d (lines %d to %d)" %
        (st132, en132, sum(len(t["rows"]) for t in t132), len(r132), len(h132), len(res10), res10[0][0],
         res10[-1][0]))
    # ---- A4 AUDIT section 3 families table ------------------------------------------------------------------
    st3, en3 = lib.find_section(A, "3")
    fam = {}
    for i in range(st3, en3 + 1):
        if A[i - 1].startswith("| ") and "(AU1, AU2" in A[i - 1]:
            c = lib.split_row(A[i - 1])
            fam[c[0]] = (i, c[1], c[2])
    for k in ("Documents and legacy technical records", "Earlier approved records and registers"):
        i, parts, isn = fam[k]
        out("A4 AUDIT section 3, family '%s' (line %d): parts with a search entry '%s'; IS numbers named in the "
            "checks' additions %s" % (k, i, parts.split(" ")[0], isn))
    # ---- A5 KNOWN DEFECT classes by unit, severity lists ---------------------------------------------------
    L_, recs, order, dup = V1.parse_audit()
    blocks = [recs[r] for r in order if recs[r]["kind"] == "block"]
    kd = {}
    for b in blocks:
        k = V1.kd_class(b["res_text"] or "")
        kd.setdefault(k, []).append(b)
    for k in sorted(kd):
        m = [b["id"] for b in kd[k] if b["result"] == "MATCH"]
        out("A5 KNOWN DEFECT class '%s': %d record blocks; of them ISSUE and UNKNOWN records %d, MATCH blocks %d (%s)" %
            (k, len(kd[k]), len(kd[k]) - len(m), len(m), ", ".join(m)))
    out("A5 record blocks: %d (ISSUE %d, UNKNOWN %d, MATCH %d)" %
        (len(blocks), sum(1 for b in blocks if b["result"] == "ISSUE"),
         sum(1 for b in blocks if b["result"] == "UNKNOWN"), sum(1 for b in blocks if b["result"] == "MATCH")))
    rows142 = V1.audit_14_2(A)
    hdr = rows142["Part"][0]
    li = [i for i, h in enumerate(hdr) if h.startswith('"latent"')][0]
    mi = [i for i, h in enumerate(hdr) if h.startswith('"minor"')][0]
    lat, mino = [], []
    for p in ("AU1", "AU2", "AU3", "AU4", "AU5", "AU6", "AU7"):
        row = [v for k, v in rows142.items() if k.startswith(p)][0][0]
        lat += lib.ID_RX.findall(row[li]) and ["%s-%s" % x for x in lib.ID_RX.findall(row[li])]
        mino += lib.ID_RX.findall(row[mi]) and ["%s-%s" % x for x in lib.ID_RX.findall(row[mi])]
    both = sorted(set(lat) & set(mino))
    out("A5 AUDIT 14.2 printed lists: 'latent' %d IDs (%d distinct); 'minor' %d IDs (%d distinct); in both: %d (%s)" %
        (len(lat), len(set(lat)), len(mino), len(set(mino)), len(both), ", ".join(both)))
    # ---- A6 AUDIT 2.3 -------------------------------------------------------------------------------------------
    st23, en23 = lib.find_section(A, "2.3")
    t23 = tables_in(A, st23, en23)
    rows23 = t23[0]["rows"]
    unknown_ids = [r for r in order if recs[r]["result"] == "UNKNOWN"]
    named23 = {}
    for ln, c in rows23:
        named23[c[0]] = (ln, c[2].split(" / ")[0], c[1].split(",")[0], ["%s-%s" % x for x in lib.ID_RX.findall(c[4])])
    out("A6 AUDIT 2.3 (lines %d to %d): rows %d (%s to %s); STUDY items %s to %s, each once: %s" %
        (rows23[0][0], rows23[-1][0], len(rows23), rows23[0][1][0], rows23[-1][1][0], named23["D-U-01"][1],
         named23["D-U-18"][1], len(set(v[1] for v in named23.values())) == 18))
    in23 = sorted(set(x for v in named23.values() for x in v[3]))
    unk_in = [u for u in unknown_ids if u in in23]
    unk_out = [u for u in unknown_ids if u not in in23]
    out("A6 UNKNOWN / NOT ESTABLISHED records named in some 2.3 row: %d (%s); in none: %d (%s)" %
        (len(unk_in), ", ".join(unk_in), len(unk_out), ", ".join(sorted(unk_out))))
    norec = [k for k, v in named23.items() if not v[3]]
    out("A6 2.3 rows naming no record: %s (%s)" % (len(norec), ", ".join("%s %s" % (k, named23[k][1]) for k in norec)))
    res_u1_11 = {}
    for k in ["D-U-%02d" % n for n in range(1, 12)]:
        for x in named23[k][3]:
            res_u1_11[recs[x]["result"] if x in recs else "?"] = res_u1_11.get(recs[x]["result"] if x in recs else
                                                                              "?", 0) + 1
    out("A6 results of the records named in D-U-01 to D-U-11 (record mentions): %s" % res_u1_11)
    h34 = t23[1]
    out("A6 AUDIT 2.3 part-level table (lines %d to %d): %s" %
        (h34["rows"][0][0], h34["rows"][-1][0], "; ".join("%s %s" % (c[0], c[2]) for _, c in h34["rows"])))
    mycount = {}
    for p, sec, _ in lib.PARTS:
        s, e = lib.find_section(A, "%d.2.2" % sec)
        n = sum(len(t["rows"]) for t in tables_in(A, s, e))
        mycount[p] = (n, s, e)
    out("A6 my count of table rows in each part's n.2.2 subsection (both ways, for 23.1; the record copies the AUDIT's "
        "cells and does not recount): %s" % "; ".join("%s %d (lines %d to %d)" % (p, v[0], v[1], v[2])
                                                     for p, v in mycount.items()))
    # ---- A7 AUDIT 2.4, 2.5, 4.3 ----------------------------------------------------------------------------------
    st24, en24 = lib.find_section(A, "2.4")
    rows24 = tables_in(A, st24, en24)[0]["rows"]
    k24 = [c[0] for _, c in rows24]
    kind24 = {}
    for _, c in rows24:
        kk = c[2].split(" / ")[0].strip()
        kind24[kk] = kind24.get(kk, 0) + 1
    out("A7 AUDIT 2.4 (lines %d to %d): rows %d, distinct %d, B-001 to B-169 in order: %s; by kind (the manifest line's "
        "first field): %s" % (rows24[0][0], rows24[-1][0], len(rows24), len(set(k24)),
                              k24 == ["B-%03d" % n for n in range(1, 170)],
                              "; ".join("%s %d" % kv for kv in sorted(kind24.items()))))
    st25, en25 = lib.find_section(A, "2.5")
    rows25 = tables_in(A, st25, en25)[0]["rows"]
    tr25 = {}
    reg25 = {}
    for _, c in rows25:
        t = re.sub(r"^AU\d: ", "", c[3])
        t = re.split(r"[(;]", t)[0].strip()
        tr25.setdefault(t, []).append(c[0])
        reg25[c[0]] = c[2].split(" / ")[0].split(" ")[0]
    out("A7 AUDIT 2.5 (lines %d to %d): rows %d, distinct %d; by treatment (cell to its first '(' or ';'): %s" %
        (rows25[0][0], rows25[-1][0], len(rows25), len(set(c[0] for _, c in rows25)),
         "; ".join("'%s' %d (%s to %s)" % (k, len(v), v[0], v[-1]) for k, v in tr25.items())))
    out("A7 AUDIT line %d (2.5): %s" % (st25 + 2, A[st25 + 1][:120]))
    l1327 = A[1326]
    out("A7 AUDIT line 1327 (4.3): states '\"stays as recorded\" 25 entries': %s; '\"reference only\" 4 entries': %s" %
        ('"stays as recorded" 25 entries' in l1327, '"reference only" 4 entries' in l1327))
    # ---- A8 AUDIT 13.1 ---------------------------------------------------------------------------------------------
    st131, en131 = lib.find_section(A, "13.1")
    heads131 = []
    cur = None
    for i in range(st131, en131 + 1):
        x = A[i - 1]
        if x.startswith("#### "):
            cur = [x[5:], []]
            heads131.append(cur)
        elif cur is not None and x.startswith("| ") and not re.match(r"^\|\s*:?-{3,}", x):
            nxt = A[i] if i < len(A) else ""
            if re.match(r"^\|\s*:?-{3,}", nxt):
                continue  # a header row
            cur[1].append(i)
    own = [h for h in heads131 if h[0].startswith("Owner topic ")]
    oth = [h for h in heads131 if h[0].startswith("Other part of this AUDIT")]
    out("A8 AUDIT 13.1 (lines %d to %d): '####' headings %d: 'Owner topic' %d (%s to %s) with %d rows; 'Other part of "
        "this AUDIT' %d with %d rows; rows in all %d" %
        (st131, en131, len(heads131), len(own), own[0][0], own[-1][0], sum(len(h[1]) for h in own), len(oth),
         sum(len(h[1]) for h in oth), sum(len(h[1]) for h in heads131)))
    h131 = {h[0]: h[1] for h in heads131}
    out("A8 'Owner topic A11': %d rows (lines %s); 'Owner topic A20': %d row(s) (lines %s)" %
        (len(h131["Owner topic A11"]), h131["Owner topic A11"], len(h131["Owner topic A20"]),
         h131["Owner topic A20"]))
    # ---- A9 intent sources ---------------------------------------------------------------------------------------
    I = lib.lines("ISRC")
    s3 = [i for i, x in enumerate(I, 1) if x.startswith("## 3.")][0]
    s4 = [i for i, x in enumerate(I, 1) if x.startswith("## 4.")][0]
    s5 = [i for i, x in enumerate(I, 1) if x.startswith("## 5.")][0]
    ic = tables_in(I, s3, s4 - 1)[0]
    icres = {}
    icres_audit = {}
    for ln, c in ic["rows"]:
        icres[c[2]] = icres.get(c[2], 0) + 1
        rid = re.match(r"([A-Z]{2}-\d\d)", c[1]).group(1)
        ra = recs[rid]["result"] if rid in recs else "?"
        icres_audit[ra] = icres_audit.get(ra, 0) + 1
    icids = [c[0] for _, c in ic["rows"]]
    out("A9 intent-sources file section 3 (lines %d to %d): IC rows %d, IC-001 to IC-032 each once in order: %s; by "
        "the file's result column: %s; by the AUDIT result of the record named: %s" %
        (ic["rows"][0][0], ic["rows"][-1][0], len(icids), icids == ["IC-%03d" % n for n in range(1, 33)],
         icres, icres_audit))
    rs = tables_in(I, s4, s5 - 1)[0]
    lab_i = [i for i, h in enumerate(rs["header"]) if h.lower().startswith("label")]
    rslab = {}
    for ln, c in rs["rows"]:
        v = c[lab_i[0]] if lab_i else "?"
        rslab.setdefault(v, []).append(c[0])
    rsids = [c[0] for _, c in rs["rows"]]
    out("A9 intent-sources file section 4 (lines %d to %d): RS rows %d, RS-01 to RS-15 each once in order: %s; "
        "header: %s; by label: %s" %
        (rs["rows"][0][0], rs["rows"][-1][0], len(rsids), rsids == ["RS-%02d" % n for n in range(1, 16)],
         " | ".join(rs["header"]), "; ".join("'%s' %d (%s)" % (k, len(v), ", ".join(v) if len(v) < 3 else "...")
                                             for k, v in rslab.items())))
    # ---- A10 OIR --------------------------------------------------------------------------------------------------
    OL, ost, oen, summ, sdup, det, ddup = V2.parse_oir()
    kinds_oir = {}
    for k in ["A11-%02d" % n for n in range(1, 62)]:
        kk = re.match(r"^(STUDY item|AUDIT intent question|AUDIT confirmation question|AUDIT contested KNOWN DEFECT "
                      r"reading|AUDIT recall question)", summ[k]["ids"])
        kinds_oir.setdefault(kk.group(1) if kk else "?", []).append(k)
    out("A10 OIR summary rows A11-01 to A11-61 by the opening of the 'AUDIT IDs' cell: %s" %
        "; ".join("%s %d (%s)" % (k, len(v), ", ".join(v) if len(v) <= 5 else "%s to %s" % (v[0], v[-1]))
                  for k, v in kinds_oir.items()))
    rao = [k for k in ["A11-%02d" % n for n in range(1, 62)] if "Rama answered OPEN" in summ[k]["status"]]
    rao22 = [k for k in ["A11-%02d" % n for n in range(62, 84)] if "Rama answered OPEN" in summ[k]["status"]]
    b00 = [k for k in summ if "batch-B00" in summ[k]["ids"]]
    out("A10 summary Status cell saying 'Rama answered OPEN': A11-01 to A11-61 %d of 61; A11-62 to A11-83 %d of 22; "
        "rows naming batch-B00: %d (%s)" % (len(rao), len(rao22), len(b00), ", ".join(sorted(b00))))
    five = [k for k in sorted(det) if all(det[k]["fields"].get(f, (0, ""))[1].strip() for f in
                                         ("Question or discrepancy", "Impact", "Evidence", "Owner", "Next action",
                                          "Status"))]
    out("A10 OIR entries with the five fields and Status present and not empty: %d of %d" % (len(five), len(det)))
    p4 = [k for k in ["A11-%02d" % n for n in range(62, 84)]
          if "Phase 2 investigation inputs" in det[k]["fields"].get("Resolution", (0, ""))[1]]
    out("A10 A11-62 to A11-83 whose Resolution holds 'Phase 2 investigation inputs': %d (%s)" % (len(p4), ", ".join(p4)))
    ro = {}
    for k in ["A11-%02d" % n for n in range(62, 84)]:
        m = re.search(r"RESOLUTION section 10, item (\d+)", summ[k]["ids"])
        if m:
            ro[int(m.group(1))] = k
        m2 = re.search(r"batch B22, items? (B\d+(?: to B\d+)?)", summ[k]["ids"])
        if m2 and not m:
            ro.setdefault("B", []).append((k, m2.group(1)))
    out("A10 RESOLUTION section 10 items named by summary rows: %s; item 8 named: %s" %
        (", ".join("%d %s" % (i, ro[i]) for i in sorted(x for x in ro if isinstance(x, int))), 8 in ro))
    out("A10 batch-B22 'B' items named by summary rows: %s" % ", ".join("%s %s" % x for x in ro.get("B", [])))
    # ---- A11 draft questions (sections n.8) ------------------------------------------------------------------
    questions = []  # (part, section, label, line)
    pointer_rows = []
    for p, sec, _ in lib.PARTS:
        s, e = lib.find_section(A, "%d.8" % sec)
        ts = tables_in(A, s, e)
        if ts:
            for ln, c in ts[0]["rows"]:
                if c[0].startswith("("):
                    pointer_rows.append((p, ln, c[0]))
                    continue
                questions.append((p, "%d.8" % sec, c[0], ln))
        else:
            for i in range(s, e + 1):
                x = A[i - 1]
                m = re.match(r"^- (Q\d+) \(", x) or re.match(r"^(\d+)\. \(", x)
                if m:
                    lab = m.group(1)
                    # lettered parts: Qna written in the item, or '- na.' sub-items
                    j = i
                    block = [x]
                    while j < e and not re.match(r"^(?:- Q\d+ \(|\d+\. \()", A[j]) and not A[j].startswith("STATUS"):
                        block.append(A[j])
                        j += 1
                    btxt = "\n".join(block)
                    if lab.startswith("Q"):
                        lets = sorted(set(re.findall(r"\b%s([a-z])\b" % lab, btxt)))
                    else:
                        lets = sorted(set(re.findall(r"^\s+- %s([a-z])\. " % lab, btxt, re.M)))
                    if lets:
                        for L2 in lets:
                            # the line of a '- na.' sub-item where there is one, else the item's line
                            sub = [i + k for k, y in enumerate(block) if re.match(r"^\s+- %s%s\. " % (lab, L2), y)]
                            questions.append((p, "%d.8" % sec, lab + L2, sub[0] if sub else i))
                    else:
                        questions.append((p, "%d.8" % sec, lab, i))
    qpp = {}
    for q in questions:
        qpp[q[0]] = qpp.get(q[0], 0) + 1
    out("A11 draft questions in sections 5.8 to 11.8 (a lettered part counts once): %d; by part: %s; pointer rows not "
        "counted: %s" % (len(questions), ", ".join("%s %d" % kv for kv in sorted(qpp.items())),
                         "; ".join("%s line %d %s" % x for x in pointer_rows)))

    def qkey_of_summary(cell):
        m = re.search(r"section (\d+\.8)", cell)
        if not m:
            return None
        sec = m.group(1)
        m2 = re.search(r"section \d+\.8, question (?:Q-)?(\w+)", cell)
        if m2:
            lab = m2.group(1)
        else:
            m3 = re.search(r"section \d+\.8, (Q-\w+)", cell)
            if m3:
                lab = m3.group(1)
            else:
                lab = re.search(r"(?:question|reading) ([\w-]+) \(section", cell).group(1)
        return sec, lab

    def qnorm(sec, lab):
        lab = re.sub(r"^AU\d-", "", lab)
        if sec in ("9.8",):
            lab = re.sub(r"^Q-?", "", lab)
        if sec in ("8.8", "10.8"):
            lab = re.sub(r"^Q", "", lab)
        return sec, lab

    qmap = {}
    for k in ["A11-%02d" % n for n in range(1, 62)]:
        qk = qkey_of_summary(summ[k]["ids"])
        if qk:
            qmap.setdefault(qnorm(*qk), []).append(k)
    mapped = {}
    for p, sec, lab, ln in questions:
        mapped[(sec, lab)] = qmap.get(qnorm(sec, lab), [])
    one = [q for q, v in mapped.items() if len(v) == 1]
    unmapped_entries = [k for v in qmap.values() for k in v if not any(k in mv for mv in mapped.values())]
    out("A11 questions mapped to exactly one OIR entry: %d of %d; entries naming a section n.8 that map to no "
        "question: %s" % (len(one), len(questions), unmapped_entries or "none"))
    # ---- A12 AFR -------------------------------------------------------------------------------------------------
    FL, fst, fen, td_st, td_en, fd_st, groups, member, mdup, choice_counts, frows, rdup = V2.parse_afr()
    nlines = sum(len(g["lines"]) for g in groups.values())
    out("A12 AFR treatment answers (list lines): %d; records named %d (distinct %d); groups %d; choices: %s" %
        (nlines, len(member) + len(mdup), len(member), len(groups), choice_counts))
    paras = []
    for i in range(td_st, td_en + 1):
        x = FL[i - 1]
        m = re.match(r"^(Batch B\d\d|Part AU\d) of A11's issue discussion", x)
        if m:
            paras.append([m.group(1), i, x])
    out("A12 AFR paragraphs 'Batch Bnn' or 'Part AUn of A11's issue discussion': %d" % len(paras))
    ptab = []
    for k, (name, i, x) in enumerate(paras):
        nxt = paras[k + 1][1] if k + 1 < len(paras) else td_en + 1
        # the date written right after the paragraph's opening parenthesis
        depth = 0
        close = None
        for j, ch in enumerate(x):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    close = j
                    break
        dm = re.match(r"^, (\d\d-[A-Z][a-z]{2}-\d{4})", x[close + 1:]) if close else None
        im = re.search(r"; (\d+) ISSUE findings", x)
        gl = [g for g, v in groups.items() if any(i < L3 < nxt for L3 in v["lines"])]
        rl = [r for r, v in member.items() if i < v[1] < nxt]
        ptab.append((name, i, dm.group(1) if dm else "-", im.group(1) if im else "-", len(gl), len(rl)))
    for row in ptab:
        out("A12   %s | AFR line %d | date after the opening parenthesis: %s | ISSUE findings stated: %s | groups "
            "counted %d | records counted %d" % row)
    # same quotation on every line of a group
    same = 0
    diff_q = []
    for g, v in groups.items():
        qs = set()
        for L3 in v["lines"]:
            m = re.search(r"not a design decision\): \"(.*?)\"(?:\s|$)", FL[L3 - 1])
            qs.add(m.group(1) if m else None)
        if len(qs) == 1 and None not in qs:
            same += 1
        else:
            diff_q.append(g)
    out("A12 groups whose list lines all carry one and the same quotation after 'not a design decision): ': %d of %d"
        "%s" % (same, len(groups), (" (other: %s)" % ", ".join(diff_q)) if diff_q else ""))
    # ---- A13 TCR ----------------------------------------------------------------------------------------------------
    T = lib.lines("TCR")
    t206 = T[205]
    s8 = t206[t206.index("Step 8 (Document 04, section 4, step 8)"):]
    units = re.findall(r"(?:Batch B00 \(|Part AU\d \(|Batch B22 \()", s8)
    fsum = [(int(a), b) for a, b in re.findall(r"the (\d+) AU\d ISSUE findings given T1 in (\w+) treatment groups", s8)]
    out("A13 TCR line 206, step-8 text: unit openings found %d (%s); per part 'the N AUk ISSUE findings given T1 in M "
        "treatment groups': %s; sum of findings %d; sum of groups %d" %
        (len(units), ", ".join(u[:-2] for u in units), fsum, sum(a for a, _ in fsum),
         sum(num(b) for _, b in fsum)))
    t211 = T[210]
    a11 = []
    for m in re.finditer(r"A11-(\d\d)(?: to A11-(\d\d))?", t211):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        a11 += ["A11-%02d" % n for n in range(a, b + 1)]
    m = re.search(r"whose Owner field names A11 \(([^)]*)\)", t211)
    earlier = re.findall(r"A\d\d-\d\d", m.group(1))
    m2 = re.search(r"the three that mention A11 in other fields \(([^)]*)\)", t211)
    three = re.findall(r"A\d\d-\d\d", m2.group(1))
    c25 = [reg25["C-%02d" % n] for n in range(1, 26)]
    cb = [reg25["C-b%d" % n] for n in range(1, 5)]
    out("A13 TCR line 211 ('Open issues'): A11 entries %d (distinct %d, A11-01 to A11-85: %s); earlier entries whose "
        "Owner field names A11: %d, equal to the register IDs of AUDIT 2.5's C-01 to C-25: %s; 'the three': %s, equal "
        "to C-b2 to C-b4: %s; C-b1's entry %s named on the line: %s" %
        (len(a11), len(set(a11)), sorted(set(a11)) == ["A11-%02d" % n for n in range(1, 86)], len(earlier),
         earlier == c25, ", ".join(three), three == cb[1:], cb[0], cb[0] in t211))
    # ---- A14 AUDIT 15.4 ----------------------------------------------------------------------------------------------
    st154, en154 = lib.find_section(A, "15.4")
    t154 = tables_in(A, st154, en154)[0]
    k154 = {}
    for ln, c in t154["rows"]:
        k154[c[1]] = k154.get(c[1], 0) + 1
    r7 = [c for ln, c in t154["rows"] if c[0] == "7"][0]
    nos = [c[0] for _, c in t154["rows"]]
    out("A14 AUDIT 15.4 (lines %d to %d): rows %d, numbered 1 to 18 in order: %s; by kind: %s; row 7 cells: %d" %
        (t154["rows"][0][0], t154["rows"][-1][0], len(nos), nos == [str(n) for n in range(1, 19)],
         "; ".join("%s %d" % kv for kv in k154.items()), len(r7)))
    # ---- A15 evidence file 9: primary parts and added sides (both ways for the STUDY's own counts) ---------------
    H = lib.lines("A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md")
    secs = [(i, x) for i, x in enumerate(H, 1) if x.startswith("## ")]
    tally = {}
    for k, (i, x) in enumerate(secs):
        nxt = secs[k + 1][0] if k + 1 < len(secs) else len(H) + 1
        sname = {"## 2.": "L1", "## 3.": "L2", "## 4.": "M1", "## 5.": "M2"}.get(x[:5])
        if not sname:
            continue
        for j in range(i, nxt):
            mm = re.match(r"^- A11 parts: (.*)\.$", H[j - 1])
            if mm:
                for kk, part in enumerate(re.findall(r"(P\d) \((primary|added side)\)", mm.group(1))):
                    key = (part[0], sname, part[1])
                    tally[key] = tally.get(key, 0) + 1
    for p in ("P1", "P2", "P3", "P4", "P5", "P6", "P7"):
        out("A15 evidence file 9, '- A11 parts:' lines, %s: %s" % (p, "; ".join(
            "%s %s %d" % (s, w, tally.get((p, s, w), 0)) for s in ("L1", "L2", "M1", "M2")
            for w in ("primary", "added side") if tally.get((p, s, w), 0))))

    # ================================================================================================================
    out("")
    out("B. THE RECORD'S COUNT STATEMENTS AGAINST MY COUNTS (record line | what | record | mine | verdict | note)")
    claim(12, r"its (nine) evidence files", len(ev_study), "STUDY evidence files (git ls-tree; STUDY 20 names %d)" %
          len(s20_files))
    claim(18, r"its (nine) evidence files", len(ev_study), "STUDY evidence files")
    claim(32, r"the (six) classifications of Document 04, section 6", len(d4cls), "Document 04 section 6 labels")
    claim(51, r"(seven) parts AU1 to AU7", len(aparts), "AUDIT parts")
    claim(51, r"the timing of the (three) statements OPEN FOR RAMA", len(ofr), "STUDY 19.1 statements")
    claim(52, r"in (seven) parts P1 to P7", len(sparts), "STUDY parts (sections 3 to 9)")
    claim(52, r"with its (nine) evidence files", len(ev_study), "STUDY evidence files")
    claim(53, r"in (seven) parts AU1 to AU7", len(aparts), "AUDIT parts (sections 5 to 11)")
    claim(54, r"the (three) STUDY items OPEN FOR RAMA", len(ofr), "STUDY 19.1 statements")
    claim(54, r"the (194) ISSUE findings", sum(1 for r in order if recs[r]["result"] == "ISSUE"), "ISSUE records")
    claim(56, r"from the (33) files committed", len(pins), "pinned committed files")
    l00 = os.path.join(lib.DRAFT, "raw", "L00_pins.txt")
    l00txt = open(l00, encoding="utf-8").read() if os.path.isfile(l00) else ""
    n_ok = len(re.findall(r"(?m)^OK ", l00txt))
    claim(56, r"l00_pins\.py: (43) checks", n_ok, "the drafter's pin checks (its raw/L00_pins.txt, lines with OK)",
          "a count of the drafting helper's own run, not of the committed files")
    claim(80, r"its (nine) evidence files \(STUDY section 20\)", len(s20_files), "STUDY section 20 evidence files")
    # Part A, the STUDY's own counts (as the STUDY states them, and evidence file 9's tally)
    study_counts = [
        (93, 204, r"answers (seven) L1 items", "seven L1 items", ("P1", "L1", "primary")),
        (93, 204, r"its side of (four) M1 records", "four M1 records", None),
        (108, 280, r"P2 answers (eleven) primary L1 and L2 items", "eleven primary L1 and L2 items",
         ("P2", "L1+L2", "primary")),
        (108, 280, r"adds its side of (five) more", "five more", None),
        (108, 280, r"(six) M1 records", "six M1 records", ("P2", "M1", "primary+added side")),
        (121, 352, r"P3 answers (21) primary L1 items", "21 primary L1 items", ("P3", "L1", "primary")),
        (121, 352, r"adds its side of (two)", "its side of two", None),
        (121, 352, r"(eleven) M1 records first", "eleven M1 records first", ("P3", "M1", "primary")),
        (136, 436, r"P4 answers (27) primary items", "27 primary items", ("P4", "L1+L2", "primary")),
        (136, 436, r"adds its side of (five), eight", "its side of five", None),
        (136, 436, r"(eight) M1 records first", "eight M1 records first", ("P4", "M1", "primary")),
        (152, 507, r"P5 answers (20) primary L1 items", "20 primary L1 items", ("P5", "L1", "primary")),
        (152, 507, r"(ten) M1 records", "ten M1 records", ("P5", "M1", "primary+added side")),
        (166, 574, r"P6 answers (12) primary L1 items", "12 primary L1 items", ("P6", "L1", "primary")),
        (166, 574, r"adds (two), and", "adds two", None),
        (166, 574, r"(six) M1 records first", "six M1 records first", ("P6", "M1", "primary")),
    ]
    for rl, sl, rx, words, tk in study_counts:
        stated = re.search(rx, S[sl - 1])
        mine = num(stated.group(1)) if stated else None
        if tk:
            p, s, w = tk
            ss = s.split("+")
            t9 = sum(tally.get((p, x, ww), 0) for x in ss for ww in w.split("+"))
            note = "STUDY line %d states it: %s; evidence file 9's '- A11 parts:' lines give %s %s %s: %d" % (
                sl, bool(stated), p, s, w, t9)
        else:
            note = "STUDY line %d states it: %s" % (sl, bool(stated))
        claim(rl, rx, mine, "STUDY's own count '%s'" % words, note)
    p1ids = re.search(r"\((L1-091[^)]*)\)", R[92]).group(1)
    n1 = sum(1 for m in re.finditer(r"L1-(\d{3})(?: to L1-(\d{3}))?", p1ids)
             for _ in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
    claim(93, r"answers (seven) L1 items", n1, "the L1 IDs the line lists (%s)" % p1ids)
    m4 = re.search(r"four M1 records \(([^)]*)\)", R[92]).group(1)
    claim(93, r"its side of (four) M1 records", len(m4.split(",")), "the M1 IDs the line lists (%s)" % m4)
    # STUDY phrases of Part A (stated in the STUDY at the cited subsection)
    for rl, phrase in ((84, "three routes reach six protective calls"), (84, "the six calls ignore the value"),
                       (98, "one class, TGTRetryManager"), (165, "the four tables"),
                       (177, "one row per configuration key")):
        hits = [i for i, x in enumerate(S, 1) if phrase.lower().split(",")[0] in x.lower()]
        claim_eq(rl, re.escape(phrase.split(",")[0]), "stated", "stated" if hits else "not found",
                 "STUDY wording '%s'" % phrase, "STUDY line(s) %s" % hits[:3])
    # Part B
    claim(199, r"has (197) rows with a key", len(rows22), "AUDIT 2.2 rows")
    claim(199, r"(197) distinct", len(set(keys22)), "distinct keys")
    for p in ("AU1", "AU2", "AU3", "AU4", "AU5", "AU6", "AU7"):
        claim(199, r"%s (\d+)" % p, perpart[p], "2.2 points of %s" % p)
    for w, k in (("CONFIRMED", "CONFIRMED"), ("EXTENDED", "EXTENDED"), ("NARROWED", "NARROWED"),
                 ("OPEN FOR RAMA", "OPEN FOR RAMA"), ("answered", "answered"), ("allocation note", "allocation note"),
                 ("CORRECTED", "CORRECTED")):
        claim(201, r"unit: points: .*?\b%s (\d+)" % w, kinds.get(k, 0), "14.3 order: %s" % w)
    for w in ("CONFIRMED", "EXTENDED", "NARROWED", "CORRECTED"):
        claim(202, r"unit: points: .*?\b%s (\d+)" % w, opens.get(w, 0), "opening word: %s" % w)
    claim(202, r"none of the four words (\d+)", opens.get("none", 0), "opening word: none")
    claim(203, r"differ on (41) points", len(differ), "points where the conventions differ")
    claim(203, r"(38) cells that name two or more", len(comb), "combined cells")
    claim(203, r"(32) count as EXTENDED", comb_kind.get("EXTENDED", 0), "combined cells counted EXTENDED by 14.3")
    claim(203, r"and (6) as NARROWED", comb_kind.get("NARROWED", 0), "combined cells counted NARROWED by 14.3")
    claim_eq(203, r"all open with CONFIRMED", "CONFIRMED", "/".join(sorted(comb_open)), "opening of combined cells")
    claim(205, r"The (67) points", len(notconf), "points not CONFIRMED under one convention")
    claim(205, r"the (130) points CONFIRMED under both", len(rows22) - len(notconf), "CONFIRMED under both")
    claim(281, r"name a STUDY statement ID .*?, (24):", len(r132), "13.2 table rows naming a STUDY statement ID")
    i_doc = fam["Documents and legacy technical records"]
    i_ear = fam["Earlier approved records and registers"]
    claim(321, r"(7) parts with a search entry; 41", int(i_doc[1].split(" ")[0]), "family Documents: parts")
    claim(321, r"(41) IS numbers named", int(i_doc[2]), "family Documents: IS numbers (AUDIT line %d)" % i_doc[0])
    claim(323, r"(7) parts with a search entry; 3", int(i_ear[1].split(" ")[0]), "family Earlier records: parts")
    claim(323, r"(3) IS numbers named", int(i_ear[2]), "family Earlier records: IS numbers (AUDIT line %d)" % i_ear[0])
    claim(359, r"OPEN FOR RAMA \(19\.1\), (3):", len(ofr), "STUDY 19.1 statements")
    for sub, rl in (("19.2", 360), ("19.3", 361)):
        s_, e_ = lib.find_section(S, sub)
        b_ = [re.match(r"^- (P\d-S\d{3})", x).group(1) for x in S[s_ - 1:e_] if re.match(r"^- P\d-S\d{3}", x)]
        claim(rl, r"\(%s\), (\d+):" % re.escape(sub), len(b_), "STUDY %s statements opening a bullet (%s to %s)" %
              (sub, b_[0], b_[-1]))
    claim(1287, r"AGREED (194) \(unit: records\)", sum(1 for r, v in frows.items() if v["cells"][14] == "AGREED"),
          "AFR cell 15 AGREED") if False else None
    claim(373, r"The (eight) steps of D-54 \(1\)", 8 if "The eight steps of D-54 (1)" in A[37] else None,
          "as AUDIT line 38 states")
    claim(374, r"(Seven) parts, AU1 to AU7", len(aparts), "AUDIT parts")
    claim(375, r"the (13) adopted proposals", len(added), "headings with an '(added at check' marker; AUDIT line 47")
    claim(398, r"(121) MATCH records are rows", sum(1 for r in order if recs[r]["kind"] == "row"), "n.4 MATCH rows")
    claim(398, r"and (4) are blocks", sum(1 for b in blocks if b["result"] == "MATCH"), "MATCH blocks")
    claim(398, r"(125) in all", sum(1 for r in order if recs[r]["result"] == "MATCH"), "MATCH records")
    claim(417, r"The (five) contested readings", len(kd.get("contested", [])), "contested blocks")
    claim(422, r"\((212) blocks", len(blocks), "record blocks")
    claim(422, r"the (208) ISSUE and UNKNOWN", sum(1 for b in blocks if b["result"] != "MATCH"), "ISSUE and UNKNOWN")
    claim(422, r"the (4) MATCH blocks", sum(1 for b in blocks if b["result"] == "MATCH"), "MATCH blocks")
    claim(437, r"contested \(none given\) (5) record blocks", len(kd.get("contested", [])), "contested")
    claim(437, r"considered, not given (119) record blocks", len(kd.get("considered, not given", [])), "considered")
    claim(437, r"not considered \(\(a\) fails\) (87) record", len(kd.get("not considered", [])), "not considered")
    claim(437, r"not stated in the result field (1) record", len(kd.get("not stated", [])), "not stated")
    claim(437, r"\"latent\" (129) records", len(set(lat)), "14.2 printed 'latent' IDs")
    claim(437, r"\"minor\" (13) records", len(set(mino)), "14.2 printed 'minor' IDs")
    claim(437, r"\((three) records, FP-10, XF-14 and SH-02", len(both), "in both lists: %s" % ", ".join(both))
    cng = kd.get("considered, not given", [])
    ncs = kd.get("not considered", [])
    claim(441, r"\"considered, not given\" is (119) record blocks", len(cng), "considered, not given: blocks")
    claim(441, r"that is (117) ISSUE", sum(1 for b in cng if b["result"] != "MATCH"), "considered: records")
    claim(441, r"\"not considered\" is (87) record blocks", len(ncs), "not considered: blocks")
    claim(441, r"that is (85) records", sum(1 for b in ncs if b["result"] != "MATCH"), "not considered: records")
    claim_eq(441, r"2 MATCH blocks \(SB-02, SB-46\)", "SB-02, SB-46",
             ", ".join(b["id"] for b in cng if b["result"] == "MATCH"), "MATCH blocks considered, not given")
    claim_eq(441, r"2 MATCH blocks \(XF-20, SH-28\)", "XF-20, SH-28",
             ", ".join(b["id"] for b in ncs if b["result"] == "MATCH"), "MATCH blocks not considered")
    claim(456, r"within the total of (129)", len(set(lat)), "14.2 'latent' total")
    iss_pp = {}
    for r in order:
        if recs[r]["result"] == "ISSUE":
            iss_pp[recs[r]["part"]] = iss_pp.get(recs[r]["part"], 0) + 1
    claim(460, r"(194) in all", sum(iss_pp.values()), "ISSUE records")
    for p in sorted(iss_pp):
        claim(460, r"%s (\d+)" % p, iss_pp[p], "ISSUE records of %s" % p)
    claim(460, r"in (22) headings", sum(1 for r in order if recs[r]["result"] == "ISSUE" and recs[r]["markers"]),
          "ISSUE headings with assembly markers")
    claim(709, r"^(14) records", len(unknown_ids), "UNKNOWN records")
    afr1905 = FL[1904]
    RESULTS.append((709, "AFR line 1905 states '14 UNKNOWN / NOT ESTABLISHED items'", "14",
                   "14" if "14 UNKNOWN / NOT ESTABLISHED items" in afr1905 else "not stated",
                   "AGREE" if "14 UNKNOWN / NOT ESTABLISHED items" in afr1905 else "DIFFERENCE", ""))
    claim(730, r"The (18) UNKNOWN items", len(rows23), "AUDIT 2.3 rows")
    claim_eq(732, r"AUDIT lines 411 to 428", (411, 428), (rows23[0][0], rows23[-1][0]), "lines of the 2.3 rows")
    claim(777, r"conflict between sources.*?: (32) rows", len(icids), "IC rows")
    claim(777, r"ISSUE (26), MATCH", icres.get("ISSUE", 0), "IC rows, ISSUE (file column; AUDIT results %s)" %
          icres_audit)
    claim(777, r"MATCH (6)\.", icres.get("MATCH", 0), "IC rows, MATCH")
    claim(820, r"asked as (five) sub-questions in batch B00", len(b00), "B00 entries")
    claim(820, r"its (five) contested KNOWN DEFECT readings", len(kinds_oir.get(
        "AUDIT contested KNOWN DEFECT reading", [])), "contested readings asked")
    claim(821, r"l11_questions\.py\): (51)", len(questions), "draft questions")
    for p in sorted(qpp):
        claim(821, r"%s (\d+)" % p, qpp[p], "draft questions of %s" % p)
    claim(821, r"Every one of the (51) maps", len(one), "questions mapped to exactly one entry")
    claim(821, r"(Two) rows of AUDIT 9\.8 are pointers", len(pointer_rows), "pointer rows (%s)" %
          ", ".join(str(x[1]) for x in pointer_rows))
    claim(904, r"l12_handoffs\.py from AUDIT 2\.4 \(AUDIT lines 442 to 615\): (169) rows", len(rows24), "2.4 rows")
    claim(904, r"(169) distinct", len(set(k24)), "2.4 distinct keys")
    for kk in ("L1", "L2", "M1", "M2"):
        claim(904, r"%s (\d+)" % kk, kind24.get(kk, 0), "2.4 kind %s" % kk)
    claim(1085, r"\): (29) rows", len(rows25), "2.5 rows")
    claim(1085, r"(29) distinct", len(set(c[0] for _, c in rows25)), "2.5 distinct keys")
    claim(1085, r"\"stays as recorded\" (25)", len(tr25.get("stays as recorded", [])), "stays as recorded")
    claim(1085, r"\"reference only\" (4)", len(tr25.get("reference only", [])), "reference only")
    claim(1123, r"Counted by l12_handoffs\.py: (27) headings", len(heads131), "13.1 headings")
    claim(1123, r"(Twenty) are \"Owner topic", len(own), "Owner topic headings")
    claim(1123, r"with (106) rows", sum(len(h[1]) for h in own), "Owner topic rows")
    claim(1123, r"(Seven) are \"Other part", len(oth), "Other part headings")
    claim(1123, r"with (18) rows", sum(len(h[1]) for h in oth), "Other part rows")
    claim(1123, r"there are (124) rows", sum(len(h[1]) for h in heads131), "13.1 rows")
    claim(1123, r"holds (four) rows", len(h131["Owner topic A11"]), "Owner topic A11 rows")
    claim_eq(1123, r"AUDIT lines 12107 to 12110", (12107, 12110),
             (h131["Owner topic A11"][0], h131["Owner topic A11"][-1]), "lines of the A11 rows")
    claim_eq(1123, r"The single \"Owner topic A20\" row \(AUDIT line 12191\)", (1, 12191),
             (len(h131["Owner topic A20"]), h131["Owner topic A20"][0]), "the A20 row: count and line")
    # Part C
    claim(1209, r"^- (146) treatment answers", nlines, "AFR treatment answers (list lines)")
    claim_eq(1209, r"Rama's choice is \"T1\" in every one", "T1 only", "T1 only" if set(
        c.split(",")[0] for c in choice_counts) == {"T1"} else str(choice_counts), "choices")
    claim(1210, r"^- (194) records named", len(member), "records named in treatment answers")
    claim(1211, r"^- (80) treatment groups", len(groups), "groups")
    claim(1219, r"into its (nine) units", len(units), "TCR 206 step-8 units")
    claim(1235, r"over the TCR units: (194) ISSUE", sum(a for a, _ in fsum), "TCR findings given T1, summed")
    claim(1235, r"and (80) treatment groups", sum(num(b) for _, b in fsum), "TCR groups, summed (words read as numbers)")
    claim(1252, r"Counted by l10_ic_rs\.py: (15) RS rows", len(rsids), "RS rows")
    hist = [k for k in rslab if k.upper().startswith("HISTORICAL")]
    claim(1252, r"HISTORICAL (14);", sum(len(rslab[k]) for k in hist), "RS label HISTORICAL")
    proj = [k for k in rslab if k.startswith("project record")]
    claim(1252, r"unchanged\)\" (1) \(RS-02\)", sum(len(rslab[k]) for k in proj), "RS label project record (%s)" %
          ", ".join(x for k in proj for x in rslab[k]))
    rec_q = kinds_oir.get("AUDIT recall question", [])
    claim(1274, r"on the (two) UNKNOWN / NOT ESTABLISHED records", len(set(
        x for k in rec_q for x in lib.ID_RX.findall(summ[k]["ids"]))), "records of the recall entries")
    claim_eq(1274, r"A11-50, A11-51, A11-52 and A11-57", "A11-50, A11-51, A11-52, A11-57", ", ".join(rec_q),
             "recall entries")
    claim(1284, r"(80) groups", len(groups), "groups")
    claim(1284, r"name (194) records", len(member), "records")
    std = sum(1 for r, v in frows.items() if v["cells"][13] and re.match(V2.STD_RX, v["cells"][13]))
    claim(1286, r"(193) records have the standard form", std, "cell 14 in the standard form")
    claim(1287, r"AGREED (194) \(unit: records\)", sum(1 for r, v in frows.items() if v["cells"][14].startswith("AGREED")),
          "AFR findings rows whose cell 15 opens AGREED")
    claim(1376, r"The (14) UNKNOWN", sum(1 for r in frows if recs.get(r, {}).get("result") == "UNKNOWN"),
          "UNKNOWN entries in the findings table")
    claim(1399, r"(80) of 80 groups do", same, "groups with one quotation on every line")
    claim(1503, r"exactly these (three) entries", len(p4), "entries with part (4)")
    claim_eq(1503, r"A11-75, A11-76 and A11-83", "A11-75, A11-76, A11-83", ", ".join(p4), "the entries")
    # Part D
    claim(1519, r": (61) entries", 61 if all("A11-%02d" % n in summ for n in range(1, 62)) else None,
          "entries A11-01 to A11-61")
    claim(1535, r"\((61) of 61\)", len(rao), "'Rama answered OPEN' in the summary Status cell")
    # heading labels (section 19, line 1531) and the openings of the entries' own Status rows (lines 1537 to 1540)
    hk = {}
    for k in ["A11-%02d" % n for n in range(1, 62)]:
        hd = det[k]["heading"]
        lab = re.match(r"^Batch B\d\d, ([^:]*):", hd)
        lab = lab.group(1) if lab else hd
        if lab.startswith("item"):
            g = "item"
        elif re.match(r"R-\d", lab):
            g = "reading"
        elif "recall" in hd.lower():
            g = "recall"
        else:
            g = "question"
        hk[g] = hk.get(g, 0) + 1
    out("A10b OIR headings A11-01 to A11-61 by label: %s" % hk)
    claim(1531, r"taken together \((47)\)", hk.get("question", 0), "headings labelled as a question (%s)" % hk)
    so = {}
    for k in ["A11-%02d" % n for n in range(1, 62)]:
        st_ = det[k]["fields"]["Status"][1]
        op = re.split(r"[;:]", st_)[0].strip()
        so[op] = so.get(op, 0) + 1
    out("A10b openings of the Status rows of A11-01 to A11-61 (to the first ';' or ':'): %s" % so)
    claim(1537, r"\": (5) \(A11-01 to A11-05\)", so.get("OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026)", 0),
          "Status rows opening 'OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026)'")
    claim(1538, r"\"History\": (47)", so.get("History", 0), "Status rows opening 'History'")
    claim(1539, r"\"Reading\": (5)", so.get("Reading", 0), "Status rows opening 'Reading'")
    claim(1540, r"\"Recollection\": (4)", so.get("Recollection", 0), "Status rows opening 'Recollection'")
    claim(1542, r"The (three) STUDY items", len(ofr), "STUDY 19.1 statements")
    claim(1616, r"l07_oir\.py: (22) entries", 22 if all("A11-%02d" % n in summ for n in range(62, 84)) else None,
          "entries A11-62 to A11-83")
    claim(1616, r"\((22) of 22\)", len(rao22), "'Rama answered OPEN' (A11-62 to A11-83)")
    claim(1647, r"lists (8) headings", len(h132), "13.2 headings")
    claim(1647, r"the (8) items of RESOLUTION section 10", len(res10), "RESOLUTION section 10 items")
    items17 = [ro.get(i) for i in range(1, 8)]
    claim_eq(1647, r"Items 1 to 7, the seven records observations of D-55 \(2\), are A11-62 to A11-68",
             ["A11-%02d" % n for n in range(62, 69)], items17, "entries of items 1 to 7")
    claim_eq(1647, r"No entry names item 8", False, 8 in ro, "an entry naming item 8")
    claim(1677, r"Counted by l15_open\.py: (18) rows", len(nos), "15.4 rows")
    for w in ("POINT FOR CLAUDE", "POINT FOR CLAUDE (method)", "Open point (method)", "Open point (coverage)",
              "Open point (counts)", "Open point", "Deviation (process)"):
        claim(1679, r"(?:: |; )%s (\d+)" % re.escape(w), k154.get(w, 0), "15.4 kind '%s'" % w)
    claim(1681, r"row 7 \(AUDIT line \d+\) has (seven) cells", len(r7), "cells of 15.4 row 7")
    claim(1683, r"These (seven) rows", len([n for n in nos if n in ("10", "11", "12", "13", "14", "15", "18")]),
          "rows 10 to 15 and 18")
    claim(1712, r"The STUDY's (18) UNKNOWN items", len(uitems), "STUDY 17 items")
    claim(1715, r"Counted: (18) rows", len(rows23), "2.3 rows")
    claim(1715, r"Of the (14) UNKNOWN", len(unknown_ids), "UNKNOWN records")
    claim(1715, r"records\), (7) are named in some 2\.3 row", len(unk_in), "UNKNOWN records named in 2.3")
    claim(1715, r"The other (7),", len(unk_out), "UNKNOWN records named in no 2.3 row")
    claim_eq(1715, r"FP-16, GT-26, GT-27, GT-31, RQ-51, SB-33 and XF-38", sorted(
        ["FP-16", "GT-26", "GT-27", "GT-31", "RQ-51", "SB-33", "XF-38"]), sorted(unk_out), "the seven")
    claim_eq(1715, r"A11-U-17's row names no record", ["A11-U-17"], [named23[k][1] for k in norec],
             "2.3 rows naming no record")
    claim(1855, r"the total of (197) points", len(rows22), "2.2 points (quoted from DR line 814)")
    claim(1855, r"the (208) Audit Findings Register entries", len(frows), "AFR findings rows (quoted from DR)")
    claim(1882, r"unit: part entries, one per row of AUDIT 2\.2; (197) rows", len(rows22), "2.2 rows")
    for w, k in (("CONFIRMED", "CONFIRMED"), ("EXTENDED", "EXTENDED"), ("NARROWED", "NARROWED"),
                 ("OPEN FOR RAMA", "OPEN FOR RAMA"), ("answered", "answered"), ("allocation note", "allocation note"),
                 ("CORRECTED", "CORRECTED")):
        claim(1883, r"cell N4\): .*?\b%s (\d+)" % w, kinds.get(k, 0), "S9-P01, 14.3 order: %s" % w)
    for w in ("CONFIRMED", "EXTENDED", "NARROWED", "CORRECTED"):
        claim(1884, r"opening word of each cell: .*?\b%s (\d+)" % w, opens.get(w, 0), "S9-P01, opening: %s" % w)
    claim(1884, r"no opening disposition word (\d+)", opens.get("none", 0), "S9-P01, opening: none")
    claim(1885, r"- (38) cells combine", len(comb), "S9-P01 combined cells")
    claim(1885, r"counts (32) of them as EXTENDED", comb_kind.get("EXTENDED", 0), "S9-P01 combined EXTENDED")
    claim(1885, r"and (6) as NARROWED", comb_kind.get("NARROWED", 0), "S9-P01 combined NARROWED")
    claim(1885, r"differ on (41) keys", len(differ), "S9-P01 differing keys")
    claim(1887, r"(212) blocks, that is", len(blocks), "S9-P04 blocks")
    claim(1887, r"that is (208) ISSUE", sum(1 for b in blocks if b["result"] != "MATCH"), "S9-P04 records")
    claim(1887, r"and (4) MATCH blocks", sum(1 for b in blocks if b["result"] == "MATCH"), "S9-P04 MATCH blocks")
    claim(1887, r"\"considered, not given\" (119) blocks", len(cng), "S9-P04 considered: blocks")
    claim(1887, r"\"not considered\" (87) blocks", len(ncs), "S9-P04 not considered: blocks")
    claim(1888, r"gives (117) records", sum(1 for b in cng if b["result"] != "MATCH"), "S9-P04 considered: records")
    claim(1888, r"and (85) records for", sum(1 for b in ncs if b["result"] != "MATCH"), "S9-P04 not considered: rec.")
    claim(1890, r"whose (212) blocks include", len(blocks), "TCR line 208's 212 (quoted)")
    claim(1890, r"include (four) MATCH records", sum(1 for b in blocks if b["result"] == "MATCH"), "TCR's four")
    claim(1897, r"count (129) \"latent\" records", len(set(lat)), "S9-X03 latent")
    claim(1904, r"For (20) records", 20, "records whose two registers name different entries (V02 part H: 20)")
    claim(1946, r"checked all (85) A11 entries", len(det), "OIR A11 entries")
    claim(1946, r"not empty in all (85)", len(five), "entries with the five fields and Status")
    claim(1947, r"names A11-01 to A11-85 \((85) entries", len(set(a11)), "TCR line 211 A11 entries")
    claim(1947, r"the (25) earlier entries", len(earlier), "TCR line 211 earlier entries")
    claim(1947, r"and (three) entries that mention A11", len(three), "TCR line 211 other three")
    claim(2049, r"The (33) committed files", len(pins), "pinned committed files")
    wk = sorted(x for x in os.listdir(os.path.join(lib.DRAFT, "work")) if x.endswith(".py"))
    claim_eq(2091, r"There is one row per script in draft/work/", len(wk), len(TABS["L19_SCRIPTS"]["rows"]),
             "scripts in draft/work/ (%d) against L19_SCRIPTS rows" % len(wk))
    # the figures table (23.2)
    ft = [t for t in ALLTABS if t["header"] and t["header"][0].startswith("Figure (plan and brief)")][0]
    mine_fig = {"333 records": len(order), "194 ISSUE": sum(1 for r in order if recs[r]["result"] == "ISSUE"),
                "14 UNKNOWN": len(unknown_ids), "125 MATCH": sum(1 for r in order if recs[r]["result"] == "MATCH"),
                "197 points": len(rows22), "169 inherited items": len(rows24), "29 earlier-topic entries": len(rows25),
                "208 Audit Findings Register entries": len(frows), "129 \"latent\"": len(set(lat)),
                "13 \"minor\"": len(set(mino)), "IC-001 to IC-032": len(icids), "RS-01 to RS-15": len(rsids),
                "A11-01 to A11-85": len(det)}
    for ln, c in ft["rows"]:
        rv = re.match(r"(\d+)", c[1]).group(1)
        mv = mine_fig.get(c[0])
        RESULTS.append((ln, "23.2 figure table: %s" % c[0], rv, str(mv), "AGREE" if str(mv) == rv else "DIFFERENCE",
                        "unit: %s" % c[2]))
    # the kinds table (19)
    kt = tab_at(1523)
    kmap = {"STUDY item": "STUDY item", "AUDIT intent question": "AUDIT intent question",
            "AUDIT confirmation question": "AUDIT confirmation question",
            "AUDIT contested KNOWN DEFECT reading": "AUDIT contested KNOWN DEFECT reading",
            "AUDIT recall question": "AUDIT recall question"}
    for ln, c in kt["rows"]:
        rv = int(re.match(r"(\d+)", c[1]).group(1))
        lst = kinds_oir.get(kmap.get(c[0], c[0]), [])
        ids_r = re.findall(r"A11-\d\d", c[1])
        idok = (not ids_r) or ids_r == lst or (ids_r == [lst[0], lst[-1]] and "to" in c[1])
        RESULTS.append((ln, "section 19 kinds table: %s" % c[0], str(rv), str(len(lst)),
                        "AGREE" if rv == len(lst) and idok else "DIFFERENCE", "IDs as listed: %s" % idok))

    for r in RESULTS:
        out("B\t%d\t%s\t%s\t%s\t%s\t%s" % r)
    nd = [r for r in RESULTS if r[4] != "AGREE"]
    out("claims checked: %d; AGREE %d; other %d" % (len(RESULTS), len(RESULTS) - len(nd), len(nd)))

    # ================================================================================================================
    out("")
    out("C. TABLES OF THE RECORD WITH COUNT OR KIND COLUMNS, ROW BY ROW")
    # L05_NOT_CONFIRMED
    t = TABS["L05_NOT_CONFIRMED"]
    bad = []
    for ln, c in t["rows"]:
        v = info22.get(c[0])
        if not v:
            bad.append((ln, c[0], "not a 2.2 key"))
            continue
        if c[3] != v[1] or c[4] != v[2] or c[6] != str(v[0]):
            bad.append((ln, c[0], "record: %s / %s / %s; mine: %s / %s / %s" % (c[3], c[4], c[6], v[1], v[2], v[0])))
    keys_t = [c[0] for _, c in t["rows"]]
    out("C1 L05_NOT_CONFIRMED: %d rows; same key set as mine (%d): %s; in 2.2 order: %s; rows whose kind, opening word "
        "or AUDIT line differ from mine: %d" % (len(keys_t), len(notconf), set(keys_t) == set(notconf),
                                                keys_t == [k for k in keys22 if k in set(keys_t)], len(bad)))
    for b in bad:
        out("C1   %d %s: %s" % b)
    # L05_13_2_STUDY
    t = TABS["L05_13_2_STUDY"]
    rl = [int(c[0]) for _, c in t["rows"]]
    out("C2 L05_13_2_STUDY: %d rows; AUDIT lines equal to my rows naming a STUDY statement ID: %s; in the record "
        "only: %s; mine only: %s" % (len(rl), rl == [ln for ln, _ in r132], sorted(set(rl) - set(ln for ln, _ in r132)),
                                     sorted(set(ln for ln, _ in r132) - set(rl))))
    for x in sorted(set(rl) - set(ln for ln, _ in r132)):
        out("C2   AUDIT line %d: %s" % (x, A[x - 1][:300]))
        out("C2   AUDIT line %d (the line before): %s" % (x - 1, A[x - 2][:200]))
    # L08_STUDY_U
    t = TABS["L08_STUDY_U"]
    out("C3 L08_STUDY_U: %d rows; items and STUDY lines equal to STUDY 17: %s" %
        (len(t["rows"]), [(c[0], int(c[2])) for _, c in t["rows"]] == [(u, i) for i, u in uitems]))
    # L08_AUDIT_2_3_PARTS against AUDIT 2.3's part-level table
    t = TABS["L08_AUDIT_2_3_PARTS"]
    out("C4 L08_AUDIT_2_3_PARTS: %d rows; cells equal to AUDIT lines %d to %d: %s" %
        (len(t["rows"]), h34["rows"][0][0], h34["rows"][-1][0], [c for _, c in t["rows"]] == [c for _, c in
                                                                                             h34["rows"]]))
    # L08_AUDIT_2_3
    t = TABS["L08_AUDIT_2_3"]
    ok = [(c[0], c[1], c[2], int(c[5])) for _, c in t["rows"]] == [(c[0], c[1], c[2].split(" / ")[0], ln)
                                                                    for ln, c in rows23]
    out("C5 L08_AUDIT_2_3: %d rows; key, part and place, STUDY item and AUDIT line equal to AUDIT 2.3: %s" %
        (len(t["rows"]), ok))
    # L10_IC result column
    t = TABS["L10_IC"]
    icr = {c[0]: c[2] for _, c in ic["rows"]}
    badic = [(c[0], c[2], icr.get(c[0])) for _, c in t["rows"] if c[2] != icr.get(c[0])]
    out("C6 L10_IC: %d rows; IC IDs in order: %s; result cell equal to the file's: %d of %d%s" %
        (len(t["rows"]), [c[0] for _, c in t["rows"]] == icids, len(t["rows"]) - len(badic), len(t["rows"]),
         (" (differ: %s)" % badic) if badic else ""))
    # L10_RS label column
    t = TABS["L10_RS"]
    li2 = [i for i, h in enumerate(t["header"]) if h.startswith("Label")][0]
    rsl = {c[0]: c[lab_i[0]] for _, c in rs["rows"]}
    badrs = [(c[0], c[li2], rsl.get(c[0])) for _, c in t["rows"] if c[li2] != rsl.get(c[0])]
    out("C7 L10_RS: %d rows; label cell equal to the file's: %d of %d%s" %
        (len(t["rows"]), len(t["rows"]) - len(badrs), len(t["rows"]), (" (differ: %s)" % badrs) if badrs else ""))
    # L11_QUESTIONS
    t = TABS["L11_QUESTIONS"]
    mine_q = [(p, lab, (mapped[(sec, lab)] or ["-"])[0], ln) for p, sec, lab, ln in questions]
    rec_q2 = []
    for _, c in t["rows"]:
        p = re.match(r"(AU\d)", c[0]).group(1)
        rec_q2.append((p, c[1], c[3], int(c[4])))
    badq = [(a, b) for a, b in zip(rec_q2, mine_q) if a != b]
    out("C8 L11_QUESTIONS: %d rows; part, label, OIR entry and AUDIT line equal to mine, row by row: %d of %d" %
        (len(rec_q2), len(rec_q2) - len(badq) if len(rec_q2) == len(mine_q) else 0, len(mine_q)))
    for a, b in badq[:20]:
        out("C8   record %s; mine %s" % (a, b))
    # L11_OTHER
    t = TABS["L11_OTHER"]
    other = kinds_oir.get("STUDY item", []) + kinds_oir.get("AUDIT contested KNOWN DEFECT reading", [])
    out("C9 L11_OTHER: %d rows; entries: the 5 STUDY-item and 5 contested-reading entries: %s" %
        (len(t["rows"]), sorted(c[2] for _, c in t["rows"]) == sorted(other)))
    # L12_INHERITED kind column
    t = TABS["L12_INHERITED"]
    k24map = {c[0]: (c[2].split(" / ")[0].strip(), ln) for ln, c in rows24}
    badk = [(c[0], c[1], k24map.get(c[0])) for _, c in t["rows"] if k24map.get(c[0], ("", 0))[0] != c[1]
            or str(k24map.get(c[0], ("", 0))[1]) != c[-1]]
    out("C10 L12_INHERITED: %d rows; keys in order: %s; kind and AUDIT line equal to 2.4: %d of %d" %
        (len(t["rows"]), [c[0] for _, c in t["rows"]] == k24, len(t["rows"]) - len(badk), len(t["rows"])))
    for b in badk[:10]:
        out("C10   %s" % (b,))
    # L12_OIR_ENTRIES treatment column
    t = TABS["L12_OIR_ENTRIES"]
    tr_of = {}
    for k, v in tr25.items():
        for x in v:
            tr_of[x] = k
    badt = [(c[0], c[3], tr_of.get(c[0])) for _, c in t["rows"] if c[3] != tr_of.get(c[0])]
    out("C11 L12_OIR_ENTRIES: %d rows; keys equal to 2.5's in order: %s; register entry equal: %s; treatment equal: %d "
        "of %d" % (len(t["rows"]), [c[0] for _, c in t["rows"]] == [c[0] for _, c in rows25],
                   [c[1].split(" ")[0] for _, c in t["rows"]] == [reg25[c[0]] for _, c in rows25],
                   len(t["rows"]) - len(badt), len(t["rows"])))
    for b in badt:
        out("C11   %s" % (b,))
    # L12_13_1
    t = TABS["L12_13_1"]
    bad131 = []
    for (_, c), h in zip(t["rows"], heads131):
        lines_ = "%d to %d" % (h[1][0], h[1][-1]) if h[1] else "-"
        if c[0] != h[0] or c[1] != str(len(h[1])) or c[3] != lines_:
            bad131.append((c[0], c[1], c[3], h[0], len(h[1]), lines_))
    out("C12 L12_13_1: %d rows; heading, rows and AUDIT lines equal to mine, row by row: %d of %d" %
        (len(t["rows"]), len(t["rows"]) - len(bad131), len(heads131)))
    for b in bad131:
        out("C12   %s" % (b,))
    # L13_BATCHES
    t = TABS["L13_BATCHES"]
    bad13 = []
    for (_, c), p in zip(t["rows"], ptab):
        rec = (c[0], c[1], c[2], c[3], c[4], c[5])
        mine_r = (p[0], str(p[1]), p[2], p[3], str(p[4]), str(p[5]))
        if rec != mine_r:
            bad13.append((rec, mine_r))
    out("C13 L13_BATCHES: %d rows (mine %d); paragraph, AFR line, date, stated ISSUE findings, groups and records "
        "equal: %d of %d" % (len(t["rows"]), len(ptab), len(t["rows"]) - len(bad13), len(ptab)))
    for a, b in bad13:
        out("C13   record %s; mine %s" % (a, b))
    # L15_15_4 kind column
    t = TABS["L15_15_4"]
    k154r = {c[0]: c[1] for _, c in t154["rows"]}
    badk4 = [(c[0], c[1], k154r.get(c[0])) for _, c in t["rows"] if c[1] != k154r.get(c[0])]
    out("C14 L15_15_4: %d rows; kind equal to 15.4's: %d of %d" % (len(t["rows"]), len(t["rows"]) - len(badk4),
                                                                 len(t["rows"])))
    # L15_13_2_PARTS
    t = TABS["L15_13_2_PARTS"]
    out("C15 L15_13_2_PARTS: %d rows; headings equal to 13.2's '####' headings: %s" %
        (len(t["rows"]), [c[0] for _, c in t["rows"]] == [x[5:] for _, x in h132]))
    # L15_13_2_RES10
    t = TABS["L15_13_2_RES10"]
    out("C16 L15_13_2_RES10: %d rows; AUDIT lines equal to the quoted items' lines: %s; entries: %s" %
        (len(t["rows"]), [int(c[2]) for _, c in t["rows"]] == [i for i, _ in res10],
         [c[3] for _, c in t["rows"]] == [ro.get(i, "-") for i in range(1, 9)] or [c[3] for _, c in t["rows"]]))
    # L16_U_ITEMS
    t = TABS["L16_U_ITEMS"]
    out("C17 L16_U_ITEMS: %d rows; STUDY items and 2.3 keys in order: %s" %
        (len(t["rows"]), [(c[0], c[1]) for _, c in t["rows"]] == [(v[1], k) for k, v in named23.items()]))

    # ================================================================================================================
    out("")
    out("D. COUNT PHRASES OF raw/V03_inventory.txt OUTSIDE THE CLAIMS OF PART B (line | number | phrase)")
    inv = open(os.path.join(lib.RAW, "V03_inventory.txt"), encoding="utf-8").read().split("\n")
    claimed_lines = {}
    for r in RESULTS:
        claimed_lines.setdefault(r[0], set()).add(str(r[2]).lower())
    rest = 0
    for x in inv:
        if not x.startswith("B\t"):
            continue
        f = x.split("\t")
        if len(f) < 5:
            continue
        line, kind, n = int(f[1]), f[2], f[3].lower()
        if line in claimed_lines and (n in claimed_lines[line] or n.split("/")[0] in claimed_lines[line]):
            continue
        rest += 1
        out("D\t%d\t%s\t%s\t%s" % (line, kind, f[3], f[4][:110]))
    out("phrases outside the claims: %d" % rest)
    h = lib.write_raw("V03_counts.txt", OUT)
    print("V03 counts: %d claims (%d AGREE), %d phrases outside the claims; SHA-256 %s" %
          (len(RESULTS), len(RESULTS) - len(nd), rest, h))


if __name__ == "__main__":
    main()
