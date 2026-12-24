"""Document 04, section 4, step 9: reconcile the A17 findings with the evidence and the registers, by program, from the
files committed at A17_BASE only. Prints one line per check: PASS / DIFF with the figures. step9.py OUT_JSON"""
import json
import sys
sys.path.insert(0, "/home/user/a17/m5/tools")
from m5lib import *
from collections import Counter
R, M, S12, A, G = records(), match_rows(), section12(), afr_rows(), groups()
summ, ent = oir()
PT, UN = points()
ST = statements()
ISR, ICR = is_rows()
RX = r"\b(?:UN|DH|SE|DD)-\d\d\b"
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
# C1 totals
by = {p: (sum(kind[k] == "ISSUE" for k in R if k[:2] == p), sum(kind[k] == "UNKNOWN" for k in R if k[:2] == p),
          sum(k[:2] == p for k in M)) for p in PARTS}
tab = {}
for n, l in section("AUDIT", "### 13.1 "):
    m = re.match(r"^\| (UN|DH|SE|DD) \|", l)
    if m:
        tab[m[1]] = tuple(int(x) for x in cells(l)[1:])
    if l.startswith("| **Total**"):
        tab["T"] = tuple(int(x.strip("*")) for x in cells(l)[1:])
chk("C1a", "record blocks and MATCH rows against AUDIT 13.1, by part",
    all(tab[p][:3] == by[p] and tab[p][3] == sum(by[p]) for p in PARTS) and tab["T"] == (41, 4, 31, 76, 0, 5, 19, 17, 4, 6) and "?" not in kind.values()
    and tuple(sum(tab[p][x] for p in PARTS) for x in range(10)) == tab["T"], str(by))
chk("C1b", "no ID both a record and a MATCH row; 76 distinct IDs", not set(R) & set(M) and len(R) + len(M) == 76)
chk("C1c", "every record has the eleven fields", all(list(r["f"]) == FIELDS for r in R.values()), str([k for k, r in R.items() if list(r["f"]) != FIELDS]))
kd = {}
for k in R:
    if kind[k] != "ISSUE":
        continue
    res, rc = split_title(R[k]["title"])[1], RC(k)
    kd[k] = ("contested" if "KNOWN DEFECT contested" in res else "given" if "KNOWN DEFECT (provisional)" in res else
             "not considered" if re.search(r"KNOWN DEFECT:? not considered", rc) else
             "considered" if "KNOWN DEFECT considered" in rc else "?")
kc = {p: tuple(sum(v == x for k, v in kd.items() if k[:2] == p) for x in ("given", "contested", "considered", "not considered")) for p in PARTS}
chk("C1d", "KNOWN DEFECT positions against AUDIT 13.1, by part", all(tab[p][4:8] == kc[p] for p in PARTS), str(kc) + str([k for k in kd if kd[k] == "?"]))
con = [k for k in R if kd.get(k) == "contested"]
sev = {p: tuple(sum(w in split_title(R[k]["title"])[1] for k in R if k[:2] == p and kind[k] == "ISSUE") for w in ("minor", "latent")) for p in PARTS}
chk("C1e", "severity words 'minor' and 'latent' against AUDIT 13.1", all(tab[p][8:10] == sev[p] for p in PARTS), str(sev))
bad = [k for k in R if kind[k] == "ISSUE" and not RC(k).startswith(split_title(R[k]["title"])[1].split(";")[0].rstrip(")"))]
chk("C1f", "the result in the title opens the record's result field", not bad, str(bad))
# C2 AUDIT section 12 and AFR
bad = [k for k in R if k in S12 and split_title(R[k]["title"]) != (S12[k]["finding"], S12[k]["result"])]
chk("C2a", "AUDIT 12 rows = record blocks (IDs, finding, result)", set(S12) == set(R) and not bad, str(bad))
chk("C2b", "AFR rows = record blocks, one to one", set(A) == set(R), f"{len(A)} rows")
bad = [k for k, (n, c) in A.items() if c[3] != S12[k]["finding"] or c[1] != S12[k]["comp"]]
chk("C2c", "AFR component and finding cells = AUDIT 12", not bad, str(bad))
bad = []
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
        if not (u(f[fld][1]).startswith(x) and (cut or u(f[fld][1]) == x)) or (cut and k in ("DH-01", "DH-05", "SE-06") and fld.startswith("Actual")):
            bad.append((k, fld))
chk("C2d", "AFR field cells word for word = the AUDIT fields (or their marked opening); the actual behaviour of DH-01, DH-05 and SE-06 in full", not bad, f"{bad[:12]} n={len(bad)}")
bad, nref = [], 0
for k, (n, c) in A.items():
    for cell, fld in zip(c, (None, None, "Area and flow", None, "Issue category", None, "Intended behaviour and source", "Actual code path",
                             "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact")):
        for x in re.findall(r"\(AUDIT line (\d+)\)$", cell):
            nref += 1
            if int(x) != R[k]["f"][fld][0]:
                bad.append((k, fld, x))
chk("C2e", "each AFR 'AUDIT line N' is the line of that field", not bad, f"{nref} references; {bad[:5]}")
# C3 groups
allg = [i for g in G for i in g["ids"]]
chk("C3a", "11 groups divide the 41 ISSUE records, each once", len(G) == 11 and Counter(allg) == Counter({k: 1 for k in R if kind[k] == "ISSUE"})
    and all(g["n"] == len(g["ids"]) for g in G))
gid = {i: g["id"] for g in G for i in g["ids"]}
bad, trt = [], {}
for k, (n, c) in A.items():
    t = c[13]
    if kind[k] == "ISSUE":
        m = re.match(r"A17 group (G\d+), T1: carried forward as a Phase 2 input", t)
        if not m or m[1] != gid[k] or c[14] != "T1 AGREED — CARRIED FORWARD TO PHASE 2" or f"group {gid[k]};" not in c[12]:
            bad.append((k, t[:80], c[14][:60]))
        else:
            trt[k] = "T1"
    elif not t.startswith("Not applicable — no treatment") or not c[14].startswith("UNKNOWN / NOT ESTABLISHED"):
        bad.append((k, t[:80], c[14]))
chk("C3b", "treatment, discussion and status cells of the 45 rows are complete, name the right group and never say plain AGREED", not bad, str(bad[:6]))
bad = [g["id"] for g in G if not g["text"].startswith("Rama's choice: T1, carry forward as a Phase 2 input.") or "CARRIED FORWARD - NOT APPROVED" not in g["text"]]
chk("C3c", "each group line gives T1 and one consideration, not approved", not bad, str(bad))
chk("C3d", "treatments: T1 for 41, none T2 or T3", len(trt) == 41 and set(trt.values()) == {"T1"})
tcr_i = next(k for k, l in enumerate(L["TCR"]) if l.startswith("## A17 — "))
tcr_j = next((k for k in range(tcr_i + 1, len(L["TCR"])) if L["TCR"][k].startswith("## ")), len(L["TCR"]))
tc = {cells(l)[0]: cells(l)[1] for l in L["TCR"][tcr_i:tcr_j] if l.startswith("| ") and len(cells(l)) == 2}
chk("C3e", "the Topic Completion Register gives the same treatments and the limit of T1", "T1 for all 11 groups (41 findings)" in tc["Issues raised with Rama"]
    and "finally accepts or approves no underlying finding, interpretation or proposed future-system treatment" in tc["Issues raised with Rama"])
# C4 OIR
chk("C4a", "OIR: 10 summary rows and 10 entries, A17-01 to A17-10", list(summ) == list(ent) == [f"A17-{i:02d}" for i in range(1, 11)])
need = ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
bad = [(k, x) for k, e in ent.items() for x in need if not e["f"].get(x)]
chk("C4b", "each entry has question, evidence, impact, owner, next action and status (Document 05, 11.2)", not bad, str(bad))
qs, kdq = {}, {}
for n, l in section("AUDIT", "### 11.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*?) Answers: (.*)$", l)
    if m:
        qs[m[1]] = (m[2], m[3], m[4])
for n, l in section("AUDIT", "### 11.2 "):
    m = re.match(r"^- \*\*KD-(\d+) \((.*?)\)\.\*\* (.*)$", l)
    if m:
        kdq[int(m[1])] = (m[2], m[3])
bad = [q for i, q in enumerate(sorted(qs), 1) if f"\"{qs[q][1]}\"" not in ent[f"A17-{i:02d}"]["f"]["Question or discrepancy"]]
chk("C4c", "A17-01 to A17-05 quote the AUDIT's five questions word for word", len(qs) == 5 and not bad, str(bad))
bad = [q for q in kdq if f"\"{kdq[q][1]}\"" not in ent[f"A17-{q + 5:02d}"]["f"]["Question or discrepancy"]]
chk("C4d", "A17-06 to A17-10 quote the AUDIT's five contested readings word for word", sorted(kdq) == list(range(1, 6)) and not bad, str(bad))
o3 = {k: re.findall(RX, summ[k][1][1]) for k in summ}
want = [re.findall(RX, qs[q][0]) for q in sorted(qs)] + [[kdq[q][0]] for q in sorted(kdq)]
chk("C4e", "records of the entries = the records of AUDIT 11.1 and 11.2; the contested five = the AUDIT titles",
    [o3[f"A17-{i:02d}"] for i in range(1, 11)] == want and set(con) == {v[0] for v in kdq.values()} and len(con) == 5, str(o3))
chk("C4f", "all ten entries are open; the treatment of their records agrees with the rows",
    all("OPEN QUESTION" in s[1][3] and "answered OPEN" in s[1][3] and all(re.search(rf"{x}:? {trt[x]}\b", s[1][3]) for x in o3[k]) for k, s in summ.items())
    and all("OPEN QUESTION" in e["f"]["Status"] for e in ent.values()))
bad = [(k, x) for k, e in ent.items() for x in o3[k] if x not in e["f"]["Status"] or (x in gid and gid[x] not in e["f"]["Status"] + e["f"]["Resolution"] + e["f"]["Evidence"])]
chk("C4g", "each entry's status names its records and the entry their groups", not bad, str(bad))
allo = expand(tc["Open issues"], "A17-")
chk("C4h", "TCR entry A17 lists A17-01 to A17-10; status IN PROGRESS; record not started", allo == set(ent) and tc["Status"].startswith("IN PROGRESS")
    and tc["RECONCILED TOPIC RECORD"].startswith("Not started"), str(len(allo)))
s = tc["AUDIT"]
chk("C4i", "TCR's figures of the STUDY and the AUDIT = the counted figures", all(x in s for x in ("76 records and rows (ISSUE 41, UNKNOWN / NOT ESTABLISHED 4, MATCH 31)",
    "KNOWN DEFECT given 0, contested 5", "considered and not given 19, not considered 17", "194 intent-source rows", "18 conflicts between sources")) and
    tuple(sum(v[x] for v in kc.values()) for x in range(4)) == (0, 5, 19, 17) and "233 statements, 19 UNKNOWN / NOT ESTABLISHED items and 44 points" in tc["STUDY"])
# C5 points
disp = {}
for n, l in section("AUDIT", "### 2.2 "):
    m = re.match(r"^\| ((?:UL|HD|SG|DK|FI|PI)-[PU]\d\d) \| (.*) \|$", l)
    if m:
        assert m[1] not in disp
        disp[m[1]] = (re.findall(RX, m[2]), m[2])
ids = set(R) | set(M)
miss = [k for k in list(PT) + list(UN) if k not in disp]
chk("C5a", "44 points and 19 UNKNOWN items defined in the evidence files", len(PT) == 44 and len(UN) == 19)
s22 = "\n".join(l for n, l in section("AUDIT", "### 2.2 "))
chk("C5b", "each has a row in AUDIT 2.2 (PI-P01 to PI-P03 are named below the table; SG-P11, FI-P01 and FI-P03 name a section, no record)", sorted(miss) == ["PI-P01", "PI-P02", "PI-P03"]
    and "PI-P01 to PI-P03" in s22 and set(disp) <= set(PT) | set(UN) and sorted(k for k, v in disp.items() if not v[0]) == ["FI-P01", "FI-P03", "SG-P11"], str(miss))
bad = [(k, x) for k, v in disp.items() for x in v[0] if x not in ids]
chk("C5c", "every record named there exists", not bad, str(bad))
bad = [k for k, v in disp.items() if k in UN and not any(kind.get(x) == "UNKNOWN" for x in v[0])]
chk("C5d", "every UNKNOWN item is held by an UNKNOWN record", not bad, str(bad))
named = {x for k, v in disp.items() for x in v[0]}
nop = sorted(k for k in R if kind[k] == "ISSUE" and k not in named)
chk("C5e", "ISSUE records that no point names = the list of AUDIT 2.2", nop == sorted(["DH-10", "SE-11", "SE-12", "SE-14", "DD-09"]) and
    "ISSUE records that no point leads to: DH-10, SE-11, SE-12, SE-14 and DD-09" in s22, str(nop))
q9 = [cells(l) for n, l in section("AUDIT", "### 2.3 ") if re.match(r"^\| \d+ \|", l)]
bad = [(c[0], x) for c in q9 for x in expand(c[2], r"(?:UN|DH|SE|DD)-") if x not in ids]
chk("C5f", "the direction's ten questions; records named exist", [int(c[0]) for c in q9] == list(range(1, 11)) and not bad, str(bad))
# C6 inherited
hd = lambda c: c[0] == "Item" or set(c[0]) <= set("-:")
t41 = [cells(l) for n, l in section("AUDIT", "### 4.1 ") if l.startswith("|") and not hd(cells(l))]
t42 = [cells(l) for n, l in section("AUDIT", "### 4.2 ") if l.startswith("|") and not hd(cells(l))]
s43 = " ".join(l for n, l in section("AUDIT", "### 4.3 "))
led = {}
for s in ("## 2. ", "## 3. ", "## 4. ", "## 6. "):
    k = []
    for n, l in section("PI", s):
        if l.startswith("### "):
            break
        if l.startswith("| ") and cells(l)[-1] in ("A", "R", "C"):
            k.append((cells(l)[0] if s in ("## 3. ", "## 6. ") else cells(l)[1], cells(l)[-1]))
    led[s.strip("# .")] = k
cc = {s: dict(Counter(x[1] for x in k)) for s, k in led.items()}
n5 = sum(bool(re.match(r"^\| \d+ \|", l)) for n, l in section("PI", "## 5. ") if n < section("PI", "### 5.1 ")[0][0])
r51 = [cells(l)[-1] for n, l in section("PI", "### 5.1 ") if re.match(r"^\| \d+ \|", l)]
r31 = [cells(l)[0] for n, l in section("PI", "### 3.1 ") if re.match(r"^\| A\d\d-\d\d \|", l)]
chk("C6a", "ledger rows by section 2, 3, 4, 6: 101, 14, 26, 25; section 5: 19; 5.1: 36 (A 10, C 26); 3.1: 6", [len(k) for k in led.values()] == [101, 14, 26, 25]
    and n5 == 19 and Counter(r51) == {"A": 10, "C": 26} and len(r31) == 6 and cc["2"] == {"R": 66, "A": 31, "C": 4} and cc["4"] == {"R": 22, "A": 2, "C": 2}, str(cc))
norm = lambda s: re.sub(r"\s+", " ", s)
i41, i42 = " ; ".join(norm(c[0]) for c in t41), " ; ".join(norm(c[0]) for c in t42)


def inside(item, text):
    m = re.match(r"^(?:(A\d\d) )?(\S+)$", item)
    if not m:
        return None
    t, x = m[1], m[2]
    if t is None:
        return re.search(rf"\b{re.escape(x)}\b", text) is not None
    for seg in re.findall(r"\b(A\d\d) ((?:(?!\bA\d\d ).)*)", text):
        if seg[0] == t and re.search(rf"(?<![\w-]){re.escape(x)}(?![\w-])", seg[1]):
            return True
    return False


bad, skipped = [], []
for s in ("2", "3", "4"):
    for it, d in led[s]:
        t = {"A": i41, "R": i42, "C": s43}[d]
        v = inside(it, t)
        (skipped if v is None else bad if not v else []).append((s, it, d))
chk("C6b", "each ledger item stands in the AUDIT section of its disposition (4.1, 4.2, 4.3)", not bad and not skipped, f"{bad} {skipped}")
bad = []
for it, d in led["6"]:
    refs = re.findall(r"\bL\d+(?:-\d+)?\b", it)
    t = {"A": i41, "R": i42}.get(d)
    if t is not None and not any(re.search(rf"\b{r}\b", t) for r in refs):
        bad.append((it, d))
nC = sum(d == "C" for it, d in led["6"])
chk("C6d", "each row of the ledger's section 6 with A or R stands in AUDIT 4.1 or 4.2; the four with C are named in 4.3", not bad and nC == 4 and "four rows of the ledger's section 6" in s43, f"{bad} C {nC}")
print("    rows of AUDIT 4.1:", len(t41), " of 4.2:", len(t42))
bad = [(c[0], x) for c in t41 + t42 for x in expand(c[1], r"(?:UN|DH|SE|DD)-") if x not in ids]
chk("C6c", "every record named in AUDIT 4.1 and 4.2 exists", not bad, str(bad))
# C7 citations
doc = T["AUDIT"] + "\n" + T["IS"]
SX = r"\b(?:UL|HD|SG|DK|FI|PI)-"
u = sorted(x for x in set(re.findall(SX + r"S\d{3}\b", doc)) if x not in ST)
chk("C7a", "every STUDY statement ID named in the AUDIT and the intent-sources file exists", not u, str(u))
isc = set(re.findall(r"\bIS-\d{3}\b", doc)) - set(ISR)
icc = set(re.findall(r"(?<!A\d\d )(?<!OIR )\bIC-\d\d\b", doc)) - set(ICR)
chk("C7b", "every IS and IC number named exists", not icc and not (isc - {"IS-245"}), f"IS {sorted(isc)}; IC {sorted(icc)}")
u = sorted(x for x in set(re.findall(SX + r"[SPU]\d{2,3}\b", T["STUDY"])) if x not in ST and x not in PT and x not in UN)
chk("C7c", "every statement, point and UNKNOWN ID named in the STUDY exists", not u, str(u))
u = sorted(set(re.findall(RX, T["IS"])) - ids)
chk("C7d", "every record named in the intent-sources file exists", not u, str(u))
u = sorted(set(re.findall(RX, T["AUDIT"])) - ids)
chk("C7e", "every record named in the AUDIT exists, UN-01 apart, which AUDIT 1.7 and 14.2 give as not used", u == ["UN-01"], str(u))
# C8 conflicts
blk = lambda x: R[x]["title"] + " ".join(v[1] for v in R[x]["f"].values()) if x in R else " ".join(M[x][1])
icb = [(k, x) for k, (n, c) in ICR.items() for x in re.findall(RX, c[-1]) if x in ids and k not in expand(blk(x), "IC-")]
chk("C8a", "18 conflicts; each record named in a conflict row names the conflict", len(ICR) == 18 and not icb, str(icb))
isb = [(k, x) for k, (n, c) in ISR.items() for x in re.findall(RX, c[-1]) if x in ids and k not in expand(blk(x), "IS-")]
chk("C8b", "each record named in an IS row cites that row", not isb, f"{len(isb)} {isb[:30]}")
# C9 section 9
s9 = "\n".join(l for n, l in section("AUDIT", "## 9. "))
want = ["UL-S042", "DK-S045", "SG-S012", "SG-S034", "SG-S020", "SG-S022", "SG-S058", "DK-S047", "DK-S006", "HD-S028", "HD-S024", "FI-S032"]
chk("C9", "AUDIT 9 names the statements to correct, complete or condition; all exist", all(w in s9 and w in ST for w in want)
    and "UL-P05" in s9 and "SG-P04" in s9 and not [x for x in re.findall(RX, s9) if x not in ids], str(sorted(set(re.findall(SX + r"S\d{3}\b", s9)))))
# C10 files unchanged since their commits
for k, c in [(k, "6984ced2") for k in ("STUDY",) + EV] + [("AUDIT", "7b4de24b"), ("IS", "7b4de24b")]:
    old = subprocess.run(["git", "-C", REPO, "show", f"{c}:{P[k]}"], check=True, capture_output=True).stdout
    chk("C10 " + k, f"unchanged since {c}", hashlib.sha256(old).hexdigest() == SHA[k], SHA[k][:8])
# C11 coverage
s26 = "\n".join(l for n, l in section("AUDIT", "### 2.6 "))
cit = set()
for pre in EV:
    cit |= expand(T["AUDIT"].replace(s26, ""), pre + "-S")
unc = sorted(s for s in ST if s not in cit)
cn = Counter(s[:2] for s in ST)
nc = sorted(["UL-S001", "UL-S006", "UL-S024", "HD-S027", "HD-S048", "HD-S060", "SG-S001", "SG-S002", "SG-S004", "DK-S014", "DK-S055", "FI-S020", "FI-S021", "FI-S041"])
chk("C11", "every statement is cited in the AUDIT, ranges expanded, but the 14 that AUDIT 2.6 names; 55, 55, 64, 37, 13, 9", unc == nc and
    dict(cn) == {"UL": 55, "HD": 55, "SG": 64, "DK": 37, "FI": 13, "PI": 9} and all(x in s26 for x in nc), str(unc))
# C12 handoffs section 10
h9 = [cells(l) for n, l in section("AUDIT", "## 10. ") if re.match(r"^\| A\d\d", l)]
bad = [x for r in h9 for x in re.findall(RX, r[-1]) if x not in ids]
chk("C12", "hand-off rows of AUDIT 10; records named exist", not bad and len(h9) == 12, f"{len(h9)} rows")
pairs, back = [], []
for r in h9:
    for x in re.findall(RX, r[-1]):
        own = R[x]["f"]["Owner"][1] if x in R else " ".join(M[x][1])
        if r[0] not in own:
            pairs.append((r[0], x, r[0] in blk(x)))
rows9 = {r[0]: re.findall(RX, r[-1]) for r in h9}
for x in R:
    for t in set(re.findall(r"\bA\d\d\b", R[x]["f"]["Owner"][1])) - {"A17"}:
        if x not in rows9.get(t, []):
            back.append((x, t))
print("    C12 pairs whose Owner field does not name the topic (last: the record names it elsewhere):", len(pairs), pairs)
print("    Owner names a topic that the hand-off row does not give:", len(back), back)
# C13 line references
N = dict(re.findall(r"\b([A-Z]{3,4}) `([^`]+)`", next(l for l in L["AUDIT"] if l.startswith("- Short names are those of the STUDY"))))
LEG = "/home/user/a17/legacy_check"
EXC = re.compile(r"(^|/)(\.env[^/]*|accounts\.csv|[^/]*token[^/]*\.json|[^/]*\.local\.yaml|step2_cleanup_env_files\.txt)$")
_len = {}


def there(f):
    return not EXC.search(f) and os.path.isfile(f"{LEG}/{f}")


def flen(f):
    if f not in _len:
        _len[f] = len(open(f"{LEG}/{f}", "rb").read().decode("utf-8", "replace").split("\n"))
    return _len[f]


assert len(N) == 34 and all(there(f) for f in N.values()), (len(N), [f for f in N.values() if not there(f)])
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
chk("C13", "line references of the 76 records lie inside the baseline files", not bad, f"{tot} references in {len(_len)} files; {bad}")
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
print("    versions:", vers)
print("CHECKS", nchk, "FAILS", fails)
json.dump({"checks": nchk, "fails": fails, "nref": nref, "nline": tot, "versions": vers, "pairs": pairs, "back": back, "isb": isb}, open(sys.argv[1], "w"), indent=1)
