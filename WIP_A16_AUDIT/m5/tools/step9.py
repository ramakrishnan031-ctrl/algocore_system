"""Document 04, section 4, step 9: reconcile the A16 findings with the evidence and the registers, by program, from the
files committed at A16_BASE only. Prints one line per check: PASS / DIFF with the figures. step9.py OUT_JSON"""
import json
import sys
sys.path.insert(0, "/home/user/a16_work/m5/tools")
from m5lib import *
from collections import Counter
R, M, S11, A, G = records(), match_rows(), section11(), afr_rows(), groups()
summ, ent = oir()
PT, UN = points()
ST = statements()
ISR, ICR = is_rows()
RX = r"\b(?:SD|JR|CW)-\d\d\b"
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
for n, l in section("AUDIT", "## 12. "):
    m = re.match(r"^\| (SD|JR|CW) \|", l)
    if m:
        tab[m[1]] = tuple(int(x) for x in cells(l)[1:])
    if l.startswith("| **Total**"):
        tab["T"] = tuple(int(x.strip("*")) for x in cells(l)[1:])
chk("C1a", "record blocks and MATCH rows against AUDIT 12, by part",
    all(tab[p][:3] == by[p] for p in PARTS) and tab["T"][:4] == (52, 2, 46, 100) and "?" not in kind.values(), str(by))
chk("C1b", "no ID both a record and a MATCH row; 100 distinct IDs", not set(R) & set(M) and len(R) + len(M) == 100)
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
chk("C1d", "KNOWN DEFECT positions against AUDIT 12, by part", all(tab[p][4:8] == kc[p] for p in PARTS), str(kc) + str([k for k in kd if kd[k] == "?"]))
con = [k for k in R if kd.get(k) == "contested"]
sev = {p: tuple(sum(w in split_title(R[k]["title"])[1] for k in R if k[:2] == p and kind[k] == "ISSUE") for w in ("minor", "latent")) for p in PARTS}
chk("C1e", "severity words 'minor' and 'latent' against AUDIT 12", all(tab[p][8:10] == sev[p] for p in PARTS), str(sev))
bad = [k for k in R if kind[k] == "ISSUE" and not RC(k).startswith(split_title(R[k]["title"])[1].split(";")[0].rstrip(")"))]
chk("C1f", "the result in the title opens the record's result field", not bad, str(bad))
# C2 AUDIT section 11 and AFR
bad = [k for k in R if k in S11 and split_title(R[k]["title"]) != (S11[k]["finding"], S11[k]["result"])]
chk("C2a", "AUDIT 11 rows = record blocks (IDs, finding, result)", set(S11) == set(R) and not bad, str(bad))
chk("C2b", "AFR rows = record blocks, one to one", set(A) == set(R), f"{len(A)} rows")
bad = [k for k, (n, c) in A.items() if c[3] != S11[k]["finding"] or c[1] != S11[k]["comp"]]
chk("C2c", "AFR component and finding cells = AUDIT 11", not bad, str(bad))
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
        if not (u(f[fld][1]).startswith(x) and (cut or u(f[fld][1]) == x)):
            bad.append((k, fld))
known = ""
if AUDIT_FILE and bad == [("CW-07", "Intended behaviour and source")]:    # Revision 1 made this source text more exact; the register cell still holds the text committed at 4e488a30
    o = subprocess.run(["git", "-C", REPO, "show", f"4e488a30:{P['AUDIT']}"], check=True, capture_output=True).stdout.decode("utf-8").split("\n")[R["CW-07"]["f"]["Intended behaviour and source"][0] - 1]
    if u(FIELD.match(o)[2].strip()) == re.sub(r" \(AUDIT lines? [\d, and]+\)$", "", A["CW-07"][1][6]): bad, known = [], "; the cell of CW-07 (source) = the text committed at 4e488a30, which Revision 1 made more exact"
chk("C2d", "AFR field cells word for word = the AUDIT fields (or their marked opening)" + known, not bad, f"{bad[:12]} n={len(bad)}")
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
chk("C3a", "10 groups divide the 52 ISSUE records, each once", len(G) == 10 and Counter(allg) == Counter({k: 1 for k in R if kind[k] == "ISSUE"})
    and all(g["n"] == len(g["ids"]) for g in G))
gid = {i: g["id"] for g in G for i in g["ids"]}
bad, trt = [], {}
for k, (n, c) in A.items():
    t = c[13]
    if kind[k] == "ISSUE":
        m = re.match(r"A16 group (G\d+), (T[12]): (carried forward as a Phase 2 input|agreed, not carried forward)", t)
        if not m or m[1] != gid[k] or c[14] != "AGREED" or f"group {gid[k]};" not in c[12] or (m[2] == "T1") != m[3].startswith("carried"):
            bad.append((k, t[:80], c[14][:60]))
        else:
            trt[k] = m[2]
    elif not t.startswith("Not applicable — no treatment") or not c[14].startswith("UNKNOWN / NOT ESTABLISHED"):
        bad.append((k, t[:80], c[14]))
chk("C3b", "treatment, discussion and status cells of the 54 rows are complete and name the right group", not bad, str(bad[:6]))
bad = []
WORD = {"T1": "carry forward as a Phase 2 input", "T2": "agreed, not carried forward"}
for g in G:
    m = re.match(r"Rama's choice: (T[12]), (carry forward as a Phase 2 input|agreed, not carried forward)(?:, except ((?:(?:SD|JR|CW)-\d\d(?:, | and )?)+): (T[12]), [^.]*)?\.", g["text"])
    if not m or WORD[m[1]] != m[2]:
        bad.append((g["id"], g["text"][:90])); continue
    exc = set(re.findall(RX, m[3] or ""))
    if any(trt[i] != (m[4] if i in exc else m[1]) for i in g["ids"]) or not exc <= set(g["ids"]):
        bad.append((g["id"], "rows differ"))
    has = "CARRIED FORWARD - NOT APPROVED" in g["text"]
    if has != any(trt[i] == "T1" for i in g["ids"]):
        bad.append((g["id"], "consideration"))
chk("C3c", "each group line gives the treatment of its rows, with its exceptions and a consideration where a T1 stands", not bad, str(bad))
cnt = Counter(trt.values())
chk("C3d", "treatments: 52 in all, none T3", sum(cnt.values()) == 52 and set(cnt) <= {"T1", "T2"}, str(dict(cnt)))
tcr_i = next(k for k, l in enumerate(L["TCR"]) if l.startswith("## A16 — "))
tcr_j = next((k for k in range(tcr_i + 1, len(L["TCR"])) if L["TCR"][k].startswith("## ")), len(L["TCR"]))
tc = {cells(l)[0]: cells(l)[1] for l in L["TCR"][tcr_i:tcr_j] if l.startswith("| ") and len(cells(l)) == 2}
t2 = [i for i in R if trt.get(i) == "T2"]
phr = ("T1 for all 10 groups (52 findings)" if not t2 else "T2 for all 10 groups (52 findings)" if len(t2) == 52 else f"T1 for {52 - len(t2)} findings and T2 for {len(t2)} (")
chk("C3e", "the Topic Completion Register gives the same treatments", phr in tc["Issues raised with Rama"], phr)
# C4 OIR
chk("C4a", "OIR: 16 summary rows and 16 entries, A16-01 to A16-16", list(summ) == list(ent) == [f"A16-{i:02d}" for i in range(1, 17)])
need = ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
bad = [(k, x) for k, e in ent.items() for x in need if not e["f"].get(x)]
chk("C4b", "each entry has question, evidence, impact, owner, next action and status (Document 05, 11.2)", not bad, str(bad))
qs, kdq = {}, {}
for n, l in section("AUDIT", "### 10.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*?) Answers: (.*)$", l)
    if m:
        qs[m[1]] = (m[2], m[3], m[4])
for n, l in section("AUDIT", "### 10.2 "):
    m = re.match(r"^- \*\*KD-(\d+) \((.*?)\)\.\*\* (.*)$", l)
    if m:
        kdq[int(m[1])] = (m[2], m[3])
bad = [q for i, q in enumerate(sorted(qs), 1) if f"\"{qs[q][1]}\"" not in ent[f"A16-{i:02d}"]["f"]["Question or discrepancy"]]
chk("C4c", "A16-01 to A16-05 quote the AUDIT's five questions word for word", len(qs) == 5 and not bad, str(bad))
bad = [q for q in kdq if f"\"{kdq[q][1]}\"" not in ent[f"A16-{q + 5:02d}"]["f"]["Question or discrepancy"]]
chk("C4d", "A16-06 to A16-16 quote the AUDIT's eleven contested readings word for word", sorted(kdq) == list(range(1, 12)) and not bad, str(bad))
o3 = {k: re.findall(RX, summ[k][1][1]) for k in summ}
want = [re.findall(RX, qs[q][0]) for q in sorted(qs)] + [[kdq[q][0]] for q in sorted(kdq)]
chk("C4e", "records of the entries = the records of AUDIT 10.1 and 10.2; the contested eleven = the AUDIT titles",
    [o3[f"A16-{i:02d}"] for i in range(1, 17)] == want and set(con) == {v[0] for v in kdq.values()} and len(con) == 11, str(o3))
chk("C4f", "all sixteen entries are open; the treatment of their records agrees with the rows",
    all("OPEN QUESTION" in s[1][3] and "answered OPEN" in s[1][3] and ("none (UNKNOWN" in s[1][3] if k == "A16-05" else all(
        re.search(rf"{x}:? {trt[x]}\b", s[1][3]) for x in o3[k])) for k, s in summ.items())
    and all("OPEN QUESTION" in e["f"]["Status"] for e in ent.values()))
bad = [(k, x) for k, e in ent.items() for x in o3[k] if x not in e["f"]["Status"] or (x in gid and gid[x] not in e["f"]["Status"] + e["f"]["Resolution"] + e["f"]["Evidence"])]
chk("C4g", "each entry's status names its records and the entry their groups", not bad, str(bad))
allo = expand(tc["Open issues"], "A16-")
chk("C4h", "TCR entry A16 lists A16-01 to A16-16; status IN PROGRESS; record not started", allo == set(ent) and tc["Status"].startswith("IN PROGRESS")
    and tc["RECONCILED TOPIC RECORD"].startswith("Not started"), str(len(allo)))
s = tc["AUDIT"]
chk("C4i", "TCR's figures of the AUDIT = the counted figures", all(x in s for x in ("100 records and rows (ISSUE 52, UNKNOWN / NOT ESTABLISHED 2, MATCH 46)",
    "KNOWN DEFECT given 0, contested 11", "considered and not given 32, not considered 9", "279 intent-source rows", "24 conflicts")) and
    tuple(sum(v[x] for v in kc.values()) for x in range(4)) == (0, 11, 32, 9))
# C5 points
disp = {}
for n, l in section("AUDIT", "### 2.2 "):
    m = re.match(r"^\| ((?:DG|HB|OF|SI|HT)-[PU]\d\d) \| (.*) \|$", l)
    if m:
        assert m[1] not in disp
        disp[m[1]] = re.findall(RX, m[2])
ids = set(R) | set(M)
miss = [k for k in list(PT) + list(UN) if k not in disp]
chk("C5a", "41 points and 4 UNKNOWN items defined in the evidence files", len(PT) == 41 and len(UN) == 4)
s22 = "\n".join(l for n, l in section("AUDIT", "### 2.2 "))
chk("C5b", "each has a row in AUDIT 2.2 (HT-P01, HT-P02: AUDIT 4; HT-P03: CW-20; named below the table)", sorted(miss) == ["HT-P01", "HT-P02", "HT-P03"]
    and set(disp) <= set(PT) | set(UN) and all(x in s22 for x in miss) and "is CW-20" in s22, str(miss))
bad = [(k, x) for k, v in disp.items() for x in v if x not in ids]
chk("C5c", "every record named there exists", not bad, str(bad))
bad = [(k, x) for k, v in disp.items() if k in UN for x in v if kind.get(x) != "UNKNOWN"]
chk("C5d", "every UNKNOWN item is held by an UNKNOWN record", not bad, str(bad))
named = {x for k, v in disp.items() for x in v}
nop = sorted(k for k in R if kind[k] == "ISSUE" and k not in named)
chk("C5e", "ISSUE records that no other point names = the list of AUDIT 2.2", nop == sorted(["SD-14", "JR-09", "JR-16", "JR-18", "CW-20", "CW-21"]), str(nop))
q9 = [cells(l) for n, l in section("AUDIT", "### 2.3 ") if re.match(r"^\| \d+ \|", l)]
bad = [(c[0], x) for c in q9 for x in re.findall(RX, c[2]) if x not in ids]
chk("C5f", "the direction's nine questions; records named exist", [int(c[0]) for c in q9] == list(range(1, 10)) and not bad, str(bad))
# C6 inherited
t41 = [cells(l) for n, l in section("AUDIT", "### 4.1 ") if re.match(r"^\| (?!Item|---)", l)]
t42 = [cells(l) for n, l in section("AUDIT", "### 4.2 ") if re.match(r"^\| (?!Item|---)", l)]
s43 = " ".join(l for n, l in section("AUDIT", "### 4.3 "))
led = {}
for s in ("## 2. ", "## 3. ", "## 4. ", "## 6. "):
    k = []
    for n, l in section("HT", s):
        if l.startswith("### "):
            break
        if l.startswith("| ") and cells(l)[-1] in ("A", "R", "C"):
            k.append((cells(l)[0] if s in ("## 3. ", "## 6. ") else cells(l)[1], cells(l)[-1]))
    led[s.strip("# .")] = k
cc = {s: dict(Counter(x[1] for x in k)) for s, k in led.items()}
chk("C6a", "ledger rows by section 2, 3, 4, 6: 96, 19, 28, 15; section 5: 22", [len(k) for k in led.values()] == [96, 19, 28, 15]
    and sum(bool(re.match(r"^\| \d+ \|", l)) for n, l in section("HT", "## 5. ")) == 22, str(cc))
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
print("    section 6 rows:", led["6"])
print("    rows of AUDIT 4.1:", len(t41), " of 4.2:", len(t42))
bad = [(c[0], x) for c in t41 + t42 for x in re.findall(RX, c[1]) if x not in ids]
chk("C6c", "every record named in AUDIT 4.1 and 4.2 exists", not bad, str(bad))
# C7 citations
doc = T["AUDIT"] + "\n" + T["IS"]
u = sorted(x for x in set(re.findall(r"\b(?:DG|HB|OF|SI|HT)-S\d{3}\b", doc)) if x not in ST)
chk("C7a", "every STUDY statement ID named in the AUDIT and the intent-sources file exists", not u, str(u))
isc = set(re.findall(r"\bIS-\d{3}\b", doc)) - set(ISR)
icc = set(re.findall(r"(?<!A\d\d )(?<!OIR )\bIC-\d\d\b", doc)) - set(ICR)
chk("C7b", "every IS and IC number named exists", not isc and not icc, f"IS {sorted(isc)}; IC {sorted(icc)}")
u = sorted(x for x in set(re.findall(r"\b(?:DG|HB|OF|SI|HT)-[SPU]\d{2,3}\b", T["STUDY"])) if x not in ST and x not in PT and x not in UN)
chk("C7c", "every statement, point and UNKNOWN ID named in the STUDY exists", not u, str(u))
u = sorted(set(re.findall(RX, T["IS"])) - ids)
chk("C7d", "every record named in the intent-sources file exists", not u, str(u))
u = sorted(set(re.findall(RX, T["AUDIT"])) - ids)
chk("C7e", "every record named in the AUDIT exists", not u, str(u))
# C8 conflicts
blk = lambda x: R[x]["title"] + " ".join(v[1] for v in R[x]["f"].values()) if x in R else " ".join(M[x][1])
bad = [(k, x) for k, (n, c) in ICR.items() for x in re.findall(RX, c[-1]) if k not in expand(blk(x), "IC-")]
chk("C8a", "24 conflicts; each record named in a conflict row names the conflict", len(ICR) == 24 and not bad, str(bad))
bad = [(k, x) for k, (n, c) in ISR.items() for x in re.findall(RX, c[-1]) if x in ids and k not in expand(blk(x), "IS-")]
chk("C8b", "each record named in an IS row cites that row", not bad, f"{len(bad)} {bad[:20]}")
# C9 section 8
s8 = "\n".join(l for n, l in section("AUDIT", "## 8. "))
want = ["DG-S055", "DG-S042", "DG-S005", "DG-S047", "HB-S019", "HB-S041", "OF-S027", "SI-S031"]
chk("C9", "AUDIT 8 names the eight statements to correct, complete or condition, and HB-U01; all exist", all(w in s8 and w in ST for w in want)
    and "HB-U01" in s8 and "HB-U01" in UN and not [x for x in re.findall(RX, s8) if x not in ids], str(sorted(set(re.findall(r"\b(?:DG|HB|OF|SI)-S\d{3}\b", s8)))))
# C10 files unchanged since their commits
for k, c in [(k, "7696aa92") for k in ("STUDY", "DG", "HB", "OF", "SI", "HT")] + [("AUDIT", "4e488a30"), ("IS", "4e488a30")]:
    old = subprocess.run(["git", "-C", REPO, "show", f"{c}:{P[k]}"], check=True, capture_output=True).stdout
    if k == "AUDIT" and AUDIT_FILE:
        import difflib
        a, b = old.decode("utf-8").split("\n"), T["AUDIT"].split("\n"); s13 = next(i for i, l in enumerate(b) if l.startswith("### 13.4 ")); s14 = next(i for i, l in enumerate(b) if l.startswith("## 14. "))
        ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != "equal"]
        rep = [b[o[3]][:40] for o in ops if o[0] == "replace"]; ins = [(o[3], o[4]) for o in ops if o[0] == "insert"]
        ok = (all(o[0] in ("replace", "insert") and (o[0] == "insert" or o[2] - o[1] == o[4] - o[3] == 1) for o in ops) and len(rep) == 4 and rep[0].startswith("**Revision history:**")
              and b[ops[1][3]].startswith("- **Intended behaviour and source:** \"Best-effort Telegram") and rep[2].startswith("| CW-44 |") and rep[3].startswith("- The officer's two e-mail")
              and len(ins) == 2 and b[ins[0][0]].startswith("- **Revision 1.**") and ins[0][1] - ins[0][0] == 1 and s13 - 1 <= ins[1][0] and ins[1][1] <= s14 and b[s13 - 1] == "")
        chk("C10 AUDIT", f"Revision 1 differs from {c} only in the revision history, CW-07 (source), CW-44, 13.1 (third point), 13.2 (one point added) and 13.4 (new)", ok, SHA[k][:8])
        continue
    chk("C10 " + k, f"unchanged since {c}", hashlib.sha256(old).hexdigest() == SHA[k], SHA[k][:8])
# C11 coverage
cit = set()
for pre in ("DG-S", "HB-S", "OF-S"):
    cit |= expand(T["AUDIT"].replace(s8, s8), pre)
s25 = "\n".join(l for n, l in section("AUDIT", "### 2.5 "))
cit2 = set()
for pre in ("DG-S", "HB-S", "OF-S"):
    cit2 |= expand(T["AUDIT"].replace(s25, ""), pre)
unc = [s for s in ST if s[:2] in ("DG", "HB", "OF") and s not in cit2]
cn = Counter(s[:2] for s in ST)
chk("C11", "every DG, HB and OF statement is cited in the AUDIT, ranges expanded, DG-S032 apart; 59, 48, 67, 15, 12", unc == ["DG-S032"] and
    dict(cn) == {"DG": 59, "HB": 48, "OF": 67, "SI": 15, "HT": 12}, str(unc))
# C12 handoffs section 9
h9 = [cells(l) for n, l in section("AUDIT", "## 9. ") if re.match(r"^\| A\d\d", l)]
bad = [x for r in h9 for x in re.findall(RX, r[-1]) if x not in ids]
chk("C12", "hand-off rows of AUDIT 9; records named exist", not bad and len(h9) == 14, f"{len(h9)} rows")
pairs = []
for r in h9:
    for x in re.findall(RX, r[-1]):
        own = R[x]["f"]["Owner"][1] if x in R else " ".join(M[x][1])
        if r[0] not in own:
            pairs.append((r[0], x, r[0] in blk(x)))
back = []
rows9 = {r[0]: re.findall(RX, r[-1]) for r in h9}
for x in R:
    for t in set(re.findall(r"\bA\d\d\b", R[x]["f"]["Owner"][1])) - {"A16"}:
        if x not in rows9.get(t, []):
            back.append((x, t))
print("    C12 pairs whose Owner field does not name the topic (last: the record names it elsewhere):", pairs)
print("    Owner names a topic that the hand-off row does not give:", len(back), back)
# C13 line references
N = {"REG": "config/cron_registry.yaml", "CRG": "core/cron_registry.py", "GEN": "scripts/generate_crontab.py", "CRON": "deploy/cron/trading-system.cron",
     "HBT": "utils/cron_heartbeat.py", "OFF": "scripts/cron_officer.py", "RND": "scripts/cron_report_render.py", "DRF": "scripts/check_cron_drift.py",
     "WDG": "scripts/cron_watchdog.py", "PCM": "deploy/hooks/pre-commit", "PRE": "deploy/hooks/pre-receive", "POST": "deploy/hooks/post-receive",
     "WSV": "deploy/systemd/cron-watchdog.service", "WTM": "deploy/systemd/cron-watchdog.timer"}
LEG = "/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"
B = "970aabf3c78d777d9d34549e021f7c8e756c7bdb"
paths = set(subprocess.run(["git", "-C", LEG, "ls-tree", "-r", "--name-only", B], check=True, capture_output=True, text=True).stdout.split("\n"))
_len = {}


def flen(f):
    if f not in _len:
        _len[f] = len(subprocess.run(["git", "-C", LEG, "show", f"{B}:{f}"], check=True, capture_output=True).stdout.decode("utf-8", "replace").split("\n"))
    return _len[f]


assert all(f in paths for f in N.values()), [f for f in N.values() if f not in paths]
tot, bad = 0, []
LR = r"(L\d+(?:-\d+)?(?:(?:, | and |; )L\d+(?:-\d+)?)*)"
for k, r in list(R.items()) + [(k, {"f": {"row": (n, " ".join(c))}}) for k, (n, c) in M.items()]:
    for fld, (n, tx) in r["f"].items():
        hits = [(N[m[1]], m[2], m[0]) for m in re.finditer(r"\b(" + "|".join(sorted(N, key=len, reverse=True)) + r") " + LR, tx)]
        hits += [(m[1], m[2], m[0]) for m in re.finditer(r"`([^`\s]+)` " + LR.replace("| and |; ", "| and "), tx) if m[1] in paths]
        for f, refs, whole in hits:
            for a, b in re.findall(r"L(\d+)(?:-(\d+))?", refs):
                tot += 1
                if int(b or a) > flen(f) or int(b or a) < int(a):
                    bad.append((k, whole))
chk("C13", "line references of the 100 records lie inside the baseline files", not bad, f"{tot} references in {len(_len)} files; {bad}")
# versions of the registers: the last "... version" of each revision history
ORD = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9}
TENS = {"twent": 20, "thirt": 30, "fort": 40, "fift": 50, "sixt": 60, "sevent": 70, "eight": 80, "ninet": 90}
vers = {}
for k in ("AFR", "OIR", "DR", "TCR"):
    h = next(l for l in L[k] if l.startswith("**Revision history:**"))
    w = re.findall(r"([A-Z][a-z]+(?:-[a-z]+)*) version, \d{4}-\d\d-\d\d", h)[-1].lower()
    x = 100 if w.startswith("hundred") else 0
    last = w.split("-")[-1]
    if last in ORD:
        x += ORD[last] + sum(v for t, v in TENS.items() if any(q.startswith(t) and q != last for q in w.split("-")))
    else:
        x += next(v for t, v in TENS.items() if last.startswith(t))
    sfx = {1: "st", 2: "nd", 3: "rd"}.get(x % 10 if x % 100 not in (11, 12, 13) else 0, "th")
    vers[k] = f"{x}{sfx} version"
print("    versions:", vers)
exp = {("A02", "CW-20"), ("A02", "CW-13"), ("A04", "CW-04"), ("A05", "JR-06"), ("A19", "SD-30"), ("A20", "JR-14")}
assert {p[:2] for p in pairs} == exp and not back
c12 = ("**The known differences (C12).** AUDIT 9 names A02 for CW-13 and CW-20, A04 for CW-04, A05 for JR-06, A19 for SD-30 and A20 for JR-14, while the Owner "
       "fields of these six do not name that topic: four of them name it in another field, JR-14 speaks of \"the owners of the scripts\", and SD-30, a MATCH row, "
       "says only that no test compares the two files. The Owner field of each record governs. No result, count, owner or status changes.")
assert "the owners of the scripts" in R["JR-14"]["f"]["Owner"][1] and "no test compares the two files" in " ".join(M["SD-30"][1])
assert [p[2] for p in pairs] == [True, True, True, True, False, False]
print("CHECKS", nchk, "FAILS", fails)
json.dump({"checks": nchk, "fails": fails, "nref": nref, "nline": tot, "versions": vers, "c12": c12, "pairs": pairs, "back": back}, open(sys.argv[1], "w"), indent=1)
