"""Document 04, section 4, step 9: reconcile the A12 findings with the evidence and the registers, by program, from the
files committed at 6a25b997 only. Prints one line per check: PASS / DIFF with the figures."""
import sys
sys.path.insert(0, "/home/user/a12_work/m5/tools")
from m5lib import *
from collections import Counter
R, M, S12, A, G = records(), match_rows(), section12(), afr_rows(), groups()
summ, ent = oir()
PT, UN = points()
ST = statements()
ISR, ICR = is_rows()
fails = 0


def chk(code, what, ok, detail=""):
    global fails
    if not ok:
        fails += 1
    print(f"{code} {'PASS' if ok else 'DIFF'} {what}" + (f": {detail}" if detail else ""))


def split_title(t):
    m = re.search(r" \(((?:ISSUE|UNKNOWN)[^()]*(?:\([^()]*\)[^()]*)*)\)$", t)
    return t[:m.start()], m[1]


kind = {k: ("ISSUE" if r["f"]["Result and classification"][1].startswith("ISSUE") else
            "UNKNOWN" if r["f"]["Result and classification"][1].startswith("UNKNOWN / NOT ESTABLISHED") else "?")
        for k, r in R.items()}
# C1 totals
by = {p: (sum(kind[k] == "ISSUE" for k in R if k[:2] == p), sum(kind[k] == "UNKNOWN" for k in R if k[:2] == p),
          sum(k[:2] == p for k in M)) for p in PARTS}
tab = {}
for n, l in section("AUDIT", "## 14. "):
    m = re.match(r"^\| (AM|EQ|AR|EJ) \(section", l)
    if m:
        tab[m[1]] = tuple(int(x) for x in cells(l)[1:])
    if l.startswith("| **Total**"):
        tab["T"] = tuple(int(x.strip("*")) for x in cells(l)[1:])
chk("C1a", "record blocks and MATCH rows against AUDIT 14, by part",
    all(tab[p][:3] == by[p] for p in PARTS) and tab["T"][:4] == (92, 5, 54, 151) and "?" not in kind.values(), str(by))
chk("C1b", "no ID both a record and a MATCH row; 151 distinct IDs", not set(R) & set(M) and len(R) + len(M) == 151)
chk("C1c", "every record has the eleven fields", all(list(r["f"]) == FIELDS for r in R.values()),
    str([k for k, r in R.items() if list(r["f"]) != FIELDS]))
# KD
kd = {}
for k, r in R.items():
    if kind[k] != "ISSUE":
        continue
    res = split_title(r["title"])[1]
    rc = r["f"]["Result and classification"][1]
    if "KNOWN DEFECT (provisional)" in res and "inherited" not in res:
        kd[k] = "given"
    elif "KNOWN DEFECT contested" in res:
        kd[k] = "contested"
    elif "KNOWN DEFECT not considered" in rc:
        kd[k] = "not considered"
    elif "KNOWN DEFECT considered" in rc:
        kd[k] = "considered"
    else:
        kd[k] = "?"
kc = {p: tuple(sum(v == x for k, v in kd.items() if k[:2] == p) for x in ("given", "contested", "considered", "not considered"))
      for p in PARTS}
chk("C1d", "KNOWN DEFECT positions against AUDIT 14, by part", all(tab[p][4:8] == kc[p] for p in PARTS), str(kc))
giv = sorted(k for k, v in kd.items() if v == "given")
con = [k for k in R if kd.get(k) == "contested"]
sev = {p: tuple(sum(w in split_title(R[k]["title"])[1] for k in R if k[:2] == p and kind[k] == "ISSUE") for w in ("minor", "latent"))
       for p in PARTS}
chk("C1e", "severity words 'minor' and 'latent' against AUDIT 14", all(tab[p][8:10] == sev[p] for p in PARTS), str(sev))
# C2 AUDIT section 12 and AFR
chk("C2a", "AUDIT 12 rows = record blocks (IDs, finding, result)", set(S12) == set(R) and all(
    split_title(R[k]["title"]) == (S12[k]["finding"], S12[k]["result"]) for k in R),
    str([k for k in R if k in S12 and split_title(R[k]["title"]) != (S12[k]["finding"], S12[k]["result"])]))
chk("C2b", "AFR rows = record blocks, one to one", set(A) == set(R), f"{len(A)} rows")
bad = [k for k, (n, c) in A.items() if c[3] != S12[k]["finding"] or c[1] != S12[k]["comp"]]
chk("C2c", "AFR component and finding cells = AUDIT 12", not bad, str(bad))
bad = []
for k, (n, c) in A.items():
    f = R[k]["f"]
    # classification cell starts with the record's result field
    for cell, fld in ((c[2], "Area and flow"), (c[4], "Issue category")):
        if cell.rstrip() != f[fld][1].rstrip():
            bad.append((k, fld))
    for cell, fld in ((c[7], "Actual code path"), (c[9], "Evidence"), (c[11], "Severity or impact")):
        x = re.sub(r" \(AUDIT lines? [\d, and]+\)$", "", cell)
        if x != f[fld][1]:
            bad.append((k, fld))
    for cell, fld in ((c[6], "Intended behaviour and source"), (c[8], "Actual behaviour and effective value")):
        x = re.sub(r" \(AUDIT lines? [\d, and]+\)$", "", cell)
        cut = x.endswith("(…)")
        x = re.sub(r" ?\(…\)$", "", x)
        if not (f[fld][1].startswith(x) and (cut or f[fld][1] == x)):
            bad.append((k, fld))
chk("C2d", "AFR field cells word for word = the AUDIT fields (or their marked opening)", not bad, str(bad[:12]) + f" n={len(bad)}")
bad = [k for k, (n, c) in A.items() for a in [re.findall(r"\(AUDIT line (\d+)\)", " ".join(c))]
       if any(not (R[k]["line"] <= int(x) <= R[k]["line"] + 12) for x in a)]
chk("C2e", "AFR 'AUDIT line N' references fall inside the record's block", not bad, str(bad))
# C3 groups
allg = [i for g in G for i in g["ids"]]
chk("C3a", "14 groups divide the 92 ISSUE records, each once", len(G) == 14 and Counter(allg) == Counter({k: 1 for k in R if kind[k] == "ISSUE"})
    and all(g["n"] == len(g["ids"]) for g in G))
trt = {i: ("T2" if g["text"].startswith("Rama's choice: T2") else "T1" if g["text"].startswith("Rama's choice: T1") else "?")
       for g in G for i in g["ids"]}
gid = {i: g["id"] for g in G for i in g["ids"]}
cnt = Counter(trt.values())
chk("C3b", "treatments: T1 87, T2 5, none T3", cnt == Counter({"T1": 87, "T2": 5}), str(dict(cnt)))
bad = []
for k, (n, c) in A.items():
    t = c[13]
    if kind[k] == "ISSUE":
        if trt[k] not in t or gid[k] not in t or "AGREED" not in c[14].upper():
            bad.append((k, t[:80], c[14][:60]))
    else:
        if re.search(r"\bT[123]\b", t) and "no treatment" not in t.lower():
            bad.append((k, t[:80]))
chk("C3c", "treatment and status cells of the 97 rows agree with the group lines", not bad, str(bad[:6]))
print("   sample ISSUE cell:", A["AM-01"][1][13][:160], "|", A["AM-01"][1][14][:120])
print("   sample UNKNOWN cell:", A["AM-10"][1][13][:200], "|", A["AM-10"][1][14][:200])
# C4 OIR
chk("C4a", "OIR: 15 summary rows and 15 entries, A12-01 to A12-15", list(summ) == list(ent) == [f"A12-{i:02d}" for i in range(1, 16)])
need = ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
bad = [(k, x) for k, e in ent.items() for x in need if not e["f"].get(x)]
chk("C4b", "each entry has question, evidence, impact, owner, next action and status (Document 05, 11.2)", not bad, str(bad))
qs = {}
for n, l in section("AUDIT", "### 11.1 "):
    m = re.match(r"^- \*\*(Q-0\d)\*\* \((.*?)\): (.*)$", l)
    if m:
        qs[m[1]] = (m[2], m[3], n)
bad = [q for i, q in enumerate(sorted(qs), 1) if f"\"{qs[q][1]}\"" not in ent[f"A12-{i:02d}"]["f"]["Question or discrepancy"]]
chk("C4c", "A12-01 to A12-05 quote the AUDIT's five questions word for word", len(qs) == 5 and not bad, str(bad))
kdt = {}
for n, l in section("AUDIT", "### 15.3 "):
    m = re.match(r"^\s*\| ((?:AM|EQ|AR|EJ)-\d\d) \|", l)
    if m:
        kdt[m[1]] = cells(l.strip())
chk("C4d", "nine contested: AUDIT titles = AUDIT 15.3's table", set(kdt) == set(con), str(con))
o9 = {}
for i in range(6, 15):
    m = re.search(r"records?: ((?:AM|EQ|AR|EJ)-\d\d)", summ[f"A12-{i:02d}"][1][1])
    o9[f"A12-{i:02d}"] = m[1]
chk("C4e", "A12-06 to A12-14 = the nine contested records, each once", Counter(o9.values()) == Counter(con), str(o9))
chk("C4f", "KNOWN DEFECT given: the four of the AUDIT titles are named in the AFR (KD-0) and in the OIR discussion",
    giv == ["AM-02", "AM-06", "EQ-13", "EQ-21"] and "AM-02, AM-06, EQ-13 and EQ-21" in "\n".join(l for _, l in afr_section())
    and "AM-02, AM-06, EQ-13 and EQ-21" in "\n".join(l for _, l in oir_section()), str(giv))
chk("C4g", "all fifteen entries are open", all("OPEN QUESTION" in s[1][3] for s in summ.values()))
tcr = [l for l in L["TCR"] if l.startswith("| Open issues |") and "A12-01" in l]
i = next(k for k, l in enumerate(L["TCR"]) if re.match(r"^#+ .*A12", l))
j = next(k for k in range(i + 1, len(L["TCR"])) if re.match(r"^#+ ", L["TCR"][k]))
tc = {cells(l)[0]: cells(l)[1] for l in L["TCR"][i:j] if l.startswith("| ") and len(cells(l)) == 2}
print("   TCR fields:", list(tc))
print("   TCR Open issues:", tc.get("Open issues", "")[:400])
chk("C4h", "TCR entry A12 lists A12-01 to A12-15", "A12-01 to A12-15" in tc.get("Open issues", "") or
    all(f"A12-{k:02d}" in expand(tc.get("Open issues", ""), "A12-") for k in range(1, 16)))
# C5 dispositions
disp = {}
for s in ("### 5.2 ", "### 6.2 ", "### 7.2 ", "### 8.2 "):
    for n, l in section("AUDIT", s):
        m = re.match(r"^\| ((?:EM|RC|SN|HO)-[PU]\d\d)( \([^|]*\))? \|", l)
        if m:
            disp.setdefault(m[1], []).append((n, m[2] or "", cells(l)))
for n, l in section("AUDIT", "### 4.3 "):
    m = re.match(r"^\| (HO-U\d\d) \|", l)
    if m:
        disp.setdefault(m[1], []).append((n, "", cells(l)))
miss = [k for k in list(PT) + list(UN) if k not in disp]
two = [k for k, v in disp.items() if len(v) > 1]
chk("C5a", "72 points and 25 UNKNOWN items defined in the evidence files", len(PT) == 72 and len(UN) == 25)
chk("C5b", "each has a disposition row (HO-P01 to HO-P04: AUDIT 9, 8.2.3, 4 and 4.3, no row); two rows only for EM-P04, EM-P07, EM-U05",
    miss == ["HO-P01", "HO-P02", "HO-P03", "HO-P04"] and two == ["EM-P04", "EM-P07", "EM-U05"], f"no row: {miss}; two rows: {two}")
ids = set(R) | set(M)
bad = [(k, x) for k, v in disp.items() for d in v for x in re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", " ".join(d[2][1:])) if x not in ids]
chk("C5c", "every record named in a disposition row exists", not bad, str(bad))
# result word of the row against the record
bad = []
for k, v in disp.items():
    for n, side, c in v:
        rec = re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", c[2] if "P" in k.split("-")[1] else c[1])
        res = c[-1]
        kinds = {("ISSUE" if kind.get(x) == "ISSUE" else "UNKNOWN" if kind.get(x) else "MATCH") for x in rec}
        for w in ("ISSUE", "MATCH", "UNKNOWN"):
            if res.startswith(w) and w not in kinds and not (w == "UNKNOWN"):
                bad.append((k, w, rec, kinds))
chk("C5d", "the result word of each point row agrees with the records named", not bad, str(bad))
# C6 inherited
inh = {}
for s, name in (("### 4.2 ", "4.2"), ("### 4.4 ", "4.4"), ("### 4.5 ", "4.5"), ("### 4.6 ", "4.6")):
    rows = [cells(l) for n, l in section("AUDIT", s) if re.match(r"^\| \d+ \|", l)]
    inh[name] = rows
c6 = {k: len(v) for k, v in inh.items()}
chk("C6a", "inherited items: rows of AUDIT 4.2, 4.4, 4.5 and 4.6", c6["4.4"] == 80 and c6["4.5"] == 33 and c6["4.6"] == 29, str(c6))
bad = [(s, r[0], x) for s, v in inh.items() for r in v for x in re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", r[-2]) if x not in ids]
chk("C6b", "every record named in them exists", not bad, str(bad))
# HO marks A
ho_a = {"5": 0, "6": 0, "7": 0}
for s in ho_a:
    for n, l in section("HO", f"## {s}. "):
        if re.match(r"^\| \d+ \|", l) and cells(l)[-1] == "A":
            ho_a[s] += 1
chk("C6c", "items marked A in the handoff ledger, sections 5, 6 and 7", ho_a == {"5": 80, "6": 33, "7": 29}, str(ho_a))
# C7 citations
doc = T["AUDIT"] + "\n" + T["IS"]
bad = {}
for pre, univ in (("EM-S", ST), ("RC-S", ST), ("SN-S", ST), ("INV-S", ST), ("HO-S", ST)):
    direct = set(re.findall(r"\b%s\d{3}\b" % pre, doc))
    u = sorted(x for x in direct if x not in univ)
    if u:
        bad[pre] = u
chk("C7a", "every STUDY statement ID named in the AUDIT and the intent-sources file exists", not bad, str(bad))
isc = set(re.findall(r"(?<!A11's )\bIS-\d{3}\b", doc)) - set(ISR)
icc = set(re.findall(r"\bIC-\d\d\b", doc)) - set(ICR)
chk("C7b", "every IS and IC number named exists (IS-239: named only as 'not used'; IS-465: A11's own)", isc <= {"IS-239"} and not icc,
    str(isc | icc))
sb = T["STUDY"]
u = sorted(x for x in set(re.findall(r"\b(?:EM|RC|SN|INV|HO)-[SPU]\d{2,3}\b", sb)) if x not in ST and x not in PT and x not in UN)
chk("C7c", "every statement, point and UNKNOWN ID named in the STUDY exists", not u, str(u))
bad = sorted(set(re.findall(r"(?<![A-Za-z0-9 ]-)\b(?:AM|EQ|AR|EJ)-\d\d\b", T["IS"])) - ids - {"EQ-32"})
chk("C7d", "every record named in the intent-sources file exists", not bad, str(bad))
# C8 conflicts
bad = []
for k, (n, c) in ICR.items():
    rec = re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", c[-1])
    for x in rec:
        blk = R[x]["title"] + " ".join(v[1] for v in R[x]["f"].values()) if x in R else " ".join(M[x][1]) if x in M else ""
        if k not in blk:
            bad.append((k, x))
chk("C8a", "28 conflicts; each record named in a conflict row names the conflict", len(ICR) == 28 and not bad, str(bad))
qic = {"Q-01": ["IC-02", "IC-07"], "Q-02": ["IC-03"], "Q-03": ["IC-16"], "Q-04": ["IC-08", "IC-22"], "Q-05": ["IC-11", "IC-21"]}
bad = [(q, x) for q, v in qic.items() for x in v if q not in ICR[x][1][-1] and x not in qs[q][0]]
chk("C8b", "the eight conflicts left to Rama are those of Q-01 to Q-05", not bad, str(bad))
# C9 section 13
s13 = {int(cells(l)[0]): (n, cells(l)) for n, l in section("AUDIT", "## 13. ") if re.match(r"^\| \d+ \|", l)}
bad = [(k, x) for k, (n, c) in s13.items() for x in re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", c[3]) if x not in ids]
bad += [(k, x) for k, (n, c) in s13.items() for x in re.findall(r"\b(?:EM|RC|SN|HO)-S\d{3}\b", c[4]) if x not in ST]
chk("C9", "29 STUDY additions and corrections; records and statements named exist", sorted(s13) == list(range(1, 30)) and not bad, str(bad))
# C10 file hashes against AUDIT 16.1 and git history
for k in ("STUDY", "EM", "RC", "SN", "INV", "HO"):
    fails_before = fails
    chk("C10" + k, "SHA-256 as AUDIT 16.1 gives it", SHA[k] in T["AUDIT"], SHA[k][:8])
# C11 evidence statement coverage
allcit = expand("\n".join(l for n, l in enumerate(L["AUDIT"], 1) if n < 2046), "EM-S") | expand(T["AUDIT"], "RC-S") | expand(T["AUDIT"], "SN-S")
unc = [s for s in ST if s[:2] in ("EM", "RC", "SN") and s not in allcit]
chk("C11", "every EM, RC and SN statement is cited in the AUDIT, ranges expanded", not unc, str(unc))
# C12 handoffs section 10 vs records
h10 = [cells(l) for n, l in section("AUDIT", "## 10. ") if l.startswith("| A")]
bad = [x for r in h10 for x in re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", r[-1]) if x not in ids]
chk("C12", "handoff rows of AUDIT 10; records named exist", not bad, f"{len(h10)} rows")
# C13 line references of the records against the baseline files (read only)
N = {"MIS": "orders/mis_autosquareoff.py", "MST": "core/mis_squareoff_timing.py", "MBL": "core/mis_blocklist.py",
     "EOD": "orders/eod_squareoff.py", "ORC": "orders/order_reconciler.py", "CC": "orders/closure_classifier.py",
     "CS": "core/closure_source.py", "RP": "scripts/reconcile_positions.py", "EC": "scripts/eod_cleanup.py",
     "EVF": "scripts/eod_verify.py", "RPL": "scripts/reconcile_pnl.py", "EBR": "scripts/eod_broker_reconcile.py",
     "BF": "scripts/backfill_closure_source_w8.py", "MAIN": "main.py", "SCH": "core/schema.sql", "KS": "capital/kill_switch.py",
     "OP": "orders/order_placer.py", "ZA": "broker/zerodha_adapter.py", "SS": "core/state_store.py",
     "CFG": "config/system_config.yaml", "GM": "orders/cnc_gtt_monitor.py", "TN": "alerts/telegram_notifier.py",
     "MW": "core/market_windows.py", "DH": "capital/drift_handler.py", "FM": "capital/fund_manager.py"}
LEG = "/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot"
B = "970aabf3c78d777d9d34549e021f7c8e756c7bdb"
ln = {k: subprocess.run(["git", "-C", LEG, "show", f"{B}:{f}"], check=True, capture_output=True).stdout.decode("utf-8", "replace").count("\n") + 1
      for k, f in N.items()}
tot, bad = 0, []
for k, r in list(R.items()) + [(k, {"f": {"row": (n, " ".join(c))}}) for k, (n, c) in M.items()]:
    for fld, (n, tx) in r["f"].items():
        for m in re.finditer(r"\b(" + "|".join(N) + r") (L\d+(?:-\d+)?(?:, L\d+(?:-\d+)?)*)", tx):
            for a, b in re.findall(r"L(\d+)(?:-(\d+))?", m[2]):
                tot += 1
                if int(b or a) > ln[m[1]] or int(b or a) < int(a):
                    bad.append((k, m[0]))
chk("C13", "line references of the 151 records lie inside the baseline files", not bad, f"{tot} references; {bad}")
print("FAILS", fails)
