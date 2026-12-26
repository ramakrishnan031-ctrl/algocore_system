"""Document 04, section 4, step 9: reconcile the A14 findings with the evidence and the registers, by program, from the
files committed at A14_BASE only. Prints one line per check: PASS / DIFF with the figures. step9.py OUT_JSON"""
import json
import sys
sys.path.insert(0, "/home/user/a14/m5/tools")
from m5lib import *
from collections import Counter
R, M, S15, A, G = records(), match_rows(), section15(), afr_rows(), groups()
summ, ent = oir()
PT, UN = points()
ST = statements()
ISR, ICR = is_rows()
PX = "|".join(PARTS)
RX = rf"\b(?:{PX})-\d\d\b"
RXP = rf"(?:{PX})-"
EVX = "|".join(EV)
fails = nchk = 0


def chk(code, what, ok, detail=""):
    global fails, nchk
    nchk += 1
    if not ok:
        fails += 1
    print(f"{code} {'PASS' if ok else 'DIFF'} {what}" + (f": {detail}" if detail else ""))


def own_ids(t):
    """record IDs of A14 in a text; IDs that carry another topic's number (A13 OW-01) are left out"""
    return re.findall(RX, re.sub(r"\bA\d\d (?:[A-Z]{2}-\d\d[a-z]?(?:, | and )?)+", "", t))


def short_ids(t):
    """'SV-31, 33' and 'WT-01 to 10, 14' written out"""
    out, pre = set(), None
    t = re.sub(r"\bA\d\d [A-Z]{2}-\d+[a-z]?", "", t)
    for m in re.finditer(rf"({RXP})?(\d\d)(?: to (?:{RXP})?(\d\d))?", t):
        if m[1]:
            pre = m[1]
        elif pre is None or not re.search(r"(?:, | and )$", t[:m.start()]):
            continue
        for k in range(int(m[2]), int(m[3] or m[2]) + 1):
            out.add(f"{pre}{k:02d}")
    return out


split_title = lambda t: (lambda m: (t[:m.start()], m[1]))(re.search(r" \(((?:ISSUE|UNKNOWN)[^()]*(?:\([^()]*\)[^()]*)*)\)$", t))
RC = lambda k: R[k]["f"]["Result and classification"][1]
kind = {k: ("ISSUE" if RC(k).startswith("ISSUE") else "UNKNOWN" if RC(k).startswith("UNKNOWN / NOT ESTABLISHED") else "?") for k in R}
TOT = (42, 5, 50, 97, 4, 2, 34, 2, 10, 10)
# C1 totals
by = {p: (sum(kind[k] == "ISSUE" for k in R if k[:2] == p), sum(kind[k] == "UNKNOWN" for k in R if k[:2] == p),
          sum(k[:2] == p for k in M)) for p in PARTS}
tab = {}
for n, l in section("AUDIT", "### 16.1 "):
    m = re.match(rf"^\| ({PX}) \|", l)
    if m:
        tab[m[1]] = tuple(int(x) for x in cells(l)[1:])
    if l.startswith("| **Total**"):
        tab["T"] = tuple(int(x.strip("*")) for x in cells(l)[1:])
chk("C1a", "record blocks and MATCH rows against AUDIT 16.1, by part",
    all(tab[p][:3] == by[p] and tab[p][3] == sum(by[p]) for p in PARTS) and tab["T"] == TOT and "?" not in kind.values()
    and tuple(sum(tab[p][x] for p in PARTS) for x in range(10)) == tab["T"], str(by))
chk("C1b", "no ID both a record and a MATCH row; 97 distinct IDs", not set(R) & set(M) and len(R) + len(M) == 97)
chk("C1c", "every record has the eleven fields", all(list(r["f"]) == FIELDS for r in R.values()), str([k for k, r in R.items() if list(r["f"]) != FIELDS]))
kd = {}
for k in R:
    if kind[k] != "ISSUE":
        continue
    res, rc = split_title(R[k]["title"])[1], RC(k)
    kd[k] = ("contested" if "KNOWN DEFECT contested" in res else "given" if "KNOWN DEFECT (provisional)" in res else
             "not considered" if re.search(r"KNOWN DEFECT:? not considered", rc) else
             "considered" if "KNOWN DEFECT considered" in rc and "Not given" in rc else "?")
kc = {p: tuple(sum(v == x for k, v in kd.items() if k[:2] == p) for x in ("given", "contested", "considered", "not considered")) for p in PARTS}
chk("C1d", "KNOWN DEFECT positions against AUDIT 16.1, by part", all(tab[p][4:8] == kc[p] for p in PARTS), str(kc) + str([k for k in kd if kd[k] == "?"]))
given = [k for k in R if kd.get(k) == "given"]
con = [k for k in R if kd.get(k) == "contested"]
chk("C1e", "the records with a label and the contested ones are those that AUDIT 1.6 names", given == ["SV-01", "DV-01", "WT-01", "NC-01"] and con == ["DV-02", "WT-05"]
    and "KNOWN DEFECT (provisional) given 4** (SV-01, DV-01, WT-01 and NC-01); **contested 2** (DV-02 and WT-05)" in T["AUDIT"])
sev = {p: tuple(sum(w in split_title(R[k]["title"])[1] for k in R if k[:2] == p and kind[k] == "ISSUE") for w in ("minor", "latent")) for p in PARTS}
chk("C1f", "severity words 'minor' and 'latent' against AUDIT 16.1", all(tab[p][8:10] == sev[p] for p in PARTS), str(sev))
nz = lambda s: s.replace(" (minor", ", minor").replace(" (latent", ", latent")
bad = [k for k in R if kind[k] == "ISSUE" and not nz(RC(k)).startswith(split_title(R[k]["title"])[1].split(";")[0])]
chk("C1g", "the result in the title opens the record's result field", not bad, str(bad))
# C2 AUDIT section 15 and AFR
bad = [k for k in R if k in S15 and split_title(R[k]["title"]) != (S15[k]["finding"], S15[k]["result"])]
chk("C2a", "AUDIT 15 rows = record blocks (IDs, finding, result)", list(S15) == list(R) and not bad, str(bad))
chk("C2b", "AFR rows = record blocks, one to one", list(A) == list(R), f"{len(A)} rows")
bad = [k for k, (n, c) in A.items() if c[3] != S15[k]["finding"] or c[1] != S15[k]["comp"]]
chk("C2c", "AFR component and finding cells = AUDIT 15", not bad, str(bad))
bad, nref = [], 0
u = lambda s: s.replace("\\|", "|").rstrip()
for k, (n, c) in A.items():
    f = R[k]["f"]
    for cell, fld in ((c[2], "Area and flow"), (c[4], "Issue category")):
        if cell.rstrip() != u(f[fld][1]):
            bad.append((k, fld))
    for cell, fld in ((c[6], "Intended behaviour and source"), (c[7], "Actual code path"), (c[8], "Actual behaviour and effective value"),
                      (c[9], "Evidence"), (c[10], "Result and classification"), (c[11], "Severity or impact")):
        m = re.search(r" \(AUDIT line (\d+)\)$", cell)
        if not m or cell[:m.start()] != u(f[fld][1]):
            bad.append((k, fld, "text"))
        elif int(m[1]) != f[fld][0]:
            bad.append((k, fld, "line"))
        else:
            nref += 1
chk("C2d", "AFR cells that quote the AUDIT = the AUDIT's fields word for word and in full, with the right line; six references in each row", not bad and nref == 6 * len(A), f"{nref} references; {bad[:6]}")
sec = dict(zip(PARTS, ("5.2", "6.2", "7.2", "8.2", "9.2", "10.2", "11.2")))
bad = [k for k, (n, c) in A.items() if c[5] != f"{sec[k[:2]]}, {k}"]
chk("C2e", "the AFR cell 'AUDIT record' names the record and its section", not bad, str(bad))
# C3 groups
allg = [i for g in G for i in g["ids"]]
chk("C3a", "8 groups divide the 42 ISSUE records, each once", len(G) == 8 and Counter(allg) == Counter({k: 1 for k in R if kind[k] == "ISSUE"})
    and all(g["n"] == len(g["ids"]) for g in G))
gid = {i: g["id"] for g in G for i in g["ids"]}
bad, trt = [], {}
for k, (n, c) in A.items():
    t = c[13]
    if kind[k] == "ISSUE":
        m = re.match(r"A14 group (G\d+), T1: carried forward as a Phase 2 input", t)
        if not m or m[1] != gid[k] or c[14] != "T1 AGREED — CARRIED FORWARD TO PHASE 2" or f"group {gid[k]};" not in c[12]:
            bad.append((k, t[:80], c[14][:60]))
        else:
            trt[k] = "T1"
    elif not t.startswith("Not applicable — no treatment") or not c[14].startswith("UNKNOWN / NOT ESTABLISHED"):
        bad.append((k, t[:80], c[14]))
chk("C3b", "treatment, discussion and status cells of the 47 rows are complete, name the right group and never say plain AGREED", not bad, str(bad[:6]))
bad = [g["id"] for g in G if not g["text"].startswith("Rama's choice: T1, carry forward as a Phase 2 input.") or "CARRIED FORWARD - NOT APPROVED" not in g["text"]]
chk("C3c", "each group line gives T1 and one consideration, not approved", not bad, str(bad))
chk("C3d", "treatments: T1 for 42, none T2 or T3", len(trt) == 42 and set(trt.values()) == {"T1"})
tcr_i = next(k for k, l in enumerate(L["TCR"]) if l.startswith("## A14 — "))
tcr_j = next((k for k in range(tcr_i + 1, len(L["TCR"])) if L["TCR"][k].startswith("## ")), len(L["TCR"]))
tc = {cells(l)[0]: cells(l)[1] for l in L["TCR"][tcr_i:tcr_j] if l.startswith("| ") and len(cells(l)) == 2}
chk("C3e", "the Topic Completion Register gives the same treatments and the limit of T1", "T1 for all 8 groups (42 findings)" in tc["Issues raised with Rama"]
    and "finally accepts or approves no underlying finding, interpretation or proposed future-system treatment" in tc["Issues raised with Rama"])
# C4 OIR
chk("C4a", "OIR: 4 summary rows and 4 entries, A14-01 to A14-04", list(summ) == list(ent) == [f"A14-{i:02d}" for i in range(1, 5)])
need = ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
bad = [(k, x) for k, e in ent.items() for x in need if not e["f"].get(x)]
chk("C4b", "each entry has question, evidence, impact, owner, next action and status (Document 05, 11.2)", not bad, str(bad))
qs, kdq = {}, {}
for n, l in section("AUDIT", "### 14.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*)$", l)
    if m:
        qs[m[1]] = (m[2], m[3])
for n, l in section("AUDIT", "### 14.2 "):
    m = re.match(r"^- \*\*KD-(\d+) \((.*?)\)\.\*\* (.*)$", l)
    if m:
        kdq[int(m[1])] = (m[2], m[3])
bad = [q for i, q in enumerate(sorted(qs), 1) if f"\"{qs[q][1]}\"" not in ent[f"A14-{i:02d}"]["f"]["Question or discrepancy"]]
chk("C4c", "A14-01 and A14-02 quote the AUDIT's two questions word for word", len(qs) == 2 and not bad, str(bad))
bad = [q for q in kdq if f"\"{kdq[q][1]}\"" not in ent[f"A14-{q + 2:02d}"]["f"]["Question or discrepancy"]]
chk("C4d", "A14-03 and A14-04 quote the AUDIT's two contested readings word for word", sorted(kdq) == [1, 2] and not bad, str(bad))
o3 = {k: re.findall(RX, summ[k][1][1]) for k in summ}
want = [re.findall(RX, qs[q][0]) for q in sorted(qs)] + [[kdq[q][0]] for q in sorted(kdq)]
chk("C4e", "records of the entries = the records of AUDIT 14.1 and 14.2; the contested ones = the AUDIT titles",
    [o3[f"A14-{i:02d}"] for i in range(1, 5)] == want and set(con) == {v[0] for v in kdq.values()}, str(o3))
chk("C4f", "all four entries are open; the treatment of their records agrees with the rows",
    all("OPEN QUESTION" in s[1][3] and "answered OPEN" in s[1][3] and all(re.search(rf"{x}:? {trt[x]}\b", s[1][3]) for x in o3[k]) for k, s in summ.items())
    and all("OPEN QUESTION" in e["f"]["Status"] for e in ent.values()))
bad = [(k, x) for k, e in ent.items() for x in o3[k] if x not in e["f"]["Status"] or gid[x] not in e["f"]["Status"] + e["f"]["Resolution"] + e["f"]["Evidence"]]
chk("C4g", "each entry's status names its records and the entry their groups", not bad, str(bad))
allo = expand(tc["Open issues"], "A14-")
inh15 = ["A01-05", "A01-10", "A02-14", "A03-04", "A03-08", "A03-11", "A03-45", "A03-49", "A04-23", "A05-03", "A05-09", "A05-46", "A05-50", "A05-51", "A05-53"]
eleven = {"IC-01": "SV-01", "IC-02": "SV-03", "IC-05": "OW-03", "IC-07": "WT-03", "IC-08": "WT-01", "IC-10": "TE-04", "IC-12": "OW-02", "IC-13": "TE-04", "IC-17": "WT-06", "IC-18": "WT-02", "IC-19": "TE-06"}
chk("C4h", "TCR entry A14 lists A14-01 to A14-04, the 15 inherited entries, the eleven conflicts and R-1 and R-2 as open; status IN PROGRESS; record not started", allo == set(ent) and tc["Status"].startswith("IN PROGRESS")
    and tc["RECONCILED TOPIC RECORD"].startswith("Not started") and all(x in tc["Open issues"] for x in inh15 + list(eleven) + ["R-1 and R-2 are OPEN too"]), str(len(allo)))
s = tc["AUDIT"]
chk("C4i", "TCR's figures of the STUDY and the AUDIT = the counted figures", all(x in s for x in ("97 records and rows (ISSUE 42, UNKNOWN / NOT ESTABLISHED 5, MATCH 50)",
    "KNOWN DEFECT (provisional) given 4 (SV-01, DV-01, WT-01 and NC-01), contested 2 (DV-02 and WT-05), considered and not given 34, not considered 2", "332 intent-source rows", "20 conflicts between sources")) and
    tuple(sum(v[x] for v in kc.values()) for x in range(4)) == (4, 2, 34, 2) and "222 statements, 16 UNKNOWN / NOT ESTABLISHED items and 52 points" in tc["STUDY"])
afrs = "\n".join(l for n, l in afr_section())
oirs = "\n".join(l for n, l in oir_section())
chk("C4j", "R-1 and R-2 stand as OPEN in the three registers, with Rama's words on each in the findings register", "R-1, OPEN." in afrs and "R-2, OPEN." in afrs and "Do not create or omit separate conflict entries yet." in afrs
    and "Do not amend A06's approved record yet." in afrs and "which Rama left OPEN" in oirs and "Point R-2, a note in A06's approved record on what NC-01 shows, is OPEN too" in oirs and "Rama answered both OPEN" in tc["Issues raised with Rama"])
# C5 points
disp = {}
for n, l in section("AUDIT", "### 2.2 "):
    m = re.match(rf"^\| ((?:{EVX})-[PU]\d\d) \| (.*) \|$", l)
    if m:
        assert m[1] not in disp
        disp[m[1]] = (own_ids(m[2]), m[2])
ids = set(R) | set(M)
chk("C5a", "52 points and 16 UNKNOWN items defined in the evidence files", len(PT) == 52 and len(UN) == 16)
s22 = "\n".join(l for n, l in section("AUDIT", "### 2.2 "))
nrec = {k: v[1] for k, v in disp.items() if not v[0]}
chk("C5b", "each has a row in AUDIT 2.2; the rows without an A14 record name a section or the earlier record that holds the point", set(disp) == set(PT) | set(UN)
    and all(re.search(r"sections? \d", v) or re.match(r"none: A\d\d ", v) for v in nrec.values()), str(nrec))
bad = [(k, x) for k, v in disp.items() for x in v[0] if x not in ids]
chk("C5c", "every record named there exists", not bad, str(bad))
bad = [k for k, v in disp.items() if k in UN and not any(kind.get(x) == "UNKNOWN" for x in v[0])]
chk("C5d", "every UNKNOWN item is held by an UNKNOWN record", not bad, str(bad))
named = {x for k, v in disp.items() for x in v[0]}
nop = sorted(k for k in R if kind[k] == "ISSUE" and k not in named)
chk("C5e", "ISSUE records that no point leads to = the list of AUDIT 2.2", nop == ["TE-02", "TE-05", "TE-06"] and
    "ISSUE records that no point leads to: TE-02, TE-05 and TE-06" in s22, str(nop))
q9 = [cells(l) for n, l in section("AUDIT", "### 2.4 ") if re.match(r"^\| (\d+|C) \|", l)]
bad = [(c[0], x) for c in q9 for x in short_ids(re.sub(r"(?:declared and never used: )?sections? \d[\d., and]*", "", c[2])) if x not in ids]
chk("C5f", "the direction's nine groups of questions, and the inherited items; records named exist", [c[0] for c in q9] == [str(i) for i in range(1, 10)] + ["C"] and not bad, str(bad))
pri = [cells(l) for n, l in section("AUDIT", "### 2.5 ") if re.match(r"^\| [A-G]: ", l)]
bad = [(c[0][:30], x) for c in pri for x in own_ids(c[1]) if x not in ids]
chk("C5g", "ChatGPT's priorities A to G; records named exist", sorted({c[0][0] for c in pri}) == list("ABCDEFG") and not bad, f"{len(pri)} rows {bad}")
t81 = [cells(l) for n, l in section("AUDIT", "### 8.1 ") if re.match(r"^\| \d+ \|", l)]
chk("C5h", "the table of calls before a further step has nos. 1 to 22; OW-01 holds all but no. 7", [int(c[0]) for c in t81] == list(range(1, 23)) and
    [c[0] for c in t81 if "OW-01" not in c[-1]] == ["7"] and "At 22 places" in R["OW-01"]["title"])
t91 = [cells(l) for n, l in section("AUDIT", "### 9.1 ") if l.startswith("| ") and not l.startswith("| Place") and not l.startswith("|---")]
t111 = [cells(l) for n, l in section("AUDIT", "### 11.1 ") if re.match(r"^\| \d+ \|", l)]
chk("C5i", "the table of calls that do not work has eleven rows, the first four the calls of CS-S042; the table of texts has 17 rows", len(t91) == 11 and "NC-01" in t91[2][-1] and [int(c[0]) for c in t111] == list(range(1, 18)), f"{len(t91)} {len(t111)}")
t26 = [cells(l) for n, l in section("AUDIT", "### 2.6 ") if re.match(r"^\| \d+ \|", l)]
kinds = {cells(l)[0]: cells(l) for n, l in section("AUDIT", "### 2.7 ") if l.startswith("| ") and "Kind" not in l}
KW = {"Intended against actual": "intended against actual", "Logic and calculation": "logic and calculation", "Flow and state": "flow and state", "Failure handling": "failure handling",
      "Consistency across components": "consistency across components", "Weakness": "weakness"}
bad = []
for kn, kw in KW.items():
    row = kinds[kn]
    cat = lambda k: re.sub(r"\(examined.*$", "", R[k]["f"]["Issue category"][1])
    have = sorted(k for k in R if kind[k] == "ISSUE" and kw in cat(k))
    if have != sorted(re.findall(RX, row[2])) or int(row[1]) != len(have):
        bad.append((kn, sorted(set(have) ^ set(re.findall(RX, row[2])))))
chk("C5j", "the kinds of Document 04, 5.3, in AUDIT 2.7 = the issue categories of the records; the twelve old defects", not bad and [int(c[0]) for c in t26] == list(range(1, 13)), str(bad))
# C6 inherited
item_rows = lambda h: [cells(l) for n, l in section("AUDIT", h) if re.match(r"^\| A\d\d \|? ?", l)]
t41 = [cells(l) for n, l in section("AUDIT", "### 4.1 ") if re.match(r"^\| A\d\d [A-Z]", l)]
t42 = [cells(l) for n, l in section("AUDIT", "### 4.2 ") if re.match(r"^\| A\d\d \|", l)]
t43 = [cells(l) for n, l in section("AUDIT", "### 4.3 ") if re.match(r"^\| A\d\d-\d\d \|", l)]
t44 = [cells(l) for n, l in section("AUDIT", "### 4.4 ") if re.match(r"^\| A\d\d \|", l)]


def led(start):
    out = []
    for n, l in section("PI", start)[1:]:
        if l.startswith("#"):
            break
        if re.match(r"^\| \d+ \|", l):
            c = cells(l)
            assert c[-1] in ("A", "R", "C"), (n, c[-1])
            out.append((c[1], c[-1], c[3]))
    return out


s21, s22_, s4 = led("### 2.1 "), led("### 2.2 "), led("## 4. ")
s3 = [cells(l)[0] for n, l in section("PI", "## 3. ") if re.match(r"^\| A\d\d-\d\d \|", l)]
cc = [Counter(d for _, d, _ in x) for x in (s21, s22_, s4)]
chk("C6a", "ledger: 104 owner-row entries (A 56, R 35, C 13), 20 of A11 (R 9, A 4, C 7), 15 register entries, 46 owner texts (R 34, A 5, C 7)", (len(s21), len(s22_), len(s3), len(s4)) == (104, 20, 15, 46)
    and cc == [Counter({"A": 56, "R": 35, "C": 13}), Counter({"R": 9, "C": 7, "A": 4}), Counter({"R": 34, "C": 7, "A": 5})], str(cc))
norm = lambda i: re.sub(r"( \([a-z(].*\)|, parts? .*)$", "", i)
items = {}
for i, d, cl in s21 + s22_ + s4:
    items.setdefault(norm(i), set()).add((d, cl.startswith("MATCH")))
chk("C6b", "103 + 20 + 46 = 169 different items, one disposition each", len(items) == 169 and all(len({d for d, _ in v}) == 1 for v in items.values()), f"{len(items)} {[i for i, v in items.items() if len({d for d, _ in v}) > 1]}")
dis = lambda d: {i for i, v in items.items() if next(iter(v))[0] == d}
chk("C6c", "AUDIT 4.1 holds the 65 items with A, each once", len(t41) == 65 and {norm(c[0]) for c in t41} == dis("A"), f"{len(t41)} {sorted({norm(c[0]) for c in t41} ^ dis('A'))}")


def from_rows(t):
    out = []
    for c in t:
        got = re.findall(r"(?:^|; )([A-Z]+-?\d+[a-z]?): ", c[2])
        assert len(got) == int(c[1]), (c[0], c[1], got)
        out += [f"{c[0]} {x}" for x in got]
    return out


r42, r44 = from_rows(t42), from_rows(t44)
chk("C6d", "AUDIT 4.2 holds the 77 items with R, each once", len(r42) == 77 and Counter(r42) == Counter(dis("R")), f"{len(r42)} {sorted(set(r42) ^ dis('R'))}")
chk("C6e", "AUDIT 4.4 holds the 27 items with C, each once", len(r44) == 27 and Counter(r44) == Counter(dis("C")), f"{len(r44)} {sorted(set(r44) ^ dis('C'))}")
own = lambda e: next(cells(l)[1] for l in L["OIR"][next(k for k, x in enumerate(L["OIR"]) if x.startswith(f"### {e} ")):] if l.startswith("| Owner |"))
allown = [m[1] for l in L["OIR"] for m in [re.match(r"^### (A\d\d-\d\d) ", l)] if m and not m[1].startswith("A14-") and re.search(r"\bA14\b", own(m[1]))]
chk("C6f", "AUDIT 4.3 holds the 15 register entries, and they are all the entries whose Owner field names A14", [c[0] for c in t43] == s3 == inh15 == allown, f"{len(allown)}")
mt = {i for i, v in items.items() if any(m for _, m in v)}
wantm = {i for i in r42 if i in mt} | {"A06 EV-23", "A16 CW-38", "A02 V-42", "A09 RE-16"}
chk("C6g", "the 49 MATCH records of AUDIT 4.5: 45 in 4.2 and the four named", len(mt) == 49 and mt == wantm, f"{len(mt)} {sorted(mt ^ wantm)}")
bad = [(c[0], x) for c in t41 + t42 + t43 + t44 for x in own_ids(" ".join(c[1:])) if x not in ids]
chk("C6h", "every A14 record named in AUDIT 4.1 to 4.4 exists", not bad, str(bad))
# C7 citations
doc = T["AUDIT"] + "\n" + T["IS"]
SX = rf"\b(?:{EVX})-"
x7 = sorted(x for x in set(re.findall(SX + r"S\d{3}\b", doc)) if x not in ST)
chk("C7a", "every STUDY statement ID named in the AUDIT and the intent-sources file exists", not x7, str(x7))
isc = {x for x in set(re.findall(r"\bIS-\d{3}\b", doc)) if x not in ISR}
icc = set(re.findall(r"(?<!A\d\d )\bIC-\d\d\b(?!\d)", doc)) - set(ICR)
gaps = {f"IS-{i:03d}" for i in range(1, 359)} - set(ISR)
chk("C7b", "every IS and IC number named exists", not icc and not isc and len(ISR) == 332, f"IS {sorted(isc)}; IC {sorted(icc)}; numbers not used {len(gaps)}")
x7 = sorted(x for x in set(re.findall(SX + r"[SPU]\d{2,3}\b", T["STUDY"])) if x not in ST and x not in PT and x not in UN)
chk("C7c", "every statement, point and UNKNOWN ID named in the STUDY exists", not x7, str(x7))
def foreign(t):
    """drop the IDs of other topics, lists behind one topic number included"""
    return re.sub(r"\bA(?:0\d|1[0-35-9]|20) (?:AUDIT )?[A-Z]{1,2}-\d+[a-z]?(?:(?:, | and | to )[A-Z]{1,2}-\d+[a-z]?)*", "", t)
x7 = sorted(set(re.findall(RX, foreign(T["IS"]))) - ids)
chk("C7d", "every record named in the intent-sources file exists", not x7, str(x7))
x7 = sorted(set(re.findall(RX, foreign("\n".join(l for l in L["AUDIT"] if not re.match(r"^\| A\d\d \|", l))))) - ids)
chk("C7e", "every record named in the AUDIT exists, JN-05 apart, which AUDIT 1.7 gives as not used", x7 == ["JN-05"], str(x7))
# C8 conflicts
blk = lambda x: R[x]["title"] + " ".join(v[1] for v in R[x]["f"].values()) if x in R else " ".join(M[x][1])
icb = [(k, x) for k, (n, c) in ICR.items() for x in re.findall(RX, c[-1]) if x in ids and k not in expand(blk(x), "IC-")]
chk("C8a", "20 conflicts; each record named in a conflict row names the conflict", len(ICR) == 20 and not icb, str(icb))
isb = [(k, x) for k, (n, c) in ISR.items() for x in re.findall(RX, foreign(c[-1])) if x in ids and not c[-1].startswith("no record") and k not in expand(blk(x), "IS-")]
chk("C8b", "332 rows; each record named in an IS row cites that row", len(ISR) == 332 and not isb, f"{len(isb)} {isb[:30]}")
s143 = " ".join(l for n, l in section("AUDIT", "### 14.3 "))
r1 = next(l for n, l in afr_section() if l.startswith("R-1, OPEN."))
bad = []
for k, v in eleven.items():
    if v not in ICR[k][1][-1] or k not in A[v][1][12] or not re.search(rf"{k}\b", s143) or not re.search(rf"{k}(?: and IC-13)? with {v}|IC-10 and {k} with {v}", r1):
        bad.append(k)
chk("C8c", "the eleven conflicts without a question stand with the same record in AUDIT 14.3, in the conflict rows, in the register's section and in the rows' discussion cells", not bad and
    sorted(expand(s143[s143.index("The other eleven"):], "IC-")) == sorted(eleven), str(bad))
rest = {"IC-03": "Q-01", "IC-14": "Q-02", "IC-04": "SV-34", "IC-06": "WT-31", "IC-09": "WT-30", "IC-15": "SV-33", "IC-20": "TE-30", "IC-11": "DV-10", "IC-16": "A03 H-14"}
chk("C8d", "the other nine: two with a question, five where a later text names the change, two that rest on another record", set(rest) | set(eleven) == set(ICR) and all(k in s143 and v in s143 for k, v in rest.items()))
# C9 AUDIT section 12
s12 = " ".join(l for n, l in section("AUDIT", "## 12. "))
want = ["NS-P12", "NS-S027", "SW-S011", "SW-S029", "SW-S032", "SW-S040", "CS-S050", "CS-S081", "CS-S082", "CM-S009", "CM-S025", "CM-S031", "SR-S061"]
bul = [l for n, l in section("AUDIT", "## 12. ") if l.startswith("  - ")]
chk("C9", "AUDIT 12 names 13 statements or points to correct or to condition; all exist, and so do the records", [re.match(rf"  - ((?:{EVX})-[SP]\d+)", l)[1] for l in bul] == want
    and all(w in ST or w in PT for w in want) and not [x for x in own_ids(s12) if x not in ids], str(len(want)))
# C10 files unchanged since their commits
for k, c in [(k, "8c7fcaa0") for k in ("STUDY",) + EV] + [("AUDIT", "48c7d8ea"), ("IS", "48c7d8ea")]:
    old = subprocess.run(["git", "-C", REPO, "show", f"{c}:{P[k]}"], check=True, capture_output=True).stdout
    chk("C10 " + k, f"unchanged since {c}", hashlib.sha256(old).hexdigest() == SHA[k], SHA[k][:8])
# C11 coverage
s29 = "\n".join(l for n, l in section("AUDIT", "### 2.9 "))
cit = set()
for pre in EV:
    cit |= expand(T["AUDIT"].replace(s29, ""), pre + "-S")
unc = sorted(s for s in ST if s not in cit)
cn = Counter(s[:2] for s in ST)
w29 = sorted(set(re.findall(rf"\b(?:{EVX})-S\d{{3}}\b", "\n".join(l for l in s29.split("\n") if l.startswith("|")))))
chk("C11a", "every statement is cited in the AUDIT, ranges expanded, but the 22 that AUDIT 2.9 names", len(ST) == 222 and unc == w29 and len(unc) == 22, f"{len(ST)} {len(unc)} {sorted(set(unc) ^ set(w29))}")
chk("C11b", "statements by file: 54, 47, 34, 28, 28, 17, 14", [cn[k] for k in EV] == [54, 47, 34, 28, 28, 17, 14], str(dict(cn)))
nocite = sorted(k for k in ISR if k not in expand(T["AUDIT"].replace(s29, ""), "IS-"))
n29 = sorted(set(re.findall(r"IS-\d{3}", s29)))
more = {k: ISR[k][1][-1] for k in nocite if k not in n29}
viaic = [k for k, v in more.items() if re.fullmatch(r"IC-\d\d", v) and k in expand(ICR[v][1][1], "IS-")]
via4 = [k for k, v in more.items() if v == "section 4"]
chk("C11c", "the 13 intent rows that AUDIT 2.9 names are cited by no record, and each gives its reason; 13 more are not named by number in the AUDIT: eleven stand behind a conflict, two in section 4 of their own file",
    len(n29) == 13 and set(n29) <= set(nocite) and all(ISR[k][1][-1].startswith("no record") for k in n29) and len(viaic) == 11 and via4 == ["IS-232", "IS-295"] and len(nocite) == 26, f"{len(nocite)}; {viaic}; {via4}; {[k for k in n29 if not ISR[k][1][-1].startswith('no record')]}")
# C12 handoffs AUDIT section 13
h9 = [cells(l) for n, l in section("AUDIT", "## 13. ") if re.match(r"^\| A\d\d", l)]
bad = [x for r in h9 for x in re.findall(RX, r[-1]) if x not in ids]
chk("C12", "hand-off rows of AUDIT 13; records named exist", not bad and [r[0] for r in h9] == ["A%02d" % i for i in (1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20)], f"{len(h9)} rows {bad}")
pairs, back = [], []
rows9 = {r[0]: re.findall(RX, r[-1]) for r in h9}
fld = lambda x: R[x]["f"]["Owner"][1] if x in R else M[x][1][-1]
for t, xs in rows9.items():
    for x in xs:
        if not re.search(rf"\b{t}\b", fld(x)):
            pairs.append((t, x, t in blk(x)))
for x in R:
    o = re.sub(r"\bA\d\d [A-Z]{1,2}-\d+", "", R[x]["f"]["Owner"][1])
    for t in sorted(set(re.findall(r"\bA\d\d\b", o)) - {"A14"}):
        if x not in rows9.get(t, []):
            back.append((x, t))
print("    C12 pairs whose Owner field does not name the topic (last: the record names it elsewhere):", len(pairs), pairs)
print("    Owner names a topic that the hand-off row does not give:", len(back), back)
# C13 line references
sn = next(l for l in L["AUDIT"] if l.startswith("- Short names are those of the STUDY"))
N = dict(re.findall(r"\b([A-Z]{2,4}) `([^`]+)`", sn))
LEG = "/home/user/a14/plain"
EXC = re.compile(r"(^|/)(\.env[^/]*|accounts\.csv|[^/]*token[^/]*\.json|[^/]*\.local\.yaml|step2_cleanup_env_files\.txt)$")
_len = {}


def there(f):
    return not EXC.search(f) and os.path.isfile(f"{LEG}/{f}")


def flen(f):
    if f not in _len:
        _len[f] = len(open(f"{LEG}/{f}", "rb").read().decode("utf-8", "replace").split("\n"))
    return _len[f]


assert all(there(f) for f in N.values()), (len(N), [f for f in N.values() if not there(f)])
tot, bad = 0, []
LR = r"(L\d+(?:-\d+)?(?:(?:, | and |; )L\d+(?:-\d+)?)*)"
for k, r in list(R.items()) + [(k, {"f": {"row": (n, " ".join(c))}}) for k, (n, c) in M.items()]:
    for f_, (n, tx) in r["f"].items():
        hits = [(N[m[1]], m[2], m[0]) for m in re.finditer(r"\b(" + "|".join(sorted(N, key=len, reverse=True)) + r") " + LR, tx)]
        hits += [(m[1], m[2], m[0]) for m in re.finditer(r"`([^`\s]+)` " + LR.replace("| and |; ", "| and "), tx) if there(m[1])]
        for f, refs, whole in hits:
            for a, b in re.findall(r"L(\d+)(?:-(\d+))?", refs):
                tot += 1
                if int(b or a) > flen(f) or int(b or a) < int(a):
                    bad.append((k, whole))
chk("C13", "line references of the 97 records lie inside the baseline files", not bad, f"{tot} references in {len(_len)} files, {len(N)} short names; {bad}")
# versions of the registers: the last "... version" of each revision history
ORD = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9}
TENS = {"twent": 20, "thirt": 30, "fort": 40, "fift": 50, "sixt": 60, "sevent": 70, "eight": 80, "ninet": 90}
vers = {}
for k in ("AFR", "OIR", "DR", "TCR"):
    h = next(l for l in L[k] if l.startswith("**Revision history:**"))
    w = re.findall(r"([A-Z][a-z]+(?:-[a-z]+)*) version, \d{4}-\d\d-\d\d", h)[-1].lower()
    x = 100 if w.startswith("hundred") or "hundred" in w else 0
    last = w.split("-")[-1]
    if last in ORD:
        x += ORD[last] + sum(v for t, v in TENS.items() if any(q.startswith(t) and q != last for q in w.split("-")))
    else:
        x += next(v for t, v in TENS.items() if last.startswith(t))
    sfx = {1: "st", 2: "nd", 3: "rd"}.get(x % 10 if x % 100 not in (11, 12, 13) else 0, "th")
    vers[k] = f"{x}{sfx} version"
chk("V", "register versions read from the files", (vers["AFR"], vers["OIR"], vers["DR"], vers["TCR"]) == ("89th version", "98th version", "56th version", "182nd version"), str(vers))
print("CHECKS", nchk, "FAILS", fails)
json.dump({"checks": nchk, "fails": fails, "nref": nref, "nline": tot, "versions": vers, "pairs": pairs, "back": back, "isb": isb}, open(sys.argv[1], "w"), indent=1)
