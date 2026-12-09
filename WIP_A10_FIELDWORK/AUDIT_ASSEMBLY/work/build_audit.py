import sys, re, json
sys.dont_write_bytecode = True
W = "/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/work"
sys.path.insert(0, W)
import audit_text as T

DATE = sys.argv[1]
END = sys.argv[2] if len(sys.argv) > 2 else "(in progress)"
F = "/home/claude/a10_fieldwork"
OUT = f"{F}/AUDIT_ASSEMBLY/A10_AUDIT_{DATE}.md"
PARTS = ["AE", "AS", "AL", "AX"]
SECT = {"AE": "5", "AS": "6", "AL": "7", "AX": "8"}
TITLE = {"AE": "Part AE — Entry handoff and order construction (STUDY section 3; evidence file `A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md`, part P1)",
         "AS": "Part AS — Protocols, entry engines and broker submission (STUDY section 4; evidence file `A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md`, part P2)",
         "AL": "Part AL — Acknowledgement, fill and entry lifecycle (STUDY section 5; evidence file `A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md`, parts P3 and P3A)",
         "AX": "Part AX — Cross-cutting: boundary map, configuration, concurrency and restart (STUDY sections 6 to 8; evidence files `A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md` and `A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md`, part P5)"}
ALLOC = {"AE": "52 items (10 points for the AUDIT, 5 UNKNOWN items, 37 inherited items)", "AS": "65 items (13 points for the AUDIT, 9 UNKNOWN items, 43 inherited items)",
         "AL": "55 items (13 points for the AUDIT, 4 UNKNOWN items, 38 inherited items, A04 CG-02 among them as an A11 pointer under D-49)",
         "AX": "32 items (4 points for the AUDIT, 6 UNKNOWN items, 22 inherited items, 13 of them A11 pointer items, ten of the eleven D-49 items among them), and the 26 + 6 Open Issues Register entries (what stays as recorded)"}

ptext = {p: open(f"{W}/part_{p}.md", encoding="utf-8").read() for p in PARTS}
ism = json.load(open(f"{W}/is_map.json"))

def section(text, n, k):
    a = text.index(f"### {n}.{k} ")
    nxt = re.search(r"^### ", text[a + 4:], re.M)
    return text[a: a + 4 + nxt.start()] if nxt else text[a:]

def cells(line):
    s = line.strip()
    if s.startswith("|"): s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"): s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]   # an escaped bar stays inside its cell

# ---------------- records ----------------
recs = {}
for p in PARTS:
    t = ptext[p]; n = SECT[p]
    for m in re.finditer(r"^##### ((?:AE|AS|AL|AX)-\d{2}) — (.*)$", t, re.M):
        rid, head = m.group(1), m.group(2)
        start = m.end()
        nxt = re.search(r"^(##### |### )", t[start:], re.M)
        block = t[start: start + (nxt.start() if nxt else len(t) - start)]
        rm = re.search(r"^- \*\*(Result and classification[^*]*|Classification):\*\* (.*)$", block, re.M)
        rt = rm.group(2) if rm else ""
        res = "ISSUE" if rt.startswith("ISSUE") else "UNKNOWN" if rt.startswith("UNKNOWN") else "OBS" if "records observation" in rt else "?"
        sm = re.search(r"^- \*\*Severity or impact where established:\*\* (.*)$", block, re.M)
        recs[rid] = dict(part=p, res=res, head=head, rt=rt, sev=sm.group(1) if sm else "", block=block)
    s4 = section(t, n, 4)
    for line in s4.split("\n"):
        mm = re.match(r"^\| ((?:AE|AS|AL|AX)-\d{2}) \|", line)
        if mm:
            c = cells(line)
            recs[mm.group(1)] = dict(part=p, res="MATCH", head=c[1], rt=c[-1], sev="", block=line)
bad = [r for r, v in recs.items() if v["res"] == "?"]
assert not bad, bad

# ---------------- dispositions ----------------
def norm(item):
    item = item.strip()
    m = re.match(r"^(A10-(?:AP|U)-\d{2})$", item)
    if m: return m.group(1)
    m = re.match(r"^(A\d{2}) ([A-Z]{1,2}-?\d{2,3}[a-z]?)\b", item)
    if m: return f"{m.group(1)} {m.group(2)}"
    m = re.match(r"^([A-Z]{1,2}-?\d{2,3}[a-z]?) \((A\d{2})\)$", item)
    if m: return f"{m.group(2)} {m.group(1)}"
    return None

disps = {}
for p in PARTS:
    n = SECT[p]; s2 = section(ptext[p], n, 2); sub = None
    for line in s2.split("\n"):
        h = re.match(r"^#### (\d\.2\.\d)", line)
        if h: sub = h.group(1); continue
        if not line.startswith("| ") or line.startswith("|---"): continue
        if p == "AX" and sub == "8.2.4": continue
        c = cells(line); it = norm(c[0])
        if not it: continue
        cell = c[1] if (p == "AX" and sub == "8.2.3") else c[-1]
        assert it not in disps, ("twice", it)
        disps[it] = dict(part=p, sub=sub, cell=cell, line=line)

manifest = []
for i, l in enumerate(open(f"{F}/AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv", encoding="utf-8")):
    if i == 0: continue
    c = l.rstrip("\r\n").split("\t")
    if len(c) >= 4: manifest.append(dict(item=c[0], kind=c[1], part=c[2], owner=c[3]))
assert len(manifest) == 204
missing = [m["item"] for m in manifest if m["item"] not in disps]
wrongpart = [m["item"] for m in manifest if m["item"] in disps and disps[m["item"]]["part"] != m["part"]]
extra = [k for k in disps if k not in {m["item"] for m in manifest}]
assert not missing and not wrongpart and not extra, (missing, wrongpart, extra)

RID = re.compile(r"\b(?:AE|AS|AL|AX)-\d{2}\b")
def disp_short(item):
    d = disps[item]; cell = d["cell"]
    c0 = re.sub(r"«[^»]*»", "", cell)           # draft wordings aside
    openm = " (OPEN POINT — for Claude)" if "OPEN POINT — for Claude" in c0 else ""
    ids = list(dict.fromkeys(RID.findall(c0)))
    low = c0.lower().lstrip()
    if item == "A04 CL-17":
        return "inline A10-side record since the check (the draft: a pointer to A04) (OPEN POINT — for Claude: its count)"
    if low.startswith("pointer"):
        m = re.match(r"\s*pointer to (A\d{2})\b", c0)
        if m:
            return f"pointer to {m.group(1)}" + (" (D-49 item)" if "D-49" in d["line"] else "") + openm
        mm = re.search(r"\b((?:AE|AS|AL|AX)-\d{2}(?: \([ivx]+\))?)", c0)
        return (f"pointer to {mm.group(1)}" if mm else "pointer") + openm
    if "inline" in low[:60]:
        return "inline (not counted)" + (f"; {', '.join(ids)} named" if ids else "")
    assert ids, (item, cell[:80])
    return ids[0] + (f" (also named: {', '.join(ids[1:])})" if len(ids) > 1 else "")

def res_of(ids):
    return "; ".join(f"{i} ({recs[i]['res'].replace('UNKNOWN','UNKNOWN / NOT ESTABLISHED')})" for i in ids if i in recs)

# ---------------- totals ----------------
def tally(p):
    r = [v for v in recs.values() if v["part"] == p]
    return dict(ids=len(r), ISSUE=sum(1 for v in r if v["res"] == "ISSUE"), UNKNOWN=sum(1 for v in r if v["res"] == "UNKNOWN"),
                MATCH=sum(1 for v in r if v["res"] == "MATCH"), OBS=sum(1 for v in r if v["res"] == "OBS"))
TOT = {p: tally(p) for p in PARTS}
ALL = {k: sum(TOT[p][k] for p in PARTS) for k in ["ids", "ISSUE", "UNKNOWN", "MATCH", "OBS"]}
items_by_part = {p: sum(1 for m in manifest if m["part"] == p) for p in PARTS}

def sevlists(p):
    # a record carries a word where any of its fields uses it (whole record or a part),
    # other than its cross-reference field, draft wordings and negations ("no \"minor\"")
    minor, latent = [], []
    for rid, v in sorted(recs.items()):
        if v["part"] != p or v["res"] != "ISSUE": continue
        b = v["head"] + "\n" + v["block"]
        b = re.sub(r"«[^»]*»", "", b)
        b = re.sub(r"(?im)^\s*- Draft wording.*$", "", b)
        b = re.sub(r"(?i)\bno \"?(minor|latent)\"?", "", b)
        b = re.sub(r"(?i)\bnot \"?(minor|latent)\"?", "", b)
        b = re.sub(r"(?m)^- \*\*Cross-reference:\*\*.*$", "", b)
        if re.search(r"(?i)\bminor\b", b): minor.append(rid)
        if re.search(r"(?i)\blatent\b", b): latent.append(rid)
    return minor, latent

# cross-check against each part's own statement in its section n.6
SEV_STATED = {
    "AE": (["AE-01", "AE-02", "AE-09", "AE-10", "AE-13", "AE-14"],
           ["AE-04", "AE-05", "AE-06", "AE-08", "AE-11", "AE-12", "AE-13", "AE-14", "AE-16", "AE-36"]),
    "AS": (["AS-03", "AS-04", "AS-05", "AS-08", "AS-09", "AS-11"],
           ["AS-02", "AS-05", "AS-06", "AS-09", "AS-10", "AS-11", "AS-12", "AS-15"]),
    "AL": (["AL-04", "AL-09"], ["AL-05", "AL-06", "AL-08"]),
    "AX": ([], ["AX-01", "AX-02"]),
}
for _p in PARTS:
    assert sevlists(_p) == SEV_STATED[_p], (_p, sevlists(_p))

def kdlists(p):
    # by each ISSUE / UNKNOWN record's result field (draft wordings aside)
    G, C, CAR, NC = [], [], [], []
    for rid, v in sorted(recs.items()):
        if v["part"] != p or v["res"] not in ("ISSUE", "UNKNOWN"): continue
        rt = re.sub(r"«[^»]*»", "", v["rt"])
        if re.search(r"part \(i\) KNOWN DEFECT \(provisional\)", rt): G.append(rid)
        elif re.search(r"KNOWN DEFECT \(provisional\) is carried on A10's side", rt): CAR.append(rid)
        elif re.search(r"KNOWN DEFECT considered|KNOWN DEFECT: \(a\)|; considered for \(", rt): C.append(rid)
        else: NC.append(rid)
    return G, C, CAR, NC
KD_EXPECT = {"AE": ([], ["AE-02", "AE-03", "AE-04", "AE-06", "AE-07", "AE-08", "AE-10", "AE-11", "AE-12", "AE-16", "AE-36"], []),
             "AS": ([], ["AS-01", "AS-02", "AS-05", "AS-06", "AS-07", "AS-08", "AS-09", "AS-10", "AS-12", "AS-15"], []),
             "AL": (["AL-04"], ["AL-01", "AL-02", "AL-06", "AL-08"], ["AL-07"]),
             "AX": ([], ["AX-01", "AX-02"], [])}
for _p in PARTS:
    _g, _c, _car, _nc = kdlists(_p)
    assert (_g, _c, _car) == KD_EXPECT[_p], (_p, _g, _c, _car)
KD_STATED_N = {"AE": 11, "AS": 9, "AL": 4, "AX": 2}   # the parts' own lists in their sections n.6
KD_NOTE = {"AE-16": "AE-16 (contested; OPEN POINT)", "AE-36": "AE-36 (added at check: AE-M01; OPEN POINT)",
           "AS-01": "AS-01 ((a) fails; not in section 6.6's list)", "AS-05": "AS-05 (ii)", "AS-06": "AS-06 (ii)",
           "AS-08": "AS-08 (i) (OPEN POINT)", "AS-09": "AS-09 (ii)", "AL-06": "AL-06 (i)", "AX-01": "AX-01 (OPEN POINT: its basis)"}
KDC = sum(len(kdlists(p)[1]) for p in PARTS)

# ---------------- part sections with IS columns ----------------
def part_with_is(p):
    t = ptext[p]; n = SECT[p]
    s9 = section(t, n, 9)
    out, rowno, inrows = [], 0, False
    for line in s9.split("\n"):
        if line.startswith("| ") and not line.startswith("|---"):
            c = cells(line)
            if c[0] in ("Source", "#"):
                hdr = c
                if p in ("AE", "AL"): line = "| # | IS | " + " | ".join(c) + " |"
                else: line = "| # | IS | " + " | ".join(c[1:]) + " |"
                out.append(line); continue
            rowno += 1
            isl = ", ".join(ism["rowmap"].get(f"{p}{rowno}", ["—"]))
            if p in ("AE", "AL"): line = f"| {rowno} | {isl} | " + " | ".join(c) + " |"
            else:
                assert c[0] == str(rowno), (p, c[0], rowno)
                line = f"| {c[0]} | {isl} | " + " | ".join(c[1:]) + " |"
            out.append(line); continue
        if line.startswith("|---"):
            k = line.count("|") - 1
            line = "|" + "---|" * (k + (1 if p in ("AE", "AL") else 0) + 1 if p in ("AE", "AL") else k + 1)
            line = "|" + "|".join(["---"] * (len(hdr) + (2 if p in ("AE", "AL") else 1))) + "|"
            out.append(line); continue
        out.append(line)
    new9 = "\n".join(out).rstrip() + "\n\nSources this part's check added or re-cited (the intent-sources file, section 2.6): " + ", ".join(ism["checkIS"][p]) + ".\n"
    head9 = s9.split("\n", 1)[0]
    sub = re.search(r"\((.*)\)$", head9)
    repl = f"### {n}.9 Intent sources cited, by IS number of the intent-sources file" + (f"\n\n{sub.group(1)[0].upper() + sub.group(1)[1:]}." if sub else "")
    new9 = new9.replace(head9, repl, 1)
    return t.replace(s9, new9 + "\n")

# ---------------- handoffs (section 10) ----------------
TOP = re.compile(r"\bA(0[1-9]|1\d|20)\b")
handoff = {}
for p in PARTS:
    s5 = section(ptext[p], SECT[p], 5)
    for line in s5.split("\n"):
        if not line.startswith("| ") or line.startswith("|---"): continue
        c = cells(line)
        if c[0] in ("To",) or c[0].startswith("Part ") or c[0].startswith("Other A10"): continue
        tops = sorted({"A" + x for x in TOP.findall(c[0])})
        ids = []
        for x in RID.findall(c[-1]):
            if x not in ids: ids.append(x)
        added = ("(added at check" in line) or bool(re.search(r"\(corrected at check: [^)]*\b(?:AE|AS|AL|AX)-M\d\d", line))   # an addition, or an extension for a missed item
        for tp in tops:
            handoff.setdefault(tp, {}).setdefault(p, {"ids": [], "added": False})
            for i in ids:
                if i not in handoff[tp][p]["ids"]: handoff[tp][p]["ids"].append(i)
            handoff[tp][p]["added"] |= added

# ---------------- record ID resolution ----------------
assembled = "\n".join(ptext.values())
mentioned = set(RID.findall(assembled))
unresolved = sorted(x for x in mentioned if x not in recs and x not in {"AE-17", "AE-18", "AE-19", "AE-20"})
pointer_gaps = re.findall(r"part A[ESLX]'s record for A10-(?:AP|U)-\d{2}(?! ?,? ?\(?(?:AE|AS|AL|AX)-)(?!, (?:AE|AS|AL|AX)-)", re.sub(r"«[^»]*»", "«»", assembled))

def strip_corr(h):
    return re.sub(r" \(corrected at check:.*$", "", h)

# ---------------- compose ----------------
with open(OUT, "w", encoding="utf-8") as f:
    w = lambda s="": f.write(s + "\n")
    w(T.HEADER.format(DATE=DATE))
    s1 = T.S1.replace("{DATE}", DATE).replace("{END}", END)
    import json as _json
    _oc = _json.load(open("/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/work/ops_counts.json"))
    for _p in PARTS: s1 = s1.replace("{OPS_" + _p + "}", str(_oc[_p]))
    assert "{OPS_" not in s1
    s1 = s1.replace("{KDC}", str(KDC)).replace("{KDC1}", str(KDC + 1)).replace("{KDS}", str(sum(KD_STATED_N.values())))
    _ev = open(f"/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/evidence/A10_AUDIT_INTENT_SOURCES_{DATE}.md", encoding="utf-8").read()
    _nic = len(re.findall(r"^\| IC-\d{3} \|", _ev, re.M)); _nrs = len(re.findall(r"^\| RS-\d{2} \|", _ev, re.M))
    assert f"IS-001 to IS-{ism['n']:03d}, IC-001 to IC-{_nic:03d}, RS-01 to RS-{_nrs:02d}" in s1, (ism["n"], _nic, _nrs)
    assert f"IC-001 to IC-{_nic:03d}" in T.S3 and f"RS-01 to RS-{_nrs:02d}" in T.S3
    s1 = s1.replace("94 IDs: ISSUE 40, UNKNOWN 5, MATCH 48, not counted 1", f"{ALL['ids']} IDs: ISSUE {ALL['ISSUE']}, UNKNOWN {ALL['UNKNOWN']}, MATCH {ALL['MATCH']}, not counted {ALL['OBS']}")
    w(s1)
    # ---- section 2 ----
    w("## 2. Audit coverage matrix")
    w()
    w("Every one of the 204 items allocated before the fieldwork (the allocation manifest, a working input not kept, D-17, built by script from the committed STUDY and evidence file 5) has exactly one disposition row, in the part it is allocated to; the tables below are built by script from those rows (the result is the record's). Checked by script at assembly: 204 allocated, 204 disposed, none missing, none disposed twice, none disposed outside its part; every record ID named in a disposition exists. Listing an item here classifies nothing beyond its record.")
    w()
    w("### 2.1 By part")
    w()
    w("| Group | AE | AS | AL | AX | Total |\n|---|---:|---:|---:|---:|---:|")
    for kind, lab in [("AP", "Points for the AUDIT (STUDY section 12; A10-AP-01 to A10-AP-40)"), ("U", "UNKNOWN items (STUDY section 11; A10-U-01 to A10-U-24)"), ("INH", "Inherited items (evidence file 5; 140)")]:
        nums = [sum(1 for m in manifest if m["part"] == p and m["kind"] == kind) for p in PARTS]
        w(f"| {lab} | " + " | ".join(str(x) for x in nums) + f" | {sum(nums)} |")
    w(f"| **Total** | " + " | ".join(f"**{items_by_part[p]}**" for p in PARTS) + " | **204** |")
    w()
    w("### 2.2 The 40 points for the AUDIT")
    w()
    w("The record column of the owning part's row, in its words; the result is the first record's, read by script from the record itself.")
    w()
    w("| Item | Part (its table) | Record(s) (the owning part's record column) | Result |\n|---|---|---|---|")
    for m in manifest:
        if m["kind"] == "AP":
            ids = list(dict.fromkeys(RID.findall(disps[m["item"]]["cell"])))
            w(f"| {m['item']} | {m['part']} ({disps[m['item']]['sub']}) | {disps[m['item']]['cell']} | {recs[ids[0]]['res'].replace('UNKNOWN','UNKNOWN / NOT ESTABLISHED')} |")
    w()
    w("A10-AP-04 is SPLIT in part AX's row: its part (1), the liquidity and drift wiring, is counted by AE-12 (part AE); the two A10 consequences of its part (2), `smart_tgt.enabled`, by AL-06 (ii) (the registration) and AS-11 (iii) (the alert text); its part (3) is AX-04's. A10-AP-39's runtime part (the duration) goes with AL-10 point 1, as the row states.")
    w()
    w("### 2.3 The 24 UNKNOWN items")
    w()
    w("Each is runtime or history that no surviving evidence settles; the owning part's UNKNOWN record disposes of it (its point number as the part's row gives it), and the other records that the row names hold the static code facts.")
    w()
    w("| Item | Part (its table) | Record(s) (the owning part's record column) | Result |\n|---|---|---|---|")
    for m in manifest:
        if m["kind"] == "U":
            ids = list(dict.fromkeys(RID.findall(disps[m["item"]]["cell"])))
            w(f"| {m['item']} | {m['part']} ({disps[m['item']]['sub']}) | {disps[m['item']]['cell']} | {recs[ids[0]]['res'].replace('UNKNOWN','UNKNOWN / NOT ESTABLISHED')} |")
    w()
    w("### 2.4 The 140 inherited items")
    w()
    w("The disposition is the owning part's: the record that carries A10's side (other records that the part's record column names in parentheses), or the pointer's target (counting nothing in the owning part), or \"inline\" (A10's side stated, not counted). Section 4.1 gives each part's full row.")
    w()
    _kinds = {p: {"record": 0, "pointer": 0, "inline": 0} for p in PARTS}
    for m in manifest:
        if m["kind"] == "INH":
            _d = disp_short(m["item"]); _k = "pointer" if _d.startswith("pointer") else "inline" if _d.startswith("inline") else "record"
            _kinds[m["part"]][_k] += 1
    _tk = {k: sum(_kinds[p][k] for p in PARTS) for k in ("record", "pointer", "inline")}
    assert sum(_tk.values()) == 140
    w("By kind (by script): " + f"{_tk['record']} by a record, {_tk['pointer']} by a pointer, {_tk['inline']} inline" + " (" + "; ".join(f"part {p}: {_kinds[p]['record']}, {_kinds[p]['pointer']}, {_kinds[p]['inline']}" for p in PARTS) + "; A04 CL-17 counted inline, as since the AS check).")
    w()
    w("| Item | Owner | Part (its table) | Disposition (record, pointer or inline) |\n|---|---|---|---|")
    for m in manifest:
        if m["kind"] == "INH":
            w(f"| {m['item']} | {m['owner']} | {m['part']} ({disps[m['item']]['sub']}) | {disp_short(m['item'])} |")
    w()
    w(T.S25)
    # ---- section 3 ----
    sec = ism["sec"]; cnt = {s: sum(1 for v in sec.values() if v == s) for s in ["2.1", "2.2", "2.3", "2.4", "2.5", "2.6"]}
    w(T.S3.replace("{DATE}", DATE).replace("{NIS}", str(ism["n"])).replace("{LASTIS}", f"{ism['n']:03d}").replace("{N21}", str(cnt["2.1"])).replace("{N22}", str(cnt["2.2"])).replace("{N23}", str(cnt["2.3"])).replace("{N24}", str(cnt["2.4"])).replace("{N25}", str(cnt["2.5"])).replace("{N26}", str(cnt["2.6"])))
    # ---- section 4 ----
    w("## 4. Inherited items and the register entries")
    w()
    w("### 4.1 The 140 inherited items, A10's side, by part")
    w()
    w("Each part's table of its inherited items, copied by script from its section n.2.3 (the classification, status and treatment quoted unchanged from the A10 investigation direction, Revision 1, section 5; A10's side at the baseline; the record, pointer or inline disposition). Counts: part AE 37, AS 43, AL 38, AX 22.")
    w()
    for p in PARTS:
        n = SECT[p]
        s2 = section(ptext[p], n, 2)
        a = s2.index(f"#### {n}.2.3 ")
        b = s2.find(f"#### {n}.2.4 ", a)
        block = s2[a: b if b != -1 else len(s2)]
        rows = [l for l in block.split("\n") if l.startswith("|")]
        intro = [l for l in block.split("\n")[1:] if l and not l.startswith("|") and not l.startswith("Count:")]
        w(f"**Part {p}** (section {n}.2.3; {sum(1 for m in manifest if m['part']==p and m['kind']=='INH')} items)" + ((" — " + intro[0]) if intro else ""))
        w()
        for l in rows: w(l)
        w()
    w("### 4.2 The 26 + 6 Open Issues Register entries naming or mentioning A10")
    w()
    s24 = section(ptext["AX"], "8", 2)
    a = s24.index("#### 8.2.4 "); blk = s24[a:]
    w("Copied by script from part AX's section 8.2.4, the part that carries these entries; the wording \"not an AX subject\" in its last column is part AX's.")
    w()
    for l in blk.split("\n")[1:]:
        w(l)
    w(T.S43)
    # ---- parts ----
    for p in PARTS:
        n = SECT[p]
        w(f"## {n}. {TITLE[p]}")
        w()
        w(f"Allocated: {ALLOC[p]}. Written by one read-only helper and checked by a second (section 1.5); carried with its IDs, results, classifications and fields and its check's corrections and additions in place (section 1.7). No result here is approved; KNOWN DEFECT labels, where considered, are provisional; nothing is decided for Rama.")
        w()
        w(part_with_is(p).rstrip())
        w()
    # ---- section 9 ----
    w(T.S9)
    # ---- section 10 ----
    w("## 10. Cross-topic ownership and handoffs (consolidated, by owner topic)")
    w()
    w("For each owner topic, the parts and records named in the parts' handoff rows (their sections n.5), re-derived by script from the assembled sections 5.5, 6.5, 7.5 and 8.5. Each handoff names the owner, the file and lines and what the owner is asked to examine at its own side (in the part's row); no receiving-side behaviour was audited. The parts' rows on other A10 parts are cross-references, not handoffs (section 2.5).")
    w()
    w("| Topic | Parts and records named in their section n.5 rows | Rows added or extended at the checks |\n|---|---|---|")
    for tp in sorted(handoff, key=lambda x: int(x[1:])):
        cellp = "; ".join(f"{p} ({', '.join(handoff[tp][p]['ids']) or 'section ' + SECT[p] + '.5'})" for p in PARTS if p in handoff[tp])
        added = ", ".join(p for p in PARTS if p in handoff[tp] and handoff[tp][p]["added"])
        w(f"| {tp} | {cellp} | {('in part ' + added) if added else '—'} |")
    w()
    w("- Added at the checks and carried in the parts' rows: AE-M01's handoffs to A12, A02 and A01 (AE-36; section 5.5); AS-M01, the ops dashboard's display of the declared `order_protocol` (A15; section 6.5; not counted); AL-M02's records for A03 and A09 (P-07, P-17; RE-11, RE-28; Open Issues Register A09-07; section 7.5); AX-M01, A12's fallback read of A10's private `_fill_map`, and IA-P5-04's reader-side facts (A12; section 8.5).")
    w()
    # ---- section 11 ----
    w("## 11. Findings for discussion with Rama")
    w()
    w("Every ISSUE and UNKNOWN record, by part, one line each (its result and its headline as the record gives them), and the draft questions about intent. Neutral; nothing is decided, nothing is put to Rama by this AUDIT; the issues are raised with Rama after ChatGPT's review (step 8). Markers show where a point is left to Claude.")
    w()
    for p in PARTS:
        w(f"### 11.{PARTS.index(p)+1} Part {p}")
        w()
        for rid, v in sorted(recs.items()):
            if v["part"] != p or v["res"] not in ("ISSUE", "UNKNOWN"): continue
            first = re.split(r"(?<=\.)\s", v["rt"], maxsplit=1)[0]
            marks = []
            if "OPEN POINT — for Claude" in v["block"] and "OPEN POINT — for Claude" not in v["head"]: marks.append("OPEN POINT — for Claude")
            if "CONFLICT — reported to Claude" in v["block"] and "CONFLICT — reported to Claude" not in v["head"]: marks.append("CONFLICT — reported to Claude")
            mk = (" (" + "; ".join(marks) + ")") if marks else ""
            w(f"- **{rid}** — {first}{mk} — {strip_corr(v['head'])}")
        w()
        s8 = section(ptext[p], SECT[p], 8)
        qs = [l for l in s8.split("\n") if l.startswith("- **")]
        w(f"Draft questions (section {SECT[p]}.8; not asked):")
        w()
        for q in qs: w(q)
        w()
    # ---- section 12, 13 ----
    w(T.S12.replace("{DATE}", DATE))
    w(T.S13)
    # ---- section 14 ----
    w("## 14. Totals")
    w()
    w("Re-counted by script at assembly from the record blocks of each part's section n.3 (their result fields) and the rows of each section n.4, and compared with each part's section n.6 and the allocation (section 2.1); the KNOWN DEFECT columns are read from each ISSUE and UNKNOWN record's result field (where a part's own list differs, both are given).")
    w()
    w("| Part (section) | Items | IDs | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Counted | Not counted | KNOWN DEFECT given | KNOWN DEFECT considered, not given |\n|---|---:|---:|---:|---:|---:|---:|---|---|---|")
    KD = {}
    for p in PARTS:
        g, c, car, nc_ = kdlists(p)
        gtxt = "0" if not g else f"{len(g)} as carried: " + ", ".join(x + " (i)" for x in g) + " (OPEN POINT — for Claude: 0 on the check's reading)"
        ctxt = f"{len(c)} (" + ", ".join(KD_NOTE.get(x, x) for x in c) + ")"
        if g: ctxt += f"; {len(c) + len(g)} on the check's reading, with " + ", ".join(x + " (i)" for x in g)
        if car: ctxt += "; " + ", ".join(car) + " carries A03 R-04's KNOWN DEFECT (provisional) on A10's side, not counted here (OPEN POINT — for Claude: its wording)"
        if len(c) != KD_STATED_N[p]: ctxt += f"; the part's section {SECT[p]}.6 names {KD_STATED_N[p]}"
        KD[p] = (gtxt, ctxt)
    for p in PARTS:
        t = TOT[p]; nc = t["ISSUE"] + t["UNKNOWN"] + t["MATCH"]
        ncl = ", ".join(r for r, v in sorted(recs.items()) if v["part"] == p and v["res"] == "OBS")
        w(f"| {p} ({SECT[p]}) | {items_by_part[p]} | {t['ids']} | {t['ISSUE']} | {t['UNKNOWN']} | {t['MATCH']} | {nc} | {t['OBS']}{(': ' + ncl) if ncl else ''} | {KD[p][0]} | {KD[p][1]} |")
    nca = ALL["ISSUE"] + ALL["UNKNOWN"] + ALL["MATCH"]
    w(f"| **All** | **204** | **{ALL['ids']}** | **{ALL['ISSUE']}** | **{ALL['UNKNOWN']}** | **{ALL['MATCH']}** | **{nca}** | **{ALL['OBS']}** | **1 as carried (0 on the AL check's reading)** | **{KDC} ({KDC + 1} on the AL check's reading; {sum(KD_STATED_N.values())} in the parts' own lists)** |")
    w()
    w(f"- {ALL['ids']} IDs: {nca} counted ({ALL['MATCH']} MATCH, {ALL['ISSUE']} ISSUE, {ALL['UNKNOWN']} UNKNOWN / NOT ESTABLISHED) and {ALL['OBS']} not counted (the records observation AS-32); none withdrawn; AE-17 to AE-20 unused. AE-36 (added at check: AE-M01) is counted as ISSUE as the check proposes (OPEN POINT — for Claude): without it, {ALL['ids']-1} IDs and ISSUE {ALL['ISSUE']-1}. If A04 CL-17's inline A10 side were counted as an A10 ISSUE (OPEN POINT — for Claude), part AS's ISSUE would be 14.")
    w("- Not counted: the pointers and inline dispositions (section 2.5); the records observations (section 9); the inherited items and register entries, each counted in its own topic (section 4); the questions (section 11).")
    w()
    w("**Severity words of the ISSUE records** (by script: a record carries a word where any of its fields uses it, for the whole record or for a part, its cross-references and draft wordings aside; the script's lists agree with each part's own statement in its section n.6, which names the parts that carry the word):")
    w()
    w("| Part | \"minor\" (whole record or a part) | \"latent\" (whole record or a part) | ISSUE records |\n|---|---|---|---:|")
    for p in PARTS:
        mi, la = sevlists(p)
        w(f"| {p} | {len(mi)}{': ' + ', '.join(mi) if mi else ''} | {len(la)}: {', '.join(la)} | {TOT[p]['ISSUE']} |")
    _mi = sum(len(sevlists(p)[0]) for p in PARTS); _la = sum(len(sevlists(p)[1]) for p in PARTS)
    w(f"| All | {_mi} | {_la} | {ALL['ISSUE']} |")
    w()
    # ---- section 15 ----
    w(T.S15_HEAD)
    for line in T.S154: w(line)
    w()

print("OUT", OUT)
print("TOTALS", TOT, ALL)
print("unresolved IDs", unresolved)
print("pointer gaps", pointer_gaps[:10], len(pointer_gaps))
for p in PARTS:
    mi, la = sevlists(p); print(p, "minor", mi, "latent", la)
print("handoff topics", sorted(handoff, key=lambda x: int(x[1:])))
