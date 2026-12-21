#!/usr/bin/env python3
"""V05 (check R5, distinct parts): study facts in Part A, audit conclusions in Part B, Rama's decisions in Part C,
OPEN items in Part D; no item's status changes when it is summarised.

Own code. Inputs: the record (SHA-256 checked), the pinned committed files (lib.load, SHA-256 checked), my R1 and R2
parsers (v01_records.parse_audit, v02_entries.parse_oir). Output: check/raw/V05_parts.txt.
A. the parts and their sections against the record's own section 1.1;
B. ID families by part, and AUDIT references in Part A outside its "[refined: ...]" marks;
C1. every record ID written with a result word next to it, against the AUDIT's result;
C2. every table row of the record that gives an OIR entry with a status, against the OIR;
C3. every Part A entry: the labels it gives against the labels the evidence files give the statements it cites;
C4. every STUDY statement written with a label next to it, against its evidence file;
C5. the UNKNOWN items carried forward (section 21) against the AUDIT and STUDY section 17.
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


R = lib.record_lines()
TABLES = lib.tables(R)
IN_TABLE = {}
for _t in TABLES:
    for _ln in range(_t["start"], _t["end"] + 1):
        IN_TABLE[_ln] = _t
RID = r"(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d"
LABELS = ["UNKNOWN / NOT ESTABLISHED", "KNOWN DEFECT", "OPEN FOR RAMA", "OPEN QUESTION", "INTERPRETATION",
          "HISTORICAL", "FACT"]
LAB_RX = re.compile(r"\b(" + "|".join(re.escape(x) for x in LABELS) + r")\b")
SID = re.compile(r"\b(P(\d)-S(\d{3}))\b(?: to P\2-S(\d{3}))?")


def expand_ids(text):
    ids = []
    for m in SID.finditer(text):
        if m.group(4):
            a, b = int(m.group(3)), int(m.group(4))
            ids += ["P%s-S%03d" % (m.group(2), k) for k in range(a, b + 1)]
        else:
            ids.append(m.group(1))
    return ids


def drop_refined(text):
    """the text without its '[refined: ...]' marks (balanced brackets)"""
    res, k = [], 0
    while True:
        j = text.find("[refined:", k)
        if j < 0:
            res.append(text[k:])
            break
        res.append(text[k:j])
        depth, e = 0, j
        while e < len(text):
            if text[e] == "[":
                depth += 1
            elif text[e] == "]":
                depth -= 1
                if depth == 0:
                    break
            e += 1
        k = e + 1
    return "".join(res)


def main():
    out("V05 DISTINCT PARTS - check R5 (step10-checker, own scripts); record SHA-256 %s" % lib.RECORD_SHA)
    out("")
    # A ---------------------------------------------------------------------------------------------------------
    out("A. PARTS AND SECTIONS (the headings '# PART X' and '## n.' against the record's section 1.1)")
    parts = []
    for i, x in enumerate(R, 1):
        m = re.match(r"^# PART ([A-D]) \u2014 (.*)$", x)
        if m:
            parts.append([m.group(1), i, None, m.group(2)])
    for k in range(len(parts)):
        parts[k][2] = parts[k + 1][1] - 1 if k + 1 < len(parts) else len(R)
    secs = {}
    for p, a, b, title in parts:
        secs[p] = [int(re.match(r"^## (\d+)\.", R[j - 1]).group(1)) for j in range(a, b + 1)
                   if re.match(r"^## \d+\.", R[j - 1])]
        out("A\tPart %s\tlines %d to %d\t%s\tsections %s" % (p, a, b, title, secs[p]))
    stated = {}
    for x in R[23:37]:
        m = re.match(r"^- Part ([A-D]) \(sections (\d+) to (\d+)\)", x)
        if m:
            stated[m.group(1)] = list(range(int(m.group(2)), int(m.group(3)) + 1))
    for p in "ABCD":
        out("A\tPart %s: section 1.1 states sections %s; the headings give %s: %s" % (
            p, stated.get(p), secs.get(p), "EQUAL" if stated.get(p) == secs.get(p) else "DIFFERENT"))
    part_of = {}
    for p, a, b, _ in parts:
        for j in range(a, b + 1):
            part_of[j] = p

    # B ---------------------------------------------------------------------------------------------------------
    out("")
    out("B. ID FAMILIES BY PART (occurrences; prose lines and table rows)")
    fams = [("STUDY statement", r"\bP\d-S\d{3}\b"), ("AUDIT record", r"\b" + RID + r"\b"),
            ("2.2 point", r"\bA-\d{3}\b"), ("OIR entry (A11)", r"\bA11-\d\d\b"),
            ("AFR treatment 'T1'", r"\bT1\b"), ("decision", r"\bD-\d\d\b"), ("IS/IC/RS", r"\b(?:IS|IC|RS)-\d{2,3}\b"),
            ("result word", r"\b(?:MATCH|ISSUE)\b"), ("'Rama answered'", r"Rama answered")]
    for name, rx in fams:
        c = {p: 0 for p in "ABCD"}
        for j, x in enumerate(R, 1):
            if j in part_of:
                c[part_of[j]] += len(re.findall(rx, x))
        out("B\t%s\t%s" % (name, "  ".join("Part %s %d" % (p, c[p]) for p in "ABCD")))
    out("B Part A lines naming an AUDIT record, a 2.2 point or 'AUDIT' outside their '[refined: ...]' marks:")
    pa = [j for j in part_of if part_of[j] == "A"]
    nA = 0
    for j in sorted(pa):
        t = drop_refined(R[j - 1])
        hits = re.findall(r"\b" + RID + r"\b|\bA-\d{3}\b|\bAUDIT\b", t)
        if hits:
            nA += 1
            out("B-A\t%d\t%s\t%s" % (j, ", ".join(sorted(set(hits)))[:80], lib.excerpt(t, 0, 160)[:160]))
    out("B Part A lines with such a reference: %d" % nA)
    out("B Part B lines naming an OIR entry status word or a treatment (pointers to Parts C and D):")
    nB = 0
    for j in sorted(x for x in part_of if part_of[x] == "B"):
        t = R[j - 1]
        if re.search(r"\bT1\b|Rama answered|\bANSWERED\b", t):
            nB += 1
            out("B-B\t%d\t%s" % (j, lib.excerpt(t, 0, 160)[:160]))
    out("B Part B lines with such a word: %d" % nB)

    # C1 --------------------------------------------------------------------------------------------------------
    out("")
    out("C1. RECORD IDs WITH A RESULT WORD NEXT TO THEM (anywhere in the record) against the AUDIT")
    _, RECS, _, _ = V1.parse_audit()
    RESW = {"MATCH": "MATCH", "ISSUE": "ISSUE", "UNKNOWN": "UNKNOWN"}
    n_ok = n_bad = 0
    bad = []
    rx = re.compile(r"\b(" + RID + r")\b(?:,| \(|: | -)? ?(MATCH|ISSUE|UNKNOWN)\b")
    for j, x in enumerate(R, 1):
        for m in rx.finditer(x):
            rid, w = m.group(1), m.group(2)
            if rid not in RECS:
                continue
            if RESW[RECS[rid]["result"]] == w:
                n_ok += 1
            else:
                n_bad += 1
                bad.append((j, rid, w, RECS[rid]["result"], lib.excerpt(x, m.start() - 60, m.end() + 40)[:160]))
    out("C1 occurrences: %d; equal to the AUDIT's result: %d; other: %d" % (n_ok + n_bad, n_ok, n_bad))
    for b in bad:
        out("C1-\t%d\t%s %s (AUDIT: %s)\t%s" % b)
    # tables with a record-ID column and a result column
    tcount = tbad = 0
    for t in TABLES:
        hdr = [h.lower() for h in t["header"]]
        rcols = [k for k, h in enumerate(hdr) if "result" in h]
        if not rcols:
            continue
        for ln, c in t["rows"]:
            if not c or not re.fullmatch(RID, c[0]):
                continue
            if c[0] not in RECS:
                continue
            for k in rcols:
                if k >= len(c):
                    continue
                tcount += 1
                exp = RESW[RECS[c[0]]["result"]]
                if not c[k].startswith(exp):
                    tbad += 1
                    out("C1-table\t%d\t%s\t%s\tcell %r (AUDIT: %s)" % (ln, lib.table_name(t), c[0], c[k][:60], exp))
    out("C1 table cells under a 'result' header with a record ID in the row's first cell: %d; other: %d" %
        (tcount, tbad))

    # C2 --------------------------------------------------------------------------------------------------------
    out("")
    out("C2. TABLE ROWS GIVING AN OIR ENTRY WITH A STATUS (header with 'Status') against the OIR (summary row or the "
        "entry's Status field)")
    L, st, en, summary, sdup, detail, ddup = V2.parse_oir()
    c2 = c2bad = 0
    for t in TABLES:
        hdr = t["header"]
        scols = [k for k, h in enumerate(hdr) if "status" in h.lower()]
        if not scols:
            continue
        for ln, c in t["rows"]:
            ids = [x for x in c[:2] if re.fullmatch(r"A11-\d\d", x)]
            if not ids:
                continue
            e = ids[0]
            vals = set()
            if e in summary:
                vals.add(summary[e]["status"])
            if e in detail:
                for k2, (l2, v2) in detail[e]["fields"].items():
                    if "status" in k2.lower():
                        vals.add(v2)
            nv = {lib.strip_markers(v).replace("**", "").strip() if hasattr(lib, "strip_markers") else v for v in vals}
            for k in scols:
                if k >= len(c):
                    continue
                c2 += 1
                cell = c[k].replace("**", "").strip()
                if not any(cell == v or cell in v or v.startswith(cell) for v in nv | vals):
                    c2bad += 1
                    out("C2-\t%d\t%s\t%s\tcell %r\tOIR %r" % (ln, lib.table_name(t), e, cell[:90],
                                                               sorted(vals)[0][:90] if vals else "-"))
    out("C2 status cells read: %d; not equal to (or not a part of) the OIR's status: %d" % (c2, c2bad))

    # C3 --------------------------------------------------------------------------------------------------------
    out("")
    out("C3. PART A ENTRIES (sections 4.1 to 4.8, '- n.n ...' lines): the labels each gives against the evidence "
        "files' labels for the statements it cites (ranges expanded; '[refined: ...]' marks left out)")
    ev = {}
    srx = re.compile(r"^\s*- (P\d-S\d{3}) \[?(FACT; INTERPRETATION|FACT|INTERPRETATION|UNKNOWN / NOT ESTABLISHED|"
                     r"HISTORICAL|KNOWN DEFECT(?: \(provisional\))?|OPEN QUESTION|OPEN FOR RAMA)\b")
    for k in lib.name_map():
        if k.startswith("A11_") and k.endswith("2026-12-12.md") and k != "A11_STUDY_2026-12-12.md":
            for x in lib.lines(k):
                m = srx.match(x)
                if m and m.group(1) not in ev:
                    ev[m.group(1)] = m.group(2)
    out("C3 statements with a label in the evidence files: %d (%s)" % (
        len(ev), ", ".join("%s %d" % (lab, sum(1 for v in ev.values() if v == lab)) for lab in
                           sorted(set(ev.values())))))
    n_e = n_eq = 0
    rows = []
    for j in range(1, len(R) + 1):
        if part_of.get(j) != "A":
            continue
        x = R[j - 1]
        m = re.match(r"^- (\d+(?:\.\d+)?(?: (?:and|to) \d+(?:\.\d+)?)?)[ :]", x)
        if not m or IN_TABLE.get(j):
            continue
        n_e += 1
        body = drop_refined(x)
        g = re.search(r"\(([^()]*)\): ", body)
        group = g.group(1) if g else ""
        G = set(LAB_RX.findall(group))
        # explicit attributions in the group: a label followed by IDs, up to the next label
        attr = {}
        marks = list(LAB_RX.finditer(group))
        for k, mm in enumerate(marks):
            seg = group[mm.end():marks[k + 1].start() if k + 1 < len(marks) else len(group)]
            for sid in expand_ids(seg):
                attr[sid] = mm.group(1)
        for mm in re.finditer(r"\b(P\d-S\d{3})(?: to P\d-S\d{3})? \((" + "|".join(re.escape(z) for z in LABELS) +
                              r")\)", body):
            for sid in expand_ids(mm.group(0)):
                attr[sid] = mm.group(2)
                G.add(mm.group(2))
        ids = expand_ids(body)
        E = {}
        for sid in ids:
            lab = ev.get(sid)
            if lab:
                for part in lab.split("; "):
                    E.setdefault(part, []).append(sid)
        att_bad = [(s, a, ev.get(s)) for s, a in attr.items() if ev.get(s) and a not in ev.get(s).split("; ")]
        Ek = set(E)
        missing = sorted(Ek - G)
        extra = sorted(G - Ek - {"OPEN FOR RAMA"}) if Ek else []
        unlabelled = [s for s in ids if s not in ev]
        ok = not missing and not extra and not att_bad
        n_eq += ok
        rows.append((j, m.group(1), sorted(G), {k: len(v) for k, v in E.items()}, missing,
                     {k: E[k][:6] for k in missing}, extra, att_bad[:5], len(ids), len(unlabelled), ok))
    out("C3 entries: %d; labels given = the labels of the statements cited (and every explicit attribution equal): "
        "%d; other: %d" % (n_e, n_eq, n_e - n_eq))
    for r in rows:
        if not r[-1]:
            out("C3-\tline %d\t%s\tgives %s\tstatements cited %d (%d without a label line): %s\tlabels not given: %s "
                "%s\tgiven, not on a statement: %s\tattributions differing: %s" % (
                    r[0], r[1], r[2], r[8], r[9], r[3], r[4], r[5], r[6], r[7]))
    for r in rows:
        if r[-1]:
            out("C3=\tline %d\t%s\tgives %s\tstatements %s" % (r[0], r[1], r[2], r[3]))
    # C3b: the labels the STUDY subsection itself writes (at a bullet's start, or after '. ' or '; ', before ':')
    out("")
    out("C3b. THE SAME ENTRIES AGAINST THE LABELS THE STUDY SUBSECTION ITSELF WRITES (label markers 'LABEL:' or "
        "'LABEL (...):' at a bullet's start or after '. ' or '; ')")
    S = lib.lines("STUDY")
    heads = []
    for k, x in enumerate(S, 1):
        m = re.match(r"^(#{2,3}) (\d+(?:\.\d+)?)\.? ", x)
        if m:
            heads.append((k, len(m.group(1)), m.group(2)))
    span = {}
    for n, (k, lvl, num) in enumerate(heads):
        end = len(S)
        for k2, lvl2, _ in heads[n + 1:]:
            if lvl2 <= lvl:
                end = k2 - 1
                break
        span[num] = (k, end)
    alt = "|".join(re.escape(z) for z in LABELS)
    mk = re.compile(r"(?:^\s*- |\. |; |\(|^)((?:" + alt + r")(?:(?: and |; |, )(?:" + alt + r"))*)(?: \([^()]*\))?:"
                    r"|\b(?:P\d-S\d{3}(?:,| and| to)? )+\((" + alt + r")\)")
    n_eq = n_omit = n_add = 0
    c3c = []
    for r in rows:
        num = r[1]
        nums = []
        m2 = re.match(r"^(\d+)\.(\d+) (and|to) (\d+)\.(\d+)$", num)
        if m2:
            nums = ["%s.%d" % (m2.group(1), k) for k in range(int(m2.group(2)), int(m2.group(5)) + 1)]
        else:
            nums = [num]
        st_labels = set()
        for nn in nums:
            if nn in span:
                a, b = span[nn]
                for x in S[a:b]:
                    for mm in mk.finditer(x):
                        for lab in LAB_RX.findall(mm.group(1) or mm.group(2) or ""):
                            st_labels.add(lab)
        G = set(r[2])
        if G == st_labels:
            n_eq += 1
            verdict = "EQUAL"
        elif G < st_labels:
            n_omit += 1
            verdict = "the STUDY subsection also writes %s" % sorted(st_labels - G)
        else:
            n_add += 1
            verdict = "the entry gives %s, which the STUDY subsection does not write as a label (it writes %s)" % (
                sorted(G - st_labels), sorted(st_labels))
        out("C3b\tline %d\t%s\tentry %s\tSTUDY %s\t%s" % (r[0], num, sorted(G), sorted(st_labels), verdict))
        both = sorted((st_labels & set(r[3])) - G)
        if both and not re.match(r"^\d+\.\d+ (and|to) ", num):
            c3c.append((r[0], num, sorted(G), both, {k: r[5].get(k, []) for k in both}, r[3]))
    out("C3b entries: %d; equal to the STUDY subsection's labels: %d; the subsection writes more: %d; other: %d" % (
        len(rows), n_eq, n_omit, n_add))
    out("")
    out("C3c. ENTRIES (one STUDY subsection each) THAT LEAVE OUT A LABEL WHICH THE STUDY SUBSECTION WRITES AND WHICH "
        "THE EVIDENCE FILES GIVE TO STATEMENTS THE ENTRY CITES")
    for x in c3c:
        out("C3c\tline %d\t%s\tgives %s\tleaves out %s\tstatements so labelled (first 6): %s\tall cited: %s" % x)
    out("C3c entries: %d" % len(c3c))

    # C4 --------------------------------------------------------------------------------------------------------
    out("")
    out("C4. STUDY STATEMENTS WRITTEN WITH A LABEL NEXT TO THEM, anywhere ('P1-S158 (UNKNOWN / NOT ESTABLISHED)', "
        "'P7-S129 [...]'), against the evidence files")
    n4 = b4 = 0
    for j, x in enumerate(R, 1):
        for mm in re.finditer(r"\b(P\d-S\d{3})\b,? [\[(](" + "|".join(re.escape(z) for z in LABELS) + r")\b", x):
            sid, lab = mm.group(1), mm.group(2)
            if sid not in ev:
                continue
            n4 += 1
            if lab not in ev[sid].split("; ") and not (lab == "OPEN FOR RAMA" and sid in ("P7-S129", "P7-S130",
                                                                                         "P7-S132")):
                b4 += 1
                out("C4-\t%d\t%s %s (evidence: %s)\t%s" % (j, sid, lab, ev[sid], lib.excerpt(x, mm.start() - 50,
                                                                                         mm.end() + 30)[:140]))
    out("C4 occurrences: %d; differing from the evidence file: %d" % (n4, b4))

    # C5 --------------------------------------------------------------------------------------------------------
    out("")
    out("C5. SECTION 21 (UNKNOWN items carried forward): record IDs named there and their AUDIT result; STUDY items")
    a = [j for j, x in enumerate(R, 1) if x.startswith("## 21.")][0]
    b = [j for j, x in enumerate(R, 1) if x.startswith("## 22.")][0]
    ids = sorted(set(re.findall(r"\b" + RID + r"\b", "\n".join(R[a - 1:b - 1]))))
    res = {}
    for rid in ids:
        res.setdefault(RECS[rid]["result"] if rid in RECS else "(no record)", []).append(rid)
    out("C5 record IDs in section 21 (lines %d to %d): %d; by AUDIT result: %s" % (
        a, b - 1, len(ids), {k: (len(v), v if k != "UNKNOWN" else "") for k, v in res.items()}))
    uitems = sorted(set(re.findall(r"\bA11-U-\d\d\b", "\n".join(R[a - 1:b - 1]))))
    out("C5 STUDY items A11-U-nn named in section 21: %d (%s to %s)" % (len(uitems), uitems[0] if uitems else "-",
                                                                     uitems[-1] if uitems else "-"))
    h = lib.write_raw("V05_parts.txt", OUT)
    print("V05: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
