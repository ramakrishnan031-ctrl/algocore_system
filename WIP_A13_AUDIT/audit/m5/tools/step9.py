"""Document 04, section 4, step 9: reconcile the A13 findings with the evidence and the registers, by program, from the
files committed at 0feddade only. Prints one line per check: PASS / DIFF with the figures."""
import sys
sys.path.insert(0, "/home/user/a13_work/m5/tools")
from m5lib import *
from collections import Counter
R, M, S11, A, G = records(), match_rows(), section11(), afr_rows(), groups()
summ, ent = oir()
PT, UN = points()
ST = statements()
ISR, ICR = is_rows()
RX = r"\b(?:KE|BK|RV)-\d\d\b"
fails = 0


def chk(code, what, ok, detail=""):
    global fails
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
    m = re.match(r"^\| (KE|BK|RV) \|", l)
    if m:
        tab[m[1]] = tuple(int(x) for x in cells(l)[1:])
    if l.startswith("| **Total**"):
        tab["T"] = tuple(int(x.strip("*")) for x in cells(l)[1:])
chk("C1a", "record blocks and MATCH rows against AUDIT 12, by part",
    all(tab[p][:3] == by[p] for p in PARTS) and tab["T"][:4] == (48, 3, 52, 103) and "?" not in kind.values(), str(by))
chk("C1b", "no ID both a record and a MATCH row; 103 distinct IDs", not set(R) & set(M) and len(R) + len(M) == 103)
chk("C1c", "every record has the eleven fields", all(list(r["f"]) == FIELDS for r in R.values()),
    str([k for k, r in R.items() if list(r["f"]) != FIELDS]))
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
bad = [k for k in R if kind[k] == "ISSUE" and not RC(k).startswith(split_title(R[k]["title"])[1].split(";")[0])]
chk("C1f", "the result in the title opens the record's result field", not bad, str(bad))
# C2 AUDIT section 11 and AFR
bad = [k for k in R if k in S11 and split_title(R[k]["title"]) != (S11[k]["finding"], S11[k]["result"])]
chk("C2a", "AUDIT 11 rows = record blocks (IDs, finding, result)", set(S11) == set(R) and not bad, str([(k, S11[k]["result"], split_title(R[k]["title"])[1]) for k in bad][:4]))
chk("C2b", "AFR rows = record blocks, one to one", set(A) == set(R), f"{len(A)} rows")
bad = [k for k, (n, c) in A.items() if c[3] != S11[k]["finding"] or c[1] != S11[k]["comp"]]
chk("C2c", "AFR component and finding cells = AUDIT 11", not bad, str(bad))
bad = []
for k, (n, c) in A.items():
    f = R[k]["f"]
    for cell, fld in ((c[2], "Area and flow"), (c[4], "Issue category")):
        if cell.rstrip() != f[fld][1].rstrip():
            bad.append((k, fld))
    for cell, fld in ((c[7], "Actual code path"), (c[9], "Evidence"), (c[10], "Result and classification"), (c[11], "Severity or impact")):
        if re.sub(r" \(AUDIT lines? [\d, and]+\)$", "", cell) != f[fld][1]:
            bad.append((k, fld))
    for cell, fld in ((c[6], "Intended behaviour and source"), (c[8], "Actual behaviour and effective value")):
        x = re.sub(r" \(AUDIT lines? [\d, and]+\)$", "", cell)
        cut = x.endswith("(…)")
        x = re.sub(r" ?\(…\)$", "", x)
        if not (f[fld][1].startswith(x) and (cut or f[fld][1] == x)):
            bad.append((k, fld))
chk("C2d", "AFR field cells word for word = the AUDIT fields (or their marked opening)", not bad, f"{bad[:12]} n={len(bad)}")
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
chk("C3a", "11 groups divide the 48 ISSUE records, each once", len(G) == 11 and Counter(allg) == Counter({k: 1 for k in R if kind[k] == "ISSUE"})
    and all(g["n"] == len(g["ids"]) for g in G))
gid = {i: g["id"] for g in G for i in g["ids"]}
trt = {i: ("T2" if i == "KE-14" else "T1") for i in allg}
g11 = next(g for g in G if g["id"] == "G11")
chk("C3b", "every group line T1; G11 names KE-14 as its one T2, with no consideration", all(g["text"].startswith("Rama's choice: T1") for g in G)
    and [g["id"] for g in G if "T2" in g["text"].split("Question:")[0]] == ["G11"] and "except KE-14: T2, agreed, not carried forward" in g11["text"]
    and "carried forward for BK-05 and KE-23 only, and KE-14 has none" in g11["text"])
bad = []
for k, (n, c) in A.items():
    t = c[13]
    if kind[k] == "ISSUE":
        if not t.startswith(f"A13 group {gid[k]}, {trt[k]}:") or c[14] != "AGREED" or f"group {gid[k]};" not in c[12]:
            bad.append((k, t[:80], c[14][:60]))
    elif not t.startswith("Not applicable — no treatment") or not c[14].startswith("UNKNOWN / NOT ESTABLISHED"):
        bad.append((k, t[:80], c[14]))
chk("C3c", "treatment, discussion and status cells of the 51 rows agree with the group lines", not bad, str(bad[:6]))
cnt = Counter(re.match(r"A13 group G\d+, (T\d):", c[13])[1] for k, (n, c) in A.items() if kind[k] == "ISSUE")
chk("C3d", "treatments: T1 47, T2 1 (KE-14), none T3", cnt == Counter({"T1": 47, "T2": 1}), str(dict(cnt)))
# C4 OIR
chk("C4a", "OIR: 6 summary rows and 6 entries, A13-01 to A13-06", list(summ) == list(ent) == [f"A13-{i:02d}" for i in range(1, 7)])
need = ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
bad = [(k, x) for k, e in ent.items() for x in need if not e["f"].get(x)]
chk("C4b", "each entry has question, evidence, impact, owner, next action and status (Document 05, 11.2)", not bad, str(bad))
qs, kdq = {}, {}
for n, l in section("AUDIT", "### 10.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*?) Answers: (.*)$", l)
    if m:
        qs[m[1]] = (m[2], m[3], m[4])
for n, l in section("AUDIT", "### 10.2 "):
    m = re.match(r"^- \*\*(KD-\d) \((.*?)\)\.\*\* (.*)$", l)
    if m:
        kdq[m[1]] = (m[2], m[3])
bad = [q for i, q in enumerate(sorted(qs), 1) if f"\"{qs[q][1]}\"" not in ent[f"A13-{i:02d}"]["f"]["Question or discrepancy"]]
chk("C4c", "A13-01 to A13-03 quote the AUDIT's three questions word for word", len(qs) == 3 and not bad, str(bad))
bad = [q for i, q in enumerate(sorted(kdq), 4) if f"\"{kdq[q][1]}\"" not in ent[f"A13-{i:02d}"]["f"]["Question or discrepancy"]]
chk("C4d", "A13-04 to A13-06 quote the AUDIT's three contested readings word for word", len(kdq) == 3 and not bad, str(bad))
o3 = {k: re.findall(RX, summ[k][1][1]) for k in summ}
chk("C4e", "records of the entries = the records of AUDIT 10.1 and 10.2; the contested three = the AUDIT titles",
    [o3[f"A13-{i:02d}"] for i in range(1, 7)] == [["RV-07"], ["RV-01", "RV-15"], ["BK-04", "RV-14"], ["KE-04"], ["KE-09"], ["RV-10"]]
    and con == ["KE-04", "KE-09", "RV-10"] and [re.findall(RX, qs[q][0]) for q in sorted(qs)] == [["RV-07"], ["RV-01", "RV-15"], ["BK-04", "RV-14"]]
    and [kdq[k][0] for k in sorted(kdq)] == con, str(o3))
chk("C4f", "all six entries are open; every treatment of their records is T1, agreed", all("OPEN QUESTION" in s[1][3] and "answered OPEN" in s[1][3]
    and "T1, agreed" in s[1][3] for s in summ.values()) and all("OPEN QUESTION" in e["f"]["Status"] for e in ent.values()))
bad = [(k, x) for k, e in ent.items() for x in o3[k] if f"{x}" not in e["f"]["Status"] or gid[x] not in e["f"]["Status"]]
chk("C4g", "each entry's status names its records and their groups", not bad, str(bad))
i = next(k for k, l in enumerate(L["TCR"]) if l.startswith("## A13 — "))
j = next(k for k in range(i + 1, len(L["TCR"])) if L["TCR"][k].startswith("## "))
tc = {cells(l)[0]: cells(l)[1] for l in L["TCR"][i:j] if l.startswith("| ") and len(cells(l)) == 2}
allo = expand(tc["Open issues"], "A13-")
chk("C4h", "TCR entry A13 lists A13-01 to A13-06; status IN PROGRESS; record not started", allo == set(ent) and tc["Status"].startswith("IN PROGRESS")
    and tc["RECONCILED TOPIC RECORD"].startswith("Not started"), str(sorted(allo)))
s = tc["AUDIT"]
chk("C4i", "TCR's figures of the AUDIT = the counted figures", all(x in s for x in ("103 records and rows (ISSUE 48, UNKNOWN / NOT ESTABLISHED 3, MATCH 52)",
    "given 0, contested 3 (KE-04, KE-09 and RV-10), considered and not given 34, not considered 11", "257 intent-source rows", "21 conflicts")))
# C5 points
disp = {}
for n, l in section("AUDIT", "### 2.2 "):
    m = re.match(r"^\| ((?:KW|TB|RR|IV|IH)-[PU]\d\d) \| (.*) \|$", l)
    if m:
        assert m[1] not in disp
        disp[m[1]] = re.findall(RX, m[2])
ids = set(R) | set(M)
miss = [k for k in list(PT) + list(UN) if k not in disp]
chk("C5a", "41 points and 10 UNKNOWN items defined in the evidence files", len(PT) == 41 and len(UN) == 10)
chk("C5b", "each has a row in AUDIT 2.2 (IH-P01, IH-P02: AUDIT 4, no row)", miss == ["IH-P01", "IH-P02"] and set(disp) <= set(PT) | set(UN), str(miss))
bad = [(k, x) for k, v in disp.items() for x in v if x not in ids]
chk("C5c", "every record named there exists", not bad, str(bad))
bad = [(k, x) for k, v in disp.items() if k in UN for x in v if kind.get(x) != "UNKNOWN"]
chk("C5d", "every UNKNOWN item is held by an UNKNOWN record", not bad, str(bad))
named = {x for k, v in disp.items() for x in v}
nop = sorted(k for k in R if kind[k] == "ISSUE" and k not in named)
chk("C5e", "ISSUE records that no point names = the list of AUDIT 2.2", nop == sorted(["KE-15", "KE-20", "KE-21", "KE-22", "KE-23", "BK-11", "BK-12"]), str(nop))
q30 = [cells(l) for n, l in section("AUDIT", "### 2.3 ") if re.match(r"^\| \d+ \|", l)]
bad = [(c[0], x) for c in q30 for x in re.findall(r"(?<!A12 )" + RX, c[2]) if x not in ids]
chk("C5f", "the direction's 30 questions; records named exist", [int(c[0]) for c in q30] == list(range(1, 31)) and not bad, str(bad))
# C6 inherited
t41 = [cells(l) for n, l in section("AUDIT", "### 4.1 ") if re.match(r"^\| A\d\d ", l)]
t42 = [cells(l) for n, l in section("AUDIT", "### 4.2 ") if re.match(r"^\| (?!Item|---)", l)]
led = []
for s in ("## 2. ", "## 3. ", "## 4. ", "## 5. ", "## 8. "):
    k = []
    for n, l in section("IH", s):
        if l.startswith("### "):
            break
        if l.startswith("| ") and cells(l)[-1] in ("A", "R", "C"):
            k.append((cells(l)[1] if s != "## 5. " else cells(l)[0], cells(l)[-1]))
    led.append((s.strip("# ."), k))
cc = {s: dict(Counter(x[1] for x in k)) for s, k in led}
tot = Counter(x[1] for s, k in led for x in k)
chk("C6a", "ledger rows by section 2, 3, 4, 5, 8: 90, 7, 6, 22, 28", [len(k) for s, k in led] == [90, 7, 6, 22, 28], str(cc))
chk("C6b", "items marked A = the 14 of AUDIT 4.1", tot["A"] == len(t41) == 14, f"A {tot['A']}, rows {len(t41)}")
print("    dispositions in all:", dict(tot), "; rows of AUDIT 4.2:", len(t42))
bad = [(c[0], x) for c in t41 + t42 for x in re.findall(RX, c[1]) if x not in ids]
chk("C6c", "every record named in AUDIT 4.1 and 4.2 exists", not bad, str(bad))
la = sorted(x[0] for s, k in led for x in k if x[1] == "A"); ta = sorted(c[0] for c in t41)
print("    A in the ledger:", la); print("    A in the AUDIT :", ta)
lr = [x[0] for s, k in led for x in k if x[1] == "R"]; tr = [c[0] for c in t42]
print("    R in the ledger not verbatim in 4.2:", [x for x in lr if x not in tr][:60]); print("    rows of 4.2 not verbatim in the ledger:", [x for x in tr if x not in lr][:60])
# C7 citations
doc = T["AUDIT"] + "\n" + T["IS"]
u = sorted(x for x in set(re.findall(r"\b(?:KW|TB|RR|IV|IH)-S\d{3}\b", doc)) | expand(doc, "KW-S") | expand(doc, "TB-S") | expand(doc, "RR-S") if x not in ST)
print("    IDs reached only by a range that skips unused numbers:", u[:80])
u = sorted(x for x in set(re.findall(r"\b(?:KW|TB|RR|IV|IH)-S\d{3}\b", doc)) if x not in ST)
chk("C7a", "every STUDY statement ID named in the AUDIT and the intent-sources file exists", not u, str(u))
isc = set(re.findall(r"\bIS-\d{3}\b", doc)) - set(ISR)
icc = set(re.findall(r"\bIC-\d\d\b", doc)) - set(ICR)
chk("C7b", "every IS number named exists (IS-259 is named only as 'not used'); IC numbers above 21 are other topics' own", isc <= {"IS-259"}, f"IS {sorted(isc)}; IC {sorted(icc)}")
u = sorted(x for x in set(re.findall(r"\b(?:KW|TB|RR|IV|IH)-[SPU]\d{2,3}\b", T["STUDY"])) if x not in ST and x not in PT and x not in UN)
chk("C7c", "every statement, point and UNKNOWN ID named in the STUDY exists", not u, str(u))
u = sorted(set(re.findall(RX, T["IS"])) - ids)
chk("C7d", "every record named in the intent-sources file exists", not u, str(u))
u = sorted(set(re.findall(RX, T["AUDIT"])) - ids)
chk("C7e", "every record named in the AUDIT exists (KE-47: withdrawn, named in 13.2)", u == ["KE-47"], str(u))
# C8 conflicts
bad = []
for k, (n, c) in ICR.items():
    for x in re.findall(RX, c[-1]):
        blk = R[x]["title"] + " ".join(v[1] for v in R[x]["f"].values()) if x in R else " ".join(M[x][1])
        if k not in blk:
            bad.append((k, x))
chk("C8a", "21 conflicts; each record named in a conflict row names the conflict", len(ICR) == 21 and not bad, str(bad))
bad = [(k, x) for k, (n, c) in ISR.items() for x in re.findall(RX, c[-1]) if x in ids and k not in
       expand(R[x]["title"] + " ".join(v[1] for v in R[x]["f"].values()) if x in R else " ".join(M[x][1]), "IS-")]
chk("C8b", "each record named in an IS row cites that row", not bad, f"{len(bad)} {bad[:20]}")
# C9 section 8
s8 = "\n".join(l for n, l in section("AUDIT", "## 8. "))
want = ["KW-S028", "RR-S102", "RR-S087", "IV-S036", "RR-S050", "RR-S054"]
chk("C9", "AUDIT 8 names the six statements to correct, complete or condition; all exist", all(w in s8 and w in ST for w in want)
    and not [x for x in re.findall(RX, s8) if x not in ids], str(sorted(set(re.findall(r"\b(?:KW|TB|RR|IV)-S\d{3}\b", s8)))))
# C10 files unchanged since their commits
for k, c in (("STUDY", "42ea5a15"), ("KW", "42ea5a15"), ("TB", "42ea5a15"), ("RR", "42ea5a15"), ("IV", "42ea5a15"), ("IH", "42ea5a15"), ("AUDIT", "8ff645b0"), ("IS", "8ff645b0")):
    old = subprocess.run(["git", "-C", REPO, "show", f"{c}:{P[k]}"], check=True, capture_output=True).stdout
    chk("C10 " + k, f"unchanged since {c}", hashlib.sha256(old).hexdigest() == SHA[k], SHA[k][:8])
# C11 coverage
cit = set()
for pre in ("KW-S", "TB-S", "RR-S"):
    cit |= expand(T["AUDIT"], pre)
unc = [s for s in ST if s[:2] in ("KW", "TB", "RR") and s not in cit]
cn = Counter(s[:2] for s in ST)
chk("C11", "every KW, TB and RR statement is cited in the AUDIT, ranges expanded; 74, 48, 75, 23, 8", not unc and dict(cn) == {"KW": 74, "TB": 48, "RR": 75, "IV": 23, "IH": 8}, str(unc))
# C12 handoffs section 9
h9 = [cells(l) for n, l in section("AUDIT", "## 9. ") if re.match(r"^\| A\d\d", l)]
bad = [x for r in h9 for x in re.findall(RX, r[-1]) if x not in ids]
chk("C12", "hand-off rows of AUDIT 9; records named exist", not bad and len(h9) == 12, f"{len(h9)} rows")
bad = []
for r in h9:
    for t in re.findall(r"A\d\d", r[0]):
        for x in re.findall(RX, r[-1]):
            own = " ".join(v[1] for v in R[x]["f"].values()) if x in R else " ".join(M[x][1])
            if t not in own:
                bad.append((t, x))
exp = {("A09", "KE-22"), ("A10", "BK-12"), ("A10", "RV-13"), ("A14", "BK-08"), ("A14", "KE-17")}
chk("C12b", "each record of a hand-off row names the topic, except the known five pairs (A09 and A10 share one row; A14 for BK-08 and KE-17 stands in AUDIT 9 only)", set(bad) == exp, str(bad))
# C13 line references
N = {"KS": "capital/kill_switch.py", "RSH": "deploy/resume.sh", "CKS": "scripts/clear_kill_switch.py", "MAIN": "main.py", "SU": "utils/startup_checks.py",
     "SS": "core/state_store.py", "SCH": "core/schema.sql", "CON": "core/constants.py", "TA": "core/time_authority.py", "FXT": "core/effect_telemetry.py",
     "PH": "broker/position_helpers.py", "ZA": "broker/zerodha_adapter.py", "OM": "broker/order_monitor.py", "TM": "broker/token_monitor.py",
     "OP": "orders/order_placer.py", "OMGR": "orders/order_manager.py", "ORC": "orders/order_reconciler.py", "EOD": "orders/eod_squareoff.py",
     "MIS": "orders/mis_autosquareoff.py", "TRM": "orders/tgt_retry_manager.py", "CGM": "orders/cnc_gtt_monitor.py", "WHR": "signals/webhook_receiver.py",
     "SP": "signals/signal_processor.py", "RE": "capital/risk_engine.py", "FM": "capital/fund_manager.py", "DH": "capital/drift_handler.py",
     "SG": "capital/strategy_governor.py", "LF": "data/live_feed.py", "HS": "scripts/healthcheck_server.py", "LP": "scripts/liveness_probe.py",
     "SM": "scripts/system_manager.py", "DR": "reports/daily_report.py", "PFS": "scripts/preflight/checks/state.py", "PFA": "scripts/preflight/autofix.py",
     "TW": "deploy/token_watcher.sh", "UNIT": "deploy/systemd/trading-system.service", "CFG": "config/system_config.yaml",
     "LD": "docs/locked_decisions.yaml", "DS": "docs/v2_design_spec.md"}
LEG = "/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"
B = "970aabf3c78d777d9d34549e021f7c8e756c7bdb"
ln = {}
for k, f in N.items():
    p = subprocess.run(["git", "-C", LEG, "show", f"{B}:{f}"], capture_output=True)
    if p.returncode:
        print("    no file at the baseline for", k, f)
        continue
    ln[k] = p.stdout.decode("utf-8", "replace").count("\n") + 1
tot, bad = 0, []
for k, r in list(R.items()) + [(k, {"f": {"row": (n, " ".join(c))}}) for k, (n, c) in M.items()]:
    for fld, (n, tx) in r["f"].items():
        for m in re.finditer(r"\b(" + "|".join(sorted(ln, key=len, reverse=True)) + r") (L\d+(?:-\d+)?(?:, L\d+(?:-\d+)?)*)", tx):
            for a, b in re.findall(r"L(\d+)(?:-(\d+))?", m[2]):
                tot += 1
                if int(b or a) > ln[m[1]] or int(b or a) < int(a):
                    bad.append((k, m[0]))
chk("C13", "line references of the 103 records lie inside the baseline files", not bad, f"{tot} references; {bad}")
print("FAILS", fails)
