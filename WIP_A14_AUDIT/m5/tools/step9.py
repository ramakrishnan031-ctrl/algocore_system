"""Document 04, section 4, step 9: reconcile the A20 findings with the evidence and the registers, by program, from the
files committed at A20_BASE only. Prints one line per check: PASS / DIFF with the figures. step9.py OUT_JSON"""
import json
import sys
sys.path.insert(0, "/home/user/a14/m5/tools")
from m5lib import *
from collections import Counter
R, M, S13, A, G = records(), match_rows(), section13(), afr_rows(), groups()
summ, ent = oir()
PT, UN = points()
ST = statements()
ISR, ICR = is_rows()
PX = "TR|NT|CH|FX|LG"
RX = rf"\b(?:{PX})-\d\d\b"
RXP = rf"(?:{PX})-"
fails = nchk = 0


def chk(code, what, ok, detail=""):
    global fails, nchk
    nchk += 1
    if not ok:
        fails += 1
    print(f"{code} {'PASS' if ok else 'DIFF'} {what}" + (f": {detail}" if detail else ""))


def split_title(t):
    m = re.search(r" \(((?:ISSUE|UNKNOWN)[^()]*(?:\([^()]*\)[^()]*)*)\)$", t)
    return t[:m.start()], m[1]


RC = lambda k: R[k]["f"]["Result and classification"][1]
kind = {k: ("ISSUE" if RC(k).startswith("ISSUE") else "UNKNOWN" if RC(k).startswith("UNKNOWN / NOT ESTABLISHED") else "?") for k in R}
TOT = (19, 3, 42, 64, 0, 1, 16, 2, 3, 1)
# C1 totals
by = {p: (sum(kind[k] == "ISSUE" for k in R if k[:2] == p), sum(kind[k] == "UNKNOWN" for k in R if k[:2] == p),
          sum(k[:2] == p for k in M)) for p in PARTS}
tab = {}
for n, l in section("AUDIT", "### 14.1 "):
    m = re.match(rf"^\| ({PX}) \|", l)
    if m:
        tab[m[1]] = tuple(int(x) for x in cells(l)[1:])
    if l.startswith("| **Total**"):
        tab["T"] = tuple(int(x.strip("*")) for x in cells(l)[1:])
chk("C1a", "record blocks and MATCH rows against AUDIT 14.1, by part",
    all(tab[p][:3] == by[p] and tab[p][3] == sum(by[p]) for p in PARTS) and tab["T"] == TOT and "?" not in kind.values()
    and tuple(sum(tab[p][x] for p in PARTS) for x in range(10)) == tab["T"], str(by))
chk("C1b", "no ID both a record and a MATCH row; 64 distinct IDs", not set(R) & set(M) and len(R) + len(M) == 64)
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
chk("C1d", "KNOWN DEFECT positions against AUDIT 14.1, by part", all(tab[p][4:8] == kc[p] for p in PARTS), str(kc) + str([k for k in kd if kd[k] == "?"]))
con = [k for k in R if kd.get(k) == "contested"]
sev = {p: tuple(sum(w in split_title(R[k]["title"])[1] for k in R if k[:2] == p and kind[k] == "ISSUE") for w in ("minor", "latent")) for p in PARTS}
chk("C1e", "severity words 'minor' and 'latent' against AUDIT 14.1", all(tab[p][8:10] == sev[p] for p in PARTS), str(sev))
nz = lambda s: s.replace(" (minor)", ", minor").replace(" (latent)", ", latent")
bad = [k for k in R if kind[k] == "ISSUE" and not nz(RC(k)).startswith(split_title(R[k]["title"])[1].split(";")[0])]
chk("C1f", "the result in the title opens the record's result field", not bad, str(bad))
# C2 AUDIT section 13 and AFR
bad = [k for k in R if k in S13 and split_title(R[k]["title"]) != (S13[k]["finding"], S13[k]["result"])]
chk("C2a", "AUDIT 13 rows = record blocks (IDs, finding, result)", set(S13) == set(R) and not bad, str(bad))
chk("C2b", "AFR rows = record blocks, one to one", set(A) == set(R), f"{len(A)} rows")
bad = [k for k, (n, c) in A.items() if c[3] != S13[k]["finding"] or c[1] != S13[k]["comp"]]
chk("C2c", "AFR component and finding cells = AUDIT 13", not bad, str(bad))
bad = []
FULL = ("CH-06", "CH-07")
for k, (n, c) in A.items():
    f = R[k]["f"]
    u = lambda s: s.replace("\\|", "|").rstrip()
    for cell, fld in ((c[2], "Area and flow"), (c[4], "Issue category")):
        if cell.rstrip() != u(f[fld][1]):
            bad.append((k, fld))
    for cell, fld in ((c[7], "Actual code path"), (c[9], "Evidence"), (c[10], "Result and classification"), (c[11], "Severity or impact")):
        if re.sub(r" \(AUDIT lines? [\d, and]+\)$", "", cell) != u(f[fld][1]):
            bad.append((k, fld))
    for cell, fld in ((c[6], "Intended behaviour and source"), (c[8], "Actual behaviour and effective value")):
        x = re.sub(r" \(AUDIT lines? [\d, and]+\)$", "", cell)
        cut = x.endswith("(…)")
        x = re.sub(r" ?\(…\)$", "", x)
        if not (u(f[fld][1]).startswith(x) and (cut or u(f[fld][1]) == x)) or (cut and k in FULL and fld.startswith("Actual")):
            bad.append((k, fld))
chk("C2d", "AFR cells that quote the AUDIT = the AUDIT's fields word for word (or their marked opening); the actual behaviour of CH-06 and CH-07 in full", not bad, f"{bad[:12]} n={len(bad)}")
bad, nref = [], 0
for k, (n, c) in A.items():
    for cell, fld in zip(c, (None, None, "Area and flow", None, "Issue category", None, "Intended behaviour and source", "Actual code path",
                             "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact")):
        for x in re.findall(r"\(AUDIT line (\d+)\)$", cell):
            nref += 1
            if int(x) != R[k]["f"][fld][0]:
                bad.append((k, fld, x))
chk("C2e", "each AFR 'AUDIT line N' is the line of that field; six references in each row", not bad and nref == 6 * len(A), f"{nref} references; {bad[:5]}")
# C3 groups
allg = [i for g in G for i in g["ids"]]
chk("C3a", "6 groups divide the 19 ISSUE records, each once", len(G) == 6 and Counter(allg) == Counter({k: 1 for k in R if kind[k] == "ISSUE"})
    and all(g["n"] == len(g["ids"]) for g in G))
gid = {i: g["id"] for g in G for i in g["ids"]}
bad, trt = [], {}
for k, (n, c) in A.items():
    t = c[13]
    if kind[k] == "ISSUE":
        m = re.match(r"A20 group (G\d+), T1: carried forward as a Phase 2 input", t)
        if not m or m[1] != gid[k] or c[14] != "T1 AGREED — CARRIED FORWARD TO PHASE 2" or f"group {gid[k]};" not in c[12]:
            bad.append((k, t[:80], c[14][:60]))
        else:
            trt[k] = "T1"
    elif not t.startswith("Not applicable — no treatment") or not c[14].startswith("UNKNOWN / NOT ESTABLISHED"):
        bad.append((k, t[:80], c[14]))
chk("C3b", "treatment, discussion and status cells of the 22 rows are complete, name the right group and never say plain AGREED", not bad, str(bad[:6]))
bad = [g["id"] for g in G if not g["text"].startswith("Rama's choice: T1, carry forward as a Phase 2 input.") or "CARRIED FORWARD - NOT APPROVED" not in g["text"]]
chk("C3c", "each group line gives T1 and one consideration, not approved", not bad, str(bad))
chk("C3d", "treatments: T1 for 19, none T2 or T3", len(trt) == 19 and set(trt.values()) == {"T1"})
tcr_i = next(k for k, l in enumerate(L["TCR"]) if l.startswith("## A20 — "))
tcr_j = next((k for k in range(tcr_i + 1, len(L["TCR"])) if L["TCR"][k].startswith("## ")), len(L["TCR"]))
tc = {cells(l)[0]: cells(l)[1] for l in L["TCR"][tcr_i:tcr_j] if l.startswith("| ") and len(cells(l)) == 2}
chk("C3e", "the Topic Completion Register gives the same treatments and the limit of T1", "T1 for all 6 groups (19 findings)" in tc["Issues raised with Rama"]
    and "finally accepts or approves no underlying finding, interpretation or proposed future-system treatment" in tc["Issues raised with Rama"])
# C4 OIR
chk("C4a", "OIR: 4 summary rows and 4 entries, A20-01 to A20-04", list(summ) == list(ent) == [f"A20-{i:02d}" for i in range(1, 5)])
need = ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
bad = [(k, x) for k, e in ent.items() for x in need if not e["f"].get(x)]
chk("C4b", "each entry has question, evidence, impact, owner, next action and status (Document 05, 11.2)", not bad, str(bad))
qs, kdq = {}, {}
for n, l in section("AUDIT", "### 12.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*)$", l)
    if m:
        qs[m[1]] = (m[2], m[3])
for n, l in section("AUDIT", "### 12.2 "):
    m = re.match(r"^- \*\*KD-(\d+) \((.*?)\)\.\*\* (.*)$", l)
    if m:
        kdq[int(m[1])] = (m[2], m[3])
bad = [q for i, q in enumerate(sorted(qs), 1) if f"\"{qs[q][1]}\"" not in ent[f"A20-{i:02d}"]["f"]["Question or discrepancy"]]
chk("C4c", "A20-01 to A20-03 quote the AUDIT's three questions word for word", len(qs) == 3 and not bad, str(bad))
bad = [q for q in kdq if f"\"{kdq[q][1]}\"" not in ent[f"A20-{q + 3:02d}"]["f"]["Question or discrepancy"]]
chk("C4d", "A20-04 quotes the AUDIT's contested reading word for word", sorted(kdq) == [1] and not bad, str(bad))
o3 = {k: re.findall(RX, summ[k][1][1]) for k in summ}
want = [re.findall(RX, qs[q][0]) for q in sorted(qs)] + [[kdq[q][0]] for q in sorted(kdq)]
chk("C4e", "records of the entries = the records of AUDIT 12.1 and 12.2; the contested one = the AUDIT title",
    [o3[f"A20-{i:02d}"] for i in range(1, 5)] == want and set(con) == {v[0] for v in kdq.values()} and len(con) == 1, str(o3))
chk("C4f", "all four entries are open; the treatment of their records agrees with the rows",
    all("OPEN QUESTION" in s[1][3] and "answered OPEN" in s[1][3] and all(re.search(rf"{x}:? {trt[x]}\b", s[1][3]) for x in o3[k]) for k, s in summ.items())
    and all("OPEN QUESTION" in e["f"]["Status"] for e in ent.values()))
bad = [(k, x) for k, e in ent.items() for x in o3[k] if x not in e["f"]["Status"] or (x in gid and gid[x] not in e["f"]["Status"] + e["f"]["Resolution"] + e["f"]["Evidence"])]
chk("C4g", "each entry's status names its records and the entry their groups", not bad, str(bad))
allo = expand(tc["Open issues"], "A20-")
ten = ["A01-15", "A01-22", "A03-10", "A03-11", "A03-17", "A04-11", "A04-13", "A04-28", "A05-23", "A06-10"]
chk("C4h", "TCR entry A20 lists A20-01 to A20-04 and the ten inherited entries; status IN PROGRESS; record not started", allo == set(ent) and tc["Status"].startswith("IN PROGRESS")
    and tc["RECONCILED TOPIC RECORD"].startswith("Not started") and all(x in tc["Open issues"] for x in ten), str(len(allo)))
s = tc["AUDIT"]
chk("C4i", "TCR's figures of the STUDY and the AUDIT = the counted figures", all(x in s for x in ("64 records and rows (ISSUE 19, UNKNOWN / NOT ESTABLISHED 3, MATCH 42)",
    "KNOWN DEFECT given 0, contested 1 (TR-01), considered and not given 16, not considered 2", "200 intent-source rows", "nine conflicts between sources")) and
    tuple(sum(v[x] for v in kc.values()) for x in range(4)) == (0, 1, 16, 2) and "155 statements, 9 UNKNOWN / NOT ESTABLISHED items and 25 points" in tc["STUDY"])
# C5 points
disp = {}
for n, l in section("AUDIT", "### 2.2 "):
    m = re.match(r"^\| ((?:PF|RC|PD|FI|PI)-[PU]\d\d) \| (.*) \|$", l)
    if m:
        assert m[1] not in disp
        disp[m[1]] = (re.findall(RX, m[2]), m[2])
ids = set(R) | set(M)
chk("C5a", "25 points and nine UNKNOWN items defined in the evidence files", len(PT) == 25 and len(UN) == 9)
s22 = "\n".join(l for n, l in section("AUDIT", "### 2.2 "))
chk("C5b", "each has a row in AUDIT 2.2; PI-P01 and PI-P02, on the method, name a section and no record", set(disp) == set(PT) | set(UN)
    and sorted(k for k, v in disp.items() if not v[0]) == ["PI-P01", "PI-P02"] and disp["PI-P01"][1] == "section 4" and disp["PI-P02"][1] == "section 2.7")
bad = [(k, x) for k, v in disp.items() for x in v[0] if x not in ids]
chk("C5c", "every record named there exists", not bad, str(bad))
bad = [k for k, v in disp.items() if k in UN and not any(kind.get(x) == "UNKNOWN" for x in v[0])]
chk("C5d", "every UNKNOWN item is held by an UNKNOWN record", not bad, str(bad))
named = {x for k, v in disp.items() for x in expand(v[1], RXP)}
nop = sorted(k for k in R if kind[k] == "ISSUE" and k not in named)
chk("C5e", "ISSUE records that no point leads to = the list of AUDIT 2.2", nop == ["CH-09", "LG-02"] and
    "ISSUE records that no point leads to: CH-09 and LG-02" in s22, str(nop))
q9 = [cells(l) for n, l in section("AUDIT", "### 2.4 ") if re.match(r"^\| \d+ \|", l)]
bad = [(c[0], x) for c in q9 for x in expand(c[2], RXP) if x not in ids]
chk("C5f", "the direction's twelve questions; records named exist", [int(c[0]) for c in q9] == list(range(1, 13)) and not bad, str(bad))
rows64 = []
for n, l in section("AUDIT", "### 2.3 "):
    if re.match(r"^\| \d+", l):
        c = cells(l)
        for a, b in re.findall(r"(\d+)(?: to (\d+))?", c[0]):
            rows64 += range(int(a), int(b or a) + 1)
        bad += [(c[0], x) for x in expand(c[2], RXP) if x not in ids]
rct = sorted(int(x) for n, l in enumerate(L["RC"], 1) for x in re.findall(r"^\| (\d+) \|", l))
chk("C5g", "AUDIT 2.3 disposes of the 64 rows of checks, each once; the check tables of the STUDY define rows 1 to 64", sorted(rows64) == list(range(1, 65)) and not bad, f"rows with a line of their own in the RC file: {len(rct)}")
# C6 inherited
t41 = [cells(l) for n, l in section("AUDIT", "### 4.1 ") if re.match(r"^\| A\d\d ", l)]
t42 = [cells(l) for n, l in section("AUDIT", "### 4.2 ") if re.match(r"^\| A\d\d ", l)]
t43 = [cells(l) for n, l in section("AUDIT", "### 4.3 ") if re.match(r"^\| A\d\d-\d\d \|", l)]
txt = lambda h: " ".join(l for n, l in section("AUDIT", h))


def led(start, col=1):
    """rows of a ledger section up to its first subsection: item, disposition"""
    out = []
    for n, l in section("PI", start)[1:]:
        if l.startswith("### "):
            break
        if re.match(r"^\| \d+ \|", l):
            c = cells(l)
            out.append((c[1], c[-1]))
    return out


s2, s4, s5 = led("## 2. "), led("## 4. "), led("## 5. ")
s3 = [cells(l)[0] for n, l in section("PI", "## 3. ") if re.match(r"^\| A\d\d-\d\d \|", l)]
cc = Counter(d for _, d in s2), Counter(d for _, d in s4)
chk("C6a", "ledger: 65 owner-row entries (R 12, A 50, C 3), ten register entries, 19 owner texts (A 8, C 11), 19 further MATCH records", (len(s2), len(s3), len(s4), len(s5)) == (65, 10, 19, 19)
    and cc == (Counter({"A": 50, "R": 12, "C": 3}), Counter({"C": 11, "A": 8})), str(cc))
wantA = [i for i, d in s2 + s4 if d == "A"] + ["A17 SE-11"]
chk("C6b", "AUDIT 4.1 holds the 59 items with A, each once", Counter(c[0] for c in t41) == Counter(wantA) and len(t41) == 59, f"{len(t41)}")
chk("C6c", "AUDIT 4.2 holds the 12 items with R, each once", Counter(c[0] for c in t42) == Counter(i for i, d in s2 if d == "R") and len(t42) == 12, f"{len(t42)}")
chk("C6d", "AUDIT 4.3 holds the ten register entries, whose Owner field names A20", [c[0] for c in t43] == s3 == ten and all(re.search(r"\bA20\b", next(cells(l)[1] for l in L["OIR"][next(k for k, x in enumerate(L["OIR"]) if x.startswith(f"### {e} ")):] if l.startswith("| Owner |"))) for e in ten))


def inside(item, text):
    t, x = item.split(" ")
    for a, b in re.findall(r"\b(A\d\d) ((?:(?!\bA\d\d ).)*)", text):
        if a == t and x in expand(b, x.split("-")[0] + "-"):
            return True
    return False


c44, c45 = txt("### 4.4 "), txt("### 4.5 ")
c44x = re.sub(r"nine records of A06 on its scanner script: ", "A06 ", c44).replace("A03 H-03 and A03 H-10; and A06", "A03 H-03 and A03 H-10; A06")
bad = [i for i, d in s2 + s4 if d == "C" and not inside(i, c44x)]
chk("C6e", "AUDIT 4.4 names the 14 items with C", not bad and sum(d == "C" for _, d in s2 + s4) == 14, str(bad))
bad = [i for i, _ in s5 if not inside(i, c45)]
chk("C6f", "AUDIT 4.5 names the 19 further MATCH records", not bad, str(bad))
bad = [(c[0], x) for c in t41 + t42 + t43 for x in expand(c[1] if len(c) < 4 else c[3], RXP) if x not in ids]
chk("C6g", "every record named in AUDIT 4.1 to 4.3 exists", not bad, str(bad))
# C7 citations
doc = T["AUDIT"] + "\n" + T["IS"]
SX = r"\b(?:PF|RC|PD|FI|PI)-"
u = sorted(x for x in set(re.findall(SX + r"S\d{3}\b", doc)) if x not in ST)
chk("C7a", "every STUDY statement ID named in the AUDIT and the intent-sources file exists", not u, str(u))
isc = expand(doc, "IS-") - set(ISR)
isc = {x for x in set(re.findall(r"\bIS-\d{3}\b", doc)) if x not in ISR}
icc = set(re.findall(r"(?<!A\d\d )\bIC-\d\d\b", doc)) - set(ICR)
chk("C7b", "every IS and IC number named exists", not icc and not isc, f"IS {sorted(isc)}; IC {sorted(icc)}")
u = sorted(x for x in set(re.findall(SX + r"[SPU]\d{2,3}\b", T["STUDY"])) if x not in ST and x not in PT and x not in UN and x not in ("PF-Snnn",))
chk("C7c", "every statement, point and UNKNOWN ID named in the STUDY exists", not u, str(u))
u = sorted(set(re.findall(RX, T["IS"])) - ids)
chk("C7d", "every record named in the intent-sources file exists", not u, str(u))
u = sorted(set(re.findall(RX, T["AUDIT"])) - ids)
chk("C7e", "every record named in the AUDIT exists, CH-05 and FX-03 apart, which AUDIT 1.7 gives as not used any more", u == ["CH-05", "FX-03"], str(u))
# C8 conflicts
blk = lambda x: R[x]["title"] + " ".join(v[1] for v in R[x]["f"].values()) if x in R else " ".join(M[x][1])
icb = [(k, x) for k, (n, c) in ICR.items() for x in re.findall(RX, c[-1]) if x in ids and k not in expand(blk(x), "IC-")]
chk("C8a", "nine conflicts; each record named in a conflict row names the conflict", len(ICR) == 9 and not icb, str(icb))
isb = [(k, x) for k, (n, c) in ISR.items() for x in re.findall(RX, c[-1]) if x in ids and k not in expand(blk(x), "IS-")]
chk("C8b", "200 rows; each record named in an IS row cites that row", len(ISR) == 200 and not isb, f"{len(isb)} {isb[:30]}")
s123 = txt("### 12.3 ")
five = {"IC-02": "TR-02", "IC-03": "TR-03", "IC-06": "CH-07", "IC-08": "FX-01", "IC-09": "LG-03"}
afrs = "\n".join(l for n, l in afr_section())
chk("C8c", "the five conflicts without a question stand with the same record in AUDIT 12.3, in the conflict rows, in the register's section and in the rows' discussion cells", all(
    re.search(rf"{k} [^;]*?\({v}\)", s123) and ICR[k][1][-1] == v and re.search(rf"{k} with {v}", afrs) and k in A[v][1][12] for k, v in five.items()))
# C9 AUDIT section 10
s10 = txt("## 10. ")
want = ["RC-S024", "RC-P03", "PF-S028", "PF-P04", "RC-S005", "RC-P05", "RC-S029", "RC-S030", "RC-P07", "PI-P02", "PF-S045", "RC-S012", "PF-S041", "RC-S034", "RC-S032", "RC-U02", "FI-S001"]
chk("C9", "AUDIT 10 names the statements to correct or to condition; all exist, and so do the records", all(w in s10 and (w in ST or w in PT or w in UN) for w in want)
    and not [x for x in re.findall(RX, s10) if x not in ids], str(len(want)))
# C10 files unchanged since their commits
for k, c in [(k, "10ee3054") for k in ("STUDY",) + EV] + [("AUDIT", "2a64280b"), ("IS", "2a64280b")]:
    old = subprocess.run(["git", "-C", REPO, "show", f"{c}:{P[k]}"], check=True, capture_output=True).stdout
    chk("C10 " + k, f"unchanged since {c}", hashlib.sha256(old).hexdigest() == SHA[k], SHA[k][:8])
# C11 coverage
s28 = "\n".join(l for n, l in section("AUDIT", "### 2.8 "))
cit = set()
for pre in EV:
    cit |= expand(T["AUDIT"].replace(s28, ""), pre + "-S")
unc = sorted(s for s in ST if s not in cit)
cn = Counter(s[:2] for s in ST)
chk("C11", "every statement is cited in the AUDIT, ranges expanded, but the two that AUDIT 2.8 names; 54, 47, 31, 13, 10", unc == ["PD-S041", "PF-S001"] and
    dict(cn) == {"PF": 54, "RC": 47, "PD": 31, "FI": 13, "PI": 10} and all(x in s28 for x in unc), str(unc))
# C12 handoffs AUDIT section 11
h9 = [cells(l) for n, l in section("AUDIT", "## 11. ") if re.match(r"^\| A\d\d", l)]
bad = [x for r in h9 for x in re.findall(RX, r[-1]) if x not in ids]
chk("C12", "hand-off rows of AUDIT 11; records named exist", not bad and len(h9) == 14, f"{len(h9)} rows")
pairs, back = [], []
for r in h9:
    for x in re.findall(RX, r[-1]):
        own = R[x]["f"]["Owner"][1] if x in R else " ".join(M[x][1])
        if r[0] not in own:
            pairs.append((r[0], x, r[0] in blk(x)))
rows9 = {r[0]: re.findall(RX, r[-1]) for r in h9}
for x in R:
    for t in set(re.findall(r"\bA\d\d\b", R[x]["f"]["Owner"][1])) - {"A20"}:
        if x not in rows9.get(t, []):
            back.append((x, t))
print("    C12 pairs whose Owner field does not name the topic (last: the record names it elsewhere):", len(pairs), pairs)
print("    Owner names a topic that the hand-off row does not give:", len(back), back)
# C13 line references
sn = next(l for l in L["AUDIT"] if l.startswith("- Short names are those of the STUDY"))
N = dict(re.findall(r"\b([A-Z]{3,4}) `([^`]+)`", sn))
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
    for fld, (n, tx) in r["f"].items():
        hits = [(N[m[1]], m[2], m[0]) for m in re.finditer(r"\b(" + "|".join(sorted(N, key=len, reverse=True)) + r") " + LR, tx)]
        hits += [(m[1], m[2], m[0]) for m in re.finditer(r"`([^`\s]+)` " + LR.replace("| and |; ", "| and "), tx) if there(m[1])]
        for f, refs, whole in hits:
            for a, b in re.findall(r"L(\d+)(?:-(\d+))?", refs):
                tot += 1
                if int(b or a) > flen(f) or int(b or a) < int(a):
                    bad.append((k, whole))
chk("C13", "line references of the 64 records lie inside the baseline files", not bad, f"{tot} references in {len(_len)} files, {len(N)} short names; {bad}")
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
chk("V", "register versions read from the files", (vers["AFR"], vers["OIR"], vers["DR"], vers["TCR"]) == ("87th version", "96th version", "54th version", "176th version"), str(vers))
print("CHECKS", nchk, "FAILS", fails)
json.dump({"checks": nchk, "fails": fails, "nref": nref, "nline": tot, "versions": vers, "pairs": pairs, "back": back, "isb": isb}, open(sys.argv[1], "w"), indent=1)
